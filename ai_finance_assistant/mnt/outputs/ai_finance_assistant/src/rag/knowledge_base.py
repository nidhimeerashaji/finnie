"""
FAISS-based financial knowledge base for RAG retrieval.
Uses sentence-transformers for embedding generation.
"""
import os
import pickle
import logging
from typing import List, Optional, Dict, Any

import numpy as np
import faiss
from sentence_transformers import SentenceTransformer

from src.data.financial_articles import FINANCIAL_ARTICLES

logger = logging.getLogger(__name__)

INDEX_PATH = os.path.join(os.path.dirname(__file__), "../../data/faiss_index.pkl")


class FinancialKnowledgeBase:
    """
    Vector knowledge base backed by FAISS for semantic search
    over curated financial education articles.
    """

    def __init__(self, model_name: str = "all-MiniLM-L6-v2"):
        """
        Initialize the knowledge base.

        Args:
            model_name: SentenceTransformer model to use for embeddings.
                        'all-MiniLM-L6-v2' is fast and accurate (384 dims).
        """
        self.model_name = model_name
        self.articles: List[Dict[str, Any]] = FINANCIAL_ARTICLES
        self.encoder: Optional[SentenceTransformer] = None
        self.index: Optional[faiss.IndexFlatIP] = None  # Inner product = cosine on normalized vecs
        self.embeddings: Optional[np.ndarray] = None
        self._loaded = False

    def _load_encoder(self):
        """Lazily load the sentence transformer model."""
        if self.encoder is None:
            logger.info(f"Loading embedding model: {self.model_name}")
            self.encoder = SentenceTransformer(self.model_name)

    def build_index(self, force_rebuild: bool = False) -> None:
        """
        Build or load the FAISS index from article embeddings.

        Args:
            force_rebuild: If True, always rebuild even if cached index exists.
        """
        index_file = os.path.abspath(INDEX_PATH)
        os.makedirs(os.path.dirname(index_file), exist_ok=True)

        if not force_rebuild and os.path.exists(index_file):
            logger.info("Loading existing FAISS index from cache...")
            self._load_from_disk(index_file)
            return

        logger.info(f"Building FAISS index from {len(self.articles)} articles...")
        self._load_encoder()

        # Build corpus texts (title + content for richer embedding)
        texts = [
            f"{article['title']}\n\n{article['content']}"
            for article in self.articles
        ]

        # Generate embeddings
        self.embeddings = self.encoder.encode(
            texts,
            normalize_embeddings=True,   # Normalize for cosine similarity via inner product
            show_progress_bar=True,
            batch_size=16,
        )

        # Build FAISS index
        dim = self.embeddings.shape[1]
        self.index = faiss.IndexFlatIP(dim)
        self.index.add(self.embeddings.astype(np.float32))

        # Persist to disk
        self._save_to_disk(index_file)
        self._loaded = True
        logger.info(f"FAISS index built with {self.index.ntotal} vectors (dim={dim})")

    def _save_to_disk(self, path: str) -> None:
        """Serialize the FAISS index and metadata to disk."""
        faiss_index_bytes = faiss.serialize_index(self.index)
        with open(path, "wb") as f:
            pickle.dump(
                {
                    "faiss_bytes": faiss_index_bytes,
                    "embeddings": self.embeddings,
                    "articles": self.articles,
                    "model_name": self.model_name,
                },
                f,
            )
        logger.info(f"FAISS index saved to {path}")

    def _load_from_disk(self, path: str) -> None:
        """Deserialize the FAISS index and metadata from disk."""
        with open(path, "rb") as f:
            data = pickle.load(f)

        self.index = faiss.deserialize_index(data["faiss_bytes"])
        self.embeddings = data["embeddings"]
        self.articles = data["articles"]
        self._loaded = True
        logger.info(f"FAISS index loaded: {self.index.ntotal} vectors")

    def search(
        self,
        query: str,
        top_k: int = 3,
        category_filter: Optional[str] = None,
    ) -> List[Dict[str, Any]]:
        """
        Semantic search over the knowledge base.

        Args:
            query: Natural language query
            top_k: Number of results to return
            category_filter: If set, only return results from this category
                             (basics, portfolio, market, goals, tax, news)

        Returns:
            List of article dicts with added 'score' field, sorted by relevance
        """
        if not self._loaded:
            self.build_index()

        self._load_encoder()

        # Encode query
        query_embedding = self.encoder.encode(
            [query],
            normalize_embeddings=True,
        ).astype(np.float32)

        # Search the full index
        search_k = min(top_k * 4, len(self.articles))  # Over-fetch for filtering
        scores, indices = self.index.search(query_embedding, search_k)

        results = []
        for score, idx in zip(scores[0], indices[0]):
            if idx == -1:
                continue
            article = dict(self.articles[idx])
            article["score"] = float(score)

            if category_filter and article.get("category") != category_filter:
                continue

            results.append(article)
            if len(results) >= top_k:
                break

        return results

    def format_context(self, results: List[Dict[str, Any]]) -> str:
        """Format search results into a readable context string for the LLM."""
        if not results:
            return "No relevant knowledge base articles found."

        parts = ["=== Relevant Financial Knowledge ===\n"]
        for i, article in enumerate(results, 1):
            parts.append(
                f"[{i}] {article['title']} (Category: {article['category']})\n"
                f"{article['content']}\n"
            )

        return "\n".join(parts)

"""
Core LLM client setup using Anthropic Claude.
"""
import os
import anthropic
from src.utils.helpers import get_env
from typing import Optional
import yaml


def load_config() -> dict:
    """Load configuration from config.yaml."""
    config_path = os.path.join(os.path.dirname(__file__), "..", "..", "config.yaml")
    config_path = os.path.abspath(config_path)
    if os.path.exists(config_path):
        with open(config_path, "r") as f:
            return yaml.safe_load(f)
    return {}


def get_claude_client() -> anthropic.Anthropic:
    """Create and return an Anthropic Claude client."""
    api_key = get_env("ANTHROPIC_API_KEY")
    if not api_key:
        raise ValueError(
            "ANTHROPIC_API_KEY not set. Please set it in your .env file, Streamlit secrets, or environment."
        )
    return anthropic.Anthropic(api_key=api_key)


def call_claude(
    client: anthropic.Anthropic,
    system_prompt: str,
    messages: list,
    model: Optional[str] = None,
    max_tokens: int = 2000,
    temperature: float = 0.7,
) -> str:
    """
    Make a call to Claude and return the response text.

    Args:
        client: Anthropic client instance
        system_prompt: System prompt for the agent
        messages: List of message dicts with 'role' and 'content'
        model: Model override (defaults to config value)
        max_tokens: Maximum tokens in response
        temperature: Sampling temperature

    Returns:
        Response text from Claude
    """
    config = load_config()
    llm_config = config.get("llm", {})

    if model is None:
        model = llm_config.get("model", "claude-sonnet-4-6")

    # Convert messages to Anthropic format
    anthropic_messages = []
    for msg in messages:
        role = msg.get("role", "user")
        content = msg.get("content", "")
        # Anthropic only accepts 'user' and 'assistant' roles
        if role in ("user", "assistant"):
            anthropic_messages.append({"role": role, "content": content})

    try:
        response = client.messages.create(
            model=model,
            max_tokens=max_tokens,
            system=system_prompt,
            messages=anthropic_messages,
        )
        return response.content[0].text
    except anthropic.APIError as e:
        return f"Error communicating with Claude: {str(e)}"
    except Exception as e:
        return f"Unexpected error: {str(e)}"

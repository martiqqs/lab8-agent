import os
from dataclasses import dataclass

from dotenv import load_dotenv

OPENROUTER_BASE_URL = "https://openrouter.ai/api/v1"
DEFAULT_MODEL = "openrouter/free"


@dataclass(frozen=True)
class Settings:
    api_key: str
    model: str
    base_url: str = OPENROUTER_BASE_URL


def load_settings() -> Settings:
    """Read OpenRouter settings from environment variables (.env file)."""
    load_dotenv()
    api_key = os.getenv("OPENROUTER_API_KEY", "")
    if not api_key:
        raise RuntimeError(
            "OPENROUTER_API_KEY is not set. Create a .env file (see .env.example)."
        )
    model = os.getenv("OPENROUTER_MODEL") or DEFAULT_MODEL
    return Settings(api_key=api_key, model=model)

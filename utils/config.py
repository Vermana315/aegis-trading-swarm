"""Configuration loading from environment variables."""

import os
from dataclasses import dataclass

from dotenv import load_dotenv


@dataclass
class Settings:
    """Application settings resolved from environment variables."""

    gemini_api_key: str
    coingecko_base_url: str


def load_settings() -> Settings:
    """Load and validate required environment variables."""
    load_dotenv()

    gemini_api_key = os.getenv("GEMINI_API_KEY", "").strip()
    coingecko_base_url = os.getenv("COINGECKO_BASE_URL", "https://api.coingecko.com/api/v3").strip()

    return Settings(
        gemini_api_key=gemini_api_key,
        coingecko_base_url=coingecko_base_url,
    )

"""Loads settings for the chosen environment (ENV=qa|staging), with OS variables winning."""

import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv

CONFIG_DIR = Path(__file__).parent


@dataclass(frozen=True)
class Settings:
    env: str
    base_url: str
    api_base_url: str
    default_timeout_ms: int
    api_user: str
    api_password: str


def load_settings() -> Settings:
    env = os.getenv("ENV", "qa")
    env_file = CONFIG_DIR / f"{env}.env"
    if not env_file.exists():
        raise FileNotFoundError(f"No config for ENV={env}: {env_file}")
    load_dotenv(env_file, override=False)
    return Settings(
        env=env,
        base_url=os.environ["BASE_URL"],
        api_base_url=os.environ["API_BASE_URL"],
        default_timeout_ms=int(os.getenv("DEFAULT_TIMEOUT_MS", "10000")),
        # Restful Booker's public demo credentials; override with secrets in CI
        api_user=os.getenv("API_USER", "admin"),
        api_password=os.getenv("API_PASSWORD", "password123"),
    )

"""Configuration loaded from environment variables / .env file."""

from __future__ import annotations

import os
import re
import sys
from dataclasses import dataclass

from dotenv import load_dotenv

load_dotenv()

# BotFather's rules for a Mini App's "Short name": lowercase letters, digits,
# underscores; 3-32 characters.
_SHORT_NAME_PATTERN = re.compile(r"^[a-z0-9_]{3,32}$")


class ConfigError(RuntimeError):
    """Raised when required configuration is missing or invalid."""


@dataclass(frozen=True)
class Settings:
    bot_token: str
    mini_app_short_name: str
    business_name: str
    website: str
    email: str
    phone: str
    log_level: str


def _require(name: str) -> str:
    value = os.getenv(name, "").strip()
    if not value:
        raise ConfigError(f"Missing required environment variable: {name}")
    return value


def load_settings() -> Settings:
    token = _require("BOT_TOKEN")
    if ":" not in token:
        raise ConfigError("BOT_TOKEN does not look like a valid Telegram bot token.")

    short_name = _require("MINI_APP_SHORT_NAME")
    if not _SHORT_NAME_PATTERN.match(short_name):
        raise ConfigError(
            "MINI_APP_SHORT_NAME must match the Short name you set in BotFather for "
            "this Mini App: lowercase letters, digits and underscores only, 3-32 "
            f"characters. Got: {short_name!r}"
        )

    return Settings(
        bot_token=token,
        mini_app_short_name=short_name,
        business_name=os.getenv("BUSINESS_NAME", "Welcome To Exchange Reset Portal").strip(),
        website=os.getenv("BUSINESS_WEBSITE", "").strip(),
        email=os.getenv("BUSINESS_EMAIL", "").strip(),
        phone=os.getenv("BUSINESS_PHONE", "").strip(),
        log_level=os.getenv("LOG_LEVEL", "INFO").strip().upper(),
    )


def load_settings_or_exit() -> Settings:
    try:
        return load_settings()
    except ConfigError as exc:
        print(f"Configuration error: {exc}", file=sys.stderr)
        print("Copy .env.example to .env and fill in the values.", file=sys.stderr)
        sys.exit(1)

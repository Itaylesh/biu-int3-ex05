"""Configuration: paths, mode detection, and LLM provider settings."""

from __future__ import annotations

import os
from dataclasses import dataclass
from enum import Enum
from pathlib import Path

from dotenv import load_dotenv

# Project root is one level above src/
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_BRIEF_PATH = PROJECT_ROOT / "inputs" / "campaign_brief.md"
DEFAULT_OUTPUT_PATH = PROJECT_ROOT / "outputs" / "campaign_package.md"

load_dotenv(PROJECT_ROOT / ".env")


class RunMode(str, Enum):
    """Execution mode for the marketing crew."""

    AUTO = "auto"
    LLM = "llm"
    DEMO = "demo"


class LLMProvider(str, Enum):
    """Supported free-tier LLM providers."""

    GEMINI = "gemini"
    GROQ = "groq"


@dataclass(frozen=True)
class AppConfig:
    """Resolved application configuration."""

    mode: RunMode
    provider: LLMProvider
    brief_path: Path
    output_path: Path
    gemini_api_key: str | None
    groq_api_key: str | None
    gemini_model: str
    groq_model: str


def _has_api_key(provider: LLMProvider) -> bool:
    if provider == LLMProvider.GEMINI:
        return bool(os.getenv("GEMINI_API_KEY", "").strip())
    return bool(os.getenv("GROQ_API_KEY", "").strip())


def resolve_mode(requested: str | RunMode) -> RunMode:
    """Resolve the effective run mode (auto falls back to demo when no key)."""
    mode = RunMode(requested) if isinstance(requested, str) else requested
    env_mode = os.getenv("CREW_MODE", "auto").strip().lower()
    if mode == RunMode.AUTO and requested == RunMode.AUTO:
        mode = RunMode(env_mode) if env_mode in RunMode._value2member_map_ else RunMode.AUTO

    if mode == RunMode.AUTO:
        provider = resolve_provider()
        return RunMode.LLM if _has_api_key(provider) else RunMode.DEMO
    return mode


def resolve_provider() -> LLMProvider:
    """Return the configured LLM provider (Gemini default)."""
    raw = os.getenv("LLM_PROVIDER", "gemini").strip().lower()
    if raw == LLMProvider.GROQ.value:
        return LLMProvider.GROQ
    return LLMProvider.GEMINI


def build_config(
    mode: str | RunMode = RunMode.AUTO,
    brief_path: Path | str | None = None,
    output_path: Path | str | None = None,
) -> AppConfig:
    """Build a fully resolved AppConfig from CLI args and environment."""
    provider = resolve_provider()
    resolved_mode = resolve_mode(mode)

    return AppConfig(
        mode=resolved_mode,
        provider=provider,
        brief_path=Path(brief_path) if brief_path else DEFAULT_BRIEF_PATH,
        output_path=Path(output_path) if output_path else DEFAULT_OUTPUT_PATH,
        gemini_api_key=os.getenv("GEMINI_API_KEY", "").strip() or None,
        groq_api_key=os.getenv("GROQ_API_KEY", "").strip() or None,
        gemini_model=os.getenv("GEMINI_MODEL", "gemini/gemini-2.0-flash").strip(),
        groq_model=os.getenv("GROQ_MODEL", "groq/llama-3.3-70b-versatile").strip(),
    )


def read_brief(path: Path) -> str:
    """Read the campaign brief from disk."""
    if not path.exists():
        raise FileNotFoundError(f"Campaign brief not found: {path}")
    return path.read_text(encoding="utf-8").strip()

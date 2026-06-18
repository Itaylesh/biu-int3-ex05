"""LLM provider selection: real free-tier LLM or deterministic MockLLM."""

from __future__ import annotations

from typing import Any

from crewai import LLM

from src.config import AppConfig, LLMProvider, RunMode
from src.mock_llm import MockLLM


def build_llm(config: AppConfig) -> Any:
    """
    Return the LLM instance for the resolved run mode.

    - demo: MockLLM (no API key, deterministic)
    - llm: CrewAI LLM via LiteLLM (Gemini default, Groq alternative)
    """
    if config.mode == RunMode.DEMO:
        return MockLLM(model="mock/demo-llm", temperature=0.0)

    if config.mode == RunMode.LLM:
        return _build_real_llm(config)

    raise ValueError(f"Unsupported mode: {config.mode}")


def _build_real_llm(config: AppConfig) -> LLM:
    """Build a real provider LLM; keys come from environment only."""
    if config.provider == LLMProvider.GEMINI:
        if not config.gemini_api_key:
            raise ValueError(
                "LLM mode requires GEMINI_API_KEY in .env (or use --mode demo). "
                "Get a free-tier key from Google AI Studio."
            )
        return LLM(
            model=config.gemini_model,
            api_key=config.gemini_api_key,
            temperature=0.7,
        )

    if not config.groq_api_key:
        raise ValueError(
            "LLM mode with Groq requires GROQ_API_KEY in .env (or use --mode demo). "
            "Get a free-tier key from the Groq Console."
        )
    return LLM(
        model=config.groq_model,
        api_key=config.groq_api_key,
        temperature=0.7,
    )


def describe_llm_setup(config: AppConfig) -> str:
    """Human-readable description of the active LLM setup."""
    if config.mode == RunMode.DEMO:
        return "Demo mode: MockLLM (deterministic, no API key required)"
    if config.provider == LLMProvider.GEMINI:
        return f"LLM mode: Gemini ({config.gemini_model})"
    return f"LLM mode: Groq ({config.groq_model})"

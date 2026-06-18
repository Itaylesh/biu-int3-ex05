#!/usr/bin/env python3
"""
AI Marketing Campaign Crew - single terminal entrypoint.

Group code: biu-int3

Usage:
  python main.py                  # auto: LLM if key present, else demo
  python main.py --mode demo      # no API key required
  python main.py --mode llm       # requires free-tier provider key in .env
  python main.py --brief inputs/campaign_brief.md
"""

from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

# Disable CrewAI first-run tracing prompt for non-interactive assignment runs
os.environ.setdefault("CREWAI_TRACING_ENABLED", "false")

# Ensure project root is on sys.path when run as `python main.py`
PROJECT_ROOT = Path(__file__).resolve().parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.config import RunMode, build_config
from src.crew import run_marketing_crew_with_fallback
from src.llm_provider import describe_llm_setup


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="AI Marketing Campaign Crew (CrewAI) - group biu-int3",
    )
    parser.add_argument(
        "--mode",
        choices=[m.value for m in RunMode],
        default=RunMode.AUTO.value,
        help="Execution mode: auto (default), demo (no API key), or llm (free-tier provider)",
    )
    parser.add_argument(
        "--brief",
        type=Path,
        default=None,
        help="Path to campaign brief file (default: inputs/campaign_brief.md)",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=None,
        help="Path for final output file (default: outputs/campaign_package.md)",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    config = build_config(mode=args.mode, brief_path=args.brief, output_path=args.output)

    if config.mode == RunMode.LLM:
        provider = config.provider.value
        has_key = (
            config.gemini_api_key if provider == "gemini" else config.groq_api_key
        )
        if not has_key:
            print(
                f"Error: --mode llm requires a {provider.upper()} API key in .env.\n"
                "Set GEMINI_API_KEY or GROQ_API_KEY, or run without a key:\n"
                "  python main.py --mode demo\n",
                file=sys.stderr,
            )
            return 1

    print(f"Resolved mode: {config.mode.value}")
    print(describe_llm_setup(config))
    print(f"Brief: {config.brief_path}")
    print(f"Output: {config.output_path}\n")

    try:
        _, output_path = run_marketing_crew_with_fallback(config)
    except FileNotFoundError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    except Exception as exc:
        print(f"Fatal error: {exc}", file=sys.stderr)
        return 1

    print("\n" + "=" * 72)
    print("SUCCESS: Marketing campaign package generated.")
    print(f"Output file: {output_path}")
    print("=" * 72 + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

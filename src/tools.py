"""Local conceptual tools for agents (no external integrations)."""

from __future__ import annotations

from pathlib import Path

from crewai.tools import tool


@tool("BriefReader")
def brief_reader(brief_path: str) -> str:
    """
    Read and return the campaign brief from a local Markdown/text file.
    Used by the Marketing Strategist to parse the input brief.
    """
    path = Path(brief_path)
    if not path.exists():
        return f"Error: brief file not found at {brief_path}"
    return path.read_text(encoding="utf-8").strip()


@tool("QAChecklist")
def qa_checklist(section_name: str) -> str:
    """
    Return a brand/QA checklist for reviewing a campaign section.
    Used by the Brand / QA Reviewer agent.
    """
    checklist = {
        "strategy": [
            "Is positioning clear and differentiated?",
            "Is the target audience specific enough?",
            "Is the core message one sharp sentence?",
        ],
        "social": [
            "Do posts reflect the core message?",
            "Is tone professional and credible for B2B?",
            "Is there a clear webinar CTA?",
        ],
        "email": [
            "Does the sequence align with strategy?",
            "Are subject lines compelling?",
            "Is the CTA consistent across emails?",
        ],
        "landing": [
            "Is the hero headline outcome-focused?",
            "Are value props distinct and credible?",
            "Are primary and secondary CTAs clear?",
        ],
        "final": [
            "Is messaging consistent across all assets?",
            "Are CTAs aligned (webinar primary, trial secondary)?",
            "Are claims credible and not hype-driven?",
        ],
    }
    items = checklist.get(section_name.lower(), checklist["final"])
    lines = "\n".join(f"- {item}" for item in items)
    return f"QA checklist for '{section_name}':\n{lines}"


@tool("MarkdownWriter")
def markdown_writer(section_title: str, content: str) -> str:
    """
    Format a section as Markdown for the final campaign package.
    Used by the Brand / QA Reviewer when assembling output.
    """
    return f"## {section_title}\n\n{content.strip()}\n"

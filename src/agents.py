"""CrewAI agent definitions for the AI Marketing Campaign Crew."""

from __future__ import annotations

from typing import Any

from crewai import Agent

from src.tools import brief_reader, markdown_writer, qa_checklist


def build_agents(llm: Any) -> dict[str, Agent]:
    """
    Create the five specialized marketing agents.

    Each agent has role, goal, backstory, documented tools, and a distinct responsibility.
    """
    strategist = Agent(
        role="Marketing Strategist",
        goal=(
            "Convert the campaign brief into a clear campaign strategy with positioning, "
            "target audience, core message, and campaign pillars."
        ),
        backstory=(
            "You are a senior B2B SaaS marketing strategist who has launched dozens of "
            "product and webinar campaigns. You always start from a sharp positioning "
            "statement and ensure every downstream asset can trace back to one core message."
        ),
        tools=[brief_reader],
        llm=llm,
        verbose=True,
        allow_delegation=False,
    )

    social_specialist = Agent(
        role="Social Media Content Specialist",
        goal=(
            "Write LinkedIn posts that carry the core message to the target audience and "
            "drive webinar registrations."
        ),
        backstory=(
            "You are a B2B social media writer who turns strategy into scroll-stopping but "
            "credible LinkedIn posts. You never invent a new message - you amplify the "
            "strategist's positioning."
        ),
        tools=[],
        llm=llm,
        verbose=True,
        allow_delegation=False,
    )

    email_specialist = Agent(
        role="Email Campaign Specialist",
        goal=(
            "Write a multi-step email sequence aligned to the campaign strategy, "
            "optimized for webinar signups and trial conversions."
        ),
        backstory=(
            "You are a lifecycle and email marketer specialized in webinar nurture and "
            "trial conversion sequences for B2B SaaS products."
        ),
        tools=[],
        llm=llm,
        verbose=True,
        allow_delegation=False,
    )

    landing_copywriter = Agent(
        role="Landing Page Copywriter",
        goal=(
            "Write landing page copy including hero headline, value propositions, and "
            "clear primary and secondary CTAs."
        ),
        backstory=(
            "You are a conversion copywriter focused on clear, outcome-driven SaaS landing "
            "pages that turn visitors into webinar registrants and trial users."
        ),
        tools=[],
        llm=llm,
        verbose=True,
        allow_delegation=False,
    )

    brand_reviewer = Agent(
        role="Brand / QA Reviewer",
        goal=(
            "Review all campaign assets for brand consistency and assemble the final "
            "campaign package with actionable recommendations."
        ),
        backstory=(
            "You are a brand guardian and editor who ensures every asset is on-message, "
            "on-brand, and ready for human approval before launch."
        ),
        tools=[qa_checklist, markdown_writer],
        llm=llm,
        verbose=True,
        allow_delegation=False,
    )

    return {
        "strategist": strategist,
        "social": social_specialist,
        "email": email_specialist,
        "landing": landing_copywriter,
        "reviewer": brand_reviewer,
    }


# Documented tool explanations for README / assignment report alignment.
AGENT_TOOLS_DOCUMENTATION = {
    "Marketing Strategist": (
        "BriefReader (local): reads/parses the campaign brief file. "
        "No external tools; also operates on the brief passed via kickoff inputs."
    ),
    "Social Media Content Specialist": (
        "No external tools are used; the agent operates on the campaign brief and "
        "previous task context (strategy output)."
    ),
    "Email Campaign Specialist": (
        "No external tools are used; the agent operates on the campaign brief and "
        "previous task context (strategy output)."
    ),
    "Landing Page Copywriter": (
        "No external tools are used; the agent operates on the campaign brief and "
        "previous task context (strategy output)."
    ),
    "Brand / QA Reviewer": (
        "QAChecklist and MarkdownWriter (local conceptual tools): apply a consistency "
        "checklist and format the final Markdown package. No external integrations."
    ),
}

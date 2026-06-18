"""CrewAI task definitions with explicit context passing."""

from __future__ import annotations

from typing import Any

from crewai import Agent, Task


def build_tasks(agents: dict[str, Agent], brief: str) -> dict[str, Task]:
    """
    Create five tasks with explicit context dependencies.

    Context flow (visible in code):
      strategy_task  ->  social_task, email_task, landing_task
      all four       ->  qa_task
    """
    strategy_task = Task(
        description=(
            "Read the campaign brief below and produce a campaign strategy.\n\n"
            "Include: positioning, target audience, core message (one sharp sentence), "
            "campaign pillars, and primary campaign goal.\n\n"
            f"Campaign brief:\n{brief}"
        ),
        expected_output=(
            "A structured campaign strategy with positioning, target audience, core message, "
            "campaign pillars, and primary goal."
        ),
        agent=agents["strategist"],
    )

    social_task = Task(
        description=(
            "Using the campaign strategy from the previous task, write 3 LinkedIn posts "
            "for a B2B SaaS audience. Each post should reflect the core message, include "
            "a webinar CTA where appropriate, and use a professional credible tone."
        ),
        expected_output=(
            "Three LinkedIn posts labeled Post 1, Post 2, and Post 3 with hashtags where "
            "appropriate."
        ),
        agent=agents["social"],
        context=[strategy_task],
    )

    email_task = Task(
        description=(
            "Using the campaign strategy from the strategy task, write a 3-email sequence: "
            "invitation, value/reminder, and last-call with trial CTA. Include subject lines "
            "and clear CTAs aligned to the core message."
        ),
        expected_output=(
            "A three-email sequence with subject lines, body copy, and CTAs for each email."
        ),
        agent=agents["email"],
        context=[strategy_task],
    )

    landing_task = Task(
        description=(
            "Using the campaign strategy, write landing page copy: hero headline, subheadline, "
            "4 value propositions, primary CTA (webinar registration), and secondary CTA "
            "(free trial)."
        ),
        expected_output=(
            "Landing page copy with hero, subheadline, value props, and primary/secondary CTAs."
        ),
        agent=agents["landing"],
        context=[strategy_task],
    )

    qa_task = Task(
        description=(
            "Review the campaign strategy, LinkedIn posts, email sequence, and landing page "
            "copy for brand consistency, audience alignment, and CTA alignment. "
            "Assemble the FINAL complete marketing campaign package in Markdown with these "
            "sections:\n"
            "1. Campaign Strategy\n"
            "2. LinkedIn / Social Posts\n"
            "3. Email Sequence\n"
            "4. Landing Page Copy\n"
            "5. Brand & QA Review + Final Recommendations\n\n"
            "Use the QAChecklist tool where helpful. Include PASS/FAIL checks and 3-4 final "
            "recommendations."
        ),
        expected_output=(
            "The complete assembled marketing campaign package in Markdown, ready to save "
            "as the final deliverable."
        ),
        agent=agents["reviewer"],
        context=[strategy_task, social_task, email_task, landing_task],
    )

    return {
        "strategy": strategy_task,
        "social": social_task,
        "email": email_task,
        "landing": landing_task,
        "qa": qa_task,
    }


def ordered_tasks(tasks: dict[str, Task]) -> list[Task]:
    """Return tasks in sequential execution order."""
    return [
        tasks["strategy"],
        tasks["social"],
        tasks["email"],
        tasks["landing"],
        tasks["qa"],
    ]

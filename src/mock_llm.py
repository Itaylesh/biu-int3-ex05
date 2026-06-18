"""Deterministic MockLLM for demo mode (no API key required)."""

from __future__ import annotations

from typing import Any

from crewai.llms.base_llm import BaseLLM


def _message_text(messages: list[dict[str, Any]]) -> str:
    """Combine all message content into one string for pattern matching."""
    parts: list[str] = []
    for message in messages:
        content = message.get("content", "")
        if isinstance(content, str):
            parts.append(content)
    return "\n".join(parts)


def _infer_agent_role(messages: list[dict[str, Any]]) -> str:
    """
    Infer agent role from task description patterns (not brief keywords).

    Task descriptions are unique per agent, so this stays reliable in demo mode.
    """
    text = _message_text(messages).lower()

    if "assemble the final complete marketing campaign package" in text:
        return "qa"
    if "write landing page copy" in text or "hero headline" in text:
        return "landing"
    if "3-email sequence" in text or "three-email sequence" in text:
        return "email"
    if "linkedin posts" in text or "3 linkedin posts" in text:
        return "social"
    if "produce a campaign strategy" in text or "campaign pillars" in text:
        return "strategy"

    # Agent role names sometimes appear in CrewAI prompts
    if "brand / qa reviewer" in text or "brand & qa reviewer" in text:
        return "qa"
    if "landing page copywriter" in text:
        return "landing"
    if "email campaign specialist" in text:
        return "email"
    if "social media content specialist" in text:
        return "social"
    if "marketing strategist" in text:
        return "strategy"

    return "generic"


class MockLLM(BaseLLM):
    """
    Deterministic LLM substitute for demo mode.

    Returns role-aware canned text so CrewAI kickoff() runs the full orchestration
    without calling an external provider.
    """

    ROLE_ORDER = ("strategy", "social", "email", "landing", "qa")

    def __init__(self, model: str = "mock/demo-llm", temperature: float = 0.0) -> None:
        super().__init__(model=model, temperature=temperature)
        self._section_outputs: dict[str, str] = {}

    def call(
        self,
        messages: str | list[dict[str, Any]],
        tools: list[dict] | None = None,
        callbacks: list[Any] | None = None,
        available_functions: dict[str, Any] | None = None,
        **kwargs: Any,
    ) -> str | Any:
        if isinstance(messages, str):
            msg_list: list[dict[str, Any]] = [{"role": "user", "content": messages}]
        else:
            msg_list = messages

        role = _infer_agent_role(msg_list)
        if role == "generic":
            # Sequential fallback: map unknown calls to the next role in order
            for candidate in self.ROLE_ORDER:
                if candidate not in self._section_outputs:
                    role = candidate
                    break

        section = self._response_for_role(role)
        self._section_outputs[role] = section

        if role == "qa":
            return self._assemble_full_package()
        return section

    def _response_for_role(self, role: str) -> str:
        """Return deterministic section content keyed by agent role."""
        if role == "strategy":
            return """**Positioning**
PulseIQ is the AI product analytics platform that moves teams from "what happened" to
"what to do next." The launch centers on Insight Copilot, which proactively flags churn,
drop-off, and activation risks and recommends experiments to fix them.

**Target Audience**
- Heads of Product and Product Managers at B2B SaaS companies (50-500 employees)
- Growth and PLG teams responsible for activation and retention
- Secondary: data analysts supporting product teams

**Core Message**
Stop staring at dashboards. Let Insight Copilot tell you what's breaking and what to try
next - in plain English, no SQL required.

**Campaign Pillars**
1. Proactive AI alerts on churn, drop-off, and activation bottlenecks
2. Action over charts: experiment-ready recommendations
3. Accessible to the whole product team, not just analysts

**Primary Goal**
Drive webinar registrations for "From Data to Decisions with Insight Copilot" and
qualified free-trial signups."""

        if role == "social":
            return """**Post 1 - Problem**
Most product teams don't have a data problem. They have a "what do we do about it"
problem. Dashboards tell you churn went up. They don't tell you why - or what to try next.
Insight Copilot closes that gap. Join our launch webinar: "From Data to Decisions."
#ProductLed #ProductManagement #Analytics

**Post 2 - Feature spotlight**
Meet Insight Copilot. It watches your product data and proactively flags drop-offs, churn
risks, and activation bottlenecks - then suggests concrete experiments to fix them. No SQL.
Just answers. See it live at our launch webinar (Thursday, next month).

**Post 3 - Webinar CTA**
We're going live: "From Data to Decisions with Insight Copilot." 30 minutes, real product
data, real recommendations you can run this quarter. Save your seat - link in comments.
#Webinar #PLG #GrowthTeams"""

        if role == "email":
            return """**Email 1 - Invitation**
Subject: Your dashboards know what broke. Insight Copilot knows what to do.
Hi {{first_name}}, dashboards are great at "what happened" and terrible at "what next."
Insight Copilot changes that. Join our launch webinar, "From Data to Decisions."
[Save my seat]

**Email 2 - Value/reminder**
Subject: From "what happened" to "what to do next"
Hi {{first_name}}, see Insight Copilot detect a real activation drop-off and suggest an
experiment to fix it - live, in plain English, no SQL. [Register now]

**Email 3 - Last call + trial**
Subject: Last call - plus a free trial of PulseIQ
Hi {{first_name}}, the webinar starts soon. Can't make it live? Register anyway and we'll
send the recording. Start a free trial of PulseIQ. [Register] | [Start free trial]"""

        if role == "landing":
            return """**Hero headline:** From data to decisions - automatically.
**Subheadline:** Insight Copilot turns product usage data into plain-English insights and
ready-to-run experiments. Spot churn and activation risks before they cost you growth.

**Value Propositions**
- Plain-English insights - no SQL, no waiting on the data team
- Proactive AI alerts on churn, drop-off, and activation bottlenecks
- Experiment-ready recommendations, not just another dashboard
- Works alongside your existing analytics stack; fast to set up

**Primary CTA:** Register for the launch webinar
**Secondary CTA:** Start a free trial"""

        if role == "qa":
            return """**Consistency check:** PASS. Core message ("from what happened to what to do next") is
carried consistently across strategy, social, email, and landing page.

**Audience alignment:** PASS. Assets speak to Heads of Product, PMs, and growth/PLG teams.

**CTA alignment:** PASS. Webinar registration is the primary CTA; free trial is secondary.

**Final Recommendations**
1. Lead every channel with the "what to do next" promise.
2. Add one concrete proof point to the webinar (before/after activation metric).
3. A/B test Email 1 subject lines (problem-led vs. outcome-led).
4. Place the webinar CTA above the fold on the landing page.

**Status:** Campaign package approved for human review and scheduling."""

        return "Mock response for demo mode."

    def _assemble_full_package(self) -> str:
        """Assemble the final campaign package from all section outputs."""
        strategy = self._section_outputs.get("strategy", self._response_for_role("strategy"))
        social = self._section_outputs.get("social", self._response_for_role("social"))
        email = self._section_outputs.get("email", self._response_for_role("email"))
        landing = self._section_outputs.get("landing", self._response_for_role("landing"))
        qa = self._section_outputs.get("qa", self._response_for_role("qa"))

        return (
            "## 1. Campaign Strategy (Marketing Strategist)\n\n"
            f"{strategy.strip()}\n\n"
            "---\n\n"
            "## 2. LinkedIn / Social Posts (Social Media Content Specialist)\n\n"
            f"{social.strip()}\n\n"
            "---\n\n"
            "## 3. Email Sequence (Email Campaign Specialist)\n\n"
            f"{email.strip()}\n\n"
            "---\n\n"
            "## 4. Landing Page Copy (Landing Page Copywriter)\n\n"
            f"{landing.strip()}\n\n"
            "---\n\n"
            "## 5. Brand & QA Review + Final Recommendations (Brand / QA Reviewer)\n\n"
            f"{qa.strip()}\n"
        )

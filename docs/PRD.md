# PRD - AI Marketing Campaign Crew

**Group code:** biu-int3
**Project:** AI Marketing Campaign Crew (CrewAI multi-agent orchestration)

---

## 1. Product Overview

AI Marketing Campaign Crew is a command-line system that simulates a small marketing
team built from multiple specialized AI agents orchestrated with **CrewAI**. The system
receives a single marketing **campaign brief** as input and produces a complete
**marketing campaign package** as output (strategy, social posts, email sequence,
landing page copy, and a brand/QA review with final recommendations).

The project exists to demonstrate, in an academic setting, how to move an AI idea from a
"single prompt" proof-of-concept toward a structured, production-style multi-agent
workflow: clearly defined agents, tasks, a crew, a sequential process, context passing
between agents, verbose execution, and a final saved artifact.

## 2. Problem Statement

Producing a coherent marketing campaign requires several distinct skills (strategy,
social, email, web copy, brand review). A single generic LLM prompt tends to produce
shallow, inconsistent output and mixes concerns. The problem this product addresses is:

> How can we decompose a marketing campaign into specialized roles and orchestrate them
> so each role focuses on one responsibility, while later steps reuse the output of
> earlier steps to keep the campaign consistent end to end?

## 3. Target User

- **Primary (assignment context):** the course lecturer / grader, who must be able to run
  the project easily and see the CrewAI concepts in action.
- **Secondary (scenario context):** a marketing manager at a B2B SaaS company who needs a
  fast first draft of a full campaign package from a short brief.

## 4. Main Goal

Demonstrate correct, readable CrewAI orchestration of at least four (here: five)
specialized agents that collaborate sequentially to transform a campaign brief into a
complete campaign package saved to a file, runnable from one terminal command, with or
without an API key.

## 5. Input

A single campaign brief (Markdown/plain text). Example fields:

- Product / offer name
- Product category (e.g., B2B SaaS, webinar, feature launch, AI product)
- Target audience
- Key value proposition / differentiators
- Primary goal of the campaign (e.g., webinar signups, trial activations)
- Tone / brand notes
- Constraints (optional)

Default example: `inputs/campaign_brief.md` (a B2B SaaS AI analytics product brief).

## 6. Output

A single Markdown file, `outputs/campaign_package.md`, containing:

- Campaign strategy (positioning, target audience, core message)
- LinkedIn / social posts
- Email sequence (multi-step)
- Landing page copy (hero, value props, CTA)
- Brand & QA review + final recommendations

A pre-generated sample is committed as `outputs/campaign_package.example.md`.

## 7. Agent Team Structure

| # | Agent | Responsibility |
|---|-------|----------------|
| 1 | Marketing Strategist | Turn the brief into positioning, audience, and core message |
| 2 | Social Media Content Specialist | Produce LinkedIn posts from the strategy |
| 3 | Email Campaign Specialist | Write a multi-step email sequence aligned to strategy |
| 4 | Landing Page Copywriter | Write hero, value props, and CTA landing copy |
| 5 | Brand / QA Reviewer | Review all outputs for consistency and assemble final package |

Each agent has a `role`, `goal`, `backstory`, explicit `tools` documentation, and exactly
one matching `Task`.

## 8. Functional Requirements

- FR1: Implement at least 4 agents (this project implements 5), each with role, goal,
  backstory, distinct responsibility, documented tools, and a matching task.
- FR2: Use CrewAI `Agent`, `Task`, `Crew`, and `kickoff()`.
- FR3: Use `Process.sequential`.
- FR4: Pass context from earlier tasks to later tasks via CrewAI `context=[...]`.
- FR5: Enable `verbose=True` so execution is visible in the terminal.
- FR6: Read the campaign brief from an input file.
- FR7: Write the final campaign package to `outputs/campaign_package.md`.
- FR8: Support two modes:
  - **LLM mode** using a free-tier provider (Gemini default, Groq alternative), key from
    environment variables only.
  - **Demo mode** with no API key, using a deterministic `MockLLM`.
- FR9: Default behavior is safe: if no API key is present, run demo mode automatically.
- FR10: Runnable from one terminal command: `python main.py`
  (optionally `python main.py --mode demo` / `--mode llm`).

## 9. Non-Functional Requirements

- NFR1: No API keys are hardcoded; only `.env.example` is committed; `.env` is gitignored.
- NFR2: No paid API and no credit card required to run the assignment demo.
- NFR3: No unnecessary external integrations (no DB, Docker, web scraping, auth, web APIs).
- NFR4: Clear, readable, well-commented code suitable for an academic submission.
- NFR5: Deterministic, repeatable output in demo mode.
- NFR6: Cross-platform Python; documented Python 3.10+ requirement (CrewAI constraint).

## 10. Success Criteria

- SC1: `python main.py` runs end to end with no API key (demo mode) and writes
  `outputs/campaign_package.md`.
- SC2: Verbose logs show the five agents executing in sequential order.
- SC3: Later agents demonstrably use earlier agents' output (context passing).
- SC4: `python main.py --mode llm` runs against a free-tier provider when a key is set.
- SC5: All required GitHub deliverables exist (README, PRD, PLAN, TODO, code, input,
  output, screenshots section).

## 11. Limitations

- Demo mode output is deterministic mock content for demonstration, not real LLM
  reasoning; it exists so the project always runs without a key.
- Free-tier LLM providers may rate-limit; provider free-tier policies may change over time.
- The campaign package is a first draft intended for human review, not final published copy.
- Quality in LLM mode depends on the chosen free-tier model.

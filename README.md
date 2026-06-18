# AI Marketing Campaign Crew

**Group code:** `biu-int3`

A multi-agent AI system built with **CrewAI** that simulates a marketing team. It takes a
single **campaign brief** as input and produces a complete **marketing campaign package**
as output: strategy, LinkedIn posts, an email sequence, landing page copy, and a brand/QA
review with final recommendations.

This repository is the assignment report. It explains the scenario, the agents, the tasks,
the CrewAI workflow, how to run the project (with or without an API key), and how the work
connects to the course concepts.

---

## Table of Contents

- [Course / Assignment Context](#course--assignment-context)
- [Why This Scenario](#why-this-scenario)
- [The Agents](#the-agents)
- [The Tasks](#the-tasks)
- [The CrewAI Workflow](#the-crewai-workflow)
- [Context Passing](#context-passing)
- [Execution Modes](#execution-modes)
- [Installation](#installation)
- [Environment Variables](#environment-variables)
- [How to Run](#how-to-run)
- [Example Input](#example-input)
- [Example Output](#example-output)
- [Screenshots](#screenshots)
- [Repository Structure](#repository-structure)
- [Lessons Learned / Connection to Course Concepts](#lessons-learned--connection-to-course-concepts)
- [Notes on Cost, Keys, and Free Tiers](#notes-on-cost-keys-and-free-tiers)

---

## Course / Assignment Context

This project is an assignment for a lesson on **AI agent orchestration** and moving from a
**proof-of-concept to production** using **CrewAI**. The assignment requires demonstrating
that we understand how to define, characterize, and orchestrate multiple AI agents - not
just produce text. Concretely, it must show:

- **Agents** with clear `role`, `goal`, `backstory`, responsibility, and tools
- **Tasks**, one per agent, connected in a logical workflow
- A **Crew** running a **sequential** process
- **`kickoff()`** to start the run
- **Context passing** between agents
- **Verbose** execution so the flow is visible
- A **final output file**
- A project runnable from **one terminal command**

## Why This Scenario

We chose **AI Marketing Campaign Crew** because marketing is a naturally multi-role,
collaborative process: strategy, social, email, web copy, and brand review are distinct
skills that nonetheless must stay consistent with one another. This makes it an ideal
showcase for orchestration:

- Each role maps cleanly to a **specialized agent** with a single responsibility.
- The output of one role is genuinely useful **context** for the next (strategy informs
  every downstream asset; QA reviews them all).
- A **sequential** process mirrors how a real marketing team actually hands off work.

It demonstrates the course concepts better than a generic single-prompt text generator,
because the value comes from **orchestration and context passing**, not one large prompt.

## The Agents

The system uses **five** specialized agents (the assignment requires at least four). Each
has an explicit `tools` definition. We deliberately avoid unnecessary external
integrations; tools are either none (the agent operates on the brief and prior task
context) or simple **local conceptual tools** that read the brief, check a QA checklist,
and write Markdown.

| # | Agent (role) | Goal | Backstory | Tools | Task |
|---|--------------|------|-----------|-------|------|
| 1 | **Marketing Strategist** | Convert the brief into positioning, target audience, core message, and campaign pillars | A senior B2B SaaS strategist who has launched dozens of campaigns and always starts from a sharp positioning statement | `BriefReader` (local): reads/parses the campaign brief. No external tools. | Strategy Task |
| 2 | **Social Media Content Specialist** | Write LinkedIn posts that carry the core message to the target audience | A B2B social writer who turns strategy into scroll-stopping, credible posts | None - operates on the campaign brief and the strategy task context. | Social Task |
| 3 | **Email Campaign Specialist** | Write a multi-step email sequence aligned to the strategy | A lifecycle/email marketer specialized in webinar and trial nurture sequences | None - operates on the campaign brief and the strategy task context. | Email Task |
| 4 | **Landing Page Copywriter** | Write hero, value propositions, and CTAs for the landing page | A conversion copywriter focused on clear, outcome-driven SaaS landing pages | None - operates on the campaign brief and the strategy task context. | Landing Page Task |
| 5 | **Brand / QA Reviewer** | Review all assets for consistency and assemble the final package with recommendations | A brand guardian and editor who ensures every asset is on-message and on-brand | `QAChecklist` and `MarkdownWriter` (local): apply a consistency checklist and assemble Markdown. No external tools. | QA Review Task |

> **Tools note:** Per the assignment, every agent's tools are documented explicitly. Where
> an agent has "None", it means: *no external tools are used; the agent operates on the
> campaign brief and previous task context.* The local conceptual tools (`BriefReader`,
> `QAChecklist`, `MarkdownWriter`) are simple, self-contained helpers - no external APIs,
> databases, or network calls.

## The Tasks

Each agent has exactly one task. Each task defines a `description` and an
`expected_output`, and later tasks declare their dependencies via CrewAI `context`:

1. **Strategy Task** - reads the brief; outputs positioning, audience, core message, pillars.
2. **Social Task** - `context = [Strategy Task]`; outputs LinkedIn posts.
3. **Email Task** - `context = [Strategy Task]`; outputs a multi-step email sequence.
4. **Landing Page Task** - `context = [Strategy Task]`; outputs hero/value props/CTA.
5. **QA Review Task** - `context = [Strategy, Social, Email, Landing]`; reviews everything
   and outputs the final assembled campaign package.

## The CrewAI Workflow

The crew runs as a **sequential process** with **verbose** logging:

```python
crew = Crew(
    agents=[strategist, social, email, landing, reviewer],
    tasks=[strategy_task, social_task, email_task, landing_task, qa_task],
    process=Process.sequential,
    verbose=True,
)
result = crew.kickoff(inputs={"brief": brief_text})
```

```mermaid
flowchart TD
    brief["Campaign brief (inputs/campaign_brief.md)"] --> strategy["Strategy Task - Marketing Strategist"]
    strategy --> social["Social Task - Social Media Specialist"]
    strategy --> email["Email Task - Email Specialist"]
    strategy --> landing["Landing Page Task - Copywriter"]
    social --> qa["QA Review Task - Brand/QA Reviewer"]
    email --> qa
    landing --> qa
    strategy --> qa
    qa --> out["outputs/campaign_package.md"]
```

## Context Passing

Context passing is made **explicit in the code** so it is easy to see how outputs flow
from one agent to the next. Downstream tasks list their upstream tasks in `context=[...]`:

- The social, email, and landing tasks each receive the **strategy task** output, so every
  asset is built on the same positioning and core message.
- The QA task receives **all four** prior outputs, so the reviewer can check consistency
  across the whole campaign and assemble the final package.

This is the heart of the assignment: the campaign is coherent because agents **share
context**, not because one giant prompt did everything.

## Execution Modes

The project ships with **two modes**, selected by `--mode {auto,llm,demo}` (default `auto`):

### Demo mode (no API key) - the safe default fallback
- Runs with **no API key** and **no cost**.
- Uses a deterministic `MockLLM` (a subclass of CrewAI's `BaseLLM`) that returns
  role-aware canned text.
- Crucially, it still runs the **real CrewAI orchestration**: real `Agent`, `Task`,
  `Crew`, `Process.sequential`, `kickoff()`, `context` passing, and `verbose=True`.
- This guarantees the lecturer can always run the project, even without configuring a key.

### LLM mode (free-tier provider)
- Uses a real LLM from a **free-tier provider**: **Google Gemini (default)** or **Groq
  (alternative)**.
- The API key is read **only from environment variables** (never hardcoded, never committed).
- Recommended for seeing genuine, varied LLM output.

### Safe default behavior
In `auto` mode, the app uses **LLM mode if an API key is detected**, otherwise it
automatically falls back to **demo mode**. So `python main.py` always works.

### Compatibility fallback
The primary implementation uses **real CrewAI + `MockLLM`**. If `MockLLM(BaseLLM)` is not
reliable with the installed CrewAI version, the project falls back to a deterministic
runner that preserves the same Agent/Task/Crew/kickoff structure and conceptual flow. The
main path is genuine CrewAI; this fallback only exists so the demo never fails to run.

## Installation

> **Python version:** CrewAI requires **Python 3.10+**. If your default Python is older
> (e.g., 3.9), install a newer version first.

### 1. Get Python 3.10+ (if needed)

macOS (Homebrew):

```bash
brew install python@3.12
```

Or with `uv` (fast, manages Python and venvs):

```bash
# install uv: https://docs.astral.sh/uv/
uv python install 3.12
```

### 2. Create and activate a virtual environment

```bash
python3.12 -m venv .venv
source .venv/bin/activate      # macOS/Linux
# .venv\Scripts\activate       # Windows (PowerShell)
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

## Environment Variables

Environment variables are **only** needed for **LLM mode**. Copy the example file and add
your key:

```bash
cp .env.example .env
```

Then edit `.env`. For **Gemini (default)**:

```env
CREW_MODE=llm
LLM_PROVIDER=gemini
GEMINI_API_KEY=your_free_tier_key_here
GEMINI_MODEL=gemini/gemini-2.0-flash
```

For **Groq (alternative)**:

```env
CREW_MODE=llm
LLM_PROVIDER=groq
GROQ_API_KEY=your_free_tier_key_here
GROQ_MODEL=groq/llama-3.3-70b-versatile
```

- Get a Gemini key from Google AI Studio.
- Get a Groq key from the Groq Console.
- **Never commit `.env`.** Only `.env.example` is committed (and contains no real keys).

## How to Run

From one terminal:

```bash
# Default: auto mode (LLM if a key is set, otherwise demo). Always works.
python main.py

# Force demo mode (no API key required)
python main.py --mode demo

# Force LLM mode (requires a configured free-tier key)
python main.py --mode llm

# Optional: use a different brief file
python main.py --brief inputs/campaign_brief.md
```

The run prints **verbose** CrewAI logs showing the five agents executing in sequence, and
writes the final package to `outputs/campaign_package.md`.

## Example Input

See [`inputs/campaign_brief.md`](inputs/campaign_brief.md). It describes **PulseIQ**, a
B2B SaaS AI product-analytics platform launching an "Insight Copilot" feature with a webinar.

## Example Output

A pre-generated sample is committed at
[`outputs/campaign_package.example.md`](outputs/campaign_package.example.md). Running the
project regenerates [`outputs/campaign_package.md`](outputs/campaign_package.md) with the
same structure: strategy, social posts, email sequence, landing page copy, and the brand/QA
review with recommendations.

## Screenshots

Screenshots proving execution are in [`screenshots/`](screenshots/):

| Screenshot | What it proves |
|------------|----------------|
| `screenshots/01-run-verbose.png` | Successful demo-mode run summary (mode, agents, output path) |
| `screenshots/03-output-file.png` | Generated `outputs/campaign_package.md` with all five sections |

### Run summary (demo mode)

![Demo mode run summary](screenshots/01-run-verbose.png)

### Generated output file

![Campaign package output](screenshots/03-output-file.png)

See [`screenshots/README.md`](screenshots/README.md) for additional capture notes.

## Repository Structure

```
ai-marketing-campaign-crew/
├── README.md                          # this report
├── requirements.txt
├── .env.example                       # provider keys + CREW_MODE (no real secrets)
├── .gitignore
├── main.py                            # single terminal entrypoint
├── docs/
│   ├── PRD.md                         # product requirements
│   ├── PLAN.md                        # implementation plan
│   └── TODO.md                        # work checklist
├── src/
│   ├── __init__.py
│   ├── config.py                      # mode detection, paths, model names
│   ├── llm_provider.py                # build real LLM or MockLLM
│   ├── mock_llm.py                    # deterministic MockLLM(BaseLLM)
│   ├── tools.py                       # local conceptual tools
│   ├── agents.py                      # 5 agent definitions
│   ├── tasks.py                       # 5 task definitions (context chained)
│   └── crew.py                        # assemble crew, kickoff, write output
├── inputs/
│   └── campaign_brief.md              # example B2B SaaS brief
├── outputs/
│   └── campaign_package.example.md    # committed sample output
└── screenshots/
    └── README.md                      # screenshot instructions / placeholders
```

## Lessons Learned / Connection to Course Concepts

- **From POC to production:** A single prompt can draft a post, but a real campaign needs
  structure. Decomposing the work into agents with single responsibilities made the system
  easier to reason about, extend, and review - the core "POC to production" idea.
- **Agents need character:** Giving each agent a precise `role`, `goal`, and `backstory`
  meaningfully shaped its output and kept it in its lane. Vague agents produce vague work.
- **Context passing is the point:** The campaign is coherent because downstream agents
  consume upstream outputs via `context=[...]`. This is what separates orchestration from
  running five independent prompts.
- **Sequential process mirrors real teams:** Strategy first, then assets, then QA - the
  `Process.sequential` order matches how a marketing team actually hands off work.
- **Verbose mode aids understanding and debugging:** Seeing each agent "think" and act in
  the terminal made the orchestration tangible and easy to validate.
- **Design for reproducibility:** Demo mode (deterministic `MockLLM`) ensures the project
  always runs for evaluation, while LLM mode shows real model behavior - separating
  "does the orchestration work" from "how good is the model".

## Notes on Cost, Keys, and Free Tiers

- **No paid API and no credit card are required** to run this assignment: demo mode runs
  fully offline, and the documented providers offer free-tier access.
- At the time of writing, **Gemini and Groq provide free-tier access suitable for academic
  demos. Provider policies may change**, and free tiers may have rate limits - this is not
  a promise of permanent free access.
- **API keys are never hardcoded and never committed.** Only `.env.example` is in the repo;
  your real key goes in `.env`, which is git-ignored.

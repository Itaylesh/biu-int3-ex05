# PLAN - AI Marketing Campaign Crew

**Group code:** biu-int3

This document describes the implementation approach, architecture, file structure, agent
and task workflows, execution flow, development phases, and the testing/validation plan.

---

## 1. Implementation Approach

Build a single-command CrewAI application that orchestrates five specialized marketing
agents in a sequential workflow. The same orchestration runs in two modes:

- **LLM mode** - a real free-tier provider LLM (Gemini default, Groq alternative) via
  CrewAI's LiteLLM-backed `LLM` class. The API key is read only from environment variables.
- **Demo mode** - a deterministic `MockLLM` (subclass of CrewAI's `BaseLLM`) that returns
  role-aware canned text, so `crew.kickoff()` executes the identical CrewAI flow with no
  API key and no cost.

The mode is selected by `--mode {auto,llm,demo}`. In `auto` (the default), the app uses
LLM mode if an API key is detected, otherwise it falls back to demo mode. This makes
`python main.py` safe to run anywhere.

**Compatibility fallback:** the primary implementation uses real CrewAI + `MockLLM`. If
`MockLLM(BaseLLM)` is not reliable with the installed CrewAI version, a deterministic
fallback runner preserves the same Agent/Task/Crew/kickoff structure and conceptual flow;
this is documented in the README. The goal is to keep the main path on genuine CrewAI.

## 2. Project Architecture

```
campaign brief (inputs/campaign_brief.md)
        |
        v
   main.py  --(--mode, --brief)-->  src/config.py (mode + paths)
        |
        v
 src/llm_provider.py  -->  real LLM (Gemini/Groq)  OR  src/mock_llm.py (MockLLM)
        |
        v
 src/agents.py (5 agents) + src/tasks.py (5 tasks, context chained)
        |
        v
 src/crew.py  ->  Crew(process=sequential, verbose=True).kickoff(inputs=brief)
        |
        v
 outputs/campaign_package.md
```

## 3. File Structure

```
ai-marketing-campaign-crew/
├── README.md                          # detailed assignment report
├── requirements.txt
├── .env.example                       # provider keys + CREW_MODE (no real secrets)
├── .gitignore                         # ignores .env, venv, __pycache__, etc.
├── main.py                            # single terminal entrypoint
├── docs/
│   ├── PRD.md
│   ├── PLAN.md
│   └── TODO.md
├── src/
│   ├── __init__.py
│   ├── config.py                      # mode detection, paths, model names
│   ├── llm_provider.py                # build real LLM or MockLLM
│   ├── mock_llm.py                    # deterministic MockLLM(BaseLLM)
│   ├── tools.py                       # local conceptual tools (BriefReader, etc.)
│   ├── agents.py                      # 5 agent definitions
│   ├── tasks.py                       # 5 task definitions (context chained)
│   └── crew.py                        # assemble crew, kickoff, write output
├── inputs/
│   └── campaign_brief.md              # example B2B SaaS brief
├── outputs/
│   └── campaign_package.example.md    # committed sample output
└── screenshots/
    └── README.md                      # instructions + placeholders for screenshots
```

## 4. Agent Workflow

Five specialized agents, each with role / goal / backstory / documented tools and one task:

1. **Marketing Strategist** - reads the brief, defines positioning, target audience, core
   message, and campaign pillars.
2. **Social Media Content Specialist** - uses the strategy to write LinkedIn posts.
3. **Email Campaign Specialist** - uses the strategy to write a multi-step email sequence.
4. **Landing Page Copywriter** - uses the strategy to write hero, value props, and CTA.
5. **Brand / QA Reviewer** - reviews strategy + social + email + landing for consistency
   and assembles the final package with recommendations.

## 5. Task Workflow (Context Passing)

CrewAI `context=[...]` makes dependencies explicit and visible in code:

- `strategy_task` (no context; reads brief)
- `social_task` (context = [strategy_task])
- `email_task` (context = [strategy_task])
- `landing_task` (context = [strategy_task])
- `qa_task` (context = [strategy_task, social_task, email_task, landing_task])

The QA task's output is the final assembled campaign package.

## 6. Execution Flow

```mermaid
flowchart TD
    run["python main.py [--mode] [--brief]"] --> cfg["resolve mode + read brief"]
    cfg --> prov{"API key present / mode?"}
    prov -->|llm| real["Real LLM (Gemini/Groq)"]
    prov -->|demo| mock["MockLLM (deterministic)"]
    real --> build["build agents + tasks"]
    mock --> build
    build --> crew["Crew(process=sequential, verbose=True)"]
    crew --> kick["kickoff(inputs={brief})"]
    kick --> write["write outputs/campaign_package.md"]
```

1. Parse CLI args (`--mode`, `--brief`).
2. Resolve mode via `config.py` (auto -> llm if key, else demo).
3. Build the LLM (real or mock) via `llm_provider.py`.
4. Create agents (`agents.py`) and tasks with explicit context (`tasks.py`).
5. Build the crew (`crew.py`) with `Process.sequential` and `verbose=True`.
6. `kickoff()` with the brief passed as inputs.
7. Write the final result to `outputs/campaign_package.md` and print a summary.

## 7. Development Phases

1. **Scaffold** - directories and config files (`.gitignore`, `.env.example`,
   `requirements.txt`).
2. **Docs** - PRD, PLAN, TODO.
3. **Core code** - `config.py`, `mock_llm.py`, `llm_provider.py`, `tools.py`,
   `agents.py`, `tasks.py`, `crew.py`, `main.py`.
4. **Examples** - `inputs/campaign_brief.md`, `outputs/campaign_package.example.md`.
5. **README** - detailed assignment report.
6. **Validate** - run demo mode end to end; capture screenshots.

## 8. Testing / Validation Plan

- **Smoke test (demo mode):** `python main.py` -> confirm it exits cleanly and writes
  `outputs/campaign_package.md`.
- **Orchestration check:** confirm verbose logs show all five agents and sequential order.
- **Context check:** confirm later sections reference strategy decisions (context passing).
- **LLM mode (optional):** with a free-tier key in `.env`, `python main.py --mode llm`
  completes and writes a populated package.
- **Mode-guard check:** with no key, `python main.py --mode llm` gives a clear message and
  does not crash with an unhandled error (guidance to use demo mode).
- **Import/lint check:** all `src/` modules import cleanly.

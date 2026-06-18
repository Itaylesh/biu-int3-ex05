# TODO - AI Marketing Campaign Crew

**Group code:** biu-int3

Checklist of all required work for the assignment. Status legend: `[x]` done,
`[ ]` pending.

---

## 1. Setup

- [x] Confirm Python 3.10+ is available (CrewAI requirement; local default is 3.9.6)
- [x] Create and activate a virtual environment
- [x] Create repository directory structure (`docs/`, `src/`, `inputs/`, `outputs/`, `screenshots/`)
- [x] Add `.gitignore` (ignore `.env`, `venv/`, `__pycache__/`, etc.)
- [x] Add `.env.example` (provider keys + `CREW_MODE`, no real secrets)

## 2. CrewAI Installation

- [x] Add `crewai` to `requirements.txt`
- [x] `pip install -r requirements.txt`
- [x] Verify import works (`python -c "import crewai"`)

## 3. Agent Creation

- [x] Marketing Strategist agent (role, goal, backstory, tools, responsibility)
- [x] Social Media Content Specialist agent
- [x] Email Campaign Specialist agent
- [x] Landing Page Copywriter agent
- [x] Brand / QA Reviewer agent
- [x] Document tools for every agent (even if "no external tools")

## 4. Task Creation

- [x] Strategy task (reads brief)
- [x] Social task (context = strategy)
- [x] Email task (context = strategy)
- [x] Landing page task (context = strategy)
- [x] QA review task (context = strategy + social + email + landing)
- [x] Ensure each task has a clear description and expected_output

## 5. Crew Creation

- [x] Build `Crew` with all agents and tasks
- [x] Set `process=Process.sequential`
- [x] Set `verbose=True`
- [x] Call `kickoff(inputs={...})` with the brief

## 6. Dual-Mode + LLM

- [x] Implement `MockLLM(BaseLLM)` deterministic outputs (demo mode)
- [x] Implement real LLM provider selection (Gemini default, Groq alternative)
- [x] Implement safe default: no key -> demo mode automatically
- [x] Implement deterministic fallback runner (compatibility safety net)

## 7. Input Handling

- [x] Create `inputs/campaign_brief.md` example (B2B SaaS)
- [x] Read brief via `--brief` argument (default to example brief)

## 8. Output Handling

- [x] Write final package to `outputs/campaign_package.md`
- [x] Commit `outputs/campaign_package.example.md` sample

## 9. README Writing

- [x] Project name + group code (biu-int3)
- [x] Course/assignment context
- [x] Why this scenario was selected
- [x] Agent table (role, goal, backstory, tools, task)
- [x] Sequential workflow explanation
- [x] Context passing explanation
- [x] Demo mode explanation
- [x] LLM mode explanation (Gemini default, Groq alternative; cautious free-tier wording)
- [x] Installation instructions (incl. Python 3.10+)
- [x] Run commands
- [x] Example input + example output
- [x] Screenshots section
- [x] Repository structure
- [x] Lessons learned / connection to course concepts
- [x] Note: no paid API/credit card; keys not committed

## 10. Screenshot Capture

- [x] Run the project and screenshot the verbose execution
- [x] Screenshot the generated output file
- [x] Add screenshots to `screenshots/` and reference them in README

## 11. GitHub Submission Readiness

- [x] All required files present (README, PRD, PLAN, TODO, code, input, output, screenshots)
- [x] `.env` not committed; only `.env.example`
- [x] Project runs with `python main.py`
- [x] Final review pass

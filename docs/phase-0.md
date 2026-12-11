# Phase 0 notes

## Status
Built: repo layout, config from environment, JSON logging with a no-manuscript-text test, FastAPI `/health`, `manuscript version` CLI, Postgres in Docker Compose, CI.

Verified locally: `ruff` and 5 tests pass, `/health` answers, Postgres 16 is healthy in Docker, the Gemini model `gemini-3.5-flash-lite` replied to a test call.

Not yet verified: the first GitHub CI run (branch `phase-0-setup` is pushed; pull request not opened or merged yet).

Decisions: Gemini free key for development (see `llm-usage-plan.md`), local Ollama as fallback/privacy mode, MIT license. The laptop is weak (7.7 GB RAM, no GPU, ~10 GB free disk), so SQLite is an option if Docker proves too heavy.

## What we did and why
1. **Planned first.** Three milestones (reader, auditor, market), with evaluation and observability spread across every phase. *Why:* the full design is 6 to 12 months of work; milestones give something demoable early.
2. **Checked the machine.** Python 3.12, uv and git were present; Docker was missing; hardware is limited. *Why:* hardware decides what is realistic, and it ruled out heavy local models.
3. **Created the project with git from the start.** `.gitignore`, `.env.example`, MIT license, README. *Why:* the repo is going to GitHub, so secrets, downloaded books and caches are blocked before the first commit.
4. **Python tooling.** `pyproject.toml` with uv, `ruff` for linting, `pytest` for tests. *Why:* one command (`uv sync`) rebuilds the environment on any machine.
5. **Config and logging.** `config.py` reads settings from the environment and hides secrets; JSON logs with a test that fails if manuscript text appears in a log line. *Why:* the design promises raw text is never stored or leaked, so a test enforces it from day one.
6. **Tiny API and CLI.** `/health` and `manuscript version`. *Why:* they prove the app starts and can be called; later phases add one command each.
7. **Postgres in Docker Compose.** Installed Docker Desktop and WSL2. *Why:* the design stores characters, scenes and reports in Postgres, and Docker makes every machine run the same database.
8. **LLM setup.** Gemini free key in the git-ignored `.env`, plus a usage plan (which model does which job, caching, rate limits). *Why:* free quotas are limited and can change; limits in the plan are unverified.
9. **CI.** A GitHub Actions file runs `ruff` and `pytest` on every push. *Why:* it catches broken code automatically.
10. **Notes and backlog.** `BACKLOG.md`, these notes, a memory note. *Why:* nothing is dropped and any session can resume.
11. **Branch, commit and push.** Commit `f7d2891` on `phase-0-setup`, no secrets in it. *Why:* branch plus pull request is the normal review workflow.

## What I learned: linting
Linting is an automatic check of code that catches likely mistakes and style problems **without running the code**. Think of it as a spell-checker for programming.

- **What it catches:** unused imports or variables, names used but never defined (a typo that would crash later), messy formatting such as imports in the wrong order or lines that are too long, and risky patterns such as a surprising default value in a function.
- **Why use it:** it finds bugs early, keeps the code consistent for anyone reading the repo (including portfolio viewers), and runs in CI so messy or broken code can't be merged unnoticed.
- **In this project:** the tool is `ruff`, run with `uv run ruff check .`. Rules live in `pyproject.toml` under `[tool.ruff]`: error checks (E, F), import order (I), likely bugs (B), modern Python style (UP), line length 100. It passed on all Phase 0 code.
- **Linting vs testing:** a linter reads the code and checks it against rules; a test runs the code and checks what it does. We want both.
- **Handy command:** `uv run ruff check . --fix` fixes simple issues automatically.

## What surprised me
- **Linting.** I did not know code could be checked for mistakes and style without running it. It was new to me today.
- **The Python tooling setup.** `pyproject.toml`, uv, ruff and pytest each have their own settings, and getting them to work together took more thought than I expected.
- **The effort a skeleton takes.** Phase 0 has no AI in it, yet it needed the layout, config, logging, a database, CI, git rules and docs before any real feature. A solid base is real work.

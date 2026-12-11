# Phase 0 notes

Built: repo layout, config from environment, JSON logging with a no-manuscript-text test, FastAPI `/health`, `manuscript version` CLI, Postgres in Docker Compose, CI.

Not yet verified: `docker compose up`. Docker Desktop is installed but WSL2 needed a restart to finish; resume by opening Docker Desktop, waiting for the engine, then `docker compose up -d db`.

Decisions so far: Gemini free key for development (`gemini-3.5-flash-lite`, see `llm-usage-plan.md`), local Ollama as fallback/privacy mode, MIT license, SQLite is an option if Docker proves too heavy for the laptop (7.7 GB RAM, ~10 GB free disk).

What I learned / what surprised me: (fill in)

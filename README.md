# Manuscript Intelligence

A learning project: read a fiction manuscript once, turn it into structured data (characters, scenes, metrics), delete the raw text, then audit it, chat about it, diff drafts, and check market fit.

Status: Phase 0 (project setup). See `docs/` for notes per phase and `BACKLOG.md` for open items.

## Quick start (Windows PowerShell)

```powershell
uv sync
copy .env.example .env      # then edit .env
uv run pytest
uv run uvicorn manuscript.api:app --reload   # http://127.0.0.1:8000/health
docker compose up -d db     # needs Docker Desktop
```

## Rules
- Raw manuscript text is never logged, committed or stored after ingestion.
- Numbers come from code; the LLM judges and explains.
- Sample books are downloaded (Project Gutenberg) into `data/samples/`, which is git-ignored.

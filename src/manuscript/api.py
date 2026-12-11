"""FastAPI app. Phase 0: health endpoint only."""

from fastapi import FastAPI

from manuscript import __version__
from manuscript.config import get_settings
from manuscript.logging_setup import setup_logging

setup_logging(get_settings().log_level)

app = FastAPI(title="Manuscript Intelligence", version=__version__)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "version": __version__}

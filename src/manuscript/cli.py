"""One command per phase. Phase 0 adds `version` only."""

import typer

from manuscript import __version__

app = typer.Typer(help="Fiction manuscript intelligence")


@app.callback()
def main() -> None:
    """Fiction manuscript intelligence."""


@app.command()
def version() -> None:
    """Print the version."""
    typer.echo(__version__)

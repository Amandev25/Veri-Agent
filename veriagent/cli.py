"""Typer-based CLI entry point — exposes ``veriagent serve`` and ``veriagent version``."""

from __future__ import annotations

import typer

from veriagent import __version__

app = typer.Typer(
    name="veriagent",
    help="VeriAgent — multi-agent identity verification system.",
    no_args_is_help=True,
    add_completion=False,
)


@app.command()
def version() -> None:
    """Print the installed VeriAgent version."""
    typer.echo(__version__)


@app.command()
def serve(
    host: str = typer.Option("127.0.0.1", help="Bind host."),
    port: int = typer.Option(8000, help="Bind port."),
    reload: bool = typer.Option(False, "--reload", help="Enable autoreload (dev only)."),
) -> None:
    """Run the FastAPI app under uvicorn.

    Logging is configured inside the FastAPI lifespan, so we pass
    ``log_config=None`` here to stop uvicorn from installing its own handlers.
    """
    import uvicorn

    uvicorn.run(
        "veriagent.api.main:app",
        host=host,
        port=port,
        reload=reload,
        log_config=None,
    )


if __name__ == "__main__":
    app()

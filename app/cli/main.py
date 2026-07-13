import asyncio
from pathlib import Path

import typer

from app.database import session_factory
from app.services.seed import seed_project

app = typer.Typer(no_args_is_help=True)


@app.command()
def seed(path: Path) -> None:
    """Importa projeto canônico de forma idempotente."""

    async def run() -> None:
        async with session_factory() as session:
            counts = await seed_project(session, path)
            typer.echo(f"Seed concluído: {counts}")

    asyncio.run(run())

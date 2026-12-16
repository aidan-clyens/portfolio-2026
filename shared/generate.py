from pathlib import Path

import click

from models import Project


@click.group()
def cli():
    """Generate shared files."""


@cli.command("generate")
def generate():
    gen_path = Path.cwd() / "gen"
    gen_path.mkdir(exist_ok=True)

    print(f"Created {gen_path}")

    path = gen_path / "project.ts"
    with open(path, "w") as f:
        f.write(Project.to_ts())

    print(Project.to_ts())
    print(f"Saved to {path}")


if __name__ == "__main__":
    cli()

from pathlib import Path

import click

from models import Project


@click.group()
def cli():
    """Generate shared files."""


@cli.command("generate")
@click.option("--output", type=str, default="build")
def generate(output: str):
    output_path = Path(output)

    if not output_path.is_absolute():
        output_path = Path.cwd() / output_path

    if not output_path.exists():
        output_path.mkdir(exist_ok=True)

    print(f"Created {output_path}")

    path = output_path / "project.ts"
    with open(path, "w") as f:
        f.write(Project.to_ts())

    print(Project.to_ts())
    print(f"Saved to {path}")


if __name__ == "__main__":
    cli()

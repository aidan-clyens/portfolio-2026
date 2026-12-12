from pathlib import Path

from models import Project

if __name__ == '__main__':
    gen_path = Path.cwd() / "gen"
    gen_path.mkdir(exist_ok=True)

    path = gen_path / "project.ts"
    with open(path, "w") as f:
        f.write(Project.to_ts())

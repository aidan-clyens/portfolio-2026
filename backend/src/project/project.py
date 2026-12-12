import json
from dataclasses import asdict, dataclass
from typing import Any

from jsonschema_ts import convert

from pathlib import Path
import os


@dataclass
class Project:

    ID = "ID"
    Name = "Name"
    MarkdownUrl = "MarkdownUrl"
    
    id: int
    name: str
    markdown_url: str | None

    def __init__(self, id: int, name: str, markdown_url: str | None = None):
        self.id = id
        self.name = name
        self.markdown_url = markdown_url

    def __str__(self):
        return json.dumps(asdict(self))

    def to_item(self) -> dict:
        return {
            self.ID: {"S": str(self.id)},
            self.Name: {"S": self.name},
            self.MarkdownUrl: {"S": self.markdown_url},
        }

    @classmethod
    def to_ts(cls) -> str:
        return convert(cls._to_json_schema(), "Project")

    @classmethod
    def from_item(cls, item: dict) -> "Project":
        project_id = item.get(cls.ID)
        project_name = item.get(cls.Name)
        project_markdown_url = item.get(cls.MarkdownUrl)

        return cls(
            id = project_id.get("S") if project_id else 1,
            name = project_name.get("S") if project_name else "",
            markdown_url = project_markdown_url.get("S") if project_markdown_url else "",
        )

    @classmethod
    def from_json(cls, data: dict) -> "Project":
        return cls(
            id=int(data.get(cls.ID, 1)),
            name=str(data.get(cls.Name, "")),
            markdown_url=str(data.get(cls.MarkdownUrl, "")),
        )

    @classmethod
    def _to_json_schema(cls) -> dict:
        return {
            "type": "object",
            "properties": {
                cls.ID: { "type": "integer" },
                cls.Name: { "type": "string" },
                cls.MarkdownUrl: { "type": "string" },
            },
            "required": [cls.ID, cls.Name]
        }


@dataclass
class ProjectResponse:
    status_code: int
    message: str
    data: Any

    def __init__(self, status_code: int, message: str, data: Any = None):
        self.status_code = status_code
        self.message = message
        self.data = data

    def __str__(self):
        return json.dumps(asdict(self))


if __name__ == '__main__':
    project = Project(id=1, name="Test", markdown_url="s3://")

    gen_path = Path.cwd() / "gen"
    gen_path.mkdir(exist_ok=True)

    path = gen_path / "project.ts"
    with open(path, "w") as f:
        f.write(Project.to_ts())

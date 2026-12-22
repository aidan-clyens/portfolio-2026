import json
from dataclasses import asdict, dataclass
from typing import Any

from jsonschema_ts import convert


@dataclass
class Project:
    ID = "ID"
    Name = "Name"
    MarkdownUrl = "MarkdownUrl"
    Categories = "Categories"
    Description = "Description"
    Visible = "Visible"

    id: int
    name: str
    markdown_url: str | None
    categories: list[str]
    description: str
    visible: bool

    def __init__(
        self,
        id: int,
        name: str,
        markdown_url: str | None = None,
        categories: list[str] | None = None,
        description: str = "",
        visible=True,
    ):
        self.id = id
        self.name = name
        self.markdown_url = markdown_url
        self.categories = categories or []
        self.description = description
        self.visible = visible

    def __str__(self):
        return json.dumps(asdict(self))

    def to_item(self) -> dict:
        return {
            self.ID: {"S": str(self.id)},
            self.Name: {"S": self.name},
            self.MarkdownUrl: {"S": self.markdown_url},
            self.Description: {"S": self.description},
            self.Visible: {"BOOL": self.visible},
        }

    @classmethod
    def to_ts(cls) -> str:
        return convert(cls._to_json_schema(), "Project")

    @classmethod
    def from_item(cls, item: dict) -> "Project":
        project_id = item.get(cls.ID)
        project_name = item.get(cls.Name)
        project_markdown_url = item.get(cls.MarkdownUrl)
        project_categories = item.get(cls.Categories)
        project_description = item.get(cls.Description)
        project_visible = item.get(cls.Visible)

        return cls(
            id=project_id.get("S") if project_id else 1,
            name=project_name.get("S") if project_name else "",
            markdown_url=project_markdown_url.get("S") if project_markdown_url else "",
            categories=project_categories.get("S") if project_categories else [],
            description=project_description.get("S") if project_description else "",
            visible=project_visible.get("B") if project_visible else False,
        )

    @classmethod
    def from_json(cls, data: dict) -> "Project":
        return cls(
            id=int(data.get(cls.ID, 1)),
            name=str(data.get(cls.Name, "")),
            markdown_url=str(data.get(cls.MarkdownUrl, "")),
            categories=data.get(cls.Categories, []),
            description=data.get(cls.Description, ""),
            visible=data.get(cls.Visible, False),
        )

    @classmethod
    def _to_json_schema(cls) -> dict:
        return {
            "type": "object",
            "properties": {
                cls.ID: {"type": "integer"},
                cls.Name: {"type": "string"},
                cls.MarkdownUrl: {"type": "string"},
                cls.Categories: {"type": "list"},
                cls.Description: {"type": "string"},
                cls.Visible: {"type": "boolean"},
            },
            "required": [cls.ID, cls.Name],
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

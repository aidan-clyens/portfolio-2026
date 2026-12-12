import json
import logging
from dataclasses import asdict, dataclass
from typing import Any

import boto3
import botocore.exceptions

TABLE_NAME = "Projects"

logger = logging.getLogger()
if logger.handlers:
    # Running in Lambda
    logger.setLevel(logging.INFO)
else:
    # Running as plain Python
    logging.basicConfig(level=logging.INFO)


@dataclass
class Project:
    id: int
    name: str

    def __init__(self, id: int, name: str):
        self.id = id
        self.name = name

    def __str__(self):
        return json.dumps(asdict(self))

    def to_item(self) -> dict:
        return {
            "ID": {"S": str(self.id)},
            "Name": {"S": self.name},
        }

    @classmethod
    def from_item(cls, item: dict) -> "Project":
        return cls(id=item["ID"]["S"], name=item["Name"]["S"])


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


class ProjectsController:
    def __init__(self):
        self.dynamodb_client = boto3.client("dynamodb")
        logger.info(
            "projects_handler:ProjectsController:__init__ - Created DynamoDB client"
        )

    def _convert_project_input(self, data: str) -> ProjectResponse:
        logger.info(
            f"projects_handler:ProjectsController:_convert_project_input - Input string = {data}"
        )
        try:
            project_json = json.loads(data)
        except json.JSONDecodeError as error:
            logger.error(
                f"projects_handler:ProjectsController:_convert_project_input - Failed to convert to JSON: {error}"
            )
            return ProjectResponse(status_code=400, message=str(error))
        logger.info(
            f"projects_handler:ProjectsController:_convert_project_input - Converted to JSON = {project_json}"
        )

        if "ID" not in project_json or "Name" not in project_json:
            logger.error(
                'projects_handler:ProjectsController:_convert_project_input - Input JSON is not a valid "Project" structure. Missing the "ID" or "Name" keys.'
            )
            return ProjectResponse(
                status_code=400, message='Input data is missing keys: "ID", "Name"'
            )

        project = Project(
            id=project_json.get("ID", 1), name=project_json.get("Name", "Default")
        )
        logger.info(
            f"projects_handler:ProjectsController:_convert_project_input - Converted to Project object = {project}"
        )

        return ProjectResponse(
            status_code=200,
            message="Successfully converted Project from request body",
            data=project,
        )

    def create_project(self, data: str) -> ProjectResponse:
        logger.info(
            "projects_handler:ProjectsController:create_project - Saving Project to DynamoDB"
        )
        response = self._convert_project_input(data)
        if response.status_code != 200:
            return response

        project = response.data
        try:
            self.dynamodb_client.put_item(TableName=TABLE_NAME, Item=project.to_item())
        except botocore.exceptions.ClientError as error:
            logger.error(
                f"projects_handler:ProjectsController:create_project - Failed to save Project to DynamoDB: {error}"
            )
            return ProjectResponse(status_code=400, message=str(error))

        logger.info(
            f"projects_handler:ProjectsController:create_project - Created Project = {project}"
        )

        return ProjectResponse(status_code=200, message="Created Project", data=project)

    def get_projects(self) -> ProjectResponse:
        logger.info(
            "projects_handler:ProjectsController:get_projects - Fetching Projects from DynamoDB"
        )

        try:
            paginator = self.dynamodb_client.get_paginator("scan")
            projects = []
            for page in paginator.paginate(TableName=TABLE_NAME):
                projects.extend(page["Items"])
        except botocore.exceptions.ClientError as error:
            logger.error(
                "projects_handler:ProjectsController:get_projects - Failed to read Projects from DynamoDB"
            )
            return ProjectResponse(status_code=400, message=str(error))

        projects = [Project(id=p["ID"]["S"], name=p["Name"]["S"]) for p in projects]

        logger.info(
            f"projects_handler:ProjectsController:get_projects - Get Projects = {projects}"
        )
        return ProjectResponse(
            status_code=200, message=f"Got {len(projects)} Projects", data=projects
        )

    def get_project(self, project_id: int) -> ProjectResponse:
        logger.info(
            f"projects_handler:ProjectsController:get_project - Fetching Project ID = {project_id} from DynamoDB"
        )

        try:
            out = self.dynamodb_client.get_item(
                TableName=TABLE_NAME, Key={"ID": {"S": str(project_id)}}
            )
            project = out["Item"]
        except botocore.exceptions.ClientError as error:
            logger.error(
                "projects_handler:ProjectsController:get_project - Failed to get Project ID = {project_id} from DynamoDB"
            )
            return ProjectResponse(status_code=400, message=str(error))

        return ProjectResponse(
            status_code=200, message=f"Got Project ID = {project_id}", data=project
        )

    def delete_project(self, project_id: int) -> ProjectResponse:
        logger.info(
            f"projects_handler:ProjectsController:delete_project - Deleting Project ID = {project_id} from DynamoDB"
        )

        try:
            self.dynamodb_client.delete_item(
                TableName=TABLE_NAME, Key={"ID": {"S": str(project_id)}}
            )
        except botocore.exceptions.ClientError as error:
            logger.error(
                "projects_handler:ProjectsController:delete_project - Failed to delete Project ID = {project_id} from DynamoDB"
            )
            return ProjectResponse(status_code=400, message=str(error))

        return ProjectResponse(
            status_code=200,
            message=f"Deleted Project ID = {project_id}",
        )


def projects_handler(event, context):
    api = ProjectsController()

    method = event.get("httpMethod")
    logger.info(f"projects_handler - Received request {event.keys()}")

    path_parameters = event.get("pathParameters")

    if method == "GET":
        if path_parameters and "id" in path_parameters:
            project_id = int(path_parameters.get("id"))
            response = api.get_project(project_id)
        else:
            response = api.get_projects()
    elif method == "POST":
        data = event.get("body")
        response = api.create_project(data)
    elif method == "DELETE":
        if path_parameters and "id" in path_parameters:
            project_id = int(path_parameters.get("id"))
            response = api.delete_project(project_id)
        else:
            response = ProjectResponse(
                status_code=403,
                message='The DELETE /api/project/ method requires an "id" parameter',
            )
    else:
        response = ProjectResponse(
            status_code=402, message=f'The method "{method}" is not valid'
        )

    logger.info(f"Returning ProjectResponse = {response}")
    return {"statusCode": response.status_code, "body": json.dumps(asdict(response))}

import json

import boto3
import botocore.exceptions
from common.log import logger
from shared.project import Project, ProjectResponse

TABLE_NAME = "Projects"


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

        project = Project.from_json(project_json)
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

        projects = [Project.from_item(p) for p in projects]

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
            status_code=200,
            message=f"Got Project ID = {project_id}",
            data=Project.from_item(project),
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

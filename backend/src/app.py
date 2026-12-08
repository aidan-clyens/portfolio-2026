import json
from typing import Any

import boto3
import botocore.exceptions

TABLE_NAME = "Projects"


class Project:

    class Field:
        field_type: str
        field_value: str

        def __init__(self, field_type: str, field_value: str):
            self.field_type = field_type
            self.field_value = field_value

        def to_json(self):
            return {
                self.field_type: self.field_value
            }

    id: Field
    name: Field

    def __init__(self, id: int, name: str):
        self.id = self.Field('S', str(id))
        self.name = self.Field('S', name)

    def to_json(self):
        return {
            "ID": self.id.to_json(),
            "Name": self.name.to_json()
        }

class ProjectResponse:
    status_code: int
    message: str
    data: Any

    def __init__(self, status_code: int, message: str, data: Any = None):
        self.status_code = status_code
        self.message = message
        self.data = data

    def to_json(self):
        body = {}
        if isinstance(self.data, Project):
            body = self.data.to_json()

        return {
            'statusCode': self.status_code,
            'message': self.message,
            'body': body
        }


class ProjectsController:

    def __init__(self):
        self.dynamodb_client = boto3.client("dynamodb")

    def convert_project_input(self, data: str) -> ProjectResponse:
        try:
            project_json = json.loads(data)
        except json.JSONDecodeError as error:
            return ProjectResponse(
                status_code=400,
                message=str(error)
            )

        if "ID" not in project_json or \
            "Name" not in project_json:
            return ProjectResponse(
                status_code=400,
                message="Input data is missing keys: 'ID', 'Name'"
            )

        project = Project(
            id=project_json.get('ID', 1),
            name=project_json.get('Name', 'Default')
        )

        return ProjectResponse(
            status_code=200,
            message="Successfully converted Project from request body",
            data=project
        )
   
    def create_project(self, project: Project) -> ProjectResponse:
        data_json = project.to_json()
        
        try:
            self.dynamodb_client.put_item(TableName=TABLE_NAME, Item=data_json)
        except botocore.exceptions.ClientError as error:
            return ProjectResponse(
                status_code = 400,
                message = str(error)
            )
        
        return ProjectResponse(
            status_code = 200,
            message = "Created Project",
            data = project
        )

    def get_projects(self) -> ProjectResponse:
        try:
            response = self.dynamodb_client.get_item(
                TableName=TABLE_NAME,
                Key={
                    'ID': {
                        'S': '1'
                    }
                }
            )
            projects = str(response)
            print(projects)
        except botocore.exceptions.ClientError as error:
            return ProjectResponse(
                status_code = 400,
                message = str(error)
            )

        return ProjectResponse(
            status_code = 200,
            message = f"Got {len(projects)} Projects",
            data = projects
        )


def projects_handler(event, context):
    api = ProjectsController()

    method = event.get("httpMethod")

    if method == "GET":
        response = api.get_projects()
    elif method == "POST":
        data = event.get('body')
        response = api.convert_project_input(data)
        if response.status_code == 200:
            response = api.create_project(response.data)

    else:
        response = ProjectResponse(
            status_code = 402,
            message = f"The method '{method}' is not valid"
        )

    return {"statusCode": response.status_code, "body": response.to_json()}

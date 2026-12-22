import json
from dataclasses import asdict

from common.log import logger
from project.project_controller import ProjectsController
from shared.project import Project, ProjectResponse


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

    if isinstance(response.data, list):
        body = [asdict(p) for p in response.data]
    elif isinstance(response.data, Project):
        body = asdict(response.data)
    else:
        body = {}

    logger.info(f"Returning ProjectResponse = {response}")
    return {
        "statusCode": response.status_code,
        "headers": {
            "Access-Control-Allow-Headers" : "Content-Type",
            "Access-Control-Allow-Origin": "*",
            "Access-Control-Allow-Methods": "GET,POST"
        },
        "body": json.dumps(body)
    }

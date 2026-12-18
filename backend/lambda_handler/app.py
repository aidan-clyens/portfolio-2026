import json
from dataclasses import asdict

from shared.project import ProjectResponse

from common.log import logger
from project.project_controller import ProjectsController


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

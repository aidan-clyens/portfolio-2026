import json

import boto3
import botocore.exceptions

TABLE_NAME = "Projects"


class Project:
    id = 1
    name = "Hello"


class ProjectsController:

    def __init__(self):
        self.dynamodb_client = boto3.client("dynamodb")

    def create_project(self, data):
        status_code = 201
        message = "Create Project"

        data_json = {'ID': {'S': '1'}, 'Name': {'S': 'Hello'}}
        try:
            self.dynamodb_client.put_item(TableName=TABLE_NAME, Item=data_json)
        except botocore.exceptions.ClientError as error:
            status_code = 400
            message = str(error)
        
        return status_code, message

    def get_projects(self):
        status_code = 200
        message = "Get Projects"

        try:
            response = self.dynamodb_client.get_item(
                TableName=TABLE_NAME,
                Key={
                    'ID': {
                        'S': '1'
                    }
                }
            )
            message = str(response)
        except botocore.exceptions.ClientError as error:
            status_code = 400
            message = str(error)

        return status_code, message


def projects_handler(event, context):
    api = ProjectsController()

    print(event)

    method = event.get("httpMethod")
    if method == "GET":
        status_code, message = api.get_projects()
    elif method == "POST":
        data = event.get('body')
        status_code, message = api.create_project(data)
    else:
        status_code = 403
        message = f"The method '{method}' is not valid"

    return {"statusCode": status_code, "body": json.dumps({"message": message})}

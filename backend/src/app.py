import json
import boto3

dynamodb_client = boto3.client('dynamodb')

def get_projects_handler(event, context):
  print(event)

  return {
      "statusCode": 200,
      "body": json.dumps({
          "message": "hello world"
      })
  }

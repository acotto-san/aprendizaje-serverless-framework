import json
import boto3
import datetime
from typing import Any, Dict


# BOTO3: It is the standard AWS library for Python.
# It is the "remote control" to talk to services like S3, DynamoDB, etc.
s3_client = boto3.client('s3')

BUCKET_NAME = "my-learning-serverless-bucket" # Fictional name for now

def save_timestamp(event: Dict[str, Any], context: Any) -> Dict[str, Any]:
    """
    THIS IS THE "MAGIC" OF LAMBDA.
    
    Mandatory Arguments:
    1. event:   Dictionary with data that triggered the function.
                If it comes from an API, it has headers, body, etc.
                If it comes from a file upload, it has the filename.
    2. context: Information about the environment (how much memory is left, time limit, etc).
    """
    
    # 1. LOGGING: In Lambda, print() goes to AWS logs (CloudWatch).
    print(f"Received event: {event}")

    # 2. BUSINESS LOGIC:
    timestamp = datetime.datetime.now().isoformat()
    filename = f"log-{timestamp}.txt"
    content = f"Event processed at {timestamp}"

    # 3. INTERACTION WITH AWS (What we will simulate in tests):
    # We try to save a file in the cloud.
    try:
        s3_client.put_object(
            Bucket=BUCKET_NAME,
            Key=filename,
            Body=content
        )
        message = "File saved successfully!"
    except Exception as e:
        print(f"Error saving to S3: {e}")
        message = "Save failed (expected if we don't set real credentials)"

    # 4. RESPONSE:
    # Since we defined an HTTP event in serverless.yml, we must return
    # a specific format (status code and body).
    return {
        "statusCode": 200,
        "body": json.dumps({
            "message": message,
            "filename": filename
        })
    }

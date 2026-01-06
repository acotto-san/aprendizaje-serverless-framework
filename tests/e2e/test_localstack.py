import pytest
import boto3 # type: ignore
import json
import os
import time
from typing import Dict, Any

# E2E TEST: LOCALSTACK
# Goal: Test that after real deployment (to LocalStack),
# invoking the Lambda actually creates the file in the real bucket (of LocalStack).

ENDPOINT_URL = "http://localhost:4566"
BUCKET_NAME = "my-learning-serverless-bucket"
FUNCTION_URL = f"{ENDPOINT_URL}/restapis"

@pytest.fixture(scope="module")
def s3_localstack() -> Any:
    """Real S3 client pointing to LocalStack"""
    return boto3.client(
        "s3",
        endpoint_url=ENDPOINT_URL,
        region_name="us-east-1",
        aws_access_key_id="test",
        aws_secret_access_key="test"
    )

def test_e2e_file_created_in_s3(s3_localstack: Any) -> None:
    """
    1. Invoke the Lambda deployed to LocalStack.
    2. Verify the file appears in the LocalStack S3 bucket.
    """
    
    # SETUP: Ensure bucket exists
    try:
        s3_localstack.create_bucket(Bucket=BUCKET_NAME)
    except Exception:
        pass

    # 1. INVOKE (ACT)
    lambda_client = boto3.client(
        "lambda",
        endpoint_url=ENDPOINT_URL,
        region_name="us-east-1",
        aws_access_key_id="test",
        aws_secret_access_key="test"
    )
    
    # Function name as deployed by Serverless: <service>-<stage>-<function>
    # Warning: If we renamed service to 'apprentissage-serverless', it matches.
    # But if we change service name in serverless.yml we must update here.
    function_name = "serverless-learning-local-save_data"
    
    response = lambda_client.invoke(
        FunctionName=function_name,
        Payload=json.dumps({"test": "e2e"})
    )
    
    payload = json.loads(response['Payload'].read())
    print(f"Lambda Response: {payload}")
    
    assert response['StatusCode'] == 200
    assert "File saved successfully!" in payload['body']

    # 2. ASSERT S3
    objects = s3_localstack.list_objects(Bucket=BUCKET_NAME)
    
    assert "Contents" in objects
    assert len(objects["Contents"]) > 0
    
    k = objects["Contents"][0]["Key"]
    assert k.startswith("log-")

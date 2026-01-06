import json
import boto3 # type: ignore
from src.handlers import save_timestamp
from typing import Any, Dict

# UNIT TEST
# Goal: Test YOUR code (the logic) isolated from the outside world.
# We use 'moto' to lie to the code and tell it AWS is working,
# when in reality it is all simulated in memory.

def test_save_timestamp_success(s3_mock: Any, bucket_name: str) -> None:
    """
    Scenario: Everything goes well. The bucket exists and we save the file.
    """
    
    # 1. ARRANGE
    # Create the fake bucket in our Moto simulation.
    s3_mock.create_bucket(Bucket=bucket_name)

    # IMPORTANT: Since s3_client is global in handlers.py, it was created BEFORE the mock.
    # We replace it with a new client that DOES live in the simulation.
    import src.handlers
    src.handlers.s3_client = boto3.client("s3", region_name="us-east-1")

    # Create a fake event (what AWS would send us)
    fake_event = {"key": "value", "test": "data"}
    fake_context: Dict[str, Any] = {}

    # 2. ACT
    # Call your function directly.
    response = save_timestamp(fake_event, fake_context)

    # 3. ASSERT
    
    # A) Verify the function returned HTTP 200 success
    assert response["statusCode"] == 200
    
    body = json.loads(response["body"])
    assert "File saved successfully!" in body["message"]

    # B) Verify the file was ACTUALLY created in our fake S3
    # List bucket objects
    objects = s3_mock.list_objects(Bucket=bucket_name)
    assert "Contents" in objects
    assert len(objects["Contents"]) == 1 # Should be 1 file
    
    saved_key = objects["Contents"][0]["Key"]
    print(f"\n[Test] File found in S3 Mock: {saved_key}")
    assert saved_key.startswith("log-") # Name should start with log-

def test_save_timestamp_no_bucket(s3_mock: Any, bucket_name: str) -> None:
    """
    Scenario: Failure. The bucket does not exist.
    We want to see if your code handles the error elegantly (try/except).
    """
    # NOTE: We do NOT create the bucket here.
    
    fake_event: Dict[str, Any] = {}
    fake_context: Dict[str, Any] = {}

    response = save_timestamp(fake_event, fake_context)

    # Should return success HTTP 200 (because we caught the error in try/except)
    # BUT the message should say it failed.
    body = json.loads(response["body"])
    assert "Save failed" in body["message"]

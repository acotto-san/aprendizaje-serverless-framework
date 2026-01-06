import pytest
import boto3 # type: ignore
from moto import mock_s3 # type: ignore
import os
from typing import Generator, Any


# GLOBAL CONFIG FOR MOTO
# We define environment variables BEFORE any import that uses boto3.
os.environ["AWS_ACCESS_KEY_ID"] = "testing"
os.environ["AWS_SECRET_ACCESS_KEY"] = "testing"
os.environ["AWS_SECURITY_TOKEN"] = "testing"
os.environ["AWS_SESSION_TOKEN"] = "testing"
os.environ["AWS_DEFAULT_REGION"] = "us-east-1"

# CONFTEST.PY:
# This file is "magic" in pytest. Everything you put here
# (especially @pytest.fixture) will be available to ALL your tests.

@pytest.fixture(scope="function")
def s3_mock() -> Generator[Any, None, None]:
    """
    MOTO FIXTURE (S3 MOCK)
    
    What does this do?
    1. Intercepts all calls to AWS S3.
    2. Instead of going to the real cloud, it sends them to a temporary local memory.
    3. When the test ends (yield), it cleans everything up.
    
    Why is it useful:
    - Your tests run for free.
    - You don't need internet.
    - You don't dirty your real AWS account with test junk.
    """
    with mock_s3():
        yield boto3.client("s3", region_name="us-east-1")

@pytest.fixture
def bucket_name() -> str:
    # The same name we use in src/handlers.py
    return "my-learning-serverless-bucket"

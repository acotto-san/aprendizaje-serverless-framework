import subprocess
import json
import pytest
import os


# INTEGRATION TEST
# Goal: Test that the whole system "fits" together.
# Here we do NOT call the Python function directly.
# We call the 'serverless invoke local' command which simulates the real Lambda environment.

def test_invoke_local() -> None:
    """
    This runs: npx serverless invoke local -f save_data
    It is the same thing you would do in the terminal.
    """
    
    # 1. COMMAND
    cmd = [
        "npx", 
        "serverless", 
        "invoke", 
        "local", 
        "-f", "save_data",      # Logical name of the function in serverless.yml
        "--data", '{"test": "data"}' # Test event
    ]

    # 2. EXECUTION (subprocess launches the real command)
    # We need to pass fake environment variables so boto3 doesn't complain.
    env_vars = {
        **os.environ,
        "AWS_ACCESS_KEY_ID": "testing",
        "AWS_SECRET_ACCESS_KEY": "testing",
        "AWS_SECURITY_TOKEN": "testing",
        "AWS_SESSION_TOKEN": "testing",
        "AWS_DEFAULT_REGION": "us-east-1",
        "PATH": f"/home/acottosan/projects/aprendizaje-serverless-framework/.venv/bin:{os.environ.get('PATH', '')}"
    }

    try:
        result = subprocess.run(
            cmd, 
            capture_output=True, 
            text=True, 
            check=True,
            cwd="/home/acottosan/projects/aprendizaje-serverless-framework",
            env=env_vars
        )
    except subprocess.CalledProcessError as e:
        pytest.fail(f"Command failed: {e.stderr}")

    # 3. VERIFICATION
    print(f"Command output:\n{result.stdout}")
    
    # The output of 'invoke local' is usually the response JSON.
    # We look for our expected success or failure message.
    # Note: Since we don't have real AWS credentials configured in this environment,
    # we EXPECT the code to run but fail when trying to save to real S3.
    
    # Verify that at least it ran and returned the JSON.
    assert '"statusCode": 200' in result.stdout
    assert "filename" in result.stdout
    
    # If using real credentials, we would look for "File saved successfully!"

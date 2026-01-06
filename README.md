# Learn Serverless Framework and AWS Lambda 🚀

This project is designed to teach you the basics from scratch.

## Key Concepts (Dictionary)

Before looking at the code, here is the "who is who":

### 1. AWS Lambda ("The Function")
It is code that **only runs when needed**. There is no server turned on waiting.
- **Analogy**: It's like a taxi. You only pay when you get in and it takes you somewhere. If no one calls, you spend nothing.
- **In this project**: You will see a `src/handlers.py` file. That is your code.

### 2. Event ("The Trigger")
It is **what wakes up your Lambda**. It can be a file upload, an HTTP request (like a website), or a scheduled time.
- **Analogy**: It is the hand that hails the taxi.
- **In this project**: We will simulate events manually to test.

### 3. Serverless Framework ("The Architect")
It is a tool (cli) that uses a `serverless.yml` file to tell Amazon (AWS) what to create.
- **Why we use it**: Configuring AWS by hand in the web console is slow and error-prone. This automates everything.

## Local Debugging with UV 🐍

We have configured a virtual environment so you can use your IDE debugger.

1.  **Activate environment**:
    A `.venv` folder has been created in the project.
    If you use VSCode, select the interpreter: `Ctrl+Shift+P` -> `Python: Select Interpreter` -> Select the one that says `('.venv': venv)`.

2.  **Install dependencies (if needed)**:
    ```bash
    uv pip install -r requirements.txt
    ```

## Project Structure

```text
.
├── serverless.yml      <-- THE MASTER BLUEPRINT (Read this first)
├── src/
│   └── handlers.py     <-- YOUR PYTHON CODE (The logic)
├── tests/              <-- YOUR TESTS (QA/Automation)
├── .venv/              <-- VIRTUAL ENV (For debugging)
└── requirements.txt    <-- Python Libraries (boto3, requests)
```

## How to run tests

1.  **Unit Tests** (Fast, no internet):
    ```bash
    PYTHONPATH=. ./.venv/bin/pytest tests/unit
    ```

2.  **Integration Tests** (Full simulation):
    ```bash
    PYTHONPATH=. ./.venv/bin/pytest tests/integration
    ```

3.  **E2E Tests with LocalStack** 🐳 (Docker Required):
    This test spins up a fake AWS on your PC.
    
    ```bash
    # 1. Start LocalStack
    docker compose up -d

    # 2. Deploy (Only needed when serverless.yml changes)
    # The serverless-localstack plugin redirects everything to your Docker.
    npx serverless deploy --stage local

    # 3. Run Test
    PYTHONPATH=. ./.venv/bin/pytest tests/e2e
    ```

## Additional Documentation

We have created detailed guides for specific concepts:
*   [Testing Levels Explanation (Unit vs E2E vs Integration)](docs/TESTING_LEVELS.md)
*   [What is MyPy and what is it for?](docs/MYPY.md)
*   [Understanding Boto3 Stubs](docs/BOTO3_STUBS.md)

# Serverless Testing Levels 🧪

This document is your map to understanding how we test our application, from the simplest to the most comprehensive.

---

## 1. Unit Testing
*   **Command:** `pytest tests/unit`
*   **What is it?**: We test your Python code (`handlers.py`) in total isolation.
*   **The Magic (`moto`)**: We use a library called `moto` that intercepts AWS calls and responds with "little lies". If your code asks to save a file to S3, `moto` says "Done!", but it only saves it in RAM.
*   **Advantage**: It is instant and does not require internet.

---

## 2. Integration Testing (Local Integration)
*   **Command:** `pytest tests/integration` (Uses `serverless invoke local`)
*   **What is it?**: We test that your function "connects" well with the Serverless Framework.
*   **What does it validate?**:
    *   That Serverless can load your code.
    *   That it receives JSON events correctly.
    *   That your function returns the JSON with the correct format (`statusCode`, `body`).
*   **Limitation**: If your code tries to speak to real AWS, it will fail because we don't have real credentials configured. It's a "plug" test, not "electricity".

---

## 3. End-to-End (E2E) with LocalStack 🐳

This is where we test the ENTIRE system together.

### The Problem?
Testing on real AWS (the cloud) is:
1.  **Slow**: Deploying takes minutes.
2.  **Expensive**: You pay for usage (even if little).
3.  **Dangerous**: You might delete things by mistake.

### The Solution: LocalStack
**LocalStack** is an AWS simulator that runs inside your own computer. It's like a "Flight Simulator" for the cloud. S3, Lambda, DynamoDB... everything works (almost) the same as in Amazon, but it's free and lives on your PC.

### What is Docker? 📦
Since you said you didn't know Docker, here is the simple explanation:
Docker is a tool that allows running "mini computers" (called **Containers**) inside your machine.
*   You don't need to install Python, or databases, or anything on your Windows/Linux.
*   You just tell Docker: "Run the LocalStack image", and it downloads a closed box with everything installed and puts it to work.
*   **`docker-compose.yml`**: It is the file where we define which box we want. It says "I want to use the `localstack/localstack` image".

### The E2E Test Flow (Step by Step)

For this test to work, 3 things must happen in order:

#### Step 1: Turn on the Simulator (Docker)
Command: `docker compose up -d`
*   This turns on LocalStack in the background.
*   Now you have a "mini AWS" listening on `http://localhost:4566`.

#### Step 2: Deploy (Upload your code to the simulator)
Command: `npx serverless deploy --stage local`
*   Normally, this command would upload your files to Amazon servers in Virginia.
*   **The Trick**: We installed a plugin (`serverless-localstack`) that redirects those files and sends them to your local Docker (`localhost:4566`).
*   Now your Lambda function "lives" inside the LocalStack container.

#### Step 3: Run the Test (Trigger)
Command: `pytest tests/e2e`
*   This test uses `boto3` to speak to LocalStack.
*   It tells it: "Execute the `save_timestamp` function".
*   Then it checks: "Did the file appear in LocalStack's S3?".
*   If the file is there, the whole system works!

---

### Comparative Summary

| Level | What do we test? | Real AWS | Speed | Tool |
| :--- | :--- | :--- | :--- | :--- |
| **Unit** | Pure Python Logic | ❌ (Moto) | ⚡️ Instant | `pytest` |
| **Integration** | Serverless Config | ❌ (Fails) | 🐇 Fast | `sls invoke local` |
| **E2E** | Full System | ✅ (Simulated) | 🐢 Slow (Deploy) | `LocalStack` (Docker) |

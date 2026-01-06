# What are Boto3 Stubs? 🧩

**Boto3** is the standard AWS library for Python. Although very powerful, it has a particular architectural feature: it is **extremely dynamic**.

### The Technical Problem

Boto3 does not have the service methods (like `s3.create_bucket`) explicitly defined in its source code. Instead, it reads service definition JSON files ("models") at runtime and constructs the clients and methods dynamically.

This causes:
1.  **IDEs not to see methods**: For your code editor, the S3 client is just an empty generic object until the program runs.
2.  **No autocomplete**: You cannot see what arguments a function receives.
3.  **No type validation**: Tools like MyPy cannot validate if you are passing an `int` where a `str` should go.

### The Solution: Boto3 Stubs (`boto3-stubs`)

"Stubs" (files with `.pyi` extension) are static type definitions. `boto3-stubs` generates these explicit files for each AWS service.

By installing `boto3-stubs[s3]`, we provide your development environment with:
1.  **Real method signatures**: Your IDE now knows that `create_bucket` exists and exactly what parameters it requires.
2.  **Static Validation**: MyPy can verify your code against the real AWS specification without needing to execute it.
3.  **Productivity**: You get code suggestions and inline documentation (IntelliSense) while you write.

## Installation

You must install the base package and the specific sub-package for the AWS service you use (e.g. S3, DynamoDB).

```bash
# For S3 only
uv pip install "boto3-stubs[s3]"

# For multiple services (e.g. S3 and Lambda)
uv pip install "boto3-stubs[s3,lambda]"
```

# Basement Email Processor

AWS Lambda function for processing basement emails.

## Setup

This project uses [uv](https://github.com/astral-sh/uv) for fast Python package management.

### Prerequisites

- Python 3.9 or higher
- [uv](https://github.com/astral-sh/uv) installed

### Installation

1. Install dependencies:
```bash
uv sync
```

2. For development, activate the virtual environment:
```bash
source .venv/bin/activate  # On macOS/Linux
# or
.venv\Scripts\activate  # On Windows
```

## Development

### Local Testing

You can test the Lambda function locally using AWS SAM or by invoking it directly:

```python
from lambda_function import lambda_handler

event = {"key": "value"}
context = None
response = lambda_handler(event, context)
print(response)
```

## Deployment

This Lambda function can be deployed to AWS using:
- AWS SAM (Serverless Application Model)
- AWS CDK
- Terraform
- Serverless Framework

### Building for Lambda

To create a deployment package:

```bash
uv sync --frozen
uv export --format requirements-txt --output-file requirements.txt --no-hashes
```

Then package the Lambda function with your dependencies.

## Project Structure

```
.
├── lambda_function.py    # Main Lambda handler
├── pyproject.toml        # Project dependencies (uv)
├── README.md             # This file
└── .gitignore           # Git ignore patterns
```

## Contributing

1. Create a feature branch
2. Make your changes
3. Submit a pull request (requires approval to merge to main)


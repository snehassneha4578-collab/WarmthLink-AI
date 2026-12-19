# WarmthLink AI
### Intelligent Winter Aid Coordination

WarmthLink AI connects people who donate winter essentials with shelters and communities that need them. It supports donation registration, shelter requests, intelligent matching, volunteer claims, and delivery tracking.

## Features

- Register donations of blankets, jackets, sweaters, socks and other essentials.
- Register shelter requests with urgency levels.
- Match available donations with requests by item type, urgency and location.
- Claim matched donations while preventing duplicate claims.
- Track partial allocations and remaining inventory.
- Mark deliveries as completed.
- Responsive web interface.

## Technology

- Frontend: HTML, CSS and JavaScript.
- Backend: Python and FastAPI.
- Local database: SQLite.
- AWS: Amazon DynamoDB through the AWS SDK for Python (boto3).

## AWS integration status

DynamoDB integration is implemented and tested using a real AWS account.

- AWS Region: ap-southeast-2
- DynamoDB table: WarmthLinkAI
- Partition key: id (String)
- Billing mode: On-demand (PAY_PER_REQUEST)

The application synchronizes donation, request, claim and delivery updates to DynamoDB. Integration tests verified record creation, updates, reads and final delivery states.

SQLite remains the local application database. DynamoDB synchronization is performed by the backend.

Lambda, API Gateway and SNS deployment are not currently implemented or verified. The SAM template in infra is a separate infrastructure scaffold and must not be treated as the deployed application architecture.

## Run locally on Windows

1. Create a virtual environment:

   `py -m venv .venv`

2. Install dependencies:

   `.\.venv\Scripts\python.exe -m pip install -r backend\requirements.txt`

3. Configure AWS credentials using an appropriate AWS credentials profile or environment.

4. Start the application:

   `.\.venv\Scripts\python.exe -m uvicorn backend.main:app --reload`

5. Open:

   `http://127.0.0.1:8000`

The AWS-connected application requires valid AWS credentials and access to the configured DynamoDB table.

## Configuration

The backend supports these environment variables:

- AWS_REGION (default: ap-southeast-2)
- DYNAMODB_TABLE (default: WarmthLinkAI)

Do not commit AWS credentials, database files, environment files or private keys.

## Project structure

- backend/ - FastAPI application, models and DynamoDB synchronization.
- frontend/ - Browser interface.
- infra/ - AWS infrastructure planning and SAM scaffold.
- AI-TOOLS-AND-CREDITS.md - AI tools and third-party credits.

## Hackathon submission

The project is being prepared for WeMakeDevs x AWS Bharat Builds Tour WinterHacks.

The final submission should include:
- A public GitHub repository.
- A concise project write-up.
- A YouTube demonstration under three minutes.
- Accurate disclosure of AI tools and third-party dependencies.

All project history must reflect actual work dates. No backdated commits.

## Current status

Core application workflows and DynamoDB synchronization have been tested. Public repository publication, final write-up, demo recording and hackathon submission remain pending.

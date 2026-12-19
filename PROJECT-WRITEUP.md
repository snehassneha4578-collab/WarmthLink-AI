# WarmthLink AI – Intelligent Winter Aid Coordination

## Problem
Winter essentials such as blankets and jackets need to reach shelters and communities that need them. Manual coordination can make it difficult to track available donations, urgent requests and deliveries.

## Solution
WarmthLink AI is a web application connecting donors, shelters and volunteers through a coordinated donation workflow.

Features:
- Register donations of winter essentials.
- Submit shelter requests with urgency levels.
- Match available donations with requests.
- Allow volunteers to claim requests.
- Track deliveries and partial inventory allocation.

## Technology
- Frontend: HTML, CSS and JavaScript
- Backend: Python and FastAPI
- Local database: SQLite
- Cloud database integration: Amazon DynamoDB
- AWS SDK: boto3

## AWS Integration
The application synchronizes donation, shelter request, volunteer claim and delivery updates with the Amazon DynamoDB table `WarmthLinkAI` in `ap-southeast-2`.

The application currently uses SQLite locally and mirrors application records to DynamoDB. The four core API workflows and DynamoDB synchronization were tested.

AWS Lambda, API Gateway and SNS are not currently deployed.

## Validation
A partial allocation test verified that a request for 3 blankets could be fulfilled from a donation of 5, leaving 2 available. Donation, request, claim and delivery updates were verified against DynamoDB.

## AI Tools and Third-Party Dependencies
OpenAI ChatGPT was used for project planning, coding assistance, debugging guidance and documentation support.

Backend dependencies: FastAPI, Uvicorn, Pydantic, boto3 and Mangum. The interface uses CSS-based decorative artwork and does not bundle third-party images.

## Current Status
The core application and DynamoDB synchronization have been implemented and tested. Public repository publication, demonstration recording and hackathon submission are pending.

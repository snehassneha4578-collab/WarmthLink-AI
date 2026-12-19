# AWS integration status

## Implemented and verified

The FastAPI application integrates with Amazon DynamoDB using boto3.

Verified AWS configuration:
- Region: ap-southeast-2
- Table: WarmthLinkAI
- Partition key: id (String)
- Billing mode: PAY_PER_REQUEST

Verified operations:
1. Donation record synchronization.
2. Shelter request synchronization.
3. Volunteer claim synchronization.
4. Delivery completion synchronization.
5. DynamoDB read-after-write verification.

The application currently uses SQLite locally and mirrors application records to DynamoDB.

## Not implemented or verified

- AWS Lambda deployment.
- Amazon API Gateway deployment.
- Amazon SNS notifications.
- AWS SAM deployment of the running application.

## Important SAM template warning

The existing template.yaml defines a separate table named warmthlink-records with pk/sk keys and an SNS topic named warmthlink-alerts.

This does not match the currently integrated WarmthLinkAI table, which uses id as its partition key.

Do not deploy this template as the application infrastructure without reviewing and aligning the schema and application configuration.

## Before expanding AWS deployment

1. Design the Lambda execution architecture.
2. Configure least-privilege IAM permissions.
3. Align the SAM table schema with the application data model.
4. Implement and test API Gateway integration.
5. Implement SNS notifications if required.
6. Test the deployed endpoints and document actual results.
7. Review AWS costs before creating additional resources.

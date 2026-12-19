import os
from datetime import datetime, timezone

import boto3
from botocore.exceptions import BotoCoreError, ClientError
from fastapi import HTTPException

AWS_REGION = os.getenv("AWS_REGION", "ap-southeast-2")
DYNAMODB_TABLE = os.getenv("DYNAMODB_TABLE", "WarmthLinkAI")

def sync_records(records):
    """Mirror application records to DynamoDB."""
    try:
        table = boto3.resource(
            "dynamodb",
            region_name=AWS_REGION
        ).Table(DYNAMODB_TABLE)

        timestamp = datetime.now(timezone.utc).isoformat()

        for record_type, record in records:
            item = {
                "id": str(record["id"]),
                "record_type": record_type,
                "synced_at": timestamp
            }

            for key, value in record.items():
                if value is not None:
                    item[key] = value

            table.put_item(Item=item)

    except (BotoCoreError, ClientError) as exc:
        detail = str(exc)
        if isinstance(exc, ClientError):
            detail = exc.response.get("Error", {}).get("Message", str(exc))
        raise HTTPException(
            status_code=503,
            detail=f"AWS DynamoDB synchronization failed: {detail}"
        ) from exc

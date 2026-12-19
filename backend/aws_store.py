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

def restore_records(connection):
    """Restore mirrored donation and request records into SQLite."""
    try:
        table = boto3.resource(
            "dynamodb",
            region_name=AWS_REGION
        ).Table(DYNAMODB_TABLE)

        donation_columns = [
            "id", "donor_name", "item_type", "quantity", "location",
            "contact", "status", "created_at", "volunteer_name",
            "claimed_at", "delivered_at", "remaining_quantity",
            "claimed_quantity", "claimed_request_id"
        ]
        request_columns = [
            "id", "shelter_name", "item_type", "quantity", "location",
            "urgency", "notes", "status", "created_at",
            "volunteer_name", "claimed_at", "delivered_at"
        ]

        last_key = None
        restored = {"donation": 0, "request": 0}

        while True:
            scan_args = {}
            if last_key:
                scan_args["ExclusiveStartKey"] = last_key

            response = table.scan(**scan_args)

            for item in response.get("Items", []):
                record_type = item.get("record_type")

                if record_type == "donation":
                    columns = donation_columns
                elif record_type == "request":
                    columns = request_columns
                else:
                    continue

                values = [item.get(column) for column in columns]

                # SQLite does not accept boto3 Decimal values directly.
                for index, column in enumerate(columns):
                    if column in ("quantity", "remaining_quantity", "claimed_quantity"):
                        if values[index] is not None:
                            values[index] = int(values[index])

                placeholders = ", ".join("?" for _ in columns)
                column_sql = ", ".join(columns)
                update_sql = ", ".join(
                    f"{column}=excluded.{column}"
                    for column in columns if column != "id"
                )

                connection.execute(
                    f"INSERT INTO {('donations' if record_type == 'donation' else 'requests')} "
                    f"({column_sql}) VALUES ({placeholders}) "
                    f"ON CONFLICT(id) DO UPDATE SET {update_sql}",
                    values
                )
                restored[record_type] += 1

            last_key = response.get("LastEvaluatedKey")
            if not last_key:
                break

        return restored

    except (BotoCoreError, ClientError, ValueError, TypeError) as exc:
        raise RuntimeError(
            f"DynamoDB startup recovery failed for table {DYNAMODB_TABLE} "
            f"in {AWS_REGION}: {exc}"
        ) from exc

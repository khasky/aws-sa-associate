"""
Minimal boto3 examples aligned with AWS Solutions Architect Associate topics.
Requires: pip install boto3, and AWS credentials (env, profile, or instance role).
"""

from __future__ import annotations

import json
import os


def caller_identity(sts_client) -> dict:
    return sts_client.get_caller_identity()


def s3_put_sse_kms(s3_client, bucket: str, key: str, kms_key_id: str, body: bytes) -> None:
    s3_client.put_object(
        Bucket=bucket,
        Key=key,
        Body=body,
        ServerSideEncryption="aws:kms",
        SSEKMSKeyId=kms_key_id,
    )


def s3_put_sse_s3(s3_client, bucket: str, key: str, body: bytes) -> None:
    s3_client.put_object(
        Bucket=bucket,
        Key=key,
        Body=body,
        ServerSideEncryption="AES256",
    )


def sqs_send_and_receive(sqs_client, queue_url: str) -> dict:
    send_resp = sqs_client.send_message(
        QueueUrl=queue_url,
        MessageBody=json.dumps({"source": "boto3_examples", "ok": True}),
    )
    recv_resp = sqs_client.receive_message(
        QueueUrl=queue_url,
        MaxNumberOfMessages=1,
        WaitTimeSeconds=2,
    )
    return {"send": send_resp, "receive": recv_resp}


def main() -> int:
    import boto3

    session = boto3.session.Session()
    region = session.region_name or os.environ.get("AWS_DEFAULT_REGION") or "us-east-1"

    sts = session.client("sts", region_name=region)
    ident = caller_identity(sts)
    print("STS caller identity:")
    print(json.dumps(ident, indent=2, default=str))

    bucket = os.environ.get("DEMO_BUCKET")
    kms_key = os.environ.get("DEMO_KMS_KEY_ID")
    if bucket and kms_key:
        s3 = session.client("s3", region_name=region)
        s3_put_sse_kms(s3, bucket, "demo/kms-object.txt", kms_key, b"kms demo body\n")
        print(f"Uploaded SSE-KMS object to s3://{bucket}/demo/kms-object.txt")
    elif bucket:
        s3 = session.client("s3", region_name=region)
        s3_put_sse_s3(s3, bucket, "demo/sse-s3-object.txt", b"sse-s3 demo body\n")
        print(f"Uploaded SSE-S3 object to s3://{bucket}/demo/sse-s3-object.txt")
    else:
        print("Skip S3 demo: set DEMO_BUCKET (and optional DEMO_KMS_KEY_ID for KMS upload).")

    queue_url = os.environ.get("DEMO_QUEUE_URL")
    if queue_url:
        sqs = session.client("sqs", region_name=region)
        out = sqs_send_and_receive(sqs, queue_url)
        print("SQS send/receive:")
        print(json.dumps(out, indent=2, default=str))
    else:
        print("Skip SQS demo: set DEMO_QUEUE_URL.")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

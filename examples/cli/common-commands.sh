#!/usr/bin/env bash
# Common AWS CLI patterns for SAA study. Requires AWS CLI v2 and configured credentials.
set -euo pipefail

echo "== Caller identity (STS) =="
aws sts get-caller-identity

echo
echo "== List S3 buckets (names only) =="
aws s3api list-buckets --query 'Buckets[].Name' --output table

echo
echo "== Example: upload with SSE-S3 to a bucket you own (set BUCKET) =="
# export BUCKET=my-bucket-name
if [[ -n "${BUCKET:-}" ]]; then
  echo "hello from SAA guide" > /tmp/saa-demo.txt
  aws s3 cp /tmp/saa-demo.txt "s3://${BUCKET}/demo/saa-demo.txt" \
    --sse AES256
  rm -f /tmp/saa-demo.txt
  echo "Uploaded to s3://${BUCKET}/demo/saa-demo.txt"
else
  echo "Skip: set BUCKET=your-bucket to run upload example."
fi

echo
echo "== Example: SQS send/receive (set QUEUE_URL from your queue) =="
if [[ -n "${QUEUE_URL:-}" ]]; then
  MSG_ID=$(aws sqs send-message \
    --queue-url "${QUEUE_URL}" \
    --message-body '{"test":"saa-demo"}' \
    --query 'MessageId' --output text)
  echo "Sent message: ${MSG_ID}"
  aws sqs receive-message \
    --queue-url "${QUEUE_URL}" \
    --max-number-of-messages 1 \
    --wait-time-seconds 2 \
    --attribute-names All || true
else
  echo "Skip: set QUEUE_URL=https://sqs.region.amazonaws.com/acc/name to run SQS example."
fi

echo
echo "== Useful read-only discovery (adjust region) =="
echo "aws ec2 describe-regions --query 'Regions[].RegionName' --output text"
echo "aws service-quotas list-aws-default-service-quotas --service-code ec2 --region us-east-1"

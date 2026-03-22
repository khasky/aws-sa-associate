# Hands-on code reference

This page ties conceptual topics to files under **`examples/`**. Run everything in a **non-production** account and delete resources when done.

---

## Prerequisites

- [AWS CLI v2](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html) configured (`aws configure` or SSO).
- **IAM permissions** to create the resources in each template (often `PowerUser` plus IAM for roles is not enough; use an admin sandbox or tailored policies).
- Optional: **Python 3.10+** and `pip install boto3`.

---

## CloudFormation

| File | What it demonstrates |
|------|----------------------|
| [examples/cloudformation/vpc-alb-ec2.yaml](../examples/cloudformation/vpc-alb-ec2.yaml) | VPC, public subnets, IGW, ALB, security groups |
| [examples/cloudformation/kms-s3-bucket.yml](../examples/cloudformation/kms-s3-bucket.yml) | KMS key + S3 bucket with default encryption |
| [examples/cloudformation/lambda-sqs-sample.yaml](../examples/cloudformation/lambda-sqs-sample.yaml) | SQS queue + Lambda subscriber + IAM role |

**Deploy (replace stack name and path):**

```bash
aws cloudformation deploy \
  --stack-name saa-demo-kms-s3 \
  --template-file examples/cloudformation/kms-s3-bucket.yml \
  --capabilities CAPABILITY_NAMED_IAM \
  --region us-east-1
```

**Delete:**

```bash
aws cloudformation delete-stack --stack-name saa-demo-kms-s3 --region us-east-1
```

Empty the S3 bucket (if required) before stack delete. CloudFormation may fail if the bucket is not empty.

---

## AWS CLI scripts

See [examples/cli/common-commands.sh](../examples/cli/common-commands.sh) for STS identity, S3 encryption, and SQS send/receive patterns.

---

## Python (boto3)

See [examples/python/boto3_examples.py](../examples/python/boto3_examples.py) for minimal **boto3** usage: STS caller identity, S3 put with **SSE-KMS**, SQS send/receive.

---

## Study workflow

1. Deploy a template in a sandbox region.
2. **Trace** resources in the console: IAM role trust + permissions, security group rules, routes.
3. **Delete** the stack and confirm billing-relevant resources are gone.

---

## Back to overview

Return to the [main README](../README.md).

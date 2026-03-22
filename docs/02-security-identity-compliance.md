# Security, identity & compliance

## AWS Identity and Access Management (IAM)

### Core concepts

- **Principal:** User, role, or federated identity performing an action.
- **Policy document:** JSON describing **Effect** (Allow/Deny), **Action**, **Resource**, optional **Condition**.
- **IAM role:** Temporary credentials via **STS AssumeRole**; preferred for workloads (EC2 instance profile, Lambda execution role, cross-account access).

### Policy types (exam-relevant)

| Type | Attached to | Use case |
|------|-------------|----------|
| Identity-based | User, group, role | What this principal can do |
| Resource-based | S3 bucket, KMS key, SNS topic | Who can access this resource |
| Permissions boundaries | IAM user/role | Maximum permissions cap |
| Service control policies (SCP) | OU/account in Organizations | Guardrails; does not grant permissions by itself |

**Evaluation:** Explicit **Deny** overrides Allow. For cross-account S3 access, you often need **both** identity policy on the role and **bucket policy** on the bucket.

### Best practices (high level)

- Prefer **roles** over long-lived access keys for applications.
- Use **least privilege**; break permissions into job roles.
- Enable **MFA** for human users with console access.

---

## Encryption

### AWS Key Management Service (KMS)

- **Customer managed keys (CMK):** Full control, rotation, key policies, audit (CloudTrail).
- **AWS managed keys:** Used by default for many services; less control.
- **Envelope encryption:** Data keys encrypted by master keys; common for S3, EBS.

**Exam angle:** “Must audit who decrypted data” → often **KMS with CloudTrail** and **customer managed keys**; understand **key policy** vs. IAM policy.

### Secrets Manager vs. Systems Manager Parameter Store

| Feature | Secrets Manager | Parameter Store (Standard/Advanced) |
|---------|-----------------|--------------------------------------|
| Automatic rotation | Native for RDS, etc. | Via Lambda (custom) |
| Cost | Higher | Lower for simple parameters |
| Use case | DB credentials, API keys needing rotation | Config, non-secret or simple secrets |

---

## Network security

- **Security groups:** Stateful, allow rules only, attached to ENI.
- **NACLs:** Stateless, subnet-level, allow/deny rules and ordering matter.
- **AWS WAF:** Layer 7 filtering on CloudFront, ALB, API Gateway; rate-based rules, geo blocking.
- **Shield:** Standard (included) vs. Advanced (DDoS response team, cost for large orgs).

---

## Compliance and governance (overview)

- **AWS Organizations:** Consolidate accounts; **SCPs** for policy guardrails.
- **AWS Config:** Record configuration changes; rules for compliance (e.g., “S3 bucket must be encrypted”).
- **CloudTrail:** API audit trail; organization trail for all accounts.

---

## Related code

See [examples/cloudformation/kms-s3-bucket.yml](../examples/cloudformation/kms-s3-bucket.yml) and [examples/python/boto3_examples.py](../examples/python/boto3_examples.py).

---

## Next

[03 – Networking & edge](03-networking-edge.md)

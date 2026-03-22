# Exam blueprint and study plan

## What SAA-C03 tests

The Solutions Architect – Associate exam checks whether you can **design secure, resilient, high-performing, and cost-optimized architectures** on AWS. You need:

- **Service capabilities and limits** (breadth over obscure API parameters).
- **Integration patterns** between services (e.g., API → Lambda → DynamoDB → SQS).
- **Trade-offs**: security vs. usability, latency vs. cost, consistency vs. availability.

Always download the latest **Exam Guide** PDF from the [certification page](https://aws.amazon.com/certification/certified-solutions-architect-associate/) for authoritative domain lists and weightings.

---

## How questions are framed

Typical patterns:

1. **Scenario + requirement:** “A company needs RPO of 1 hour and RTO of 15 minutes…”
2. **Constraint:** “Must not expose the database to the internet” / “Must use managed service only.”
3. **Pick the best answer:** Often two choices look reasonable but are weaker; one usually matches what AWS would recommend for that scenario.

**Techniques:**

- Underline **non-negotiables**: compliance, latency, cost ceiling, existing stack (e.g., on-premises Active Directory).
- Eliminate answers that **violate** a constraint (wrong region, public exposure, wrong consistency model).
- Prefer **managed** options that scale when the question allows it.

---

## Suggested study phases (8–12 weeks example)

| Phase | Focus | Activities |
|-------|--------|------------|
| **1 – Foundations** | Accounts, IAM, VPC, EC2, S3 | Read docs + draw VPC diagrams; S3 storage classes |
| **2 – Core platform** | RDS/DynamoDB, ALB/NLB, ASG, CloudWatch | Hands-on: multi-tier in VPC |
| **3 – Integration** | SQS, SNS, Lambda, API Gateway, EventBridge | Event-driven mini design |
| **4 – Depth** | KMS, CloudFront, Route 53, hybrid (VPN/Direct Connect overview) | Security boundaries, DNS failover |
| **5 – Exam skills** | Timed practice, weak-area review | Official practice + gap list |

Adjust duration to your prior AWS experience.

---

## Skills checklist (non-exhaustive)

- **Identity:** IAM users/roles/policies, SCPs (Organizations), resource policies vs. identity policies.
- **Network:** Subnets, routing, NACLs vs. security groups, VPC endpoints, Transit Gateway (conceptual).
- **Data:** S3 encryption and policies; RDS Multi-AZ vs. read replicas; DynamoDB keys and streams.
- **Operations:** CloudWatch metrics/alarms/logs; CloudTrail for audit; Systems Manager for patching/automation.

---

## Next steps

Continue with [02 – Security, identity & compliance](02-security-identity-compliance.md).

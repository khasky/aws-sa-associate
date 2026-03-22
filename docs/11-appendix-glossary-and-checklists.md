# Appendix: glossary and checklists

## Glossary (high-yield)

| Term | Meaning |
|------|---------|
| **AZ (Availability Zone)** | Isolated locations within a Region; fault isolation boundary |
| **Region** | Geographic area; services are **Regional** unless stated global (e.g., IAM is global; S3 bucket is Regional) |
| **ENI** | Elastic network interface; attaches SGs; can move with multi-homed designs |
| **Strong vs. eventual consistency** | DynamoDB: default reads eventually consistent; **strongly consistent** read option costs more RCUs |
| **Durability vs. availability** | S3 **durability** (11 nines for Standard); **availability** is separate SLA concept |
| **Connection draining** | ELB stops sending new requests to a deregistering target while allowing in-flight to complete |
| **Sticky sessions** | Session affinity on ALB/CLB (cookies); can affect cache behavior |

---

## Decision quick-reference (not exhaustive)

| Need | Often consider |
|------|----------------|
| **Shared file system across EC2 in many AZs** | Amazon EFS |
| **Block storage for one EC2 in one AZ** | Amazon EBS |
| **Object storage, API access, web-scale** | Amazon S3 |
| **Relational + managed patching/backups** | Amazon RDS / Aurora |
| **Key-value, unpredictable scale, ms latency** | Amazon DynamoDB |
| **Absorb traffic spikes between tiers** | Amazon SQS |
| **Fan-out notifications to many subscribers** | Amazon SNS |
| **Schedule or route events** | Amazon EventBridge |
| **Audit API calls account-wide** | AWS CloudTrail |
| **Application logs and metrics** | Amazon CloudWatch |
| **DDoS at edge with L7 rules** | AWS WAF + CloudFront / ALB |

---

## Exam-day checklist

- Confirm **exam appointment**, ID requirements, and **NDA** rules on the test provider site.
- Get **rest**; the exam is scenario-dense and benefits from steady reading comprehension.
- **Flag** uncertain questions and revisit if time allows.
- For each question, identify **hard constraints** before comparing answers.

---

## Back

[Main README](../README.md)

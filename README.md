# Everything you need to know to become AWS Solutions Architect Associate

Notes and walkthroughs for the **AWS Certified Solutions Architect – Associate** exam (**SAA-C03**). The layout follows a short course shape: concepts, how to choose between options, common patterns, and runnable examples under `examples/` that you can copy or trim.

> **Disclaimer:** AWS services, quotas, pricing, and exam blueprints change. Always verify critical facts in the [AWS Documentation](https://docs.aws.amazon.com/) and the [official exam guide](https://aws.amazon.com/certification/certified-solutions-architect-associate/) before the exam or for production design.

---

## Who this is for

- People studying for **SAA-C03** who care about coverage across services and about _which_ service fits a given constraint.
- Builders who already think in terms of the Well-Architected pillars (security, reliability, performance, cost, operations).

---

## Exam at a glance (SAA-C03)

| Item             | Detail                                         |
| ---------------- | ---------------------------------------------- |
| **Format**       | Multiple choice, multiple response             |
| **Length**       | 130 minutes (check current official page)      |
| **Delivery**     | Pearson VUE testing center or online proctored |
| **Prerequisite** | None (Associate level)                         |

### High-level domain areas (verify weights on AWS)

The blueprint groups skills into four domains (weights are approximate; confirm on AWS):

1. **Design secure architectures:** IAM, data protection, secure connectivity.
2. **Design resilient architectures:** multi-AZ, backups, fault tolerance.
3. **Design high-performing architectures:** scaling, caching, data access patterns.
4. **Design cost-optimized architectures:** right-sizing, storage tiers, governance.

---

## How to use this repo

1. Read **[Exam blueprint and study plan](docs/01-exam-blueprint-and-study-plan.md)** for pacing, resources, and how questions are usually phrased.
2. Work through the **topic guides** in order (02 → 09) or skip to weak areas.
3. Run or edit **[examples](examples/README.md)** (CloudFormation, AWS CLI, Python/boto3).

### Documentation map

| Guide                                                                                | Topics                                                 |
| ------------------------------------------------------------------------------------ | ------------------------------------------------------ |
| [01 – Exam blueprint & study plan](docs/01-exam-blueprint-and-study-plan.md)         | Domains, question style, study schedule                |
| [02 – Security, identity & compliance](docs/02-security-identity-compliance.md)      | IAM, KMS, Secrets Manager, WAF, Shield, organizations  |
| [03 – Networking & edge](docs/03-networking-edge.md)                                 | VPC, load balancing, Route 53, CloudFront, API Gateway |
| [04 – Compute](docs/04-compute.md)                                                   | EC2, Auto Scaling, containers, Lambda                  |
| [05 – Storage](docs/05-storage.md)                                                   | S3, EBS, EFS, FSx                                      |
| [06 – Data & databases](docs/06-data-and-databases.md)                               | RDS, Aurora, DynamoDB, caching, analytics overview     |
| [07 – Integration & serverless](docs/07-integration-serverless.md)                   | SQS, SNS, EventBridge, Step Functions                  |
| [08 – Observability & operations](docs/08-observability-operations.md)               | CloudWatch, CloudTrail, Systems Manager, deployment    |
| [09 – Resilience, patterns & cost](docs/09-resilience-patterns-cost.md)              | Multi-AZ/Region, DR tiers, Well-Architected, cost      |
| [10 – Hands-on code reference](docs/10-hands-on-code-reference.md)                   | Links to templates and scripts in `examples/`          |
| [11 – Appendix (glossary & checklists)](docs/11-appendix-glossary-and-checklists.md) | Quick terms, decision hints, exam-day checklist        |

### Code examples

| Location                                             | Contents                  |
| ---------------------------------------------------- | ------------------------- |
| [examples/README.md](examples/README.md)             | How to run samples safely |
| [examples/cloudformation/](examples/cloudformation/) | Sample templates          |
| [examples/cli/](examples/cli/)                       | AWS CLI patterns          |
| [examples/python/](examples/python/)                 | boto3 snippets            |

---

## Core mindset for the exam

- Pick the service that fits the **stated** constraints (RPO/RTO, compliance, latency, cost).
- Use **managed** services when they satisfy the requirements so you are not managing undifferentiated infrastructure.
- Know **trade-offs**: strong consistency vs. availability, sync vs. async coupling, and similar.
- **Read the stem**: region, public vs. private access, and hard requirements (“must use X”).

---

## Official and recommended references

- [AWS Certified Solutions Architect – Associate](https://aws.amazon.com/certification/certified-solutions-architect-associate/)
- [AWS Well-Architected Framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html)
- [AWS Documentation](https://docs.aws.amazon.com/) (service home pages + FAQs)

---

## License

Educational content in this repository is provided as-is for learning purposes. AWS is a trademark of Amazon.com, Inc. or its affiliates.

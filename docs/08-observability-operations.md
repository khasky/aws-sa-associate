# Observability & operations

## Amazon CloudWatch

### Metrics

- **Namespace/service metrics** (e.g., EC2 CPU, ALB request count): many are **free** at default resolution.
- **Custom metrics** from applications (PutMetricData); **high-resolution** (1s) available for custom metrics (additional cost).
- **Alarms:** Trigger on threshold breaches → **SNS**, **Auto Scaling**, **Lambda**, etc.

### Logs

- **Log groups / streams**; retention settings to control cost.
- **CloudWatch Logs Insights** for ad hoc queries across log groups.
- **Subscription filters** → Kinesis, Lambda, OpenSearch for streaming analysis.

### Dashboards & synthetics

- **Dashboards** for operational visibility.
- **CloudWatch Synthetics:** canaries to probe endpoints (availability, latency).

---

## AWS CloudTrail

- Records **API calls** (management events; data events optional, additional cost).
- **Organization trail:** one trail for all accounts in the Organization.
- **Log file integrity validation**; integrate with **CloudWatch Logs** and **EventBridge** for alerting on sensitive APIs.

**Exam:** “Audit who changed security groups” → **CloudTrail**.

---

## AWS Systems Manager

| Capability | Purpose |
|------------|---------|
| **Parameter Store** | Configuration and secrets (see overlap with Secrets Manager in [02](02-security-identity-compliance.md)) |
| **Session Manager** | Shell access to EC2 **without** SSH bastion or inbound port 22 |
| **Patch Manager** | OS patching at scale |
| **Run Command** | Execute scripts across fleet |
| **Inventory** | Installed software, network config |

---

## Deployment (Associate breadth)

- **CodeDeploy:** Deploy to EC2, on-premises, Lambda, ECS; **blue/green**, **rolling**.
- **CodePipeline / CodeBuild / CodeCommit:** CI/CD on AWS (know the roles each plays).

---

## AWS X-Ray

- **Distributed tracing** for microservices (Lambda, API Gateway, ECS, etc.).
- **Service map** and latency breakdown.

---

## Next

[09 – Resilience, patterns & cost](09-resilience-patterns-cost.md)

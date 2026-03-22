# Resilience, architecture patterns & cost

## High availability and disaster recovery

### Terms

- **RPO (Recovery Point Objective):** Maximum acceptable **data loss** (time).
- **RTO (Recovery Time Objective):** Maximum acceptable **downtime** to restore service.

### DR strategies (cost vs. speed)

| Strategy | RTO/RPO (typical) | Description |
|----------|-------------------|-------------|
| **Backup & restore** | Hours / hours | Cheapest; restore from backups to new infra |
| **Pilot light** | Medium | Minimal always-on core; scale out on disaster |
| **Warm standby** | Lower | Scaled-down duplicate in secondary region |
| **Active-active (multi-site)** | Lowest | Full capacity in multiple regions; most expensive |

### Multi-AZ vs. multi-Region

- **Multi-AZ** (e.g., RDS Multi-AZ, ASG across AZs): Survives **AZ** failure in one **Region**.
- **Multi-Region:** Survives **Region** outage; requires **data replication** (async), DNS (Route 53 failover), runbooks.

---

## AWS Well-Architected Framework (pillars)

1. **Operational excellence:** Run and monitor systems; automate and improve over time.
2. **Security:** Identity, detection, data protection, incident response.
3. **Reliability:** Recover from failure; scale resources when needed.
4. **Performance efficiency:** Match resources and patterns to load.
5. **Cost optimization:** Cut waste; measure and adjust.
6. **Sustainability:** Use capacity efficiently (newer pillar; know it is on the exam).

Use the **Well-Architected Tool** in the console for guided reviews.

---

## Cost optimization (exam favorites)

- **Right-size** EC2; **Savings Plans / Reserved** for steady workloads; **Spot** for flexible batch.
- **S3 lifecycle** to IA/Glacier; **delete** incomplete multipart uploads.
- **CloudWatch** retention; **delete** unused EBS snapshots; **release** unattached Elastic IPs.
- **Data transfer:** Minimize cross-AZ chatter; use **VPC endpoints** to avoid NAT charges for S3/DynamoDB where applicable.
- **Trusted Advisor** (Business/Enterprise support or limited free checks): Cost, security, fault tolerance hints.

---

## Common architectural patterns

- **Static + dynamic:** CloudFront + S3 for static assets; ALB + EC2/ECS/Lambda for dynamic.
- **Caching:** ElastiCache / DAX / CloudFront to reduce origin/database load.
- **Decoupling:** **SQS** between tiers to absorb load and isolate failures.
- **Idempotency** for retries in distributed systems (important with SQS/Lambda).

---

## Next

[10 – Hands-on code reference](10-hands-on-code-reference.md)

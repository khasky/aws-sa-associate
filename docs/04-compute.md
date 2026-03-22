# Compute

## Amazon EC2

### Instance fundamentals

- **AMI:** OS image + optional software; can be copied across regions.
- **Instance types:** Families optimized for compute (C), memory (R), general (M), storage (I/D), GPU, etc.
- **Tenancy:** Shared (default), Dedicated Host/Instance for licensing/compliance edge cases.

### Purchasing options (exam)

| Option | Trade-off |
|--------|-----------|
| **On-Demand** | Highest flexibility; no commitment |
| **Savings Plans / Reserved Instances** | Lower cost for steady-state predictable usage |
| **Spot Instances** | Up to ~90% discount; can be interrupted; good for fault-tolerant/batch work |
| **Dedicated Hosts** | Physical server binding; licensing use cases |

### Placement groups

- **Cluster:** Low latency within AZ (HPC-style).
- **Spread:** Distinct underlying hardware (small number per group).
- **Partition:** Large scale; isolate failures within partitions.

---

## Auto Scaling

- **Auto Scaling groups:** Maintain desired capacity across AZs; scale on **CloudWatch** metrics or schedules.
- **Health checks:** EC2 status vs. ELB health. Wire these to the load balancer so traffic only hits healthy targets.

---

## Containers (Associate depth)

- **Amazon ECS:** AWS-native orchestration; **Fargate** = serverless tasks (no EC2 to manage).
- **Amazon EKS:** Managed Kubernetes control plane; worker nodes on EC2 or Fargate.
- **ECR:** Private container registry.

**Pattern:** ALB → ECS service tasks (Fargate) in private subnets; pull images from ECR via VPC endpoints or NAT.

---

## AWS Lambda

- **Event-driven** compute: pay per invocation and duration (GB-second).
- **Limits:** Memory, timeout, deployment package size, concurrency (account/region soft limits).
- **VPC integration:** Cold start implications; ENIs for private resource access.
- **Destinations:** SQS, SNS, Lambda, EventBridge for async success/failure routing.

**When to choose:** Short, spiky, or event-driven work. For long-running or steady workloads, EC2 or ECS is often the better fit.

---

## Related code

Lambda + API patterns: [docs/10-hands-on-code-reference.md](10-hands-on-code-reference.md) and [examples/python/boto3_examples.py](../examples/python/boto3_examples.py).

---

## Next

[05 – Storage](05-storage.md)

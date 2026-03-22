# Networking & edge

## Amazon VPC

### Building blocks

- **VPC:** Isolated network in a Region; **CIDR** block (e.g., 10.0.0.0/16).
- **Subnets:** Tied to a single **Availability Zone**; public (route to Internet Gateway) vs. private.
- **Route tables:** Determine next hop (local, IGW, NAT gateway, VPC endpoint, peering, Transit Gateway).
- **Internet Gateway (IGW):** Horizontally scaled; enables inbound/outbound internet for public subnets.
- **NAT Gateway / NAT Instance:** Outbound internet for **private** subnets; NAT GW is managed and preferred for new designs.

### Connectivity patterns

| Pattern | When |
|---------|------|
| **VPC Peering** | Simple private connectivity between two VPCs (non-transitive). |
| **Transit Gateway** | Hub-and-spoke; many VPCs or hybrid connectivity at scale. |
| **Site-to-Site VPN** | Encrypted connection from on-premises to AWS (over internet). |
| **Direct Connect** | Private network path to AWS; consistent latency; higher setup lead time. |

### VPC endpoints

- **Gateway endpoint (S3, DynamoDB):** Free; routes traffic to AWS services **without** internet/NAT.
- **Interface endpoints (PrivateLink):** ENI in subnet; for many AWS and partner services; hourly + data charges.

**Exam tip:** “Keep traffic inside AWS network / avoid internet” → **VPC endpoints** or **PrivateLink**.

---

## Elastic Load Balancing

| Type | Layer | Typical use |
|------|-------|-------------|
| **Application Load Balancer (ALB)** | HTTP/HTTPS | Path/host routing, containers, Lambda targets |
| **Network Load Balancer (NLB)** | TCP/UDP | Extreme performance, static IP, preserve client IP |
| **Gateway Load Balancer** | Layer 3 | Inline appliances (firewall, IDS) |

**Health checks** drive which targets receive traffic; configure to match application readiness.

---

## Amazon Route 53

- **Routing policies:** Simple, weighted, latency-based, failover, geolocation, geoproximity, multivalue.
- **Health checks:** For DNS failover to a standby region or endpoint.
- **Private hosted zones:** DNS names resolvable only inside associated VPCs.

---

## Amazon CloudFront

- Global **CDN**: cache at edge locations; reduce origin load and latency.
- **Origins:** S3, ALB, API Gateway, custom HTTP.
- **Signed URLs/cookies** for restricted content distribution.

---

## Amazon API Gateway

- **REST, HTTP, WebSocket** APIs.
- Integration with **Lambda**, HTTP backends, AWS services.
- **Throttling, API keys, usage plans** for consumer management.
- **Caching** (REST) to reduce backend calls.

---

## Related code

[examples/cloudformation/vpc-alb-ec2.yaml](../examples/cloudformation/vpc-alb-ec2.yaml): small multi-AZ-style layout (tune to your account limits).

---

## Next

[04 – Compute](04-compute.md)

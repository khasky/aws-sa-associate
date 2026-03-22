# Integration & serverless

## Messaging and events

### Amazon SQS

- **Queues** for decoupling producers and consumers.
- **Standard:** At-least-once delivery; **best-effort** ordering.
- **FIFO:** Exactly-once processing, strict order **per message group**; throughput limits vs. Standard.
- **Visibility timeout:** Consumer processing window before message visible again.
- **Dead-letter queues (DLQ):** Isolate poison messages after max receives.

**Pattern:** Web tier → **SQS** → workers (Lambda/EC2); absorb spikes, improve resilience.

### Amazon SNS

- **Pub/sub** fan-out to many subscribers (HTTP, Lambda, SQS, email, SMS, mobile push).
- Often combined with **SQS**: SNS → multiple SQS queues for parallel processing.

### Amazon EventBridge

- **Event bus** (default + custom + partner): Route events with **rules**; schema registry.
- **Scheduled** rules (cron/rate) without managing servers.

### Amazon Kinesis (overview)

- **Data Streams:** Real-time, scalable streaming; shards for throughput; consumers with **enhanced fan-out** option.
- **Data Firehose:** Load stream into S3, Redshift, OpenSearch, etc. (near real-time delivery).
- **Video Streams:** Video ingestion/processing.

---

## Orchestration

### AWS Step Functions

- **State machines** for workflows: sequence, parallel, choice, **map** state for fan-out.
- **Standard** vs. **Express** workflows (duration, cost, use case).
- Integrates with Lambda, ECS, many AWS services.

---

## API + compute

- **API Gateway** + **Lambda** = REST/HTTP APIs without servers.
- **Cognito** for user pools (authentication) + API authorizers (Associate-level familiarity).

---

## Related code

See [examples/cloudformation/lambda-sqs-sample.yaml](../examples/cloudformation/lambda-sqs-sample.yaml) and [10-hands-on-code-reference.md](10-hands-on-code-reference.md).

---

## Next

[08 – Observability & operations](08-observability-operations.md)

# Data & databases

## Relational: Amazon RDS and Aurora

### Amazon RDS

- Managed **MySQL, PostgreSQL, MariaDB, Oracle, SQL Server**.
- **Multi-AZ:** Synchronous standby in another AZ for **high availability** (automatic failover); not primarily for read scaling.
- **Read replicas:** **Asynchronous** copies; **read scaling** and **DR** (promote to standalone); cross-region replicas for DR.
- **Backups:** Automated snapshots + transaction logs; set **retention**; **point-in-time recovery (PITR)** within window.

**Exam:** “AZ failure, minimal downtime” for DB → often **Multi-AZ RDS**. “Read-heavy” → **read replicas** + possibly **caching**.

### Amazon Aurora

- **Aurora MySQL/PostgreSQL-compatible**; storage grows automatically in 10 GB increments.
- **Aurora replicas** (up to 15) share the same storage cluster; faster failover than traditional replicas for many cases.
- **Global Database:** Primary region + read-only secondary regions (low RPO cross-region for reads).

---

## NoSQL: DynamoDB

- **Fully managed** key-value and document store; **single-digit millisecond** latency at scale.
- **Primary key:** Partition key, or partition + sort key.
- **Secondary indexes:** **GSI** (different partition key), **LSI** (same partition key, alternate sort key). GSIs are eventually consistent; know what that implies for reads.
- **Streams:** Ordered change feed; trigger Lambda, replicate to ES, etc.
- **DAX:** In-memory cache for DynamoDB (microsecond read latency for cache hits).

**Access patterns:** Design **up front**; avoid “relational joins” thinking. **Hot partitions** if partition key skewed.

---

## Caching: ElastiCache

- **Redis** or **Memcached**; offload reads from RDS/DynamoDB; session stores.
- **Redis:** Persistence options, replication, clustering; richer data structures.

---

## Analytics & search (Associate breadth)

- **Amazon OpenSearch Service:** Managed search/analytics (successor to Elasticsearch use cases on AWS).
- **Amazon Athena:** SQL over **S3** (data lake); serverless; pay per query scanned (optimize with partitions, formats like Parquet).
- **AWS Glue:** ETL and **Data Catalog** for lake house patterns.
- **Amazon Redshift:** Data warehouse (columnar); **Spectrum** query S3; **Concurrency Scaling** for burst queries.

---

## Migration (common exam mentions)

- **AWS DMS (Database Migration Service):** Homogeneous/heterogeneous DB migration and ongoing replication.
- **AWS SCT (Schema Conversion Tool):** Convert schemas (e.g., Oracle → PostgreSQL).
- **Snow Family:** Snowball/Snowmobile for **large offline** data transfer when network is too slow/expensive.

---

## Next

[07 – Integration & serverless](07-integration-serverless.md)

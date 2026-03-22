# Storage

## Amazon S3

### Core ideas

- **Globally unique bucket names**; **region** choice matters for latency/compliance.
- **Objects** are key-value; **prefixes** behave like folders but are flat namespace.
- **Consistency:** Read-after-write for new objects; **list** eventually consistent (know exam nuance from current docs).

### Storage classes (high level)

| Class | Use case |
|-------|----------|
| **S3 Standard** | Frequent access |
| **S3 Intelligent-Tiering** | Unknown/changing access patterns |
| **S3 Standard-IA / One Zone-IA** | Infrequent access; One Zone cheaper, less AZ resilience |
| **S3 Glacier Instant Retrieval / Flexible Retrieval / Deep Archive** | Archive; retrieval time vs. cost |

**Lifecycle policies** transition objects between tiers or expire them.

### Security & access

- **Bucket policies** (resource-based) + **IAM** (identity-based).
- **Block Public Access:** account- and bucket-level safety defaults.
- **Encryption:** SSE-S3, SSE-KMS, SSE-C (customer-provided keys); **default encryption** on bucket.

### Performance

- **Multipart upload** for large objects.
- **S3 Transfer Acceleration** via CloudFront edge (extra cost).
- **Prefix scaling:** high request rates by spreading keys across prefixes (if you see “randomize prefix” in older material, check current AWS guidance for hot keys).

---

## Amazon EBS

- **Block storage** attached to EC2 in the **same AZ**.
- **Volume types:** gp3 (general SSD, configurable IOPS/throughput), gp2, io1/io2 (provisioned IOPS), st1/sc1 (HDD throughput/cold).
- **Snapshots:** Incremental, **region**-local; copy snapshots for DR to another region.
- **Encryption:** Often KMS-backed; snapshot sharing requires encrypted copies with controlled keys.

---

## Amazon EFS

- **NFS** file system; **POSIX**; mounts to many EC2 instances **across AZs** in a region.
- Good for **shared** content, CMS, or HPC scratch space. It is not a database replacement.

---

## AWS Storage Gateway (overview)

- Hybrid storage: **File Gateway** (NFS/SMB → S3), **Volume Gateway**, **Tape Gateway** for backup/archive integration with on-premises.

---

## Related code

S3 + KMS template: [examples/cloudformation/kms-s3-bucket.yml](../examples/cloudformation/kms-s3-bucket.yml).

---

## Next

[06 – Data & databases](06-data-and-databases.md)

# Day 03 - Lab 04: Delta Reliability and Corrections

**Status: COMPLETED**

## Identity

- Student: Abdullah Bin Mana
- Date: 2026-12-03
- Course commit: e5d3d6977e9ae159b2df23e6d41625fd1029131f
- Environment: Google Colab CPU
- Python: 3.12.13
- Apache Spark: 3.5.8
- Delta Lake: 3.3.3
- Dataset: MASAR_SMALL_V1
- Dataset manifest SHA-256: 20a7e45bed2980b9394c10e8532da3b9f40f614366bb2df26a88610253e768e3

## What ran

- Notebook: day03/STUDENT.ipynb
- Restored the Day 02 handoff successfully.
- Restored files: 894.
- Lab 04A: Transactions and Corrections.
- Lab 04B: Maintenance and Recovery.
- All 13 validation checks passed.

## Evidence and interpretation

### Lab 04A - Transactions

| Validation | Observed result |
|---|---|
| Corrected trip | SYN_T0001 |
| Corrected fare | SAR 23.00 |
| Rows before correction | 75 |
| Rows after correction | 75 |
| Delta version before correction | 1 |
| Delta version after correction | 2 |
| Prior version read | 1 |
| Identical revision replay | Values preserved |
| Stale revision | Values preserved |
| Same-revision conflict | Rejected |
| Mixed valid-invalid batch | Rejected atomically |

The revision-aware MERGE updates the approved
business value without creating duplicate trips.
The business grain remains one row per trip_id.

### Lab 04B - Maintenance and Recovery

| Operation | Rows | Delta version |
|---|---:|---:|
| Initial recovery copy | 75 | 0 |
| After DELETE | 74 | 1 |
| After RESTORE | 75 | 2 |

- Unexpected schema changes were rejected.
- Approved schema evolution preserved business values.
- Compaction preserved business values.
- DELETE affected only the isolated recovery copy.
- RESTORE created a new Delta commit.
- The trusted Silver table remained unchanged.
- VACUUM was executed in dry-run mode only.
- Retention period: 168 hours.
- VACUUM candidates: 0.
- Files deleted by VACUUM: 0.

## Rerun and recovery

The business digest before deletion and after
restoration was identical:

1321d375742d806a1f0fef82be9e2862af04f5d18f3a976792a6b1d9aa1b4383

Delta history recorded WRITE, DELETE and RESTORE.
The restored content matched the original recovery
copy even though a new Delta version was created.

## Decision and next step

Use revision-aware corrections, reject conflicting
revisions, and preserve transaction history.

Perform destructive maintenance experiments on
isolated copies rather than trusted Silver tables.

The local tests demonstrate correctness and recovery
for this dataset, but do not establish production
scalability, concurrent writer safety or crash recovery.

Continue to Day 04 using the saved Day 03 handoff.

## Evidence

- Notebook: day03/STUDENT.ipynb
- Metrics: outputs/day03_metrics.json
- Daily reflection: REFLECTION.md

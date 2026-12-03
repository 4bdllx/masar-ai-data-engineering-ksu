# Lab 06 — Data Quality and Quarantine

**Status: COMPLETED**

## Run Identity

- Student: Abdullah Bin Mana
- Run date: 2026-12-03
- Course source commit: e5d3d6977e9ae159b2df23e6d41625fd1029131f
- Dataset manifest SHA-256: 20a7e45bed2980b9394c10e8532da3b9f40f614366bb2df26a88610253e768e3 (from the restored Bronze report).
- Environment: Google Colab, CPU, Python 3.12.13, Java 17
- PySpark: 3.5.8
- Delta Lake: 3.3.3
- Great Expectations: 1.7.0
- kafka-python: 2.2.15


## Execution

Executed native Great Expectations validation, quarantine,
Delta readback and clean-candidate revalidation.

## Observed Results

| Validation stage | Rows | Result |
|---|---:|---|
| Trusted dataset | 75 | Passed |
| Mixed candidate | 82 | Rejected |
| Quarantined records | 7 | Isolated |
| Revalidated candidate | 75 | Approved |

All nine native quality checks passed.

## Quarantine Evidence

| Record | Reason | Observed defect |
|---|---|---|
| Missing ID | MISSING_TRIP_ID | Null trip identifier |
| SYN_BAD002 | INVALID_FARE | SAR -5.00 |
| SYN_BAD003 | UNKNOWN_DRIVER | SYN_D999 |
| SYN_BAD004 | INVALID_TIMESTAMP | Null start timestamp |
| SYN_BAD005 | INVALID_DURATION | -28800 seconds |
| SYN_BAD006 | INVALID_DISTANCE | 0.00 km |
| SYN_BAD007 | INVALID_CITY | Null city |

Quality rule version: MASAR_QUALITY_V1.

## Interpretation

The mixed candidate was intentionally rejected.
The seven invalid records were isolated with explicit
reason codes and preserved raw business JSON.

The remaining 75 rows were independently revalidated
before approval. Delta readback confirmed that approved
business contents matched the trusted data.

The failed candidate was not promoted, and the original
Silver table remained unchanged.

Great Expectations Data Docs existed for all three cases.

## Operational Monitoring

Observed candidate volume: 82 rows.
Expected trusted volume: 75 rows.
Quarantined rows: 7.
Quarantine rate: 8.54%.

Proposed action threshold: block promotion whenever a
required quality check fails or the fixed completeness
contract is violated.

The 75-row completeness threshold belongs to this
controlled teaching dataset, not a production SLA.

## Limitations

The experiment uses synthetic data and deliberately
introduced defects. Production quality thresholds,
alerting and access controls require separate design.

Deprecation warnings appeared during execution but did
not prevent successful validation.

## Evidence

- day04/STUDENT.ipynb
- student/results/day04/
- student/day04/REFLECTION.md

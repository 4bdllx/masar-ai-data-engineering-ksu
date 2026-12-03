# Day 02 — Lab 03 Evidence Notes

**Status: Completed**

## Identity
- Student: Abdullah Bin Mana
- Date: 2026-12-03
- Code commit: e5d3d6977e9ae159b2df23e6d41625fd1029131f
- Dataset manifest SHA-256: 20a7e45bed2980b9394c10e8532da3b9f40f614366bb2df26a88610253e768e3
- Environment: Google Colab CPU
- Python: 3.12.13
- PySpark: 3.5.8
- Delta Lake: 3.3.3
- dbt-core: 1.9.8

## What ran
- Lab 03A: Typed staging tables.
- Lab 03B: Incremental Silver processing.
- Lab 03C: Native dbt validation and documentation.

## Evidence and interpretation

### Staging
- Trips: 144 rows.
- Drivers: 6 rows.
- GPS events: 216 rows.
- All five staging checks passed.
- Duplicate trip receipts were retained at staging.

### Incremental Silver
- Business key: trip_id.
- Original unique trips: 72.
- Late arrivals: 3.
- Final unique trips: 75.
- Total fare: SAR 1875.60.
- All five Silver checks passed.

### Native dbt validation

| Phase | Trips | Total fare (SAR) |
|---|---:|---:|
| Base | 72 | 1794.60 |
| Rerun | 72 | 1794.60 |
| Late | 75 | 1875.60 |
| Late replay | 75 | 1875.60 |

Status: PASSED_DBT_NATIVE.
Four phases completed without errors.
Six models and three sources were documented.

## Rerun and recovery
The Day 1 handoff was successfully restored into a
separate workspace containing 48 restored files.

Replaying the same input preserved the business
counts and fare totals. This demonstrates idempotency
for the tested scenarios, not physical file equality.

## Decision and next step
Use trip_id as the unique business key and retain
valid late arrivals without duplicating existing trips.
Continue to Delta reliability and revision-aware
corrections in Day 3.

## Limitations
The fixed teaching dataset does not establish
production scalability or performance.

## Evidence
- outputs/day02_metrics.json
- outputs/dbt_validation_39ecv1un/reports/dbt_attempt.json
- day02/STUDENT.ipynb
- REFLECTION.md

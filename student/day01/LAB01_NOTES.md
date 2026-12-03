# Day 1 — Lab 01 evidence notes

**Status: Completed**

## Identity

- Student: Abdullah Bin Mana
- Run date: 2026-12-03
- Code commit: e5d3d6977e9ae159b2df23e6d41625fd1029131f
- Environment: Google Colab CPU
- Python: 3.12.13
- PySpark: 3.5.8
- Delta Spark: 3.3.3
- Dataset manifest SHA-256: 20a7e45bed2980b9394c10e8532da3b9f40f614366bb2df26a88610253e768e3


## What ran
Executed source inspection, business key selection,
and Bronze ingestion using the Day 01 notebook.

## Evidence and interpretation
- Source trips: 72
- Drivers: 6
- GPS events: 216
- Missing required fields: 0
- Duplicate source keys: 0
- Invalid relationships: 0
- Bronze trip receipts: 144
- Unique business trips: 72
- All seven Bronze verification checks passed.

The driver_id experiment returned 6 distinct values
and triggered the expected assertion.
Using trip_id returned 72 distinct values.

Bronze preserves raw delivery records rather than
one row per unique business trip.

Evidence: source_inspection.json, day01_metrics.json,
and Day 01 Lab 01 notebook outputs.

## Rerun and recovery
The base_001 and replay_002 batches each delivered
72 trip records. The receipt count increased to 144,
while the unique business trip count remained 72.
The initial Delta snapshot was retained.
A full workspace recovery was not tested in this lab.

## Decision and next step
Use trip_id as the business key and preserve raw
delivery history for auditing and traceability.
Deduplication and typing belong in Silver.

## Daily question
See REFLECTION.md.

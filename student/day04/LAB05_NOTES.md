# Lab 05 — Native Event Streaming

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

Restored the Day 3 handoff containing 1,066 files and
continued the existing project workspace.

Started a healthy local Kafka broker and executed the
native Kafka, Spark Structured Streaming and Delta pipeline.

## Observed Results

| Phase | Transport rows | Unique business events |
|---|---:|---:|
| Base | 216 | 216 |
| Clean restart | 216 | 216 |
| Replay | 218 | 216 |
| Late event | 219 | 217 |

All 13 native streaming checks passed.

## Evidence and Interpretation

- Producer and consumer offsets reconciled.
- Transport keys remained unique.
- The same checkpoint was used across all four phases.
- Query identity was preserved across restarts.
- Execution identifiers changed across restarts.
- Actual checkpoint files were present.
- Source JSON and business-event contents were preserved.
- Delta readback confirmed 217 unique business events.
- All events linked to trusted trips.
- The late event was retained.

## Design Decision

Transport identity is represented by topic, partition and
offset. Business identity is represented by event_id.

Two additional replay deliveries increased transport rows
from 216 to 218 without increasing unique business events.

The late event increased both counts by one because it
represented a new business observation.

## Monitoring

Observed final transport volume: 219 rows.
Observed unique business events: 217.

The two additional deliveries were explained by replay.
An unexplained difference would require offset reconciliation
and inspection of duplicate or conflicting event payloads.

## Limitations

This experiment demonstrates local checkpoint recovery and
business-event deduplication. It does not establish
distributed broker failover or production scalability.

## Evidence

- day04/STUDENT.ipynb
- student/results/day04/
- student/day04/REFLECTION.md

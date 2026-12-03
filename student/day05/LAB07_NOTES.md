# Lab 07 - Gold Products and Release Recovery

**Status: COMPLETED**

## Execution identity

- Student: Abdullah Bin Mana
- Run date: 2026-12-03
- Course source commit: e5d3d6977e9ae159b2df23e6d41625fd1029131f
- Dataset manifest SHA-256: 20a7e45bed2980b9394c10e8532da3b9f40f614366bb2df26a88610253e768e3 (from the restored Bronze report).
- Environment: Google Colab, Python 3.12.13, Java 17
- PySpark: 3.5.8
- Delta Lake: 3.3.3
- Runtime: 2026.07


## What ran

Executed the Day 5 notebook using the restored Day 4
handoff. The restoration created 1,377 files in a
separate workspace while preserving previous documentation.

## Recovery evidence

All four native recovery checks passed:

- Injected failure was observed.
- Previous release was preserved.
- Rebuilt release received a new identity.
- Rebuilt data content matched the expected content.

## Interpretation

A failed candidate release must not replace the last
successful release. Recovery creates a new release
identity while preserving equivalent business content.

## Evidence

- Executed notebook: day05/STUDENT.ipynb
- Metrics: outputs/day05_metrics.json
- Validation scope: DAY05_NATIVE_RECOVERY

## Limitations

The experiment demonstrates recovery within the local
course environment. It does not establish distributed
failover, concurrent publication safety or production SLAs.

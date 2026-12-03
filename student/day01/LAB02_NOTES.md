# Day 1 — Lab 02 evidence notes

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
Executed the hypothetical cost model and the native
CSV versus Delta version 0 benchmark.

## Evidence and interpretation
- Always-on cost: 1460 TU
- Scheduled cost: 185 TU
- Difference: 1275 TU
- Cost reduction: 87.33%
- Trip rows: 72
- Non-null fares: 72
- Total fare: 1794.60 SAR
- CSV median: 0.293121 seconds
- Delta median: 2.099374 seconds

Both formats were compared using the same
business aggregation.

Evidence: cost_model_result.json and
Day 01 Lab 02 notebook outputs.

## Rerun and recovery
Four measurements were collected per format.
Elapsed times varied between repetitions.
The benchmark validation completed without error.

## Decision and next step
Scheduled compute reduces hypothetical cost
under the stated assumptions.
CSV was faster in this small experiment, but
this does not establish a universal advantage.
TU represents teaching units, not actual prices.

## Daily question
See REFLECTION.md.

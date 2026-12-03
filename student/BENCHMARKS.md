# Benchmark evidence

**Status: Day 01 documented**

## Measurement contract
- Environment: Google Colab CPU
- Python: 3.12.13
- Spark: 3.5.8
- Input size: 72 trip rows
- Repetitions: 4 per format
- Query: Trip count and fare aggregation
- Total fare: 1794.60 SAR
- Benchmark validation completed successfully.
- Warm-up and caching settings were not independently verified.

## Observed values

| Format | Median (s) | Minimum (s) | Maximum (s) |
|---|---:|---:|---:|
| CSV | 0.293121 | 0.167416 | 0.410976 |
| Delta v0 | 2.099374 | 1.649475 | 3.241561 |

## Hypothetical cost model
- Always-on: 1460 TU
- Scheduled: 185 TU
- Reduction: 87.33%

## Limits
The small local benchmark cannot establish
production scalability, actual cloud costs,
or guaranteed performance improvements.

Evidence: Day 01 Lab 02 notebook outputs.

## Day 02 — Correctness validation

| Phase | Trips | Total fare (SAR) |
|---|---:|---:|
| Base | 72 | 1794.60 |
| Rerun | 72 | 1794.60 |
| Late | 75 | 1875.60 |
| Late replay | 75 | 1875.60 |

The replay preserved business counts and fare totals.
These are correctness observations, not performance
benchmarks or cloud-cost measurements.

## Day 03 - Reliability and recovery validation

These observations measure correctness, not performance.

| Scenario | Observed result |
|---|---|
| Approved fare correction | SAR 23.00 |
| Silver business rows | 75 |
| Transaction validation | 6 of 6 passed |
| Maintenance validation | 7 of 7 passed |
| Recovery before deletion | 75 rows |
| Recovery after deletion | 74 rows |
| Recovery after restoration | 75 rows |
| VACUUM files deleted | 0 |

The recovery business digest matched before deletion
and after restoration.

No performance improvement or cloud-cost saving
was measured during Day 03.

Evidence: day03/LAB04_NOTES.md and
outputs/day03_metrics.json.

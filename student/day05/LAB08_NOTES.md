# Lab 08 - BI and Time-Aware AI Products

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


## Data product contracts

| Product | Grain |
|---|---|
| gold.zone_hourly_demand | Zone and hour |
| gold.driver_daily | Driver and day |
| bi.dim_zone | Zone |
| bi.dim_driver | Driver |
| bi.dim_date | Date |
| bi.fact_trips | Individual trip |
| ai.zone_hourly_features | Zone, cutoff and prediction horizon |
| ai.zone_hourly_labels | Zone and prediction hour |

## Observed BI results

| Zone | Trips | Fare (SAR) |
|---|---:|---:|
| Dammam | 25 | 670.40 |
| Jeddah | 25 | 625.20 |
| Riyadh | 25 | 585.00 |
| Total | 75 | 1880.60 |

All 16 native serving checks passed, including schema
validation, key uniqueness, foreign-key integrity,
grain reconciliation and feature availability.

Events were aggregated before joining to prevent
multiplication of trip-level records.

## Time-aware AI evidence

The Dammam feature example showed:

- Decision cutoff: 2026-06-04T03:05:00Z
- Prediction hour: 2026-06-04T04:00:00Z
- History window start: 2026-06-03T03:05:00Z
- Completed historical trips: 8
- Average duration: 1470 seconds
- Latest source availability: 2026-06-04T03:00:00Z
- History available: True

The selected historical feature values were [8, 8, 8].

The future target was NULL with status UNOBSERVED.
An unobserved target is not equivalent to zero demand.

## Interpretation

The BI and AI tables serve different analytical purposes.
Their different row counts reflect different grains,
not missing trips.

## Evidence

- Validation scope: DAY05_NATIVE_SERVING
- Metrics: outputs/day05_metrics.json
- Executed notebook: day05/STUDENT.ipynb
- Daily reflection: student/day05/REFLECTION.md

## Limitations

The dataset is synthetic and small. The feature checks
demonstrate temporal eligibility for the tested scenario,
not predictive accuracy or production model performance.

# Masar — Modern Data Engineering for AI Systems

**Student:** Abdullah Bin Mana

**Course:** Modern Data Engineering for AI Systems
(SDA-DSC-214)

**Course materials:** Meaad Al-Marri

## Project objective
Build a reliable data engineering pipeline for
transportation data using the Bronze, Silver,
and Gold architecture to support analytics
and AI-ready data products.

## Architecture
Source data → Bronze → Silver → Gold → BI and AI

## Day 01 — Completed
- Inspected source data and relationships.
- Selected the correct business key.
- Preserved raw deliveries using Spark and Delta Lake.
- Verified 144 raw receipts and 72 unique trips.
- Compared hypothetical compute costs.
- Benchmarked CSV and Delta storage reads.

## Observed results
- Unique trips: 72
- Drivers: 6
- GPS events: 216
- Bronze trip receipts: 144
- Total fare: 1794.60 SAR
- Hypothetical cost reduction: 87.33%

## Evidence
- [Lab 01](day01/LAB01_NOTES.md)
- [Lab 02](day01/LAB02_NOTES.md)
- [Daily reflection](day01/REFLECTION.md)
- [Benchmarks](BENCHMARKS.md)
- [Decisions](DECISIONS.md)

## Project progress
All five days and eight practical labs have been completed successfully, with execution results, technical documentation, and validation evidence.

## Acknowledgments
Developed using course materials by Meaad Al-Marri
as part of SDAIA Academy training.

https://github.com/almiyead-rgb/masar-ai-data-engineering-ksu

#SDAIAAcademy

## Day 02 — Silver, ELT and dbt

Day 2 successfully transformed Bronze receipts into
typed staging tables and deduplicated Silver records.

The incremental pipeline processed three late trips
and produced 75 unique trips with a total fare of
SAR 1875.60. Replaying the same delivery preserved
these results.

Native dbt validation completed four phases without
errors and documented six models and three sources.

The successful Day 1 handoff restoration also
demonstrated continuity between daily sessions.

### Evidence
- [Lab 03 Notes](day02/LAB03_NOTES.md)
- [Day 02 Reflection](day02/REFLECTION.md)
- [Day 02 Notebook](../day02/STUDENT.ipynb)

**Day 02 implementation: Completed.**

## Day 03 - Delta Reliability and Corrections

**Status: Completed**

Day 03 extended the Silver layer with reliable
revision-aware corrections, transaction validation,
schema management and recovery procedures.

### Results

- Successfully restored the Day 02 project.
- Corrected trip SYN_T0001 to SAR 23.00.
- Preserved all 75 unique business trips.
- Prevented duplicate correction during replay.
- Rejected stale and conflicting changes as appropriate.
- Verified atomic rejection of an invalid batch.
- Recovered a deleted trip using Delta RESTORE.
- Preserved trusted Silver data.
- Passed all 13 validation checks.

### Technical approach

Delta Lake MERGE, schema enforcement, controlled
schema evolution, transaction history, time travel,
compaction, RESTORE and VACUUM dry-run validation.

### Evidence

- [Day 03 Notebook](../day03/STUDENT.ipynb)
- [Lab 04 Notes](day03/LAB04_NOTES.md)
- [Daily Reflection](day03/REFLECTION.md)

The validated Silver layer is ready for Day 04.

## Day 4 — Streaming, Quality and Governance

**Status: Completed**

Implemented and validated native Kafka ingestion with
Spark Structured Streaming and Delta Lake.

### Key Results

- Restored 1,066 files from the Day 3 handoff.
- Processed 219 transport deliveries.
- Retained 217 distinct business events.
- Verified checkpoint restart and replay handling.
- Passed all 13 native streaming checks.
- Rejected an invalid 82-row candidate.
- Quarantined seven defective records with reason codes.
- Approved 75 rows after independent revalidation.
- Passed all nine native quality checks.
- Preserved the original trusted Silver dataset.
- Documented governance and operational monitoring.

### Evidence

- [Executed notebook](../day04/STUDENT.ipynb)
- [Lab 05 notes](day04/LAB05_NOTES.md)
- [Lab 06 notes](day04/LAB06_NOTES.md)
- [Governance](GOVERNANCE.md)
- [Daily reflection](day04/REFLECTION.md)
- [Execution results](results/day04/)

## Day 5 - Gold, BI and AI Serving

**Status: Completed**

The final serving layer validates eight data product
contracts across Gold, BI and AI.

The recovery experiment demonstrated that an intentionally
failed release did not replace the previous successful
release. A rebuilt release had a new identity and
equivalent data content.

The BI layer reconciled 75 trips and SAR 1880.60 across
Dammam, Jeddah and Riyadh.

The AI layer used time-aware historical features and
preserved unobserved future labels as NULL.

All 20 native recovery and serving checks passed.

### Evidence

- [Lab 07 Notes](day05/LAB07_NOTES.md)
- [Lab 08 Notes](day05/LAB08_NOTES.md)
- [Day 5 Reflection](day05/REFLECTION.md)
- [Executed Notebook](../day05/STUDENT.ipynb)
- [Governance](GOVERNANCE.md)
- [Engineering Decisions](DECISIONS.md)
- [Benchmarks](BENCHMARKS.md)

## Project Outcome

The five-day implementation demonstrates an integrated
mini-lakehouse for transportation analytics, progressing
from raw ingestion through typed and deduplicated Silver
data, reliable Delta transactions, Kafka streaming,
quality validation and analytical serving.

The implementation uses synthetic course data in a
local Google Colab environment. It demonstrates
engineering correctness rather than production-scale
performance or trained-model accuracy.

## Course Attribution

Developed as part of **Modern Data Engineering for AI
Systems (SDA-DSC-214)**, using course materials by
**Meaad Al-Marri**.

[SDAIA Academy](https://github.com/SDAIAAcademy)

[Original Course Repository](https://github.com/almiyead-rgb/masar-ai-data-engineering-ksu)

#SDAIAAcademy

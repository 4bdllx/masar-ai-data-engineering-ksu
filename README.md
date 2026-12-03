
# Masar | Transportation Data Lakehouse

### Modern Data Engineering for AI Systems

**Implemented by:** Abdullah Bin Mana (عبدالله بن مانع)  
**University:** King Saud University  
**Program:** SDAIA Academy – Masar  
**Course:** SDA-DSC-214

---

## 1. Project Overview

This project implements an end-to-end Mini-Lakehouse for transportation data analytics and AI-ready data products.

The implementation was completed across five days of practical data engineering labs, covering raw data ingestion, transformation, transactional reliability, event streaming, data quality, governance, business intelligence, and time-aware AI feature engineering.

The objective is to transform raw transportation records into reliable, traceable, and validated data products that support analytical reporting and future machine learning applications.

## 2. Business Problem

Transportation systems generate data from multiple sources, including trip records, driver information, and GPS events.

These records may contain duplicate deliveries, late-arriving events, invalid values, and subsequent corrections.

Without a reliable data pipeline, these issues can lead to:

- Incorrect revenue calculations.
- Duplicate trip records.
- Inconsistent analytical reports.
- Unreliable AI training data.
- Loss of historical information.
- Difficulties in auditing and recovering data.

This project addresses these challenges through a layered Lakehouse architecture with validation, versioning, and controlled data publication.

## 3. System Architecture

```mermaid
flowchart TD
    A[Transportation Data Sources] --> B[Bronze Layer]
    B --> C[Staging and Transformation]
    C --> D[Silver Layer]
    D --> E[Data Quality Gate]
    K[Kafka Event Streaming] --> L[Spark Structured Streaming]
    L --> E
    E -->|Approved| F[Gold Layer]
    E -->|Rejected| Q[Quarantine]
    Q --> R[Correction and Revalidation]
    R --> E
    F --> G[BI Data Products]
    F --> H[AI Data Products]
```

### Bronze Layer

Preserves original source records, repeated deliveries, and source metadata to support traceability and auditing.

### Silver Layer

Produces typed, validated, and deduplicated business records while supporting late-arriving data and revision-aware corrections.

### Gold Layer

Provides validated analytical products designed for business intelligence and AI applications.

## 4. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data processing and pipeline orchestration |
| PySpark | Data transformation and distributed processing APIs |
| Delta Lake | ACID transactions, versioning, MERGE and recovery |
| dbt | Data modeling, testing and documentation |
| Apache Kafka | Event ingestion and message delivery |
| Spark Structured Streaming | Checkpoint-based event processing |
| Great Expectations | Data quality validation |
| Google Colab | Development and execution environment |
| Google Drive | Persistent project handoffs |
| GitHub | Version control, documentation and evidence |

## 5. Implementation Journey

### Day 1 — Architecture, Bronze Layer and Cost Analysis

The first day established the foundation of the Lakehouse.

The source data was inspected to identify business keys, relationships, missing values and duplicate records.

The Bronze layer was designed to preserve raw data and source metadata without prematurely removing repeated deliveries.

#### Observed Results

| Metric | Result |
|---|---:|
| Original trips | 72 |
| Drivers | 6 |
| GPS events | 216 |
| Bronze trip receipts | 144 |
| Unique business trips | 72 |
| Original total fare | SAR 1,794.60 |

The repeated delivery increased the number of raw receipts from 72 to 144 without increasing the number of unique business trips.

#### Cost Analysis

A hypothetical compute and storage cost model compared always-on infrastructure with scheduled execution.

| Scenario | Estimated Cost |
|---|---:|
| Always-on | 1,460 TU |
| Scheduled execution | 185 TU |
| Estimated savings | 1,275 TU |
| Estimated reduction | 87.33% |

These values represent a teaching cost model rather than an actual cloud invoice.

A local benchmark also compared CSV and Delta reads. CSV achieved a lower median execution time on this small dataset. This observation does not establish that CSV is universally faster than Delta Lake.

[Executed Notebook](day01/STUDENT.ipynb) |
[Documentation](student/day01) |
[Results](student/results/day01)

### Day 2 — Silver Layer and dbt

The second day focused on transforming raw records into reliable business data.

The staging layer applied appropriate data types while retaining source records. The Silver layer used business keys to prevent duplicate trips and incorporate late-arriving records.

Native dbt execution was used to validate transformation scenarios and generate model documentation.

#### Observed Results

| Scenario | Trips | Total Fare |
|---|---:|---:|
| Base | 72 | SAR 1,794.60 |
| Base replay | 72 | SAR 1,794.60 |
| Late arrivals | 75 | SAR 1,875.60 |
| Late replay | 75 | SAR 1,875.60 |

The results demonstrate idempotent processing: replaying the same input does not create additional business records.

Six models and three sources were documented through dbt.

[Executed Notebook](day02/STUDENT.ipynb) |
[Documentation](student/day02) |
[Results](student/results/day02)

### Day 3 — Delta Lake Reliability and Recovery

The third day focused on transactional correctness, data corrections, schema management and recovery.

Revision-aware MERGE operations were used to apply approved corrections while preventing duplicate or stale updates.

#### Observed Results

| Metric | Result |
|---|---|
| Trips before correction | 75 |
| Trips after correction | 75 |
| Corrected trip | SYN_T0001 |
| Original fare | SAR 18.00 |
| Corrected fare | SAR 23.00 |
| Delta version before correction | 1 |
| Delta version after correction | 2 |

Replaying the same correction preserved the corrected fare.

Conflicting revisions and invalid mixed batches were rejected.

A separate recovery copy was used to demonstrate deletion and restoration without modifying the trusted Silver dataset.

| Recovery Stage | Rows |
|---|---:|
| Before deletion | 75 |
| After deletion | 74 |
| After restoration | 75 |

The restored data matched the original business content.

VACUUM was evaluated using a non-destructive dry run.

All 13 native transaction and maintenance checks passed.

[Executed Notebook](day03/STUDENT.ipynb) |
[Documentation](student/day03) |
[Results](student/results/day03)

### Day 4 — Event Streaming, Data Quality and Governance

The fourth day introduced native Kafka ingestion and Spark Structured Streaming.

Checkpoint-based processing was used to demonstrate restart behavior, repeated event delivery and late-arriving events.

#### Streaming Results

| Processing Phase | Transport Records | Unique Events |
|---|---:|---:|
| Initial ingestion | 216 | 216 |
| Clean restart | 216 | 216 |
| Repeated delivery | 218 | 216 |
| Late event | 219 | 217 |

The experiment demonstrates that message delivery identity and business event identity are different concepts.

Repeated messages may have different Kafka offsets while representing the same business event.

All 13 native streaming checks passed.

#### Data Quality

Great Expectations was used as a quality validation gate.

Invalid candidates were rejected rather than published directly to downstream consumers.

The quality workflow included validation, quarantine, correction and revalidation before approving trusted data.

#### Governance

The project documentation addresses:

- Data ownership and purpose.
- Source lineage and traceability.
- Access control considerations.
- Data retention considerations.
- Monitoring and operational observations.

Proposed production governance controls are distinguished from controls implemented in the local environment.

[Executed Notebook](day04/STUDENT.ipynb) |
[Documentation](student/day04) |
[Results](student/results/day04)

### Day 5 — Gold Products, AI and BI

The final day integrated the approved data into analytical and AI-ready products.

Eight data product contracts were validated.

| Data Product | Grain |
|---|---|
| gold.zone_hourly_demand | Zone and hour |
| gold.driver_daily | Driver and day |
| bi.dim_zone | Zone |
| bi.dim_driver | Driver |
| bi.dim_date | Date |
| bi.fact_trips | Individual trip |
| ai.zone_hourly_features | Zone, cutoff and prediction horizon |
| ai.zone_hourly_labels | Zone and prediction hour |

#### Business Intelligence Results

| City | Trips | Total Fare |
|---|---:|---:|
| Dammam | 25 | SAR 670.40 |
| Jeddah | 25 | SAR 625.20 |
| Riyadh | 25 | SAR 585.00 |
| **Total** | **75** | **SAR 1,880.60** |

Events were aggregated before joining to trip-level facts to prevent record multiplication and incorrect totals.

#### AI Feature Engineering

AI features were constructed using information available at the decision cutoff.

An observed feature example for Dammam included:

| Feature | Observed Value |
|---|---|
| Decision cutoff | 2026-06-04 03:05 UTC |
| Prediction hour | 2026-06-04 04:00 UTC |
| Historical completed trips | 8 |
| Average trip duration | 1,470 seconds |
| History available | True |
| Latest source availability | 2026-06-04 03:00 UTC |

The three selected historical feature values were 8, 8 and 8.

Future labels that had not yet been observed were represented as NULL with an UNOBSERVED status rather than incorrectly assigning zero demand.

#### Release Recovery

An intentional release failure was introduced to validate recovery behavior.

The previous successful release remained preserved, and the rebuilt release received a new identity while retaining equivalent data content.

All four recovery checks and all 16 serving checks passed.

[Executed Notebook](day05/STUDENT.ipynb) |
[Documentation](student/day05) |
[Results](student/results/day05)

## 6. Final Project Results

| Metric | Final Result |
|---|---:|
| Practical course days completed | 5 |
| Unique approved trips | 75 |
| Distinct streamed events | 217 |
| Kafka transport records | 219 |
| Total approved fare | SAR 1,880.60 |
| Validated serving product contracts | 8 |
| Selected AI feature rows | 3 |
| Final recovery checks passed | 4/4 |
| Final serving checks passed | 16/16 |

## 7. Engineering Challenges and Solutions

| Challenge | Engineering Solution |
|---|---|
| Duplicate source deliveries | Preserve raw receipts and deduplicate business records in Silver |
| Late-arriving trips | Incremental processing using business keys |
| Repeated corrections | Revision-aware Delta MERGE |
| Invalid transactions | Reject invalid candidate writes |
| Accidental deletion | Delta version history and RESTORE |
| Streaming restarts | Persistent checkpoints |
| Duplicate event delivery | Separate transport identity from business event identity |
| Invalid business records | Quality gates, quarantine and revalidation |
| Failed analytical releases | Preserve the previous successful release |
| Potential AI data leakage | Time-aware feature availability checks |
| Unknown future demand | Preserve unobserved labels as NULL |

## 8. Reproducibility

The project was executed in Google Colab using the course-provided notebooks and synthetic datasets.

### Execution Environment

- Google Colab Runtime 2026.07
- Python 3.12.13
- Java 17
- PySpark 3.5.8
- Delta Lake 3.3.3
- dbt Core 1.9.8
- Great Expectations 1.7.0

### Execution Instructions

1. Open the Day 1 notebook in Google Colab.
2. Run the environment setup and dependency checks.
3. Execute the notebook cells in their documented order.
4. Save the daily project handoff to Google Drive.
5. Open the next day's notebook.
6. Restore the previous day's handoff.
7. Continue sequentially until Day 5.
8. Review the saved metrics, reports and validation evidence.

The full project handoffs were saved separately in Google Drive.

GitHub contains the executed notebooks, documentation and exported evidence.

## 9. Project Documentation

- [Detailed Project Documentation](student/PROJECT_README.md)
- [Engineering Decisions](student/DECISIONS.md)
- [Benchmarks and Measurements](student/BENCHMARKS.md)
- [Data Governance](student/GOVERNANCE.md)
- [Execution Results and Evidence](student/results)

### Daily Reflections

- [Day 1 Reflection](student/day01/REFLECTION.md)
- [Day 2 Reflection](student/day02/REFLECTION.md)
- [Day 3 Reflection](student/day03/REFLECTION.md)
- [Day 4 Reflection](student/day04/REFLECTION.md)
- [Day 5 Reflection](student/day05/REFLECTION.md)

## 10. Project Limitations

This project uses a small synthetic transportation dataset and a local Google Colab execution environment.

The results demonstrate data engineering correctness, recovery behavior, data quality validation and analytical readiness.

They do not establish production-scale throughput, distributed failover guarantees, actual cloud cost savings or machine learning prediction accuracy.

The AI products prepare validated features and labels for future machine learning applications. No trained predictive model is claimed.

## 11. Conclusion

This five-day implementation demonstrates how modern data engineering technologies can work together to transform raw transportation data into reliable analytical and AI-ready products.

The project emphasizes correctness, reproducibility, traceability, transactional reliability and responsible data preparation.

It provides a practical foundation for developing more advanced data platforms and AI systems.

## 12. Acknowledgments and Course Attribution

Developed as part of **Modern Data Engineering for AI Systems (SDA-DSC-214)**, using course materials by **Meaad Al-Marri**.

This repository is a student implementation based on the original course repository. The original instructional materials and their attribution are preserved.

- [SDAIA Academy](https://github.com/SDAIAAcademy)
- [Original Course Repository](https://github.com/almiyead-rgb/masar-ai-data-engineering-ksu)
- [Student Project Repository](https://github.com/4bdllx/masar-ai-data-engineering-ksu)

**#SDAIAAcademy**

---

## Original Course Materials



# Masar
## Modern Data Engineering for AI Systems

**SDA-DSC-214 · King Saud University students · Instructor: Meaad Al-Marri**

Build one Mini-Lakehouse across five evenings. You will keep raw data, produce trusted trip records, apply corrections, ingest events, reject defective data and serve AI/BI consumers. Run every lab in **Google Colab** and save your work to **your own GitHub repository each day**.

[Open the learning portal](https://almiyead-rgb.github.io/masar-ai-data-engineering-ksu/) · [Start here](docs/START_HERE.md) · [Project brief](project/README.md) · [Compare results](docs/EXPECTED_OUTPUTS.md) · [Submit your project](project/SUBMISSION.md)

## Your five-day route

| Day | What you add to your project | Labs | Slides | Colab |
|---|---|---|---:|---|
| [1](day01/README.md) | Architecture, source evidence and Bronze | 01 + 02 | [20](slides/day01.md) | [Open Day 1](https://colab.research.google.com/github/almiyead-rgb/masar-ai-data-engineering-ksu/blob/main/day01/STUDENT.ipynb) |
| [2](day02/README.md) | ELT, trusted Silver and dbt | 03 | [20](slides/day02.md) | [Open Day 2](https://colab.research.google.com/github/almiyead-rgb/masar-ai-data-engineering-ksu/blob/main/day02/STUDENT.ipynb) |
| [3](day03/README.md) | Delta corrections, constraints and history | 04 | [20](slides/day03.md) | [Open Day 3](https://colab.research.google.com/github/almiyead-rgb/masar-ai-data-engineering-ksu/blob/main/day03/STUDENT.ipynb) |
| [4](day04/README.md) | Kafka, quality, observability and governance | 05 + 06 | [20](slides/day04.md) | [Open Day 4](https://colab.research.google.com/github/almiyead-rgb/masar-ai-data-engineering-ksu/blob/main/day04/STUDENT.ipynb) |
| [5](day05/README.md) | Gold, AI/BI, recovery and final delivery | 07 + 08 | [20](slides/day05.md) | [Open Day 5](https://colab.research.google.com/github/almiyead-rgb/masar-ai-data-engineering-ksu/blob/main/day05/STUDENT.ipynb) |

Each evening runs **17:00–21:00, Asia/Riyadh**: 150 minutes of explanation and demonstrations, one 60-minute lab, and two 15-minute prayer breaks. The instructor adjusts both prayer-break positions for the actual course dates. The lab time is a planning allocation, not a student deadline or a completion requirement. This gives 20 scheduled hours and 17.5 learning hours. Activities, questions and answers are included in the 20 slides for each day.

## What you will build

Masar uses a small, fixed, synthetic dataset for a fictional transport company. Repeated deliveries, late records and approved corrections make its reports disagree unless the pipeline handles them explicitly. Your project uses **PySpark, Delta Lake, dbt, Kafka and Great Expectations** to produce traceable tables and reusable analytics inputs.

The final products reconcile **75 trips, SAR 1,880.60 and 217 distinct location events**. You also create three historical AI-feature rows; unobserved future labels remain `NULL`. These are expected values for this training fixture, not operational statistics or a trained-model result. [Read the output contracts](day05/DATA_PRODUCTS.md).

## How you work every day

1. Read the day's concepts and watch the demonstration.
2. Open the daily notebook in Colab and restore your previous state when needed.
3. Complete the small code/decision tasks, run the real components and inspect their outputs.
4. Write your answer before revealing the model answer; add an observed result as evidence.
5. Save the executed notebook, your notes and small reports to GitHub. Keep the full handoff archive on Drive for the next session.

A notebook save does not back up all files in the Colab runtime. Follow the [daily GitHub and Drive workflow](docs/GIT_WORKFLOW.md).

## Assessment and certificates

Your cumulative project is marked **out of 100**. **Attend all five days and earn at least 70 points to pass.** If you attend all five days but do not submit a project, or score below 70, you receive an **attendance certificate only**. A project awaiting assessment remains pending. Fewer than five attended days does not meet the completion requirement; the organizer confirms any attendance-certificate eligibility for that case.

[Project rubric](assessment/RUBRIC.md) · [Certificate policy](assessment/CERTIFICATES.md) · [Learning outcomes and evidence](docs/ALIGNMENT.md)

## Compare evidence accurately

[Expected outputs](docs/EXPECTED_OUTPUTS.md) describe the fixed scenario. [Execution evidence](docs/VERIFICATION.md) states which environment actually ran the code. Compare your own saved results with both. Different timings, session paths and run IDs are normal; counts, business values and rejection decisions must satisfy their contracts.

## Course credit

Developed for **Modern Data Engineering for AI Systems (SDA-DSC-214)**, with course materials by **Meaad Al-Marri**, based on [the original Masar repository](https://github.com/almiyead-rgb/masar-modern-data-engineering). Preserve this attribution in your project. Include [SDAIA Academy](https://github.com/SDAIAAcademy) and `#SDAIAAcademy` in your final README and submission message.

[Data dictionary](data/DICTIONARY.md) · [Troubleshooting](docs/TROUBLESHOOTING.md) · [Primary sources](docs/SOURCES.md)

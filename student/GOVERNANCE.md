# Data Governance and Observability

## Purpose and Ownership

The project processes synthetic transportation data for
reliable analytics, business intelligence and AI consumers.

Proposed accountable owner: Transportation Data Owner.
Proposed operational steward: Data Engineering Team.
Proposed quality reviewer: Data Quality Steward.

These are proposed responsibilities, not deployed roles.

## Data Lineage

Source deliveries
→ Bronze receipt history
→ Typed staging
→ Deduplicated Silver
→ Revision-aware Delta corrections
→ Quality validation and approved data
→ Gold, BI and AI consumers.

Kafka event deliveries
→ Spark checkpointed ingestion
→ Delta transport receipts
→ Distinct business events.

The Day 1 GPS dataset and Day 4 streaming receipts are
separate evidence sources and must not be counted together.

## Implemented Controls

- Preservation of source payloads and delivery metadata.
- Business-key deduplication.
- Revision-aware corrections.
- Delta transaction history.
- Checkpoint-based streaming recovery.
- Producer-consumer offset reconciliation.
- Great Expectations quality validation.
- Quarantine with explicit rejection reasons.
- Revalidation before approval.
- Protection of trusted Silver contents.

## Proposed Access Controls

- Restrict Bronze and quarantine access to authorized
  engineering and quality personnel.
- Provide approved datasets to downstream consumers.
- Apply least-privilege permissions and audit access.
- Separate approval responsibilities from data ingestion.

These controls are recommendations. Folder names alone
do not enforce access restrictions.

## Proposed Retention Policy

Retain raw receipts, transaction history and quarantine
evidence according to approved audit and business needs.

Review retention requirements before deleting historical
files or running destructive maintenance.

No production retention schedule was deployed.

## Observability

| Signal | Observed value | Baseline | Proposed action |
|---|---|---|---|
| Transport volume | 219 | 219 | Investigate unexplained differences |
| Unique events | 217 | 217 | Reconcile business-event identities |
| Quarantined rows | 7 | 0 for clean input | Block candidate promotion |
| Approved rows | 75 | 75 | Investigate completeness failure |
| Streaming checks | 13/13 | All pass | Investigate failed checks |
| Quality checks | 9/9 | All pass | Prevent unsafe approval |

Freshness monitoring should compare event timestamps
against a documented reference clock. No production
freshness SLA was measured in this experiment.

## Privacy and Scope

The dataset is synthetic. This project does not
demonstrate production security, regulatory compliance
or deployed role-based access control.

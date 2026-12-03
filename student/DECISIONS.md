# Project decisions

**Status: Day 01 documented**

## Day 01 — Architecture and Bronze

1. Preserve raw source deliveries in Bronze.
2. Use trip_id as the unique business key.
3. Retain batch identifiers and source metadata.
4. Perform typing and deduplication in Silver.
5. Use scheduled compute where workload requirements
   permit, based on the hypothetical cost model.
6. Avoid generalizing performance results from
   the small local benchmark.

Evidence: 144 Bronze receipts, 72 unique trips,
two delivery batches, and seven successful
Bronze verification checks.

Further decisions will be documented as the
remaining project stages are completed.

## Day 02 — Technical decisions

- Apply explicit data types in staging.
- Preserve raw receipt history in Bronze.
- Use trip_id as the unique Silver business key.
- Accept valid late arrivals without duplication.
- Validate incremental behavior using native dbt.
- Maintain one business row per trip in Silver.

## Day 03 - Delta reliability decisions

- Use trip_id as the unique business key.
- Apply newer approved source revisions only.
- Treat identical revisions as safe replays.
- Reject conflicting revisions.
- Preserve Delta transaction history for auditing.
- Separate source revision from Delta table version.
- Test schema evolution and recovery on isolated copies.
- Use VACUUM dry runs before destructive maintenance.
- Preserve the trusted Silver table for downstream processing.

## Day 4 — Streaming, Quality and Governance

- Separate transport identity from business-event identity.
- Reuse the same checkpoint for valid streaming restarts.
- Preserve late events when they represent new observations.
- Reject conflicting business-event payloads.
- Block failed quality candidates from promotion.
- Quarantine invalid records with explicit reason codes.
- Revalidate a new clean candidate before approval.
- Preserve trusted Silver data during quality experiments.
- Separate implemented controls from proposed governance.

## Day 5 - Serving and Release Decisions

- Preserve the last successful release when a candidate fails.
- Rebuild failed releases with a new release identity.
- Validate schemas, keys and business totals before serving.
- Aggregate event records before joining to trip-level facts.
- Define the grain of each data product explicitly.
- Restrict AI features to information available at the cutoff.
- Represent unobserved future labels as NULL, not zero.
- Separate data readiness from model training and evaluation.

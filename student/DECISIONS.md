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

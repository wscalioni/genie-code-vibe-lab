# Track B — Genie Space + business instructions

**Goal**: a Genie Space over the gold table with five sample questions and three business-rule instructions, where the answers visibly change when an instruction is tweaked.

## B1 — create the space via Genie Code

Have a notebook open with Genie Code visible, Agent mode on:

> Create a Genie Space called "On-Time Performance" over `vibe_coding_lab.<my_schema>.late_shipments_by_carrier`. Add five sample questions: which carrier had the highest on-time rate last month, which trade lane is the most delayed, what is the late rate by container size, which ports show the most delays, and how does on-time rate trend month over month.

If you skipped Track A, use the pre-built `vibe_coding_lab.shared.late_shipments_by_carrier_demo` table instead.

## B2 — add three instructions

In the Genie Space settings → Instructions:

1. *A shipment is late if `transit_days_actual` exceeds `transit_days_planned` by more than 1 day.*
2. *On-time rate is `on_time_count / total_shipments`. Always express as a percentage with one decimal place.*
3. *When asked about Express lanes, only count lane_ids starting with `LAN1` and label them as "Express".*

## B3 — test

Ask: *"Which Express lane had the highest late rate in Q1 2026?"* Confirm the SQL filters `lane_id LIKE 'LAN1%'` and the answer renders one decimal place.

Tweak instruction #1 to use `> 0` and ask the same question — the answer should shift.

## What to look for

- Genie Code wrote SQL you can read.
- Instructions actually changed behaviour. (If they didn't: re-anchor the instruction more concretely.)

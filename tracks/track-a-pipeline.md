# Track A — Build a pipeline

**Goal**: produce `late_shipments_by_carrier` via a Lakeflow declarative pipeline (bronze → silver → gold), with DQ expectations.

## A1 — open a Lakeflow Pipeline

Sidebar → **Workflows → Pipelines → Create pipeline**. Pick **Serverless**. Destination: catalog `vibe_coding_lab`, schema = your personal schema.

## A2 — Genie Code prompt (Agent mode)

> Build a bronze→silver→gold Lakeflow declarative pipeline using `vibe_coding_lab.shared.shipments_raw` as the source. Bronze should be a streaming read of the source. Silver should drop rows where `container_id` is null, where `transit_days_actual < 0`, and where `origin_port_id = destination_port_id`. Gold should aggregate to one row per carrier per month with: total_shipments, on_time_count (status='delivered' AND transit_days_actual <= transit_days_planned + 1), late_count, on_time_rate. Add `EXPECT` constraints on silver for the three rules above. Name the gold table `late_shipments_by_carrier`.

## A3 — review the diff

Look for one source file per layer, `@dlt.expect_or_drop` on silver for each rule, a clean group-by in gold. Approve when prompted.

## A4 — run

Click **Run pipeline**. When it finishes, query the gold table from a notebook.

## A5 (stretch) — schedule via DABs

> Emit a `databricks.yml` Asset Bundle that schedules this pipeline daily at 02:00 NZ time.

## Validation

```python
spark.sql("SELECT * FROM vibe_coding_lab.<my_schema>.late_shipments_by_carrier ORDER BY total_shipments DESC LIMIT 10").display()
```

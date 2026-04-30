# Databricks notebook source
# MAGIC %md
# MAGIC # Vibe Coding Lab — Genie Code on a Logistics Dataset
# MAGIC
# MAGIC Welcome. This is a hands-on lab for using **Genie Code** (Databricks' agentic AI partner) to build pipelines, dashboards, Genie Spaces, and small Apps from a synthetic logistics dataset.
# MAGIC
# MAGIC ## How this lab works
# MAGIC
# MAGIC - You'll work in **your own workspace** in your own catalog and schema.
# MAGIC - You'll pick **one track** (A, B, C, or D) and ship one artefact end-to-end.
# MAGIC - Open the **Genie Code side panel** (sparkle icon, top-right of any notebook / SQL editor / pipeline editor) and stay there.
# MAGIC - Switch on **Agent mode** when prompted.
# MAGIC
# MAGIC ## Vibe coding mindset (read first)
# MAGIC
# MAGIC 1. **Architect, don't bricklay.** Tell Genie Code the *outcome* you want, not the implementation steps.
# MAGIC 2. **Trust but verify.** Read every diff. Run every test. The agent makes mistakes.
# MAGIC 3. **Short prompts beat long prompts.** Long, over-specified prompts can stall. State the goal in 1–2 sentences. Iterate.
# MAGIC 4. **Loop**: prompt → generate → deploy → validate → refine.
# MAGIC

# COMMAND ----------

# MAGIC %md
# MAGIC ## Setup — run once
# MAGIC
# MAGIC The cell below sets your working catalog/schema and confirms the data is loaded. If it isn't, the facilitator will run `notebooks/00_load_data.py` for the workshop catalog before you start.

# COMMAND ----------

# Set these to whatever your facilitator gave you.
CATALOG = "vibe_coding_lab"
SCHEMA = "shared"
USER_SCHEMA = spark.sql("SELECT current_user() AS u").collect()[0]["u"].split("@")[0].replace(".", "_").replace("-", "_")

print(f"Shared catalog/schema: {CATALOG}.{SCHEMA}")
print(f"Your personal schema:  {CATALOG}.{USER_SCHEMA}")

spark.sql(f"USE CATALOG {CATALOG}")
spark.sql(f"CREATE SCHEMA IF NOT EXISTS {USER_SCHEMA}")
spark.sql(f"USE SCHEMA {USER_SCHEMA}")

# COMMAND ----------

# MAGIC %md
# MAGIC ## Confirm the shared data is there
# MAGIC
# MAGIC You should see five tables in `vibe_coding_lab.shared`:
# MAGIC `carriers`, `ports`, `lanes`, `containers`, `shipments_raw`.

# COMMAND ----------

display(spark.sql(f"SHOW TABLES IN {CATALOG}.{SCHEMA}"))

# COMMAND ----------

# MAGIC %md
# MAGIC ## The dataset in one minute
# MAGIC
# MAGIC | Table | Grain | Why it's here |
# MAGIC |---|---|---|
# MAGIC | `shipments_raw` | one row per container shipment (50K rows) | The fact. Has intentional **DQ issues** (missing container_id, negative transit_days, origin == destination) so you can practise expectations. |
# MAGIC | `containers` | one row per container (2,000 rows) | Container dimension — size, owner carrier, manufacture year. |
# MAGIC | `carriers` | one row per shipping carrier (12 rows) | Carrier dimension. |
# MAGIC | `ports` | one row per port (30 rows) | Port dimension with UN/LOCODE and region. |
# MAGIC | `lanes` | one row per trade lane (21 rows) | Origin region → destination region with typical transit days. Includes Express lanes. |
# MAGIC
# MAGIC Quick look:

# COMMAND ----------

display(spark.sql(f"SELECT * FROM {CATALOG}.{SCHEMA}.shipments_raw LIMIT 5"))

# COMMAND ----------

display(spark.sql(f"""
SELECT status, COUNT(*) AS shipments
FROM {CATALOG}.{SCHEMA}.shipments_raw
GROUP BY status
ORDER BY shipments DESC
"""))

# COMMAND ----------

# MAGIC %md
# MAGIC # Pick a track
# MAGIC
# MAGIC | Track | Goal | Time | Best for |
# MAGIC |---|---|---|---|
# MAGIC | **A — Pipeline** | Build a Lakeflow declarative pipeline (bronze→silver→gold) with DQ expectations. | 30 min | Most engineers, new to Genie Code |
# MAGIC | **B — Genie Space** | Stand up a Genie Space over the gold table with business-rule instructions. | 25 min | Anyone curious about NL → SQL |
# MAGIC | **C — Dashboard** | Build an AI/BI dashboard tracking on-time performance by carrier and lane. | 25 min | BI / analytics-leaning engineers |
# MAGIC | **D — Tiny App** | Vibe-code a small Lakebase-backed Databricks App (form + read view). | 40 min | Stretch — ship something interactive |
# MAGIC
# MAGIC The rest of this notebook has the prompts you'll paste into Genie Code for each track.
# MAGIC

# COMMAND ----------

# MAGIC %md
# MAGIC # Track A — Build a pipeline
# MAGIC
# MAGIC **Goal**: produce a gold table `late_shipments_by_carrier` via a Lakeflow declarative pipeline (SDP), bronze → silver → gold, with at least two data-quality expectations.
# MAGIC
# MAGIC ## Step A1 — open a Lakeflow Pipeline
# MAGIC
# MAGIC In the workspace sidebar: **Workflows → Pipelines → Create pipeline**. Pick **Serverless**. Set destination catalog to `vibe_coding_lab` and schema to your personal schema.
# MAGIC
# MAGIC ## Step A2 — Genie Code prompt (Agent mode)
# MAGIC
# MAGIC Open Genie Code, switch on Agent mode, paste:
# MAGIC
# MAGIC > Build a bronze→silver→gold Lakeflow declarative pipeline using `vibe_coding_lab.shared.shipments_raw` as the source. Bronze should be a streaming read of the source. Silver should drop rows where `container_id` is null, where `transit_days_actual < 0`, and where `origin_port_id = destination_port_id`. Gold should aggregate to one row per carrier per month with: total_shipments, on_time_count (status='delivered' AND transit_days_actual <= transit_days_planned + 1), late_count, on_time_rate. Add `EXPECT` constraints on silver for the three rules above. Name the gold table `late_shipments_by_carrier`.
# MAGIC
# MAGIC ## Step A3 — review the diff
# MAGIC
# MAGIC Read what Genie Code produced. Look for:
# MAGIC - One source file per layer (bronze/silver/gold)
# MAGIC - `@dlt.expect_or_drop` on silver for each rule
# MAGIC - A clean group-by in gold
# MAGIC
# MAGIC Approve the changes when prompted.
# MAGIC
# MAGIC ## Step A4 — run it
# MAGIC
# MAGIC Click **Run pipeline**. When it finishes, run the validation cell below.
# MAGIC
# MAGIC ## Step A5 (stretch) — schedule via DABs
# MAGIC
# MAGIC New Genie Code prompt:
# MAGIC
# MAGIC > Emit a `databricks.yml` Asset Bundle that schedules this pipeline daily at 02:00 NZ time.

# COMMAND ----------

# Track A validation — run after your pipeline succeeds.
try:
    df = spark.sql(f"""
    SELECT * FROM {CATALOG}.{USER_SCHEMA}.late_shipments_by_carrier
    ORDER BY total_shipments DESC
    LIMIT 10
    """)
    display(df)
    print("PASS — gold table exists and has rows")
except Exception as e:
    print(f"NOT YET — gold table not found in your schema. ({e})")

# COMMAND ----------

# MAGIC %md
# MAGIC # Track B — Genie Space + business instructions
# MAGIC
# MAGIC **Goal**: build a Genie Space over the gold table (yours from Track A, or `vibe_coding_lab.shared.late_shipments_by_carrier_demo` if you skipped A), with five sample questions and at least three business-rule instructions, and prove the answers change when you tweak instructions.
# MAGIC
# MAGIC ## Step B1 — create the Genie Space via Genie Code
# MAGIC
# MAGIC In a notebook with Genie Code open, in Agent mode:
# MAGIC
# MAGIC > Create a Genie Space called "On-Time Performance" over `vibe_coding_lab.<my_schema>.late_shipments_by_carrier`. Add five sample questions: which carrier had the highest on-time rate last month, which trade lane is the most delayed, what is the late rate by container size, which ports show the most delays, and how does on-time rate trend month over month.
# MAGIC
# MAGIC ## Step B2 — add three business-rule instructions
# MAGIC
# MAGIC In the Genie Space settings → Instructions, add:
# MAGIC
# MAGIC 1. *A shipment is late if `transit_days_actual` exceeds `transit_days_planned` by more than 1 day.*
# MAGIC 2. *On-time rate is `on_time_count / total_shipments`. Always express as a percentage with one decimal place.*
# MAGIC 3. *When asked about Express lanes, only count lane_ids starting with `LAN1` and label them as "Express".*
# MAGIC
# MAGIC ## Step B3 — test
# MAGIC
# MAGIC Ask the Genie Space: *"Which Express lane had the highest late rate in Q1 2026?"* — confirm it filters to LAN1xx lanes and renders the percentage with one decimal.
# MAGIC
# MAGIC Tweak instruction #1 to use `> 0` instead of `> 1` and ask the same question — the answer should shift.

# COMMAND ----------

# MAGIC %md
# MAGIC # Track C — Dashboard agent
# MAGIC
# MAGIC **Goal**: a single-page AI/BI dashboard tracking on-time performance you'd be willing to email to a stakeholder.
# MAGIC
# MAGIC ## Step C1 — open Dashboards
# MAGIC
# MAGIC Sidebar → **Dashboards → Create dashboard**. Connect to `vibe_coding_lab.<my_schema>.late_shipments_by_carrier` (or the shared `_demo` table).
# MAGIC
# MAGIC ## Step C2 — Genie Code prompt
# MAGIC
# MAGIC > Build a single-page dashboard tracking on-time performance for the last 90 days. Include: a KPI tile for overall on-time rate, a bar chart of on-time rate by carrier, a line chart of monthly on-time rate, and a heat-map of late rate by trade lane. Use a date-range parameter defaulting to last 90 days.
# MAGIC
# MAGIC ## Step C3 — refine
# MAGIC
# MAGIC When the agent finishes, ask:
# MAGIC
# MAGIC > Make the KPI tile red when the on-time rate is below 92%.

# COMMAND ----------

# MAGIC %md
# MAGIC # Track D — Tiny Databricks App on Lakebase (stretch)
# MAGIC
# MAGIC **Goal**: a one-page App that lets a user flag a shipment as "investigate" and writes the flag to Lakebase.
# MAGIC
# MAGIC ## Step D1 — provision Lakebase
# MAGIC
# MAGIC Sidebar → **Compute → Lakebase Postgres → Create instance** (autoscaling, default size).
# MAGIC
# MAGIC ## Step D2 — Genie Code prompt
# MAGIC
# MAGIC > Build a Databricks App with a FastAPI backend and a small React UI. The UI shows the 50 most recent shipments from `vibe_coding_lab.shared.shipments_raw`. Each row has a "Flag for investigation" button. Pressing it writes a row to a Postgres table `investigations` in my Lakebase instance with: `shipment_id`, `flagged_by`, `flagged_at`. The app uses a database secret for credentials, sslmode=require, and a connection pool with auto-reconnect.
# MAGIC
# MAGIC ## Step D3 — deploy
# MAGIC
# MAGIC > Deploy this as a Databricks App in my workspace. Show me the App URL when done.
# MAGIC
# MAGIC ## Step D4 — verify
# MAGIC
# MAGIC Click the App URL. Flag two shipments. Then back here, run:

# COMMAND ----------

# Track D validation — run after deploy.
# This requires your Lakebase psycopg config; the App's prompt should have wired this up.
try:
    df = spark.sql("SELECT 'see Lakebase Postgres SQL editor' AS hint")
    print("Open the Lakebase SQL editor and run: SELECT * FROM investigations;")
except Exception as e:
    print(e)

# COMMAND ----------

# MAGIC %md
# MAGIC # Show & tell prompts (facilitator picks 2–3 volunteers)
# MAGIC
# MAGIC When sharing your work, describe:
# MAGIC 1. The **outcome** you asked Genie Code for (paste the prompt).
# MAGIC 2. One thing it **got right first try**.
# MAGIC 3. One thing you had to **iterate on**.
# MAGIC 4. What you'd build next if you had another hour.

# COMMAND ----------

# MAGIC %md
# MAGIC # Wrap-up — useful follow-ups
# MAGIC
# MAGIC - **Genie Code overview (Azure)**: https://learn.microsoft.com/en-us/azure/databricks/genie-code/
# MAGIC - **Tips for better prompts**: https://docs.databricks.com/aws/en/genie-code/tips
# MAGIC - **Trust & safety FAQ**: https://learn.microsoft.com/en-us/azure/databricks/databricks-ai/databricks-ai-trust
# MAGIC - **AI Dev Kit (FE-published)**: https://github.com/databricks-solutions/ai-dev-kit
# MAGIC - **V2V workshop template (public)**: https://github.com/databricks-solutions/vibe-coding-workshop-template
# MAGIC - **Launch blog**: https://www.databricks.com/blog/introducing-genie-code

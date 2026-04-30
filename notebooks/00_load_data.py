# Databricks notebook source
# MAGIC %md
# MAGIC # 00 — Load synthetic data into Unity Catalog
# MAGIC
# MAGIC Run this once before the workshop. Loads the five CSVs from the repo into `vibe_coding_lab.shared`.
# MAGIC
# MAGIC ## Prereqs
# MAGIC
# MAGIC 1. The catalog `vibe_coding_lab` exists and you have `CREATE SCHEMA` on it.
# MAGIC 2. Workshop attendees' AAD/AD group has been granted `USE CATALOG` on `vibe_coding_lab` and `SELECT` on the `shared` schema.
# MAGIC 3. You have already cloned this repo into your workspace via Repos, OR you have uploaded the CSVs to a UC volume manually.
# MAGIC
# MAGIC ## How it loads
# MAGIC
# MAGIC The notebook expects the CSVs at `./data/` relative to this notebook (i.e. they came with the Repo). If you placed them elsewhere, change `DATA_PATH` below.

# COMMAND ----------

import os

CATALOG = "vibe_coding_lab"
SCHEMA = "shared"

# When this notebook lives in a Databricks Repo, files alongside it are accessible
# via the workspace filesystem. Adjust if you split the repo or moved the CSVs.
DATA_PATH = os.path.join(os.path.dirname(os.path.abspath("__file__")), "..", "data")
DATA_PATH = os.path.abspath(DATA_PATH)
print(f"Loading CSVs from: {DATA_PATH}")

# COMMAND ----------

spark.sql(f"CREATE CATALOG IF NOT EXISTS {CATALOG}")
spark.sql(f"USE CATALOG {CATALOG}")
spark.sql(f"CREATE SCHEMA IF NOT EXISTS {SCHEMA}")
spark.sql(f"USE SCHEMA {SCHEMA}")

# COMMAND ----------

TABLES = [
    ("carriers",      "carriers.csv"),
    ("ports",         "ports.csv"),
    ("lanes",         "lanes.csv"),
    ("containers",    "containers.csv"),
    ("shipments_raw", "shipments_raw.csv"),
]

for table, filename in TABLES:
    path = os.path.join(DATA_PATH, filename)
    print(f"Loading {table:14s}  <- {filename}")
    df = (
        spark.read
        .option("header", "true")
        .option("inferSchema", "true")
        .csv(f"file:{path}")
    )
    (
        df.write
        .mode("overwrite")
        .option("overwriteSchema", "true")
        .saveAsTable(f"{CATALOG}.{SCHEMA}.{table}")
    )
    print(f"  -> {df.count():,} rows")

# COMMAND ----------

display(spark.sql(f"SHOW TABLES IN {CATALOG}.{SCHEMA}"))

# COMMAND ----------

# MAGIC %md
# MAGIC ## Optional — pre-built `_demo` gold table
# MAGIC
# MAGIC Some attendees skip Track A but still need a gold table for Tracks B and C. This builds a reference one.

# COMMAND ----------

spark.sql(f"""
CREATE OR REPLACE TABLE {CATALOG}.{SCHEMA}.late_shipments_by_carrier_demo AS
SELECT
  s.carrier_id,
  c.carrier_name,
  date_trunc('month', s.booking_date) AS month,
  COUNT(*) AS total_shipments,
  COUNT_IF(s.status = 'delivered'
           AND s.transit_days_actual <= s.transit_days_planned + 1) AS on_time_count,
  COUNT_IF(s.status = 'delayed'
           OR s.transit_days_actual > s.transit_days_planned + 1) AS late_count,
  ROUND(
    COUNT_IF(s.status = 'delivered'
             AND s.transit_days_actual <= s.transit_days_planned + 1) * 100.0
    / COUNT(*),
    2
  ) AS on_time_rate_pct
FROM {CATALOG}.{SCHEMA}.shipments_raw s
JOIN {CATALOG}.{SCHEMA}.carriers c USING (carrier_id)
WHERE s.container_id IS NOT NULL
  AND s.transit_days_actual >= 0
  AND s.origin_port_id <> s.destination_port_id
GROUP BY 1, 2, 3
""")

display(spark.sql(f"SELECT * FROM {CATALOG}.{SCHEMA}.late_shipments_by_carrier_demo ORDER BY month DESC, total_shipments DESC LIMIT 10"))

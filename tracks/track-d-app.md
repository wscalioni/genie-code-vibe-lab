# Track D — Tiny Databricks App on Lakebase (stretch)

**Goal**: a one-page App that lets a user flag a shipment as "investigate" and writes the flag to Lakebase Postgres.

## D1 — provision Lakebase

Sidebar → **Compute → Lakebase Postgres → Create instance**. Defaults are fine (autoscaling).

## D2 — Genie Code prompt

> Build a Databricks App with a FastAPI backend and a small React UI. The UI shows the 50 most recent shipments from `vibe_coding_lab.shared.shipments_raw`. Each row has a "Flag for investigation" button. Pressing it writes a row to a Postgres table `investigations` in my Lakebase instance with: `shipment_id`, `flagged_by`, `flagged_at`. The app uses a database secret for credentials, sslmode=require, and a connection pool with auto-reconnect.

## D3 — deploy

> Deploy this as a Databricks App in my workspace. Show me the App URL when done.

## D4 — verify

Click the App URL. Flag two shipments. In the Lakebase SQL editor:

```sql
SELECT * FROM investigations ORDER BY flagged_at DESC;
```

## What to look for

- Secrets-based credentials (no hard-coded password).
- Connection pool with auto-reconnect.
- `sslmode=require` on the Postgres connection string.
- The App URL renders, the button works, the row lands in Lakebase.

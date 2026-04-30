# Attendee handout — Vibe Coding with Genie Code

A one-page reference. Print double-sided if you have time.

## What is Genie Code?

Databricks' autonomous AI partner for data work. **GA since 11 March 2026**. Successor to the older Databricks Assistant. Two modes:

- **Chat** — Q&A, single-step code generation, explain/debug.
- **Agent** — multi-step plans that execute code, fix errors, build pipelines, generate dashboards. Asks confirmation before running each action by default.

Available in: notebooks, SQL editor, Lakeflow Pipelines editor, AI/BI dashboards, file editor, Jobs, MLflow.

**No separate cost.** You pay only for the underlying compute Genie Code uses.

## How to think about it

1. **Architect, don't bricklay.** Tell it the outcome. Not the steps.
2. **Trust but verify.** Read every diff. Run every test.
3. **Short prompts beat long ones.** Long, over-specified prompts can stall.
4. The loop: **prompt → generate → deploy → validate → refine.**

## Today's lab

You'll work in `vibe_coding_lab.shared` with a synthetic logistics dataset:
50,000 shipments × 12 carriers × 30 ports × 21 trade lanes.

Pick **one** track:

| Track | Goal | Time |
|---|---|---|
| A — Pipeline | bronze→silver→gold SDP with DQ expectations | 30 min |
| B — Genie Space | NL-over-data with business-rule instructions | 25 min |
| C — Dashboard | one-page on-time-performance dashboard | 25 min |
| D — App | Lakebase-backed flag-a-shipment app | 40 min |

Open `notebooks/01_lab_guide.py` and follow the prompts.

## After the workshop

- **Genie Code overview**: https://learn.microsoft.com/en-us/azure/databricks/genie-code/
- **Tips for prompts**: https://docs.databricks.com/aws/en/genie-code/tips
- **Trust & safety FAQ**: https://learn.microsoft.com/en-us/azure/databricks/databricks-ai/databricks-ai-trust
- **AI Dev Kit (Cursor / Claude Code etc)**: https://github.com/databricks-solutions/ai-dev-kit
- **This repo**: https://github.com/wscalioni/genie-code-vibe-lab

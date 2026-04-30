# Pre-requisites

Send this list to the customer's workspace admin **5 business days** before the workshop.

## Workspace admin (T-5 days)

1. **Workspace selected.** A non-prod workspace, ideally a DEV environment with serverless enabled.
2. **Genie Code enabled.** Open any notebook and confirm the Genie Code side panel (sparkle icon, top-right) appears.
3. **Partner-powered AI features ON** at both the **account** and the **workspace** level.
   - Without it, users get the older Databricks Assistant experience and Agent mode is unavailable.
4. **Cross-Geo processing** — verify the workspace's Geo policy doesn't block the models the workshop relies on.
   - Genie Code chat and Agent mode are **GA in-Geo on Azure Australia East via Designated Services**, so cross-Geo is *not* required there.
   - On other regions, check the [Designated Services availability matrix](https://learn.microsoft.com/en-us/azure/databricks/resources/designated-services).
5. **Workshop catalog and schemas.**
   - `CREATE CATALOG vibe_coding_lab;`
   - `CREATE SCHEMA vibe_coding_lab.shared;`
   - Grant attendees' AAD/AD group `USE CATALOG` on `vibe_coding_lab` and `SELECT` on `vibe_coding_lab.shared`.
   - Grant the same group `CREATE SCHEMA` on `vibe_coding_lab` so each attendee can write to a personal schema.
6. **Serverless SQL Warehouse** (existing or new) accessible to the AAD/AD group with `CAN USE`.
7. **Serverless general-compute budget policy** assigned to the AAD/AD group. Without it, serverless launches fail silently.
8. **Databricks Apps + Lakebase enabled** (only required if anyone is doing Track D).
9. **Repos / Git integration** — ability to clone this public repo into the workspace.

## Participant (T-1 day)

1. Workspace login working; can open a notebook in `vibe_coding_lab`.
2. **Default tooling: Genie Code in-product.** No local IDE install required.
3. Optional, only if the corporate laptop allows: Cursor or Claude Code with Sonnet 4.5+ access. Skip if security blocks installs.
4. Sit somewhere with a stable network connection.

## Facilitator (T-1 day)

1. Run `notebooks/00_load_data.py` against the workshop catalog. Confirm five tables in `vibe_coding_lab.shared`.
2. Run end-to-end through Track A in your own personal schema to confirm Genie Code Agent mode works in the workspace.
3. Verify the "always allow" prompt isn't requesting confirmation for every action — there was a regression on this in late April 2026; should be fixed.
4. Capture **backup recordings** of each demo segment in case a workspace toggle fights you on the day.
5. Print the **attendee handout** (`docs/attendee-handout.md`) — one A4 sheet per attendee.

## What the facilitator brings on the day

- Laptop with the public repo cloned and the AI Dev Kit pre-installed (only for the §6 walkthrough — attendees don't need it).
- Backup demo recordings on local disk.
- The link kit handout, printed.
- A short script for the welcome (Vibe Coding mindset framing).

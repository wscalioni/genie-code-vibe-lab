# Facilitator guide

A 90-minute workshop run-of-show. Stretch to 120 minutes by extending the hands-on block; compress to 60 by dropping Tracks C and D and the AI Dev Kit walkthrough.

## Agenda (90 minutes)

| Time | Block | Driver | Format |
|------|-------|--------|--------|
| 0:00–0:05 | Welcome + Vibe Coding mindset | AE opens, SA frames | Slides |
| 0:05–0:20 | What Genie Code is (and isn't) | SA | Slides + Q&A |
| 0:20–0:35 | Live demo, end-to-end | SA, with one customer engineer at the keyboard for one prompt | In the customer workspace |
| 0:35–1:20 | Hands-on lab (4 tracks, pick one) | Each engineer; SA + AE roam | `notebooks/01_lab_guide.py` |
| 1:20–1:30 | Show & tell — 3 volunteer demos | Engineers | 2 min each |
| 1:30–1:40 | AI Dev Kit + roadmap walkthrough | SA | On SA's laptop |
| 1:40–1:50 | Next steps + open Q&A | AE closes | Discussion |

## What works (from prior sessions — SEGA, State Farm, Alaska Airlines, FalconX)

- **Hand the keyboard to one customer engineer for one prompt during the live demo.** Customer-driven moments land harder than vendor-driven ones (FalconX learning).
- **Keep prompts short.** Long, over-specified prompts cause Agent mode to stall with no end state. Demonstrate the "fix this error" loop instead — it's the strongest feature moment.
- **Pick one or two demo acts; never all four.** Better one polished act than four rushed ones.
- **Offer a follow-up hackathon at the end.** The workshop is a wedge, not a destination. Workshop → 1-day hackathon → UCO conversion is the proven motion.
- **Default the hands-on tracks to in-product Genie Code.** Don't mandate Cursor / Claude Code if attendees are on locked-down corporate laptops.
- **Use a leaderboard if you have ≥ 12 attendees.** Below that, gamification is overhead.

## What flops (anti-patterns)

- Mandating Cursor / Claude Code as the only path. Locked-down laptops kill it.
- Running without a serverless budget policy. Silent failures.
- Heavy live coding without backup recordings. One toggle ruins the room.
- Long, over-specified prompts in the demo. Stalls.
- Pitching this as a one-and-done. Without a follow-up, the energy doesn't convert.

## Live demo arc

Pick one or two acts based on time. Always pre-test in the actual workshop workspace 24 hours before.

### Act 1 — Pipeline from a CSV (5 min)
- Open Lakeflow Pipelines editor in the workshop catalog.
- Prompt: *"Build a bronze→silver→gold SDP pipeline from `vibe_coding_lab.shared.shipments_raw`. Add data quality expectations on container_id and transit_days_actual."*
- Watch Agent mode plan, generate, deploy.

### Act 2 — Notebook fix-it loop (3 min)
- Pre-stage a deliberately-broken Spark notebook (timezone bug + bad join).
- Prompt: *"Fix the errors in this notebook."*
- Show the read-stack → propose-diff → request-permission → execute loop.

### Act 3 — Genie Space over the gold table (3 min)
- Prompt: *"Create a Genie Space over `vibe_coding_lab.shared.late_shipments_by_carrier_demo`. Add an instruction: a shipment is late if transit_days_actual exceeds transit_days_planned by more than 1."*
- Ask one business question. Watch the SQL it writes.

### Act 4 — Dashboard agent (4 min)
- AI/BI Dashboard editor → Agent.
- Prompt: *"Build a single-page dashboard tracking on-time rate by carrier and lane, last 90 days."*

## Roaming pattern during hands-on

- SA roams left half (deep technical).
- AE roams right half (helps with prompts, builds rapport, captures soundbites for follow-up).
- If a track stalls > 5 minutes, drop the participant to Track A — it always works.

## Closing the session — three asks

1. **Hackathon offer.** Propose a follow-up 1-day vibe-coding sprint targeting a real customer use case. Get a verbal yes/no.
2. **Concrete follow-up #1.** Whatever's open with this customer (e.g. activating an allowlisted preview, scheduling a deep-dive on a specific feature).
3. **Concrete follow-up #2.** A teaser for the next conversation (e.g. SharePoint / Confluence MCP when it lands).

## Day-of checklist

- [ ] T-5 days: pre-reqs sent to admin
- [ ] T-1 day: Tracks A–D end-to-end test in the customer workspace
- [ ] T-1 day: backup demo recordings on laptop
- [ ] Morning of: arrive 30 minutes early, open all tabs, run smoke prompts, set Slack to DND
- [ ] After: write up recap, send link kit, file follow-ups within 48 hours

## Open questions to send the customer beforehand

1. Which workspace?
2. Headcount and attendee list?
3. Date and venue (in-person vs Teams)?
4. Are corporate laptops locked-down? (If yes, default the hands-on to in-product Genie Code.)
5. Do they want their own dataset used, or the synthetic one in this repo?
6. Yes/no on a follow-up hackathon?

# Genie Code Vibe Lab

A drop-in kit for running a 60–120 minute hands-on **Genie Code** ([Databricks' agentic AI partner](https://learn.microsoft.com/en-us/azure/databricks/genie-code/)) workshop with a customer or internal team.

Includes:

- A **synthetic logistics dataset** (50K shipments, 12 carriers, 30 ports, 21 trade lanes, 2K containers) with intentional data-quality issues so attendees can practise expectations.
- A **lab guide notebook** with four hands-on tracks (pipeline, Genie Space, dashboard, app).
- A **facilitator's guide**, **pre-requisites checklist**, and **attendee handout**.
- A **data generator** so the dataset is reproducible and easy to tailor.

The repo is intentionally generic — fork it, swap the dataset for your customer's domain, and run.

## Quickstart

```bash
git clone https://github.com/wscalioni/genie-code-vibe-lab.git
cd genie-code-vibe-lab

# Regenerate the dataset (optional — CSVs are already committed)
python scripts/generate_data.py
```

Import the repo into Databricks via **Repos**, then:

1. Run `notebooks/00_load_data.py` once to land the CSVs in `vibe_coding_lab.shared`.
2. Open `notebooks/01_lab_guide.py` and pick a track.

## Repo layout

```
.
├── README.md
├── data/                       # Synthetic CSVs (committed for ease of import)
│   ├── carriers.csv
│   ├── containers.csv
│   ├── lanes.csv
│   ├── ports.csv
│   └── shipments_raw.csv
├── docs/
│   ├── attendee-handout.md
│   ├── facilitator-guide.md
│   └── pre-requisites.md
├── notebooks/
│   ├── 00_load_data.py         # Run once before the workshop
│   └── 01_lab_guide.py         # The attendee notebook
├── scripts/
│   └── generate_data.py        # Reproducible synthetic data generator
└── tracks/
    ├── track-a-pipeline.md
    ├── track-b-genie-space.md
    ├── track-c-dashboard.md
    └── track-d-app.md
```

## Why a logistics dataset?

It's a domain most engineers grasp without a primer (containers ship from A to B, sometimes late), and the natural questions — on-time rate, lane performance, carrier comparisons, late-cause analysis — exercise pipelines, dashboards, Genie Spaces, and apps without contriving the use case.

If you want to adapt it for another industry, the generator in `scripts/generate_data.py` is stdlib-only and easy to fork.

## Contributing

Pull requests welcome. The intent is for this to grow as we learn what works in workshops:

- New tracks (e.g. MLflow eval, Vector Search, Iceberg).
- Cleaner pre-built solutions for facilitators.
- Domain-swap kits (financial services, retail, healthcare).
- Talking-point decks alongside the labs.

## License

MIT. See [LICENSE](LICENSE).

## Reference material

- Genie Code overview (Azure): https://learn.microsoft.com/en-us/azure/databricks/genie-code/
- Genie Code launch blog: https://www.databricks.com/blog/introducing-genie-code
- Tips for better prompts: https://docs.databricks.com/aws/en/genie-code/tips
- Trust & safety FAQ: https://learn.microsoft.com/en-us/azure/databricks/databricks-ai/databricks-ai-trust
- Databricks AI Dev Kit: https://github.com/databricks-solutions/ai-dev-kit
- V2V workshop template: https://github.com/databricks-solutions/vibe-coding-workshop-template

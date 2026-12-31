# PMO Program Intelligence & Executive PowerPoint Agent

An automated AI agent built for Technical Program Management Offices (PMOs). Synthesizes cross-functional sprint trackers and unstructured standup transcripts to detect dependency date collisions, verify 100% ticket traceability, and automatically generate a **color-coded, boardroom-ready PowerPoint deck (`.pptx`)** alongside a reusable **Claude Skill (`SKILL.md`)**.

## Key Features
1. **Deterministic Dependency Collision Detector (`pmo_parser.py`):** Identifies upstream tasks whose revised dates collide with downstream milestones (`INFRA-101` → `BIO-204` → `CLIN-402`).
2. **Boardroom PowerPoint Generator (`ppt_builder.py`):** Uses `python-pptx` to generate a 4-slide 16:9 widescreen presentation with action titles, KPI cards, left-accent Red/Amber/Green escalation callouts, and color-coded RAID tables.
3. **Reusable Claude Skill (`skills/pmo-executive-deck/SKILL.md`) & CI/CD Evals (`eval.py`):** Enables no-code team adoption in Claude while enforcing automated ticket citation checks on every run.

# PMO Program Intelligence & Executive Slide Deck Agent

A dual-mode AI agent built for Technical Program Management Offices (PMOs)—combining a **reusable Claude Skill (`SKILL.md`)** for team-wide no-code adoption with a **CI/CD-tested Python pipeline** that detects cross-team dependency collisions, enforces 100% ticket traceability, and automatically generates **boardroom-grade HTML slide decks and native PowerPoint (`.pptx`) files**.

## Key Features
1. **Deterministic Dependency Collision Detector (`pmo_parser.py`):** Identifies upstream tasks whose revised due dates collide with downstream milestones (`INFRA-101` → `BIO-204` → `CLIN-402`).
2. **Boardroom HTML & PowerPoint Deck Builders (`html_deck_builder.py` & `ppt_builder.py`):** Generates a 4-slide 16:9 widescreen HTML presentation (matching Claude Artifact visual polish) alongside a native `.pptx` file with action titles, KPI cards, left-accent Red/Amber/Green escalation callouts, and color-coded RAID tables.
3. **Reusable Claude Skill (`skills/pmo-executive-deck/SKILL.md`) & CI/CD Evals (`eval.py`):** Enables no-code team adoption in Claude while gating weekly GitHub Actions runs behind automated ticket citation checks.

# PMO Program Intelligence & Reusable Claude Skill Suite

A dual-mode AI agent and skill library built for Technical Program Management Offices (PMOs)—combining **reusable Claude Skills (`SKILL.md`)** for team-wide no-code adoption with a **CI/CD-tested Python pipeline** that detects cross-team dependency collisions, enforces 100% ticket traceability, and generates boardroom-ready HTML & PowerPoint (`.pptx`) decks.

## Reusable PMO Claude Skills (`/skills`)
1. **[`pmo-executive-deck`](./skills/pmo-executive-deck/SKILL.md):** Converts raw sprint trackers and standup transcripts into executive status readouts, dependency unblocking plans, RAID logs, and decision records.
2. **[`deliverable-readiness-gatekeeper`](./skills/deliverable-readiness-gatekeeper/SKILL.md):** Audits draft PRDs, technical RFCs, and launch checklists against a 100-point PMO Definition-of-Done rubric before stakeholder reviews.

## Automated Python & CI/CD Pipeline
1. **Multi-Source Tracker Ingestion (`pmo_parser.py`):** Pulls live issues from Jira Cloud or GitHub Issues (with automatic sample JSON fallback) and mathematically flags upstream tasks whose due dates collide with downstream milestones.
2. **Boardroom HTML & PowerPoint Builders (`html_deck_builder.py` & `ppt_builder.py`):** Generates a 4-slide 16:9 widescreen HTML presentation and native `.pptx` file with action titles, KPI cards, left-accent RAG callouts, and color-coded RAID tables.
3. **CI/CD Guardrail Evals (`eval.py`):** Gates automated GitHub Actions runs behind deterministic collision-detection and ticket-citation checks.

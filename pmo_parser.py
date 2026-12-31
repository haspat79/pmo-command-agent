import json

def analyze_dependency_collisions(tasks_path: str = "sample_data/sprint_tasks.json") -> dict:
    """Deterministically detects date collisions where upstream tasks finish AFTER downstream due dates."""
    with open(tasks_path, "r", encoding="utf-8") as f:
        tasks = json.load(f)

    task_map = {t["ticket_id"]: t for t in tasks}
    collisions = []

    for t in tasks:
        for blocked_id in t.get("blocks", []):
            downstream = task_map.get(blocked_id)
            if downstream and t["due_date"] > downstream["due_date"]:
                collisions.append({
                    "upstream_id": t["ticket_id"],
                    "upstream_team": t["team"],
                    "upstream_due": t["due_date"],
                    "downstream_id": downstream["ticket_id"],
                    "downstream_team": downstream["team"],
                    "downstream_due": downstream["due_date"],
                    "collision_alert": f"{t['ticket_id']} finishes {t['due_date']}, AFTER {downstream['ticket_id']} is due ({downstream['due_date']})"
                })

    return {
        "total_tickets": len(tasks),
        "blocked_or_delayed_count": sum(1 for t in tasks if t["status"] in {"DELAYED", "BLOCKED", "AT_RISK"}),
        "date_collisions": collisions,
        "raw_tasks": tasks
    }

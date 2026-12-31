from pmo_parser import analyze_dependency_collisions
from agent import PmoExecutiveDeck, verify_ticket_citations

def run_evals():
    print("🧪 Running PMO Command Agent Quality & Traceability Evals...")

    analysis = analyze_dependency_collisions("sample_data/sprint_tasks.json")
    assert len(analysis["date_collisions"]) >= 1, "Failed to detect upstream/downstream date collision"
    assert analysis["date_collisions"][0]["upstream_id"] == "INFRA-101"
    print(f"✅ Test 1 Passed: Detected {len(analysis['date_collisions'])} cross-team dependency schedule collision(s)")

    mock_deck = PmoExecutiveDeck(
        program_health="YELLOW",
        slide1_action_title="LIMS v3 Delay Threatens Jan 16 Freeze",
        slide2_action_title="INFRA-101 Blocks BIO-204 and QA-301",
        slide3_action_title="High Severity Risks Concentrated in Schema Cutover",
        slide4_action_title="Mock Schema Approved to Recover Critical Path",
        executive_summary="Test summary",
        escalations_required=["Escalate INFRA-101"],
        dependency_matrix=[],
        raid_updates=[],
        decisions_documented=["Mock v3 schema approved"],
        cited_tickets=["INFRA-101", "BIO-204", "FAKE-999"]
    )
    flagged = verify_ticket_citations(mock_deck, analysis["raw_tasks"])
    assert flagged == ["FAKE-999"], f"Expected FAKE-999 flagged, got {flagged}"
    print("✅ Test 2 Passed: Ticket citation guardrail caught fabricated ticket ID (FAKE-999)")

if __name__ == "__main__":
    run_evals()

import json
import time
from datetime import datetime
from pydantic import BaseModel, Field
from google import genai
from google.genai import types
from pmo_parser import analyze_dependency_collisions
from ppt_builder import build_executive_pptx
from html_deck_builder import build_executive_html_deck

class DependencyAction(BaseModel):
    blocker_id: str = Field(description="Upstream ticket ID causing the block (e.g., 'INFRA-101').")
    upstream_summary: str = Field(description="Upstream team, deliverable, and revised date.")
    downstream_impact: str = Field(description="Impacted downstream tickets and teams.")
    unblocking_plan: str = Field(description="Concrete mitigation step, owner, and target date.")

class RaidItem(BaseModel):
    item_type: str = Field(description="RISK, ASSUMPTION, ISSUE, or DEPENDENCY.")
    severity: str = Field(description="HIGH, MEDIUM, or LOW.")
    description: str = Field(description="Signal synthesized with exact ticket citation.")
    mitigation: str = Field(description="Actionable mitigation plan.")
    owner: str = Field(description="Assigned owner or [OWNER_TBD].")

class PmoExecutiveDeck(BaseModel):
    program_health: str = Field(description="GREEN, YELLOW, or RED.")
    slide1_action_title: str = Field(description="Executive takeaway headline for Slide 1 (max 15 words).")
    slide2_action_title: str = Field(description="Dependency takeaway headline for Slide 2 (max 15 words).")
    slide3_action_title: str = Field(description="RAID risk takeaway headline for Slide 3 (max 15 words).")
    slide4_action_title: str = Field(description="Decision & action takeaway headline for Slide 4 (max 15 words).")
    executive_summary: str = Field(description="Concise 3-sentence executive synthesis connecting cross-team signals.")
    escalations_required: list[str] = Field(description="Leadership decisions needed with impact and recommended option.")
    dependency_matrix: list[DependencyAction] = Field(description="Structured cross-team blocker and unblocking plan.")
    raid_updates: list[RaidItem] = Field(description="Updated RAID log entries.")
    decisions_documented: list[str] = Field(description="Formal decision records (Context -> Decision -> Trade-off -> Approver) and next-7-day actions.")
    cited_tickets: list[str] = Field(description="Exact list of ticket IDs referenced (e.g., ['INFRA-101', 'BIO-204']).")

def verify_ticket_citations(brief: PmoExecutiveDeck, raw_tasks: list[dict]) -> list[str]:
    valid_ids = {t["ticket_id"] for t in raw_tasks}
    return [cid for cid in brief.cited_tickets if cid.strip().upper() not in valid_ids]

def get_candidate_models(client) -> list[str]:
    candidates = ["gemini-3.5-flash-lite"]
    try:
        for m in client.models.list():
            name = m.name.replace("models/", "")
            if ("flash" in name or "gemma-3" in name) and "tts" not in name and "image" not in name and name not in candidates:
                candidates.append(name)
    except Exception:
        pass
    candidates.append("gemini-3.5-flash-lite")
    return candidates[:5]

def generate_with_fallback(client, prompt: str, system_instruction: str):
    last_error = None
    for model_name in get_candidate_models(client):
        try:
            print(f"🤖 Synthesizing boardroom deck using {model_name}...")
            return client.models.generate_content(
                model=model_name,
                contents=prompt,
                config=types.GenerateContentConfig(
                    system_instruction=system_instruction,
                    response_mime_type="application/json",
                    response_schema=PmoExecutiveDeck,
                    temperature=0.1,
                ),
            )
        except Exception as e:
            print(f"⚠️ {model_name} unavailable ({type(e).__name__}), waiting 5s before fallback...")
            time.sleep(5)
            last_error = e
    raise last_error

def run_pmo_agent():
    print("🔎 Analyzing cross-functional sprint dependencies & meeting signals...")
    parsed_tasks = analyze_dependency_collisions()
    with open("sample_data/standup_notes.md", "r", encoding="utf-8") as f:
        notes = f.read()

    with open("skills/pmo-executive-deck/SKILL.md", "r", encoding="utf-8") as f:
        skill_instructions = f.read()

    client = genai.Client()
    prompt = (
        f"### DETERMINISTIC DEPENDENCY ANALYSIS\n{json.dumps(parsed_tasks, indent=2)}\n\n"
        f"### UNSTRUCTURED STANDUP & MEETING TRANSCRIPT\n{notes}"
    )

    response = generate_with_fallback(client, prompt, skill_instructions)
    deck = PmoExecutiveDeck.model_validate_json(response.text)

    bad_tickets = verify_ticket_citations(deck, parsed_tasks["raw_tasks"])
    eval_status = "✅ PASSED (100% Verified Ticket Citations)" if not bad_tickets else f"⚠️ WARNING: Unverified tickets {bad_tickets}"

    date_str = datetime.now().strftime("%Y-%m-%d")
    pptx_path = f"reports/{date_str}_PMO_Executive_Deck.pptx"
    build_executive_pptx(deck, parsed_tasks, pptx_path)
    html_path = f"reports/{date_str}_PMO_Executive_Deck.html"
    build_executive_html_deck(deck, parsed_tasks, eval_status, html_path)

    md_path = f"reports/{date_str}_PMO_Executive_Summary.md"
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(f"# {deck.slide1_action_title}\n**Health:** {deck.program_health} | **Eval:** {eval_status}\n\n{deck.executive_summary}\n")

    print(f"📊 Native PowerPoint deck saved to {pptx_path} | {eval_status}")

if __name__ == "__main__":
    run_pmo_agent()

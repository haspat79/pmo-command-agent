import html

def build_executive_html_deck(deck, parsed_tasks: dict, eval_status: str, output_path: str):
    """Generates a boardroom-grade 16:9 widescreen HTML/CSS presentation matching Claude Artifact polish."""
    health = deck.program_health.upper()
    health_class = "red" if health == "RED" else ("green" if health == "GREEN" else "amber")

    escalations_html = "".join(
        f"""<div class="callout-card red">
              <div class="callout-title">Escalation #{i+1}</div>
              <div class="callout-body">{html.escape(esc)}</div>
            </div>"""
        for i, esc in enumerate(deck.escalations_required[:3])
    )

    deps_html = "".join(
        f"""<div class="dep-row">
              <div class="dep-card red">
                <span class="badge red">{html.escape(d.blocker_id)}</span>
                <div class="dep-title">{html.escape(d.upstream_summary)}</div>
                <div class="dep-sub">Downstream Impact: {html.escape(d.downstream_impact)}</div>
              </div>
              <div class="dep-arrow">→</div>
              <div class="dep-card green">
                <span class="badge green">UNBLOCKING PLAN</span>
                <div class="dep-title">{html.escape(d.unblocking_plan)}</div>
              </div>
            </div>"""
        for d in deck.dependency_matrix[:3]
    )

    raid_rows_html = ""
    for r in deck.raid_updates[:5]:
        sev = r.severity.upper()
        sev_cls = "red" if sev == "HIGH" else ("green" if sev == "LOW" else "amber")
        raid_rows_html += f"""
        <tr>
          <td><span class="mono-tag">{html.escape(r.item_type)}</span></td>
          <td><span class="badge {sev_cls}">{html.escape(sev)}</span></td>
          <td>{html.escape(r.description)}</td>
          <td>{html.escape(r.mitigation)}</td>
          <td><strong>{html.escape(r.owner)}</strong></td>
        </tr>"""

    decisions_html = "".join(
        f"""<div class="callout-card green">
              <div class="callout-title">Decision / Action #{i+1}</div>
              <div class="callout-body">{html.escape(dec)}</div>
            </div>"""
        for i, dec in enumerate(deck.decisions_documented[:4])
    )

    html_doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>PMO Executive Program Deck</title>
<link href="https://googleapis.com" rel="stylesheet">
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{ background: #E2E8F0; font-family: 'Inter', -apple-system, sans-serif; color: #0F172A; padding: 32px 0; }}
  .slide {{
    width: 1280px; height: 720px; background: #FFFFFF; margin: 0 auto 36px auto;
    border-radius: 12px; box-shadow: 0 20px 45px rgba(15, 23, 42, 0.14);
    display: flex; flex-direction: column; overflow: hidden; position: relative;
    border-top: 6px solid #0F172A;
  }}
  .slide-header {{ padding: 28px 48px 18px 48px; border-bottom: 1px solid #E2E8F0; display: flex; justify-content: space-between; align-items: flex-start; }}
  .kicker {{ font-size: 11px; font-weight: 700; letter-spacing: 0.08em; color: #2563EB; text-transform: uppercase; margin-bottom: 6px; }}
  .action-title {{ font-size: 23px; font-weight: 700; color: #0F172A; line-height: 1.25; max-width: 960px; }}
  .slide-body {{ padding: 26px 48px; flex: 1; display: flex; flex-direction: column; gap: 20px; }}
  .slide-footer {{ padding: 12px 48px; background: #F8FAFC; border-top: 1px solid #E2E8F0; display: flex; justify-content: space-between; font-size: 11px; color: #64748B; }}
  .kpi-grid {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 18px; }}
  .kpi-card {{ background: #F8FAFC; border: 1px solid #E2E8F0; border-radius: 10px; padding: 16px 20px; }}
  .kpi-label {{ font-size: 11px; font-weight: 600; color: #64748B; text-transform: uppercase; letter-spacing: 0.05em; }}
  .kpi-val {{ font-size: 30px; font-weight: 700; color: #0F172A; margin-top: 4px; }}
  .two-col {{ display: grid; grid-template-columns: 1fr 1.15fr; gap: 28px; flex: 1; }}
  .exec-box {{ background: #F8FAFC; border: 1px solid #E2E8F0; border-radius: 10px; padding: 22px; }}
  .exec-box h3 {{ font-size: 15px; font-weight: 700; margin-bottom: 10px; color: #0F172A; }}
  .exec-box p {{ font-size: 14px; line-height: 1.6; color: #334155; }}
  .callout-list {{ display: flex; flex-direction: column; gap: 12px; }}
  .callout-card {{ border-radius: 8px; padding: 14px 18px; border: 1px solid #E2E8F0; }}
  .callout-card.red {{ background: #FEF2F2; border-left: 5px solid #DC2626; }}
  .callout-card.amber {{ background: #FFFBEB; border-left: 5px solid #D97706; }}
  .callout-card.green {{ background: #F0FDF4; border-left: 5px solid #16A34A; }}
  .callout-title {{ font-size: 12px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.04em; margin-bottom: 4px; }}
  .callout-card.red .callout-title {{ color: #991B1B; }}
  .callout-card.green .callout-title {{ color: #166534; }}
  .callout-body {{ font-size: 13px; line-height: 1.45; color: #1E293B; }}
  .badge {{ display: inline-block; padding: 4px 12px; border-radius: 999px; font-size: 11px; font-weight: 700; letter-spacing: 0.04em; }}
  .badge.red {{ background: #FEE2E2; color: #991B1B; }}
  .badge.amber {{ background: #FEF3C7; color: #92400E; }}
  .badge.green {{ background: #DCFCE7; color: #166534; }}
  .mono-tag {{ font-family: 'JetBrains Mono', monospace; font-size: 11px; background: #F1F5F9; padding: 3px 8px; border-radius: 4px; color: #334155; }}
  .dep-row {{ display: grid; grid-template-columns: 1fr 40px 1fr; align-items: center; gap: 12px; }}
  .dep-card {{ border-radius: 10px; padding: 16px 20px; border: 1px solid #E2E8F0; }}
  .dep-card.red {{ background: #FEF2F2; border-left: 5px solid #DC2626; }}
  .dep-card.green {{ background: #F0FDF4; border-left: 5px solid #16A34A; }}
  .dep-title {{ font-size: 14px; font-weight: 600; margin-top: 8px; color: #0F172A; }}
  .dep-sub {{ font-size: 12.5px; color: #475569; margin-top: 4px; }}
  .dep-arrow {{ text-align: center; font-size: 24px; font-weight: 700; color: #94A3B8; }}
  table {{ width: 100%; border-collapse: collapse; font-size: 13px; }}
  th {{ background: #F1F5F9; text-align: left; padding: 12px 14px; font-size: 11px; text-transform: uppercase; letter-spacing: 0.05em; color: #475569; border-bottom: 2px solid #CBD5E1; }}
  td {{ padding: 13px 14px; border-bottom: 1px solid #E2E8F0; vertical-align: top; line-height: 1.4; }}
  @media print {{ body {{ background: none; padding: 0; }} .slide {{ margin: 0; box-shadow: none; border-radius: 0; page-break-after: always; }} }}
</style>
</head>
<body>

<div class="slide">
  <div class="slide-header">
    <div><div class="kicker">Executive Program Status</div><div class="action-title">{html.escape(deck.slide1_action_title)}</div></div>
    <span class="badge {health_class}">HEALTH: {health}</span>
  </div>
  <div class="slide-body">
    <div class="kpi-grid">
      <div class="kpi-card"><div class="kpi-label">Active Workstreams</div><div class="kpi-val">{parsed_tasks['total_tickets']}</div></div>
      <div class="kpi-card"><div class="kpi-label">Blocked / At-Risk</div><div class="kpi-val" style="color:#DC2626;">{parsed_tasks['blocked_or_delayed_count']}</div></div>
      <div class="kpi-card"><div class="kpi-label">Date Collisions</div><div class="kpi-val" style="color:#D97706;">{len(parsed_tasks['date_collisions'])}</div></div>
      <div class="kpi-card"><div class="kpi-label">Leadership Asks</div><div class="kpi-val">{len(deck.escalations_required)}</div></div>
    </div>
    <div class="two-col">
      <div class="exec-box"><h3>Program Synthesis & Critical Path Recovery</h3><p>{html.escape(deck.executive_summary)}</p></div>
      <div class="callout-list">{escalations_html}</div>
    </div>
  </div>
  <div class="slide-footer"><span>CONFIDENTIAL — PMO EXECUTIVE REVIEW</span><span>{html.escape(eval_status)} | Slide 1 of 4</span></div>
</div>

<div class="slide">
  <div class="slide-header">
    <div><div class="kicker">Cross-Team Dependency Flow</div><div class="action-title">{html.escape(deck.slide2_action_title)}</div></div>
  </div>
  <div class="slide-body">{deps_html}</div>
  <div class="slide-footer"><span>CONFIDENTIAL — PMO EXECUTIVE REVIEW</span><span>Slide 2 of 4</span></div>
</div>

<div class="slide">
  <div class="slide-header">
    <div><div class="kicker">Program Risk & Issue Governance (RAID)</div><div class="action-title">{html.escape(deck.slide3_action_title)}</div></div>
  </div>
  <div class="slide-body">
    <table>
      <thead><tr><th style="width:110px;">Type</th><th style="width:110px;">Severity</th><th>Signal & Ticket Source</th><th>Mitigation Plan</th><th style="width:150px;">Owner</th></tr></thead>
      <tbody>{raid_rows_html}</tbody>
    </table>
  </div>
  <div class="slide-footer"><span>CONFIDENTIAL — PMO EXECUTIVE REVIEW</span><span>Slide 3 of 4</span></div>
</div>

<div class="slide">
  <div class="slide-header">
    <div><div class="kicker">Documented Decisions & Next-7-Day Execution</div><div class="action-title">{html.escape(deck.slide4_action_title)}</div></div>
  </div>
  <div class="slide-body"><div class="callout-list">{decisions_html}</div></div>
  <div class="slide-footer"><span>CONFIDENTIAL — PMO EXECUTIVE REVIEW</span><span>Slide 4 of 4</span></div>
</div>

</body>
</html>"""

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(html_doc)

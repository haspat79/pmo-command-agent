from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN

NAVY = RGBColor(15, 23, 42)
SLATE = RGBColor(71, 85, 105)
LIGHT_BG = RGBColor(248, 250, 252)
BORDER_GRAY = RGBColor(226, 232, 240)
WHITE = RGBColor(255, 255, 255)

RAG_COLORS = {
    "RED": (RGBColor(254, 226, 226), RGBColor(220, 38, 38), RGBColor(153, 27, 27)),
    "HIGH": (RGBColor(254, 226, 226), RGBColor(220, 38, 38), RGBColor(153, 27, 27)),
    "YELLOW": (RGBColor(254, 243, 199), RGBColor(217, 119, 6), RGBColor(146, 64, 14)),
    "MEDIUM": (RGBColor(254, 243, 199), RGBColor(217, 119, 6), RGBColor(146, 64, 14)),
    "GREEN": (RGBColor(220, 252, 231), RGBColor(22, 163, 74), RGBColor(22, 101, 52)),
    "LOW": (RGBColor(220, 252, 231), RGBColor(22, 163, 74), RGBColor(22, 101, 52)),
}

def _add_header_and_footer(slide, action_title: str, category: str, page_num: int):
    # Top accent bar
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.08))
    bar.fill.solid()
    bar.fill.fore_color.rgb = NAVY
    bar.line.fill.background()

    # Category kicker
    kicker_box = slide.shapes.add_textbox(Inches(0.6), Inches(0.22), Inches(10), Inches(0.3))
    tf_k = kicker_box.text_frame
    p_k = tf_k.paragraphs[0]
    p_k.text = category.upper()
    p_k.font.size = Pt(10)
    p_k.font.bold = True
    p_k.font.color.rgb = RGBColor(37, 99, 235)

    # Action title
    title_box = slide.shapes.add_textbox(Inches(0.6), Inches(0.48), Inches(12.1), Inches(0.75))
    tf_t = title_box.text_frame
    tf_t.word_wrap = True
    p_t = tf_t.paragraphs[0]
    p_t.text = action_title
    p_t.font.size = Pt(20)
    p_t.font.bold = True
    p_t.font.color.rgb = NAVY

    # Divider line
    line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.6), Inches(1.28), Inches(12.133), Inches(0.02))
    line.fill.solid()
    line.fill.fore_color.rgb = BORDER_GRAY
    line.line.fill.background()

    # Footer
    footer = slide.shapes.add_textbox(Inches(0.6), Inches(7.05), Inches(12.1), Inches(0.3))
    p_f = footer.text_frame.paragraphs[0]
    p_f.text = f"CONFIDENTIAL — PMO EXECUTIVE PROGRAM REVIEW   |   Slide {page_num} of 4"
    p_f.font.size = Pt(9)
    p_f.font.color.rgb = SLATE

def _add_left_accent_card(slide, left, top, width, height, title: str, body: str, rag: str = "YELLOW"):
    bg, accent, dark_txt = RAG_COLORS.get(rag.upper(), (LIGHT_BG, NAVY, NAVY))
    card = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, height)
    card.fill.solid()
    card.fill.fore_color.rgb = bg
    card.line.color.rgb = BORDER_GRAY

    stripe = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, Inches(0.08), height)
    stripe.fill.solid()
    stripe.fill.fore_color.rgb = accent
    stripe.line.fill.background()

    tb = slide.shapes.add_textbox(left + Inches(0.18), top + Inches(0.1), width - Inches(0.28), height - Inches(0.18))
    tf = tb.text_frame
    tf.word_wrap = True
    p1 = tf.paragraphs[0]
    p1.text = title
    p1.font.size = Pt(12)
    p1.font.bold = True
    p1.font.color.rgb = dark_txt

    p2 = tf.add_paragraph()
    p2.text = body
    p2.font.size = Pt(11)
    p2.font.color.rgb = NAVY
    p2.space_before = Pt(4)

def build_executive_pptx(brief, parsed_tasks: dict, output_path: str):
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]

    # SLIDE 1: Executive Summary & Escalations
    s1 = prs.slides.add_slide(blank)
    _add_header_and_footer(s1, brief.slide1_action_title, "Executive Program Status", 1)

    health = brief.program_health.upper()
    bg_h, acc_h, txt_h = RAG_COLORS.get(health, RAG_COLORS["YELLOW"])
    pill = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(10.8), Inches(0.22), Inches(1.9), Inches(0.36))
    pill.fill.solid()
    pill.fill.fore_color.rgb = bg_h
    pill.line.color.rgb = acc_h
    p_pill = pill.text_frame.paragraphs[0]
    p_pill.text = f"STATUS: {health}"
    p_pill.alignment = PP_ALIGN.CENTER
    p_pill.font.size = Pt(11)
    p_pill.font.bold = True
    p_pill.font.color.rgb = txt_h

    # KPI Row
    kpis = [
        ("TOTAL WORKSTREAMS", str(parsed_tasks["total_tickets"]), "GREEN"),
        ("AT-RISK / BLOCKED", str(parsed_tasks["blocked_or_delayed_count"]), "RED"),
        ("DATE COLLISIONS", str(len(parsed_tasks["date_collisions"])), "RED"),
        ("ESCALATIONS", str(len(brief.escalations_required)), "YELLOW"),
    ]
    for idx, (label, val, rag) in enumerate(kpis):
        x = Inches(0.6 + idx * 3.1)
        _add_left_accent_card(s1, x, Inches(1.48), Inches(2.85), Inches(1.05), label, val, rag)

    # Left: Synthesis | Right: Escalations
    syn_box = s1.shapes.add_textbox(Inches(0.6), Inches(2.75), Inches(5.8), Inches(4.0))
    tf_s = syn_box.text_frame
    tf_s.word_wrap = True
    p_sh = tf_s.paragraphs[0]
    p_sh.text = "Executive Synthesis & Critical Path Recovery"
    p_sh.font.size = Pt(14)
    p_sh.font.bold = True
    p_sh.font.color.rgb = NAVY
    p_sb = tf_s.add_paragraph()
    p_sb.text = brief.executive_summary
    p_sb.font.size = Pt(12)
    p_sb.font.color.rgb = SLATE
    p_sb.space_before = Pt(8)

    for i, esc in enumerate(brief.escalations_required[:3]):
        _add_left_accent_card(
            s1, Inches(6.7), Inches(2.75 + i * 1.35), Inches(6.03), Inches(1.2),
            f"Leadership Escalation #{i+1}", esc, "RED"
        )

    # SLIDE 2: Cross-Functional Dependency & Unblocking Matrix
    s2 = prs.slides.add_slide(blank)
    _add_header_and_footer(s2, brief.slide2_action_title, "Cross-Team Dependency Flow", 2)
    for i, dep in enumerate(brief.dependency_matrix[:3]):
        y = Inches(1.55 + i * 1.75)
        _add_left_accent_card(
            s2, Inches(0.6), y, Inches(5.8), Inches(1.5),
            f"Blocker: {dep.blocker_id} — {dep.upstream_summary}",
            f"Downstream Impact: {dep.downstream_impact}", "RED"
        )
        _add_left_accent_card(
            s2, Inches(6.7), y, Inches(6.03), Inches(1.5),
            "Unblocking Action Plan & Owner",
            dep.unblocking_plan, "GREEN"
        )

    # SLIDE 3: Color-Coded RAID Log Table
    s3 = prs.slides.add_slide(blank)
    _add_header_and_footer(s3, brief.slide3_action_title, "Program Risk & Issue Governance (RAID)", 3)
    rows_count = min(len(brief.raid_updates), 5) + 1
    table_shape = s3.shapes.add_table(rows_count, 5, Inches(0.6), Inches(1.55), Inches(12.133), Inches(5.1))
    table = table_shape.table
    col_widths = [Inches(1.3), Inches(1.2), Inches(4.5), Inches(3.533), Inches(1.6)]
    for i, w in enumerate(col_widths):
        table.columns[i].width = w

    headers = ["Type", "Severity", "Signal & Ticket Source", "Mitigation Plan", "Owner"]
    for c, h in enumerate(headers):
        cell = table.cell(0, c)
        cell.fill.solid()
        cell.fill.fore_color.rgb = NAVY
        p = cell.text_frame.paragraphs[0]
        p.text = h
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = WHITE

    for r_idx, item in enumerate(brief.raid_updates[:5], start=1):
        vals = [item.item_type, item.severity.upper(), item.description, item.mitigation, item.owner]
        for c_idx, val in enumerate(vals):
            cell = table.cell(r_idx, c_idx)
            cell.fill.solid()
            if c_idx == 1 and val in RAG_COLORS:
                cell.fill.fore_color.rgb = RAG_COLORS[val][0]
            else:
                cell.fill.fore_color.rgb = WHITE if r_idx % 2 == 1 else LIGHT_BG
            p = cell.text_frame.paragraphs[0]
            p.text = val
            p.font.size = Pt(10)
            if c_idx == 1 and val in RAG_COLORS:
                p.font.bold = True
                p.font.color.rgb = RAG_COLORS[val][2]
            else:
                p.font.color.rgb = NAVY

    # SLIDE 4: Documented Decisions & Next-7-Day Actions
    s4 = prs.slides.add_slide(blank)
    _add_header_and_footer(s4, brief.slide4_action_title, "Decisions & Next-7-Day Execution", 4)
    for i, dec in enumerate(brief.decisions_documented[:4]):
        _add_left_accent_card(
            s4, Inches(0.6), Inches(1.55 + i * 1.32), Inches(12.133), Inches(1.18),
            f"Documented Decision / Action #{i+1}", dec, "GREEN"
        )

    prs.save(output_path)

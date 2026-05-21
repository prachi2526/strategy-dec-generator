from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
import os

BCG_GREEN = RGBColor(0, 135, 81)
BCG_DARK  = RGBColor(0, 40, 85)
WHITE     = RGBColor(255, 255, 255)
LIGHT_GRAY = RGBColor(245, 245, 245)
DARK_GRAY  = RGBColor(80, 80, 80)

def set_bg(slide, color):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color

def add_textbox(slide, text, left, top, width, height,
                font_size=14, bold=False, color=RGBColor(0,0,0),
                align=PP_ALIGN.LEFT, wrap=True):
    txBox = slide.shapes.add_textbox(
        Inches(left), Inches(top), Inches(width), Inches(height)
    )
    tf = txBox.text_frame
    tf.word_wrap = wrap
    p = tf.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = text
    run.font.size = Pt(font_size)
    run.font.bold = bold
    run.font.color.rgb = color
    return txBox

def add_slide_title(slide, title, subtitle=None):
    set_bg(slide, WHITE)
    header = slide.shapes.add_shape(
        1, Inches(0), Inches(0), Inches(10), Inches(1.1)
    )
    header.fill.solid()
    header.fill.fore_color.rgb = BCG_DARK
    header.line.fill.background()

    add_textbox(slide, title, 0.3, 0.15, 9, 0.8,
                font_size=24, bold=True, color=WHITE)

    if subtitle:
        add_textbox(slide, subtitle, 0.3, 1.2, 9, 0.5,
                    font_size=14, color=DARK_GRAY)

def build_deck(strategy_data: dict, output_path: str = "strategy_deck.pptx"):
    prs = Presentation()
    prs.slide_width  = Inches(10)
    prs.slide_height = Inches(7.5)

    blank = prs.slide_layouts[6]
    sections = strategy_data["sections"]
    company  = strategy_data["company"]
    problem  = strategy_data["problem"]

    # --- Slide 1: Title ---
    slide1 = prs.slides.add_slide(blank)
    set_bg(slide1, BCG_DARK)

    bar = slide1.shapes.add_shape(
        1, Inches(0), Inches(5.5), Inches(10), Inches(0.25)
    )
    bar.fill.solid()
    bar.fill.fore_color.rgb = BCG_GREEN
    bar.line.fill.background()

    add_textbox(slide1, company.upper(), 0.6, 1.5, 9, 1.2,
                font_size=40, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
    add_textbox(slide1, problem.title(), 0.6, 2.8, 9, 0.8,
                font_size=18, color=RGBColor(180,200,220), align=PP_ALIGN.CENTER)
    add_textbox(slide1, "Strategic Analysis — BCG Framework", 0.6, 3.6, 9, 0.5,
                font_size=13, color=RGBColor(150,170,190), align=PP_ALIGN.CENTER)
    add_textbox(slide1, "Confidential | Strategy Deck", 0.6, 6.8, 9, 0.4,
                font_size=10, color=RGBColor(120,140,160), align=PP_ALIGN.CENTER)

    # --- Slide 2: Executive Summary ---
    slide2 = prs.slides.add_slide(blank)
    add_slide_title(slide2, "Executive Summary", f"{company} · {problem.title()}")
    add_textbox(slide2, sections.get("EXECUTIVE SUMMARY", ""),
                0.4, 1.6, 9.2, 4.5, font_size=14, color=DARK_GRAY)

    # --- Slide 3: Situation ---
    slide3 = prs.slides.add_slide(blank)
    add_slide_title(slide3, "Situation", "Current state of the business and market")
    box = slide3.shapes.add_shape(
        1, Inches(0.4), Inches(1.6), Inches(9.2), Inches(4.5)
    )
    box.fill.solid()
    box.fill.fore_color.rgb = LIGHT_GRAY
    box.line.fill.background()
    add_textbox(slide3, sections.get("SITUATION", ""),
                0.6, 1.8, 8.8, 4.1, font_size=14, color=DARK_GRAY)

    # --- Slide 4: Complication ---
    slide4 = prs.slides.add_slide(blank)
    add_slide_title(slide4, "Complication", "The core problem and why it matters now")
    box2 = slide4.shapes.add_shape(
        1, Inches(0.4), Inches(1.6), Inches(9.2), Inches(4.5)
    )
    box2.fill.solid()
    box2.fill.fore_color.rgb = RGBColor(255, 245, 245)
    box2.line.fill.background()
    add_textbox(slide4, sections.get("COMPLICATION", ""),
                0.6, 1.8, 8.8, 4.1, font_size=14, color=DARK_GRAY)

    # --- Slide 5: Resolution ---
    slide5 = prs.slides.add_slide(blank)
    add_slide_title(slide5, "Resolution", "Strategic recommendations")
    recs = sections.get("RESOLUTION", "").split("\n")
    y = 1.6
    for rec in recs:
        if rec.strip():
            add_textbox(slide5, rec.strip(), 0.4, y, 9.2, 0.8,
                        font_size=13, color=DARK_GRAY)
            accent = slide5.shapes.add_shape(
                1, Inches(0.4), Inches(y + 0.05), Inches(0.08), Inches(0.5)
            )
            accent.fill.solid()
            accent.fill.fore_color.rgb = BCG_GREEN
            accent.line.fill.background()
            y += 0.9

    # --- Slide 6: Key Facts ---
    slide6 = prs.slides.add_slide(blank)
    add_slide_title(slide6, "Key Facts", "Data points from research")
    facts = sections.get("KEY FACTS", "").split("\n")
    y = 1.6
    for fact in facts:
        if fact.strip():
            add_textbox(slide6, fact.strip(), 0.4, y, 9.2, 0.7,
                        font_size=13, color=DARK_GRAY)
            y += 0.75

    # --- Slide 7: Sources ---
    slide7 = prs.slides.add_slide(blank)
    add_slide_title(slide7, "Sources", "Research citations")
    sources_text = "\n".join([
        f"• {s['title']} — {s['url']}"
        for s in strategy_data["sources"][:8]
    ])
    add_textbox(slide7, sources_text, 0.4, 1.6, 9.2, 5.5,
                font_size=10, color=DARK_GRAY)

    prs.save(output_path)
    return output_path
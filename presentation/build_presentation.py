import argparse
from pathlib import Path

from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt
import qrcode

# Dark-fantasy palette matching the deployed web app
BG_OBSIDIAN = RGBColor(0x12, 0x12, 0x16)
BG_SURFACE = RGBColor(0x18, 0x1B, 0x24)
BG_CARD = RGBColor(0x1E, 0x22, 0x2E)
BORDER_SUBTLE = RGBColor(0x2F, 0x36, 0x48)
BORDER_GOLD = RGBColor(0xC9, 0xA4, 0x5C)
TEXT_PARCHMENT = RGBColor(0xEA, 0xE6, 0xDF)
TEXT_MUTED = RGBColor(0xA6, 0xA0, 0x95)
ACCENT_GOLD = RGBColor(0xC9, 0xA4, 0x5C)
ACCENT_EMERALD = RGBColor(0x52, 0xB7, 0x88)
ACCENT_EMBER = RGBColor(0xC9, 0x5B, 0x59)

FONT_SERIF = "Liberation Serif"
FONT_SANS = "Noto Sans"

SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)
LIVE_URL = "http://222.167.252.197"


def set_slide_bg(slide, color: RGBColor = BG_OBSIDIAN) -> None:
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_rect(
    slide,
    left: float,
    top: float,
    width: float,
    height: float,
    fill_color: RGBColor = BG_SURFACE,
    border_color: RGBColor | None = BORDER_SUBTLE,
    border_pt: float = 1.0,
    rounded: bool = True,
):
    shape_type = MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE
    shape = slide.shapes.add_shape(
        shape_type, Inches(left), Inches(top), Inches(width), Inches(height)
    )
    if rounded and hasattr(shape, "adjustments") and len(shape.adjustments) > 0:
        shape.adjustments[0] = 0.04
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    if border_color is not None:
        shape.line.color.rgb = border_color
        shape.line.width = Pt(border_pt)
    else:
        shape.line.fill.background()
    return shape


def add_textbox(
    slide,
    left: float,
    top: float,
    width: float,
    height: float,
    text: str = "",
    font_name: str = FONT_SANS,
    font_size: int = 15,
    color: RGBColor = TEXT_PARCHMENT,
    bold: bool = False,
    italic: bool = False,
    align: PP_ALIGN = PP_ALIGN.LEFT,
    valign: MSO_ANCHOR = MSO_ANCHOR.TOP,
):
    box = slide.shapes.add_textbox(
        Inches(left), Inches(top), Inches(width), Inches(height)
    )
    tf = box.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = valign
    tf.margin_left = Inches(0.04)
    tf.margin_right = Inches(0.04)
    tf.margin_top = Inches(0.02)
    tf.margin_bottom = Inches(0.02)
    if text:
        for idx, line in enumerate(text.split("\n")):
            p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
            p.alignment = align
            p.line_spacing = 1.15
            run = p.add_run()
            run.text = line
            run.font.name = font_name
            run.font.size = Pt(font_size)
            run.font.color.rgb = color
            run.font.bold = bold
            run.font.italic = italic
    return box


def add_bullets(
    slide,
    left: float,
    top: float,
    width: float,
    height: float,
    items: list[str],
    font_size: int = 14,
    color: RGBColor = TEXT_PARCHMENT,
    bullet_color: RGBColor = ACCENT_GOLD,
    space_after: int = 8,
):
    box = slide.shapes.add_textbox(
        Inches(left), Inches(top), Inches(width), Inches(height)
    )
    tf = box.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.04)
    tf.margin_right = Inches(0.04)
    tf.margin_top = Inches(0.02)
    tf.margin_bottom = Inches(0.02)

    for idx, item in enumerate(items):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.space_after = Pt(space_after)
        p.line_spacing = 1.2

        dot = p.add_run()
        dot.text = "▸ "
        dot.font.name = FONT_SANS
        dot.font.size = Pt(font_size)
        dot.font.color.rgb = bullet_color
        dot.font.bold = True

        run = p.add_run()
        run.text = item
        run.font.name = FONT_SANS
        run.font.size = Pt(font_size)
        run.font.color.rgb = color
    return box


def add_header(slide, title: str, subtitle: str, slide_num: int, total: int = 9) -> None:
    set_slide_bg(slide)
    add_textbox(
        slide,
        0.65,
        0.38,
        9.5,
        0.55,
        title,
        font_name=FONT_SERIF,
        font_size=28,
        color=ACCENT_GOLD,
        bold=True,
    )
    add_textbox(
        slide,
        0.65,
        0.92,
        11.2,
        0.38,
        subtitle,
        font_name=FONT_SANS,
        font_size=14,
        color=TEXT_MUTED,
    )
    add_rect(slide, 0.65, 1.32, 12.03, 0.02, fill_color=BORDER_GOLD, border_color=None, rounded=False)
    add_textbox(
        slide,
        11.4,
        7.05,
        1.3,
        0.3,
        f"{slide_num} / {total}",
        font_name=FONT_SANS,
        font_size=11,
        color=TEXT_MUTED,
        align=PP_ALIGN.RIGHT,
    )
    add_textbox(
        slide,
        0.65,
        7.05,
        6.0,
        0.3,
        "Chronicles of the Abyss  •  Solo D&D Web Application",
        font_name=FONT_SANS,
        font_size=11,
        color=TEXT_MUTED,
    )


def generate_qr(url: str, dest: Path) -> Path:
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_M,
        box_size=10,
        border=2,
    )
    qr.add_data(url)
    qr.make(fit=True)
    img = qr.make_image(fill_color="#121216", back_color="#EAE6DF")
    img.save(dest)
    return dest


def add_framed_image(
    slide,
    img_path: Path,
    left: float,
    top: float,
    width: float,
    height: float,
    fallback_label: str,
    border_color: RGBColor = BORDER_GOLD,
) -> None:
    add_rect(
        slide,
        left,
        top,
        width,
        height,
        fill_color=BG_SURFACE,
        border_color=border_color,
        border_pt=1.25,
        rounded=True,
    )
    pad = 0.08
    inner_w = width - 2 * pad
    inner_h = height - 2 * pad

    if img_path.exists():
        with Image.open(img_path) as im:
            iw, ih = im.size
        ratio_img = iw / ih
        ratio_box = inner_w / inner_h
        if ratio_img > ratio_box:
            draw_w = inner_w
            draw_h = inner_w / ratio_img
        else:
            draw_h = inner_h
            draw_w = inner_h * ratio_img
        x = left + pad + (inner_w - draw_w) / 2
        y = top + pad + (inner_h - draw_h) / 2
        slide.shapes.add_picture(
            str(img_path), Inches(x), Inches(y), width=Inches(draw_w), height=Inches(draw_h)
        )
    else:
        add_textbox(
            slide,
            left + 0.2,
            top + height / 2 - 0.3,
            width - 0.4,
            0.6,
            f"[Screenshot placeholder: {fallback_label}]",
            font_size=13,
            color=TEXT_MUTED,
            align=PP_ALIGN.CENTER,
            valign=MSO_ANCHOR.MIDDLE,
        )


def build_deck(output_pptx: Path, screenshots_dir: Path, temp_dir: Path) -> None:
    prs = Presentation()
    prs.slide_width = SLIDE_W
    prs.slide_height = SLIDE_H
    blank_layout = prs.slide_layouts[6]

    qr_path = generate_qr(LIVE_URL, temp_dir / "live_qr.png")

    # ------------------------------------------------------------------
    # SLIDE 1: TITLE SLIDE
    # ------------------------------------------------------------------
    s1 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s1)
    add_rect(s1, 0.4, 0.4, 12.53, 6.7, fill_color=BG_OBSIDIAN, border_color=BORDER_GOLD, border_pt=1.2, rounded=True)

    # Top badge
    add_rect(s1, 0.85, 0.9, 4.95, 0.42, fill_color=BG_CARD, border_color=BORDER_GOLD, border_pt=1.0)
    add_textbox(
        s1,
        0.85,
        0.9,
        4.95,
        0.42,
        "CREATIVE DIGITAL PROJECT  •  ENGLISH DEFENSE",
        font_size=11,
        color=ACCENT_GOLD,
        bold=True,
        align=PP_ALIGN.CENTER,
        valign=MSO_ANCHOR.MIDDLE,
    )

    add_textbox(
        s1,
        0.85,
        1.75,
        7.5,
        1.1,
        "Chronicles of the Abyss",
        font_name=FONT_SERIF,
        font_size=44,
        color=ACCENT_GOLD,
        bold=True,
    )
    add_textbox(
        s1,
        0.85,
        2.78,
        7.5,
        0.6,
        "Interactive Solo D&D Web Application",
        font_name=FONT_SANS,
        font_size=22,
        color=TEXT_PARCHMENT,
    )
    add_rect(s1, 0.85, 3.55, 2.2, 0.04, fill_color=ACCENT_GOLD, border_color=None, rounded=False)

    add_textbox(
        s1,
        0.85,
        3.85,
        7.4,
        0.95,
        "An always-available, bilingual dark-fantasy RPG powered by a\ncustom AI Dungeon Master engine and persistent hero sheets.",
        font_size=15,
        color=TEXT_MUTED,
    )

    add_rect(s1, 0.85, 5.2, 7.2, 1.15, fill_color=BG_SURFACE, border_color=BORDER_SUBTLE)
    add_textbox(
        s1,
        1.08,
        5.35,
        6.8,
        0.38,
        "Presenter: [Your Name]  •  [Group / Course]",
        font_size=15,
        color=TEXT_PARCHMENT,
        bold=True,
    )
    add_textbox(
        s1,
        1.08,
        5.78,
        6.8,
        0.35,
        f"Live Server: {LIVE_URL}",
        font_size=13,
        color=ACCENT_GOLD,
    )

    # Right QR Card
    add_rect(s1, 8.75, 1.35, 3.6, 5.0, fill_color=BG_SURFACE, border_color=BORDER_GOLD, border_pt=1.25)
    add_textbox(
        s1,
        8.95,
        1.62,
        3.2,
        0.4,
        "PLAY LIVE ON YOUR PHONE",
        font_size=12,
        color=ACCENT_GOLD,
        bold=True,
        align=PP_ALIGN.CENTER,
    )
    s1.shapes.add_picture(str(qr_path), Inches(9.25), Inches(2.15), width=Inches(2.6), height=Inches(2.6))
    add_textbox(
        s1,
        8.95,
        4.95,
        3.2,
        0.45,
        "Scan QR Code to Open App",
        font_size=14,
        color=TEXT_PARCHMENT,
        bold=True,
        align=PP_ALIGN.CENTER,
    )
    add_textbox(
        s1,
        8.95,
        5.42,
        3.2,
        0.4,
        LIVE_URL,
        font_size=13,
        color=TEXT_MUTED,
        align=PP_ALIGN.CENTER,
    )

    # ------------------------------------------------------------------
    # SLIDE 2: THE PROBLEM & WHY IT MATTERS
    # ------------------------------------------------------------------
    s2 = prs.slides.add_slide(blank_layout)
    add_header(
        s2,
        "The Problem & Why It Matters",
        "Why both classic tabletop RPGs and ordinary AI chatbots leave players stuck",
        2,
    )

    prob_cards = [
        (
            "01  •  GROUP SCHEDULING",
            "Classic D&D Is Hard to Organize",
            [
                "Needs 4–6 synced schedules",
                "Requires an experienced human DM",
                "Hard to start for solo learners",
            ],
        ),
        (
            "02  •  AI AMNESIA",
            "Generic Chats Break Immersion",
            [
                "Forget hero HP, stats & items",
                "Lose plot memory after long chats",
                "No real character progression",
            ],
        ),
        (
            "03  •  ENGLISH PRACTICE",
            "Passive Study Lacks Engagement",
            [
                "Textbook drills feel repetitive",
                "Fluency needs real decisions",
                "Stories motivate daily reading",
            ],
        ),
    ]

    for i, (tag, card_title, bullets) in enumerate(prob_cards):
        cx = 0.65 + i * 4.1
        add_rect(s2, cx, 1.7, 3.83, 3.95, fill_color=BG_SURFACE, border_color=BORDER_GOLD if i == 1 else BORDER_SUBTLE)
        add_rect(s2, cx + 0.25, 1.95, 2.55, 0.34, fill_color=BG_CARD, border_color=BORDER_GOLD)
        add_textbox(
            s2, cx + 0.25, 1.95, 2.55, 0.34, tag,
            font_size=10, color=ACCENT_GOLD, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE
        )
        add_textbox(
            s2, cx + 0.25, 2.48, 3.33, 0.65, card_title,
            font_name=FONT_SERIF, font_size=19, color=TEXT_PARCHMENT, bold=True
        )
        add_bullets(s2, cx + 0.25, 3.25, 3.33, 2.1, bullets, font_size=14, space_after=12)

    add_rect(s2, 0.65, 5.9, 12.03, 0.85, fill_color=BG_CARD, border_color=BORDER_GOLD)
    add_textbox(
        s2,
        0.9,
        6.02,
        11.5,
        0.6,
        "Relevance: Combines full-stack web engineering & AI context design with engaging interactive English reading and writing.",
        font_size=14,
        color=TEXT_PARCHMENT,
        valign=MSO_ANCHOR.MIDDLE,
    )

    # ------------------------------------------------------------------
    # SLIDE 3: GOAL & OBJECTIVES
    # ------------------------------------------------------------------
    s3 = prs.slides.add_slide(blank_layout)
    add_header(
        s3,
        "Goal & Concrete Objectives",
        "A clear engineering roadmap from player problem to working live product",
        3,
    )

    add_rect(s3, 0.65, 1.65, 12.03, 1.12, fill_color=BG_CARD, border_color=BORDER_GOLD, border_pt=1.5)
    add_textbox(
        s3, 0.9, 1.77, 11.5, 0.28, "PROJECT GOAL",
        font_size=11, color=ACCENT_GOLD, bold=True
    )
    add_textbox(
        s3,
        0.9,
        2.06,
        11.5,
        0.6,
        "Build and deploy an accessible solo D&D web app where anyone can sign in, forge a hero, and play a persistent bilingual campaign.",
        font_name=FONT_SERIF,
        font_size=17,
        color=TEXT_PARCHMENT,
    )

    objectives = [
        ("01", "Accounts & Persistent Sheets", [
            "User registration and login via secure cookies",
            "PostgreSQL database saves heroes & full chat logs",
        ]),
        ("02", "Custom AI Harness", [
            "Injects complete character sheet on every turn",
            "Prevents broken history if an error happens",
        ]),
        ("03", "Dark-Fantasy UX & i18n", [
            "Live token-by-token story streaming (SSE)",
            "Instant EN / RU switch across UI, templates & DM",
        ]),
        ("04", "Live Cloud Deployment", [
            "Containerized with Docker Compose & Nginx",
            "Deployed publicly on a Linux VPS",
        ]),
    ]

    for idx, (num, obj_title, obj_bullets) in enumerate(objectives):
        col = idx % 2
        row = idx // 2
        ox = 0.65 + col * 6.15
        oy = 3.05 + row * 1.9
        add_rect(s3, ox, oy, 5.88, 1.68, fill_color=BG_SURFACE, border_color=BORDER_SUBTLE)
        add_rect(s3, ox + 0.22, oy + 0.22, 0.56, 0.56, fill_color=BG_CARD, border_color=BORDER_GOLD)
        add_textbox(
            s3, ox + 0.22, oy + 0.22, 0.56, 0.56, num,
            font_name=FONT_SERIF, font_size=18, color=ACCENT_GOLD, bold=True,
            align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE
        )
        add_textbox(
            s3, ox + 0.95, oy + 0.24, 4.7, 0.42, obj_title,
            font_name=FONT_SERIF, font_size=18, color=TEXT_PARCHMENT, bold=True
        )
        add_bullets(s3, ox + 0.95, oy + 0.72, 4.7, 0.85, obj_bullets, font_size=13, space_after=6)

    # ------------------------------------------------------------------
    # SLIDE 4: CREATIVE CONCEPT & UNIQUENESS
    # ------------------------------------------------------------------
    s4 = prs.slides.add_slide(blank_layout)
    add_header(
        s4,
        "Creative Concept & Uniqueness",
        "From tabletop complexity to an instant, persistent solo web RPG",
        4,
    )

    flow_steps = [
        ("1. Sign In", "Personal account & private hero roster"),
        ("2. Pick / Create Hero", "2-click archetypes or custom D&D stats"),
        ("3. Instant Campaign", "AI Dungeon Master opens tailored scene"),
        ("4. Persistent World", "Resume anytime across desktop & phone"),
    ]
    for i, (st_title, st_desc) in enumerate(flow_steps):
        fx = 0.65 + i * 3.1
        add_rect(s4, fx, 1.65, 2.75, 1.45, fill_color=BG_SURFACE, border_color=BORDER_GOLD)
        add_textbox(
            s4, fx + 0.18, 1.82, 2.39, 0.4, st_title,
            font_name=FONT_SERIF, font_size=17, color=ACCENT_GOLD, bold=True
        )
        add_textbox(
            s4, fx + 0.18, 2.28, 2.39, 0.68, st_desc,
            font_size=13, color=TEXT_PARCHMENT
        )
        if i < 3:
            add_textbox(
                s4, fx + 2.76, 2.05, 0.34, 0.5, "→",
                font_size=22, color=ACCENT_GOLD, bold=True, align=PP_ALIGN.CENTER
            )

    # Bottom left cards + right Auth screenshot
    add_rect(s4, 0.65, 3.38, 5.55, 1.58, fill_color=BG_CARD, border_color=BORDER_SUBTLE)
    add_textbox(
        s4, 0.9, 3.52, 5.1, 0.36, "4 Handcrafted Starter Archetypes",
        font_name=FONT_SERIF, font_size=17, color=ACCENT_GOLD, bold=True
    )
    add_bullets(
        s4, 0.9, 3.96, 5.1, 0.88,
        [
            "Warrior, Rogue, Wizard & Border Ranger",
            "Play in seconds or customize every stat",
        ],
        font_size=13, space_after=8
    )

    add_rect(s4, 0.65, 5.16, 5.55, 1.58, fill_color=BG_CARD, border_color=BORDER_SUBTLE)
    add_textbox(
        s4, 0.9, 5.3, 5.1, 0.36, "Bilingual Language Toggle (EN | RU)",
        font_name=FONT_SERIF, font_size=17, color=ACCENT_GOLD, bold=True
    )
    add_bullets(
        s4, 0.9, 5.74, 5.1, 0.88,
        [
            "English default boosts RPG reading & writing",
            "One click switches UI, templates & DM to Russian",
        ],
        font_size=13, space_after=8
    )

    add_framed_image(
        s4,
        screenshots_dir / "auth_screen.png",
        6.5,
        3.38,
        6.18,
        3.36,
        "Auth View (English Default)",
    )

    # ------------------------------------------------------------------
    # SLIDE 5: AESTHETIC DESIGN & USER EXPERIENCE
    # ------------------------------------------------------------------
    s5 = prs.slides.add_slide(blank_layout)
    add_header(
        s5,
        "Aesthetic Design & User Experience",
        "Dark-fantasy atmosphere designed for readability on desktop and mobile",
        5,
    )

    add_textbox(
        s5, 0.65, 1.52, 5.85, 0.32, "CHARACTER HUB — SAVED ROSTER",
        font_size=11, color=ACCENT_GOLD, bold=True
    )
    add_framed_image(
        s5,
        screenshots_dir / "hub_screen.png",
        0.65,
        1.85,
        5.85,
        3.85,
        "Character Hub View",
    )

    add_textbox(
        s5, 6.83, 1.52, 5.85, 0.32, "CHARACTER CREATOR — TEMPLATES & LIVE MODIFIERS",
        font_size=11, color=ACCENT_GOLD, bold=True
    )
    add_framed_image(
        s5,
        screenshots_dir / "creator_screen.png",
        6.83,
        1.85,
        5.85,
        3.85,
        "Character Creator View",
    )

    ux_pills = [
        ("Dark Obsidian & Gold Palette", "High contrast, zero eye strain"),
        ("Live D&D 5e Math", "Auto-calculated stat modifiers (+3, -1)"),
        ("Responsive Mobile UI", "Slide-over sheet drawer & thumb controls"),
    ]
    for i, (ptitle, psub) in enumerate(ux_pills):
        px = 0.65 + i * 4.1
        add_rect(s5, px, 5.92, 3.83, 0.9, fill_color=BG_SURFACE, border_color=BORDER_GOLD)
        add_textbox(
            s5, px + 0.2, 6.02, 3.43, 0.32, ptitle,
            font_name=FONT_SERIF, font_size=14, color=ACCENT_GOLD, bold=True
        )
        add_textbox(
            s5, px + 0.2, 6.38, 3.43, 0.32, psub,
            font_size=12, color=TEXT_PARCHMENT
        )

    # ------------------------------------------------------------------
    # SLIDE 6: GAMEPLAY & LIVE DEMO PREVIEW
    # ------------------------------------------------------------------
    s6 = prs.slides.add_slide(blank_layout)
    add_header(
        s6,
        "Gameplay & Live Demo Preview",
        "Two-column adventure interface with real-time Dungeon Master prose",
        6,
    )

    # Live Demo badge top-right
    add_rect(s6, 10.15, 0.45, 2.53, 0.44, fill_color=BG_CARD, border_color=ACCENT_EMERALD, border_pt=1.3)
    add_textbox(
        s6, 10.15, 0.45, 2.53, 0.44, "●  LIVE DEMO READY",
        font_size=12, color=ACCENT_EMERALD, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE
    )

    add_framed_image(
        s6,
        screenshots_dir / "game_screen.png",
        0.65,
        1.62,
        7.55,
        5.15,
        "Desktop Game View",
    )

    # Right column: Mobile preview + 3 concise callouts
    add_framed_image(
        s6,
        screenshots_dir / "mobile_game_screen.png",
        8.45,
        1.62,
        2.05,
        3.5,
        "Mobile Phone UI",
    )

    add_rect(s6, 10.65, 1.62, 2.03, 3.5, fill_color=BG_SURFACE, border_color=BORDER_SUBTLE)
    add_textbox(
        s6, 10.78, 1.8, 1.78, 0.4, "Mobile Ready",
        font_name=FONT_SERIF, font_size=15, color=ACCENT_GOLD, bold=True
    )
    add_bullets(
        s6, 10.78, 2.3, 1.78, 2.6,
        [
            "Compact HP/AC header",
            "Slide-over hero sheet",
            "No zoom or overflow",
        ],
        font_size=12, space_after=10
    )

    add_rect(s6, 8.45, 5.28, 4.23, 1.49, fill_color=BG_CARD, border_color=BORDER_GOLD)
    add_bullets(
        s6, 8.65, 5.42, 3.85, 1.25,
        [
            "Streaming words appear live as the DM writes",
            "Hero stats & gear stay visible at all times",
            "Safe visual backup if classroom Wi-Fi drops",
        ],
        font_size=12, space_after=6
    )

    # ------------------------------------------------------------------
    # SLIDE 7: UNDER THE HOOK (TECHNICAL COMPLEXITY)
    # ------------------------------------------------------------------
    s7 = prs.slides.add_slide(blank_layout)
    add_header(
        s7,
        "Under the Hood: System Architecture",
        "Production full-stack engineering behind a simple player experience",
        7,
    )

    # Outer Docker/VPS dashed frame
    outer = add_rect(s7, 0.65, 1.6, 12.03, 2.55, fill_color=BG_SURFACE, border_color=BORDER_GOLD, border_pt=1.2)
    add_textbox(
        s7, 0.85, 1.7, 11.6, 0.35,
        "DOCKER COMPOSE (3 ISOLATED CONTAINERS)  •  DEPLOYED ON LINUX VPS",
        font_size=11, color=ACCENT_GOLD, bold=True, align=PP_ALIGN.CENTER
    )

    arch_nodes = [
        ("Browser SPA", "Vanilla HTML / CSS / JS\nEN & RU + SSE Reader"),
        ("Nginx Proxy", "Port 80 Entry Point\nUnbuffered Streaming"),
        ("FastAPI + AI Harness", "Async Python Backend\nJWT + Context Builder"),
        ("PostgreSQL + Alembic", "3-Table Hierarchy\nUsers → Heroes → Logs"),
    ]
    for i, (ntitle, nsub) in enumerate(arch_nodes):
        nx = 0.95 + i * 2.95
        add_rect(s7, nx, 2.22, 2.58, 1.6, fill_color=BG_CARD, border_color=BORDER_GOLD if i == 2 else BORDER_SUBTLE)
        add_textbox(
            s7, nx + 0.12, 2.38, 2.34, 0.4, ntitle,
            font_name=FONT_SERIF, font_size=15, color=ACCENT_GOLD, bold=True, align=PP_ALIGN.CENTER
        )
        add_textbox(
            s7, nx + 0.12, 2.86, 2.34, 0.8, nsub,
            font_size=12, color=TEXT_PARCHMENT, align=PP_ALIGN.CENTER
        )
        if i < 3:
            add_textbox(
                s7, nx + 2.59, 2.75, 0.36, 0.5, "→",
                font_size=20, color=ACCENT_GOLD, bold=True, align=PP_ALIGN.CENTER
            )

    # 3 Accessible non-jargon highlight cards
    tech_cards = [
        (
            "Security & Privacy",
            [
                "Encrypted passwords (bcrypt)",
                "Protected HttpOnly session cookies",
                "Strict hero ownership isolation",
            ],
        ),
        (
            "Zero-Amnesia Context",
            [
                "Dynamic DM prompt built per turn",
                "Reads live HP, AC, stats & gear",
                "Injects last 16 messages of history",
            ],
        ),
        (
            "Reliable Streaming & DB",
            [
                "Real-time SSE token delivery",
                "Automatic cleanup if a request fails",
                "Versioned migrations with Alembic",
            ],
        ),
    ]
    for i, (t_title, t_bullets) in enumerate(tech_cards):
        tx = 0.65 + i * 4.1
        add_rect(s7, tx, 4.45, 3.83, 2.35, fill_color=BG_SURFACE, border_color=BORDER_SUBTLE)
        add_textbox(
            s7, tx + 0.25, 4.65, 3.33, 0.4, t_title,
            font_name=FONT_SERIF, font_size=18, color=ACCENT_GOLD, bold=True
        )
        add_bullets(s7, tx + 0.25, 5.18, 3.33, 1.5, t_bullets, font_size=13, space_after=8)

    # ------------------------------------------------------------------
    # SLIDE 8: RESULTS VS. OBJECTIVES
    # ------------------------------------------------------------------
    s8 = prs.slides.add_slide(blank_layout)
    add_header(
        s8,
        "Results vs. Objectives",
        "Every planned milestone verified on our live production server",
        8,
    )

    results = [
        ("Objective 1: Accounts & Persistence", "Users, Characters & Messages saved in PostgreSQL"),
        ("Objective 2: Custom AI Harness", "Hero stats, gear & 16-turn history injected reliably"),
        ("Objective 3: Dark-Fantasy UX & i18n", "Streaming EN/RU interface tested on desktop & mobile"),
        ("Objective 4: Live Cloud Deployment", "Running 24/7 via Docker Compose + Nginx on Linux VPS"),
    ]
    for i, (obj_lbl, res_lbl) in enumerate(results):
        ry = 1.65 + i * 1.28
        add_rect(s8, 0.65, ry, 7.65, 1.08, fill_color=BG_SURFACE, border_color=BORDER_SUBTLE)
        add_rect(s8, 0.85, ry + 0.28, 0.48, 0.48, fill_color=BG_CARD, border_color=ACCENT_EMERALD)
        add_textbox(
            s8, 0.85, ry + 0.28, 0.48, 0.48, "✓",
            font_size=18, color=ACCENT_EMERALD, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE
        )
        add_textbox(
            s8, 1.5, ry + 0.14, 6.6, 0.35, obj_lbl,
            font_name=FONT_SERIF, font_size=16, color=ACCENT_GOLD, bold=True
        )
        add_textbox(
            s8, 1.5, ry + 0.54, 6.6, 0.38, res_lbl,
            font_size=13, color=TEXT_PARCHMENT
        )

    # Right Self-Reflection Card
    add_rect(s8, 8.6, 1.65, 4.08, 4.92, fill_color=BG_CARD, border_color=BORDER_GOLD, border_pt=1.3)
    add_textbox(
        s8, 8.88, 1.9, 3.55, 0.45, "What I Learned",
        font_name=FONT_SERIF, font_size=21, color=ACCENT_GOLD, bold=True
    )
    add_bullets(
        s8,
        8.88,
        2.55,
        3.55,
        3.8,
        [
            "How database migrations & async APIs keep story state clean",
            "How to design responsive layouts tested on real phone widths",
            "How server proxies affect real-time text streaming",
            "How interactive storytelling improves English clarity & vocabulary",
        ],
        font_size=14,
        space_after=14,
    )

    # ------------------------------------------------------------------
    # SLIDE 9: FUTURE ROADMAP & Q&A
    # ------------------------------------------------------------------
    s9 = prs.slides.add_slide(blank_layout)
    add_header(
        s9,
        "Future Roadmap & Questions",
        "Next iterations to deepen tabletop gameplay — and open floor for discussion",
        9,
    )

    roadmap = [
        ("01  •  Built-in d20 Dice Engine", "Interactive dice animations with automatic stat modifier math"),
        ("02  •  Dynamic Sheet Updates", "Auto-update hero HP, gold & inventory directly from story events"),
        ("03  •  Custom Campaign Worlds", "Selectable horror/mystery settings, quest logs & exportable tales"),
    ]
    for i, (rtitle, rdesc) in enumerate(roadmap):
        ry = 1.7 + i * 1.65
        add_rect(s9, 0.65, ry, 7.15, 1.38, fill_color=BG_SURFACE, border_color=BORDER_SUBTLE)
        add_textbox(
            s9, 0.92, ry + 0.22, 6.6, 0.4, rtitle,
            font_name=FONT_SERIF, font_size=18, color=ACCENT_GOLD, bold=True
        )
        add_textbox(
            s9, 0.92, ry + 0.7, 6.6, 0.5, rdesc,
            font_size=14, color=TEXT_PARCHMENT
        )

    # Right Thank You / Q&A Panel + QR
    add_rect(s9, 8.15, 1.7, 4.53, 4.68, fill_color=BG_CARD, border_color=BORDER_GOLD, border_pt=1.5)
    add_textbox(
        s9, 8.4, 2.0, 4.03, 0.55, "Thank You!",
        font_name=FONT_SERIF, font_size=30, color=ACCENT_GOLD, bold=True, align=PP_ALIGN.CENTER
    )
    add_textbox(
        s9, 8.4, 2.6, 4.03, 0.45, "Questions & Live Demo",
        font_size=16, color=TEXT_PARCHMENT, align=PP_ALIGN.CENTER
    )
    s9.shapes.add_picture(str(qr_path), Inches(9.26), Inches(3.25), width=Inches(2.3), height=Inches(2.3))
    add_textbox(
        s9, 8.4, 5.75, 4.03, 0.4, LIVE_URL,
        font_size=13, color=ACCENT_GOLD, align=PP_ALIGN.CENTER
    )

    output_pptx.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(output_pptx))
    print(f"Saved presentation ({len(prs.slides)} slides) -> {output_pptx}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Build solo D&D presentation deck.")
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).resolve().parent / "dnd_project_presentation.pptx",
    )
    parser.add_argument(
        "--screenshots-dir",
        type=Path,
        default=Path(__file__).resolve().parent / "screenshots",
    )
    parser.add_argument(
        "--temp-dir",
        type=Path,
        default=Path("/tmp/dnd_presentation_assets"),
    )
    args = parser.parse_args()
    args.temp_dir.mkdir(parents=True, exist_ok=True)
    build_deck(args.output, args.screenshots_dir, args.temp_dir)


if __name__ == "__main__":
    main()

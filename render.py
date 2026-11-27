#!/usr/bin/env python3
"""Render the 26 November 2026 world-news infographic (1024x1024).

Draws an editorial one-page summary of Thursday 26 November 2026 from a
story list embedded below. All text is rendered by PIL: no generated
imagery, no network, deterministic output.
"""

import math
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024

FONT_DIR = "/usr/share/fonts/truetype/liberation"
BOLD = os.path.join(FONT_DIR, "LiberationSans-Bold.ttf")
REG = os.path.join(FONT_DIR, "LiberationSans-Regular.ttf")

PAPER = (244, 239, 230)
NAVY = (22, 35, 63)
GOLD = (201, 162, 39)
INK = (24, 28, 36)
GREY = (92, 96, 104)
CARD = (255, 255, 255)
CARD_EDGE = (214, 208, 196)

STORIES = [
    {
        "kicker": "UKRAINE  ·  WAR",
        "accent": (179, 38, 30),
        "icon": "blast",
        "headline": "Missiles hit Kyiv shopping centre",
        "summary": (
            "Russian ballistic missiles strike a shopping centre and two "
            "buildings overnight; seven people wounded, the mayor says."
        ),
    },
    {
        "kicker": "GULF  ·  ENERGY",
        "accent": (14, 107, 122),
        "icon": "tanker",
        "headline": "Two tankers 'hit by mines' near Hormuz",
        "summary": (
            "Two tankers catch fire after reported mine strikes off "
            "Oman; Iran's Guard says they took an unauthorised route."
        ),
    },
    {
        "kicker": "EGYPT  ·  DISASTER",
        "accent": (217, 122, 6),
        "icon": "flame",
        "headline": "Tanker blast kills 31 in Cairo",
        "summary": (
            "A fuel tanker overturns and explodes on Cairo's ring road, "
            "charring 27 vehicles; the driver is arrested, police say."
        ),
    },
    {
        "kicker": "EUROPE  ·  POLITICS",
        "accent": (31, 78, 156),
        "icon": "stars",
        "headline": "EU splits over EUR 45bn Ukraine loan",
        "summary": (
            "Leaders meet in Brussels to debate the 2028-2034 budget and a "
            "EUR 45 billion loan for Ukraine in 2027, divided over who pays."
        ),
    },
    {
        "kicker": "ASIA  ·  SECURITY",
        "accent": (91, 45, 142),
        "icon": "atom",
        "headline": "Kim orders wider nuclear deployment",
        "summary": (
            "Kim Jong Un urges wider use of tactical nuclear weapons "
            "across more domains, North Korean state media reports."
        ),
    },
    {
        "kicker": "AFRICA  ·  HEALTH",
        "accent": (46, 125, 50),
        "icon": "virus",
        "headline": "Ebola cases pass 12,000 in Congo",
        "summary": (
            "Government data shows cases topping 12,000 in the east as "
            "fighting disrupts efforts to contain the outbreak."
        ),
    },
]

ALSO = (
    "ALSO ON 26 NOVEMBER:  UK net migration falls to 77,000, its lowest "
    "since 1997 outside Covid  ·  Nvidia halts server shipments to four "
    "Southeast Asian countries, a report says  ·  US markets shut for "
    "Thanksgiving."
)


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap returning a list of lines that fit `width`."""
    lines = []
    for paragraph in text.split("\n"):
        words = paragraph.split()
        if not words:
            lines.append("")
            continue
        line = words[0]
        for word in words[1:]:
            trial = line + " " + word
            if draw.textlength(trial, font=fnt) <= width:
                line = trial
            else:
                lines.append(line)
                line = word
        lines.append(line)
    return lines


def draw_icon(draw, kind, cx, cy, r, colour):
    """Small pictogram centred at (cx, cy) with radius r, in `colour`."""
    if kind == "blast":
        pts = []
        for i in range(16):
            ang = math.pi * i / 8
            rad = r if i % 2 == 0 else r * 0.45
            pts.append((cx + rad * math.cos(ang), cy + rad * math.sin(ang)))
        draw.polygon(pts, fill=colour)
        draw.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=(255, 255, 255))
    elif kind == "tanker":
        draw.polygon(
            [(cx - r, cy - 4), (cx + r, cy - 4), (cx + r - 10, cy + 12),
             (cx - r + 10, cy + 12)],
            fill=colour,
        )
        draw.rectangle([cx - r + 6, cy - 20, cx - r + 26, cy - 4],
                       fill=colour)
        draw.rectangle([cx + 2, cy - 16, cx + r - 8, cy - 4], fill=colour)
        for wx in (-r, -r // 3, r // 3):
            draw.arc([cx + wx, cy + 16, cx + wx + 22, cy + 30],
                     180, 360, fill=colour, width=3)
    elif kind == "flame":
        pts = [
            (cx, cy - r), (cx + r * 0.55, cy - r * 0.25),
            (cx + r * 0.8, cy + r * 0.3), (cx + r * 0.45, cy + r * 0.75),
            (cx, cy + r), (cx - r * 0.45, cy + r * 0.75),
            (cx - r * 0.8, cy + r * 0.3), (cx - r * 0.55, cy - r * 0.25),
        ]
        draw.polygon(pts, fill=colour)
        draw.ellipse([cx - 9, cy - 2, cx + 9, cy + 18], fill=(255, 255, 255))
    elif kind == "stars":
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=colour)
        for i in range(12):
            ang = 2 * math.pi * i / 12 - math.pi / 2
            sx = cx + (r - 12) * math.cos(ang)
            sy = cy + (r - 12) * math.sin(ang)
            draw.ellipse([sx - 3, sy - 3, sx + 3, sy + 3], fill=GOLD)
    elif kind == "atom":
        draw.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=colour)
        for k in range(3):
            a = k * math.pi / 3
            ex = r * math.cos(a)
            ey = r * math.sin(a) * 0.45
            # PIL cannot rotate ellipses: approximate an orbit with a
            # flattened ellipse drawn by sampling points.
            pts = []
            for t in range(0, 360, 6):
                th = math.radians(t)
                px = cx + r * math.cos(th) * math.cos(a) \
                    - r * 0.45 * math.sin(th) * math.sin(a)
                py = cy + r * math.cos(th) * math.sin(a) \
                    + r * 0.45 * math.sin(th) * math.cos(a)
                pts.append((px, py))
            draw.line(pts, fill=colour, width=3, joint="curve")
    elif kind == "virus":
        draw.ellipse([cx - r + 8, cy - r + 8, cx + r - 8, cy + r - 8],
                     fill=colour)
        for i in range(8):
            ang = 2 * math.pi * i / 8
            x0 = cx + (r - 10) * math.cos(ang)
            y0 = cy + (r - 10) * math.sin(ang)
            x1 = cx + r * math.cos(ang)
            y1 = cy + r * math.sin(ang)
            draw.line([x0, y0, x1, y1], fill=colour, width=4)
            draw.ellipse([x1 - 3, y1 - 3, x1 + 3, y1 + 3], fill=colour)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead -------------------------------------------------
    d.rectangle([0, 0, W, 148], fill=NAVY)
    d.rectangle([0, 148, W, 152], fill=GOLD)
    title = font(BOLD, 56)
    d.text((W // 2, 26), "THURSDAY 26 NOVEMBER 2026",
           font=title, fill=(255, 255, 255), anchor="ma")
    sub = font(BOLD, 25)
    d.text((W // 2, 100), "T H E   W O R L D   I N   O N E   P I C T U R E",
           font=sub, fill=GOLD, anchor="ma")

    # ---- story grid: 2 columns x 3 rows ---------------------------
    margin, gutter = 28, 20
    cell_w = (W - 2 * margin - gutter) // 2
    cell_h = 242
    top = 170
    f_kick = font(BOLD, 18)
    f_head = font(BOLD, 28)
    f_body = font(REG, 21)

    for i, s in enumerate(STORIES):
        col = i % 2
        row = i // 2
        x = margin + col * (cell_w + gutter)
        y = top + row * (cell_h + gutter)
        accent = s["accent"]

        d.rounded_rectangle([x, y, x + cell_w, y + cell_h], radius=10,
                            fill=CARD, outline=CARD_EDGE, width=2)
        d.rectangle([x, y + 10, x + 11, y + cell_h - 10], fill=accent)

        tx = x + 28
        d.text((tx, y + 16), s["kicker"], font=f_kick, fill=accent)

        # pictogram, top right
        draw_icon(d, s["icon"], x + cell_w - 52, y + 46, 30, accent)

        head_lines = wrap(d, s["headline"], f_head, cell_w - 28 - 92)
        hy = y + 46
        for line in head_lines[:2]:
            d.text((tx, hy), line, font=f_head, fill=INK)
            hy += 34

        body_lines = wrap(d, s["summary"], f_body, cell_w - 56)
        by = y + 46 + 2 * 34 + 10
        for line in body_lines[:3]:
            d.text((tx, by), line, font=f_body, fill=(52, 56, 64))
            by += 27

    # ---- footer ----------------------------------------------------
    fy = top + 3 * cell_h + 2 * gutter + 16
    f_also = font(REG, 20)
    f_also_b = font(BOLD, 20)
    also_lines = wrap(d, ALSO, f_also, W - 2 * margin)
    ay = fy
    for line in also_lines:
        if line.startswith("ALSO"):
            head, _, rest = line.partition(":")
            d.text((margin, ay), head + ":", font=f_also_b, fill=INK)
            hw = d.textlength(head + ": ", font=f_also_b)
            d.text((margin + hw, ay), rest, font=f_also, fill=(52, 56, 64))
        else:
            d.text((margin, ay), line, font=f_also, fill=(52, 56, 64))
        ay += 26

    src = font(REG, 16)
    d.text((margin, H - 26),
           "As reported on 26 November 2026  ·  Sources: Reuters, AP, "
           "Al Jazeera, Straits Times, NDTV, Augerton Digest",
           font=src, fill=GREY)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "entry.png")
    img.save(out, "PNG")
    print("wrote", out, img.size)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Draw the 3 December 2026 world-news poster (1024x1024 PNG).

Pure Pillow, no network, fully deterministic: fixed fonts, fixed layout,
fixed palette, so two runs produce byte-identical output.
Run:  python3 draw_poster.py   (writes entry.png next to this script)
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BG = (247, 243, 234)          # warm paper
INK = (16, 24, 40)            # near-black navy
RED = (178, 34, 34)           # masthead red
NAVY = (14, 42, 71)           # header band
CARD = (255, 255, 255)
MUTED = (74, 85, 104)
LINE = (203, 213, 225)

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap returning lines that fit `width` pixels."""
    lines = []
    for para in text.split("\n"):
        words, cur = para.split(), ""
        for w in words:
            trial = (cur + " " + w).strip()
            if draw.textlength(trial, font=fnt) <= width:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
    return lines


def draw_card(draw, x, y, w, h, tag, tag_color, headline, sub):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=10,
                           fill=CARD, outline=LINE, width=2)
    # tag chip
    tag_f = font(BOLD, 20)
    tw = draw.textlength(tag, font=tag_f)
    pad = 12
    draw.rounded_rectangle([x + 16, y + 14, x + 16 + tw + 2 * pad, y + 14 + 32],
                           radius=6, fill=tag_color)
    draw.text((x + 16 + pad, y + 19), tag, font=tag_f, fill=(255, 255, 255))
    # headline
    hl_f = font(BOLD, 33)
    lines = wrap(draw, headline, hl_f, w - 32)
    ty = y + 58
    for ln in lines[:2]:
        draw.text((x + 16, ty), ln, font=hl_f, fill=INK)
        ty += 40
    # sub-line
    sub_f = font(REG, 22)
    slines = wrap(draw, sub, sub_f, w - 32)
    sy = y + h - 18 - 26 * len(slines[:2])
    for ln in slines[:2]:
        draw.text((x + 16, sy), ln, font=sub_f, fill=MUTED)
        sy += 26


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # ---- masthead band ----
    d.rectangle([0, 0, W, 168], fill=NAVY)
    d.text((32, 22), "THE WORLD IN ONE DAY", font=font(BOLD, 26),
           fill=(252, 211, 77))
    d.text((32, 54), "3 DECEMBER 2026", font=font(BOLD, 78), fill=(255, 255, 255))
    d.text((32, 138), "THURSDAY  •  WORLD NEWS IN ONE IMAGE",
           font=font(BOLD, 22), fill=(191, 219, 254))

    # ---- six story cards, 2 columns x 3 rows ----
    stories = [
        ("OBITUARIES", RED,
         "Two legends lost in one day",
         "Warren Buffett, 96, and Michael Caine, 93, both die on 1 Dec; tributes pour in."),
        ("ASIA", (27, 94, 32),
         "Kim meets Xi in Beijing",
         "First state visit to China in 15 years; Beijing and Pyongyang tighten ties."),
        ("USA", (120, 53, 15),
         "Epstein bill goes to Trump",
         "Unanimous Senate vote sends the files bill to Trump's desk."),
        ("WEATHER", (8, 145, 178),
         "California under water",
         "Flash floods and mudslides hit Los Angeles in a powerful winter storm."),
        ("INDIA", (153, 27, 92),
         "India expands parliament",
         "Lok Sabha votes 363 to expand seats 790 to 850, with a 33% women's quota."),
        ("SECURITY", (67, 56, 202),
         "China tested space weapon",
         "Pentagon: Beijing tested a weapon in low Earth orbit in October."),
    ]
    cw, ch, gx, gy = 472, 236, 24, 20
    x0, y0 = 28, 188
    for i, (tag, color, head, sub) in enumerate(stories):
        cx = x0 + (i % 2) * (cw + gx)
        cy = y0 + (i // 2) * (ch + gy)
        draw_card(d, cx, cy, cw, ch, tag, color, head, sub)

    # ---- footer strip ----
    fy = y0 + 3 * ch + 2 * gy + 8
    d.rounded_rectangle([28, fy, W - 28, fy + 56], radius=10, fill=NAVY)
    d.text((48, fy + 17),
           "ALSO TODAY:  Brent crude above $96  •  Trump authorises aid to Syria",
           font=font(BOLD, 22), fill=(255, 255, 255))

    img.save("entry.png", format="PNG", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()

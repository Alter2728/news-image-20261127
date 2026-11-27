#!/usr/bin/env python3
"""Render the 27 November 2026 front page to entry.png (1024x1024, deterministic)."""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 243, 232)
INK = (18, 18, 18)
RED = (178, 24, 24)
NAVY = (20, 44, 92)
GREY = (90, 90, 90)
GOLD = (176, 124, 18)
TEAL = (10, 110, 110)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS_R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def f(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, font, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= max_w:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def block(draw, x, y, w, kicker, head, body, color, head_size=30, body_size=19):
    draw.rectangle([x, y, x + w, y + 5], fill=color)
    draw.text((x, y + 12), kicker, font=f(SANS, 15), fill=color)
    yy = y + 34
    for ln in wrap(draw, head, f(SERIF, head_size), w):
        draw.text((x, yy), ln, font=f(SERIF, head_size), fill=INK)
        yy += head_size + 4
    yy += 2
    for ln in wrap(draw, body, f(SANS_R, body_size), w):
        draw.text((x, yy), ln, font=f(SANS_R, body_size), fill=(40, 40, 40))
        yy += body_size + 5
    return yy


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([14, 14, W - 15, H - 15], outline=INK, width=4)

    # Masthead
    title = "THE WORLD TODAY"
    tf = f(SERIF, 64)
    tw = d.textlength(title, font=tf)
    d.text(((W - tw) / 2, 30), title, font=tf, fill=INK)
    sub = "FRIDAY 27 NOVEMBER 2026  ·  ONE DAY, ONE PAGE"
    sf = f(SANS, 21)
    sw = d.textlength(sub, font=sf)
    d.text(((W - sw) / 2, 108), sub, font=sf, fill=RED)
    d.line([34, 142, W - 35, 142], fill=INK, width=3)
    d.line([34, 150, W - 35, 150], fill=INK, width=1)

    # Lead story (left)
    x, y, w = 38, 168, 590
    d.text((x, y), "MIDDLE EAST · LEAD STORY", font=f(SANS, 16), fill=RED)
    yy = y + 26
    for ln in ["DRONES OVER", "KUWAIT: TWO", "ITALIANS KILLED"]:
        d.text((x, yy), ln, font=f(SERIF, 46), fill=INK)
        yy += 52
    # simple drone + radar illustration
    cx, cy = x + 120, yy + 52
    d.ellipse([cx - 70, cy - 32, cx + 70, cy + 32], outline=NAVY, width=4)
    d.ellipse([cx - 40, cy - 18, cx + 40, cy + 18], outline=NAVY, width=2)
    d.line([cx - 92, cy - 48, cx + 92, cy + 48], fill=NAVY, width=3)
    d.line([cx + 92, cy - 48, cx - 92, cy + 48], fill=NAVY, width=3)
    d.rectangle([cx - 22, cy - 10, cx + 22, cy + 10], fill=RED)
    for dx, dy in [(-92, -48), (92, -48), (-92, 48), (92, 48)]:
        d.ellipse([cx + dx - 14, cy + dy - 14, cx + dx + 14, cy + dy + 14], outline=INK, width=4)
    d.text((x + 300, yy + 8), "Air-defence site hit", font=f(SANS, 22), fill=RED)
    d.text((x + 300, yy + 42), "Italy & Kuwait blame Iran", font=f(SANS_R, 20), fill=(40, 40, 40))
    d.text((x + 300, yy + 72), "Tehran denies involvement", font=f(SANS_R, 20), fill=(40, 40, 40))
    yy += 122
    for ln in wrap(d, "Two Rheinmetall Italia technicians died at a Kuwaiti air-defence surveillance station. Two others were injured. Iran denied any attack.", f(SANS_R, 20), w):
        d.text((x, yy), ln, font=f(SANS_R, 20), fill=(30, 30, 30))
        yy += 26

    # Right column: US storm
    rx, rw = 660, 326
    d.line([644, 168, 644, 560], fill=INK, width=2)
    y2 = block(d, rx, 168, rw, "UNITED STATES · WEATHER",
               "Thanksgiving storm floods the East Coast",
               "Nearly a million customers lost power; 2,000+ flights delayed. New York postponed the 100th Macy's parade to Saturday — a first.",
               NAVY, head_size=29, body_size=19)
    # big stats
    y2 += 10
    for num, lab in [("~960,000", "without power"), ("2,300+", "flights delayed"), ("100th", "parade moved to Sat")]:
        d.text((rx, y2), num, font=f(SERIF, 30), fill=NAVY)
        nw = d.textlength(num, font=f(SERIF, 30))
        d.text((rx + nw + 12, y2 + 10), lab, font=f(SANS_R, 17), fill=INK)
        y2 += 44

    d.line([34, 578, W - 35, 578], fill=INK, width=2)

    # Bottom grid: 3 columns x 2 rows
    cols = [
        ("GAZA", "Strikes kill 10 as ceasefire frays",
         "Five strikes and a shooting killed 10 Palestinians, hospital officials said; Hamas weighs a response.", RED),
        ("EUROPE", "EU budget talks end without a deal",
         "Leaders split over the 2028–34 budget; 24 states back a €45bn Ukraine loan, decision pushed to December.", NAVY),
        ("UKRAINE WAR", "Trump: Putin, \u201cpull back\u201d",
         "Trump said he urged Putin to pull back military aggression across Europe so a Ukraine deal can be made quickly.", GOLD),
        ("JAPAN", "Tokyo inflation hits 2.9%",
         "Core CPI rose fastest in 16 months, above the BOJ's 2% target — a December rate hike looks likely.", TEAL),
        ("BLACK FRIDAY", "Shoppers spend, but cautiously",
         "US holiday sales seen topping $1 trillion (+4.2%) even as 3.8% inflation squeezes budgets.", INK),
        ("AFRICA", "Guinea-Bissau delays vote to 2028",
         "The military government postponed elections by two years, extending its post-coup transition.", RED),
    ]
    col_w = 312
    for i, (k, htxt, b, c) in enumerate(cols):
        cxp = 38 + (i % 3) * (col_w + 18)
        cyp = 596 + (i // 3) * 182
        block(d, cxp, cyp, col_w, k, htxt, b, c, head_size=24, body_size=17)

    # Footer ticker
    d.line([34, 952, W - 35, 952], fill=INK, width=2)
    tick = "ALSO TODAY:  New Zealand coalition falls one seat short of a majority  ·  Taiwan votes Saturday in local elections  ·  EU starts process to name ECB chief successor"
    for i, ln in enumerate(wrap(d, tick, f(SANS, 17), W - 80)):
        d.text((38, 962 + i * 22), ln, font=f(SANS, 17), fill=GREY)

    img.save("entry.png", format="PNG", optimize=True)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Render entry.png: a one-page newspaper front for Saturday 5 December 2026.

Built with Pillow (local build tool only). The shipped entry program is main.ts,
which copies the finished entry.png to /output/entry.png. Every caption below
was checked against the reporting it names; sources are listed in README.md.
Run:  python3 render.py   (writes entry.png next to this file, 1024x1024)
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (22, 22, 22)
NAVY = (20, 33, 61)
GOLD = (201, 162, 39)
RED = (178, 34, 34)
TEAL = (14, 110, 110)
SKY = (174, 205, 226)
SAND = (232, 213, 175)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def centre(draw, y, text, fnt, fill, x0=0, x1=W):
    draw.text(((x0 + x1 - draw.textlength(text, font=fnt)) / 2, y),
              text, font=fnt, fill=fill)


def draw_jet(d, x, y, s, fill):
    """Simple delta-wing jet silhouette, nose pointing up-right."""
    pts = [(x, y - 46 * s), (x + 10 * s, y - 18 * s), (x + 44 * s, y + 6 * s),
           (x + 44 * s, y + 14 * s), (x + 12 * s, y + 10 * s),
           (x + 20 * s, y + 34 * s), (x + 12 * s, y + 34 * s),
           (x + 2 * s, y + 12 * s), (x - 8 * s, y + 30 * s),
           (x - 16 * s, y + 30 * s), (x - 10 * s, y + 8 * s),
           (x - 40 * s, y + 2 * s), (x - 40 * s, y - 6 * s),
           (x - 8 * s, y - 14 * s)]
    d.polygon(pts, fill=fill)
    d.ellipse([x - 4 * s, y - 26 * s, x + 6 * s, y - 16 * s], fill=(255, 255, 255))


def draw_gavel(d, x, y, s, fill):
    """A judge's gavel over a sounding block (head rotated 30 degrees)."""
    import math
    a = math.radians(30)
    ca, sa = math.cos(a), math.sin(a)

    def rot(px, py):
        return (x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s)

    # head: a rectangle 64 wide, 18 tall, centred at (-6, -26)
    hx, hy = -6, -26
    corners = [rot(hx - 32, hy - 9), rot(hx + 32, hy - 9),
               rot(hx + 32, hy + 9), rot(hx - 32, hy + 9)]
    d.polygon(corners, fill=fill)
    # handle: from head centre down-right to the block
    d.line([rot(hx, hy), (x + 34 * s, y + 26 * s)], fill=fill, width=int(10 * s))
    # sounding block
    d.rounded_rectangle([x - 52 * s, y + 22 * s, x + 52 * s, y + 38 * s],
                        radius=6 * s, fill=fill)


def draw_flame(d, x, y, s, fill):
    """A flame inside a tunnel arch."""
    d.pieslice([x - 58 * s, y - 46 * s, x + 58 * s, y + 46 * s],
               180, 360, fill=(90, 90, 90))
    d.rectangle([x - 58 * s, y, x + 58 * s, y + 46 * s], fill=(90, 90, 90))
    d.pieslice([x - 40 * s, y - 28 * s, x + 40 * s, y + 46 * s],
               180, 360, fill=(30, 30, 30))
    d.rectangle([x - 40 * s, y, x + 40 * s, y + 46 * s], fill=(30, 30, 30))
    pts = [(x, y - 44 * s), (x + 16 * s, y - 12 * s), (x + 8 * s, y + 6 * s),
           (x + 22 * s, y + 22 * s), (x, y + 40 * s), (x - 22 * s, y + 22 * s),
           (x - 8 * s, y + 6 * s), (x - 16 * s, y - 12 * s)]
    d.polygon(pts, fill=fill)


def draw_city(d, x, y, s, fill):
    """City skyline with a blast burst above one tower."""
    base = y + 42 * s
    towers = [(-58, 26, 30), (-30, 44, 26), (0, 58, 30), (30, 36, 26), (56, 20, 22)]
    for dx, hgt, wdt in towers:
        d.rectangle([x + dx * s - wdt * s / 2, base - hgt * s,
                     x + dx * s + wdt * s / 2, base], fill=fill)
    bx, by = x + 2 * s, base - 78 * s
    star = []
    for i in range(12):
        ang = i * 3.14159 / 6
        r = 26 * s if i % 2 == 0 else 10 * s
        star.append((bx + r * __import__("math").cos(ang),
                     by + r * __import__("math").sin(ang)))
    d.polygon(star, fill=(178, 34, 34))


STORIES = [
    dict(tag="THE GULF", colour=TEAL, icon="jet",
         head="U.S. JET DOWN IN THE GULF",
         lines=["F-16 crashes near the Strait of Hormuz;",
                "pilot rescued by a U.S. drone boat."]),
    dict(tag="UNITED STATES", colour=RED, icon="gavel",
         head="FORT HOOD GUNMAN EXECUTED",
         lines=["Nidal Hasan put to death by firing squad -",
                "the military's first execution since 1961."]),
    dict(tag="CHINA", colour=(176, 96, 0), icon="flame",
         head="TUNNEL FIRE KILLS 26 IN CHINA",
         lines=["Truck blaze in a Fujian highway tunnel;",
                "26 people dead, state media report."]),
    dict(tag="UKRAINE", colour=NAVY, icon="city",
         head="MISSILE HITS KYIV MALL",
         lines=["Russian strike on the Oasis mall kills four",
                "and wounds 12, Zelenskyy says."]),
]

ALSO_ON = [
    "PAKISTAN: Gunmen storm the Reko Diq mine - 9 killed, 30 hostages taken.",
    "SPACE: China's Tianwen-2 samples asteroid Kamo'oalewa, the smallest body ever sampled.",
    "HEALTH: A $40-a-year HIV prevention shot reaches Zambia; Uganda and Zimbabwe next.",
    "MARKETS: U.S. jobs flat in November; S&P 500 falls 1.5%, Nasdaq 2.4%.",
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- Masthead ----
    d.rectangle([28, 26, 996, 132], fill=NAVY)
    d.rectangle([28, 26, 996, 132], outline=GOLD, width=3)
    centre(d, 42, "THE WORLD IN ONE DAY", SERIF_B(52), (255, 255, 255))
    centre(d, 100, "S A T U R D A Y  ·  5  D E C E M B E R  2 0 2 6",
           SANS_B(21), GOLD)
    centre(d, 146, "Four stories that defined the day - from the Gulf to Kyiv,",
           SERIF(22), INK)
    centre(d, 172, "Fujian to Fort Hood.", SERIF(22), INK)

    # ---- Story grid (2 x 2) ----
    gx, gy = 28, 204
    cw, ch, gap = 472, 292, 24
    for i, st in enumerate(STORIES):
        x0 = gx + (i % 2) * (cw + gap)
        y0 = gy + (i // 2) * (ch + gap)
        d.rectangle([x0, y0, x0 + cw, y0 + ch], fill=(255, 255, 255),
                    outline=(180, 175, 160), width=2)
        # icon panel
        d.rectangle([x0 + 2, y0 + 2, x0 + cw - 2, y0 + 118], fill=SKY)
        cx, cy = x0 + cw // 2, y0 + 62
        {"jet": draw_jet, "gavel": draw_gavel,
         "flame": draw_flame, "city": draw_city}[st["icon"]](
            d, cx, cy, 1.0, st["colour"])
        # tag + headline + caption
        d.text((x0 + 20, y0 + 130), st["tag"], font=SANS_B(19), fill=st["colour"])
        head_lines = wrap(d, st["head"], SERIF_B(26), cw - 40)
        hy = y0 + 156
        for ln in head_lines:
            d.text((x0 + 20, hy), ln, font=SERIF_B(26), fill=INK)
            hy += 32
        cy2 = hy + 6
        for ln in st["lines"]:
            d.text((x0 + 20, cy2), ln, font=SANS(20), fill=(50, 50, 50))
            cy2 += 26

    # ---- ALSO ON strip ----
    ay = 204 + 2 * ch + gap + 14
    d.rectangle([28, ay, 996, ay + 128], fill=NAVY)
    d.text((48, ay + 12), "ALSO ON 5 DECEMBER", font=SANS_B(20), fill=GOLD)
    yy = ay + 42
    for item in ALSO_ON:
        d.text((48, yy), "\u2022  " + item, font=SANS(19), fill=(255, 255, 255))
        yy += 22

    # ---- Footer ----
    fy = ay + 128 + 12
    d.line([28, fy, 996, fy], fill=(150, 145, 130), width=2)
    centre(d, fy + 10,
           "All events happened, or were first reported, on Saturday 5 December 2026.",
           SANS(18), (80, 80, 80))
    centre(d, fy + 34,
           "Sources: Reuters  ·  Associated Press  ·  TRT World  ·  BBC",
           SANS(18), (80, 80, 80))

    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()

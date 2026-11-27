#!/usr/bin/env python3
"""Draw the World Frontpage news image for Friday 27 November 2026.

Fresh build for competition news-image-20261127. Draws entry.png at
1024x1024 with PIL (local build only). The shipped main.py never runs
this script: it only copies the pre-built entry.png.
Deterministic: no randomness, no timestamps, fixed layout and text.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

INK = (17, 17, 17)
PAPER = (255, 255, 255)
RED = (200, 16, 46)
DARKRED = (150, 10, 32)
GREY = (90, 90, 90)
LIGHT = (242, 242, 240)
RULE = (210, 210, 205)

REGION = {
    "Oceania": (0, 137, 123),
    "East Asia": (198, 40, 40),
    "SE Asia": (230, 110, 0),
    "South America": (173, 20, 87),
    "Europe": (21, 101, 192),
    "Africa": (46, 125, 50),
    "North America": (40, 53, 147),
    "Middle East": (141, 110, 0),
}

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)


def tint(c, f=0.88):
    return tuple(int(255 + (v - 255) * (1 - f)) for v in c)


def wrap(text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if fnt.getlength(t) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text(draw, xy, s, fnt, fill=INK, anchor="la"):
    draw.text(xy, s, font=fnt, fill=fill, anchor=anchor)


# ---------------------------------------------------------------- stories
# tag: OFFICIAL / REPORTED / CONFIRMED / CLAIM
HEROES = [
    dict(n=1, region="Oceania", kind="parliament", badge="65-65 DEADLOCK",
         head="New Zealand hung parliament",
         sub="Final count erases the coalition majority; Luxon must court Opportunity.",
         tag="CONFIRMED"),
    dict(n=2, region="Europe", kind="eu", badge="EU 1.58tn NO DEAL",
         head="EU fails on budget and Ukraine loan",
         sub="12 hours in Brussels end with no deal; talks resume 17-18 Dec.",
         tag="OFFICIAL"),
    dict(n=3, region="North America", kind="storm", badge="6,000+ FLIGHTS HIT",
         head="Thanksgiving storm batters US travel",
         sub="Power out on the East Coast as Black Friday crowds head out.",
         tag="REPORTED"),
]

FEATURES = [
    dict(n=4, region="East Asia", kind="chart", badge="16-MO HIGH",
         head="Tokyo inflation hits 16-month high",
         sub="Nikkei +0.7% as rate-hike bets grow.", tag="OFFICIAL"),
    dict(n=5, region="East Asia", kind="market", badge="BRENT $96.14",
         head="Asian shares steady after bruising month",
         sub="Dollar set for a third monthly gain.", tag="REPORTED"),
    dict(n=6, region="Europe", kind="shield", badge="PALANTIR DEAL",
         head="Poland to sign Palantir defence deal",
         sub="Pact to be signed on Friday, ministry says.", tag="REPORTED"),
    dict(n=7, region="North America", kind="flags", badge="PULL BACK",
         head="Trump adds Ukraine to 'pull back' call",
         sub="Revised NATO statement after Mar-a-Lago talks.", tag="REPORTED"),
    dict(n=8, region="South America", kind="bank", badge="NEW FINANCE CHIEF",
         head="Trabuco agrees to be Brazil finance chief",
         sub="Bradesco chairman to take the ministry job.", tag="REPORTED"),
    dict(n=9, region="Europe", kind="uk", badge="SWISS-STYLE DEAL",
         head="UK wins 'Swiss-style' EU consult rights",
         sub="New agreements give London a voice in Brussels.", tag="REPORTED"),
    dict(n=10, region="Europe", kind="cyber", badge="CYBER ALERT",
         head="France warns of 'unprecedented' cyber threat",
         sub="Cybersecurity chief sounds the alarm.", tag="OFFICIAL"),
    dict(n=11, region="North America", kind="ballot", badge="POPE VOTES BY MAIL",
         head="Pope Leo XIV to vote in US midterms",
         sub="Dual US-Vatican citizen applies for a ballot.", tag="REPORTED"),
    dict(n=12, region="North America", kind="plane", badge="FEDEX OFF RUNWAY",
         head="FedEx jet off runway; FAA halts Miami",
         sub="Cargo jet incident shuts Miami services.", tag="REPORTED"),
    dict(n=13, region="SE Asia", kind="mine", badge="13 IDENTIFIED",
         head="All 13 Pongkor miners identified",
         sub="Bodies of the trapped gold miners returned to families.", tag="OFFICIAL"),
]

BRIEFS = [
    (14, "Europe", "Zelensky warns of a new mass Russian strike", "CLAIM"),
    (15, "Europe", "Russia says it hit drone sites; 872 drones downed", "CLAIM"),
    (16, "North America", "US partners answer the tariff salvo", "REPORTED"),
    (17, "Europe", "Hernandez de Cos to lead the ECB", "CONFIRMED"),
    (18, "North America", "Nvidia on downgrade watch; halts server shipments", "REPORTED"),
    (19, "North America", "S&P futures +0.8% as Wall Street reopens", "REPORTED"),
    (20, "North America", "Black Friday online sales seen at $12.9bn", "REPORTED"),
    (21, "North America", "NYSE closes early at 1pm for Black Friday", "OFFICIAL"),
    (22, "East Asia", "Taiwan faces China election interference", "REPORTED"),
    (23, "Africa", "Guinea-Bissau delays elections until 2028", "REPORTED"),
    (24, "Africa", "Nigeria communal violence toll reaches 74", "REPORTED"),
    (25, "Middle East", "Hamas: 1,700 killed in ceasefire violations", "REPORTED"),
    (26, "Middle East", "Lebanon transport protests paralyse economy", "REPORTED"),
    (27, "Middle East", "Iraq jails 8 French nationals for life over ISIS", "CONFIRMED"),
    (28, "Middle East", "Turkiye rejects EU parliament Libya resolution", "REPORTED"),
    (29, "Middle East", "Israel starts settlement road near Bethlehem", "REPORTED"),
    (30, "Europe", "UK train attacker guilty of attempted murder", "CONFIRMED"),
    (31, "Europe", "65 arrested in Mediterranean border operation", "OFFICIAL"),
    (32, "Middle East", "Iran's energy crisis deepens", "REPORTED"),
    (33, "East Asia", "Kim: nuclear armament is irreversible", "CLAIM"),
    (34, "East Asia", "China launches new surveillance satellites", "CONFIRMED"),
    (35, "Middle East", "Saudi Arabia hits 50 Houthi positions", "CLAIM"),
    (36, "Europe", "Germany plans Syria return cash bonuses", "REPORTED"),
]

NUMBERS = [
    ("65-65", "NZ SEATS DEADLOCK"),
    ("EU 45bn", "UKRAINE LOAN STALLED"),
    ("$96.14", "BRENT A BARREL"),
    ("13", "MINERS IDENTIFIED"),
    ("6,000+", "FLIGHTS DELAYED"),
    ("$12.9bn", "BLACK FRIDAY ONLINE"),
]

TIMELINE = [
    ("01:00", "NZ final count out: hung parliament"),
    ("01:18", "Zelensky warns of new mass strike"),
    ("01:41", "EU: no budget deal, Costa confirms"),
    ("02:00", "Tokyo inflation hits 16-month high"),
    ("02:37", "Russia claims drone-site strikes"),
    ("03:35", "UK-EU 'Swiss-style' rights reported"),
    ("14:30", "NYSE opens; 1pm ET early close"),
]

DATECHECK = [
    "Giza tanker fire, 31 dead - 25 Nov",
    "Mayon volcano eruption - 30 Oct",
    "UK net migration 77,000 - 26 Nov",
    "Ebola in Congo tops 12,021 - 26 Nov",
    "Trump tariff salvo on 14 partners - 25 Nov",
    "Gaza: 10 killed; Hamas weighs reply - 26 Nov",
    "Jazan refinery attack, 1 killed - 26 Nov",
    "Musk's $18bn SpaceX gift - 26 Nov",
]

# (story number, lon, lat) for map pins
PINS = [
    (1, 174.8, -41.3), (2, 4.35, 50.85), (3, -77.0, 38.9),
    (4, 139.7, 35.7), (6, 21.0, 52.2), (8, -47.9, -15.8),
    (12, -80.2, 25.8), (13, 106.8, -6.6), (14, 30.5, 50.45),
    (23, -15.6, 11.9), (27, 44.4, 33.3), (33, 125.75, 39.03),
]

# coarse land mask: row -> list of (col_start, col_end), grid 64 x 26
LAND = {
    0: [(8, 14), (38, 56)], 1: [(5, 16), (31, 34), (38, 58)],
    2: [(5, 16), (30, 36), (38, 58)], 3: [(6, 15), (30, 37), (38, 58)],
    4: [(7, 15), (30, 37), (38, 57)], 5: [(8, 15), (30, 36), (39, 56)],
    6: [(8, 15), (30, 36), (40, 55), (56, 57)],
    7: [(9, 15), (31, 35), (40, 53), (56, 56)],
    8: [(9, 14), (31, 34), (40, 51)], 9: [(10, 13), (31, 33), (40, 50)],
    10: [(11, 13), (32, 37), (41, 45), (47, 50)],
    11: [(12, 13), (32, 38), (42, 44), (47, 50), (50, 55)],
    12: [(13, 14), (16, 19), (32, 38), (47, 49), (51, 55)],
    13: [(15, 20), (33, 38), (48, 50)], 14: [(16, 21), (33, 38), (49, 53)],
    15: [(16, 21), (34, 38), (51, 54)], 16: [(17, 21), (34, 37), (53, 57)],
    17: [(17, 20), (34, 37), (52, 58)], 18: [(18, 20), (35, 37), (52, 58)],
    19: [(18, 19), (35, 36), (53, 57)], 20: [(18, 19), (35, 36), (54, 57)],
    21: [(18, 19), (35, 35), (55, 56)], 22: [(18, 19), (59, 60)],
    23: [(59, 60)], 24: [(59, 59)],
}


# ---------------------------------------------------------------- illustrations
def illu(d, box, kind, color):
    """Bold flat vector scene inside box (x0, y0, x1, y1)."""
    x0, y0, x1, y1 = box
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    w, h = x1 - x0, y1 - y0
    bg = tint(color, 0.90)
    d.rectangle(box, fill=bg)
    fg = color
    white = (255, 255, 255)
    if kind == "parliament":  # domed building
        d.rectangle([cx - 52, cy + 8, cx + 52, cy + 34], fill=white)
        d.rectangle([cx - 52, cy + 8, cx + 52, cy + 14], fill=fg)
        for i in range(-2, 3):
            d.rectangle([cx + i * 20 - 4, cy + 14, cx + i * 20 + 4, cy + 34], fill=fg)
        d.pieslice([cx - 26, cy - 30, cx + 26, cy + 14], 180, 360, fill=fg)
        d.rectangle([cx - 3, cy - 40, cx + 3, cy - 28], fill=fg)
    elif kind == "eu":  # circle of stars
        d.ellipse([cx - 38, cy - 34, cx + 38, cy + 34], fill=(0, 51, 153))
        import math
        for i in range(12):
            a = math.radians(i * 30 - 90)
            sx, sy = cx + int(26 * math.cos(a)), cy + int(26 * math.sin(a))
            d.ellipse([sx - 4, sy - 4, sx + 4, sy + 4], fill=(255, 204, 0))
    elif kind == "storm":  # cloud, rain, lightning
        d.ellipse([cx - 52, cy - 26, cx - 6, cy + 12], fill=white)
        d.ellipse([cx - 22, cy - 36, cx + 34, cy + 6], fill=white)
        d.ellipse([cx + 6, cy - 22, cx + 54, cy + 12], fill=white)
        d.rectangle([cx - 52, cy - 2, cx + 54, cy + 12], fill=white)
        d.polygon([(cx + 6, cy + 8), (cx - 8, cy + 34), (cx + 2, cy + 34),
                   (cx - 6, cy + 52), (cx + 20, cy + 14), (cx + 8, cy + 14)], fill=(255, 204, 0))
        for i, rx in enumerate((-40, -14, 14, 40)):
            d.line([cx + rx, cy + 20, cx + rx - 4, cy + 34], fill=fg, width=4)
    elif kind == "chart":  # rising chart
        d.line([cx - 52, cy + 30, cx + 52, cy + 30], fill=fg, width=4)
        d.line([cx - 52, cy + 30, cx - 52, cy - 34], fill=fg, width=4)
        pts = [(cx - 48, cy + 18), (cx - 24, cy + 8), (cx - 2, cy + 14),
               (cx + 20, cy - 10), (cx + 48, cy - 28)]
        d.line(pts, fill=RED, width=6, joint="curve")
        d.polygon([(cx + 48, cy - 28), (cx + 30, cy - 28), (cx + 48, cy - 12)], fill=RED)
        for px, py in pts:
            d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=RED)
    elif kind == "market":  # candlesticks
        bars = [(-44, 10, 26, -6), (-22, -2, 18, -18), (0, 22, 30, 4),
                (22, -14, 8, -30), (44, -26, 2, -42)]
        for bx, top, bot, _ in bars:
            d.line([cx + bx, cy + top - 8, cx + bx, cy + bot + 8], fill=fg, width=3)
            d.rectangle([cx + bx - 8, cy + min(top, bot), cx + bx + 8, cy + max(top, bot)],
                        fill=fg if top < bot else (255, 255, 255), outline=fg, width=2)
        d.line([cx - 56, cy + 34, cx + 56, cy + 34], fill=fg, width=3)
    elif kind == "shield":
        d.polygon([(cx, cy - 36), (cx + 40, cy - 24), (cx + 40, cy + 4),
                   (cx, cy + 36), (cx - 40, cy + 4), (cx - 40, cy - 24)], fill=fg)
        d.line([(cx - 18, cy + 2), (cx - 6, cy + 14), (cx + 20, cy - 12)], fill=white, width=7)
    elif kind == "flags":  # two flags
        d.line([cx - 34, cy - 34, cx - 34, cy + 34], fill=fg, width=4)
        d.line([cx + 30, cy - 34, cx + 30, cy + 34], fill=fg, width=4)
        d.polygon([(cx - 34, cy - 34), (cx + 6, cy - 34), (cx - 2, cy - 14), (cx - 34, cy - 14)], fill=RED)
        d.polygon([(cx + 30, cy - 34), (cx + 58, cy - 26), (cx + 30, cy - 14)], fill=(0, 90, 160))
        d.ellipse([cx - 4, cy - 2, cx + 4, cy + 6], fill=(255, 204, 0))
    elif kind == "bank":
        d.polygon([(cx - 52, cy - 6), (cx, cy - 34), (cx + 52, cy - 6)], fill=fg)
        for i in range(-2, 3):
            d.rectangle([cx + i * 22 - 5, cy - 2, cx + i * 22 + 5, cy + 30], fill=white, outline=fg, width=2)
        d.rectangle([cx - 58, cy + 30, cx + 58, cy + 36], fill=fg)
    elif kind == "uk":  # tower + cross
        d.rectangle([cx - 16, cy - 34, cx + 16, cy + 34], fill=fg)
        d.rectangle([cx - 24, cy - 40, cx + 24, cy - 30], fill=fg)
        d.ellipse([cx - 9, cy - 22, cx + 9, cy - 4], fill=white)
        d.line([cx, cy - 22, cx, cy - 12], fill=fg, width=3)
        d.line([cx, cy - 13, cx + 6, cy - 13], fill=fg, width=3)
        d.rectangle([cx - 46, cy + 26, cx - 24, cy + 34], fill=RED)
        d.rectangle([cx + 24, cy + 26, cx + 46, cy + 34], fill=RED)
    elif kind == "cyber":  # padlock
        d.rectangle([cx - 34, cy - 4, cx + 34, cy + 34], fill=fg)
        d.arc([cx - 22, cy - 32, cx + 22, cy + 6], 180, 360, fill=fg, width=8)
        d.ellipse([cx - 6, cy + 6, cx + 6, cy + 18], fill=white)
        d.rectangle([cx - 2, cy + 14, cx + 2, cy + 26], fill=white)
        for dx, dy in ((-48, -28), (48, -28), (-48, 28), (48, 28)):
            d.ellipse([cx + dx - 4, cy + dy - 4, cx + dx + 4, cy + dy + 4], fill=RED)
    elif kind == "ballot":
        d.rectangle([cx - 40, cy - 6, cx + 40, cy + 34], fill=fg)
        d.rectangle([cx - 14, cy - 26, cx + 14, cy - 4], fill=white, outline=fg, width=3)
        d.rectangle([cx - 52, cy - 22, cx - 16, cy + 2], fill=white, outline=fg, width=2)
        d.line([(cx - 48, cy - 10), (cx - 40, cy - 2), (cx - 26, cy - 18)], fill=RED, width=4)
        d.line([(cx - 2, cy + 8), (cx + 8, cy + 20), (cx + 26, cy - 2)], fill=white, width=5)
    elif kind == "plane":
        d.polygon([(cx - 56, cy + 2), (cx + 40, cy + 2), (cx + 58, cy + 10),
                   (cx + 40, cy + 14), (cx - 56, cy + 14)], fill=fg)
        d.polygon([(cx - 10, cy + 2), (cx + 6, cy - 22), (cx + 22, cy + 2)], fill=fg)
        d.polygon([(cx - 30, cy + 14), (cx - 14, cy + 28), (cx - 2, cy + 14)], fill=fg)
        d.ellipse([cx + 34, cy + 4, cx + 44, cy + 12], fill=white)
        d.line([cx - 56, cy + 40, cx + 56, cy + 40], fill=RED, width=4)
        d.line([cx - 40, cy + 46, cx + 40, cy + 46], fill=RED, width=3)
    elif kind == "mine":
        d.polygon([(cx - 44, cy + 34), (cx - 20, cy - 30), (cx + 20, cy - 30), (cx + 44, cy + 34)], fill=fg)
        d.polygon([(cx - 24, cy + 34), (cx - 10, cy - 8), (cx + 10, cy - 8), (cx + 24, cy + 34)], fill=(40, 40, 40))
        d.ellipse([cx - 8, cy - 2, cx + 8, cy + 14], fill=(255, 204, 0))
        d.rectangle([cx - 52, cy + 34, cx + 52, cy + 40], fill=fg)
    elif kind == "satellite":
        d.rectangle([cx - 14, cy - 10, cx + 14, cy + 10], fill=fg)
        d.rectangle([cx - 44, cy - 6, cx - 16, cy + 6], fill=(0, 90, 160))
        d.rectangle([cx + 16, cy - 6, cx + 44, cy + 6], fill=(0, 90, 160))
        d.line([cx + 14, cy - 10, cx + 34, cy - 30], fill=fg, width=3)
        d.ellipse([cx - 58, cy - 40, cx + 58, cy + 40], outline=RED, width=3)
        d.ellipse([cx + 44, cy - 44, cx + 56, cy - 32], fill=RED)
    else:  # globe fallback
        d.ellipse([cx - 34, cy - 34, cx + 34, cy + 34], fill=fg)
        d.ellipse([cx - 34, cy - 34, cx + 34, cy + 34], outline=white, width=3)
        d.line([cx - 34, cy, cx + 34, cy], fill=white, width=3)
        d.ellipse([cx - 14, cy - 34, cx + 14, cy + 34], outline=white, width=3)


def badge(d, x, y, text_s, fnt, fill):
    w = fnt.getlength(text_s) + 14
    d.rounded_rectangle([x, y, x + w, y + 20], radius=10, fill=fill)
    d.text((x + 7, y + 4), text_s, font=fnt, fill=(255, 255, 255))
    return w


def tag_chip(d, x, y, tag_s, fnt):
    col = {"OFFICIAL": (21, 101, 192), "REPORTED": (90, 90, 90),
           "CONFIRMED": (46, 125, 50), "CLAIM": (230, 110, 0)}[tag_s]
    w = fnt.getlength(tag_s) + 10
    d.rounded_rectangle([x, y, x + w, y + 15], radius=7, outline=col, width=2)
    d.text((x + 5, y + 2), tag_s, font=fnt, fill=col)
    return w


# ---------------------------------------------------------------- layout
def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- top rule + kicker row
    d.rectangle([0, 0, W, 6], fill=RED)
    text(d, (10, 12), "THE WORLD IN ONE DAY", SANS_B(14), RED)
    meta = "36 DATED STORIES  ·  8 REGIONS  ·  7 FIELDS  ·  ALL FROM FRI 27 NOV 2026"
    text(d, (W - 10, 14), meta, SANS_B(11), GREY, anchor="ra")

    # ---- masthead: the DATE is the headline
    text(d, (W // 2, 30), "Friday 27 November 2026", SERIF_B(42), INK, anchor="ma")
    text(d, (W // 2, 78), "W O R L D   F R O N T P A G E", SANS_B(10), GREY, anchor="ma")
    d.line([10, 96, W - 10, 96], fill=RED, width=3)

    # ---- red ticker: top 3 headlines
    d.rectangle([10, 102, W - 10, 128], fill=RED)
    tick = "TOP 3   NZ HUNG PARLIAMENT 65-65    •    EU: NO 1.58tn BUDGET DEAL    •    US STORM HITS 6,000+ FLIGHTS"
    text(d, (W // 2, 108), tick, SANS_B(13), (255, 255, 255), anchor="ma")

    # ---- numbers strip: 6 boxes
    y0, y1, gap = 134, 180, 8
    bw = (W - 20 - 5 * gap) // 6
    for i, (num, lab) in enumerate(NUMBERS):
        x0 = 10 + i * (bw + gap)
        d.rectangle([x0, y0, x0 + bw, y1], outline=RULE, width=2, fill=LIGHT)
        d.rectangle([x0, y0, x0 + bw, y0 + 4], fill=RED)
        text(d, (x0 + bw // 2, y0 + 9), num, SANS_B(20), INK, anchor="ma")
        text(d, (x0 + bw // 2, y0 + 32), lab, SANS_B(8), GREY, anchor="ma")

    # ---- UTC timeline strip
    y0 = 186
    text(d, (10, y0), "FRIDAY IN UTC", SANS_B(11), RED)
    d.line([118, y0 + 6, W - 10, y0 + 6], fill=RULE, width=2)
    tw = (W - 20) // 7
    for i, (t, ev) in enumerate(TIMELINE):
        x0 = 10 + i * tw
        text(d, (x0 + 2, y0 + 16), t, SANS_B(12), RED)
        for j, ln in enumerate(wrap(ev, SANS(9), tw - 8)):
            text(d, (x0 + 2, y0 + 32 + j * 11), ln, SANS(9), INK)
        if i:
            d.line([x0, y0 + 16, x0, y0 + 56], fill=RULE, width=1)

    # ---- region bar
    y0 = 244
    text(d, (10, y0), "REGIONS", SANS_B(11), INK)
    counts = {}
    for s in HEROES + FEATURES:
        counts[s["region"]] = counts.get(s["region"], 0) + 1
    for n, r, t, tg in BRIEFS:
        counts[r] = counts.get(r, 0) + 1
    order = ["Europe", "North America", "Middle East", "East Asia",
             "Africa", "Oceania", "SE Asia", "South America"]
    x = 84
    for r in order:
        c = REGION[r]
        d.ellipse([x, y0 + 2, x + 11, y0 + 13], fill=c)
        lab = f"{r.upper()} {counts[r]}"
        text(d, (x + 15, y0 + 1), lab, SANS_B(10), INK)
        x += SANS_B(10).getlength(lab) + 26

    # ---- 3 hero leads
    y0, y1, gap = 268, 452, 10
    hw = (W - 20 - 2 * gap) // 3
    for i, s in enumerate(HEROES):
        x0 = 10 + i * (hw + gap)
        c = REGION[s["region"]]
        d.rectangle([x0, y0, x0 + hw, y1], outline=c, width=2)
        illu(d, (x0 + 2, y0 + 2, x0 + hw - 2, y0 + 102), s["kind"], c)
        badge(d, x0 + 10, y0 + 88, s["badge"], SANS_B(11), c)
        numf = SANS_B(13)
        d.ellipse([x0 + hw - 34, y0 + 86, x0 + hw - 10, y0 + 110], fill=RED)
        text(d, (x0 + hw - 22, y0 + 90), str(s["n"]), numf, (255, 255, 255), anchor="ma")
        yy = y0 + 116
        for ln in wrap(s["head"], SERIF_B(15), hw - 16):
            text(d, (x0 + 8, yy), ln, SERIF_B(15), INK)
            yy += 18
        for ln in wrap(s["sub"], SANS(10), hw - 16):
            text(d, (x0 + 8, yy), ln, SANS(10), GREY)
            yy += 12
        tag_chip(d, x0 + 8, y1 - 22, s["tag"], SANS_B(8))
        text(d, (x0 + hw - 8, y1 - 20), s["region"].upper(), SANS_B(8), GREY, anchor="ra")

    # ---- 10 features: 5 x 2 grid
    y0 = 460
    fh, fgap = 96, 6
    fw = (W - 20 - 4 * 8) // 5
    for i, s in enumerate(FEATURES):
        r, col = divmod(i, 5)
        x0 = 10 + col * (fw + 8)
        yy0 = y0 + r * (fh + fgap)
        c = REGION[s["region"]]
        d.rectangle([x0, yy0, x0 + fw, yy0 + fh], outline=RULE, width=1, fill=(255, 255, 255))
        d.rectangle([x0, yy0, x0 + fw, yy0 + 3], fill=c)
        illu(d, (x0 + 1, yy0 + 4, x0 + fw - 1, yy0 + 50), s["kind"], c)
        badge(d, x0 + 5, yy0 + 40, s["badge"], SANS_B(8), c)
        hy = yy0 + 54
        for ln in wrap(s["head"], SANS_B(9), fw - 10):
            text(d, (x0 + 5, hy), ln, SANS_B(9), INK)
            hy += 11
        tag_chip(d, x0 + 5, yy0 + fh - 16, s["tag"], SANS_B(7))
        text(d, (x0 + fw - 5, yy0 + fh - 14), str(s["n"]), SANS_B(9), RED, anchor="ra")

    # ---- dotted world map + legend
    y0, y1 = 668, 788
    d.rectangle([10, y0, W - 10, y1], outline=RULE, width=1, fill=(250, 250, 248))
    text(d, (18, y0 + 6), "WHERE IT HAPPENED", SANS_B(11), INK)
    mx0, my0, mx1, my1 = 18, y0 + 24, 640, y1 - 6
    # land dots
    cell_w = (mx1 - mx0) / 64.0
    cell_h = (my1 - my0) / 26.0
    for row, spans in LAND.items():
        for c1, c2 in spans:
            for cc in range(c1, c2 + 1):
                px = mx0 + (cc + 0.5) * cell_w
                py = my0 + (row + 0.5) * cell_h
                d.ellipse([px - 2, py - 2, px + 2, py + 2], fill=(120, 130, 140))
    # pins
    def proj(lon, lat):
        px = mx0 + (lon + 170) / 360.0 * (mx1 - mx0)
        py = my0 + (78 - lat) / 136.0 * (my1 - my0)
        return px, py
    for n, lon, lat in PINS:
        px, py = proj(lon, lat)
        d.ellipse([px - 9, py - 9, px + 9, py + 9], fill=RED, outline=(255, 255, 255), width=2)
        fnt = SANS_B(9)
        twd = fnt.getlength(str(n))
        text(d, (px - twd / 2, py - 6), str(n), fnt, (255, 255, 255))
    # legend: pin list, two columns
    lx = 660
    text(d, (lx, y0 + 6), "PINS", SANS_B(11), RED)
    pin_names = {
        1: "NZ hung parliament", 2: "EU budget fails", 3: "US storm",
        4: "Tokyo inflation", 6: "Poland-Palantir", 8: "Brazil finance chief",
        12: "FedEx Miami", 13: "Pongkor miners", 14: "Zelensky warning",
        23: "Guinea-Bissau vote", 27: "Iraq life sentences", 33: "Kim nuclear vow",
    }
    for i, (n, lon, lat) in enumerate(PINS):
        col, row = divmod(i, 6)
        lx2 = lx + col * 178
        ly = y0 + 26 + row * 15
        d.ellipse([lx2, ly + 1, lx2 + 11, ly + 12], fill=RED)
        text(d, (lx2 + 5, ly + 1), str(n), SANS_B(8), (255, 255, 255), anchor="ma")
        text(d, (lx2 + 15, ly + 1), pin_names[n], SANS(9), INK)

    # ---- briefs 14-36, three columns
    y0 = 796
    text(d, (10, y0), "THE REST OF THE DAY  —  BRIEFS 14-36", SANS_B(11), INK)
    d.line([268, y0 + 6, W - 10, y0 + 6], fill=RULE, width=2)
    cols = [BRIEFS[i:i + 8] for i in (0, 8, 16)]
    bf = SANS(9)
    for ci, col in enumerate(cols):
        x0 = 10 + ci * 340
        for ri, (n, region, txt, tag) in enumerate(col):
            yy = y0 + 18 + ri * 18
            c = REGION[region]
            d.rectangle([x0, yy, x0 + 16, yy + 14], fill=c)
            text(d, (x0 + 8, yy + 1), str(n), SANS_B(8), (255, 255, 255), anchor="ma")
            tag_s = "  [" + tag + "]"
            ttxt = txt
            while bf.getlength(ttxt + tag_s) > 316 and len(ttxt) > 10:
                ttxt = ttxt[:-1]
            text(d, (x0 + 20, yy + 1), ttxt + tag_s, bf, INK)

    # ---- DATE CHECK box
    y0, y1 = 948, 994
    d.rectangle([10, y0, W - 10, y1], outline=DARKRED, width=2, fill=(255, 240, 242))
    text(d, (18, y0 + 3), "DATE CHECK - NOT 27 NOV, SO NOT IN THE LEDGER", SANS_B(10), DARKRED)
    for i, item in enumerate(DATECHECK):
        col, row = divmod(i, 2)
        x0 = 18 + col * 248
        yy = y0 + 20 + row * 12
        text(d, (x0, yy), "x  " + item, SANS(8), (120, 20, 30))

    # ---- footer: HOW SURE legend
    fy = 1000
    text(d, (10, fy), "HOW SURE:  OFFICIAL = stated by an authority  ·  REPORTED = reported by a news outlet  ·  CONFIRMED = confirmed twice  ·  CLAIM = one side's claim, unverified",
         SANS(8), GREY)
    text(d, (10, fy + 12), "WORLD FRONTPAGE  ·  Every story first reported on Friday 27 November 2026  ·  Sources and dates in VERIFICATION.md",
         SANS_B(8), GREY)

    img.save(OUT, optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    build()

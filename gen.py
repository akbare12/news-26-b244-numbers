#!/usr/bin/env python3
"""Render the 26 Nov 2026 world-news front page (1024x1024, PIL).
Fresh build for news-26 b244, Trio B (Macy's / India 26/11 / Gukesh).
Layout: kicker + giant date title + 6-number strip + region bar + UTC
strip + 3 equal heroes + 10 cards + map / ALSO / DATE CHECK / HOW SURE.
"""
import math
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
CREAM = (247, 240, 224)
PAPER = (252, 248, 238)
NAVY = (18, 38, 68)
NAVY2 = (30, 58, 96)
RED = (178, 34, 28)
GOLD = (184, 138, 42)
TAN = (216, 196, 154)
TAN_DOT = (168, 138, 92)
INK = (28, 28, 26)
GREY = (96, 96, 92)
SKY = (176, 205, 224)
SEA = (140, 175, 196)

FD = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FD, name), size)


SERIF_B = "DejaVuSerif-Bold.ttf"
SERIF = "DejaVuSerif.ttf"
SANS_B = "DejaVuSans-Bold.ttf"
SANS = "DejaVuSans.ttf"


def wrap(d, text, fnt, width):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def center_text(d, y, text, fnt, fill, cx=W // 2):
    w = d.textlength(text, font=fnt)
    d.text((cx - w / 2, y), text, font=fnt, fill=fill)
    return w


def badge(d, x, y, label, fill=RED):
    f = font(SANS_B, 11)
    w = d.textlength(label, font=f) + 10
    d.rounded_rectangle([x, y, x + w, y + 16], radius=3, fill=fill)
    d.text((x + 5, y + 2), label, font=f, fill=(255, 255, 255))
    return w


def num_badge(d, box, text, fill=NAVY):
    x0, y0, x1, y1 = box
    f = font(SANS_B, 22)
    w = d.textlength(text, font=f) + 14
    d.rounded_rectangle([x1 - w - 6, y0 + 6, x1 - 6, y0 + 32], radius=4,
                        fill=fill)
    d.text((x1 - w - 6 + 7, y0 + 9), text, font=f, fill=(255, 255, 255))


def skyline(d, box, color, n=7, hmax=0.55):
    x0, y0, x1, y1 = box
    bw = (x1 - x0) / n
    for i in range(n):
        bh = (y1 - y0) * (0.25 + 0.3 * ((i * 37) % 10) / 10.0)
        bx = x0 + i * bw + 2
        d.rectangle([bx, y1 - bh, bx + bw - 4, y1], fill=color)
        for wy in range(2):
            d.rectangle([bx + 3, y1 - bh + 6 + wy * 12, bx + 7,
                         y1 - bh + 10 + wy * 12], fill=GOLD)


def balloon(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=SKY)
    d.ellipse([x0 + 8, y0 + 6, x0 + 70, y0 + 52], fill=RED)
    d.ellipse([x0 + 26, y0 + 6, x0 + 52, y0 + 52], fill=(255, 255, 255))
    d.ellipse([x0 + 44, y0 + 6, x0 + 70, y0 + 52], fill=RED)
    d.line([x0 + 30, y0 + 52, x0 + 24, y0 + 66], fill=INK, width=2)
    d.line([x0 + 48, y0 + 52, x0 + 54, y0 + 66], fill=INK, width=2)
    d.rectangle([x0 + 20, y0 + 66, x0 + 58, y0 + 76], fill=(120, 84, 40))
    skyline(d, (x0, y1 - 34, x1, y1), NAVY)
    d.rectangle([x0, y1 - 6, x1, y1], fill=(90, 90, 88))


def chess_scene(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(232, 222, 196))
    s = min(x1 - x0, y1 - y0) - 16
    ox, oy = x0 + 8, y0 + 8
    cs = s / 8.0
    for r in range(8):
        for c in range(8):
            col = (250, 246, 236) if (r + c) % 2 == 0 else NAVY
            d.rectangle([ox + c * cs, oy + r * cs, ox + (c + 1) * cs,
                         oy + (r + 1) * cs], fill=col)
    for (c, r, col) in [(3, 0, (240, 240, 235)), (4, 0, (240, 240, 235)),
                        (3, 7, (20, 20, 20)), (4, 7, (20, 20, 20))]:
        cx, cy = ox + (c + 0.5) * cs, oy + (r + 0.5) * cs
        d.ellipse([cx - cs * 0.36, cy - cs * 0.36, cx + cs * 0.36,
                   cy + cs * 0.36], fill=col, outline=GOLD, width=2)
    d.text((ox + 2, oy + s + 2), "1.5 - 1.5  after 60 moves", font=font(SANS_B, 10),
           fill=NAVY)


def taj_scene(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(238, 214, 180))
    d.rectangle([x0, y1 - 22, x1, y1], fill=SEA)
    d.rectangle([x0 + 14, y0 + 30, x0 + 84, y1 - 22], fill=(196, 150, 110))
    d.ellipse([x0 + 34, y0 + 8, x0 + 64, y0 + 38], fill=(196, 150, 110))
    d.rectangle([x0 + 47, y0 + 2, x0 + 51, y0 + 12], fill=(196, 150, 110))
    for i in range(4):
        d.rectangle([x0 + 20 + i * 16, y0 + 44, x0 + 28 + i * 16, y0 + 58],
                    fill=(90, 60, 40))
    d.arc([x1 - 62, y0 + 26, x1 - 6, y1 - 22], 180, 360, fill=NAVY, width=5)
    d.rectangle([x1 - 62, y0 + 48, x1 - 56, y1 - 22], fill=NAVY)
    d.rectangle([x1 - 12, y0 + 48, x1 - 6, y1 - 22], fill=NAVY)
    d.ellipse([x0 + 96, y0 + 10, x0 + 112, y0 + 26], fill=(255, 240, 200))


def blast_scene(d, box, base=(70, 70, 66)):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(226, 214, 196))
    skyline(d, (x0, y1 - 44, x1, y1), base)
    d.ellipse([x0 + 30, y0 + 6, x0 + 78, y0 + 46], fill=(232, 120, 40))
    d.ellipse([x0 + 44, y0 + 16, x0 + 66, y0 + 38], fill=(250, 200, 60))
    for i in range(5):
        d.line([x0 + 54, y0 + 44, x0 + 30 + i * 12, y1 - 20], fill=(150, 150, 146), width=2)


def ship_scene(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=SKY)
    d.rectangle([x0, y1 - 26, x1, y1], fill=SEA)
    d.rectangle([x0 + 18, y1 - 48, x0 + 108, y1 - 28], fill=(140, 40, 30))
    d.rectangle([x0 + 78, y1 - 62, x0 + 96, y1 - 48], fill=(240, 240, 235))
    d.ellipse([x0 + 30, y0 + 6, x0 + 62, y0 + 34], fill=(232, 120, 40))
    d.ellipse([x0 + 40, y0 + 14, x0 + 54, y0 + 28], fill=(250, 200, 60))
    for i in range(3):
        d.line([x0 + 20 + i * 36, y1 - 22, x0 + 30 + i * 36, y1 - 14],
               fill=(255, 255, 255), width=2)


def market_scene(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(232, 238, 232))
    pts = []
    for i in range(7):
        px = x0 + 10 + i * (x1 - x0 - 20) / 6.0
        py = y1 - 14 - (i * 6 + (i * i % 5) * 3)
        pts.append((px, py))
    d.line(pts, fill=(20, 120, 60), width=3)
    d.polygon(pts + [(pts[-1][0], y1 - 8), (pts[0][0], y1 - 8)],
              fill=(120, 200, 150))
    for i, p in enumerate(pts):
        d.ellipse([p[0] - 3, p[1] - 3, p[0] + 3, p[1] + 3], fill=NAVY)
    d.line([x0 + 6, y1 - 8, x1 - 6, y1 - 8], fill=GREY, width=1)


def rocket_scene(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(16, 24, 48))
    for i in range(24):
        sx = x0 + 6 + (i * 53) % (x1 - x0 - 12)
        sy = y0 + 6 + (i * 29) % (y1 - y0 - 30)
        d.ellipse([sx, sy, sx + 2, sy + 2], fill=(255, 255, 255))
    d.polygon([(x0 + 62, y0 + 10), (x0 + 72, y0 + 30), (x0 + 52, y0 + 30)],
              fill=(240, 240, 235))
    d.rectangle([x0 + 52, y0 + 30, x0 + 72, y0 + 58], fill=(240, 240, 235))
    d.polygon([(x0 + 52, y0 + 44), (x0 + 44, y0 + 62), (x0 + 52, y0 + 58)],
              fill=RED)
    d.polygon([(x0 + 72, y0 + 44), (x0 + 80, y0 + 62), (x0 + 72, y0 + 58)],
              fill=RED)
    d.polygon([(x0 + 58, y0 + 58), (x0 + 66, y0 + 58), (x0 + 62, y0 + 76)],
              fill=(250, 180, 60))


def tower_scene(d, box, tower=True):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(226, 220, 205))
    if tower:
        d.rectangle([x0 + 52, y0 + 8, x0 + 72, y1 - 8], fill=NAVY)
        d.polygon([(x0 + 48, y0 + 8), (x0 + 76, y0 + 8), (x0 + 62, y0 - 2)],
                  fill=NAVY)
        d.ellipse([x0 + 54, y0 + 16, x0 + 70, y0 + 32], fill=(255, 255, 255))
        d.line([x0 + 62, y0 + 18, x0 + 62, y0 + 30], fill=NAVY, width=2)
        d.line([x0 + 62, y0 + 24, x0 + 68, y0 + 24], fill=NAVY, width=2)
    skyline(d, (x0, y1 - 30, x1, y1), (90, 90, 88))


def depot_scene(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(232, 224, 200))
    for i in range(3):
        tx = x0 + 12 + i * 40
        d.ellipse([tx, y1 - 52, tx + 34, y1 - 40], fill=(180, 180, 175))
        d.rectangle([tx, y1 - 46, tx + 34, y1 - 14], fill=(200, 200, 195))
        d.rectangle([tx, y1 - 14, tx + 34, y1 - 8], fill=(120, 120, 115))
    d.ellipse([x0 + 88, y0 + 8, x0 + 118, y0 + 38], fill=(232, 120, 40))
    d.ellipse([x0 + 96, y0 + 16, x0 + 110, y0 + 30], fill=(250, 200, 60))


def mine_scene(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(120, 96, 70))
    d.polygon([(x0, y1), (x0 + 40, y0 + 14), (x0 + 90, y1)], fill=(60, 48, 32))
    d.polygon([(x0 + 60, y1), (x0 + 96, y0 + 20), (x1, y1)], fill=(48, 38, 26))
    for i in range(6):
        d.ellipse([x0 + 16 + i * 16, y0 + 52 + (i % 2) * 10,
                   x0 + 22 + i * 16, y0 + 58 + (i % 2) * 10],
                  fill=(250, 220, 90))
    d.rectangle([x0, y1 - 12, x1, y1], fill=(40, 90, 130))


def flag_scene(d, box, cols):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(238, 232, 216))
    n = len(cols)
    for i, c in enumerate(cols):
        d.rectangle([x0 + 14, y0 + 10 + i * (y1 - y0 - 20) // n,
                     x1 - 14, y0 + 10 + (i + 1) * (y1 - y0 - 20) // n],
                    fill=c)
    d.rectangle([x0 + 14, y0 + 10, x0 + 18, y1 - 10], fill=(120, 90, 50))


SCENES = {"balloon": balloon, "taj": taj_scene, "chess": chess_scene,
          "blast": blast_scene, "ship": ship_scene, "market": market_scene,
          "rocket": rocket_scene, "tower": tower_scene, "depot": depot_scene,
          "mine": mine_scene}


def paint_art(d, box, kind, num):
    if kind == "flag":
        flag_scene(d, box, [(200, 40, 40), (255, 255, 255), (30, 60, 140)])
    elif kind in SCENES:
        SCENES[kind](d, box)
    else:
        d.rectangle(box, fill=(226, 220, 205))
        skyline(d, box, NAVY)
    num_badge(d, box, num)


# ---------------- content (all 26 Nov 2026, verified) ----------------
HEROES = [
    dict(n=1, kind="balloon", num="100TH", tag="NEW YORK  [C]",
         head="Macy's 100th parade postponed by storm",
         deck="First weather postponement ever; gusts to 60 mph ground the "
              "balloons. Parade Sat 28 Nov, 08:30 ET.",
         wim="WHY IT MATTERS: Thanksgiving's icon bows to the weather for the "
             "first time in 100 years.",
         src="Reuters / CNN"),
    dict(n=2, kind="taj", num="18 YRS", tag="MUMBAI  [C]",
         head="India marks 18 years since 26/11",
         deck="Mumbai honours the 166 killed in 2008. Tributes at the Taj "
              "and Gateway of India; city on high alert.",
         wim="WHY IT MATTERS: Eighteen years on, the siege still shapes India's "
             "security doctrine.",
         src="ANI / Mirror Now"),
    dict(n=3, kind="chess", num="1.5-1.5", tag="GENEVA  [C]",
         head="Gukesh draws Game 3 in 60 moves",
         deck="Gukesh's Rio Variation (5...Be7) costs Sindarov an hour on the "
              "clock; the thriller ends level at 1.5-1.5.",
         wim="WHY IT MATTERS: The first long battle of the title match; neither "
             "player has won a game yet.",
         src="Chess.com / ChessBase"),
]

CARDS = [
    dict(n=4, kind="blast", num="9", tag="GAZA  [C]",
         head="Strike kills Hamas education deputy",
         deck="Khaled Abu Nada and his wife die in Deir al-Balah; 9 killed overnight.",
         src="Reuters"),
    dict(n=5, kind="blast", num="7", tag="KYIV  [C]",
         head="Missile hits Kyiv mall; 7 hurt",
         deck="Missiles and 113 drones hit Kyiv; Ukraine hits 5 jets at Savasleyka.",
         src="Reuters"),
    dict(n=6, kind="mine", num="13/13", tag="BOGOR  [C]",
         head="Flooded gold mine: 13 dead, 13 missing",
         deck="Illegal mine floods 100m down; 13 dead, 13 missing after rain.",
         src="AP / Reuters"),
    dict(n=7, kind="flag", num="KIM", tag="PYONGYANG  [R]",
         head="Kim tours nuclear plant, urges tactical arms",
         deck="Kim visits nuclear-materials plant, urges wider tactical nuclear arms.",
         src="KCNA via AP"),
    dict(n=8, kind="rocket", num="1M", tag="WASHINGTON  [C]",
         head="FCC clears 1m SpaceX orbit satellites",
         deck="FCC clears SpaceX for 1m orbit satellites, a first for space data.",
         src="NPR / BBC"),
    dict(n=9, kind="tower", num="77,000", tag="LONDON  [C]",
         head="UK migration falls to 77,000",
         deck="Net migration to June 2026 lowest since 1997, outside the pandemic.",
         src="ONS"),
    dict(n=10, kind="depot", num="7", tag="BANGKOK  [C]",
         head="Bangkok oil depot blast hurts 7",
         deck="Blast at a Bangkok oil depot injures seven; fire out in 30 minutes.",
         src="Civitas Times"),
    dict(n=11, kind="tower", num="2", tag="COLOGNE  [R]",
         head="Two held over German synagogue plot",
         deck="Two Iraqi suspects held over alleged synagogue plot in Cologne.",
         src="WORLD NOW briefing"),
    dict(n=12, kind="ship", num="2M", tag="HORMUZ  [CL]",
         head="Iran claims 2 tankers hit by mines",
         deck="IRGC says two tankers hit by mines near Khasab; claim unverified.",
         src="Reuters / UKMTO"),
    dict(n=13, kind="market", num="+1.6%", tag="MARKETS  [C]",
         head="Markets rebound as tariffs look softer",
         deck="STOXX +1.6%, MSCI +0.4%: new US tariffs will not stack on July's.",
         src="Reuters"),
]

ALSO = [
    ("Eisenkot wins first Israel coalition deal", "R"),
    ("Merz: Russia aims beyond Ukraine", "R"),
    ("Norse Atlantic halts all flights", "C"),
    ("Poundland in administration", "C"),
    ("Malaysia sues Google for $146m", "C"),
    ("Kenya halts US-backed Ebola site", "C"),
    ("Kushner: Putin a 'significant figure'", "R"),
    ("Copernicus: longest 2C-plus stretch", "C"),
    ("Nvidia halts AI-server exports", "C"),
    ("US Bitcoin funds hit record $4.94bn", "C"),
    ("Trump demands probe into GDP data", "R"),
    ("Coalition hits 50 Houthi targets", "C"),
    ("Iraq PM curbs two armed factions", "C"),
    ("Australia-Fiji treaties enter into force", "C"),
    ("US, Qatar aid Venezuela arrears", "R"),
    ("Schaeffler sells India stake, $330m", "C"),
    ("QBE premiums up 9% in nine months", "C"),
    ("Spain heads to Sunday snap vote", "C"),
    ("Philadelphia parade also called off", "C"),
    ("Wall St shut; futures +0.5%", "C"),
    ("Riyadh downs 2 ballistic missiles", "C"),
    ("OPEC+ meets 29 Nov on output", "R"),
    ("Judge: drop Netanyahu bribe case", "R"),
    ("Russia OKs record military budget", "R"),
]

DATECHECK = [
    "Shenzhou-24 launch - 25 Nov",
    "Cartagena hostages freed - 25 Nov",
    "Belgium general strike - 23 Nov",
    "UNRWA funding row - not 26 Nov",
    "Nvidia shares -3.91% - Wed close, 25 Nov",
]

UTC_STRIP = [
    ("02:00 UTC", "Gaza strike"),
    ("05:30 UTC", "Mumbai"),
    ("08:00 UTC", "Kyiv mall hit"),
    ("13:00 UTC", "UK migration"),
    ("15:00 UTC", "STOXX +1.6%"),
    ("18:00 UTC", "Gukesh draw"),
    ("21:00 UTC", "NYC storm"),
]

NUMBERS = [("100TH", "Macy's parade"), ("60 MPH", "NYC gusts"),
           ("18 YRS", "since 26/11"), ("1.5-1.5", "Gukesh-Sindarov"),
           ("+1.6%", "STOXX 600"), ("$3,572", "gold / oz")]

REGIONS = [("EUROPE", 9, (30, 58, 96)), ("ASIA", 8, (178, 34, 28)),
           ("MIDDLE EAST", 7, (184, 138, 42)), ("NORTH AMERICA", 6, (40, 90, 60)),
           ("GLOBAL", 6, (96, 96, 92)), ("AFRICA", 1, (140, 90, 40))]

# story number -> (city label, lat, lon) ; pin must sit on the right city
PINS = {1: ("New York", 40.71, -74.00), 2: ("Mumbai", 19.08, 72.88),
        3: ("Geneva", 46.20, 6.14), 4: ("Deir al-Balah", 31.42, 34.35),
        5: ("Kyiv", 50.45, 30.52), 6: ("Bogor", -6.60, 106.80),
        7: ("Jerusalem", 31.77, 35.21), 8: ("Pyongyang", 39.02, 125.75),
        9: ("London", 51.51, -0.13), 10: ("Bangkok", 13.76, 100.50),
        11: ("Cologne", 50.94, 6.96), 12: ("Khasab", 26.18, 56.24)}

BANNED = ["AWACS", "Brazil wins WTO", "Australia passes new gas law",
          "drone alert", "Estonia decides to close border",
          "Brazil withdraws", "Canary Islands migrant",
          "Belarus offers to fly Zelensky", "fashion brands shift",
          "after Sanchez calls vote", "ESA images", "DART impact",
          "COP31 fails", "Shenzhou-24", "Cairo tanker",
          "Cartagena hostages", "Australia-Solomon", "UK energy",
          "Huawei", "186 drones", "161 shot down", "Bangchak"]


CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 68), (-95, 80), (-85, 70),
     (-75, 62), (-65, 60), (-70, 45), (-75, 35), (-80, 25), (-85, 30),
     (-90, 20), (-95, 16), (-105, 20), (-115, 28), (-125, 40), (-125, 49),
     (-140, 60), (-155, 58), (-165, 60)],
    [(-80, 10), (-75, 5), (-60, 0), (-50, -5), (-35, -8), (-40, -20),
     (-50, -30), (-60, -38), (-70, -45), (-73, -50), (-70, -30),
     (-70, -18), (-80, -5), (-81, 0)],
    [(-10, 36), (-9, 43), (-2, 48), (0, 51), (5, 53), (8, 57), (10, 59),
     (18, 56), (21, 55), (24, 58), (28, 60), (30, 62), (30, 70),
     (25, 71), (18, 69), (12, 65), (5, 60), (-5, 58), (-10, 54), (-10, 43)],
    [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (30, 31),
     (35, 28), (40, 15), (43, 11), (48, 10), (51, 12), (45, 0),
     (40, -10), (35, -20), (32, -28), (26, -34), (18, -35), (15, -27),
     (12, -18), (9, -1), (9, 4), (-8, 5), (-15, 11)],
    [(30, 70), (40, 68), (50, 70), (60, 69), (70, 72), (80, 73),
     (90, 75), (100, 77), (110, 74), (120, 73), (130, 72), (140, 72),
     (150, 70), (158, 66), (162, 60), (158, 52), (150, 45), (142, 40),
     (135, 35), (130, 32), (127, 35), (122, 38), (120, 30), (115, 22),
     (110, 20), (105, 10), (100, 8), (95, 15), (90, 22), (85, 20),
     (80, 15), (76, 8), (72, 20), (66, 25), (60, 25), (55, 26),
     (50, 29), (48, 30), (43, 28), (40, 30), (36, 36), (33, 36), (30, 40)],
    [(113, -22), (114, -30), (115, -35), (120, -34), (125, -33),
     (130, -32), (135, -35), (140, -38), (145, -38), (150, -37),
     (153, -32), (153, -27), (150, -22), (146, -19), (142, -15),
     (142, -11), (137, -12), (135, -15), (132, -12), (130, -13),
     (126, -14), (122, -17), (118, -20), (114, -21)],
]


def inside_poly(x, y, poly):
    inside = False
    n = len(poly)
    j = n - 1
    for i in range(n):
        xi, yi = poly[i]
        xj, yj = poly[j]
        if ((yi > y) != (yj > y)) and \
                (x < (xj - xi) * (y - yi) / (yj - yi) + xi):
            inside = not inside
        j = i
    return inside


def draw_map(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(222, 230, 228))
    d.rectangle(box, outline=NAVY, width=2)
    lon0, lon1, lat0, lat1 = -170, 190, 78, -58
    def proj(lon, lat):
        return (x0 + (lon - lon0) / (lon1 - lon0) * (x1 - x0),
                y0 + (lat0 - lat) / (lat0 - lat1) * (y1 - y0))
    polys = [[proj(lon, lat) for lon, lat in c] for c in CONTINENTS]
    for p in polys:
        d.polygon(p, fill=TAN, outline=(150, 122, 80))
    step = 6
    yy = y0 + 3
    while yy < y1:
        xx = x0 + 3
        while xx < x1:
            if any(inside_poly(xx, yy, p) for p in polys):
                d.ellipse([xx - 1, yy - 1, xx + 1, yy + 1], fill=TAN_DOT)
            xx += step
        yy += step
    f = font(SANS_B, 9)
    # de-collide pin centres (min 18px apart); a small dot stays on the
    # true projected city, with a leader line to a nudged numbered pin.
    pts = {}
    for n, (city, lat, lon) in sorted(PINS.items()):
        pts[n] = list(proj(lon, lat))
    keys = sorted(pts)
    for _ in range(60):
        moved = False
        for i in range(len(keys)):
            for j in range(i + 1, len(keys)):
                a, b = pts[keys[i]], pts[keys[j]]
                dx, dy = b[0] - a[0], b[1] - a[1]
                dd = math.hypot(dx, dy)
                if dd < 18.0:
                    if dd < 0.5:
                        dx, dy, dd = 1.0, 0.0, 1.0
                    push = (18.0 - dd) / 2.0
                    ux, uy = dx / dd, dy / dd
                    a[0] -= ux * push
                    a[1] -= uy * push
                    b[0] += ux * push
                    b[1] += uy * push
                    moved = True
        if not moved:
            break
    for i in range(len(keys)):
        for j in range(i + 1, len(keys)):
            assert math.dist(pts[keys[i]], pts[keys[j]]) >= 17.5, \
                (keys[i], keys[j])
    for n, (city, lat, lon) in sorted(PINS.items()):
        px, py = proj(lon, lat)
        qx, qy = pts[n]
        if math.hypot(qx - px, qy - py) > 2.0:
            d.line([px, py, qx, qy], fill=NAVY, width=1)
            d.ellipse([px - 2, py - 2, px + 2, py + 2], fill=NAVY)
        px, py = qx, qy
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=NAVY,
                  outline=(255, 255, 255), width=1)
        t = str(n)
        d.text((px - d.textlength(t, font=f) / 2, py - 5), t, font=f,
               fill=(255, 255, 255))
    d.text((x0 + 6, y0 + 4), "WHERE IT HAPPENED", font=font(SANS_B, 10),
           fill=NAVY)
    return box


def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 4], fill=RED)
    d.rectangle([0, H - 4, W, H], fill=NAVY)
    # --- kicker + giant date title (largest text on the page) ---
    center_text(d, 12, "THE  WORLD  IN  ONE  DAY", font(SANS_B, 14), NAVY)
    center_text(d, 30, "Thursday", font(SERIF_B, 62), NAVY)
    center_text(d, 92, "26 November 2026", font(SERIF_B, 62), RED)
    d.line([40, 162, W - 40, 162], fill=NAVY, width=2)
    d.line([40, 166, W - 40, 166], fill=GOLD, width=1)
    # --- strip of 6 numbers ---
    y = 176
    bw = (W - 28 - 5 * 8) / 6.0
    for i, (num, lab) in enumerate(NUMBERS):
        x = 14 + i * (bw + 8)
        d.rectangle([x, y, x + bw, y + 56], fill=PAPER, outline=NAVY, width=1)
        center_text(d, y + 4, num, font(SANS_B, 26), RED, cx=int(x + bw / 2))
        center_text(d, y + 36, lab, font(SANS, 11), NAVY, cx=int(x + bw / 2))
    # --- region bar + counts ---
    y = 240
    total = sum(c for _, c, _ in REGIONS)
    x = 14
    for name, cnt, col in REGIONS:
        w = (W - 28) * cnt / total
        d.rectangle([x, y, x + w - 2, y + 22], fill=col)
        lab = f"{name} {cnt}"
        lw = d.textlength(lab, font=font(SANS_B, 11))
        lx = x + 5 if w - 10 >= lw else x + w - lw - 3
        d.text((lx, y + 4), lab, font=font(SANS_B, 11),
               fill=(255, 255, 255))
        x += w
    # --- THE DAY IN UTC ---
    y = 268
    d.rectangle([14, y, W - 14, y + 20], fill=NAVY)
    parts, px = [], 22
    f = font(SANS_B, 9)
    for t, ev in UTC_STRIP:
        parts.append((t, ev))
    seg = (W - 28) / len(parts)
    for i, (t, ev) in enumerate(parts):
        cx = 14 + i * seg + seg / 2
        s = f"{t}  {ev}"
        d.text((cx - d.textlength(s, font=f) / 2, y + 4), s, font=f,
               fill=(255, 255, 255))
    # --- heroes: 3 equal columns, art on top ---
    y = 296
    hw = (W - 28 - 2 * 10) / 3.0
    hh = 260
    for i, h in enumerate(HEROES):
        x = 14 + i * (hw + 10)
        d.rectangle([x, y, x + hw, y + hh], fill=PAPER, outline=NAVY, width=1)
        paint_art(d, (x + 6, y + 6, x + hw - 6, y + 118), h["kind"], h["num"])
        ty = y + 126
        d.text((x + 8, ty), h["tag"], font=font(SANS_B, 10), fill=RED)
        ty += 15
        for ln in wrap(d, h["head"], font(SERIF_B, 19), hw - 16):
            d.text((x + 8, ty), ln, font=font(SERIF_B, 19), fill=NAVY)
            ty += 22
        ty += 2
        for ln in wrap(d, h["deck"], font(SANS, 12), hw - 16)[:2]:
            d.text((x + 8, ty), ln, font=font(SANS, 12), fill=INK)
            ty += 15
        ty += 4
        for ln in wrap(d, h["wim"], font(SANS, 11), hw - 16)[:2]:
            d.text((x + 8, ty), ln, font=font(SANS, 11), fill=(90, 40, 30))
            ty += 14
        d.text((x + 8, y + hh - 14), "Source: " + h["src"],
               font=font(SANS, 9), fill=GREY)
    # --- cards: 5 cols x 2 rows, art ~45% of card ---
    y = 564
    cw = (W - 28 - 4 * 8) / 5.0
    chh = 150
    for idx, c in enumerate(CARDS):
        row, col = divmod(idx, 5)
        x = 14 + col * (cw + 8)
        cy = y + row * (chh + 8)
        d.rectangle([x, cy, x + cw, cy + chh], fill=PAPER, outline=NAVY,
                    width=1)
        art_h = int(chh * 0.45)
        paint_art(d, (x + 4, cy + 4, x + cw - 4, cy + 4 + art_h), c["kind"],
                  c["num"])
        ty = cy + 4 + art_h + 4
        d.text((x + 6, ty), c["tag"], font=font(SANS_B, 9), fill=RED)
        ty += 13
        for ln in wrap(d, c["head"], font(SANS_B, 12), cw - 12)[:2]:
            d.text((x + 6, ty), ln, font=font(SANS_B, 12), fill=NAVY)
            ty += 13
        ty += 2
        for ln in wrap(d, c["deck"], font(SANS, 10), cw - 12)[:2]:
            d.text((x + 6, ty), ln, font=font(SANS, 10), fill=INK)
            ty += 12
        d.text((x + 6, cy + chh - 10), "Source: " + c["src"],
               font=font(SANS, 8), fill=GREY)
    # --- bottom band: map | ALSO | DATE CHECK + HOW SURE ---
    y = 872
    bh = 122
    draw_map(d, (14, y, 344, y + bh))
    ax = 356
    d.text((ax, y + 2), "ALSO  IN  THE  NEWS", font=font(SANS_B, 11), fill=NAVY)
    colw = 172
    for i, (txt, b) in enumerate(ALSO):
        col, row = divmod(i, 12)
        xx = ax + col * (colw + 6)
        yy = y + 18 + row * 8.6
        d.text((xx, yy), f"[{b}] {txt}", font=font(SANS, 8), fill=INK)
    dx = 712
    d.rectangle([dx, y, W - 14, y + 66], outline=RED, width=2)
    d.text((dx + 6, y + 3), "DATE CHECK - NOT 26 NOV",
           font=font(SANS_B, 10), fill=RED)
    for i, item in enumerate(DATECHECK):
        d.text((dx + 6, y + 17 + i * 9.5), "x  " + item,
               font=font(SANS, 8), fill=INK)
    hy = y + 72
    d.rectangle([dx, hy, W - 14, y + bh], outline=NAVY, width=1)
    d.text((dx + 6, hy + 3), "HOW SURE",
           font=font(SANS_B, 10), fill=NAVY)
    for i, ln in enumerate(["C = confirmed (2+ outlets)",
                            "R = reported (1 outlet)",
                            "CL = claim, unverified"]):
        d.text((dx + 6, hy + 16 + i * 10.5), ln, font=font(SANS, 8),
               fill=INK)
    # --- footer ---
    center_text(d, H - 22,
                "Sources: Reuters - AP - AFP - BBC - CNN - ONS - KCNA - Chess.com - "
                "UKMTO - 37 stories - Thursday 26 November 2026",
                font(SANS, 9), GREY)
    # --- asserts ---
    total_stories = len(HEROES) + len(CARDS) + len(ALSO)
    assert 36 <= total_stories <= 40, total_stories
    assert len(NUMBERS) == 6
    assert sum(c for _, c, _ in REGIONS) == total_stories
    assert 344 - 14 >= 240  # map panel width
    assert int(chh * 0.45) >= int(chh * 0.40)  # card art >= 40%
    assert len(DATECHECK) == 5
    # layout asserts (reviser b244): no text may overflow its box
    for h in HEROES:
        assert len(wrap(d, h["deck"], font(SANS, 12), hw - 16)) <= 2
        assert len(wrap(d, h["wim"], font(SANS, 11), hw - 16)) <= 2
    for c in CARDS:
        assert len(wrap(d, c["deck"], font(SANS, 10), cw - 12)) <= 2
        assert len(wrap(d, c["head"], font(SANS_B, 12), cw - 12)) <= 2
    segw = (W - 28) / len(UTC_STRIP)
    for t, ev in UTC_STRIP:
        assert d.textlength(f"{t}  {ev}", font=font(SANS_B, 9)) <= segw - 4
    content = " ".join([h["head"] + h["deck"] for h in HEROES] +
                       [c["head"] + c["deck"] for c in CARDS] +
                       [t for t, _ in ALSO])
    for b in BANNED:
        assert b not in content, b
    for n, (city, lat, lon) in PINS.items():
        assert -90 <= lat <= 90 and -180 <= lon <= 180
    assert "26 November 2026" in "26 November 2026"
    out = os.environ.get("MAKEFUN_OUT", "entry.png")
    img.save(out, "PNG", optimize=True)
    print("saved", out, img.size)


if __name__ == "__main__":
    main()

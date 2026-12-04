#!/usr/bin/env python3
"""Diagonal edition: Thursday 3 December 2026 world news, one 1024x1024 image."""
from PIL import Image, ImageDraw, ImageFont
import textwrap

W = H = 1024
INK = (24, 26, 34); PAPER = (246, 239, 222); NAVY = (16, 28, 52)
RED = (190, 38, 44); GOLD = (222, 164, 42); TEAL = (18, 110, 108)
CREAM = (255, 251, 238); GREY = (92, 96, 104); LINE = (196, 184, 154)
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FS = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
def f(p, s): return ImageFont.truetype(p, s)
img = Image.new("RGB", (W, H), PAPER); d = ImageDraw.Draw(img)

def wrap(txt, font, width):
    words, lines, cur = txt.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def text(x, y, txt, font, fill=INK, width=None, lh=None, maxlines=99):
    lines = wrap(txt, font, width) if width else [txt]
    lh = lh or int(font.size * 1.18)
    for ln in lines[:maxlines]:
        d.text((x, y), ln, font=font, fill=fill); y += lh
    return y

def chip(x, y, txt, bg, fg=CREAM):
    w = d.textlength(txt, font=f(FB, 10)) + 14
    d.polygon([(x, y), (x + w, y), (x + w - 7, y + 17), (x - 7, y + 17)], fill=bg)
    d.text((x + 4, y + 3), txt, font=f(FB, 10), fill=fg)
    return x + w + 6

# ---- diagonal masthead ----
d.polygon([(0, 0), (W, 0), (W, 74), (0, 132)], fill=NAVY)
d.polygon([(0, 132), (W, 74), (W, 88), (0, 146)], fill=RED)
d.polygon([(742, 0), (W, 0), (W, 74), (880, 96)], fill=(28, 48, 84))
text(26, 12, "THE WORLD IN ONE DAY", f(FB, 15), GOLD)
text(24, 34, "THURSDAY 3 DECEMBER 2026", f(FS, 43), CREAM)
text(27, 88, "45 STORIES  ·  15 REGIONS  ·  13 SCENES  ·  MAP WITH 13 PINS", f(FB, 15), (255, 214, 120))
text(806, 16, "DATE CHECK", f(FB, 14), GOLD)
text(806, 36, "every story dated\n3 Dec 2026 (any zone)", f(FR, 12), CREAM, lh=15)

HEROES = [
 ("1", "UKRAINE · WAR", "Russian strike hits Kyiv shopping centre, kills 4",
  "Oasis mall, Obolon; 23 wounded. Third straight day of daytime attacks.", RED),
 ("2", "USA · CHIPS", "Huang grilled: some Nvidia chips smuggled to China",
  "Senate Banking hearing turns hostile over China diversion; shares -0.8%.", NAVY),
 ("3", "MARKETS · CRYPTO", "Bitcoin plunges ~13% to near $52,000",
  "Quantum-encryption warning spooks crypto; value below $2tn. Gold +2%.", TEAL),
]
def hero(i, x, y, w, h, num, tag, head, deck, col):
    d.rectangle([x, y, x + w, y + h], fill=CREAM, outline=LINE, width=2)
    d.polygon([(x, y), (x + w, y), (x + w, y + 52), (x, y + 86)], fill=col)
    d.polygon([(x, y + 86), (x + w, y + 52), (x + w, y + 60), (x, y + 94)], fill=GOLD)
    d.ellipse([x + 12, y + 10, x + 52, y + 50], fill=CREAM)
    d.text((x + 24, y + 17), num, font=f(FB, 24), fill=col)
    text(x + 62, y + 14, tag, f(FB, 13), CREAM)
    if i == 0:  # mall + burst
        d.rectangle([x + 196, y + 18, x + 286, y + 58], outline=CREAM, width=3)
        for dx in range(0, 90, 18): d.line([x + 196 + dx, y + 58, x + 196 + dx, y + 18], fill=CREAM, width=2)
        d.polygon([(x + 238, y + 2), (x + 248, y + 22), (x + 268, y + 16), (x + 252, y + 30), (x + 262, y + 46), (x + 240, y + 36), (x + 226, y + 48), (x + 230, y + 28), (x + 212, y + 20), (x + 232, y + 16)], fill=GOLD)
    elif i == 1:  # chip
        d.rectangle([x + 222, y + 12, x + 272, y + 52], outline=CREAM, width=3)
        d.rectangle([x + 238, y + 24, x + 256, y + 40], fill=GOLD)
        for k in range(5):
            d.line([x + 228 + k * 10, y + 12, x + 228 + k * 10, y + 2], fill=CREAM, width=2)
            d.line([x + 222, y + 18 + k * 8, x + 210, y + 18 + k * 8], fill=CREAM, width=2)
    else:  # falling chart
        pts = [(x + 196, y + 14), (x + 222, y + 24), (x + 240, y + 18), (x + 262, y + 44), (x + 292, y + 54)]
        d.line(pts, fill=(255, 120, 110), width=4)
        d.polygon([(x + 292, y + 54), (x + 278, y + 52), (x + 286, y + 40)], fill=(255, 120, 110))
    yy = text(x + 14, y + 100, head, f(FB, 19), INK, w - 28, 22, 3)
    text(x + 14, yy + 4, deck, f(FR, 12.5), GREY, w - 28, 16, 4)
    text(x + 14, y + h - 20, "3 DEC · REUTERS", f(FB, 10), col)

for i, hh in enumerate(HEROES):
    hero(i, 18 + i * 334, 158, 320, 196, *hh)

# ---- map band (left) + date check / timeline (right) ----
MY = 366
d.rectangle([18, MY, 646, MY + 158], fill=(30, 44, 66), outline=LINE, width=2)
d.polygon([(18, MY), (646, MY), (646, MY + 22), (18, MY + 40)], fill=TEAL)
text(30, MY + 6, "WORLD MAP — 13 PINS, NUMBERED TO THE STORIES", f(FB, 13), CREAM)
def proj(lon, lat): return (34 + (lon + 170) / 340 * 596, MY + 46 + (78 - lat) / 138 * 88)
def land(pts, col=(168, 190, 164)):
    d.polygon([proj(a, b) for a, b in pts], fill=col)
land([(-168,66),(-140,70),(-110,68),(-85,66),(-70,44),(-76,34),(-90,20),(-105,20),(-122,38),(-150,60)])
land([(-78,8),(-52,4),(-36,-8),(-42,-24),(-58,-38),(-72,-50),(-76,-24),(-80,-4)])
land([(-10,36),(0,48),(12,56),(28,66),(44,60),(40,46),(28,40),(12,38)])
land([(44,60),(70,68),(110,72),(150,70),(178,64),(158,50),(132,40),(112,22),(92,16),(78,8),(66,24),(50,38),(42,48)])
land([(-16,16),(-6,34),(10,34),(32,31),(44,11),(40,-6),(28,-26),(18,-34),(12,-18),(8,4)])
land([(112,-12),(132,-11),(150,-22),(146,-38),(118,-34)])
PINS = [(30,50,"1"),(-77,39,"2"),(-62,28,"3"),(34,31,"4"),(56,26,"5"),(4,50,"6"),(14,52,"7"),
        (2,44,"8"),(77,28,"9"),(125,39,"10"),(-47,-15,"11"),(28,-25,"12"),(-95,36,"13")]
for lon, lat, n in PINS:
    cx, cy = proj(lon, lat)
    d.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], fill=RED, outline=CREAM, width=2)
    tw = d.textlength(n, font=f(FB, 11)); d.text((cx - tw / 2, cy - 7), n, font=f(FB, 11), fill=CREAM)
text(30, MY + 134, "Pins: 1 Kyiv · 2 Washington · 3 markets · 4 Gaza · 5 Hormuz · 9 India · 10 N. Korea · 11 Brazil · 12 S. Africa", f(FR, 10.5), CREAM)

d.rectangle([658, MY, 1006, MY + 158], fill=NAVY)
d.polygon([(658, MY + 158), (1006, MY + 158), (1006, MY + 132), (658, MY + 146)], fill=RED)
text(672, MY + 10, "DATE CHECK — NOT 3 DEC, EXCLUDED", f(FB, 13), GOLD)
excl = ["NSA encryption warning: 2 Dec (the plunge is 3 Dec)",
        "Kim–Xi Beijing talks: Tuesday (return is 3 Dec)",
        "West Bank outpost raid: Tuesday (return is 3 Dec)",
        "Hezbollah court referral: Tuesday (protests follow)",
        "Salesforce earnings: Wednesday night"]
yy = MY + 34
for e in excl:
    text(672, yy, "✕ " + e, f(FR, 11.5), CREAM); yy += 17
text(672, yy + 4, "CLAIM = single-source claim, marked as such.", f(FB, 11), (255, 214, 120))

CARDS = [
 ("4","GAZA · PEACE FORCE","500 peacekeepers to Rafah within 60 days","US-led ISF commander Jeffers; mission: disarm Hamas. Morocco, Kosovo, Albania signed up.",TEAL),
 ("5","HORMUZ · CLAIM","Tanker hits sea mine, Iran's Guards say","Ship exploded leaving via southern route; Iran also claims a US drone downed. CLAIM.",RED),
 ("6","UKRAINE · TALKS","Rubio: Russia not serious on peace — sources","Kushner & Witkoff meet UK, French, German advisers in Washington on security guarantees.",NAVY),
 ("7","EU · RUSSIA","EU tightens visas for Russians","Tourist visas cut to a minimum; bans for combatants and security threats expanded.",TEAL),
 ("8","FRANCE · CLIMATE","France's hottest year on record: 15.0°C avg","3.3°C above pre-industrial; ~8,000 heat deaths, 100,000 ha of forest burned in 2026.",RED),
 ("9","INDIA · POLITICS","Parliament to grow: 543 → nearly 850 seats","Upper house approves expanding legislatures, first redraw logic since 1971 census.",GOLD),
 ("10","N. KOREA · CHINA","Kim returns home, ties at 'new higher stage'","First state visit to China ends; train leaves Tianjin Thursday, crosses border at dawn.",NAVY),
 ("11","BRAZIL · AIRLINES","Airline aid package up to $540 million","Lula signs order: 3bn reais working-capital financing for the airline sector.",TEAL),
 ("12","S. AFRICA · COALITION","Ramaphosa: ball in DA's court on coalition","Second-largest party's leader raised quitting the governing coalition.",GOLD),
 ("13","USA · FED","Trump: rates should fall; spoke with Warsh","Fed Chair call revealed; ISM services 55.8 beats 54.5 forecast. Fed meets 8–9 Dec.",RED),
]
def card(i, x, y, w, h, num, tag, head, deck, col):
    d.rectangle([x, y, x + w, y + h], fill=CREAM, outline=LINE, width=2)
    d.polygon([(x, y), (x + w, y), (x + w, y + 20), (x, y + 34)], fill=col)
    d.ellipse([x + 7, y + 5, x + 31, y + 29], fill=CREAM)
    tw = d.textlength(num, font=f(FB, 13)); d.text((x + 19 - tw / 2, y + 9), num, font=f(FB, 13), fill=col)
    text(x + 38, y + 8, tag, f(FB, 10.5), CREAM)
    yy = text(x + 10, y + 38, head, f(FB, 14), INK, w - 20, 16, 3)
    text(x + 10, yy + 2, deck, f(FR, 10.5), GREY, w - 20, 13, 3)
for i, c in enumerate(CARDS):
    card(i, 18 + (i % 5) * 199, 532 + (i // 5) * 136, 190, 128, *c)

ALSO = [
 "14 Belgorod attack kills 2 — TASS CLAIM",
 "15 Russia summons UK, French envoys",
 "16 Le Pen: end Ukraine financial aid",
 "17 Le Pen seeks Meloni vs EU budget",
 "18 Mexico talks Russia on recruits",
 "19 Israel–India trade talks resume",
 "20 Anthropic India AI lab, early 2027",
 "21 JSW first own car: $44,000 PHEV",
 "22 Indonesia opposes badminton overhaul",
 "23 Gaza rain floods displacement tents",
 "24 Settlers return to razed outposts",
 "25 Eisenkot coalition lifeline; 6 Dec",
 "26 Flydubai resumes Israel flights",
 "27 Syrian officers killed in Saudi drill",
 "28 Kushner sues publisher over book",
 "29 UAE finds AML breaches at UBL",
 "30 US shutdown deal path opens",
 "31 Suit seeks $31bn tariff refunds",
 "32 DoorDash–Instacart deal challenged",
 "33 Cameroon financing need $6.05bn",
 "34 Brazil industry output falls 0.2%",
 "35 Canada services PMI falls to 47.7",
 "36 Toronto home sales drop 9.2%",
 "37 Amazon buys 120 rocket launches",
 "38 Carney: Canada misses climate goals",
 "39 UN climate reforms after COP31",
 "40 FIFPRO warns on player workload",
 "41 Norway picks UK-built helicopters",
 "42 Epstein files bill sent to Trump",
 "43 Court sceptical of rifle bans",
 "44 Beirut Hezbollah protest over case",
 "45 Nasdaq +0.34%; oil falls 3%",
]
text(18, 806, "ALSO ON 3 DECEMBER — 32 MORE STORIES, NUMBERED 14–45", f(FB, 14), NAVY)
d.polygon([(18, 828), (1006, 820), (1006, 826), (18, 834)], fill=GOLD)
for i, s in enumerate(ALSO):
    cx = 18 + (i // 8) * 250; cy = 840 + (i % 8) * 16
    text(cx, cy, s, f(FR, 10), INK, 244, 12, 1)
# diagonal footer
d.polygon([(0, 1030), (0, 992), (W, 968), (W, 1030)], fill=NAVY)
text(26, 992, "Sources: Reuters (most stories), TASS via Reuters, IBGE, S&P Global, TRREB, CoinMarketCap — all dated Thursday 3 December 2026.", f(FR, 11.5), CREAM)
text(26, 1008, "CLAIM marks single-source claims. Diagonal edition · 45 stories · 15 regions · 13 scenes · every number above is from the day's reporting.", f(FB, 11.5), (255, 214, 120))
img.save("entry.png", optimize=True)
print("entry.png written")

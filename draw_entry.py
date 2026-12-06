#!/usr/bin/env python3
"""Draw entry.png for news-image-20261206 deterministically (Pillow only).

A newspaper front page, 1024x1024, summing up Sunday 6 December 2026 in
three panels: Nidal Hasan's execution by firing squad at Fort Hood, the
Jikeng tunnel fire in Fujian that killed 26, and the Reko Diq mine attack
in Balochistan that killed eight. No network, no clock, no randomness:
running this script twice produces byte-identical output.
"""
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 243, 230)
INK = (20, 20, 20)
NAVY = (18, 33, 61)
RED = (178, 34, 34)
GOLD = (212, 175, 55)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)


def wrap(text, font, max_w):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=font) <= max_w:
            cur = t
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def text_block(x, y, lines, font, fill, leading):
    for ln in lines:
        d.text((x, y), ln, font=font, fill=fill)
        y += leading
    return y


# ---- outer border ----
d.rectangle([6, 6, W - 7, H - 7], outline=INK, width=4)

# ---- masthead ----
d.rectangle([10, 10, W - 11, 138], fill=NAVY)
mast = F(SERIF_B, 58)
t = "THE WORLD IN ONE IMAGE"
d.text(((W - d.textlength(t, font=mast)) / 2, 26), t, font=mast, fill=(255, 255, 255))
sub = F(SANS, 24)
t2 = "One day  ·  Three stories  ·  The whole world"
d.text(((W - d.textlength(t2, font=sub)) / 2, 100), t2, font=sub, fill=(200, 210, 225))
d.rectangle([10, 138, W - 11, 144], fill=RED)

# ---- date line ----
date_f = F(SANS_B, 40)
t3 = "SUNDAY, 6 DECEMBER 2026"
tw = d.textlength(t3, font=date_f)
d.line([60, 176, (W - tw) / 2 - 24, 176], fill=INK, width=3)
d.line([(W + tw) / 2 + 24, 176, W - 60, 176], fill=INK, width=3)
d.text(((W - tw) / 2, 152), t3, font=date_f, fill=INK)

# ---- panels ----
PANELS = [
    # (y0, y1, bg, kicker, headline, subhead, art)
    (196, 446, (223, 232, 239), "FORT HOOD  ·  TEXAS, USA", "FIRING SQUAD EXECUTION",
     "The Army executes Nidal Hasan on Saturday — its first execution in 65 years — for the 2009 shooting that killed 13.",
     "hood"),
    (452, 702, (243, 230, 207), "FUJIAN  ·  CHINA", "TUNNEL FIRE KILLS 26",
     "A truck's tyres catch fire in the Jikeng tunnel late Friday; smoke traps a bus behind it — the deadliest tunnel fire in years.",
     "fire"),
    (708, 958, (228, 236, 223), "BALOCHISTAN  ·  PAKISTAN", "MINE ATTACK KILLS EIGHT",
     "Gunmen storm Barrick's Reko Diq mine and seize about 30 hostages; an Australian and two South Africans are among the dead.",
     "mine"),
]


def art_hood(x0, y0, x1, y1):
    # US flag above a dark plaque: executed Saturday, first in 65 years.
    # Art box is 234x226; flag ends at y0+96, plaque y0+116..y1-16, so
    # nothing spills over the panel border or into the text column.
    d.rectangle([x0, y0, x1, y1], fill=(58, 74, 96))
    fx0, fy0, fx1, fy1 = x0 + 14, y0 + 16, x1 - 14, y0 + 96
    for i in range(7):
        sy = fy0 + i * (fy1 - fy0) // 7
        col = (178, 34, 34) if i % 2 == 0 else (255, 255, 255)
        d.rectangle([fx0, sy, fx1, sy + (fy1 - fy0) // 7 + 1], fill=col)
    d.rectangle([fx0, fy0, fx0 + 84, fy0 + 46], fill=(18, 33, 61))
    for r in range(3):
        for c in range(5):
            d.ellipse([fx0 + 8 + c * 15, fy0 + 7 + r * 14,
                       fx0 + 14 + c * 15, fy0 + 13 + r * 14], fill=(255, 255, 255))
    # plaque with the verdict
    d.rectangle([x0 + 14, y0 + 116, x1 - 14, y1 - 16], fill=(18, 33, 61), outline=(240, 210, 90), width=2)
    pf = F(SANS_B, 21)
    line1 = "EXECUTED"
    line2 = "SATURDAY"
    d.text(((x0 + x1 - d.textlength(line1, font=pf)) / 2, y0 + 126), line1, font=pf, fill=(255, 255, 255))
    d.text(((x0 + x1 - d.textlength(line2, font=pf)) / 2, y0 + 152), line2, font=pf, fill=(255, 255, 255))
    bf = F(SANS_B, 20)
    line3 = "1st IN 65 YEARS"
    d.text(((x0 + x1 - d.textlength(line3, font=bf)) / 2, y1 - 46), line3, font=bf, fill=(240, 210, 90))


def art_fire(x0, y0, x1, y1):
    # Tunnel mouth at night: flames rising from a truck, thick smoke,
    # a bus trapped behind it. All elements stay inside the 234x226 box.
    d.rectangle([x0, y0, x1, y1], fill=(24, 24, 30))
    # tunnel arch
    d.pieslice([x0 + 18, y0 + 14, x1 - 18, y0 + 190], 180, 360, fill=(52, 52, 62))
    d.rectangle([x0 + 18, y0 + 100, x1 - 18, y1 - 14], fill=(52, 52, 62))
    d.pieslice([x0 + 34, y0 + 30, x1 - 34, y0 + 190], 180, 360, fill=(12, 12, 16))
    d.rectangle([x0 + 34, y0 + 108, x1 - 34, y1 - 14], fill=(12, 12, 16))
    # flames from the truck at the tunnel mouth
    cx = (x0 + x1) // 2
    d.polygon([(cx - 52, y1 - 60), (cx - 30, y1 - 130), (cx - 8, y1 - 60)], fill=(230, 110, 20))
    d.polygon([(cx - 18, y1 - 60), (cx + 6, y1 - 148), (cx + 30, y1 - 60)], fill=(245, 180, 30))
    d.polygon([(cx + 14, y1 - 60), (cx + 34, y1 - 118), (cx + 54, y1 - 60)], fill=(230, 110, 20))
    # smoke plume above the flames: overlapping ellipses, paler as it rises
    for sx, sy, sr, col in [(cx - 52, y0 + 78, 20, (120, 120, 128)),
                            (cx + 44, y0 + 72, 22, (120, 120, 128)),
                            (cx - 16, y0 + 56, 18, (150, 150, 158)),
                            (cx + 18, y0 + 46, 15, (175, 175, 182)),
                            (cx - 2, y0 + 34, 12, (195, 195, 200))]:
        d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=col)
    # bus trapped behind the truck, at the bottom of the box
    d.rectangle([x0 + 30, y1 - 52, x1 - 30, y1 - 16], fill=(200, 170, 60), outline=INK, width=2)
    for i in range(4):
        wx = x0 + 42 + i * 42
        d.rectangle([wx, y1 - 46, wx + 28, y1 - 28], fill=(24, 24, 30))


def art_mine(x0, y0, x1, y1):
    # Rocky mine entrance with gold bars and nuggets: Reko Diq, one of the
    # world's largest undeveloped copper-gold deposits. All elements stay
    # inside the 234x226 box; the label sits at the bottom, clear of the art.
    d.rectangle([x0, y0, x1, y1], fill=(74, 58, 44))
    # rock face
    d.polygon([(x0, y1), (x0, y0 + 60), (x0 + 60, y0 + 20), (x1 - 60, y0 + 20),
               (x1, y0 + 60), (x1, y1)], fill=(96, 78, 60))
    # mine entrance arch
    d.pieslice([x0 + 62, y0 + 66, x1 - 62, y0 + 196], 180, 360, fill=(16, 12, 10))
    d.rectangle([x0 + 62, y0 + 130, x1 - 62, y1 - 44], fill=(16, 12, 10))
    # gold bars at the entrance
    for i, (gx, gy) in enumerate([(x0 + 78, y1 - 84), (x0 + 118, y1 - 84), (x0 + 98, y1 - 108)]):
        d.polygon([(gx, gy), (gx + 34, gy), (gx + 28, gy + 16), (gx + 6, gy + 16)], fill=(240, 210, 90), outline=(160, 120, 30))
    # gold nuggets
    for nx, ny, nr in [(x0 + 40, y1 - 70, 9), (x1 - 46, y1 - 66, 11), (x1 - 40, y0 + 44, 8)]:
        d.ellipse([nx - nr, ny - nr, nx + nr, ny + nr], fill=(240, 210, 90), outline=(160, 120, 30))
    gf = F(SANS_B, 16)
    gt = "8 KILLED · 30 HOSTAGES"
    d.text(((x0 + x1 - d.textlength(gt, font=gf)) / 2, y1 - 38), gt, font=gf, fill=(255, 255, 255))


kick_f = F(SANS_B, 25)
head_f = F(SERIF_B, 42)
sub_f = F(SANS, 28)

for (y0, y1, bg, kicker, headline, subhead, art) in PANELS:
    d.rectangle([22, y0, W - 23, y1], fill=bg, outline=INK, width=3)
    ax0, ay0, ax1, ay1 = 34, y0 + 12, 268, y1 - 12
    {"hood": art_hood, "fire": art_fire, "mine": art_mine}[art](ax0, ay0, ax1, ay1)
    tx = 292
    d.text((tx, y0 + 22), kicker, font=kick_f, fill=RED)
    d.text((tx, y0 + 56), headline, font=head_f, fill=INK)
    lines = wrap(subhead, sub_f, W - 23 - tx - 28)
    assert len(lines) <= 3, (headline, lines)
    text_block(tx, y0 + 128, lines, sub_f, INK, 36)
    # headline must fit
    assert d.textlength(headline, font=head_f) <= W - 23 - tx - 20, headline

# ---- also-today strip ----
d.rectangle([10, 972, W - 11, 1014], fill=NAVY)
strip_f = F(SANS_B, 18)
t4 = "ALSO TODAY:  F-16 downed near Hormuz  ·  Waltz is press secretary  ·  Gambia results tonight"
assert d.textlength(t4, font=strip_f) <= W - 40, d.textlength(t4, font=strip_f)
d.text(((W - d.textlength(t4, font=strip_f)) / 2, 983), t4, font=strip_f, fill=(255, 255, 255))

out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out_path, format="JPEG", quality=90, optimize=True)
print("saved entry.png")

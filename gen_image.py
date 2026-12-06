#!/usr/bin/env python3
"""Draw entry.png for 'The World - 6 December 2026'.

Deterministic: no randomness, no network, no timestamps. Only PIL
and the DejaVu fonts shipped with the system. Run:
    python3 gen_image.py
which writes entry.png next to this file (1024x1024, PNG).
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = "/usr/share/fonts/truetype/dejavu"

INK = (18, 18, 18)
PAPER = (247, 243, 232)
RED = (178, 34, 34)
DARKRED = (140, 20, 20)
GREY = (90, 86, 78)
LIGHT = (232, 226, 210)
RULE = (40, 40, 40)
BLUE = (28, 68, 120)
ORANGE = (230, 110, 20)
GOLD = (200, 150, 30)


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)


def wrap(draw, text, fnt, width):
    words = text.split()
    lines, cur = [], ""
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


def para(draw, xy, text, fnt, width, fill=INK, leading=None):
    x, y = xy
    lh = leading or int(fnt.size * 1.25)
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += lh
    return y


def rule(draw, x0, y, x1, w=2):
    draw.line([(x0, y), (x1, y)], fill=RULE, width=w)


def kicker(draw, x, y, text):
    f = SANS_B(17)
    draw.text((x, y), text.upper(), font=f, fill=RED)
    return y + 24


def headline(draw, x, y, text, size, width, fill=INK):
    f = SANS_B(size)
    return para(draw, (x, y), text, f, width, fill=fill, leading=int(size * 1.12))


def deck(draw, x, y, text, size, width):
    return para(draw, (x, y), text, SANS(size), width, fill=(50, 48, 44),
                leading=int(size * 1.3))


def draw_tunnel(draw, x, y, w, h):
    """Stylised expressway tunnel with fire and smoke."""
    draw.rectangle([x, y, x + w, y + h], fill=(30, 28, 26))
    # tunnel mouth arch
    draw.pieslice([x + 8, y + 6, x + w - 8, y + h - 4], 180, 360, fill=(58, 54, 50))
    draw.arc([x + 8, y + 6, x + w - 8, y + h - 4], 180, 360, fill=(12, 12, 12), width=4)
    # road
    draw.polygon([(x + 20, y + h), (x + w // 2 - 26, y + h // 2 + 18),
                  (x + w // 2 + 26, y + h // 2 + 18), (x + w - 20, y + h)],
                 fill=(70, 70, 70))
    draw.line([(x + w // 2, y + h // 2 + 18), (x + w // 2, y + h)],
              fill=(240, 200, 60), width=4)
    # flames
    flame = [(x + w // 2 - 58, y + h // 2 + 8), (x + w // 2 - 40, y + h // 2 - 42),
             (x + w // 2 - 22, y + h // 2 + 2), (x + w // 2 - 6, y + h // 2 - 52),
             (x + w // 2 + 12, y + h // 2 - 6), (x + w // 2 + 30, y + h // 2 - 44),
             (x + w // 2 + 52, y + h // 2 + 8)]
    draw.polygon(flame, fill=ORANGE)
    draw.polygon([(x + w // 2 - 34, y + h // 2 + 8), (x + w // 2 - 14, y + h // 2 - 26),
                  (x + w // 2 + 4, y + h // 2 + 0), (x + w // 2 + 26, y + h // 2 - 20),
                  (x + w // 2 + 34, y + h // 2 + 8)], fill=(250, 200, 40))
    # smoke puffs
    for cx, cy, r in [(x + w // 2 - 46, y + 26, 16), (x + w // 2 - 8, y + 14, 20),
                      (x + w // 2 + 34, y + 28, 15)]:
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(150, 145, 138))
    # headlights of a stopped car
    draw.rectangle([x + w // 2 - 52, y + h - 46, x + w // 2 + 52, y + h - 22],
                   fill=(24, 24, 24))
    draw.ellipse([x + w // 2 - 44, y + h - 34, x + w // 2 - 30, y + h - 24],
                 fill=(255, 240, 160))
    draw.ellipse([x + w // 2 + 30, y + h - 34, x + w // 2 + 44, y + h - 24],
                 fill=(255, 240, 160))


def tile_icon(draw, kind, x, y, s):
    """Small flat pictogram, s = box size."""
    if kind == "mine":
        draw.polygon([(x, y + s), (x + s // 2, y + s // 4), (x + s, y + s)],
                     fill=(120, 100, 80))
        draw.polygon([(x + s // 4, y + s), (x + s // 2, y + s // 2),
                      (x + 3 * s // 4, y + s)], fill=(90, 75, 60))
        draw.line([(x + s // 2, y + s // 6), (x + s // 2, y + s // 2)],
                  fill=(60, 50, 40), width=3)
    elif kind == "jet":
        draw.polygon([(x + s // 2, y), (x + s // 2 + 8, y + s // 2),
                      (x + s, y + s - 6), (x + s // 2 + 4, y + s - 14),
                      (x + s // 2, y + s), (x + s // 2 - 4, y + s - 14),
                      (x, y + s - 6), (x + s // 2 - 8, y + s // 2)],
                     fill=(70, 90, 130))
    elif kind == "gavel":
        draw.rectangle([x + 6, y + s // 3, x + s - 6, y + s // 3 + 10], fill=(110, 80, 40))
        draw.rectangle([x + s // 2 - 3, y + s // 3 + 10, x + s // 2 + 3, y + s - 6],
                       fill=(90, 65, 30))
        draw.rectangle([x + 8, y + s - 10, x + s - 8, y + s - 4], fill=(110, 80, 40))
    elif kind == "podium":
        # lectern with microphone
        draw.polygon([(x + 10, y + s - 4), (x + s - 10, y + s - 4),
                      (x + s - 16, y + 20), (x + 16, y + 20)], fill=(60, 80, 120))
        draw.rectangle([x + 8, y + 14, x + s - 8, y + 22], fill=(50, 66, 100))
        draw.line([(x + s // 2 + 10, y + 16), (x + s // 2 + 16, y + 2)],
                  fill=(40, 40, 40), width=3)
        draw.ellipse([x + s // 2 + 10, y - 2, x + s // 2 + 22, y + 10], fill=(40, 40, 40))
    elif kind == "coin":
        draw.ellipse([x + 4, y + 4, x + s - 4, y + s - 4], fill=GOLD,
                     outline=(140, 100, 10), width=3)
        draw.text((x + s // 2 - 9, y + s // 2 - 16), "B", font=SANS_B(30), fill=(90, 60, 0))
    elif kind == "chess":
        draw.rectangle([x + 6, y + s - 12, x + s - 6, y + s - 4], fill=(40, 40, 40))
        draw.polygon([(x + s // 2, y + 4), (x + s // 2 + 12, y + s // 2),
                      (x + s // 2 + 6, y + s - 12), (x + s // 2 - 6, y + s - 12),
                      (x + s // 2 - 12, y + s // 2)], fill=(40, 40, 40))
        draw.ellipse([x + s // 2 - 10, y, x + s // 2 + 10, y + 16], fill=(40, 40, 40))


def tile(draw, x, y, w, h, kick, head, body, icon):
    draw.rectangle([x, y, x + w, y + h], outline=(150, 144, 128), width=1)
    pad = 12
    ix, iy = x + pad, y + pad
    tile_icon(draw, icon, ix, iy, 44)
    tx = x + pad + 56
    tw = w - pad - 56 - pad
    yy = kicker(draw, tx, iy + 2, kick)
    hy = headline(draw, tx, yy, head, 19, tw)
    deck(draw, tx, hy + 4, body, 14, tw)


def build():
    W, H = 1024, 1024
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 36  # margin

    # --- masthead ---
    rule(d, M, 26, W - M, 4)
    d.text((W // 2, 44), "THE WORLD", font=SERIF_B(96), fill=INK, anchor="ma")
    rule(d, M, 152, W - M, 2)
    d.text((M, 164), "SUNDAY 6 DECEMBER 2026", font=SANS_B(26), fill=DARKRED)
    d.text((W - M, 164), "THE DAY IN WORLD NEWS", font=SANS_B(20), fill=GREY, anchor="ra")
    rule(d, M, 200, W - M, 4)

    # --- lead story ---
    ly, lh = 216, 300
    d.rectangle([M, ly, W - M, ly + lh], outline=RULE, width=2)
    tx, tw = M + 18, 560
    yy = kicker(d, tx, ly + 16, "China  •  Fujian")
    yy = headline(d, tx, yy, "Tunnel fire kills 26 on expressway", 44, tw)
    deck(d, tx, yy + 8,
         "A blaze in the Jikeng tunnel on the Shenyang\u2013Haikou "
         "expressway traps vehicles in smoke. Rescue teams recover "
         "26 people dead; the cause of the fire is under investigation.",
         19, tw)
    d.text((tx, ly + lh - 34), "26 DEAD  •  JIKENG TUNNEL, FUJIAN",
           font=SANS_B(16), fill=DARKRED)
    # lead picture, right side
    px = M + 18 + tw + 18
    draw_tunnel(d, px, ly + 16, W - M - px - 16, lh - 32)

    # --- tile grid: 3 columns x 2 rows ---
    gy = ly + lh + 18
    gw = (W - 2 * M - 2 * 14) // 3
    gh = 178
    stories = [
        ("Pakistan", "Gold mine attack kills 8, hostages seized",
         "Gunmen hit a Barrick gold mine in Balochistan; an Australian "
         "and a South African are among the dead.", "mine"),
        ("Middle East", "US F-16 shot down near Hormuz",
         "Jet downed near the Strait of Hormuz; the pilot is rescued "
         "by an unmanned boat.", "jet"),
        ("United States", "Fort Hood gunman executed",
         "Nidal Hasan is executed by firing squad for the 2009 "
         "Fort Hood shooting.", "gavel"),
        ("White House", "Waltz named press secretary",
         "Trump names Mike Waltz as White House press secretary; "
         "he starts on 1 January 2027.", "podium"),
        ("Markets", "Bitcoin falls below $41,000",
         "The crypto price has halved in a month as the sell-off "
         "deepens.", "coin"),
        ("Chess", "Gukesh draws eighth game",
         "World champion Gukesh draws game eight against Sindarov "
         "in the title match.", "chess"),
    ]
    for i, (kick, head, body, icon) in enumerate(stories):
        cx = M + (i % 3) * (gw + 14)
        cy = gy + (i // 3) * (gh + 14)
        tile(d, cx, cy, gw, gh, kick, head, body, icon)

    # --- footer strip ---
    fy = gy + 2 * gh + 14 + 16
    rule(d, M, fy - 12, W - M, 2)
    d.text((M, fy), "ALSO TODAY", font=SANS_B(16), fill=RED)
    footer = ("TSMC breaks ground on a fifth Arizona fab, with Trump attending"
              "  •  Kim Jong Un makes a state visit to China"
              "  •  Fire at Russia's Sarov nuclear centre kills five")
    para(d, (M, fy + 26), footer, SANS(16), W - 2 * M, fill=(50, 48, 44),
         leading=22)
    rule(d, M, H - 30, W - M, 2)
    d.text((M, H - 24), "THE WORLD — Sunday 6 December 2026",
           font=SANS(13), fill=GREY)
    d.text((W - M, H - 24), "One day. The whole world.",
           font=SANS(13), fill=GREY, anchor="ra")

    out = os.path.join(HERE, "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    build()

#!/usr/bin/env python3
"""Draw the 28 November 2026 world-news front page (1024x1024 PNG).

Directions considered (boundless-creativity skill), 8+ genuinely different:
1. Classic broadsheet front page (chosen structure)  2. World map with pins
3. Globe at centre, stories orbiting it  4. Six-panel comic grid, equal tiles
5. Market-stall collage (cooking domain: each story a stall)
6. Weather-map fronts (weather domain: each story a front moving in)
7. Vertical ticker-tape / telegram strip  8. Museum wall of framed pictures
9. Worst version first: grey wall of tiny text, no pictures (rejected)
10. Opposite of worst: one giant picture, no labels (rejected: unreadable)
Steals: from weather, a bold front line sweeping the page; from carpentry,
a heavy rule and frame that keeps every panel square; from cooking, one
lead dish (lead story) with small sides around it.

Variants: VARIANT=A (lead hero + 5 panels), B (left hero column + stack),
C (equal 3x2 grid). Rendered and compared pairwise; A won (see README).
Usage: VARIANT=A python3 draw.py [out.png]   (default: entry.png here)
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 242, 230)
INK = (18, 18, 18)
RED = (178, 34, 34)
BLUE = (30, 70, 130)
GREY = (90, 90, 90)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS_R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

def wrap(d, text, fnt, maxw):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines

def centred(d, cx, y, text, fnt, fill=INK):
    d.text((cx - d.textlength(text, font=fnt) / 2, y), text, font=fnt, fill=fill)

def panel(d, x, y, w, h, tag, headline, sub, scene):
    d.rectangle([x, y, x + w, y + h], outline=INK, width=3)
    pic_h = int(h * 0.46)
    scene(d, x + 3, y + 3, w - 6, pic_h - 6)
    d.rectangle([x, y + pic_h, x + w, y + pic_h + 30], fill=RED)
    centred(d, x + w / 2, y + pic_h + 3, tag, font(SANS, 19), (255, 255, 255))
    ty = y + pic_h + 38
    hf = font(SERIF, 29)
    for ln in wrap(d, headline, hf, w - 24)[:2]:
        centred(d, x + w / 2, ty, ln, hf); ty += 33
    sf = font(SANS_R, 20)
    for ln in wrap(d, sub, sf, w - 24)[:2]:
        centred(d, x + w / 2, ty + 2, ln, sf, (50, 50, 50)); ty += 24

def mountains(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(168, 200, 225))
    d.polygon([(x, y + h), (x + w * .3, y + h * .15), (x + w * .55, y + h)], fill=(110, 125, 105))
    d.polygon([(x + w * .35, y + h), (x + w * .7, y + h * .05), (x + w, y + h)], fill=(85, 100, 85))
    d.rectangle([x + w * .32, y + h * .55, x + w * .68, y + h], fill=(232, 214, 170))
    d.polygon([(x + w * .28, y + h * .55), (x + w * .5, y + h * .32), (x + w * .72, y + h * .55)], fill=RED)
    d.rectangle([x + w * .46, y + h * .72, x + w * .54, y + h], fill=(90, 60, 35))
    for i, r in enumerate((26, 19, 13)):
        d.ellipse([x + w * .78 - r, y + h * .12 + i * 16 - r, x + w * .78 + r, y + h * .12 + i * 16 + r], fill=(200, 200, 200))
    d.rectangle([x + w * .08, y + h * .78, x + w * .2, y + h * .92], fill=(30, 90, 160))
    d.rectangle([x + w * .08, y + h * .78, x + w * .2, y + h * .84], fill=(20, 60, 110))

def night_drones(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(12, 22, 48))
    for i in range(9):
        px = x + 14 + (i * 37) % (w - 28); py = y + 10 + (i * 23) % (h // 2)
        d.ellipse([px, py, px + 7, py + 7], fill=(255, 220, 90))
        d.line([px - 7, py + 3, px + 14, py + 3], fill=(255, 220, 90), width=2)
    d.rectangle([x, y + h - 26, x + w, y + h], fill=(40, 40, 40))
    for i, bh in enumerate((26, 18, 24, 15)):
        bx = x + 10 + i * (w // 4)
        d.rectangle([bx, y + h - bh, bx + w // 5, y + h], fill=(70, 70, 70))
        d.rectangle([bx + 6, y + h - bh - 8, bx + 12, y + h - bh], fill=(255, 220, 90))

def riyadh(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(240, 220, 170))
    d.rectangle([x + w * .08, y + h * .35, x + w * .22, y + h], fill=(120, 120, 120))
    d.polygon([(x + w * .08, y + h * .35), (x + w * .15, y + h * .12), (x + w * .22, y + h * .35)], fill=(90, 90, 90))
    d.rectangle([x + w * .62, y + h * .25, x + w * .78, y + h], fill=(150, 150, 150))
    d.rectangle([x + w * .3, y + h * .55, x + w * .55, y + h], fill=(100, 100, 100))
    d.arc([x + w * .35, y + h * .02, x + w * .95, y + h * .62], 200, 340, fill=RED, width=5)
    d.ellipse([x + w * .68 - 16, y + h * .18 - 16, x + w * .68 + 16, y + h * .18 + 16], fill=(255, 200, 40), outline=RED, width=3)
    for a in range(8):
        import math
        ang = a * 3.14159 / 4
        d.line([x + w * .68, y + h * .18, x + w * .68 + 30 * math.cos(ang), y + h * .18 + 30 * math.sin(ang)], fill=RED, width=3)

def ballot(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(220, 235, 245))
    d.rectangle([x + w * .3, y + h * .45, x + w * .7, y + h * .9], fill=(200, 60, 60))
    d.rectangle([x + w * .26, y + h * .38, x + w * .74, y + h * .48], fill=(150, 40, 40))
    d.rectangle([x + w * .42, y + h * .12, x + w * .58, y + h * .42], fill=(255, 255, 255), outline=INK, width=2)
    d.line([x + w * .45, y + h * .28, x + w * .49, y + h * .34, x + w * .56, y + h * .18], fill=(30, 130, 60), width=5)
    for i in range(3):
        px = x + w * (.12 + i * .08); py = y + h * .14
        d.polygon([(px, py), (px + 16, py), (px + 22, py - 12), (px + 6, py - 12)], fill=(90, 90, 90))

def parliament(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(235, 225, 190))
    d.rectangle([x + w * .2, y + h * .3, x + w * .8, y + h * .42], fill=(160, 120, 70))
    d.polygon([(x + w * .18, y + h * .3), (x + w * .5, y + h * .08), (x + w * .82, y + h * .3)], fill=(140, 100, 55))
    for i in range(5):
        cx = x + w * (.26 + i * .12)
        d.rectangle([cx, y + h * .42, cx + 18, y + h * .88], fill=(210, 185, 130))
    d.rectangle([x + w * .14, y + h * .88, x + w * .86, y + h], fill=(160, 120, 70))
    d.line([x + w * .08, y + h * .62, x + w * .3, y + h * .8, x + w * .45, y + h * .45], fill=(30, 130, 60), width=7)

def vial(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(215, 240, 215))
    d.rectangle([x + w * .42, y + h * .18, x + w * .58, y + h * .82], fill=(255, 255, 255), outline=INK, width=3)
    d.rectangle([x + w * .42, y + h * .5, x + w * .58, y + h * .82], fill=(60, 160, 90))
    d.rectangle([x + w * .46, y + h * .08, x + w * .54, y + h * .18], fill=(120, 120, 120))
    for cx, cy in ((.2, .3), (.78, .25), (.15, .7), (.82, .68)):
        d.ellipse([x + w * cx - 12, y + h * cy - 12, x + w * cx + 12, y + h * cy + 12], fill=(40, 120, 60))
        for dx, dy in ((-16, 0), (16, 0), (0, -16), (0, 16)):
            d.line([x + w * cx, y + h * cy, x + w * cx + dx, y + h * cy + dy], fill=(40, 120, 60), width=3)

SCENES = {
    "kunar": (mountains, "AFGHANISTAN", "SCHOOL BLAST IN KUNAR", "7 students killed, about 99 hurt"),
    "drones": (night_drones, "UKRAINE / RUSSIA", "A NIGHT OF DRONES", "Russia says it downed 1,246 drones"),
    "riyadh": (riyadh, "SAUDI ARABIA", "MISSILE OVER RIYADH", "Coalition says Houthi missile destroyed"),
    "taiwan": (ballot, "TAIWAN", "TAIWAN VOTES", "Local polls; nuclear vote; 33 warplanes"),
    "victoria": (parliament, "AUSTRALIA", "VICTORIA CHANGES HANDS", "Coalition ends 12 years of Labor rule"),
    "uganda": (vial, "UGANDA", "FIRST EBOLA VACCINE TRIAL", "mRNA trial opens; 224 volunteers"),
}

def masthead(d, y0=0, h=148):
    d.rectangle([0, y0, W, y0 + h], fill=PAPER)
    centred(d, W / 2, y0 + 8, "THE WORLD IN ONE DAY", font(SERIF, 62))
    d.line([24, y0 + 84, W - 24, y0 + 84], fill=INK, width=4)
    centred(d, W / 2, y0 + 94, "SATURDAY, 28 NOVEMBER 2026", font(SANS, 34), RED)
    d.line([24, y0 + h - 8, W - 24, y0 + h - 8], fill=INK, width=3)

def footer(d):
    centred(d, W / 2, 994, "Six stories reported on 28 November 2026  •  Sources in README", font(SANS_R, 17), GREY)

def build(variant, out):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    masthead(d)
    if variant == "A":
        # lead hero: picture on top, headline band below it
        x, y, w, h = 24, 160, 976, 330
        d.rectangle([x, y, x + w, y + h], outline=INK, width=3)
        mountains(d, x + 3, y + 3, w - 6, 190)
        d.rectangle([x, y + 193, x + w, y + 226], fill=RED)
        centred(d, x + w / 2, y + 196, "AFGHANISTAN  •  LEAD STORY", font(SANS, 20), (255, 255, 255))
        centred(d, x + w / 2, y + 234, "BLAST BESIDE A SCHOOL IN KUNAR", font(SERIF, 42))
        centred(d, x + w / 2, y + 282, "7 students killed, about 99 people hurt in Asadabad", font(SANS_R, 24), (50, 50, 50))
        keys = ["drones", "riyadh", "taiwan"]
        for i, k in enumerate(keys):
            sc, tag, hl, sub = SCENES[k]
            panel(d, 24 + i * 332, 508, 312, 236, tag, hl, sub, sc)
        keys = ["victoria", "uganda"]
        for i, k in enumerate(keys):
            sc, tag, hl, sub = SCENES[k]
            panel(d, 24 + i * 494, 760, 482, 222, tag, hl, sub, sc)
    elif variant == "B":
        sc, tag, hl, sub = SCENES["drones"]
        panel(d, 24, 160, 470, 560, tag, hl, sub, sc)
        for i, k in enumerate(["kunar", "riyadh", "taiwan", "victoria"]):
            sc, tag, hl, sub = SCENES[k]
            panel(d, 510, 160 + i * 142, 490, 132, tag, hl, sub, sc)
        sc, tag, hl, sub = SCENES["uganda"]
        panel(d, 24, 736, 976, 246, tag, hl, sub, sc)
    else:  # C equal grid
        keys = ["kunar", "drones", "riyadh", "taiwan", "victoria", "uganda"]
        for i, k in enumerate(keys):
            sc, tag, hl, sub = SCENES[k]
            panel(d, 24 + (i % 3) * 332, 160 + (i // 3) * 412, 312, 400, tag, hl, sub, sc)
    footer(d)
    img.save(out, "PNG", optimize=True)

if __name__ == "__main__":
    build(os.environ.get("VARIANT", "C"), sys.argv[1] if len(sys.argv) > 1 else "entry.png")

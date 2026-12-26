#!/usr/bin/env python3
"""Wordless high-noon duel: robot vacuum vs one stubborn sock.
Drawn entirely with PIL primitives, supersampled 2x. No text anywhere.
"""
import math
import os
import random
from PIL import Image, ImageDraw, ImageFilter

S = 2
W = H = 1024 * S
random.seed(3859)

def sc(v):
    return v * S

def box(x0, y0, x1, y1):
    return [sc(x0), sc(y0), sc(x1), sc(y1)]

def pts(seq):
    return [(sc(x), sc(y)) for x, y in seq]

img = Image.new("RGB", (W, H), (246, 220, 178))
d = ImageDraw.Draw(img, "RGBA")

# ---------- room ----------
# wall gradient
for y in range(0, sc(640)):
    t = y / sc(640)
    c = (int(250 - 34 * t), int(226 - 40 * t), int(184 - 52 * t))
    d.line([(0, y), (W, y)], fill=c)
# floor
for y in range(sc(640), H):
    t = (y - sc(640)) / (H - sc(640))
    c = (int(176 - 46 * t), int(116 - 30 * t), int(70 - 18 * t))
    d.line([(0, y), (W, y)], fill=c)
# floor planks
for i in range(9):
    y = 640 + i * 52
    d.line(pts([(0, y), (1024, y)]), fill=(120, 74, 42, 110), width=sc(3))
for i in range(14):
    x = i * 82 - 40
    d.line(pts([(x, 640), (x - 130, 1024)]), fill=(120, 74, 42, 60), width=sc(2))
d.rectangle(box(0, 626, 1024, 646), fill=(146, 96, 58))

# window with sun (upper left-center)
d.rounded_rectangle(box(356, 52, 668, 372), radius=sc(18), fill=(255, 244, 196), outline=(120, 78, 44), width=sc(14))
d.ellipse(box(452, 92, 572, 212), fill=(255, 205, 74))
for a in range(0, 360, 30):
    r1, r2 = 74, 96
    cx, cy = 512, 152
    d.line(pts([(cx + r1 * math.cos(math.radians(a)), cy + r1 * math.sin(math.radians(a))),
                (cx + r2 * math.cos(math.radians(a)), cy + r2 * math.sin(math.radians(a)))]),
           fill=(255, 180, 60), width=sc(9))
d.line(pts([(512, 52), (512, 372)]), fill=(120, 78, 44), width=sc(10))
d.line(pts([(356, 212), (668, 212)]), fill=(120, 78, 44), width=sc(10))
# curtains
for side in (0, 1):
    bx = 330 if side == 0 else 642
    for i in range(5):
        x = bx + (i * 13 if side == 0 else i * 13)
        d.rounded_rectangle(box(x, 36, x + 22, 392), radius=sc(10), fill=(178, 64, 52) if i % 2 else (196, 82, 62))

# sunbeam
beam = Image.new("RGBA", (W, H), (0, 0, 0, 0))
bd = ImageDraw.Draw(beam)
bd.polygon(pts([(386, 372), (638, 372), (880, 900), (180, 900)]), fill=(255, 230, 150, 62))
img.paste(Image.alpha_composite(img.convert("RGBA"), beam).convert("RGB"), (0, 0))
d = ImageDraw.Draw(img, "RGBA")

# picture frames (no text: simple shapes)
d.rounded_rectangle(box(86, 96, 252, 252), radius=sc(8), fill=(198, 226, 214), outline=(110, 70, 40), width=sc(10))
d.ellipse(box(128, 126, 184, 182), fill=(255, 205, 90))
d.polygon(pts([(96, 242), (168, 168), (220, 242)]), fill=(92, 142, 108))
d.polygon(pts([(160, 242), (216, 184), (246, 242)]), fill=(70, 118, 90))
d.rounded_rectangle(box(786, 104, 934, 244), radius=sc(8), fill=(244, 214, 196), outline=(110, 70, 40), width=sc(10))
d.ellipse(box(826, 132, 894, 200), fill=(210, 92, 72))
d.polygon(pts([(796, 234), (860, 178), (924, 234)]), fill=(126, 92, 140))

# sofa silhouette behind arena
d.rounded_rectangle(box(196, 452, 828, 640), radius=sc(46), fill=(104, 122, 140))
d.rounded_rectangle(box(196, 402, 828, 540), radius=sc(52), fill=(118, 138, 156))
for x in (300, 470, 640):
    d.rounded_rectangle(box(x, 430, x + 150, 560), radius=sc(30), fill=(132, 152, 168))
d.rounded_rectangle(box(164, 486, 262, 646), radius=sc(38), fill=(94, 112, 130))
d.rounded_rectangle(box(762, 486, 860, 646), radius=sc(38), fill=(94, 112, 130))
d.rounded_rectangle(box(330, 470, 430, 562), radius=sc(22), fill=(226, 160, 74))
d.rounded_rectangle(box(596, 470, 696, 562), radius=sc(22), fill=(196, 92, 78))

# plant right, lamp left
d.polygon(pts([(902, 640), (922, 548), (978, 548), (998, 640)]), fill=(178, 92, 60))
for a, ln in [(-70, 150), (-40, 180), (-10, 196), (20, 178), (50, 148)]:
    ex = 950 + ln * math.sin(math.radians(a))
    ey = 548 - ln * math.cos(math.radians(a))
    d.line(pts([(950, 552), (ex, ey)]), fill=(70, 132, 82), width=sc(11))
    d.ellipse(box(ex - 26, ey - 16, ex + 26, ey + 16), fill=(86, 152, 96))
d.line(pts([(86, 640), (86, 392)]), fill=(90, 62, 40), width=sc(10))
d.polygon(pts([(38, 398), (134, 398), (112, 312), (60, 312)]), fill=(244, 196, 110), outline=(160, 110, 58))
d.ellipse(box(28, 632, 144, 652), fill=(90, 62, 40))

# ---------- rug arena ----------
d.ellipse(box(38, 646, 986, 992), fill=(166, 52, 48))
d.ellipse(box(72, 668, 952, 972), fill=(206, 96, 66))
d.ellipse(box(112, 690, 912, 950), fill=(232, 170, 104))
d.ellipse(box(156, 712, 868, 928), fill=(240, 204, 146))
# rug pattern diamonds
for cx in range(210, 860, 92):
    for cy, s_ in ((748, 17), (820, 21), (892, 17)):
        d.polygon(pts([(cx, cy - s_), (cx + s_, cy), (cx, cy + s_), (cx - s_, cy)]),
                  outline=(178, 84, 62, 170), width=sc(4))
# fringe
for x in range(70, 970, 26):
    d.line(pts([(x, 976), (x - 6, 1006)]), fill=(238, 214, 170), width=sc(6))

# long dramatic shadows toward center
shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
sd = ImageDraw.Draw(shadow)
sd.polygon(pts([(150, 838), (420, 838), (640, 918), (300, 930)]), fill=(70, 30, 30, 88))
sd.polygon(pts([(680, 842), (880, 842), (760, 934), (470, 922)]), fill=(70, 30, 30, 88))
shadow = shadow.filter(ImageFilter.GaussianBlur(sc(7)))
img.paste(Image.alpha_composite(img.convert("RGBA"), shadow).convert("RGB"), (0, 0))
d = ImageDraw.Draw(img, "RGBA")

OUT = (52, 36, 34)

def cowboy_hat(cx, cy, w, tilt=0, band=(178, 52, 48), body=(150, 102, 56)):
    # brim
    d.ellipse(box(cx - w, cy - w * 0.20 + tilt, cx + w, cy + w * 0.24 + tilt),
              fill=body, outline=OUT, width=sc(6))
    # crown
    d.pieslice(box(cx - w * 0.58, cy - w * 0.86, cx + w * 0.58, cy + w * 0.30),
               start=180, end=360, fill=body, outline=OUT, width=sc(6))
    d.rectangle(box(cx - w * 0.58, cy - w * 0.30, cx + w * 0.58, cy + w * 0.02), fill=body)
    d.line(pts([(cx - w * 0.58, cy - w * 0.02), (cx + w * 0.58, cy - w * 0.02)]), fill=OUT, width=sc(5))
    d.rectangle(box(cx - w * 0.58, cy - w * 0.24, cx + w * 0.58, cy - w * 0.02), fill=band)
    d.ellipse(box(cx - 13, cy - w * 0.24 - 4, cx + 13, cy - w * 0.02 + 4), fill=(246, 198, 82), outline=OUT, width=sc(4))

# ---------- ROBOT VACUUM (left gunslinger) ----------
vx, vy = 282, 726
# dust puffs at base
for (px, py, r) in [(118, 826, 34), (168, 848, 44), (420, 842, 40), (462, 820, 28), (92, 796, 24)]:
    d.ellipse(box(px - r, py - r * 0.62, px + r, py + r * 0.62), fill=(240, 226, 202, 225), outline=(196, 168, 138, 200), width=sc(4))
# body: squat disc with height
d.ellipse(box(vx - 168, vy - 58, vx + 168, vy + 128), fill=(58, 66, 78), outline=OUT, width=sc(7))
d.ellipse(box(vx - 168, vy - 96, vx + 168, vy + 92), fill=(224, 230, 236), outline=OUT, width=sc(7))
d.ellipse(box(vx - 140, vy - 84, vx + 140, vy + 66), fill=(244, 247, 250))
# front bumper stripe facing sock
d.arc(box(vx - 160, vy - 88, vx + 160, vy + 84), start=-58, end=58, fill=(52, 58, 68), width=sc(20))
d.arc(box(vx - 160, vy - 88, vx + 160, vy + 84), start=122, end=238, fill=(178, 188, 198), width=sc(12))
# lidar turret
d.ellipse(box(vx - 62, vy - 132, vx + 62, vy - 62), fill=(70, 80, 94), outline=OUT, width=sc(6))
d.ellipse(box(vx - 44, vy - 124, vx + 44, vy - 74), fill=(96, 110, 128))
d.ellipse(box(vx + 8, vy - 116, vx + 38, vy - 88), fill=(255, 92, 72), outline=OUT, width=sc(4))  # sensor eye glow
# buttons
for bx, col in [(vx - 104, (92, 190, 160)), (vx - 70, (246, 198, 82))]:
    d.ellipse(box(bx - 13, vy - 52, bx + 13, vy - 26), fill=col, outline=OUT, width=sc(4))
# angry determined eyes (on front face, glaring right)
for ex in (vx + 34, vx + 104):
    d.ellipse(box(ex - 27, vy - 38, ex + 27, vy + 16), fill=(255, 255, 255), outline=OUT, width=sc(6))
    d.ellipse(box(ex + 2, vy - 24, ex + 26, vy + 2), fill=(30, 26, 30))
    d.ellipse(box(ex + 12, vy - 20, ex + 21, vy - 11), fill=(255, 255, 255))
# heavy angled brows
d.line(pts([(vx + 2, vy - 58), (vx + 62, vy - 34)]), fill=OUT, width=sc(13))
d.line(pts([(vx + 74, vy - 34), (vx + 136, vy - 60)]), fill=OUT, width=sc(13))
# gritted grille mouth
d.rounded_rectangle(box(vx + 40, vy + 30, vx + 132, vy + 58), radius=sc(12), fill=(70, 78, 90), outline=OUT, width=sc(5))
for i in range(5):
    x = vx + 56 + i * 17
    d.line(pts([(x, vy + 34), (x, vy + 54)]), fill=(220, 228, 236), width=sc(5))
# cheek blush of effort
d.ellipse(box(vx - 6, vy + 8, vx + 34, vy + 30), fill=(248, 160, 140, 160))
# sweat drops flying
for (px, py) in [(vx - 150, vy - 150), (vx + 150, vy - 168), (vx - 186, vy - 84)]:
    d.polygon(pts([(px, py - 26), (px - 15, py + 10), (px + 15, py + 10)]), fill=(110, 196, 240), outline=(52, 120, 170))
    d.ellipse(box(px - 15, py - 2, px + 15, py + 22), fill=(110, 196, 240), outline=(52, 120, 170), width=sc(3))
# cowboy hat perched on turret, tilted
cowboy_hat(vx - 18, vy - 128, 118, tilt=6)
# side brush = gunslinger hand hovering over its holster (right side, raised clear)
hx, hy = vx + 186, vy + 38
d.ellipse(box(hx - 30, hy - 30, hx + 30, hy + 30), fill=(246, 198, 82), outline=OUT, width=sc(6))
for a in range(-78, 82, 20):
    ex = hx + 82 * math.cos(math.radians(a))
    ey = hy + 82 * math.sin(math.radians(a))
    d.line(pts([(hx, hy), (ex, ey)]), fill=(238, 172, 60), width=sc(11))
    d.ellipse(box(ex - 9, ey - 9, ex + 9, ey + 9), fill=(255, 220, 120), outline=OUT, width=sc(3))
# holster-ish dustbin nub under brush
d.rounded_rectangle(box(vx + 128, vy + 78, vx + 196, vy + 132), radius=sc(14), fill=(120, 74, 44), outline=OUT, width=sc(6))
d.ellipse(box(vx + 150, vy + 96, vx + 174, vy + 120), fill=(246, 198, 82), outline=OUT, width=sc(4))
# motion arcs behind vacuum
for r in (196, 228):
    d.arc(box(vx - r, vy - r * 0.62, vx + r * 0.4, vy + r * 0.62), start=140, end=222, fill=(150, 96, 60, 190), width=sc(7))

# ---------- THE SOCK (right, standing its ground) ----------
# sock body: upright leg, foot jutting LEFT toward the vacuum (toe in its face),
# heel bump on the right -- unmistakable L-shaped sock silhouette
sock_poly = [(716, 398), (826, 398), (836, 560), (840, 716), (862, 778), (852, 848),
             (668, 848), (634, 828), (630, 788), (652, 758), (706, 742), (712, 700),
             (704, 560)]
d.polygon(pts(sock_poly), fill=(250, 248, 240), outline=OUT)
d.line(pts(sock_poly + [sock_poly[0]]), fill=OUT, width=sc(8), joint="curve")
# two cuff stripes only (face stays clear below them)
for i, col in enumerate([(246, 198, 82), (64, 140, 190)]):
    y = 426 + i * 24
    d.rectangle(box(712, y, 830, y + 15), fill=col)
# one stripe low on the leg, below the arms
d.rectangle(box(710, 706, 840, 726), fill=(206, 58, 58))
d.rectangle(box(710, 730, 840, 744), fill=(246, 198, 82))
# toe cap (left, pointing at vacuum) + heel patch (right)
d.pieslice(box(618, 754, 714, 850), start=90, end=270, fill=(64, 140, 190))
d.line(pts([(666, 758), (666, 848)]), fill=OUT, width=sc(5))
d.pieslice(box(772, 746, 864, 850), start=-90, end=90, fill=(206, 58, 58))
d.line(pts([(818, 752), (818, 848)]), fill=OUT, width=sc(5))
# ankle crease where leg meets foot
d.arc(box(688, 700, 792, 796), start=20, end=130, fill=(196, 188, 172), width=sc(6))
# cuff rim
d.rounded_rectangle(box(706, 384, 836, 424), radius=sc(16), fill=(250, 248, 240), outline=OUT, width=sc(7))
d.rectangle(box(714, 398, 828, 416), fill=(206, 58, 58))
# face: scowling, glaring left
for ex in (744, 800):
    d.ellipse(box(ex - 24, 462, ex + 24, 510), fill=(255, 255, 255), outline=OUT, width=sc(6))
    d.ellipse(box(ex - 24, 474, ex - 2, 498), fill=(30, 26, 30))
    d.ellipse(box(ex - 18, 478, ex - 10, 486), fill=(255, 255, 255))
d.line(pts([(716, 448), (768, 470)]), fill=OUT, width=sc(12))   # brow slanting down toward center-left
d.line(pts([(828, 448), (776, 470)]), fill=OUT, width=sc(12))
# downturned stubborn mouth + chin jut
d.arc(box(742, 512, 806, 562), start=200, end=340, fill=OUT, width=sc(9))
d.line(pts([(748, 552), (800, 552)]), fill=OUT, width=sc(7))
d.ellipse(box(700, 506, 738, 528), fill=(248, 160, 140, 170))
d.ellipse(box(810, 506, 848, 528), fill=(248, 160, 140, 170))
# arms akimbo: bent arms, fists on hips
for sgn, sx in ((-1, 712), (1, 838)):
    elbow = (sx + sgn * 76, 620)
    fist = (sx + sgn * 6, 688)
    d.line(pts([(sx, 584), elbow, fist]), fill=OUT, width=sc(30), joint="curve")
    d.line(pts([(sx, 584), elbow, fist]), fill=(250, 248, 240), width=sc(19), joint="curve")
    d.ellipse(box(fist[0] - 27, fist[1] - 27, fist[0] + 27, fist[1] + 27), fill=(250, 248, 240), outline=OUT, width=sc(6))
    for k in range(3):
        d.line(pts([(fist[0] - 14 + k * 14, fist[1] - 18), (fist[0] - 14 + k * 14, fist[1] + 4)]), fill=OUT, width=sc(4))
# tiny cowboy hat, cocky tilt
cowboy_hat(772, 382, 92, tilt=-4, band=(64, 140, 190))
# toe tapping impatiently toward the vacuum: motion arcs at the toe + dust
for r in (40, 62):
    d.arc(box(634 - r, 802 - r, 634 + r, 802 + r), start=110, end=250, fill=(150, 96, 60, 220), width=sc(7))
for (px, py, r) in [(606, 850, 24), (884, 852, 28), (838, 868, 20)]:
    d.ellipse(box(px - r, py - r * 0.6, px + r, py + r * 0.6), fill=(240, 226, 202, 220), outline=(196, 168, 138, 200), width=sc(4))
# angry steam curls off the sock's cuff
for (px, py) in [(682, 428), (862, 424)]:
    d.arc(box(px - 20, py - 30, px + 20, py + 14), start=300, end=160, fill=(170, 150, 130), width=sc(7))

# ---------- lint tumbleweed rolling between them ----------
tx, ty, tr = 548, 878, 58
d.ellipse(box(tx - tr, ty - tr, tx + tr, ty + tr), fill=(222, 210, 194, 150))
for _ in range(72):
    a1 = random.uniform(0, 360)
    a2 = a1 + random.uniform(50, 170)
    r1 = random.uniform(tr * 0.35, tr)
    r2 = random.uniform(tr * 0.35, tr)
    p1 = (tx + r1 * math.cos(math.radians(a1)), ty + r1 * math.sin(math.radians(a1)) * 0.92)
    p2 = (tx + r2 * math.cos(math.radians(a2)), ty + r2 * math.sin(math.radians(a2)) * 0.92)
    mx, my = (p1[0] + p2[0]) / 2 + random.uniform(-16, 16), (p1[1] + p2[1]) / 2 + random.uniform(-16, 16)
    d.line(pts([p1, (mx, my), p2]), fill=random.choice([(118, 104, 90), (150, 136, 118), (96, 84, 72), (176, 162, 142)]), width=sc(5))
# stray lint bits + trail
for (px, py) in [(440, 896), (478, 916), (624, 908), (656, 886)]:
    d.ellipse(box(px - 12, py - 8, px + 12, py + 8), fill=(206, 196, 180), outline=(160, 148, 132), width=sc(3))
for r in (70, 92):
    d.arc(box(tx - r, ty - r, tx + r, ty + r), start=150, end=235, fill=(150, 96, 60, 180), width=sc(6))

# stare-down tension lines between the rivals
for (y, ln) in [(560, 60), (596, 84), (632, 60)]:
    d.line(pts([(492, y), (492 + ln, y)]), fill=(120, 70, 50, 150), width=sc(6))

# ---------- vignette ----------
vig = Image.new("L", (W, H), 0)
vd = ImageDraw.Draw(vig)
vd.ellipse(box(-190, -190, 1214, 1214), fill=255)
vig = vig.filter(ImageFilter.GaussianBlur(sc(90)))
dark = Image.new("RGB", (W, H), (58, 30, 26))
img = Image.composite(img, dark, vig)

img = img.resize((1024, 1024), Image.LANCZOS)

out = "/output/entry.png"
try:
    os.makedirs("/output", exist_ok=True)
    img.save(out, optimize=True)
except OSError:
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, optimize=True)
print(out, img.size, os.path.getsize(out))

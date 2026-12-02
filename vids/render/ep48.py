"""Ep 48 The Early Sunset (standard): near New York (about 40 N) the year's earliest sunset falls around Dec 7-8
(4:28 pm in 2026), two weeks before the Dec 21 solstice, when sunset is already a few minutes later (4:31 pm). In December
a solar day (noon to noon) runs about half a minute longer than 24 hours, so sunrise and sunset clock times drift later;
sunrises keep getting later into January. Sources: EarthSky ("Earliest sunset today, but not shortest day"),
sunrise-sunset.org New York December 2026, timeanddate."""
import sys, math, random
from PIL import Image, ImageDraw
from pf import *

NAME = 'ep48'
STYLE = 'ambient'
FORMAT = 'standard'
LOOP = FORMAT == 'loop'
lines, durs, starts, DUR = timeline(NAME, first=0.15, gap=0.24, gaps={0: 0.1, 1: 0.3, 2: 0.28, 3: 0.3, 4: 0.3, 5: 0.34},
                                    tail=0.42 if LOOP else 2.2)
CHUNKS = chunks_from(lines, durs, starts, DUR, emph={0: ['EARLIEST', 'SHORTEST'], 1: ['TWO', 'WEEKS'], 2: ['DECEMBER', '7TH.'],
                                                    3: ['LATER.'], 4: ['30', 'SECONDS'], 5: ['JANUARY.'], 6: ['EVENINGS', 'BEFORE']})
END_TAG = DUR + 99 if LOOP else starts[-1] + durs[-1] + 0.52
HOOK = "EARLIEST SUNSET ISN'T DEC 21"

SUN = (252, 170, 70)
SUN_L = (255, 214, 120)
HILL = (66, 60, 92)
HILL2 = (92, 78, 110)
HOUSE = (120, 86, 90)
ROOF = (78, 52, 66)
LIT = (255, 214, 130)
PAPER = (248, 238, 214)
RED = (206, 64, 70)
DENIM = (78, 110, 160)

def overlay(img, text, u, y=270, size=104):
    if u <= 0.02: return
    ImageDraw.Draw(img).text((540, y), text, font=font(FONT_CAP, int(size * u)), fill=HL,
                             anchor='mm', stroke_width=11, stroke_fill=OUT)

# ------------------------------------------------------------ backgrounds
DUSK_SKY = downsample(bg_canvas([(0, (60, 54, 110)), (0.3, (150, 92, 140)), (0.5, (236, 136, 116)), (0.62, (252, 196, 132)), (1, (120, 80, 96))],
                                glows=[(560, 900, 520, (255, 210, 150), 0.55)]), W, H)
MORN_SKY = downsample(bg_canvas([(0, (120, 150, 210)), (0.4, (196, 186, 220)), (0.56, (250, 206, 186)), (1, (150, 120, 130))],
                                glows=[(540, 960, 460, (255, 236, 200), 0.5)]), W, H)
NIGHTISH = downsample(bg_canvas([(0, (44, 40, 90)), (0.45, (110, 84, 130)), (0.6, (230, 150, 120)), (1, (90, 64, 84))],
                                glows=[(540, 880, 500, (255, 200, 150), 0.45)]), W, H)

def _hills(pen, village=True, lit=True):
    rng = random.Random(7)
    pen.poly([(-20, 1000), (160, 930), (360, 960), (560, 900), (760, 950), (960, 910), (1100, 940), (1100, 1940), (-20, 1940)],
             HILL2, w=6, amp=2)
    pen.poly([(-20, 1110), (220, 1050), (520, 1080), (800, 1030), (1100, 1070), (1100, 1940), (-20, 1940)], HILL, w=6, amp=2)
    for _ in range(26):                                                       # snow dots on the near hill
        pen.dot(rng.uniform(0, 1080), rng.uniform(1120, 1900), rng.uniform(3, 6), (120, 112, 150))
    if not village: return
    for (x, y, w_, h_) in ((150, 1060, 130, 110), (330, 1040, 110, 130), (720, 1030, 150, 120), (900, 1050, 120, 100)):
        pen.poly([(x - w_ / 2, y), (x + w_ / 2, y), (x + w_ / 2, y - h_), (x - w_ / 2, y - h_)], HOUSE, w=5, amp=0.8)
        pen.poly([(x - w_ / 2 - 16, y - h_), (x, y - h_ - 70), (x + w_ / 2 + 16, y - h_)], ROOF, w=5, amp=0.8)
        pen.poly([(x - 18, y - h_ * 0.62), (x + 18, y - h_ * 0.62), (x + 18, y - h_ * 0.3), (x - 18, y - h_ * 0.3)],
                 LIT if lit else (70, 60, 80), w=4, amp=0.4)
    pen.poly([(760, 920), (790, 920), (790, 970), (760, 970)], ROOF, w=4, amp=0.4)            # chimney on the big house
HILLS = make_sprite(W, H, lambda p: _hills(p), seed=2)
HILLS_DARK = make_sprite(W, H, lambda p: _hills(p, lit=False), seed=2)
HILLS_BARE = make_sprite(W, H, lambda p: _hills(p, village=False), seed=3)

def sun_sprite(pen, face='calm'):           # canvas 300x300
    pen.ell(150, 150, 110, 110, fill=SUN, w=6, amp=1)
    pen.ell(120, 112, 40, 22, rot=20, fill=SUN_L, outline=None, amp=0.5)
    if face == 'sleepy':
        for ex in (112, 188):
            pen.line([(ex - 20, 150), (ex, 160), (ex + 20, 150)], OUT, 6, amp=0.3)
        pen.ell(150, 196, 12, 8, fill=(120, 60, 50), w=3, amp=0.2)
    else:
        for ex in (112, 188):
            pen.dot(ex, 146, 11, OUT); pen.dot(ex + 4, 141, 4, (255, 255, 255))
        pen.line([(122, 186), (150, 202), (178, 186)], OUT, 6, amp=0.3)
    pen.dot(92, 176, 12, (240, 120, 90)); pen.dot(208, 176, 12, (240, 120, 90))
SUNS = [make_sprite(300, 300, sun_sprite, seed=s) for s in (1, 2, 3)]
SUNZ = [make_sprite(300, 300, lambda p: sun_sprite(p, 'sleepy'), seed=s) for s in (1, 2, 3)]

def pocket(pen):
    pen.poly([(20, 30), (260, 30), (250, 190), (140, 224), (30, 190)], DENIM, w=5)
    pen.line([(24, 64), (256, 64)], (226, 180, 100), 3, amp=0.4)
POCKET = [make_sprite(280, 240, pocket, seed=s) for s in (1, 2, 3)]
FUZZ = fuzz_sprites('happy')
FUZZ_W = fuzz_sprites('shock')

def fuzz_pocket(img, x, y, frame, t, shock=False, bounce=0.0, s=0.42):
    paste(img, (FUZZ_W if shock else FUZZ)[boil(frame)], x, y - 40 * s / 0.42 + 5 * math.sin(t * 5) - bounce, s)
    paste(img, POCKET[boil(frame)], x, y + 20 * s / 0.42, s * 0.55 / 0.42)

def watch(pen):                             # pocket watch, canvas 340x400
    pen.ell(170, 52, 30, 22, fill=None, outline=(200, 160, 70), w=10, amp=0.3)
    pen.poly(rrect(150, 64, 190, 100, 8), (214, 176, 80), w=5, amp=0.3)
    pen.ell(170, 230, 150, 150, fill=(214, 176, 80), w=6, amp=0.8)
    pen.ell(170, 230, 124, 124, fill=(252, 246, 230), w=4, amp=0.6)
    for k in range(12):
        a = k * math.pi / 6
        r0 = 100 if k % 3 else 92
        pen.line([(170 + r0 * math.sin(a), 230 - r0 * math.cos(a)), (170 + 112 * math.sin(a), 230 - 112 * math.cos(a))], OUT, 5, amp=0.1)
WATCH = [make_sprite(340, 400, watch, seed=s) for s in (1, 2, 3)]

def calendar(img, cx, cy, month, day, flip=0.0, ribbon=None, scale=1.0):
    """wall calendar page; flip 0..1 lifts the top page away"""
    d = ImageDraw.Draw(img)
    w, h = 250 * scale, 290 * scale
    x0, y0 = cx - w / 2, cy - h / 2
    d.rounded_rectangle([x0, y0, x0 + w, y0 + h], 18 * scale, fill=PAPER, outline=OUT, width=int(6 * scale))
    d.rounded_rectangle([x0, y0, x0 + w, y0 + 70 * scale], 18 * scale, fill=RED, outline=OUT, width=int(6 * scale))
    d.rectangle([x0 + 4, y0 + 50 * scale, x0 + w - 4, y0 + 66 * scale], fill=RED)
    d.text((cx, y0 + 38 * scale), month, font=font(FONT_CAP, int(48 * scale)), fill=(255, 246, 230), anchor='mm')
    d.text((cx, y0 + 180 * scale), str(day), font=font(FONT_CAP, int(140 * scale)), fill=OUT, anchor='mm')
    for x in (x0 + 60 * scale, x0 + w - 60 * scale):
        d.ellipse([x - 10 * scale, y0 - 16 * scale, x + 10 * scale, y0 + 8 * scale], fill=(90, 90, 100), outline=OUT, width=3)
    if flip > 0.01:                          # the torn page flying up and away
        lay = Image.new('RGBA', (int(w) + 20, int(h) + 20), (0, 0, 0, 0))
        dl = ImageDraw.Draw(lay)
        dl.rounded_rectangle([10, 10, 10 + w, 10 + h], 18 * scale, fill=PAPER, outline=OUT, width=int(6 * scale))
        lay = lay.rotate(-40 * flip, resample=Image.BICUBIC, expand=True)
        lay.putalpha(lay.getchannel('A').point(lambda v: int(v * (1 - flip))))
        img.alpha_composite(lay, (int(cx - lay.width / 2 + 260 * flip), int(cy - lay.height / 2 - 380 * flip)))
    if ribbon:
        u = ribbon[1]
        if u > 0.02:
            d.rounded_rectangle([cx - 180 * u * scale, cy + h / 2 - 10, cx + 180 * u * scale, cy + h / 2 + 62], 14, fill=(90, 150, 200),
                                outline=OUT, width=5)
            d.text((cx, cy + h / 2 + 26), ribbon[0], font=font(FONT_CAP, int(44 * u * scale)), fill=(255, 250, 236), anchor='mm')

def clock(img, cx, cy, r, hh, mm, label=None):
    d = ImageDraw.Draw(img)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(252, 246, 230), outline=OUT, width=6)
    for k in range(12):
        a = k * math.pi / 6
        d.line([(cx + 0.78 * r * math.sin(a), cy - 0.78 * r * math.cos(a)), (cx + 0.9 * r * math.sin(a), cy - 0.9 * r * math.cos(a))], fill=OUT, width=4)
    ah = (hh % 12 + mm / 60) * math.pi / 6; am = mm * math.pi / 30
    d.line([(cx, cy), (cx + 0.5 * r * math.sin(ah), cy - 0.5 * r * math.cos(ah))], fill=OUT, width=9)
    d.line([(cx, cy), (cx + 0.78 * r * math.sin(am), cy - 0.78 * r * math.cos(am))], fill=OUT, width=6)
    d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=RED)
    if label:
        d.text((cx, cy + r + 46), label, font=font(FONT_CAP, 58), fill=(255, 246, 230), anchor='mm', stroke_width=7, stroke_fill=OUT)

# ------------------------------------------------------------ scenes
B = [0, starts[2] - 0.12, starts[3] - 0.12, starts[4] - 0.12, starts[5] - 0.12, starts[6] - 0.12, DUR]

def dusk_scene(img, sun_y, frame, tl, sun_x=560, sun_s=1.0, glow_a=0.55):
    glow(img, sun_x, sun_y, 300 * sun_s, (255, 214, 150), glow_a)
    paste(img, SUNS[boil(frame)], sun_x, sun_y, sun_s)
    img.alpha_composite(HILLS)

def s1(tl, frame, sd):        # HOOK: the sun sinks behind the village; the calendar flips past DEC 21 back to DEC 7
    img = DUSK_SKY.copy()
    dusk_scene(img, lerp(880, 1010, ease(seg(tl, 0, sd))), frame, tl)
    # chimney hook + pocket on the big house
    fuzz_pocket(img, 775, 905, frame, tl, shock=tl < 1.6, s=0.36)
    # calendar on a post at the left; pages flip backward DEC 21 -> 14 -> 7
    days = [21, 14, 7]
    k = min(2, int(seg(tl, 0.4, 2.6) * 3))
    u = (seg(tl, 0.4, 2.6) * 3) % 1.0 if k < 2 else 1.0
    calendar(img, 240, 640, 'DEC', days[k], flip=0 if k == 2 else 0)
    if k < 2:
        calendar(img, 240, 640, 'DEC', days[k], flip=ease(seg(u, 0.5, 1.0)))
    if tl > 2.6:
        for j in range(4):
            sparkle(img, 140 + j * 70, 470 + 20 * (j % 2), 18 * math.sin(math.pi * seg(tl, 2.6 + j * 0.08, 3.3 + j * 0.08)))
    return camera(img, lerp(1.0, 1.06, ease(seg(tl, 0, sd))), 540, 900)

def s2(tl, frame, sd):        # DEC 7: one little sun per day sets along a curve; the lowest is DEC 7 at 4:28
    img = NIGHTISH.copy()
    img.alpha_composite(HILLS_BARE)
    d = ImageDraw.Draw(img)
    n = 9                                  # Nov 30 .. Dec 21, every ~2.6 days
    xs = [120 + i * 105 for i in range(n)]
    def ycurve(i):                         # minimum at index 3 (Dec 7), gentle rise after
        x = (i - 3) / 5.0
        return 760 + 60 * x * x - (8 if i == 3 else 0)
    shown = seg(tl, 0.1, 1.9) * n
    for i in range(n - 1):
        if shown > i + 1:
            d.line([(xs[i], ycurve(i)), (xs[i + 1], ycurve(i + 1))], fill=(255, 236, 200), width=4)
    for i in range(n):
        u = clamp(shown - i, 0, 1)
        if u <= 0: continue
        s = 0.27 * ease_back(u)
        paste(img, SUNS[boil(frame, off=i)], xs[i], ycurve(i), s * (1.35 if i == 3 else 1.0))
    hl = ease_back(seg(tl, 2.0, 2.4))
    if hl > 0.02:
        x3, y3 = xs[3], ycurve(3)
        d.line([(x3, y3 + 50), (x3, 960)], fill=(255, 236, 200), width=5)
        clock(img, x3 + 230, 560, 70 * hl, 4, 28, '4:28 PM' if hl > 0.9 else None)
        sparkle(img, x3, y3, 34 * math.sin(math.pi * seg(tl, 2.0, 2.9)))
    for i, lab in ((0, 'NOV 30'), (3, 'DEC 7'), (8, 'DEC 21')):
        if shown > i:
            d.text((xs[i], 1010), lab, font=font(FONT_CAP, 46 if i == 3 else 36), fill=HL if i == 3 else (240, 232, 220),
                   anchor='mm', stroke_width=6, stroke_fill=OUT)
    overlay(img, 'DEC 7', ease_back(seg(tl, 0.3, 0.6)))
    return img

def s3(tl, frame, sd):        # DEC 21: shortest day ribbon, but the sun sets a touch later than on Dec 7
    img = DUSK_SKY.copy()
    ref_y = 930
    sun_y = lerp(820, ref_y - 40, ease(seg(tl, 0.3, sd - 0.4)))
    d = ImageDraw.Draw(img)
    dusk_scene(img, sun_y, frame, tl, sun_x=600, sun_s=0.8)
    d = ImageDraw.Draw(img)
    for x in range(380, 840, 40):                                    # dashed line: where Dec 7's sun had already gone
        d.line([(x, ref_y), (x + 22, ref_y)], fill=(255, 246, 230), width=5)
    d.text((860, ref_y), 'DEC 7', font=font(FONT_CAP, 40), fill=(255, 246, 230), anchor='lm', stroke_width=5, stroke_fill=OUT)
    calendar(img, 220, 620, 'DEC', 21, flip=0, ribbon=('SHORTEST DAY', ease_back(seg(tl, 0.2, 0.6))), scale=0.95)
    if tl < 0.5:
        calendar(img, 220, 620, 'DEC', 7, flip=ease(seg(tl, 0.0, 0.5)), scale=0.95)
    clock(img, 880, 620, 70, 4, int(lerp(28, 31, ease(seg(tl, 0.6, 2.0)))), '4:31 PM' if tl > 2.0 else None)
    overlay(img, 'A BIT LATER', ease_back(seg(tl, 0.4, 0.7)))
    return img

def s4(tl, frame, sd):        # WHY: the clock laps in 24h, the sun rolls in just behind: +30 seconds
    img = MORN_SKY.copy()
    d = ImageDraw.Draw(img)
    for y0 in (700, 1040):                                                                         # two lanes
        d.rounded_rectangle([60, y0, 1020, y0 + 80], 40, fill=(150, 120, 140), outline=OUT, width=6)
    for k in range(24):                                                                            # finish line
        d.rectangle([852, 690 + k * 19, 868, 699 + k * 19], fill=OUT if k % 2 else (255, 255, 255))
    race = seg(tl, 0.3, sd - 2.4)
    wx = lerp(160, 860, ease(race))
    sx = lerp(-60, 860, ease(seg(tl, 0.3, sd - 1.5)))
    wy = 560 - 12 * abs(math.sin(tl * 9)) * (1 - seg(race, 0.98, 1.0))
    paste(img, WATCH[boil(frame)], wx, wy, 0.8)
    a = 2 * math.pi * ease(race)                                                                   # one full lap of the hand
    d = ImageDraw.Draw(img)
    cx, cy = wx, wy + 30 * 0.8
    d.line([(cx, cy), (cx + 78 * math.sin(a), cy - 78 * math.cos(a))], fill=RED, width=8)
    paste(img, SUNS[boil(frame)], sx, 972 - 10 * abs(math.sin(tl * 7)), 0.62, rot=8 * math.sin(tl * 9))
    d.text((wx, 372), '24 H', font=font(FONT_CAP, 58), fill=(255, 250, 236), anchor='mm', stroke_width=7, stroke_fill=OUT)
    d.text((100, 1080), 'SUN', font=font(FONT_CAP, 44), fill=(255, 246, 230), anchor='lm', stroke_width=6, stroke_fill=OUT)
    d.text((100, 740), 'CLOCK', font=font(FONT_CAP, 44), fill=(255, 246, 230), anchor='lm', stroke_width=6, stroke_fill=OUT)
    tag = ease_back(seg(tl, sd - 1.5, sd - 1.2))
    if tag > 0.02:
        d.rounded_rectangle([560 - 150 * tag, 830, 560 + 150 * tag, 920], 20, fill=HL, outline=OUT, width=6)
        d.text((560, 875), '+30 SEC', font=font(FONT_CAP, int(64 * tag)), fill=OUT, anchor='mm')
    overlay(img, '+30 SECONDS', ease_back(seg(tl, 0.5, 0.8)))
    return img

def s5(tl, frame, sd):        # LATER SUNRISES: a sleepy sun peeks up later each morning, pages flip into January
    img = MORN_SKY.copy()
    stages = [('DEC', 21, 7, 16), ('DEC', 28, 7, 19), ('JAN', 3, 7, 20)]
    k = min(2, int(seg(tl, 0.0, sd - 0.4) * 3))
    u = (seg(tl, 0.0, sd - 0.4) * 3) % 1.0 if k < 2 else seg(tl, (sd - 0.4) * 2 / 3, sd - 0.4)
    rise = ease_out(seg(u, 0.1, 0.9))
    sy = lerp(1120, 920 - 20 * k, rise)
    glow(img, 560, sy, 260, (255, 236, 190), 0.4 * rise)
    paste(img, SUNZ[boil(frame)], 560, sy, 0.8)
    img.alpha_composite(HILLS_DARK)
    m, dd, hh, mm = stages[k]
    calendar(img, 220, 600, m, dd, scale=0.85)
    clock(img, 870, 600, 70, hh, mm, f'{hh}:{mm:02d} AM')
    overlay(img, 'LATER SUNRISES', ease_back(seg(tl, 0.3, 0.6)), size=96)
    return img

def s6(tl, frame, sd):        # PAYOFF: the sun lingers over the village; windows glow; the Fuzz bounces
    img = DUSK_SKY.copy()
    sy = lerp(900, 870, ease(seg(tl, 0, sd)))
    dusk_scene(img, sy, frame, tl, glow_a=0.6)
    for (x, y) in ((150, 1004), (330, 976), (720, 982), (900, 1010)):
        glow(img, x, y, 70, (255, 220, 140), 0.35 + 0.1 * math.sin(tl * 3 + x))
    bounce = abs(math.sin(tl * 4.4)) * 26 * seg(tl, 0.3, 0.6)
    fuzz_pocket(img, 775, 905, frame, tl, bounce=bounce, s=0.36)
    for k in range(4):
        sparkle(img, 300 + k * 160, 640 + 30 * (k % 2), 22 * math.sin(math.pi * seg(tl, 0.4 + k * 0.12, 1.2 + k * 0.12)))
    overlay(img, 'LONGER EVENINGS', ease_back(seg(tl, 0.2, 0.5)), size=96)
    return camera(img, lerp(1.06, 1.0, ease(seg(tl, 0, 1.2))), 540, 900)

SCENES = [(B[i], B[i + 1], fn) for i, fn in enumerate([s1, s2, s3, s4, s5, s6])]
EP = Episode(NAME, SCENES, CHUNKS, DUR, END_TAG, loop=LOOP, hook=HOOK)

def audio_plan():
    import pf_audio as A
    sfx = [(A.rustle(0.4), 0.05, 0.45, 0.4), (A.wind(2.5), 0.1, 0.16, 0), (A.whoosh(0.6), 0.9, 0.3, -0.4),
           (A.whoosh(0.6), 1.6, 0.3, -0.4), (A.sparkles(), 2.6, 0.3, -0.3), (A.pop(), starts[1] + 0.3, 0.35, 0)]
    for k in range(9):
        sfx.append((A.tick(900 + k * 40, 0.05, 0.4), B[1] + 0.1 + k * 0.2, 0.3, -0.5 + k * 0.12))
    sfx += [(A.chime(880.0), B[1] + 2.05, 0.3, 0)]
    sfx += [(A.whoosh(0.5), B[2] + 0.05, 0.35, -0.3), (A.chime(659.3), B[2] + 0.4, 0.3, 0)]
    for k in range(6):
        sfx.append((A.tick(1300, 0.04, 0.35), B[3] + 0.4 + k * 0.5, 0.3, 0.3))
    sfx += [(A.whoosh(1.0), B[3] + 0.4, 0.3, 0), (A.pop(), B[4] - 0.8, 0.4, 0.2)]
    for k in range(3):
        sfx.append((A.whoosh(0.4), B[4] + k * (B[5] - B[4] - 0.4) / 3, 0.25, -0.3))
    sfx += [(A.chime(1046.5), B[5] + 0.3, 0.3, 0), (A.pop(), B[5] + 0.5, 0.45, 0.3), (A.sparkles(), B[5] + 0.5, 0.3, 0)]
    cues = [(f'/home/claude/eps/{NAME}_vo_{i}.wav', s) for i, s in enumerate(starts)]
    return cues, sfx

if __name__ == '__main__':
    if sys.argv[1] == 'audio':
        import pf_audio as A
        cues, sfx = audio_plan()
        A.build(DUR, cues, sfx, f'/home/claude/eps/{NAME}/audio.wav', style=STYLE, loop=LOOP)
        print('audio ok')
    elif sys.argv[1] == 'preview' and 'LAST' in sys.argv[2]:
        EP.main([sys.argv[0], 'preview', sys.argv[2].replace('LAST', f'{DUR - 1 / FPS:.3f}')])
    else:
        EP.main(sys.argv)

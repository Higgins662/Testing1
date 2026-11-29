"""Ep 45 Shell Included (loop): Jingophrys tanogogo, one of five new horned frogs from Arunachal Pradesh, swallows land
snails whole; a 3D X-ray (micro-CT) scan showed whole shells in its gut (Garg et al., Royal Society Open Science,
Nov 11 2026; BBC / GS Times coverage)."""
import sys, math, random
from PIL import Image, ImageDraw
from pf import *

NAME = 'ep45'
STYLE = 'ambient'
FORMAT = 'loop'
LOOP = FORMAT == 'loop'
lines, durs, starts, DUR = timeline(NAME, first=0.15, gap=0.24, gaps={0: 0.1, 1: 0.3, 2: 0.3, 3: 0.3, 5: 0.3, 6: 0.2},
                                    tail=0.42 if LOOP else 2.3)
CHUNKS = chunks_from(lines, durs, starts, DUR, emph={0: ['SNAILS', 'WHOLE.'], 1: ['SHELL'], 2: ['FIVE'], 3: ['3D', 'X-RAY'],
                                                    4: ['FIRST'], 5: ['SNAIL-EATING'], 6: ['HOW', 'OFTEN?'], 7: ['KNOW:']})
END_TAG = DUR + 99 if LOOP else starts[-1] + durs[-1] + 0.52
HOOK = 'SWALLOWS SNAILS WHOLE'

FROG = (138, 104, 70)
FROG_D = (100, 74, 50)
FROG_L = (196, 160, 112)
BELLY = (226, 204, 160)
MOSS = (98, 140, 84)
MOSS_D = (70, 108, 64)
SHELL = (214, 150, 80)
SHELL_D = (160, 100, 50)
SNAILB = (196, 178, 150)
DENIM = (82, 112, 160)
DENIM_D = (62, 88, 132)
STITCH = (232, 164, 84)
XRAY = (40, 70, 110)
XRAY_L = (150, 220, 255)

def overlay(img, text, u, y=270, size=104):
    if u <= 0.02: return
    ImageDraw.Draw(img).text((540, y), text, font=font(FONT_CAP, int(size * u)), fill=HL,
                             anchor='mm', stroke_width=11, stroke_fill=OUT)

# ------------------------------------------------------------ backgrounds
def _forest():
    img = bg_canvas([(0, (150, 180, 168)), (0.45, (198, 214, 196)), (0.62, (180, 200, 170)), (1, (86, 96, 66))],
                    glows=[(760, 520, 600, (250, 246, 220), 0.55)])
    def fn(pen):
        for k, x in enumerate((-30, 190, 880, 1090)):                    # misty trunks
            pen.poly([(x - 50, 1500), (x - 30, 200), (x + 30, 180), (x + 60, 1500)], (128 + k * 5, 140, 134), w=5, amp=2)
        for k in range(10):                                                # ferns
            x = 20 + k * 120
            pen.ell(x, 1240 + 24 * math.sin(k * 1.9), 120, 54, fill=(MOSS_D if k % 2 else MOSS), w=4, amp=2)
        pen.poly([(-20, 1250), (1100, 1230), (1100, 1940), (-20, 1940)], (92, 82, 58), w=6, amp=1.5)   # forest floor
        for k in range(18):                                                # fallen leaves
            x = (k * 131) % 1080; y = 1290 + (k * 61) % 520
            pen.ell(x, y, 26, 11, rot=(k * 37) % 180, fill=(150 + (k % 3) * 20, 110, 60), w=3, amp=0.5)
        pen.poly([(150, 1210), (230, 1120), (540, 1100), (860, 1130), (940, 1220), (880, 1280), (190, 1290)], MOSS, w=6, amp=2.5)
    return make_sprite(W, H, fn, seed=3, base=img)
FOREST = _forest()

def _ridges():
    img = bg_canvas([(0, (170, 196, 214)), (0.5, (214, 224, 218)), (1, (120, 150, 120))],
                    glows=[(540, 500, 500, (255, 250, 230), 0.5)])
    def fn(pen):
        pen.poly([(-20, 900), (180, 520), (330, 700), (520, 430), (700, 680), (880, 480), (1100, 760), (1100, 1500), (-20, 1500)],
                 (150, 170, 178), w=5, amp=2.5)
        for x, y in ((180, 520), (520, 430), (880, 480)):                 # snowcaps
            pen.poly([(x - 60, y + 80), (x, y), (x + 60, y + 80), (x + 20, y + 70), (x - 20, y + 86)], (250, 250, 252), w=4, amp=1)
        pen.poly([(-20, 1100), (240, 900), (460, 1020), (700, 880), (900, 1010), (1100, 920), (1100, 1940), (-20, 1940)],
                 (96, 140, 96), w=6, amp=2)
        pen.poly([(-20, 1300), (300, 1180), (620, 1260), (1100, 1170), (1100, 1940), (-20, 1940)], (76, 114, 76), w=6, amp=2)
    return make_sprite(W, H, fn, seed=5, base=img)
RIDGES = _ridges()
LAB = downsample(bg_canvas([(0, (30, 40, 70)), (1, (16, 22, 44))], glows=[(540, 820, 600, (60, 110, 170), 0.6)]), W, H)
CARD_BG = downsample(bg_canvas([(0, (226, 236, 214)), (1, (190, 210, 176))], glows=[(540, 800, 620, (255, 252, 230), 0.6)]), W, H)

# ------------------------------------------------------------ sprites
FW, FH = 460, 360            # frog canvas, side view facing right, feet on y~330

def frog(pen, mouth='shut', xray=False):
    body = FROG if not xray else XRAY
    out = OUT if not xray else XRAY_L
    pen.ell(200, 236, 150, 100, fill=body, outline=out, w=6)                       # body
    if not xray:
        pen.ell(220, 280, 110, 50, fill=BELLY, outline=None, amp=1)
        for k, (x, y) in enumerate(((130, 190), (190, 170), (250, 200), (150, 250))):
            pen.dot(x, y, 12, FROG_D)
    pen.poly([(80, 300), (40, 330), (150, 334), (170, 290)], body, outline=out, w=5)  # back leg
    pen.poly([(300, 300), (290, 334), (350, 334), (330, 296)], body, outline=out, w=5)  # front leg
    pen.ell(330, 170, 92, 72, fill=body, outline=out, w=6)                          # head
    pen.ell(328, 110, 36, 30, fill=body, outline=out, w=5)                          # eye bump
    pen.poly([(306, 98), (318, 50), (342, 96)], FROG_L if not xray else XRAY, outline=out, w=4)   # eyelid horn
    if not xray:
        pen.dot(334, 112, 17, (30, 24, 20)); pen.dot(339, 106, 6, (255, 255, 255))
        pen.line([(300, 146), (360, 140)], FROG_D, 3, amp=0.4)
    if mouth == 'open':
        pen.poly([(330, 180), (430, 150), (440, 196), (340, 214)], (180, 80, 90), outline=out, w=5)
        pen.poly([(330, 180), (440, 196), (420, 236), (330, 226)], body, outline=out, w=5)
    else:
        pen.line([(330, 196), (380, 190), (418, 176)], out, 5, amp=0.4)
FROG_S = [make_sprite(FW, FH, frog, seed=s) for s in (1, 2, 3)]
FROG_O = [make_sprite(FW, FH, lambda p: frog(p, 'open'), seed=s) for s in (1, 2, 3)]
FROG_X = [make_sprite(FW, FH, lambda p: frog(p, 'shut', True), seed=s) for s in (1, 2, 3)]

def shell_draw(pen, cx, cy, r, col=SHELL, dark=SHELL_D, w=5):
    pen.ell(cx, cy, r, r * 0.92, fill=col, w=w)
    pts = [(cx + r * 0.85 * (1 - a / 14) * math.cos(a), cy + r * 0.8 * (1 - a / 14) * math.sin(a)) for a in [i * 0.25 for i in range(52)]]
    pen.line(pts, dark, 5, amp=0.4)

def snail(pen):              # canvas 240x170, facing left, foot on y~150
    pen.poly([(10, 150), (30, 110), (70, 104), (220, 120), (232, 150)], SNAILB, w=5, amp=1)
    pen.line([(40, 110), (20, 60)], OUT, 4); pen.line([(56, 106), (52, 56)], OUT, 4)
    pen.dot(20, 58, 7, OUT); pen.dot(52, 54, 7, OUT)
    shell_draw(pen, 145, 90, 62)
SNAIL = [make_sprite(240, 170, snail, seed=s) for s in (1, 2, 3)]

def pocket(pen):             # canvas 300x260
    shape = [(20, 40), (280, 40), (272, 190), (150, 246), (28, 190)]
    pen.poly(shape, DENIM, w=5)
    pen.line([(20, 66), (280, 66)], DENIM_D, 4, amp=0.5)
    inner = [(42, 84), (258, 84), (252, 180), (150, 224), (48, 180), (42, 84)]
    for i in range(len(inner) - 1):
        (x0, y0), (x1, y1) = inner[i], inner[i + 1]
        n = int(math.hypot(x1 - x0, y1 - y0) / 18)
        for k in range(0, n, 2):
            pen.line([(lerp(x0, x1, k / n), lerp(y0, y1, k / n)), (lerp(x0, x1, (k + 1) / n), lerp(y0, y1, (k + 1) / n))], STITCH, 3.5, amp=0.2)
POCKET = [make_sprite(300, 260, pocket, seed=s) for s in (1, 2, 3)]
FUZZ = fuzz_sprites('happy')
FUZZ_W = fuzz_sprites('shock')

def fern(pen):               # canvas 300x520, a fern frond the pocket hangs on
    pen.line([(150, 520), (160, 300), (140, 40)], MOSS_D, 10, amp=1.5)
    for k in range(9):
        y = 80 + k * 50
        for s in (-1, 1):
            pen.ell(150 + s * (60 - k * 2), y, 56 - k * 2, 16, rot=-s * 25, fill=MOSS, w=3, amp=1)
FERN = make_sprite(300, 520, fern, seed=2)

def pin(pen):                # canvas 120x160
    pen.poly([(60, 150), (14, 64), (30, 20), (90, 20), (106, 64)], (226, 80, 90), w=5)
    pen.dot(60, 58, 18, (252, 248, 236))
PIN = make_sprite(120, 160, pin, seed=1)

def fuzz_pocket(img, x, y, tl, frame, shock=False, peek=1.0):
    paste(img, (FUZZ_W if shock else FUZZ)[boil(frame)], x, y - 60 * peek + 6 * math.sin(tl * 5), 0.5)
    paste(img, POCKET[boil(frame)], x, y + 40, 0.75)

# ------------------------------------------------------------ the loop pose
FX, FY, FS = 430, 1080, 1.35                 # the frog on the mossy log
LIP = FX + (430 - FW / 2) * FS               # x of the frog's lips on screen
SNY = FY + (196 - FH / 2) * FS

def hook_state(p):
    """p: seconds from frame 0 (p<0 = the approach in the last scene, p>0 = the first scene).
    returns snail x (None if swallowed), snail scale, mouth open?, belly lump 0..1"""
    if p <= 0:
        x = LIP + 30 + 260 * ease(seg(-p, 0, 2.6))           # crawls in from the right, reaching the lips at p = 0
        return x, 0.95, p > -0.7, 0.0
    u = seg(p, 0, 0.32)
    if u < 1:
        return LIP + 30 - 170 * ease_in(u), 0.95 * (1 - 0.5 * u), True, 0.0
    return None, 0, p < 0.42, ease_out(seg(p, 0.4, 1.0)) * (1 - 0.25 * seg(p, 2.0, 3.5))

def draw_hook_scene(img, p, frame, fuzz_shock=False):
    paste(img, FERN, 870, 760, 1.0)
    fuzz_pocket(img, 860, 640, max(p, 0), frame, shock=fuzz_shock)
    sx, ss, op, lump = hook_state(p)
    front = p <= 0.12
    if sx is not None and not front:
        paste(img, SNAIL[boil(frame)], sx + 70 * ss, SNY + 10, ss)
    paste(img, (FROG_O if op else FROG_S)[boil(frame)], FX, FY, FS)
    if sx is not None and front:
        paste(img, SNAIL[boil(frame)], sx + 70 * ss, SNY + 10, ss)
    if lump > 0.02:                                                # the shell-shaped lump in its belly
        d = ImageDraw.Draw(img)
        bx, by, r = FX + (230 - FW / 2) * FS, FY + (262 - FH / 2) * FS, 46 * lump
        d.ellipse([bx - r, by - r * 0.9, bx + r, by + r * 0.9], fill=(170, 130, 90), outline=OUT, width=5)
        d.arc([bx - r * 0.55, by - r * 0.5, bx + r * 0.55, by + r * 0.5], 0, 300, fill=OUT, width=4)

# ------------------------------------------------------------ scenes
B = [0, starts[2] - 0.12, starts[3] - 0.12, starts[4] - 0.12, starts[6] - 0.12, DUR]
ZOOM = 1.08

def s1(tl, frame, sd):        # HOOK: mid-gulp on frame 0, the shell lump settles into its belly
    img = FOREST.copy()
    draw_hook_scene(img, tl, frame, fuzz_shock=0.3 < tl < 1.6)
    if 1.3 < tl < 2.6:
        sparkle(img, FX + 20, FY + 20, 22 * math.sin(math.pi * seg(tl, 1.3, 2.6)))
    return camera(img, lerp(ZOOM, 1.0, ease(seg(tl, 0.6, sd))), 520, 1000)

def s2(tl, frame, sd):        # 5 NEW FROGS on misty ridges, map pin on the eastern Himalayas
    img = RIDGES.copy()
    spots = [(170, 1000), (360, 1110), (560, 980), (760, 1090), (930, 990)]
    for k, (x, y) in enumerate(spots):
        u = ease_back(seg(tl, 0.25 + k * 0.32, 0.6 + k * 0.32), 2.0)
        if u > 0.02:
            paste(img, FROG_S[boil(frame, off=k)], x, y - 40 * u + 6 * math.sin(tl * 4 + k), 0.42 * u, flip=k % 2 == 1)
    pu = seg(tl, 2.2, 2.7)
    if pu > 0:
        paste(img, PIN, 760, lerp(300, 560, ease_out(pu)), 1.0)
        if pu >= 1:
            ImageDraw.Draw(img).text((760, 690), 'EASTERN HIMALAYAS', font=font(FONT_CAP, 50), fill=(252, 248, 236),
                                     anchor='mm', stroke_width=7, stroke_fill=OUT)
    overlay(img, '5 NEW FROGS', ease_back(seg(tl, 0.2, 0.5)))
    return img

def s3(tl, frame, sd):        # 3D X-RAY: a glowing ring slides over the frog and shows the shells inside
    img = LAB.copy()
    cx, cy, sc = 540, 900, 1.7
    ring = lerp(1150, -200, ease(seg(tl, 0.3, 2.6)))
    paste(img, FROG_S[boil(frame)], cx, cy, sc)
    xr = FROG_X[boil(frame)]
    lay = Image.new('RGBA', img.size, (0, 0, 0, 0))
    paste(lay, xr, cx, cy, sc)
    d = ImageDraw.Draw(lay)
    bx, by = cx + (225 - FW / 2) * sc, cy + (250 - FH / 2) * sc
    for k, (ox, oy, r) in enumerate(((-40, 10, 40), (40, -14, 32))):    # whole shells inside
        x, y = bx + ox, by + oy
        d.ellipse([x - r, y - r * 0.92, x + r, y + r * 0.92], fill=(230, 250, 255), outline=XRAY_L, width=5)
        pts = [(x + r * 0.85 * (1 - a / 14) * math.cos(a), y + r * 0.8 * (1 - a / 14) * math.sin(a)) for a in [i * 0.25 for i in range(52)]]
        d.line(pts, fill=XRAY, width=4)
    mask = Image.new('L', img.size, 0)
    ImageDraw.Draw(mask).rectangle([min(ring, W), 0, W, H], fill=255)            # x-ray shows where the ring has passed
    lay.putalpha(Image.composite(lay.getchannel('A'), Image.new('L', img.size, 0), mask))
    img.alpha_composite(lay)
    dd = ImageDraw.Draw(img)
    if -150 < ring < 1100:
        glow(img, ring, cy, 260, (120, 220, 255), 0.5)
        dd.ellipse([ring - 50, cy - 380, ring + 50, cy + 380], outline=XRAY_L, width=14)
        dd.ellipse([ring - 50, cy - 380, ring + 50, cy + 380], outline=(255, 255, 255), width=4)
    if tl > 2.7:
        for k in range(2):
            sparkle(img, bx + (-40, 40)[k], by - 60, 24 * math.sin(math.pi * seg(tl, 2.7 + k * 0.3, 3.6 + k * 0.3)))
    overlay(img, '3D X-RAY', ease_back(seg(tl, 0.2, 0.5)))
    if tl > 2.6:
        overlay(img, 'SHELLS INSIDE', ease_back(seg(tl, 2.6, 2.9)), y=420, size=76)
    return img

def s4(tl, frame, sd):        # FIRST IN INDIA, then the name card flips up; the Fuzz bounces
    img = CARD_BG.copy()
    paste(img, FROG_S[boil(frame)], 330, 1060, 1.0)
    d = ImageDraw.Draw(img)
    t_name = starts[5] - B[3]
    ru = ease_back(seg(tl, 0.3, 0.7), 1.6)
    if ru > 0.02:                                                    # ribbon
        w = 300 * ru
        d.polygon([(700 - w, 560), (700 + w, 560), (700 + w - 30, 620), (700 + w, 680), (700 - w, 680), (700 - w + 30, 620)],
                  fill=(226, 80, 90), outline=OUT)
        d.text((700, 620), 'SNAIL EATER', font=font(FONT_CAP, int(58 * ru)), fill=(252, 248, 236), anchor='mm',
               stroke_width=6, stroke_fill=OUT)
    cu = seg(tl, t_name, t_name + 0.5)
    if cu > 0:                                                       # the name card flips up
        h = 150 * abs(math.cos(math.pi * (1 - ease(cu)) / 2)) if cu < 1 else 150
        d.rounded_rectangle([140, 780 - h, 940, 780 + h], 24, fill=(252, 248, 236), outline=OUT, width=7)
        if cu > 0.6:
            d.text((540, 730), 'SNAIL-EATING', font=font(FONT_CAP, 78), fill=SHELL_D, anchor='mm', stroke_width=5, stroke_fill=OUT)
            d.text((540, 830), 'HORNED FROG', font=font(FONT_CAP, 78), fill=MOSS_D, anchor='mm', stroke_width=5, stroke_fill=OUT)
    bounce = abs(math.sin(tl * 4.4)) * 40 * seg(tl, t_name, t_name + 0.3)
    fuzz_pocket(img, 800, 1110 - bounce, tl, frame, peek=ease_back(seg(tl, 0.0, 0.5)))
    overlay(img, 'FIRST IN INDIA', ease_back(seg(tl, 0.25, 0.55)), size=96)
    return img

def s5(tl, frame, sd):        # HOW OFTEN? a question mark, then back to the log as a fresh snail crawls in (loop)
    img = FOREST.copy()
    p = tl - sd                                                      # reaches 0 at the final frame
    draw_hook_scene(img, p, frame)
    qa = ease_back(seg(tl, 0.2, 0.5)) * (1 - ease(seg(tl, sd - 1.4, sd - 0.9)))
    if qa > 0.02:
        ImageDraw.Draw(img).text((FX + 60, FY - 300 + 10 * math.sin(tl * 3)), '?', font=font(FONT_CAP, int(200 * qa)),
                                 fill=HL, anchor='mm', stroke_width=12, stroke_fill=OUT)
    if tl < sd - 0.9:
        overlay(img, 'HOW OFTEN?', ease_back(seg(tl, 0.25, 0.55)) * (1 - ease(seg(tl, sd - 1.4, sd - 0.9))))
    return camera(img, lerp(1.0, ZOOM, ease(seg(tl, 0.0, sd))), 520, 1000)

SCENES = [(B[i], B[i + 1], fn) for i, fn in enumerate([s1, s2, s3, s4, s5])]
EP = Episode(NAME, SCENES, CHUNKS, DUR, END_TAG, loop=LOOP, hook=HOOK)

def audio_plan():
    import pf_audio as A
    sfx = [(A.slurp(), 0.05, 0.6, 0.2), (A.thud(), 0.42, 0.35, 0), (A.boing(), 0.9, 0.3, 0), (A.rustle(0.3), 1.4, 0.4, 0.5)]
    sfx += [(A.wind(2.0), B[1], 0.25, 0)] + [(A.pop(), B[1] + 0.3 + k * 0.32, 0.45, -0.6 + 0.3 * k) for k in range(5)]
    sfx += [(A.whoosh(0.4, False), B[1] + 2.2, 0.4, 0.4), (A.tick(900, 0.06, 0.5), B[1] + 2.65, 0.4, 0.4)]
    sfx += [(A.whoosh(2.0), B[2] + 0.3, 0.35, 0), (A.tick(1300, 0.05, 0.4), B[2] + 1.2, 0.3, 0),
            (A.tick(1300, 0.05, 0.4), B[2] + 1.8, 0.3, 0), (A.chime(1046.5), B[2] + 2.7, 0.35, 0), (A.sparkles(), B[2] + 2.8, 0.3, 0)]
    sfx += [(A.stamp(), B[3] + 0.35, 0.45, 0.2), (A.sparkles(), B[3] + 0.6, 0.3, 0.2),
            (A.whoosh(0.4), starts[5] - 0.05, 0.4, 0), (A.pop(), starts[5] + 0.3, 0.45, 0.4)]
    sfx += [(A.tick(700, 0.06, 0.5), B[4] + 0.3, 0.35, 0), (A.boing(), B[4] + 0.35, 0.3, 0), (A.rustle(0.6), DUR - 2.4, 0.4, 0.5),
            (A.rustle(0.4), DUR - 1.2, 0.4, 0.4)]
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

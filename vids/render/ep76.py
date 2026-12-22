"""Ep 76 Who Looks First (daily run Dec 22, 2026): template v2 standard, Fenrir, ambient, for Dec 27.
68 dogs and 65 cats (University of Naples Federico II; Di Lucrezia & Scandurra, Applied Animal Behaviour Science 2026,
doi 10.1016/j.applanim.2026.107226) first pushed a loose clear container off a snack, then faced the same container
fastened in place for 60 seconds with their caregiver present. Both species kept trying ("marked persistence") and showed
comparable stress; both went to and touched their caregiver after stress signs. Dogs looked at their caregiver
"significantly sooner than cats" and spent "more than twice as much time overall gazing" at them (ScienceAlert, Dec 16, 2026;
The Herald Business, Dec 8; National Geographic Polska, Dec 16). Cats looked too, just less."""
import sys, math, random
from PIL import Image, ImageDraw
from pf import *

NAME = 'ep76'
STYLE = 'ambient'
FORMAT = 'standard'
LOOP = FORMAT == 'loop'
lines, durs, starts, DUR = timeline(NAME, first=0.15, tail=0.42 if LOOP else 2.5)
CHUNKS = chunks_from(lines, durs, starts, DUR, emph={0: ['DOG', 'CAT', 'LOCKED', 'FIRST?'], 1: ['68', 'DOGS', '65', 'CATS.'],
                                                    2: ['SLIDES', 'EASY'], 3: ['STUCK', 'TIGHT.'],
                                                    4: ['BUT', 'BOTH', 'HARD,', 'STRESSED.'], 5: ['BOTH', 'COMFORT.'],
                                                    6: ['LOOK.', 'CATS', 'TOO.'], 7: ['DOGS', 'SOONER,', 'TWICE']})
def split_chunk(chunks, i, head, frac):  # long lines: two short captions, so they never cover the art
    c = chunks[i]; tail = c['text'][len(head):].strip(); at = c['vd'] * frac
    a = dict(c, text=head, t1=c['vs'] + at - 0.04, vd=at - 0.1)
    b = dict(c, text=tail, t0=c['vs'] + at - 0.04, vs=c['vs'] + at, vd=c['vd'] - at)
    return chunks[:i] + [a, b] + chunks[i + 1:]
CHUNKS = split_chunk(CHUNKS, 6, 'The difference is the look.', .40)
CHUNKS = split_chunk(CHUNKS, 4, 'But both pets keep trying just as hard,', .55)
CHUNKS = split_chunk(CHUNKS, 0, 'A dog and a cat face a locked snack.', .58)
END_TAG = DUR + 99 if LOOP else starts[-1] + durs[-1] + 0.52
HOOK = 'WHO LOOKS FIRST?'
CORNER_FUZZ = 'shock'
SERIES = None

TAN, TAN_D, WHITE = (214, 158, 96), (170, 112, 62), (252, 244, 232)
GREY, GREY_D, GREY_L = (150, 150, 164), (104, 104, 122), (214, 214, 224)
JEAN, JEAN_D = (84, 118, 170), (60, 88, 136)
SLIP = (236, 150, 170)
BOXC, BOXO = (206, 232, 255, 95), (90, 130, 172)
BISC = (196, 136, 74)
FISH = (240, 150, 90)
SWEAT = (140, 200, 250)
PINKH = (240, 90, 120)

def overlay(img, text, u, y=270, size=104):
    if u <= 0.02: return
    ImageDraw.Draw(img).text((540, y), text, font=font(FONT_CAP, max(8, int(size * u))), fill=HL,
                             anchor='mm', stroke_width=11, stroke_fill=OUT)

def tag(img, x, y, text, col=(252, 246, 230), tcol=OUT, s=1.0):
    if s <= 0.02: return
    d = ImageDraw.Draw(img)
    f = font(FONT_CAP, max(8, int(46 * s)))
    w = d.textlength(text, font=f) + 50 * s
    d.rounded_rectangle([x - w / 2, y - 34 * s, x + w / 2, y + 34 * s], 14, fill=col, outline=OUT, width=5)
    d.text((x, y), text, font=f, fill=tcol, anchor='mm')

# ------------------------------------------------------------ backgrounds
FLOOR_Y = 800
def _room():
    img = bg_canvas([(0, (246, 222, 190)), (0.41, (238, 206, 170)), (0.42, (196, 140, 92)), (1, (164, 110, 70))],
                    glows=[(300, 420, 420, (255, 240, 205), 0.5)])
    def fn(pen):
        pen.poly(rrect(110, 170, 470, 560, 16), (186, 220, 240), w=8, amp=0.6)          # window
        pen.line([(290, 176), (290, 554)], (250, 244, 232), 10, amp=0.4)
        pen.line([(116, 365), (464, 365)], (250, 244, 232), 10, amp=0.4)
        for k in range(3):
            pen.ell(160 + k * 120, 250 + 20 * (k % 2), 46, 20, fill=(250, 252, 255), outline=None, amp=0.5)
        pen.poly([(-20, FLOOR_Y - 30), (1100, FLOOR_Y - 30), (1100, FLOOR_Y), (-20, FLOOR_Y)], (250, 236, 214), w=5, amp=0.5)
        for k in range(14):                                         # floorboards
            y = FLOOR_Y + 40 + k * k * 9
            pen.line([(-20, y), (1100, y)], (150, 100, 62), 4, amp=0.6)
        pen.ell(520, 1080, 520, 150, fill=(120, 170, 160), w=6, amp=1.2)              # rug
        pen.ell(520, 1080, 440, 110, fill=None, outline=(240, 220, 170), w=6, amp=1)
        pen.poly(rrect(620, 520, 760, 780, 12), (120, 150, 90), w=6, amp=0.6)           # potted plant
        for a in (-50, -20, 10, 40, 70):
            r = math.radians(a - 90)
            pen.ell(690 + 80 * math.cos(r), 470 + 70 * math.sin(r), 34, 70, rot=a, fill=(90, 170, 100), w=5, amp=0.5)
    return make_sprite(W, H, fn, seed=2, base=img)
ROOM = _room()

def _lab():
    img = bg_canvas([(0, (196, 224, 236)), (1, (232, 242, 236))], glows=[(540, 820, 600, (255, 255, 240), 0.5)])
    def fn(pen):
        pen.poly(rrect(70, 380, 1010, 1180, 30), (252, 250, 240), w=8, amp=0.8)         # clipboard
        pen.poly(rrect(420, 340, 660, 420, 16), (170, 176, 190), w=6, amp=0.4)
        for k in range(3):                                                         # pennant: green white red
            pen.poly([(820 + k * 50, 160), (870 + k * 50, 160), (870 + k * 50, 280), (820 + k * 50, 280)],
                     [(70, 160, 90), (250, 250, 250), (220, 60, 60)][k], w=5, amp=0.3)
    return make_sprite(W, H, fn, seed=3, base=img)
LAB = _lab()

def _panel(col):
    return downsample(bg_canvas([(0, col), (1, tuple(int(c * 0.82) for c in col))]), W // 2, H)
PANEL_D, PANEL_C = _panel((246, 214, 170)), _panel((206, 214, 240))

# ------------------------------------------------------------ sprites
def dog_body(pen):                                   # 380x400, sitting, facing right
    pen.line([(110, 330), (60, 300), (34, 236)], TAN_D, 26, amp=0.6)
    pen.ell(150, 300, 112, 92, fill=TAN, w=6)                                    # haunch
    pen.ell(220, 236, 98, 132, rot=-18, fill=TAN, w=6)                           # torso
    pen.ell(268, 230, 50, 82, rot=-12, fill=WHITE, outline=None)                 # chest
    for x in (238, 292):                                                          # front legs
        pen.poly(capsule(x, 250, x, 372, 24), TAN, w=5)
        pen.ell(x + 6, 384, 32, 16, fill=WHITE, w=5)
    pen.ell(126, 386, 56, 18, fill=TAN, w=5)
DOGB = [make_sprite(380, 400, dog_body, seed=s) for s in (1, 2, 3)]

def dog_head(mood):                                  # 280x240, facing right, pivot at center
    def fn(pen):
        pen.ell(118, 112, 82, 74, fill=TAN, w=6)
        pen.ell(196, 138, 60, 40, fill=WHITE, w=6)
        pen.ell(244, 124, 16, 13, fill=OUT, outline=None)
        pen.line([(232, 158), (206, 168), (186, 160)], OUT, 4, amp=0.3)
        if mood == 'up':
            pen.ell(140, 94, 26, 28, fill=(255, 255, 255), w=5, amp=0.3)
            pen.dot(150, 84, 15, OUT); pen.dot(155, 78, 5, (255, 255, 255)); pen.dot(144, 90, 3, (255, 255, 255))
            pen.line([(116, 58), (146, 50), (168, 60)], OUT, 5, amp=0.3)          # raised brow
        elif mood == 'stress':
            pen.line([(124, 96), (148, 88), (166, 98)], OUT, 6, amp=0.3)
            pen.line([(120, 66), (146, 72), (168, 64)], OUT, 5, amp=0.3)
        else:
            pen.ell(146, 98, 20, 22, fill=(255, 255, 255), w=5, amp=0.3)
            pen.dot(154, 102, 12, OUT); pen.dot(158, 97, 4, (255, 255, 255))
        pen.poly([(84, 60), (40, 92), (34, 178), (70, 192), (96, 120)], TAN_D, w=6, amp=0.6)   # floppy ear
    return fn
DOGH = {m: [make_sprite(280, 240, dog_head(m), seed=s) for s in (1, 2, 3)] for m in ('norm', 'up', 'stress')}

def cat_body(pen):                                   # 320x380, sitting, facing right
    pen.line([(90, 340), (40, 330), (26, 270), (54, 226)], GREY, 24, amp=0.6)
    pen.line([(90, 340), (40, 330), (26, 270), (54, 226)], OUT, 4, amp=0.6)
    pen.ell(150, 260, 98, 116, fill=GREY, w=6)
    pen.ell(196, 238, 44, 74, fill=GREY_L, outline=None)
    for k in range(4):                                                            # tabby stripes
        pen.line([(70 + k * 26, 178 + k * 6), (90 + k * 22, 212 + k * 4)], GREY_D, 7, amp=0.4)
    for x in (178, 222):
        pen.poly(capsule(x, 260, x, 352, 18), GREY, w=5)
        pen.ell(x + 4, 362, 24, 13, fill=GREY_L, w=5)
CATB = [make_sprite(320, 380, cat_body, seed=s) for s in (1, 2, 3)]

def cat_head(mood):                                  # 240x220, facing right, pivot at center
    def fn(pen):
        pen.poly([(64, 70), (70, 4), (118, 46)], GREY, w=6, amp=0.4)
        pen.poly([(128, 42), (170, 0), (182, 70)], GREY, w=6, amp=0.4)
        pen.poly([(78, 54), (78, 22), (102, 46)], (240, 170, 180), outline=None, amp=0.2)
        pen.ell(118, 118, 84, 72, fill=GREY, w=6)
        for k in range(3):
            pen.line([(98 + k * 18, 50), (100 + k * 18, 72)], GREY_D, 6, amp=0.3)
        pen.ell(170, 142, 34, 24, fill=GREY_L, outline=None)
        pen.poly([(186, 126), (202, 126), (194, 138)], (226, 130, 140), w=3, amp=0.2)
        pen.line([(194, 140), (186, 154), (172, 150)], OUT, 4, amp=0.2)
        for k in range(3):
            pen.line([(180, 146 + k * 8), (236, 136 + k * 14)], OUT, 2.5, amp=0.2)
        for ex in (112, 160):
            if mood == 'stress':
                pen.line([(ex - 16, 112), (ex, 104), (ex + 14, 112)], OUT, 6, amp=0.3); continue
            pen.ell(ex, 108, 17, 20, fill=(200, 230, 120), w=4, amp=0.3)
            dy = -8 if mood == 'up' else 0
            pen.poly([(ex + 3, 92 + dy), (ex + 8, 108 + dy), (ex + 3, 124 + dy), (ex - 2, 108 + dy)], OUT, outline=None, amp=0.1)
    return fn
CATH = {m: [make_sprite(240, 220, cat_head(m), seed=s) for s in (1, 2, 3)] for m in ('norm', 'up', 'stress')}

def paw(col):
    def fn(pen):                                     # 120x80
        pen.poly(capsule(18, 40, 90, 40, 22), col, w=5)
        for k in range(3):
            pen.line([(88, 28 + k * 12), (102, 30 + k * 10)], OUT, 3, amp=0.2)
    return fn
PAW_D = [make_sprite(120, 80, paw(WHITE), seed=s) for s in (1, 2, 3)]
PAW_C = [make_sprite(120, 80, paw(GREY_L), seed=s) for s in (1, 2, 3)]

def box(treat):
    def fn(pen):                                     # 280x230: clear container upside down over a snack
        pen.ell(140, 206, 130, 18, fill=(0, 0, 0, 40), outline=None, amp=0.3)
        if treat == 'bone':
            pen.poly(capsule(92, 168, 188, 168, 18), BISC, w=5)
            for x in (88, 192):
                pen.ell(x, 156, 18, 16, fill=BISC, w=5); pen.ell(x, 182, 18, 16, fill=BISC, w=5)
        else:
            pen.ell(130, 168, 48, 24, fill=FISH, w=5)
            pen.poly([(176, 168), (206, 146), (206, 190)], FISH, w=5)
            pen.dot(106, 162, 5, OUT)
        pen.poly(rrect(30, 40, 250, 206, 26), BOXC, outline=BOXO, w=6, amp=0.6)
        pen.line([(58, 64), (54, 160)], (255, 255, 255, 200), 12, amp=0.3)
        pen.line([(80, 60), (200, 60)], (255, 255, 255, 140), 6, amp=0.3)
    return fn
BOX_D = [make_sprite(280, 230, box('bone'), seed=s) for s in (1, 2, 3)]
BOX_C = [make_sprite(280, 230, box('fish'), seed=s) for s in (1, 2, 3)]
def bone(pen):                                       # 160x80 loose biscuit
    pen.poly(capsule(36, 40, 124, 40, 16), BISC, w=5)
    for x in (32, 128):
        pen.ell(x, 28, 16, 14, fill=BISC, w=5); pen.ell(x, 52, 16, 14, fill=BISC, w=5)
BONE = [make_sprite(160, 80, bone, seed=s) for s in (1, 2, 3)]
def clamp_spr(pen):                                  # 340x80 metal strap with bolts
    pen.poly(rrect(10, 18, 330, 62, 10), (150, 156, 170), w=5, amp=0.3)
    for x in (34, 306):
        pen.ell(x, 40, 14, 14, fill=(210, 214, 222), w=4, amp=0.2); pen.line([(x - 8, 40), (x + 8, 40)], OUT, 3, amp=0.1)
CLAMP = [make_sprite(340, 80, clamp_spr, seed=s) for s in (1, 2, 3)]
def padlock(pen):                                    # 150x180
    pen.line([(42, 84)] + ellpts(75, 74, 36, 46, a0=180, a1=360) + [(111, 84)], (150, 156, 170), 14, amp=0.3)
    pen.poly(rrect(20, 80, 130, 170, 14), (238, 184, 60), w=6, amp=0.4)
    pen.dot(75, 116, 12, OUT); pen.poly([(68, 118), (82, 118), (78, 148), (72, 148)], OUT, outline=None, amp=0.1)
LOCK = [make_sprite(150, 180, padlock, seed=s) for s in (1, 2, 3)]

def legs(pen):                                       # 320x1200: a person standing (knees down to slippers), facing left
    for x in (110, 214):
        pen.poly([(x - 52, -20), (x + 52, -20), (x + 46, 1080), (x - 46, 1080)], JEAN, w=6, amp=0.8)
        pen.line([(x + 30, 10), (x + 26, 1070)], JEAN_D, 4, amp=0.6)
        pen.poly(rrect(x - 96, 1060, x + 54, 1150, 40), SLIP, w=6, amp=0.8)
        for k in range(6):
            pen.dot(x - 80 + k * 24, 1066 + 8 * (k % 2), 14, (250, 200, 214))
LEGS = [make_sprite(320, 1200, legs, seed=s) for s in (1, 2, 3)]
LEGS_X, LEGS_Y = 930, 600                                  # sprite center; slippers land near y 1150
KNEE = (880, 330)                                          # where the pets look

def face_icon(kind):
    def fn(pen):                                     # 90x90 little roster faces
        if kind == 'dog':
            pen.ell(45, 50, 32, 30, fill=TAN, w=4); pen.ell(16, 44, 10, 22, fill=TAN_D, w=3); pen.ell(74, 44, 10, 22, fill=TAN_D, w=3)
            pen.ell(45, 62, 16, 11, fill=WHITE, w=3); pen.dot(45, 56, 5, OUT)
        else:
            pen.poly([(18, 34), (22, 4), (40, 24)], GREY, w=3, amp=0.2); pen.poly([(50, 24), (68, 4), (72, 34)], GREY, w=3, amp=0.2)
            pen.ell(45, 52, 32, 28, fill=GREY, w=4); pen.dot(45, 60, 4, (226, 130, 140))
        pen.dot(34, 46, 4, OUT); pen.dot(56, 46, 4, OUT)
    return fn
ICON_D = make_sprite(90, 90, face_icon('dog'), seed=4)
ICON_C = make_sprite(90, 90, face_icon('cat'), seed=5)
def heart(pen):
    pen.poly([(40, 72)] + [(40 + 16 * math.sin(a) ** 3 * 2.0, 36 - (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a)) * 2.0)
              for a in [i * 2 * math.pi / 40 for i in range(41)]], PINKH, w=4, amp=0.3)
HEART = make_sprite(80, 80, heart, seed=6)
def drop(pen):
    pen.poly([(30, 4), (50, 40), (46, 58), (30, 66), (14, 58), (10, 40)], SWEAT, w=4, amp=0.3)
DROP = make_sprite(60, 70, drop, seed=7)
FUZZ_H, FUZZ_W = fuzz_sprites('happy'), fuzz_sprites('shock')

# ------------------------------------------------------------ helpers
def draw_dog(img, frame, x, y, s=1.0, look=0.0, mood='norm', pawing=0.0, t=0.0, nose=0.0):
    """look 0..1 tips the head up toward the person; pawing 0..1 makes a front paw scrape; nose 0..1 dips toward the box"""
    paste(img, DOGB[boil(frame)], x, y, s)
    if pawing > 0:
        ph = math.sin(t * 13)
        paste(img, PAW_D[boil(frame, off=1)], x + (120 + 40 * ph * pawing) * s, y + (150 - 20 * abs(ph) * pawing) * s, s, rot=-20 * ph * pawing)
    hx, hy = x + (64 + 26 * nose) * s, y + (-140 + 60 * nose) * s
    rot = 28 * look - 22 * nose
    paste(img, DOGH[mood][boil(frame, off=2)], hx, hy, s, rot=rot)
    return hx + 40 * s, hy - 30 * s                          # eye-ish point

def draw_cat(img, frame, x, y, s=1.0, look=0.0, mood='norm', pawing=0.0, t=0.0, nose=0.0):
    paste(img, CATB[boil(frame)], x, y, s)
    if pawing > 0:
        ph = math.sin(t * 15 + 1)
        paste(img, PAW_C[boil(frame, off=1)], x + (100 + 44 * ph * pawing) * s, y + (110 - 24 * abs(ph) * pawing) * s, s, rot=-24 * ph * pawing)
    hx, hy = x + (54 + 22 * nose) * s, y + (-150 + 50 * nose) * s
    paste(img, CATH[mood][boil(frame, off=2)], hx, hy, s, rot=30 * look - 18 * nose)
    return hx + 40 * s, hy - 18 * s

def gaze(img, a, b, u, col=(255, 236, 120)):
    """dotted look-line from eye a to target b, drawn up to fraction u"""
    if u <= 0.02: return
    d = ImageDraw.Draw(img)
    n = 14
    for i in range(int(n * u) + 1):
        f = i / n
        px, py = lerp(a[0], b[0], f), lerp(a[1], b[1], f) - 60 * math.sin(math.pi * f)
        d.ellipse([px - 11, py - 11, px + 11, py + 11], fill=col, outline=OUT, width=3)

def bar(img, x, y, w, frac, col, label, h=56, inside=False):
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([x, y, x + w, y + h], 18, fill=(255, 255, 255, 200), outline=OUT, width=5)
    if frac > 0.01:
        d.rounded_rectangle([x + 6, y + 6, x + 6 + (w - 12) * frac, y + h - 6], 14, fill=col)
    if not label: return
    if inside:
        d.text((x + 22, y + h / 2), label, font=font(FONT_CAP, 38), fill=(252, 248, 240), anchor='lm', stroke_width=6, stroke_fill=OUT)
    else:
        d.text((x - 20, y + h / 2), label, font=font(FONT_CAP, 44), fill=(252, 248, 240), anchor='rm', stroke_width=7, stroke_fill=OUT)

def sweat(img, x, y, t, u=1.0):
    for k in range(2):
        f = (t * 1.6 + k * 0.5) % 1.0
        paste(img, DROP, x + 30 * k, y + 60 * f, 0.7, alpha=u * (1 - f))

def xmark(img, x, y, u):
    if u <= 0.02: return
    d = ImageDraw.Draw(img); r = 70 * u
    for a, b in (((-r, -r), (r, r)), ((-r, r), (r, -r))):
        d.line([(x + a[0], y + a[1]), (x + b[0], y + b[1])], fill=OUT, width=int(28 * u))
        d.line([(x + a[0], y + a[1]), (x + b[0], y + b[1])], fill=(230, 50, 50), width=int(18 * u))

DOG_P = (390, 1010)          # in the room: dog in front, cat behind
CAT_P = (650, 880)
DOGBOX = (600, 1120)
CATBOX = (820, 980)

def room_base(frame):
    img = ROOM.copy()
    paste(img, LEGS[boil(frame)], LEGS_X, LEGS_Y, 1.0)
    return img

# ------------------------------------------------------------ scenes
B = [0] + [starts[i] - 0.12 for i in range(1, len(starts))] + [DUR]

def s1(tl, frame, sd):        # FRAME ONE (payoff): the dog's head is already tipping up at the person; the cat keeps pawing
    img = room_base(frame)
    paste(img, BOX_C[boil(frame)], CATBOX[0], CATBOX[1] + 3 * math.sin(tl * 14), 0.75)
    draw_cat(img, frame, *CAT_P, 0.78, look=0.0, pawing=1.0, t=tl, nose=0.5)
    paste(img, BOX_D[boil(frame)], *DOGBOX, 0.95)
    lk = lerp(0.45, 1.0, ease(seg(tl, 0, 0.7)))
    eye = draw_dog(img, frame, *DOG_P, 1.0, look=lk, mood='up', t=tl)
    gaze(img, eye, KNEE, lerp(0.45, 1.0, ease(seg(tl, 0.0, 0.8))))
    q = ease_back(seg(tl, 1.4, 1.7))
    if q > 0.02:
        ImageDraw.Draw(img).text((560, 640), '?', font=font(FONT_CAP, int(150 * q)), fill=HL, anchor='mm', stroke_width=10, stroke_fill=OUT)
    return img

def s2(tl, frame, sd):        # THE TEST: 68 dogs and 65 cats fill a clipboard roster in Italy
    img = LAB.copy()
    tag(img, 845, 330, 'ITALY', s=ease_back(seg(tl, 0.1, 0.4)))
    nd = int(68 * ease(seg(tl, 0.2, 2.2))); nc = int(65 * ease(seg(tl, 1.2, 3.2)))
    for i in range(nd):
        r, c = divmod(i, 12)
        paste(img, ICON_D, 140 + c * 70, 480 + r * 50, 0.62)
    for i in range(nc):
        r, c = divmod(i, 12)
        paste(img, ICON_C, 140 + c * 70, 820 + r * 50, 0.62)
    d = ImageDraw.Draw(img)
    d.text((540, 450), f'{nd} DOGS', font=font(FONT_CAP, 64), fill=TAN_D, anchor='mm', stroke_width=6, stroke_fill=(255, 255, 255))
    if nc: d.text((540, 790), f'{nc} CATS', font=font(FONT_CAP, 64), fill=GREY_D, anchor='mm', stroke_width=6, stroke_fill=(255, 255, 255))
    overlay(img, 'THE TEST', ease_back(seg(tl, 0.1, 0.4)), y=210)
    return img

def s3(tl, frame, sd):        # EASY: the dog noses the loose box; it slides off and the biscuit is gone
    img = room_base(frame)
    push = ease(seg(tl, 0.3, 1.1))
    bx = DOGBOX[0] + 260 * push
    eat = seg(tl, 1.2, 2.0)
    if eat < 1:
        paste(img, BONE[boil(frame)], DOGBOX[0] + 10, DOGBOX[1] + 50, 0.9 * (1 - ease(eat)))
    paste(img, BOX_D[boil(frame)], bx, DOGBOX[1] - 30 * math.sin(math.pi * push), 0.95, rot=-14 * push)
    nose = math.sin(math.pi * seg(tl, 0.1, 1.2)) * 0.9 + 0.6 * math.sin(math.pi * eat)
    draw_dog(img, frame, *DOG_P, 1.0, nose=nose, mood='norm', t=tl)
    for j in range(3):
        sparkle(img, 560 + j * 70, 1060, 26 * math.sin(math.pi * seg(tl, 1.8 + j * 0.1, 2.5 + j * 0.1)))
    overlay(img, 'EASY!', ease_back(seg(tl, 1.1, 1.4)))
    return img

def s4(tl, frame, sd):        # LOCKED: a new biscuit, two straps bolt the box down, a padlock clicks on
    img = room_base(frame)
    paste(img, BOX_D[boil(frame)], *DOGBOX, 0.95)
    st = ease_back(seg(tl, 0.15, 0.45)); st2 = ease_back(seg(tl, 0.45, 0.75))
    if st > 0.02: paste(img, CLAMP[boil(frame)], DOGBOX[0], DOGBOX[1] - 40, 0.9 * st)
    if st2 > 0.02: paste(img, CLAMP[boil(frame)], DOGBOX[0], DOGBOX[1] + 40, 0.9 * st2)
    lk = ease_back(seg(tl, 0.8, 1.1))
    if lk > 0.02: paste(img, LOCK[boil(frame)], DOGBOX[0] + 130, DOGBOX[1] + 10, 0.8 * lk, rot=8 * math.sin(tl * 6))
    draw_dog(img, frame, *DOG_P, 1.0, nose=0.5 + 0.3 * math.sin(tl * 5), mood='norm', t=tl, pawing=seg(tl, 1.0, 1.4))
    overlay(img, 'LOCKED!', ease_back(seg(tl, 0.7, 1.0)))
    return img

def s5(tl, frame, sd):        # THE BUT: split screen, both paw away equally; effort and stress meters fill side by side
    img = Image.new('RGBA', (W, H))
    img.paste(PANEL_D, (0, 0)); img.paste(PANEL_C, (W // 2, 0))
    d = ImageDraw.Draw(img)
    d.line([(W // 2, 0), (W // 2, H)], fill=OUT, width=8)
    for cx, kind in ((270, 'dog'), (810, 'cat')):
        bxx, byy = cx + 130, 1080
        paste(img, (BOX_D if kind == 'dog' else BOX_C)[boil(frame)], bxx, byy, 0.75)
        paste(img, CLAMP[boil(frame)], bxx, byy - 30, 0.66); paste(img, LOCK[boil(frame)], bxx + 90, byy + 10, 0.55)
        stress = seg(tl, sd * 0.5, sd * 0.75)
        mood = 'stress' if stress > 0.3 else 'norm'
        if kind == 'dog':
            draw_dog(img, frame, cx - 60, 980, 0.88, nose=0.6, mood=mood, pawing=1.0, t=tl)
        else:
            draw_cat(img, frame, cx - 60, 980, 0.95, nose=0.6, mood=mood, pawing=1.0, t=tl)
        if stress > 0.3: sweat(img, cx + 40, 720, tl, clamp((stress - 0.3) * 3, 0, 1))
        bar(img, cx - 200, 450, 400, ease(seg(tl, 0.3, sd * 0.45)) * 0.9, (110, 200, 120), 'TRYING', h=60, inside=True)
        bar(img, cx - 200, 530, 400, ease(seg(tl, sd * 0.5, sd * 0.85)) * 0.8, (240, 120, 100), 'STRESS', h=60, inside=True)
    d.text((270, 640), 'DOG', font=font(FONT_CAP, 54), fill=(252, 248, 240), anchor='mm', stroke_width=7, stroke_fill=OUT)
    d.text((810, 640), 'CAT', font=font(FONT_CAP, 54), fill=(252, 248, 240), anchor='mm', stroke_width=7, stroke_fill=OUT)
    if tl < sd * 0.5:
        overlay(img, 'BOTH KEEP TRYING', ease_back(seg(tl, 0.1, 0.4)), y=330, size=90)
    else:
        overlay(img, 'BOTH STRESSED', ease_back(seg(tl, sd * 0.5, sd * 0.5 + 0.3)), y=330, size=96)
    return img

def s6(tl, frame, sd):        # COMFORT: both walk over to their person; the dog leans on a shin, the cat rubs a slipper
    img = room_base(frame)
    w = ease(seg(tl, 0.1, 1.4))
    bob = 10 * abs(math.sin(tl * 9)) * (1 - w)
    cx, cy = lerp(CAT_P[0], 690, w), lerp(CAT_P[1], 1030, w)
    dx, dy = lerp(DOG_P[0], 640, w), lerp(DOG_P[1], 1120, w)
    paste(img, BOX_D[boil(frame)], 230, 1180, 0.8)
    paste(img, CLAMP[boil(frame)], 230, 1150, 0.7)
    draw_cat(img, frame, cx, cy - bob, 0.78, look=0.3 * w, mood='norm', t=tl)
    draw_dog(img, frame, dx, dy - bob, 0.92, look=0.2 * w, mood='norm', t=tl)
    for k in range(3):
        u = seg(tl, 1.4 + k * 0.3, 2.4 + k * 0.3)
        if 0 < u < 1:
            paste(img, HEART, 760 + 50 * k, 760 - 260 * u, 0.9, alpha=1 - u)
    overlay(img, 'COMFORT, PLEASE', ease_back(seg(tl, 0.9, 1.2)), size=96)
    return img

def s7(tl, frame, sd):        # CATS LOOK TOO: the cat glances up briefly; a short look-timer
    img = room_base(frame)
    paste(img, BOX_C[boil(frame)], 700, 1130, 1.0)
    paste(img, CLAMP[boil(frame)], 700, 1100, 0.9)
    glance = math.sin(math.pi * seg(tl, 1.1, 2.1))
    eye = draw_cat(img, frame, 460, 1010, 1.15, look=glance, mood='up' if glance > 0.3 else 'norm',
                   pawing=1.0 - glance, t=tl, nose=0.5 * (1 - glance))
    gaze(img, eye, KNEE, glance, col=(200, 230, 255))
    bar(img, 300, 500, 620, 0.32 * ease(seg(tl, 1.1, 2.1)), (150, 190, 240), 'CAT')
    overlay(img, 'THE LOOK', ease_back(seg(tl, 0.1, 0.4)), y=270) if tl < 1.0 else overlay(img, 'CATS LOOK TOO', ease_back(seg(tl, 1.0, 1.3)), y=270, size=96)
    return img

def s_last(tl, frame, sd):    # PAYOFF: the dog stares up long and soon; its look-bar runs past twice the cat's; the Fuzz grins
    img = room_base(frame)
    paste(img, BOX_D[boil(frame)], 660, 1150, 0.95)
    paste(img, CLAMP[boil(frame)], 660, 1120, 0.85)
    lk = ease(seg(tl, 0.05, 0.45))
    eye = draw_dog(img, frame, 420, 1010, 1.15, look=lk, mood='up', t=tl)
    gaze(img, eye, KNEE, ease(seg(tl, 0.1, 0.8)))
    for k in range(3):
        u = seg(tl, 0.9 + k * 0.35, 2.0 + k * 0.35)
        if 0 < u < 1: paste(img, HEART, 640 + 40 * k, 620 - 160 * u, 0.7, alpha=1 - u)
    bar(img, 300, 470, 620, 0.32, (150, 190, 240), 'CAT')
    g = ease(seg(tl, 0.3, 2.0)) * 0.86
    bar(img, 300, 560, 620, g, (240, 190, 80), 'DOG')
    if g > 0.75:
        tag(img, 820, 680, '2X+', col=HL, s=ease_back(seg(tl, 1.9, 2.2)))
    f = ease_back(seg(tl, 2.1, 2.5))
    if f > 0.02:
        paste(img, (FUZZ_W if tl < 2.8 else FUZZ_H)[boil(frame)], 160, lerp(1250, 1040, f) - 10 * abs(math.sin(tl * 6)), 0.62)
    overlay(img, 'DOGS LOOK FIRST', ease_back(seg(tl, 0.1, 0.4)), y=270, size=96)
    return img

FNS = [s1, s2, s3, s4, s5, s6, s7, s_last]
SCENES = [(B[i], B[i + 1], fn) for i, fn in enumerate(FNS)]
EP = Episode(NAME, SCENES, CHUNKS, DUR, END_TAG, loop=LOOP, hook=HOOK, series=SERIES, corner_fuzz=CORNER_FUZZ)

def audio_plan():
    import pf_audio as A
    sfx = [(A.scribble(), 0.2, 0.25, 0.3), (A.pop(), 1.45, 0.3, 0.1)]
    sfx += [(A.whoosh(0.6), B[1], 0.3, 0)] + [(A.pop(), B[1] + 0.3 + k * 0.28, 0.18, -0.4 + k * 0.1) for k in range(8)]
    sfx += [(A.whoosh(0.5), B[2] + 0.4, 0.3, 0.2), (A.slurp(), B[2] + 1.3, 0.3, 0), (A.sparkles(), B[2] + 1.8, 0.25, 0)]
    sfx += [(A.thud(), B[3] + 0.2, 0.4, 0), (A.thud(), B[3] + 0.5, 0.35, 0), (A.tick(1200, 0.08, 0.6), B[3] + 0.85, 0.35, 0.3)]
    sfx += [(A.rustle(), B[4] + 0.2, 0.25, -0.3), (A.rustle(), B[4] + 1.2, 0.25, 0.3), (A.boing(), B[4] + 2.0, 0.2, 0)]
    sfx += [(A.whoosh(0.7), B[5] + 0.1, 0.3, 0), (A.chime(), B[5] + 1.4, 0.3, 0.2)]
    sfx += [(A.flutter(), B[6] + 1.1, 0.2, 0), (A.tick(1500, 0.06, 0.4), B[6] + 1.2, 0.2, 0)]
    sfx += [(A.sparkles(), B[7] + 0.5, 0.3, 0), (A.chime(), B[7] + 2.0, 0.3, 0.2), (A.pop(), B[7] + 2.2, 0.3, -0.3)]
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

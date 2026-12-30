"""Ep 85 Won't Snap in Half (daily run Dec 30, 2026, for National Spaghetti Day, Jan 4): dry spaghetti, template v2 standard.
MIT News (Aug 13, 2018) on Heisser, Patil, Stoop, Villermaux & Dunkel, PNAS 2018: "nearly impossible to break a dry
spaghetti noodle into only two pieces"; bent evenly it breaks "near the center, where it is most curved", then a
"snap-back" effect and a bending wave break it again (theory: Audoly & Neukirch 2005). Twist it almost 360 degrees and
bend it slowly, and it snaps exactly in two: the twist wave travels faster than the bending wave and carries energy off.
Guardrails: "almost never"; dry round spaghetti only; the kitchen story is "reportedly"; no pasta brands, no real people."""
import sys, math, random
import numpy as np
from PIL import Image, ImageDraw
from pf import *

NAME = 'ep85'
STYLE = 'lofi'
FORMAT = 'standard'
LOOP = FORMAT == 'loop'
lines, durs, starts, DUR = timeline(NAME, first=0.15, gap=0.24, tail=0.42 if LOOP else 2.7)
CHUNKS = chunks_from(lines, durs, starts, DUR, emph={0: ['SPAGHETTI', 'NEVER', 'HALF.', 'THREE', 'WHY?'], 1: ['CRACKS', 'MIDDLE,'],
                                                    2: ['BUT', 'WHIP', 'BACK.'], 3: ['SHAKE', 'SNAPS', 'AGAIN.'],
                                                    4: ['PHYSICIST', 'EVENING'], 5: ['TWIST', 'SLOWLY.'],
                                                    6: ['UNWINDS', 'EXACTLY', 'TWO.']})
def split_chunk(chunks, i, head, frac):
    c = chunks[i]; tail = c['text'][len(head):].strip(); at = c['vd'] * frac
    a = dict(c, text=head, t1=c['vs'] + at - 0.04, vd=at - 0.1)
    b = dict(c, text=tail, t0=c['vs'] + at - 0.04, vs=c['vs'] + at, vd=c['vd'] - at)
    return chunks[:i] + [a, b] + chunks[i + 1:]
CHUNKS = split_chunk(CHUNKS, 6, 'The twist unwinds first, and eats up the shake.', .56)
CHUNKS = split_chunk(CHUNKS, 5, 'Want just two? Twist it hard, almost a full turn.', .68)
CHUNKS = split_chunk(CHUNKS, 4, 'A famous physicist reportedly spent an evening on this,', .62)
CHUNKS = split_chunk(CHUNKS, 3, 'The shake races down the pasta,', .58)
CHUNKS = split_chunk(CHUNKS, 2, 'That should make two pieces.', .47)
CHUNKS = split_chunk(CHUNKS, 1, 'Bend a stick, and it cracks near the middle,', .60)
CHUNKS = split_chunk(CHUNKS, 0, 'Dry spaghetti almost never snaps in half.', .52)
END_TAG = DUR + 99 if LOOP else starts[-1] + durs[-1] + 0.5
HOOK = "WON'T SNAP IN HALF?!"
CORNER_FUZZ = 'shock'
FOLLOW_AT = starts[-2] + 0.3 if LOOP else None
SERIES = None

PASTA, PASTA_L, PASTA_D = (250, 206, 104), (255, 236, 170), (214, 150, 56)
MITT, MITT_D, CUFF = (226, 78, 66), (176, 48, 48), (252, 244, 228)
WHITE = (252, 248, 240)

def overlay(img, text, u, y=270, size=112):
    if u <= 0.02: return
    ImageDraw.Draw(img).text((540, y), text, font=font(FONT_CAP, max(2, int(size * u))), fill=HL,
                             anchor='mm', stroke_width=11, stroke_fill=OUT)

def tag(img, x, y, text, col=WHITE, s=1.0, size=52):
    if s <= 0.2: return
    d = ImageDraw.Draw(img); f = font(FONT_CAP, max(2, int(size * s)))
    w = max(d.textlength(text, font=f) + 46 * s, 76 * s); h = (size * .5 + 14) * s
    d.rounded_rectangle([x - w / 2, y - h, x + w / 2, y + h], 16, fill=col, outline=OUT, width=5)
    d.text((x, y), text, font=f, fill=OUT, anchor='mm')

# ------------------------------------------------------------ kitchens
def kitchen(night=False):
    if night:
        img = bg_canvas([(0, (38, 40, 82)), (0.55, (66, 58, 110)), (1, (50, 40, 78))], glows=[(540, 700, 760, (255, 206, 130), 0.42)])
        tile, ctr, ctr_d = (84, 78, 138), (150, 96, 72), (112, 68, 58)
    else:
        img = bg_canvas([(0, (86, 178, 178)), (0.6, (140, 214, 204)), (1, (110, 190, 184))], glows=[(540, 760, 680, (244, 255, 236), 0.55)])
        tile, ctr, ctr_d = (116, 200, 194), (232, 150, 96), (190, 106, 66)
    def fn(pen):
        for r in range(9):                                          # quiet tiles
            y = 60 + r * 130
            pen.line([(-20, y), (1100, y)], tile, 5, amp=1)
            for c in range(7):
                x = c * 190 + (95 if r % 2 else 0) - 30
                pen.line([(x, y), (x, y + 130)], tile, 5, amp=1)
        pen.poly([(-40, 1130), (1120, 1124), (1120, 1980), (-40, 1980)], ctr, w=8, amp=1.4)
        pen.poly([(-40, 1130), (1120, 1124), (1120, 1172), (-40, 1178)], tuple(min(255, c + 22) for c in ctr), w=5, amp=1.2)
        rng = random.Random(4)
        for _ in range(16):
            x, y = rng.uniform(0, 1000), rng.uniform(1230, 1880)
            pen.line([(x, y), (x + rng.uniform(60, 190), y + rng.uniform(-6, 6))], ctr_d, 5, amp=2)
    return make_sprite(W, H, fn, seed=3, base=img)
KIT, NIGHT = kitchen(), kitchen(True)
def shake(img, amt, frame):                                          # like pf.shake, but zooms in a hair so no black edge shows
    if amt <= .3: return img
    g = random.Random(frame); return camera(img, 1.045, 540 + g.uniform(-amt, amt), 960 + g.uniform(-amt, amt))

def pot_back(pen):                                                   # dry spaghetti standing in the pot (canvas 460x260, base y 250)
    for i in range(23):
        x = 92 + i * 12.5; rng = random.Random(i)
        tx, ty = x + (x - 230) * .34, 34 + rng.uniform(-14, 22) + abs(x - 230) * .16
        pen.line([(x, 190), (tx, ty)], OUT, 13, amp=.2); pen.line([(x, 190), (tx, ty)], (PASTA, PASTA_L, PASTA)[i % 3], 7, amp=.2)
def pot_front(pen):
    for x in (38, 422): pen.ell(x, 164, 26, 17, fill=(52, 92, 168), w=6, amp=.4)
    pen.poly([(58, 134), (402, 134), (390, 236), (368, 252), (92, 252), (70, 236)], (70, 120, 200), w=7, amp=.8)
    pen.poly(rrect(48, 120, 412, 150, 12), (104, 156, 226), w=6, amp=.6)
    pen.line([(96, 172), (102, 224)], (150, 192, 240), 11, amp=.5)
POTB = [make_sprite(460, 260, pot_back, seed=q) for q in (1, 2, 3)]
POTF = [make_sprite(460, 260, pot_front, seed=q) for q in (1, 2, 3)]
def pot(img, frame, part='both', pasta=True):
    if pasta and part != 'front': paste(img, POTB[boil(frame, rate=8)], 540, 1008)
    if part != 'back': paste(img, POTF[boil(frame, rate=8)], 540, 1008)

def spin_arrow(img, cx, cy, rx, ry, ang, span=230, w=15):
    d = ImageDraw.Draw(img)
    P = [(cx + rx * math.cos(math.radians(ang + span * i / 30)), cy + ry * math.sin(math.radians(ang + span * i / 30))) for i in range(31)]
    d.line(P, fill=OUT, width=w + 12, joint='curve'); 
    (x0, y0), (x1, y1) = P[-3], P[-1]; l = math.hypot(x1 - x0, y1 - y0) or 1; tx, ty = (x1 - x0) / l, (y1 - y0) / l
    head = [(x1 + tx * 42, y1 + ty * 42), (x1 - ty * 32, y1 + tx * 32), (x1 + ty * 32, y1 - tx * 32)]
    d.polygon(head, fill=HL); d.line(head + [head[0], head[1]], fill=OUT, width=8, joint='curve')
    d.line(P, fill=HL, width=w, joint='curve')

# ------------------------------------------------------------ the noodle: sampled curve, broken into rigid pieces
X0, X1 = 170, 910
SPLIT1, SPLIT2, FACE = 0.48, 0.72, 0.60
def curve(u, sag, y0=860, x0=X0, x1=X1):
    sq = 0.10 * min(1.0, sag / 330)                                  # ends come together as it bends
    return lerp(x0, x1, sq / 2 + u * (1 - sq)), y0 - sag * 4 * u * (1 - u)

def piece(u0, u1, sag, y0=860, dx=0, dy=0, rot=0, straight=0.0, wave=None, n=40, x0=X0, x1=X1):
    """points of fragment u0..u1; straight 0..1 flattens it onto its chord; wave(v) adds a bump (v 0..1 along the piece)"""
    P = [curve(lerp(u0, u1, i / n), sag, y0, x0, x1) for i in range(n + 1)]
    a, b = P[0], P[-1]
    out = []
    ln = math.hypot(b[0] - a[0], b[1] - a[1]) or 1
    nx, ny = -(b[1] - a[1]) / ln, (b[0] - a[0]) / ln
    for i, p in enumerate(P):
        v = i / n
        q = (lerp(a[0], b[0], v), lerp(a[1], b[1], v))
        w_ = wave(v) if wave else 0
        out.append((lerp(p[0], q[0], straight) + nx * w_, lerp(p[1], q[1], straight) + ny * w_))
    cx, cy = out[n // 2]
    return [(cx + dx + x, cy + dy + y) for x, y in xform([(x - cx, y - cy) for x, y in out], rot=rot)]

def draw_noodle(img, pts, w=62, stripes=0.0, phase=0.0, night=False):
    """thick outlined noodle with ragged square ends; stripes = number of twist turns painted on it"""
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    m = w
    bx, by = int(min(xs) - m), int(min(ys) - m)
    lay = Image.new('RGBA', (int(max(xs) + m - bx) * 2, int(max(ys) + m - by) * 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    Q = [((x - bx) * 2, (y - by) * 2) for x, y in pts]
    def strip(hw, ext, off=0.0, col=PASTA):
        L, R = [], []
        for i, (x, y) in enumerate(Q):
            a, b = Q[max(0, i - 1)], Q[min(len(Q) - 1, i + 1)]
            l = math.hypot(b[0] - a[0], b[1] - a[1]) or 1
            tx, ty = (b[0] - a[0]) / l, (b[1] - a[1]) / l
            e = -ext if i == 0 else ext if i == len(Q) - 1 else 0
            x, y = x + tx * e - ty * off, y + ty * e + tx * off
            L.append((x - ty * hw, y + tx * hw)); R.append((x + ty * hw, y - tx * hw))
        d.polygon(L + R[::-1], fill=col)
    strip(w + 0, 10, 0, OUT); strip(w - 12, -2, 0, PASTA)
    strip((w - 12) * .30, -4, (w - 12) * .66, PASTA_D); strip((w - 12) * .15, -14, -(w - 12) * .48, PASTA_L)
    if abs(stripes) > 0.02:                                          # a helix line: slanted bands moving over the front
        nb = 9
        for k in range(-1, nb + 1):
            v = (k + (phase % 1.0)) / nb
            sl = 0.018 * stripes * 3
            seg_ = []
            for j in range(9):
                s = -1 + 2 * j / 8
                vv = v + sl * s
                if not 0.01 < vv < 0.99: continue
                f = vv * (len(Q) - 1); i = min(len(Q) - 2, int(f)); g = f - i
                x, y = lerp(Q[i][0], Q[i + 1][0], g), lerp(Q[i][1], Q[i + 1][1], g)
                l = math.hypot(Q[i + 1][0] - Q[i][0], Q[i + 1][1] - Q[i][1]) or 1
                tx, ty = (Q[i + 1][0] - Q[i][0]) / l, (Q[i + 1][1] - Q[i][1]) / l
                seg_.append((x - ty * s * (w - 13), y + tx * s * (w - 13)))
            if len(seg_) > 1: d.line(seg_, fill=(196, 104, 44), width=13, joint='curve')
    lay = lay.convert('RGBa').resize((lay.width // 2, lay.height // 2), Image.LANCZOS).convert('RGBA')
    if bx < 0 or by < 0 or bx + lay.width > W:
        full = Image.new('RGBA', img.size, (0, 0, 0, 0)); full.paste(lay, (bx, by)); img.alpha_composite(full)
    else:
        img.alpha_composite(lay, (bx, by))

def face_fn(pen, mood):
    for ex in (62, 138):
        r = {'shock': 36, 'worry': 30, 'happy': 31, 'dizzy': 33}[mood]
        pen.ell(ex, 70, r, r, fill=WHITE, w=5, amp=0.4)
        if mood == 'dizzy':
            pen.line([(ex + k * 1.25 * math.cos(k * .55), 70 + k * 1.25 * math.sin(k * .55)) for k in range(2, 20)], OUT, 4, amp=0.2)
        else:
            pr = {'shock': 11, 'worry': 14, 'happy': 17}[mood]
            pen.dot(ex, 72, pr, OUT); pen.dot(ex + 5, 66, pr * .35, WHITE)
    if mood == 'worry':
        pen.line([(28, 30), (74, 18)], OUT, 7, amp=0.3); pen.line([(172, 30), (126, 18)], OUT, 7, amp=0.3)
        pen.line([(78, 128), (90, 120), (100, 128), (112, 120), (124, 128)], OUT, 6, amp=0.3)
    elif mood == 'shock':
        pen.ell(100, 126, 15, 19, fill=(96, 36, 40), w=5, amp=0.3)
    elif mood == 'happy':
        pen.poly(ellpts(100, 114, 26, 24, a0=0, a1=180), (96, 36, 40), w=5, amp=0.3)
    else:
        pen.line([(76, 124), (88, 132), (100, 122), (112, 132), (124, 124)], OUT, 6, amp=0.3)
FACES = {m: [make_sprite(200, 160, lambda p, m=m: face_fn(p, m), seed=s) for s in (1, 2, 3)] for m in ('shock', 'worry', 'happy', 'dizzy')}
def put_face(img, pts, v, mood, frame, s=0.92):
    i = clamp(int(v * (len(pts) - 1)), 1, len(pts) - 2)
    a, b = pts[i - 1], pts[i + 1]
    ang = -math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))
    r = math.radians(ang)
    paste(img, FACES[mood][boil(frame)], pts[i][0] - 14 * s * math.sin(r), pts[i][1] - 14 * s * math.cos(r), s, rot=ang)

def mitt_fn(pen):                                                    # a right-pointing oven mitt, canvas 320x300, grips at (232,150)
    pen.silhouette([ellpts(176, 156, 92, 84), rrect(60, 88, 190, 224, 40), ellpts(214, 84, 32, 54, rot=38)], MITT, w=6, amp=0.8)
    pen.line([(150, 112), (176, 124), (196, 118)], MITT_D, 6, amp=0.4)
    for k in range(3):
        pen.line([(92 + k * 34, 196), (112 + k * 34, 176)], MITT_D, 5, amp=0.4)
    pen.poly(rrect(22, 74, 84, 238, 22), CUFF, w=6, amp=0.7)
    pen.line([(52, 88), (52, 224)], (226, 206, 180), 6, amp=0.8)
MITTS = [make_sprite(320, 300, mitt_fn, seed=s) for s in (1, 2, 3)]
def mitt(img, x, y, frame, right=False, rot=0.0, s=0.92, squash=1.0):
    spr = MITTS[boil(frame, off=1 if right else 0)]
    paste(img, spr, x + (46 if right else -46) * s, y, s, rot=rot, flip=right, sy=squash)

def burst(img, x, y, u, r=120, col=(255, 250, 226)):
    if not 0 <= u < 1: return
    d = ImageDraw.Draw(img); k = 11; R = r * (0.55 + 0.6 * ease_out(u)); fade = 1 - ease(u)
    pts = []
    for i in range(k * 2):
        a = math.pi * i / k + 0.2; q = R if i % 2 == 0 else R * 0.5
        pts.append((x + q * fade * math.cos(a), y + q * fade * math.sin(a)))
    d.polygon(pts, fill=col, outline=OUT); d.line(pts + [pts[0]], fill=OUT, width=6)

def crumbs(img, x, y, t, seed, n=9, g=900):
    if t < 0: return
    rng = random.Random(seed); d = ImageDraw.Draw(img)
    for _ in range(n):
        vx, vy, r = rng.uniform(-330, 330), rng.uniform(-620, -120), rng.uniform(7, 15)
        px, py = x + vx * t, y + vy * t + g * t * t
        if py > 1150: continue
        d.regular_polygon((px, py, r), 4, rotation=int(200 * t + vx), fill=PASTA, outline=OUT)

def grab(img, sag, y0, frame, dyl=0, dyr=0, sway=0, x0=X0, x1=X1):
    a, b = curve(0, sag, y0, x0, x1), curve(1, sag, y0, x0, x1)
    tilt = 32 * min(1, sag / 260)
    mitt(img, a[0] + sway, a[1] + dyl, frame, rot=tilt); mitt(img, b[0] + sway, b[1] + dyr, frame, right=True, rot=-tilt)

# ------------------------------------------------------------ scenes
B = [0] + [starts[i] - 0.12 for i in range(1, 7)] + [DUR]

TA, TB = .37, .69
def three(img, frame, t, sag=230, y0=900, hover=False, tags=0.0):
    """t seconds after the double snap; the middle piece flies up"""
    k = ease_out(seg(t, 0, 0.5 if not hover else 0.7))
    mdy = -40 - 150 * k - 12 * math.sin(t * 5) if hover else -60 - 330 * t + 560 * t * t
    mrot = 14 * math.sin(t * 4 + .6) if hover else 12 + 150 * t
    vib = lambda v: 12 * math.exp(-2.2 * t) * math.sin(9 * v - 26 * t)
    L = piece(0, TA - .015, sag, y0, dx=-8 - 14 * k, dy=16 * k, rot=5 * k, straight=.75 * k + .2, wave=vib)
    R = piece(TB + .015, 1, sag, y0, dx=6 + 16 * k, dy=20 * k, rot=-6 * k, straight=.75 * k + .2, wave=vib)
    M = piece(TA + .01, TB - .01, sag, y0, dx=10, dy=mdy, rot=mrot, straight=.35)
    c1, c2 = curve(TA, sag, y0), curve(TB, sag, y0)
    burst(img, *c1, seg(t, -.12, .42), 120); burst(img, *c2, seg(t, -.06, .48), 105)
    draw_noodle(img, L); draw_noodle(img, R); draw_noodle(img, M); put_face(img, M, .5, 'shock', frame)
    crumbs(img, *c1, t + .05, 3); crumbs(img, *c2, t + .05, 8)
    grab(img, sag, y0, frame, dyl=8 * k, dyr=8 * k)
    if tags:
        for j, P in enumerate((L, M, R)):
            q = ease_back(seg(tags, .12 * j, .12 * j + .25))
            tag(img, P[20][0] + (0, 0, 6)[j], P[20][1] + (96, -118, 96)[j], str(j + 1), HL, q, size=66)

def whole(img, frame, sag, y0=900, mood='worry', trem=0.0, stripes=0.0, phase=0.0, sq=1.0, dy=0):
    P = piece(0, 1, sag, y0 + dy, wave=(lambda v: trem * math.sin(v * 22 + frame * 2.4)) if trem else None, n=60)
    draw_noodle(img, P, stripes=stripes, phase=phase); put_face(img, P, FACE, mood, frame)
    grab(img, sag, y0 + dy, frame)
    return P

def s1(tl, frame, sd):        # FRAME ONE (payoff): the stick bursts into three pieces; then a new stick, and it does it again
    img = KIT.copy(); pot(img, frame)
    t1, t2 = .95, 2.35                                               # new stick in, second snap
    if tl < t1:
        three(img, frame, tl + .10)
    elif tl < t2:
        u = seg(tl, t1, t2)
        sag = 230 * ease(seg(u, .25, .97))
        whole(img, frame, sag, dy=lerp(420, 0, ease_back(seg(u, 0, .28), 1.2)), trem=3.5 * seg(u, .6, 1))
    else:
        three(img, frame, tl - t2, hover=True, tags=tl - 3.0)
    overlay(img, 'THREE?!', ease_back(seg(tl, 3.02, 3.3)), size=130)
    z = 1 + .05 * math.exp(-5 * tl) + (.05 * math.exp(-5 * (tl - t2)) if tl > t2 else 0)
    img = camera(img, z, 540, 860)
    return shake(img, 12 * math.exp(-7 * (tl if tl < t1 else tl - t2)) if (tl < .5 or t2 < tl < t2 + .5) else 0, frame)

def s2(tl, frame, sd):        # BEND: it curves most at the middle, and that is where the first crack goes
    img = KIT.copy(); pot(img, frame)
    tc = sd - .75
    sag = lerp(0, 270, ease(seg(tl, .1, tc)))
    m = curve(SPLIT1, sag, 920)
    if tl > .9: glow(img, m[0], m[1], 190, (255, 92, 60), .75 * seg(tl, .9, tc))
    if tl < tc:
        whole(img, frame, sag, y0=920, trem=4 * seg(tl, 1.2, tc))
        q = ease_back(seg(tl, 1.55, 1.85))
        tag(img, m[0], m[1] - 150, 'MOST CURVED', HL, q)
        if q > .5: ImageDraw.Draw(img).polygon([(m[0] - 22, m[1] - 108), (m[0] + 22, m[1] - 108), (m[0], m[1] - 62)], fill=HL, outline=OUT)
    else:
        halves(img, frame, tl - tc, 270, 920, slow=True)
    overlay(img, 'BEND...' if tl < tc else 'CRACK!', ease_back(seg(tl, .05, .35) if tl < tc else seg(tl, tc, tc + .2)))
    img = camera(img, lerp(1, 1.12, ease(seg(tl, .3, tc))), 520, 780)
    return shake(img, 14 * math.exp(-7 * (tl - tc)) if tl > tc else 0, frame)

def halves(img, frame, t, sag, y0, slow=False, amp=0.0, mood='worry', stripes=0.0, phase=0.0, face=True, gap=1.0):
    k = ease_out(seg(t, 0, .5))
    wv = (lambda v: amp * math.sin(10 * v - 22 * t) * v) if amp else None
    wr = (lambda v: amp * math.sin(10 * (1 - v) - 22 * t) * (1 - v)) if amp else None
    st = (.1 if slow else .85) * k
    L = piece(0, SPLIT1 - .012, sag, y0, dx=-12 * k * gap, dy=10 * k, rot=4 * k, straight=st, wave=wv)
    R = piece(SPLIT1 + .012, 1, sag, y0, dx=12 * k * gap, dy=10 * k, rot=-4 * k, straight=st, wave=wr)
    burst(img, *curve(SPLIT1, sag, y0), seg(t, -.02, .45), 130)
    draw_noodle(img, L, stripes=stripes, phase=phase); draw_noodle(img, R, stripes=-stripes if stripes else 0, phase=phase)
    if face: put_face(img, R, (FACE - SPLIT1) / (1 - SPLIT1) + .1, mood, frame)
    crumbs(img, *curve(SPLIT1, sag, y0), t + .02, 5)
    grab(img, sag, y0, frame)
    return L, R

def s3(tl, frame, sd):        # two pieces? BUT both halves whip back and shake
    img = KIT.copy(); pot(img, frame); tb = sd * .46
    if tl < tb:
        L, R = halves(img, frame, .6 + tl * .1, 270, 920, slow=True, mood='worry')
        for j, P in enumerate((L, R)):
            tag(img, P[20][0] + (-20, 20)[j], P[20][1] - 130, str(j + 1), HL, ease_back(seg(tl, .15 + .3 * j, .4 + .3 * j)), size=66)
        overlay(img, 'TWO... RIGHT?', ease_back(seg(tl, .1, .4)), size=104)
        return img
    t = tl - tb
    L, R = halves(img, frame, .4 + t, 270, 920, amp=46 * ease(seg(t, 0, .15)), mood='shock')
    d = ImageDraw.Draw(img)
    for sgn, (cx, cy) in ((-1, L[-1]), (1, R[0])):                    # whip arcs beside the loose ends
        for k in range(3):
            r = 74 + 26 * k + 8 * math.sin(tl * 20)
            a0 = (190, 280)[sgn > 0]
            d.arc([cx - r, cy - r, cx + r, cy + r], a0, a0 + 70, fill=WHITE, width=9)
    overlay(img, 'WHIP BACK!', ease_back(seg(t, .0, .25)), size=124)
    return shake(img, 7 * (1 - seg(t, 0, 1.2)), frame)

def s4(tl, frame, sd):        # slow motion on the right half: the shake runs along the pasta, and it snaps again
    img = KIT.copy(); ts = sd * .60
    x0, x1, y = 60, 1010, 830
    cut = .56
    def bump(p, a): return lambda v: a * math.exp(-((v - p) / .11) ** 2) * math.cos((v - p) * 16)
    if tl < ts:
        p = lerp(-.05, cut, seg(tl, .05, ts) ** 1.1)
        a = -lerp(70, 128, p / cut)
        P = piece(0, 1, 0, y, wave=bump(p, a), n=90, x0=x0, x1=x1 + 200)
        i = int(clamp(p, 0, 1) * 90); glow(img, P[i][0], P[i][1], 210, (255, 92, 60), .8)
        draw_noodle(img, P, w=84); put_face(img, P, .30, 'shock' if tl > .5 else 'worry', frame, 1.35)
        d = ImageDraw.Draw(img)
        for k in range(3):                                            # speed lines chasing the wave
            xx = P[i][0] - 150 - 50 * k
            if xx > 60: d.line([(xx, y - 150 - 14 * k), (xx - 60, y - 150 - 14 * k)], fill=WHITE, width=10)
    else:
        t = tl - ts; k = ease_out(seg(t, 0, .5))
        cx = lerp(x0, x1 + 200, cut)
        A = piece(0, cut - .01, 0, y, dx=-26 * k, dy=-70 * k - 10 * math.sin(t * 6), rot=-9 * k, n=60, x0=x0, x1=x1 + 200)
        C = piece(cut + .01, 1, 0, y, dx=34 * k, dy=34 * k, rot=7 * k, n=60, x0=x0, x1=x1 + 200)
        burst(img, cx, y - 60, seg(t, -.02, .55), 210)
        draw_noodle(img, A, w=84); draw_noodle(img, C, w=84); put_face(img, A, .52, 'dizzy', frame, 1.35)
        crumbs(img, cx, y, t, 11, n=14)
        img = shake(img, 18 * math.exp(-6 * t), frame)
    overlay(img, 'SHAKE...' if tl < ts else 'SNAP AGAIN!', ease_back(seg(tl, .05, .3) if tl < ts else seg(tl, ts, ts + .2)), size=120)
    return img

# scene 5 props: a pile of broken pasta that grows, a wall clock, a chalkboard
_rp = random.Random(21)
PILE = []
for i in range(64):
    r = i / 64; lay_ = 7 * r
    PILE.append((540 + _rp.gauss(0, 235 * (1 - .45 * r)), 1116 - 150 * r * abs(_rp.gauss(.8, .25)), _rp.uniform(-34, 34), _rp.uniform(90, 190)))
def board_fn(pen):
    pen.poly(rrect(20, 20, 600, 400, 18), (150, 98, 62), w=7)
    pen.poly(rrect(48, 48, 572, 372, 10), (44, 78, 70), w=5)
    c = (226, 236, 226)
    pen.line([(90, 130), (150, 96), (210, 90), (270, 96), (330, 130)], c, 9, amp=1)
    pen.line([(200, 70), (212, 112)], (255, 150, 120), 8, amp=.6)
    pen.line([(90, 220), (166, 220)], c, 9); pen.line([(190, 212), (250, 236)], c, 9); pen.line([(276, 220), (346, 212)], c, 9)
    pen.text((460, 110), '= 3?', 74, c, font=FONT_HAND); pen.text((456, 220), '= 4??', 74, c, font=FONT_HAND)
    pen.text((300, 316), 'WHY NOT 2 ?!', 84, HL, font=FONT_HAND)
BOARD = [make_sprite(620, 420, board_fn, seed=s) for s in (1, 2, 3)]

def s5(tl, frame, sd):        # ALL EVENING: a night kitchen, sticks snapping, the pile of pieces grows, the clock spins
    img = NIGHT.copy(); d = ImageDraw.Draw(img)
    paste(img, BOARD[boil(frame, rate=6)], 370, 520, .92)
    cx, cy, r = 880, 500, 112
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=WHITE, outline=OUT, width=9)
    for k in range(12):
        a = math.pi * k / 6; d.line([(cx + 88 * math.cos(a), cy + 88 * math.sin(a)), (cx + 102 * math.cos(a), cy + 102 * math.sin(a))], fill=OUT, width=6)
    a = -math.pi / 2 + tl * 6.5
    d.line([(cx, cy), (cx + 84 * math.cos(a), cy + 84 * math.sin(a))], fill=OUT, width=9)
    h = math.radians(90 + 0) + a / 12 + .6
    d.line([(cx, cy), (cx + 54 * math.cos(h), cy + 54 * math.sin(h))], fill=(226, 78, 66), width=12)
    d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=OUT)
    n = int(lerp(10, len(PILE), seg(tl, .2, sd - .4)))
    for (px, py, rot, ln) in PILE[:n]:
        e = xform([(-ln / 2, 0), (ln / 2, 0)], px, py, rot=rot)
        d.line(e, fill=OUT, width=30); d.line(e, fill=PASTA, width=19)
        d.line([(x, y - 4) for x, y in e], fill=PASTA_L, width=4)
    per = 1.02; c = tl % per; idx = int(tl / per)                     # a quick stick every second: bend, snap into three
    y0, x0, x1 = 950, 270, 810
    if c < .55:
        sag = 120 * ease(seg(c, .1, .55))
        P = piece(0, 1, sag, y0 + 200 * (1 - ease_out(seg(c, 0, .15))), x0=x0, x1=x1, n=40); draw_noodle(img, P, w=40)
        grab(img, sag, y0, frame, x0=x0, x1=x1)
    else:
        t = c - .55; sag = 120
        for u0, u1, dx, rt in ((0, .45, -150, -50), (.47, .70, 20, 190), (.72, 1, 170, 80)):
            draw_noodle(img, piece(u0, u1, sag, y0, dx=dx * t, dy=-330 * t + 900 * t * t, rot=rt * t, x0=x0, x1=x1, n=20), w=40)
        burst(img, *curve(.47, sag, y0, x0, x1), seg(t, -.02, .32), 95)
        grab(img, sag, y0, frame, x0=x0, x1=x1)
    overlay(img, 'KITCHEN SCIENCE', ease_back(seg(tl, .1, .4)), size=100)
    return camera(img, lerp(1.0, 1.05, ease(seg(tl, 0, sd))), 540, 800)

def dial(img, u, x=540, y=560, r=92, s=1.0):
    if s <= .1: return
    d = ImageDraw.Draw(img); r = r * s
    d.ellipse([x - r - 14, y - r - 14, x + r + 14, y + r + 14], fill=WHITE, outline=OUT, width=7)
    d.arc([x - r, y - r, x + r, y + r], -90, -90 + 340 * u, fill=(226, 78, 66), width=26)
    a = math.radians(-90 + 340 * u)
    ex, ey = x + (r - 13) * math.cos(a), y + (r - 13) * math.sin(a)
    if u > .03:
        tx, ty = -math.sin(a), math.cos(a); nx, ny = math.cos(a), math.sin(a)
        d.polygon([(ex + tx * 34, ey + ty * 34), (ex + nx * 30, ey + ny * 30), (ex - nx * 30, ey - ny * 30)], fill=(226, 78, 66), outline=OUT)

def s6(tl, frame, sd):        # the trick: twist hard, almost a full turn, then bend slowly
    img = KIT.copy(); pot(img, frame)
    ta, tb = 1.0, sd * .69
    u = ease(seg(tl, ta, tb - .15))
    sag = 215 * ease(seg(tl, tb, sd + .3))
    P = piece(0, 1, sag, 880, n=60)
    draw_noodle(img, P, stripes=3.2 * u, phase=2.2 * u)
    put_face(img, P, FACE, 'happy' if tl < ta else 'dizzy', frame)
    a, b = curve(0, sag, 880), curve(1, sag, 880)
    sp = math.sin(2 * math.pi * 2 * u) if tl < tb else 0
    tilt = 32 * min(1, sag / 260)
    mitt(img, a[0], a[1], frame, rot=tilt); mitt(img, b[0], b[1], frame, right=True, rot=-tilt, squash=1 - .35 * abs(sp))
    if ta < tl < tb:                                                  # turning arrow around the right mitt
        d = ImageDraw.Draw(img); cx, cy = b[0] + 20, b[1]
        ang = -tl * 420 % 360
        spin_arrow(img, cx - 120, cy, 46, 135, tl * 420 % 360)
    if tl < ta:
        overlay(img, 'JUST TWO?', ease_back(seg(tl, .05, .35)), size=120)
    elif tl < tb:
        overlay(img, 'TWIST!', ease_back(seg(tl, ta, ta + .25)), size=136)
        dial(img, u, s=ease_back(seg(tl, ta, ta + .3)))
    else:
        overlay(img, 'BEND SLOWLY', ease_back(seg(tl, tb, tb + .25)), size=112)
    return camera(img, lerp(1, 1.05, ease(seg(tl, 0, sd))), 540, 820)

FUZZ_SH, FUZZ_HA = fuzz_sprites('shock'), fuzz_sprites('happy')
def s_last(tl, frame, sd):    # the twist unwinds first; snap: exactly two; the Fuzz pops up between them
    img = KIT.copy(); pot(img, frame, 'back'); ts = durs[6] * .56 + .12
    if tl < ts:                                                       # slow motion: first crack, stripes spin away, the shake dies
        pot(img, frame, 'front')
        t0 = .35
        if tl < t0:
            P = piece(0, 1, lerp(200, 230, tl / t0), 880, n=60); draw_noodle(img, P, stripes=3.2, phase=2.2); put_face(img, P, FACE, 'dizzy', frame)
            grab(img, 230, 880, frame)
        else:
            t = tl - t0; k = seg(tl, t0, ts)
            halves(img, frame, t * .5, 230, 880, slow=True, amp=20 * (1 - ease(k)) * seg(t, 0, .2), mood='dizzy', stripes=3.2 * (1 - ease(k)), phase=2.2 + 5 * k, gap=.6)
            d = ImageDraw.Draw(img)
            for cx in (330, 750):                                     # unwinding arrows
                ang = tl * 520 % 360; f = 1 - seg(k, .75, 1)
                if f > .1:
                    spin_arrow(img, cx, 770, 42, 112, -ang)
        overlay(img, 'UNWINDS FIRST', ease_back(seg(tl, .3, .6)), size=104)
        return camera(img, 1.05, 540, 820)
    t = tl - ts
    f = ease_back(seg(t, .75, 1.1))
    if f > .02:
        paste(img, (FUZZ_SH if t < 1.7 else FUZZ_HA)[boil(frame)], 540, lerp(1160, 925, f) - 12 * abs(math.sin(tl * 6)), .82)
    pot(img, frame, 'front')
    k = ease_back(seg(t, 0, .35), 1.4)
    hop = 14 * abs(math.sin(t * 5)) * seg(t, .5, .8)
    L = piece(0, SPLIT1 - .01, 60, 850, dx=-22 * k, dy=-hop, rot=-3 * k, straight=1)
    R = piece(SPLIT1 + .01, 1, 60, 850, dx=22 * k, dy=-hop, rot=3 * k, straight=1)
    draw_noodle(img, L); draw_noodle(img, R)
    burst(img, *curve(SPLIT1, 60, 850), seg(t, 0, .4), 170)
    put_face(img, L, .56, 'happy', frame); put_face(img, R, .44, 'happy', frame)
    mitt(img, L[0][0], L[0][1], frame); mitt(img, R[-1][0], R[-1][1], frame, right=True)
    for j, P in enumerate((L, R)):
        tag(img, P[20][0], P[20][1] - 150, str(j + 1), HL, ease_back(seg(t, .25 + .2 * j, .5 + .2 * j)), size=72)
    for j in range(6):
        sparkle(img, 200 + j * 136, 560 + 40 * math.sin(j * 2.1), 38 * abs(math.sin(t * 2.6 + j)) * seg(t, .4, .7))
    overlay(img, 'EXACTLY TWO!', ease_back(seg(t, .35, .65)), size=122)
    return shake(img, 14 * math.exp(-8 * t), frame)

FNS = [s1, s2, s3, s4, s5, s6, s_last]
SCENES = [(B[i], B[i + 1], fn) for i, fn in enumerate(FNS)]
EP = Episode(NAME, SCENES, CHUNKS, DUR, END_TAG, xf=0.16, loop=LOOP, hook=HOOK, series=SERIES, corner_fuzz=CORNER_FUZZ, follow_at=FOLLOW_AT)

def audio_plan():
    import pf_audio as A
    def snap(t, g=.5, pan=0): return [(A.tick(2100, .05, .7), t, g, pan), (A.thud(), t, g * .45, pan), (A.pop(), t + .02, g * .5, pan)]
    sfx = snap(0.0, .5) + snap(.06, .35, .3) + [(A.whoosh(.35), .92, .2, 0)] + snap(2.35, .55) + snap(2.42, .4, .3)
    sfx += [(A.pop(), 3.05 + .12 * j, .22, -.3 + .3 * j) for j in range(3)]
    tc = B[2] - .75
    sfx += [(A.tick(500 + 60 * k, .05, .35), B[1] + .5 + k * .32, .16, 0) for k in range(7)] + snap(tc, .6)
    sfx += [(A.pop(), B[2] + .2, .22, -.3), (A.pop(), B[2] + .5, .22, .3)]
    tb = B[2] + (B[3] - B[2]) * .46
    sfx += [(A.boing(), tb, .3, -.3), (A.boing(), tb + .3, .24, .3), (A.whoosh(.4), tb, .22, 0)]
    ts = B[3] + (B[4] - B[3]) * .60
    sfx += [(A.flutter(1.2), B[3] + .15, .22, -.2), (A.whoosh(.9), B[3] + .5, .26, .2)] + snap(ts, .65, .1)
    for k in range(5):
        if B[4] + k * 1.02 + .55 < B[5]: sfx += snap(B[4] + k * 1.02 + .55, .28, -.2 + .1 * k)
    sfx += [(A.tick(1000, .05, .4), B[4] + .25 + k * .5, .14, .5) for k in range(9)]
    sfx += [(A.pop(), B[5] + .1, .22, 0)] + [(A.scribble(.5), B[5] + 1.05 + k * .5, .13, .4) for k in range(4)]
    sfx += [(A.whoosh(1.2, False), B[5] + (B[6] - B[5]) * .69, .16, 0)]
    sl = B[6] + durs[6] * .56 + .12
    sfx += [(A.whoosh(1.0, False), B[6] + .4, .26, 0), (A.slurp(), B[6] + 1.2, .2, 0)] + snap(sl, .65)
    sfx += [(A.chime(), sl + .35, .3, -.2), (A.sparkles(), sl + .5, .28, .2), (A.pop(), sl + .8, .3, 0)]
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

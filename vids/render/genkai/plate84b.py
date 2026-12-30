"""Ep 84 text-free video, second version (Dec 29), timed to Jasper. The order is rotated so the chase is one long shot at the end:
cheeks, burrow, voles, crouch -> spring -> chase. The finished loop starts inside that chase, so its seam is continuous."""
import sys, json, math, subprocess
import numpy as np
from PIL import Image
import ep84 as E
from ep84 import *
from pf import W, H, FPS
E.overlay = lambda *a, **k: None
E.tag = lambda *a, **k: None
T = json.load(open('hf84/t_jasper.json')); B = T['B']
D2, D3, D4 = B[2] - B[1], B[3] - B[2], B[4] - B[3]
N = 509                                                     # 16.97s: stays inside 17 billed seconds
C0 = D2 + D3 + D4; CROUCH = 1.95
K, VK = 0.84, 0.80                                         # smaller, so the whole bushy tail stays in frame
X, Y, VX2, VY2 = 448, 872, 940, 990
def chase2(img, frame, tau):
    ground(img, frame, tau)
    u = frac(tau / CP + 0.12); pose = 'A' if u < 0.5 else 'B'
    hop = 40 * math.sin(math.pi * seg(u, 0.0, 0.5)) if pose == 'A' else 0
    for k in range(4):
        q = frac(tau / CP * 0.5 + k / 4); puff(img, 170 - 150 * q, 1040 - 40 * q, 12 + 26 * q, 1 - q)
    vu = frac(tau / (CP * 0.62))
    paste(img, VS[int(vu * 2) % 2][boil(frame)], VX2, VY2 - 26 * math.sin(math.pi * vu), VK, rot=8 * math.cos(math.pi * vu))
    paste(img, SQ[pose][boil(frame)], X, Y - hop, K, rot=(3 if u < 0.25 else -4) if pose == 'A' else 2, sx=0.94, sy=1.06)
    ground(img, frame, tau, front=True)
def last(tl, frame):
    img = HILL1.copy(); tau = tl - CROUCH
    if tau >= 0:
        chase2(img, frame, tau); return img
    for k in range(9): paste(img, TALL[k % 3], 40 + k * 130, 950 + 5 * math.sin(tl * 5 + k), 0.95, rot=3 * math.sin(tl * 3 + k))
    f = ease_back(seg(tl, 0.4, 0.75)) * (1 - ease(seg(tl, CROUCH - 0.3, CROUCH - 0.05)))
    if f > 0.02:
        lay = Image.new('RGBA', img.size, (0, 0, 0, 0)); paste(lay, FUZZ_S[boil(frame)], 700, lerp(940, 800, f), 0.36, rot=5 * math.sin(tl * 6))
        lay.paste((0, 0, 0, 0), (0, 830, W, H)); img.alpha_composite(lay)
        paste(img, TALL[1], 700, 955, 0.8)
    paste(img, VS[0][boil(frame)], VX2, VY2 + 3 * math.sin(tl * 12), VK)
    paste(img, SEEDS[boil(frame)], VX2 + 98, VY2 + 28 + 4 * math.sin(tl * 14), 0.42)
    w = math.sin(tl * 22) * 6 * seg(tl, 0.3, 0.6)
    paste(img, SQ['C'][boil(frame)], X + w, Y + 36, K, rot=w * 0.25)
    ground(img, frame, 0, front=True)
    return img
def lift(img, dy):
    a = np.asarray(img.convert('RGB')); return np.concatenate([a[dy:], a[-dy:][::-1]], 0) if dy else a
def frame_at(f):
    t = f / FPS
    if t < D2: return lift(s2(t * 3.5 / D2, f, 3.5), 0)
    t -= D2
    if t < D3: return lift(s3(t * 0.78, f, D3), 40)
    t -= D3
    if t < D4: return lift(s4(t * 1.1, f, D4), 220)
    return lift(last(t - D4, f), 190)
if sys.argv[1] == 'info': print('shots', [round(x, 2) for x in (D2, D3, D4, N / 30 - C0)], 'chase', round(N / 30 - C0 - CROUCH, 2), 'total', round(N / 30, 3))
else:
    i, n = int(sys.argv[1]), int(sys.argv[2])
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-c:v', 'libx264',
                          '-crf', '17', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', f'hf84/plateb{i}.mp4'], stdin=subprocess.PIPE)
    for f in range(N * i // n, N * (i + 1) // n): p.stdin.write(frame_at(f).tobytes())
    p.stdin.close(); p.wait()

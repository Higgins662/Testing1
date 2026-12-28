"""Pocketfuzzy monthly: one widescreen long-form video from a month of episodes.

The finished Shorts are never committed, so this rebuilds each posted episode from its script and
fits it to a long video on the way:
- no end card, no "Day N" badge, no follow chip, no per-episode fade
- loop cuts drop their last line (it only leads back into the loop's own first line) and its scene
- the vertical picture is cropped to its busy area and sits on a blurred widescreen version of itself
- a short numbered title card before each fact, an intro, and a 10s outro with room for YouTube end screens
- every segment is set to the same loudness

Run from /home/claude/eps after setup.sh:
  python3 monthly.py plan 2026-12 [--through 2026-12-26] [--skip 58,72]   # writes monthly_2026-12/plan.json
  python3 monthly.py stills 2026-12 75,56        # check frames before the long render
  python3 monthly.py render 2026-12              # all segments (2 workers, resumable), then the final file
  python3 monthly.py assemble 2026-12            # only re-join and re-write youtube.txt
Edit plan.json by hand to reorder, drop or retitle facts, or add "crop_top": 40 to one whose top label is cut off; the file is only made by `plan`.
"""
import sys, os, json, csv, math, subprocess, importlib, calendar, re, wave
import numpy as np

HERE = '/home/claude/eps'
os.chdir(HERE); sys.path.insert(0, HERE)
LOG = os.environ.get('PF_LOG', '/home/claude/testing1/vids/posting_log.tsv')
VW, VH, FPS, SR = 1920, 1080, 30, 44100
CROP_Y0, CROP_Y1 = 110, 1604                      # the busy part of a vertical frame: hook card to a 5-line caption
PW = int(round(1080 * VH / (CROP_Y1 - CROP_Y0) / 2)) * 2
PX = (VW - PW) // 2
CARD, INTRO, OUTRO = 1.3, 3.4, 10.0
MAX_MB = 92                                       # Windsor uploads to YouTube take 100 MB at most
LUFS = -20.0                                      # house rule: keep the audio fairly quiet
VOICES = {'michael': ('am_michael', 'en-us'), 'puck': ('am_puck', 'en-us'), 'george': ('bm_george', 'en-gb'),
          'lewis': ('bm_lewis', 'en-gb'), 'heart': ('af_heart', 'en-us'), 'emma': ('bf_emma', 'en-gb'),
          'fenrir': ('am_fenrir', 'en-us'), 'bella': ('af_bella', 'en-us')}
# posting_log.tsv has no voice for episodes before Dec 12, 2026; these come from the queue sheet
OLD_VOICES = {'11': 'George', '04': 'Puck', '47': 'Lewis', '48': 'Michael', '49': 'Heart', '44': 'Emma', '46': 'Heart',
              '53': 'Lewis', '51': 'George', '52': 'Puck', '10': 'Michael', '01': 'Emma', '50': 'Emma', '58': 'Emma',
              '09': 'Puck', '06': 'Heart', '59': 'Michael', '21': 'Puck', '29': 'Lewis'}
HL, CREAM, OUT = (255, 211, 107), (252, 240, 214), (24, 21, 30)
CARD_BG = [(64, 74, 128), (134, 70, 98), (40, 104, 104), (150, 92, 50), (88, 66, 130), (52, 98, 66)]


def mdir(month): return os.path.join(HERE, f'monthly_{month}')
def load(month): return json.load(open(os.path.join(mdir(month), 'plan.json')))
def month_name(month): y, m = month.split('-'); return f'{calendar.month_name[int(m)]} {y}'


# ------------------------------------------------------------ plan
def order(items):
    """Strongest three open, the fourth closes, the rest go by views but keep music and voice from repeating."""
    s = sorted(items, key=lambda r: -r['views'])
    if len(s) < 6: return s
    head, last, rest = s[:3], s[3], s[4:]
    out = head[:]
    while rest:
        prev = out[-1]
        pick = next((r for r in rest[:6] if r['music'] != prev['music'] and r['voice'] != prev['voice']),
                    next((r for r in rest[:6] if r['music'] != prev['music']), rest[0]))
        rest.remove(pick); out.append(pick)
    return out + [last]


def plan(month, through=None, skip=()):
    rows, missing = [], []
    for r in csv.DictReader(open(LOG), delimiter='\t'):
        if not r['date'].startswith(month) or (through and r['date'] > through) or r['ep'] in skip: continue
        voice = r.get('voice') or OLD_VOICES.get(r['ep'], '')
        if voice.lower() not in VOICES or not os.path.exists(f"ep{r['ep']}.py"):
            missing.append(r['ep']); continue
        title = re.sub(r'\s*\(.*?\)', '', r['title'])
        rows.append(dict(ep=r['ep'], title=title, voice=voice, music=r['music'], format=r['format'], date=r['date'],
                         views=int(r['views'] or 300)))
    seen = {}
    for r in rows: seen[r['title']] = r           # a remake replaces the original with the same title
    rows = order([r for r in rows if seen[r['title']] is r])
    os.makedirs(mdir(month), exist_ok=True)
    json.dump(rows, open(os.path.join(mdir(month), 'plan.json'), 'w'), indent=1)
    for i, r in enumerate(rows): print(i + 1, r['ep'], r['title'], r['voice'], r['music'], r['format'], r['views'])
    if missing: print('NOT INCLUDED (no voice in the log, or no script):', ', '.join(missing))


# ------------------------------------------------------------ drawing
def text_layer(w, h, items):
    from PIL import Image, ImageDraw
    import pf
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for (x, y, s, size, fnt, col, anchor) in items:
        f = pf.font(pf.FONT_CAP if fnt == 'cap' else pf.FONT_HAND, size)
        d.text((x + 3, y + 5), s, font=f, fill=OUT, anchor=anchor, stroke_width=max(4, size // 14), stroke_fill=OUT)
        d.text((x, y), s, font=f, fill=col, anchor=anchor, stroke_width=max(4, size // 14), stroke_fill=OUT)
    return im


def over(dst, im, x, y):
    """alpha-composite a PIL RGBA image on a uint8 RGB array, in place"""
    a = np.asarray(im); h, w = a.shape[:2]
    x0, y0 = max(0, x), max(0, y); x1, y1 = min(dst.shape[1], x + w), min(dst.shape[0], y + h)
    if x1 <= x0 or y1 <= y0: return
    s = a[y0 - y:y1 - y, x0 - x:x1 - x].astype(np.uint16); al = s[..., 3:]
    reg = dst[y0:y1, x0:x1]
    reg[:] = ((s[..., :3] * al + reg * (255 - al) + 127) // 255).astype(np.uint8)


def fit(text, maxw, size, fnt):
    """wrap and shrink a title until every line fits maxw"""
    import pf
    while True:
        f = pf.font(pf.FONT_CAP if fnt == 'cap' else pf.FONT_HAND, size)
        ls = pf._wrap(text, f, maxw)
        if (max(f.getlength(l) for l in ls) <= maxw and len(ls) <= 3) or size < 40: return ls, size
        size -= 6


def flat(col):
    """a plain card background with a soft light in the middle"""
    yy, xx = np.mgrid[0:VH, 0:VW]
    g = np.clip(1.25 - np.hypot((xx - VW / 2) / VW, (yy - VH / 2) / VH) * 1.1, 0.5, 1.25)[..., None]
    return np.clip(np.array(col) * g, 0, 255).astype(np.uint8)


FZ = {}
def fuzz(mood, size):
    import pf
    from PIL import Image
    if (mood, size) not in FZ:
        FZ[(mood, size)] = [s.resize((size, size), Image.LANCZOS) for s in pf.fuzz_sprites(mood)]
    return FZ[(mood, size)]


class Card:
    """full-screen title card: big number, title, the Fuzz bobbing"""
    def __init__(self, n, total, title):
        ls, sz = fit(title.upper(), 1120, 150, 'cap')
        lh = int(sz * 1.1); y0 = 600 - lh * (len(ls) - 1) / 2
        self.bg = flat(CARD_BG[(n - 1) % len(CARD_BG)])
        over(self.bg, text_layer(VW, VH, [(700, y0 - lh / 2 - 110, f'fact {n} of {total}', 84, 'hand', HL, 'lm')] +
                                 [(700, y0 + i * lh, l, sz, 'cap', CREAM, 'lm') for i, l in enumerate(ls)]), 0, 0)
    def frame(self, f):
        im = self.bg.copy()
        over(im, fuzz('shock', 480)[(f // 4) % 3], 130, 330 + int(14 * math.sin(f / 5)))
        return im


class Segment:
    """one episode, trimmed for the long video and drawn on a widescreen frame"""
    def __init__(self, item, n, total):
        import pf
        from PIL import Image
        self.m = m = importlib.import_module(f"ep{item['ep']}")
        self.ep = E = m.EP
        E.series = None; E.follow_at = None; E.end_tag_at = E.dur = 1e9       # no badge, chip, end card or fade
        pf.WATERMARK = Image.new('RGBA', (pf.W, pf.H), (0, 0, 0, 0))          # the brand moves to the wide frame's corner
        st, du = m.starts, m.durs
        self.loop = bool(E.loop); E.loop = False
        self.drop = 1 if self.loop else 0
        if self.loop:
            E.scenes = [s for s in E.scenes if s[0] < st[-1] - 0.5]
            E.chunks = E.chunks[:-1]
            E.chunks[-1]['t1'] = 1e9
            self.len = st[-2] + du[-2] + 0.75
        else:
            E.chunks[-1]['t1'] = 1e9
            self.len = st[-1] + du[-1] + 0.85
        self.nf = int(round(self.len * FPS)); self.len = self.nf / FPS
        ls, sz = fit(item['title'], PX - 90, 92, 'hand')
        lh = int(sz * 1.0)
        its = [(PX / 2, 330, str(n), 250, 'cap', HL, 'mm')]
        its += [(PX / 2, 540 + i * lh, l, sz, 'hand', CREAM, 'mm') for i, l in enumerate(ls)]
        self.left = text_layer(PX, VH, its)
        self.brand = text_layer(PX, 150, [(PX - 44, 80, 'pocketfuzzy', 72, 'hand', CREAM, 'rm')])
        self.n, self.total = n, total
        self.y0 = item.get('crop_top', CROP_Y0); self.y1 = self.y0 + CROP_Y1 - CROP_Y0   # shift up if a label is cut at the top
        import cv2
        yy, xx = np.mgrid[0:VH, 0:PW]
        d = np.hypot((xx - PW / 2) / (PW * 0.75), (yy - VH / 2) / (VH * 0.72))
        g = np.clip(1 - 0.28 * np.clip(d - 0.35, 0, 1) ** 1.4, 0.6, 1)[..., None] * np.array([1.02, 1.0, 0.96])
        self.vig = g.astype(np.float32)
        r = np.random.default_rng(1)
        self.grain = [np.repeat(r.normal(0, 2.5, (VH, PW, 1)), 3, 2).astype(np.float32) for _ in range(6)]

    def frame(self, f):
        import cv2, pf
        E = self.ep; t = f / FPS
        img = E.scene_frame(t, f).convert('RGBA')
        if E.corner_fuzz and E.hook:
            u = pf.hook_visibility(t, 1e9, False)
            if u > 0.02:
                sp = pf.corner_fuzz_sprites(E.corner_fuzz)[(f // 4) % 3]; k = int(pf.CORNER_FUZZ_SIZE * max(0.3, u))
                sp = sp.resize((k, k)) if k != pf.CORNER_FUZZ_SIZE else sp
                img.alpha_composite(sp, (int(pf.CORNER_FUZZ_POS[0] - k / 2), int(pf.CORNER_FUZZ_POS[1] - k / 2 + 6 * math.sin(t * 6))))
        # the blurred backdrop is taken before the text goes on, so captions don't smear into the sides
        clean = np.asarray(img.convert('RGB'))[self.y0:self.y1]
        tiny = cv2.GaussianBlur(cv2.resize(clean, (48, 27), interpolation=cv2.INTER_AREA), (0, 0), 2.2)
        out = cv2.convertScaleAbs(cv2.resize(tiny, (VW, VH), interpolation=cv2.INTER_CUBIC), alpha=0.5)
        pf.draw_hook(img, E.hook, t, 1e9, False)
        pf.draw_caption(img, t, E.chunks, 1e9)
        pic = cv2.resize(np.asarray(img.convert('RGB'))[self.y0:self.y1], (PW, VH), interpolation=cv2.INTER_AREA)
        pic = cv2.add(cv2.multiply(pic.astype(np.float32), self.vig), self.grain[(f // 2) % 6])
        out[:, PX:PX + PW] = cv2.convertScaleAbs(cv2.max(pic, 0.0))
        out[:, PX - 5:PX] = OUT; out[:, PX + PW:PX + PW + 5] = OUT
        over(out, self.left, 0, 0); over(out, self.brand, PX + PW, VH - 150)
        x0, w = 90, PX - 180                                      # how far through the video we are
        cv2.rectangle(out, (x0, 960), (x0 + w, 972), OUT, -1)
        cv2.rectangle(out, (x0, 960), (x0 + int(w * self.n / self.total), 972), HL, -1)
        return out

    def audio(self, path):
        import pf_audio as A
        cues, sfx = self.m.audio_plan()
        if self.drop: cues = cues[:-1]
        A.build(self.len, cues, [s for s in sfx if s[1] < self.len - 0.5], path, style=self.m.STYLE, loop=False)


def read_wav(p):
    with wave.open(p) as w: return np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, 2).astype(np.float32) / 32768


def write_wav(p, x):
    with wave.open(p, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())


def level(x, target=LUFS):
    """same loudness for every segment, measured by ffmpeg; peaks stay under -1.5 dB"""
    write_wav(f'/tmp/lv{os.getpid()}.wav', x)
    e = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', f'/tmp/lv{os.getpid()}.wav', '-af', 'ebur128', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    i = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', e)[-1])
    y = x * 10 ** ((target - i) / 20)
    pk = np.abs(y).max()
    return y * min(1, 0.84 / max(pk, 1e-9))


def encode(path, frames):
    tmp = path + '.tmp.mp4'
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{VW}x{VH}', '-r', str(FPS),
                          '-i', '-', '-c:v', 'libx264', '-crf', '26', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-g', '60',
                          '-video_track_timescale', '15360', tmp], stdin=subprocess.PIPE)
    n = 0
    for fr in frames: p.stdin.write(fr.tobytes()); n += 1
    p.stdin.close()
    if p.wait(): sys.exit(f'encode failed: {path}')
    return tmp, n


def voice(ep, name):
    if os.path.exists(f'ep{ep}_durs.json') and os.path.exists(f'ep{ep}_vo_0.wav'): return
    v, l = VOICES[name.lower()]
    r = subprocess.run([sys.executable, 'tts_lines.py', f'ep{ep}', v, l], capture_output=True, text=True)
    if r.returncode: sys.exit(r.stderr)
    if 'WARNING: the cut' in r.stderr:            # two lines ran together: voice them one at a time instead
        print(f'ep{ep}: lines ran together, re-voiced one line at a time', flush=True)
        subprocess.run([sys.executable, 'tts_lines.py', f'ep{ep}', v, l, '--legacy'], capture_output=True, check=True)


def seg_job(month, i):
    P = load(month); item = P[i]; base = os.path.join(mdir(month), f"seg_{item['ep']}_{i + 1}of{len(P)}")
    if os.path.exists(base + '.mp4') and os.path.exists(base + '.wav'): return
    import pf_audio as A
    voice(item['ep'], item['voice'])
    S = Segment(item, i + 1, len(P)); C = Card(i + 1, len(P), item['title']); cf = int(round(CARD * FPS))
    tmp, n = encode(base, (C.frame(f) if f < cf else S.frame(f - cf) for f in range(cf + S.nf)))
    S.audio(base + '.raw.wav'); a = level(read_wav(base + '.raw.wav')); os.remove(base + '.raw.wav')
    fo = int(0.45 * SR); a[-fo:] *= np.linspace(1, 0, fo)[:, None]
    fi = int(0.03 * SR); a[:fi] *= np.linspace(0, 1, fi)[:, None]
    x = np.zeros((int(round(n / FPS * SR)), 2), np.float32); c0 = int(round(CARD * SR))
    x[c0:c0 + len(a)] = a[:len(x) - c0]
    for s, t, g in ((A.whoosh(0.5), 0.0, 0.16), (A.pop(), 0.18, 0.16)):
        k = int(t * SR); x[k:k + len(s)] += np.asarray(s, np.float32)[:, None] * g
    write_wav(base + '.wav', x); os.replace(tmp, base + '.mp4')
    print(f"{i + 1}/{len(P)} ep{item['ep']} {n / FPS:.1f}s", flush=True)


ONES = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split()
TENS = 'x x twenty thirty forty fifty sixty seventy eighty ninety'.split()
def words(n): return ONES[n] if n < 20 else TENS[n // 10] + ('' if n % 10 == 0 else '-' + ONES[n % 10])


def bumpers(month):
    import pf_audio as A, pf_music
    P = load(month); N = len(P); D = mdir(month); mon = month_name(month)
    # intro: spoken, short
    json.dump([{'say': f'{words(N).capitalize()} weird facts from {mon.split()[0]}. Here we go.', 'cap': ''}], open('monthly_intro_lines.json', 'w'))
    subprocess.run([sys.executable, 'tts_lines.py', 'monthly_intro', 'am_fenrir', 'en-us'], capture_output=True, check=True)
    ln = max(INTRO, json.load(open('monthly_intro_durs.json'))[0] + 0.7); nf = int(round(ln * FPS))
    bg = flat((64, 74, 128))
    over(bg, text_layer(VW, VH, [(700, 420, f'{N} WEIRD FACTS', 150, 'cap', HL, 'lm'), (700, 570, f'from {mon}', 110, 'hand', CREAM, 'lm'),
                                 (700, 690, 'pocketfuzzy', 84, 'hand', CREAM, 'lm')]), 0, 0)
    def fr(f, mood, x, y, size, b):
        im = b.copy(); over(im, fuzz(mood, size)[(f // 4) % 3], x, y + int(14 * math.sin(f / 5))); return im
    tmp, _ = encode(D + '/intro', (fr(f, 'happy', 130, 310, 480, bg) for f in range(nf))); os.replace(tmp, D + '/intro.mp4')
    A.build(nf / FPS, [('monthly_intro_vo_0.wav', 0.3)], [(A.sparkles(), 0.1, 0.25, 0)], D + '/i.wav', style='jazz')
    write_wav(D + '/intro.wav', level(read_wav(D + '/i.wav')))
    # outro: the follow ask stays on screen only (house rule); the right half is empty for YouTube's end screen
    bg = flat((88, 66, 130)); nf = int(OUTRO * FPS)
    over(bg, text_layer(VW, VH, [(480, 640, 'pocketfuzzy', 130, 'hand', CREAM, 'mm'), (480, 760, 'follow for a', 72, 'hand', HL, 'mm'),
                                 (480, 840, 'weird fact every day', 72, 'hand', HL, 'mm')]), 0, 0)
    tmp, _ = encode(D + '/outro', (fr(f, 'happy', 290, 150, 380, bg) for f in range(nf))); os.replace(tmp, D + '/outro.mp4')
    m = pf_music.render('jazz', OUTRO)[:int(OUTRO * SR)]; m = np.pad(m, ((0, int(OUTRO * SR) - len(m)), (0, 0)))
    write_wav(D + '/outro.wav', level(m.astype(np.float32), LUFS - 5))


def ts(s): s = int(s); return f'{s // 3600}:{s % 3600 // 60:02d}:{s % 60:02d}' if s >= 3600 else f'{s // 60}:{s % 60:02d}'


def shrink(path, secs):
    """re-encode a little harder until the file fits Windsor's 100 MB YouTube upload limit"""
    src = path + '.full.mp4'; os.replace(path, src)
    for crf in (29, 32, 35):
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', src, '-c:v', 'libx264', '-preset', 'veryfast', '-crf', str(crf), '-pix_fmt', 'yuv420p',
                        '-c:a', 'copy', '-movflags', '+faststart', path], check=True)
        mb = os.path.getsize(path) / 1e6; print(f'shrunk to {mb:.0f} MB (crf {crf})', flush=True)
        if mb <= MAX_MB: break
    else: print(f'WARNING: still over {MAX_MB} MB; YouTube upload through Windsor will fail')


def assemble(month):
    P = load(month); D = mdir(month); N = len(P)
    bases = [D + '/intro'] + [f"{D}/seg_{r['ep']}_{i + 1}of{N}" for i, r in enumerate(P)] + [D + '/outro']
    miss = [b for b in bases if not os.path.exists(b + '.mp4')]
    if miss: sys.exit('missing segments: ' + ', '.join(miss))
    t = 0.0; chap = []; wavs = []
    for k, b in enumerate(bases):
        w = read_wav(b + '.wav'); wavs.append(w)
        if 1 <= k <= N: chap.append((0.0 if k == 1 else t, P[k - 1]['title']))      # YouTube needs the first chapter at 0:00
        t += len(w) / SR
    write_wav(D + '/all.wav', np.concatenate(wavs))
    open(D + '/list.txt', 'w').write(''.join(f"file '{b}.mp4'\n" for b in bases))
    out = f'{HERE}/pocketfuzzy_monthly_{month}.mp4'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', D + '/list.txt', '-i', D + '/all.wav', '-map', '0:v',
                    '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out], check=True)
    if os.path.getsize(out) > MAX_MB * 1e6: shrink(out, t)
    for (a, _), (b, n) in zip(chap, chap[1:]):
        if b - a < 10: print(f'WARNING: the chapter before "{n}" is under 10s; YouTube will ignore all chapters')
    mon = month_name(month); mins = round(t / 60)
    top = [r['title'] for r in P[:3]]
    open(f'{HERE}/pocketfuzzy_monthly_{month}_youtube.txt', 'w').write(
        f'TITLE\n{N} Weird Facts in {mins} Minutes ({mon})\n\nDESCRIPTION\nEvery weird little fact we animated in {mon.split()[0]}, in one video.\n'
        f'All original animation. Follow for a weird fact every day.\n\n' + '\n'.join(f'{ts(a)} {n}' for a, n in chap) + '\n')
    print(out, f'{t:.1f}s', N, 'facts; opens with', ', '.join(top))


def main():
    cmd, month = sys.argv[1], sys.argv[2]
    opt = lambda k: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else None
    if cmd == 'plan': plan(month, opt('--through'), (opt('--skip') or '').split(','))
    elif cmd == 'seg': seg_job(month, int(sys.argv[3]))
    elif cmd == 'worker':
        for i in range(int(sys.argv[3]), len(load(month)), 2):
            r = subprocess.run([sys.executable, 'monthly.py', 'seg', month, str(i)])
            if r.returncode: print('FAILED', load(month)[i]['ep'], flush=True)
    elif cmd == 'stills':
        import cv2
        P = load(month)
        for e in sys.argv[3].split(','):
            i = next(k for k, r in enumerate(P) if r['ep'] == e); voice(e, P[i]['voice'])
            S = Segment(P[i], i + 1, len(P)); im = [Card(i + 1, len(P), P[i]['title']).frame(10)]
            im += [S.frame(int(f)) for f in np.linspace(0, S.nf - 1, 5)]
            g = [cv2.resize(x, (960, 540), interpolation=cv2.INTER_AREA) for x in im]
            cv2.imwrite(f'{mdir(month)}/stills_{e}.jpg', np.vstack([np.hstack(g[j:j + 2]) for j in (0, 2, 4)])[..., ::-1])
            print(e, f'{S.len:.1f}s, last line dropped' if S.drop else f'{S.len:.1f}s')
    elif cmd == 'render':
        ps = [subprocess.Popen([sys.executable, 'monthly.py', 'worker', month, str(k)]) for k in (0, 1)]
        bumpers(month); [p.wait() for p in ps]; assemble(month)
    elif cmd == 'assemble': assemble(month)
    else: sys.exit(__doc__)


if __name__ == '__main__': main()

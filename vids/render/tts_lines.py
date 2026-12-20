"""Pocketfuzzy voiceover: Kokoro, tuned to sound less mechanical (Dec 9).

  python3 tts_lines.py epNN <voice> <lang> [speed] [--legacy]

What changed from the old per-line version:
- The whole script is read in ONE pass, so intonation carries from sentence to sentence
  (per-line synthesis restarted the same flat delivery on every line).
- The take is split back into lines at its natural pauses, and those pause lengths are kept
  (epNN_gaps.json, read by pf.timeline) instead of a fixed 0.24s gap. A short beat is added
  before the last line so the payoff lands.
- Default speed 1.05 (Kokoro's 1.0 drags a little for Shorts).
- A light voice polish: rumble cut, a little less boxiness, a little more presence, gentle
  compression and a faint room, so it doesn't sound like a dry robot in a vacuum.
--legacy keeps the old one-line-at-a-time behaviour.
Outputs: epNN_vo_<i>.wav per line, epNN_durs.json, epNN_gaps.json.
"""
import json, sys
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, lfilter, fftconvolve
from kokoro_onnx import Kokoro

args = [a for a in sys.argv[1:] if not a.startswith('--')]
LEGACY = '--legacy' in sys.argv
CHECK = '--check' in sys.argv     # print how Kokoro will pronounce each line, then exit (no audio)
ep, voice, lang = args[0], args[1], args[2]
sp = float(args[3]) if len(args) > 3 else (1.0 if LEGACY else 1.05)
k = Kokoro('/home/claude/tts/kokoro-v1.0.onnx', '/home/claude/tts/voices-v1.0.bin')
lines = json.load(open(f'{ep}_lines.json'))
N = len(lines)

# Pronunciation guard (Dec 12): Kokoro already says most real words right ("mistletoe" -> mˈɪsəltˌoʊ).
# A home-made respelling can make it worse ("Missle-toe" came out "miss-LEE-toe"), so only respell a word
# after checking it with --check, and keep proven fixes here. Keys are matched case-insensitively.
RESPELL = {
    'missle-toe': 'mistletoe', 'missel-toe': 'mistletoe', 'missletoe': 'mistletoe',   # undo bad respellings
    'phaethon': 'Fay-a-thon',
}
import re as _re
def fix_say(t):
    for bad, good in RESPELL.items():
        t = _re.sub(r'(?i)\b' + _re.escape(bad) + r'\b', good, t)
    return t
for l in lines:
    l['say'] = fix_say(l['say'])
if CHECK:
    for i, l in enumerate(lines):
        print(i, l['say']); print('   ', k.tokenizer.phonemize(l['say'], lang=lang))
    sys.exit()
PAYOFF_BEAT = 0.22        # extra pause before the last line
GAP_MIN, GAP_MAX = 0.12, 0.7


def peaking(x, sr, f0, gain_db, q=1.0):
    A = 10 ** (gain_db / 40); w = 2 * np.pi * f0 / sr; al = np.sin(w) / (2 * q)
    b = [1 + al * A, -2 * np.cos(w), 1 - al * A]; a = [1 + al / A, -2 * np.cos(w), 1 - al / A]
    return lfilter(np.array(b) / a[0], np.array(a) / a[0], x)


def compress(x, sr, thresh_db=-20, ratio=2.5, att=0.005, rel=0.09):
    env = np.zeros_like(x); e = 0.0
    ca, cr = np.exp(-1 / (att * sr)), np.exp(-1 / (rel * sr))
    ax = np.abs(x)
    for i in range(len(x)):
        c = ca if ax[i] > e else cr
        e = c * e + (1 - c) * ax[i]; env[i] = e
    lvl = 20 * np.log10(env + 1e-9)
    over = np.maximum(0, lvl - thresh_db)
    return x * 10 ** (-(over - over / ratio) / 20)


def polish(x, sr):
    x = sosfilt(butter(2, 75, 'highpass', fs=sr, output='sos'), x)
    x = peaking(x, sr, 320, -2.0, 0.9)        # less boxy
    x = peaking(x, sr, 3300, 2.5, 1.0)        # a bit more presence
    x = compress(x, sr)
    rng = np.random.default_rng(7)            # faint small room: 15ms predelay, ~0.2s decay
    n = int(0.22 * sr); t = np.arange(n) / sr
    ir = rng.normal(0, 1, n) * np.exp(-t / 0.055)
    ir = sosfilt(butter(2, 5500, 'lowpass', fs=sr, output='sos'), ir)
    ir = np.concatenate([np.zeros(int(0.015 * sr)), ir / np.abs(ir).sum()])
    wet = fftconvolve(x, ir)[: len(x)]
    x = x + wet * (np.abs(x).max() / (np.abs(wet).max() + 1e-9)) * 0.07
    return (x / (np.abs(x).max() + 1e-9) * 0.95).astype(np.float32)


def trim(a, sr, pre=0.02, post=0.06, th=0.012):
    idx = np.where(np.abs(a) > th)[0]
    if not len(idx):
        return a
    return a[max(0, idx[0] - int(pre * sr)): min(len(a), idx[-1] + int(post * sr))]


def silences(a, sr, win=0.02, th=0.008, min_len=0.08):
    w = int(win * sr)
    e = np.array([np.sqrt(np.mean(a[i:i + w] ** 2)) for i in range(0, len(a) - w, w)])
    out, s = [], None
    for i, quiet in enumerate(e < th):
        if quiet and s is None: s = i
        if not quiet and s is not None:
            if (i - s) * win >= min_len: out.append((s * win, (i - s) * win))
            s = None
    return out                                 # [(start_s, length_s)], interior pauses only


def pick_cuts(sil, total, lines):
    """Choose N-1 pauses, in order, that are long and near where each line should end."""
    chars = np.cumsum([len(l['say']) + 1 for l in lines])
    expect = [c / chars[-1] * total for c in chars[:-1]]
    M, K = len(sil), len(expect)
    if M < K:
        return None
    NEG = -1e9
    best = np.full((K, M), NEG); back = np.zeros((K, M), int)
    def score(j, m):
        st, ln = sil[m]
        return ln * 6 - abs(st + ln / 2 - expect[j]) * 1.5
    for m in range(M): best[0][m] = score(0, m)
    for j in range(1, K):
        run, arg = NEG, -1
        for m in range(M):
            if m - 1 >= 0 and best[j - 1][m - 1] > run: run, arg = best[j - 1][m - 1], m - 1
            if arg >= 0: best[j][m] = run + score(j, m); back[j][m] = arg
    m = int(np.argmax(best[K - 1])); picks = [m]
    for j in range(K - 1, 0, -1):
        m = back[j][m]; picks.append(m)
    return [sil[i] for i in reversed(picks)]


def write(segs, gaps, sr):
    durs = []
    for i, s in enumerate(segs):
        sf.write(f'{ep}_vo_{i}.wav', s, sr); durs.append(round(len(s) / sr, 3))
    json.dump(durs, open(f'{ep}_durs.json', 'w'))
    json.dump({str(i): g for i, g in enumerate(gaps)}, open(f'{ep}_gaps.json', 'w'))
    total = round(sum(durs) + sum(gaps), 2)
    print(ep, 'durs', durs, 'gaps', gaps, 'speech', round(sum(durs), 2), 'with gaps', total)
    # Growth playbook (Dec 12): loops run 12-18s on screen (VO about 9-16s), story episodes 25-35s (VO about 21-32s)
    if total < 9 or total > 32:
        print(f'WARNING {ep}: VO is {total}s. Loops want about 9-16s of VO, story episodes about 21-32s.', file=sys.stderr)
    elif 16 < total < 21:
        print(f'NOTE {ep}: VO is {total}s, between the loop and story ranges: tighten it into a loop or add a beat.', file=sys.stderr)


def per_line(sr_hint=24000):
    segs, sr = [], sr_hint
    for t in lines:
        a, sr = k.create(t['say'], voice=voice, speed=sp, lang=lang)
        segs.append(a)
    if not LEGACY:
        segs = [polish(s, sr) for s in segs]
    segs = [trim(s, sr) for s in segs]
    gaps = [0.24] * (N - 1)
    if not LEGACY and N > 1: gaps[-1] += PAYOFF_BEAT
    return segs, gaps, sr


if LEGACY or N == 1:
    segs, gaps, sr = per_line()
    if LEGACY:                                  # old behaviour: no gaps file, template's fixed gap applies
        durs = []
        for i, s in enumerate(segs):
            sf.write(f'{ep}_vo_{i}.wav', s, sr); durs.append(round(len(s) / sr, 3))
        json.dump(durs, open(f'{ep}_durs.json', 'w'))
        import os
        if os.path.exists(f'{ep}_gaps.json'): os.remove(f'{ep}_gaps.json')
        print(ep, durs, round(sum(durs), 2)); sys.exit()
    write(segs, gaps, sr); sys.exit()

full = ' '.join(l['say'].strip() for l in lines)
a, sr = k.create(full, voice=voice, speed=sp, lang=lang)
a = polish(a, sr)
cuts = pick_cuts(silences(a, sr), len(a) / sr, lines)
if not cuts:
    print('could not find a pause for every line; falling back to one line at a time', file=sys.stderr)
    segs, gaps, sr = per_line(sr)
    write(segs, gaps, sr); sys.exit()
_chars = np.cumsum([len(l['say']) + 1 for l in lines])
_exp = [c / _chars[-1] * len(a) / sr for c in _chars[:-1]]
for j, ((st, ln), e) in enumerate(zip(cuts, _exp)):
    if abs(st + ln / 2 - e) > 1.0:
        print(f'WARNING: the cut after line {j} is {st + ln / 2 - e:+.1f}s from where it should be; the voice may have run '
              f'two lines together. Add a pause in the say text (end the line with "...") and re-voice.', file=sys.stderr)
bounds = [0.0] + [st + ln / 2 for st, ln in cuts] + [len(a) / sr]
segs = [trim(a[int(bounds[i] * sr): int(bounds[i + 1] * sr)], sr) for i in range(N)]
gaps = [round(min(GAP_MAX, max(GAP_MIN, ln - 0.08)), 3) for _, ln in cuts]   # natural pause, minus the trim pads
gaps[-1] = round(gaps[-1] + PAYOFF_BEAT, 3)
write(segs, gaps, sr)

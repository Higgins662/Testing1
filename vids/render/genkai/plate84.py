"""Ep 84 without any text, watermark, corner Fuzz, grain or cross-fades: the version Genkai redraws."""
import sys, subprocess
import numpy as np
from PIL import Image
import ep84 as E
from pf import W, H, FPS, fuzz_sprites
E.overlay = lambda *a, **k: None
E.tag = lambda *a, **k: None
E.EP.xf = 0
N = int(round(E.DUR * FPS))
def frame(f): return E.EP.scene_frame(f / FPS, f).convert('RGB')
if __name__ == '__main__':
    if sys.argv[1] == 'info':
        print('DUR', round(E.DUR, 3), 'N', N, 'starts', [round(x, 2) for x in E.starts], 'B', [round(x, 2) for x in E.B], 'follow', round(E.FOLLOW_AT, 2))
        ref = Image.new('RGB', (1024, 1024), (240, 236, 226)); sp = fuzz_sprites('shock')[0].resize((760, 760), Image.LANCZOS); ref.paste(sp, (132, 132), sp); ref.save('hf84/fuzz_ref.png')
    else:
        i, n = int(sys.argv[1]), int(sys.argv[2]); a, b = N * i // n, N * (i + 1) // n
        p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '30', '-i', '-',
                              '-c:v', 'libx264', '-crf', '17', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', f'hf84/plate{i}.mp4'], stdin=subprocess.PIPE)
        for f in range(a, b): p.stdin.write(np.asarray(frame(f)).tobytes())
        p.stdin.close(); p.wait()

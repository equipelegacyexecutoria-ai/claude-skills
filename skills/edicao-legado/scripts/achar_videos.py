"""Acha onde cada vídeo da aula foi passado.
 - pelo SOM dentro da gravação do Zoom (2)  -> vídeo passado com som (vira "troca")
 - pela IMAGEM dentro do slide da gravação do expert (1) -> vídeo mudo no slide (pode virar "sobre")
uso: python achar_videos.py <trabalho> <pasta dos vídeos da aula>"""
import sys, subprocess
from pathlib import Path
import numpy as np
from scipy.signal import fftconvolve
sys.path.insert(0, str(Path(__file__).parent))
from comum import fmt, ler_json, envelope

T, PASTA = Path(sys.argv[1]), Path(sys.argv[2])
prep = ler_json(T / "prep.json")
HZ = 10
SLIDE = "crop=1252:700:68:172"   # área do slide na moldura da Legacy (1920x1080)


def onsets(e):
    d = np.clip(np.diff(e, prepend=e[0]), 0, None); return d - d.mean()


def melhores(a, b, top=3, sep=300):
    a = (a - a.mean()) / (a.std() + 1e-9); n = len(a)
    c = fftconvolve(b, a[::-1], mode="valid"); one = np.ones(n)
    s1 = fftconvolve(b, one, mode="valid"); s2 = fftconvolve(b * b, one, mode="valid")
    c = c / np.sqrt(np.maximum(s2 - s1 * s1 / n, 1e-6)) / np.sqrt(n)
    res = []
    for i in np.argsort(c)[::-1]:
        if all(abs(i - j) > sep for j, _ in res): res.append((int(i), float(c[i])))
        if len(res) >= top: break
    return res


def mini(src, extra="", ss=None, t=None):
    cmd = ["ffmpeg", "-v", "error"] + (["-ss", str(ss)] if ss is not None else []) + ["-i", str(src)] + \
          (["-t", str(t)] if t else []) + ["-vf", f"{extra}{',' if extra else ''}fps=2,scale=32:18:flags=area,format=gray",
                                           "-f", "rawvideo", "-"]
    x = np.frombuffer(subprocess.run(cmd, capture_output=True).stdout, np.uint8).reshape(-1, 576).astype(np.float32)
    x = x - x.mean(1, keepdims=True); return x / (x.std(1, keepdims=True) + 8)

E2 = onsets(envelope(T / "b2_16k.wav", HZ))
print("lendo a imagem do slide do bruto (1) (alguns minutos)...", flush=True)
S1 = mini(prep["b1"], SLIDE)
for v in sorted(PASTA.glob("*.mp4")):
    tmp = T / "_v.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(v), "-vn", "-ac", "1", "-ar", "16000", str(tmp)])
    print(f"\n== {v.name}")
    if tmp.exists() and tmp.stat().st_size > 1000:
        for lag, sc in melhores(onsets(envelope(tmp, HZ)), E2):
            t1 = lag / HZ + prep["b2_atraso"]
            print(f"  som no Zoom: bruto(1) {fmt(t1)} ({t1:.2f}s)  score {sc:.2f}")
        tmp.unlink()
    V = mini(v)
    W = min(40, len(V) - 1); w = V[5:5 + W]
    d = np.zeros(len(S1) - W)
    for k in range(W): d += np.abs(S1[k:len(S1) - W + k] - w[k]).mean(1)
    d /= W; j = int(d.argmin())
    print(f"  imagem no slide: bruto(1) {fmt((j - 5) / 2)} ({(j - 5) / 2:.1f}s)  dist {d[j]:.2f} (mediana {np.median(d):.2f}; "
          f"confiável se bem menor que a mediana)")

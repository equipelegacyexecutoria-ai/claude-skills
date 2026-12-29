"""Continua a MESMA música por baixo da CTA final num reel já pronto (regra do usuário, 22/12/2026:
"a cta final não cortar a música"). Não mexe na imagem nem na fala.

Uso: python musica_na_cta.py <video.mp4> <musica.mp3|m4a> <saida.mp4> [--imagem <video com CTA nova>]
A música tem de ser a mesma gravação do vídeo (correlação >= 0,8; senão, para). O ponto e o ganho são medidos no
canal lateral (L-R), onde a voz não aparece; o fade antigo é medido e completado; fade novo de 1,5 s no fim.
Erro "matmul"/ponto negativo ou "a faixa acaba antes": por silêncio na frente da música (ffmpeg -af adelay=15000:all=1) e rodar
de novo. Vídeo em que a música sobe e desce durante a fala (trilha nivelada, NV de 18/12/2026): este script confunde a
queda com a parada e dá pulo de volume; continue só depois do ponto em que ela zera, no nível médio dela (29/12/2026). Usar a faixa NIVELADA do vídeo (trilha_*_nivelada.wav), senão a música sobe durante a fala (Todo Dia Igual, 22/12/2026).
"""
import argparse, subprocess, sys
import numpy as np, soundfile as sf
from pathlib import Path
from scipy.signal import butter, sosfiltfilt, correlate, fftconvolve
ap = argparse.ArgumentParser(); ap.add_argument("video"); ap.add_argument("musica"); ap.add_argument("saida"); ap.add_argument("--imagem")
A_ = ap.parse_args(); V, IM, O = A_.video, A_.imagem or A_.video, A_.saida; SR = 48000
if Path(O).resolve() in (Path(V).resolve(), Path(IM).resolve()): sys.exit("a saída tem de ser outro arquivo")
def rd(f, sr=SR):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-map", "0:a:0", "-ac", "2", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).reshape(-1, 2).astype(float)
def lado(x, sr, a, b): return sosfiltfilt(butter(2, [a, b], "band", fs=sr, output="sos"), x[:, 0] - x[:, 1])
dur = float(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=duration", "-of", "csv=p=0", IM], capture_output=True, text=True).stdout)
N = int(round(dur * SR)); a = rd(V); fim_v = len(a) / SR
# ponto da música: um trecho de 8 s no terço final da fala, a 8 kHz
v8, m8 = lado(rd(V, 8000), 8000, 100, 3500), lado(rd(A_.musica, 8000), 8000, 100, 3500); cs = np.r_[0, np.cumsum(m8 ** 2)]; t0 = int(max(1, fim_v - 20)); q = v8[t0 * 8000:(t0 + 8) * 8000]
r = fftconvolve(m8, q[::-1], "valid") / (np.sqrt((cs[len(q):] - cs[:-len(q)]) * (q @ q)) + 1e-9); i = int(r.argmax())
print(f"música: ponto {i / 8000 - t0:.3f} s, correlação {r[i]:.2f}")
if r[i] < 0.8: sys.exit("não é a mesma gravação (ou o vídeo é mono): ache a faixa certa antes")
a = np.r_[a, np.zeros((max(0, N - len(a)), 2))][:N]; M = rd(A_.musica); A, MS = lado(a, SR, 80, 8000), lado(M, SR, 80, 8000)
o = int(round((i / 8000 - t0) * SR)); i0 = t0 * SR; x = A[i0:i0 + 4 * SR]; o += int(correlate(MS[o + i0 - 300:o + i0 + 4 * SR + 300], x, "valid").argmax()) - 300
if o + N > len(M): sys.exit("a faixa acaba antes do vídeo: emende um trecho dela")
B, m = MS[o:o + N], M[o:o + N]; h = 1200; ts = np.arange(5, N / SR - .1, .025); k = []
for t in ts:
    j = int(t * SR); y = B[j - h:j + h]; k.append((A[j - h:j + h] @ y) / (y @ y + 1e-12))
k = np.array(k); g0 = np.median(k[(ts > t0) & (ts < t0 + 8)]); rr = k / g0
f = next((j for j in range(len(ts) - 4) if t0 + 8 < ts[j] < N / SR - 1.7 and (rr[j:j + 3] < .8).all()), None)
if f is None: sys.exit("a música já vai até o fim: nada a fazer")
g = float(np.median(k[f - 6:f - 1])); rr = np.clip(k / g, 0, 1); z = next(j for j in range(f, len(rr)) if rr[j] < .06)
print(f"música parava em {ts[f]:.2f} s (zero em {ts[z]:.2f} s)")
env = np.interp(np.arange(N) / SR, np.r_[0, ts[f - 1], ts[f:z], ts[z]], np.r_[1, 1, np.minimum.accumulate(rr[f:z]), 0])
F = int(1.5 * SR); fo = np.ones(N); fo[-F:] = np.linspace(1, 0, F); W = str(Path(O).with_suffix("")) + "_mix.wav"
sf.write(W, a + m * g * ((1 - env) * fo)[:, None], SR, subtype="FLOAT")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", IM, "-i", W, "-map", "0:v", "-map", "1:a", "-af", "aresample=192000,alimiter=limit=0.965:attack=5:release=150:level=false:latency=true,aresample=48000",
                "-c:v", "copy", "-c:a", "aac", "-b:a", "320k", "-movflags", "+faststart", O], check=True); Path(W).unlink()
b = rd(O); n = [round(20 * np.log10(b[int(t * SR):int((t + .5) * SR)].std() + 1e-9)) for t in np.arange(b.shape[0] / SR - 4.5, b.shape[0] / SR - .5, .5)]
print("nível a cada 0,5 s no fim (dB):", n); print("fala igual:", round(np.corrcoef(a[:i0, 0], b[:i0, 0])[0, 1], 4))
if min(n[:6]) < -60: sys.exit("REPROVADO: ainda há silêncio na CTA")

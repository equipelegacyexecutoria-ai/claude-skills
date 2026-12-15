"""Nivela uma trilha que cresce muito (nota v6: 'a música no começo ficou muito baixa').
uso: nivelar_musica.py <musica> <ini_s> <dur_s> <saida.wav> [alvo_lufs=-15.5] [fator=0.85]
Mede o volume de curto prazo (3 s) e aplica ganho suave para deixar o começo perto do resto."""
import sys, subprocess, re, numpy as np, wave
m, ini, dur, out = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
alvo = float(sys.argv[5]) if len(sys.argv) > 5 else -15.5
fator = float(sys.argv[6]) if len(sys.argv) > 6 else 0.85
SR = 48000
raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(ini), '-t', str(dur), '-i', m, '-ac', '2', '-ar', str(SR),
                      '-f', 'f32le', '-'], capture_output=True).stdout
a = np.frombuffer(raw, np.float32).reshape(-1, 2).copy()
log = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-ss', str(ini), '-t', str(dur), '-i', m, '-af', 'ebur128',
                      '-f', 'null', '-'], capture_output=True, text=True).stderr
ts, ss = [], []
for l in log.splitlines():
    r = re.search(r't:\s*([\d.]+).*S:\s*(-?[\d.]+|-inf)', l)
    if r and r.group(2) != '-inf' and float(r.group(2)) > -70:
        ts.append(float(r.group(1)) - 1.5); ss.append(float(r.group(2)))   # S: janela de 3 s centrada
ts, ss = np.array(ts), np.array(ss)
k = 40  # suaviza ~4 s
ss = np.convolve(np.pad(ss, k // 2, mode='edge'), np.ones(k) / k, mode='same')[k // 2:-k // 2 or None][:len(ts)]
g = np.clip((alvo - ss) * fator, -8, 9)
t = np.arange(len(a)) / SR
gdb = np.interp(t, ts, g)
a *= (10 ** (gdb / 20))[:, None].astype(np.float32)
pk = np.abs(a).max()
if pk > 0.98: a *= 0.98 / pk
with wave.open(out, 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(a, -1, 1) * 32767).astype('<i2').tobytes())
for x in range(0, int(dur), 6):
    print(f'{x:3d}s  S {np.interp(x, ts, ss):6.1f}  ganho {np.interp(x, ts, g):+5.1f} dB')

"""Prepara a aula: sons, transcrição do expert, sincronia (1)x(2) e volumes.
uso: python preparar.py <trabalho> <bruto (1).mp4> <bruto (2).mp4>
gera: b1_16k.wav b2_16k.wav b1_48k.wav b2_48k.wav transcricao.json transcricao.txt prep.json"""
import sys, subprocess, wave
from pathlib import Path
import numpy as np
from scipy.signal import fftconvolve
sys.path.insert(0, str(Path(__file__).parent))
from comum import fmt, gravar_json, envelope, lufs, ALVO_LUFS, SR

T, B1, B2 = Path(sys.argv[1]), sys.argv[2], sys.argv[3]
T.mkdir(parents=True, exist_ok=True)


def extrair(src, dst, sr, ch):
    if not (T / dst).exists():
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-vn", "-ac", str(ch), "-ar", str(sr), "-c:a", "pcm_s16le",
                        str(T / dst)], check=True)
for src, dst, sr, ch in [(B1, "b1_16k.wav", 16000, 1), (B2, "b2_16k.wav", 16000, 1), (B1, "b1_48k.wav", SR, 2),
                         (B2, "b2_48k.wav", SR, 2)]:
    extrair(src, dst, sr, ch)
print("sons ok", flush=True)

# transcrição do expert (palavra a palavra)
if not (T / "transcricao.json").exists():
    import os, importlib.util   # GPU: as DLLs do CUDA (cublas/cudnn) vêm dos pacotes pip nvidia-*; pôr no caminho
    for _n in ("nvidia.cublas", "nvidia.cudnn"):
        _s = importlib.util.find_spec(_n)
        for _d in (_s.submodule_search_locations if _s else []):
            if (Path(_d) / "bin").is_dir():
                os.add_dll_directory(str(Path(_d) / "bin")); os.environ["PATH"] = str(Path(_d) / "bin") + os.pathsep + os.environ["PATH"]
    from faster_whisper import WhisperModel
    try: model = WhisperModel("large-v3-turbo", device="cuda", compute_type="float16")
    except Exception: model = WhisperModel("large-v3-turbo", device="cpu", compute_type="int8")
    w = wave.open(str(T / "b1_16k.wav")); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    segs, _ = model.transcribe(a, language="pt", word_timestamps=True, beam_size=5, vad_filter=True,
                               vad_parameters={"min_silence_duration_ms": 700, "speech_pad_ms": 200},
                               condition_on_previous_text=False,
                               initial_prompt="Aula do Legado Empresarial, Legacy Executoria, com o Lucas Selbach.")
    pal, linhas, ant = [], [], 0.0
    for s in segs:
        ws = [x for x in (s.words or []) if x.word.strip()]
        for x in ws: pal.append({"t": x.word.strip(), "ini": round(x.start, 2), "fim": round(x.end, 2)})
        if ws:
            if s.start - ant >= 8: linhas.append(f"~~ silêncio {s.start - ant:.0f}s ~~")
            linhas.append(f"[{fmt(s.start)}] ({s.start:.1f}s) {s.text.strip()}"); ant = s.end
    gravar_json(T / "transcricao.json", {"palavras": pal})
    (T / "transcricao.txt").write_text("\n".join(linhas) + "\n", encoding="utf-8")
print("transcrição ok", flush=True)


def trecho(p, t0, dur):
    w = wave.open(str(p)); sr = w.getframerate(); w.setpos(int(t0 * sr))
    return np.frombuffer(w.readframes(int(dur * sr)), np.int16).astype(np.float32), sr

# diferença (2)-(1) no trecho inicial, em que os dois têm o mesmo som
medidas = []
for t in (120, 240, 400):
    a, sr = trecho(T / "b1_16k.wav", t, 20); b, _ = trecho(T / "b2_16k.wav", t - 3, 26)
    if len(a) < sr * 20 or len(b) < sr * 26: continue
    c = fftconvolve(b, a[::-1], mode="valid"); k = int(c.argmax())
    nc = c[k] / np.sqrt((a * a).sum() * (b[k:k + len(a)] ** 2).sum() + 1)
    if nc > 0.8: medidas.append(3 - k / sr)
atraso = float(np.median(medidas)) if medidas else 0.03
# a partir de quando o Zoom fica em silêncio digital (deixou de repetir o expert)
e2 = envelope(T / "b2_16k.wav"); e1 = envelope(T / "b1_16k.wav")
b2_ini = None
for i in range(3000, min(len(e1), len(e2)) - 600):   # Zoom mudo por 60 s enquanto o expert fala
    if e2[i:i + 600].max() < 1 and (e1[i:i + 600] > 40).mean() > 0.5: b2_ini = i / 10; break
b2_ini = b2_ini or 1200.0

g_b1 = lufs(B1, 1500, 900); g_b2 = lufs(B2, b2_ini + 5)
prep = {"b1": B1, "b2": B2, "b2_atraso": round(atraso, 3), "b2_ini": b2_ini,
        "ganho_b1_db": round(ALVO_LUFS - g_b1, 1) if g_b1 else 0.0,
        "ganho_b2_db": round(ALVO_LUFS - g_b2, 1) if g_b2 else 0.0}
gravar_json(T / "prep.json", prep)
e1 = envelope(T / "b1_16k.wav", 1)
print(f"sincronia: Zoom {atraso*1000:.0f} ms adiantado ({len(medidas)} medidas) · Zoom só alunos a partir de {fmt(b2_ini)}")
print(f"volumes: expert {g_b1} LUFS -> ganho {prep['ganho_b1_db']} dB · alunos {g_b2} LUFS -> {prep['ganho_b2_db']} dB")
print("minuto a minuto (dB): expert | Zoom  — expert mudo + Zoom alto = vídeo tocando ou alunos")
e2m = envelope(T / "b2_16k.wav", 1)
for m in range(0, len(e1) // 60):
    x = e1[m * 60:(m + 1) * 60].mean(); y = e2m[m * 60:(m + 1) * 60].mean() if (m + 1) * 60 <= len(e2m) else 0
    print(f"{m:3d} min  {x:5.1f} | {y:5.1f}")

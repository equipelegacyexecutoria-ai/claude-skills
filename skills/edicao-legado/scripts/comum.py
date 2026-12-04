"""Funções comuns da skill edicao-legado."""
import json, subprocess, wave
from pathlib import Path
import numpy as np

FPS = 30000 / 1001
SR = 48000
ALVO_LUFS = -24.0


def fmt(s):
    s = max(s, 0); return f"{int(s // 3600)}:{int(s % 3600 // 60):02d}:{int(s % 60):02d}"


def ler_json(p): return json.loads(Path(p).read_text(encoding="utf-8-sig"))


def gravar_json(p, d): Path(p).write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")


def ff_nvenc():
    """ffmpeg que consegue usar NVENC; senão None (usar libx264)."""
    cands = ["ffmpeg", str(Path.home() / "Desktop/RENDER/ConectaZap Motions/node_modules/ffmpeg-static/ffmpeg.exe"),
             r"C:\Program Files\Topaz Labs LLC\Topaz Video AI\ffmpeg.exe"]
    for c in cands:
        try:
            r = subprocess.run([c, "-v", "error", "-f", "lavfi", "-i", "testsrc2=s=1920x1080:r=30", "-frames:v", "10",
                                "-c:v", "h264_nvenc", "-f", "null", "-"], capture_output=True, timeout=60)
            if r.returncode == 0: return c
        except Exception:
            pass
    return None


def envelope(wav, hz=10):
    """volume em dB (escala 0..90) por janela de 1/hz s de um wav mono 16 kHz"""
    w = wave.open(str(wav)); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32)
    hop = w.getframerate() // hz; m = len(a) // hop
    return 20 * np.log10(np.sqrt((a[:m * hop].reshape(m, hop) ** 2).mean(1)) + 1)


def lufs(arquivo, ss=0, t=None):
    cmd = ["ffmpeg", "-hide_banner", "-nostats", "-ss", str(ss)] + (["-t", str(t)] if t else []) + \
          ["-i", str(arquivo), "-map", "0:a:0", "-af", "ebur128", "-f", "null", "-"]
    err = subprocess.run(cmd, capture_output=True, text=True, errors="ignore").stderr
    vals = [l for l in err.splitlines() if "I:" in l and "LUFS" in l]
    try: return float(vals[-1].split("I:")[1].split("LUFS")[0])
    except Exception: return None


def sonda(p):
    j = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                                   "format=duration:stream=codec_type,r_frame_rate,width,height,channels",
                                   "-of", "json", str(p)], capture_output=True, text=True).stdout)
    v = next((s for s in j["streams"] if s["codec_type"] == "video"), None)
    a = next((s for s in j["streams"] if s["codec_type"] == "audio"), None)
    n, d = map(int, v["r_frame_rate"].split("/")) if v else (30, 1)
    return dict(dur=float(j["format"]["duration"]), fps=n / d, ntsc=d == 1001, tb=round(n / d),
                w=v["width"] if v else 0, h=v["height"] if v else 0, ch=a["channels"] if a else 0)

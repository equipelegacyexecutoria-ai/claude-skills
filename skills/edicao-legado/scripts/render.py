"""Renderiza a aula a partir de <trabalho>/edl.json.
  python render.py T audio        -> T/audio_final.f32 (48 kHz estéreo)
  python render.py T video        -> T/seg/NNN.mp4, um por trecho (reaproveita os que já existem)
  python render.py T juntar OUT   -> MP4 final"""
import sys, wave, subprocess, os
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import numpy as np
sys.path.insert(0, str(Path(__file__).parent))
from comum import ler_json, ff_nvenc, FPS, SR

T = Path(sys.argv[1]); cfg = ler_json(T / "edl.json"); itens = cfg["itens"]


def nframes(it):
    return round(it["t1"] * FPS) - round(it["t0"] * FPS) if it["tipo"] == "b1" else round(it["dur"] * FPS)


def osamp(F): return round(F / FPS * SR)


def ler(w, ini, n):
    out = np.zeros((n, 2), np.float32); a, b = max(ini, 0), min(ini + n, w.getnframes())
    if b > a:
        w.setpos(a); x = np.frombuffer(w.readframes(b - a), np.int16).reshape(-1, 2).astype(np.float32) / 32768
        out[a - ini:a - ini + len(x)] = x
    return out


def fade(x, ms=6):
    k = min(int(SR * ms / 1000), len(x) // 2); r = np.linspace(0, 1, k, dtype=np.float32)[:, None]
    x[:k] *= r; x[len(x) - k:] *= r[::-1]; return x


def audio():
    w1, w2 = wave.open(str(T / "b1_48k.wav")), wave.open(str(T / "b2_48k.wav"))
    g1, g2 = 10 ** (cfg["ganho_b1_db"] / 20), 10 ** (cfg["ganho_b2_db"] / 20)
    F = 0
    with open(T / "audio_final.f32", "wb") as out:
        for it in itens:
            nf = nframes(it); n = osamp(F + nf) - osamp(F)
            if it["tipo"] == "b1":
                s0 = osamp(round(it["t0"] * FPS))
                y = ler(w2, s0 - round(cfg["b2_atraso"] * SR), n) * g2
                y[(s0 + np.arange(n)) / SR < cfg["b2_ini"]] = 0
                x = ler(w1, s0, n) * g1 + y
            else:
                raw = subprocess.run(["ffmpeg", "-v", "error", "-i", it["arquivo"], "-vn", "-ac", "2", "-ar", str(SR),
                                      "-f", "f32le", "-"], capture_output=True).stdout
                v = np.frombuffer(raw, np.float32).reshape(-1, 2) * 10 ** (it["ganho_db"] / 20)
                x = np.zeros((n, 2), np.float32); m = min(n, len(v)); x[:m] = v[:m]
            out.write(fade(x).astype(np.float32).tobytes()); F += nf
    print("som ok", F, "quadros")

FF = ff_nvenc()
ENC = (["-c:v", "h264_nvenc", "-preset", "p6", "-tune", "hq", "-rc", "vbr", "-cq", "19", "-b:v", "14M", "-maxrate", "24M",
        "-bufsize", "30M"] if FF else ["-c:v", "libx264", "-preset", "fast", "-crf", "18"]) + \
      ["-g", "60", "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
       "-video_track_timescale", "30000", "-an"]
FF = FF or "ffmpeg"
NORM = "scale=1920:1080:flags=lanczos,setsar=1,fps=30000/1001"


def seg(k):
    it = itens[k]; nf = nframes(it); dst = T / "seg" / f"{k:03d}.mp4"
    if dst.exists() and dst.stat().st_size > 1000: return
    if it["tipo"] == "b1":
        t0 = round(it["t0"] * FPS) / FPS
        cmd = [FF, "-v", "error", "-y", "-ss", f"{t0:.4f}", "-i", cfg["b1"]]
        sob = it.get("sobre", [])
        if sob:
            fc, ult = [f"[0:v]{NORM}[b0]"], "b0"
            for j, o in enumerate(sob, 1):
                cmd += ["-i", o["arquivo"]]
                fc.append(f"[{j}:v]{NORM},setpts=PTS-STARTPTS+{o['ini'] - t0:.4f}/TB[o{j}]")
                fc.append(f"[{ult}][o{j}]overlay=eof_action=pass:format=auto[b{j}]"); ult = f"b{j}"
            cmd += ["-filter_complex", ";".join(fc), "-map", f"[{ult}]"]
        else:
            cmd += ["-vf", NORM]
    else:
        cmd = [FF, "-v", "error", "-y", "-i", it["arquivo"], "-vf", NORM + ",tpad=stop_mode=clone:stop_duration=2"]
    tmp = str(dst) + ".tmp.mp4"
    subprocess.run(cmd + ["-frames:v", str(nf)] + ENC + [tmp], check=True); os.replace(tmp, dst)
    print("ok", dst.name, nf, flush=True)

if __name__ == "__main__":
    if sys.argv[2] == "audio": audio()
    elif sys.argv[2] == "video":
        (T / "seg").mkdir(exist_ok=True)
        with ThreadPoolExecutor(3 if "nvenc" in " ".join(ENC) else 1) as ex: list(ex.map(seg, range(len(itens))))
        (T / "seg" / "lista.txt").write_text("".join(f"file '{k:03d}.mp4'\n" for k in range(len(itens))))
        print("vídeo ok", sum(nframes(it) for it in itens), "quadros")
    elif sys.argv[2] == "juntar":
        out = sys.argv[3]; Path(out).parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(T / "seg" / "lista.txt"),
                        "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", str(T / "audio_final.f32"), "-map", "0:v", "-map", "1:a",
                        "-c:v", "copy", "-af", "alimiter=limit=0.97:level=false", "-c:a", "aac", "-b:a", "320k",
                        "-movflags", "+faststart", "-shortest", out], check=True)
        print("pronto", out)

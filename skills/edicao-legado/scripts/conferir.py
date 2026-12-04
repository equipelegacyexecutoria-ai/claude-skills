"""Confere a aula pronta: minutagem de cada vídeo, quadros nas emendas e volumes.
uso: python conferir.py <trabalho> <final.mp4>   -> imprime a minutagem e gera <trabalho>/conferir.jpg (olhar!)"""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from comum import ler_json, fmt, lufs, sonda, FPS

T, MP4 = Path(sys.argv[1]), sys.argv[2]; cfg = ler_json(T / "edl.json")
F, pontos, marcas = 0, [], [0.5]
for it in cfg["itens"]:
    nf = round(it["t1"] * FPS) - round(it["t0"] * FPS) if it["tipo"] == "b1" else round(it["dur"] * FPS)
    if it["tipo"] == "video": pontos.append((it["nome"], F / FPS, (F + nf) / FPS, it["dur"]))
    for o in it.get("sobre", []):
        s = F / FPS + o["ini"] - round(it["t0"] * FPS) / FPS; pontos.append((Path(o["arquivo"]).stem + " (por cima)", s, s + o["dur"], 0))
    F += nf
d = sonda(MP4)["dur"]
print(f"duração {fmt(d)} (esperado {fmt(F / FPS)})\nMINUTAGEM DOS VÍDEOS NA AULA EDITADA:")
for nome, a, b, dur in pontos:
    print(f"  {nome}: {fmt(a)} a {fmt(b)}"); marcas += [a - 3, a + 3, (a + b) / 2, b - 2, b + 2, b + 6]
marcas.append(d - 1)
fr = T / "_q"; fr.mkdir(exist_ok=True)
for k, t in enumerate(marcas):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{max(t, 0):.2f}", "-i", MP4, "-frames:v", "1", "-vf", "scale=384:-1",
                    str(fr / f"{k:03d}.png")])
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(fr / "%03d.png"), "-vf", "tile=6x" + str(-(-len(marcas) // 6)),
                "-frames:v", "1", str(T / "conferir.jpg")])
print("quadros (ordem: início; por vídeo: 3s antes, 3s dentro, meio, 2s antes do fim, 2s e 6s depois; fim):", T / "conferir.jpg")
print("volume do expert (10 min):", lufs(MP4, 600, 600), "LUFS")
for nome, a, b, dur in pontos:
    if dur: print(f"volume {nome}:", lufs(MP4, a + 1, min(120, b - a - 2)), "LUFS")

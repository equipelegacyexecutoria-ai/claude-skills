"""Conferência do enquadramento do Clailton no vídeo final (usuário, 14/12/2026: "CORTOU A CABEÇA DO CLAILTON",
"CLAILTON TÁ MUITO EM CIMA, RESPEITE A SAFE ZONE", "A CADA CORTE SUBINDO E DESCENDO, MANTENHA O MESMO ENQUADRAMENTO").

Mede no MP4 renderizado, a cada ~0,33 s de cada plano em que o Clailton aparece:
- tela cheia: topo da cabeça (pele, td_comum.topo_cabeca) abaixo de TOPO_QA (260 px; cabeçalho do Reels até 250)
  e cabeça não cortada (pele encostando no y=0); boca acima de 1500 só avisa;
- tela dividida: topo da cabeça abaixo de EMENDA + COSTURA_ALT (fora da tarja e do desfoque da emenda);
- tela dividida com UM recorte só no vídeo inteiro (mesma escala e altura em toda dividida);
- olhos em tela cheia: quanto a altura dos olhos pula de um plano para o seguinte (aviso acima de 120 px).
Grava qa/enquadramento.jpg (os piores quadros, com linhas em 250, na emenda e em 1500) e qa/enquadramento.txt.

Código de saída: 0 = aprovado, 3 = reprovado.
Uso: python enquadramento_qa.py <trabalho> <final.mp4>
"""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
from td_comum import BOCA_K, COSTURA_ALT, EMENDA, H, MODELO_ROSTO, W, topo_cabeca  # noqa: E402

TOPO_QA = 200.0            # px: tela cheia, topo da cabeça acima disso reprova (15/12/2026: o aberto mira 250 no 5º percentil)
TOPO_AVISO = 250.0         # px: entre 200 e 250 só avisa (pico breve no cabeçalho)
BOCA_QA = 1500.0           # px: boca abaixo disso só avisa
DIV_TOPO_QA = EMENDA + COSTURA_ALT   # px: dividida, topo da cabeça acima disso (na tarja/desfoque) reprova
PULO_OLHOS = 120.0         # px: olhos que pulam mais que isso entre planos de tela cheia (aviso)
PASSO = 0.33               # s entre amostras dentro de um plano
ESC = 2                    # mede em 540x960


def quadro(video: str, t: float) -> np.ndarray:
    p = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.4f}", "-i", video, "-frames:v", "1",
                        "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True)
    return np.frombuffer(p.stdout[: W * H * 3], np.uint8).reshape(H, W, 3).copy()


def medir(img: np.ndarray, det, y0: int = 0):
    """(topo da cabeça, olhos y, boca y, largura do rosto) em px da saída, procurando só abaixo de y0."""
    peq = cv2.resize(img[y0:], (W // ESC, (H - y0) // ESC), interpolation=cv2.INTER_AREA)
    det.setInputSize((peq.shape[1], peq.shape[0]))
    _, fs = det.detect(peq)
    if fs is None or not len(fs):
        return None
    f = max(fs, key=lambda f: f[2] * f[3] * f[14])
    if f[14] < 0.7:
        return None
    cx, ey, fw = (f[0] + f[2] / 2) * ESC, (f[5] + f[7]) / 2 * ESC, f[2] * ESC
    boca = (f[11] + f[13]) / 2 * ESC
    tc = topo_cabeca(img[y0:], cx, ey, fw)
    topo = tc if tc is not None else ey - 0.85 * fw
    return topo + y0, ey + y0, boca + y0, fw


def main() -> None:
    T, V = Path(sys.argv[1]), sys.argv[2]
    tl = json.loads((T / "timeline.json").read_text(encoding="utf-8"))
    enq = json.loads((T / "enquadramento_td.json").read_text(encoding="utf-8"))
    fps = tl["fps"]
    det = cv2.FaceDetectorYN.create(str(MODELO_ROSTO), "", (W // ESC, H // ESC), 0.6, 0.3, 5000)
    problemas, avisos, ruins, olhos_planos = [], [], [], []
    # dividida com um recorte só
    div = {tuple(enq["segmentos"][p["seg"]]["dividida"]) for p in tl["planos"] if p["visivel"] and p["zoom"] == "dividida"}
    if len(div) > 1:
        problemas.append(f"tela dividida com {len(div)} recortes diferentes (tem que ser UM só no vídeo inteiro)")
    for p in tl["planos"]:
        if not p["visivel"] or p["zoom"] not in ("aberto", "fechado", "dividida"):
            continue
        dur = (p["f1"] - p["f0"]) / fps
        n = max(2, int(dur / PASSO) + 1)
        ts = [p["f0"] / fps + 0.02 + (dur - 0.06) * k / (n - 1) for k in range(n)]
        dividida = p["zoom"] == "dividida"
        ey_pl = []
        for t in ts:
            img = quadro(V, t)
            m = medir(img, det, EMENDA if dividida else 0)
            if m is None:
                continue
            topo, ey, boca, fw = m
            ey_pl.append(ey)
            if dividida:
                if topo < DIV_TOPO_QA:
                    ruins.append((DIV_TOPO_QA - topo, t, img, f"dividida: cabeça em y={topo:.0f} (emenda+desfoque {DIV_TOPO_QA})"))
            else:
                if topo <= 3:
                    ruins.append((999, t, img, "tela cheia: CABEÇA CORTADA no topo"))
                elif topo < TOPO_QA:
                    ruins.append((TOPO_QA - topo, t, img, f"tela cheia: cabeça em y={topo:.0f} (área segura {TOPO_QA:.0f})"))
                elif topo < TOPO_AVISO:
                    avisos.append(f"{t:.2f}s: tela cheia: cabeça em y={topo:.0f} (acima de {TOPO_AVISO:.0f}, pico breve)")
                if boca > BOCA_QA:
                    avisos.append(f"{t:.2f}s: boca em y={boca:.0f} (abaixo de {BOCA_QA:.0f}, sob a legenda do Instagram)")
        if ey_pl and not dividida:
            olhos_planos.append((p["f0"] / fps, p["f1"] / fps, ey_pl[0], ey_pl[-1]))
    for (t0, t1, _, ey1), (u0, _, ey2, _) in zip(olhos_planos, olhos_planos[1:]):
        if abs(u0 - t1) < 0.05 and abs(ey2 - ey1) > PULO_OLHOS:
            avisos.append(f"{u0:.2f}s: olhos pulam {ey2 - ey1:+.0f}px no corte (tela cheia)")
    for dif, t, _, txt in ruins:
        problemas.append(f"{t:.2f}s: {txt}")
    rel = ["ENQUADRAMENTO: " + ("REPROVADO" if problemas else "APROVADO")] + problemas + ["aviso: " + a for a in avisos]
    (T / "qa").mkdir(exist_ok=True)
    (T / "qa" / "enquadramento.txt").write_text("\n".join(rel) + "\n", encoding="utf-8")
    print("\n".join(rel[:40]))
    if ruins:
        w_, h_ = 270, 480
        piores = sorted(ruins, key=lambda r: -r[0])[:8]
        folha = Image.new("RGB", (len(piores) * (w_ + 6), h_ + 40), (20, 20, 20))
        dr = ImageDraw.Draw(folha)
        try:
            fonte = ImageFont.truetype("arial.ttf", 13)
        except OSError:
            fonte = ImageFont.load_default()
        for k, (_, t, img, txt) in enumerate(piores):
            im = Image.fromarray(cv2.cvtColor(img, cv2.COLOR_BGR2RGB)).resize((w_, h_))
            d = ImageDraw.Draw(im)
            for y, cor in ((250, (255, 60, 60)), (EMENDA, (60, 200, 255)), (1500, (255, 200, 0))):
                d.line([(0, y * h_ / H), (w_, y * h_ / H)], fill=cor, width=2)
            folha.paste(im, (k * (w_ + 6), 40))
            dr.text((k * (w_ + 6) + 4, 4), f"{t:.2f}s", fill=(255, 220, 0), font=fonte)
            dr.text((k * (w_ + 6) + 4, 20), txt[:42], fill=(255, 120, 120), font=fonte)
        folha.save(T / "qa" / "enquadramento.jpg", quality=88)
        print("folha:", T / "qa" / "enquadramento.jpg")
    sys.exit(3 if problemas else 0)


if __name__ == "__main__":
    main()

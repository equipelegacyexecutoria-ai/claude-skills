"""Enquadramento da tela dividida: rotação do bruto + recortes 9:16 (aberto, fechado, dividida).

- Rotação: o bruto da tela dividida vem em 4K com a câmera DEITADA e sem metadado de rotação.
  Testa as 4 rotações com o detector de rosto e fica com a que acha o rosto em pé.
- Rosto (YuNet) a cada 0,5 s nos trechos do corte; mediana por segmento (tomada).
- Desde 14/12/2026 (padrão): UM aberto e UMA dividida para o vídeo inteiro (enquadramento_fixo: câmera parada,
  cabeça inteira no pior caso, área segura do Reels). TD_ENQ_POR_TOMADA=1 volta ao recorte por tomada abaixo.
- Recortes por segmento (antigo), sempre medidos no quadro girado:
    aberto   rosto = 30% da largura, centro do rosto em y = 30% da altura
    fechado  punch-in de 1,5x (1,25x se o bruto já vier fechado), rosto em y = 33%
    dividida plano aberto "descido": faixa 1080x(1920-EMENDA) com o rosto a 62% da altura do quadro
  Nunca amplia mais que UPSCALE_MAX; se o bruto não deixar, fica o mais aberto possível (aviso).

Saída: <trabalho>/enquadramento_td.json
Uso: python enquadrar_td.py <trabalho> [--rot 0|90|180|270]
"""
from __future__ import annotations

import argparse
import subprocess
import sys
import threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from td_comum import (BOCA_K, BOCA_MAX, DIVIDIDA_BOCA_MAX, DIVIDIDA_ROSTO_CY, DIVIDIDA_TOPO_MIN, EMENDA,  # noqa: E402
                      ENQ_POR_TOMADA, FECHADO_FATOR, FECHADO_FATOR_MIN, H, MODELO_ROSTO, TOPO_CHEIA,
                      ROSTO_ABERTO, ROSTO_CY_ABERTO, ROSTO_MAX, UPSCALE_MAX, W,
                      gravar_json, ler_json, rect_zoom, topo_cabeca, transpose_filtro)

PARALELO = 6
_local = threading.local()
GPU = "cuda" in subprocess.run(["ffmpeg", "-hide_banner", "-hwaccels"], capture_output=True, text=True).stdout


def detector(w: int, h: int):
    import cv2
    chave = (w, h)
    if getattr(_local, "chave", None) != chave:
        _local.det = cv2.FaceDetectorYN.create(str(MODELO_ROSTO), "", (w, h), 0.6, 0.3, 5000)
        _local.chave = chave
    return _local.det


def quadros(fonte: str, t0: float, dur: float, fps: float, rot: int, larg: int, w0: int, h0: int):
    """Quadros girados e reduzidos (larg = largura do quadro girado)."""
    rw, rh = (h0, w0) if rot in (90, 270) else (w0, h0)
    alt = int(round(larg * rh / rw / 2) * 2)
    t = transpose_filtro(rot)
    vf = f"fps={fps}," + (f"{t}," if t else "") + f"scale={larg}:{alt}"
    base = ["ffmpeg", "-v", "error"]
    for hw in ([["-hwaccel", "cuda"]] if GPU else []) + [[]]:
        p = subprocess.run(base + hw + ["-ss", f"{t0:.3f}", "-i", fonte, "-t", f"{dur:.3f}", "-vf", vf,
                                        "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True)
        if p.returncode == 0 and p.stdout:
            break
    n = len(p.stdout) // (larg * alt * 3)
    return np.frombuffer(p.stdout[: n * larg * alt * 3], np.uint8).reshape(n, alt, larg, 3), rw / larg


def melhor_rosto(img) -> list[float] | None:
    """[x, y, w, h, confiança, olhos_x, olhos_y] (olhos = ponto médio entre os dois olhos do YuNet)."""
    h, w = img.shape[:2]
    _, fs = detector(w, h).detect(img)
    if fs is None or not len(fs):
        return None
    f = max(fs, key=lambda f: f[2] * f[3] * f[14])
    olhos = [(float(f[4]) + float(f[6])) / 2, (float(f[5]) + float(f[7])) / 2]
    return [float(v) for v in f[:4]] + [float(f[14])] + olhos if f[14] >= 0.7 else None


def detectar_rotacao(fonte: str, segs: list[dict], w0: int, h0: int) -> tuple[int, dict]:
    ts = [s["src_in"] + (s["src_out"] - s["src_in"]) / 2 for s in segs]
    ts = [ts[int(i)] for i in np.linspace(0, len(ts) - 1, min(6, len(ts)))]
    placar = {}
    for rot in (0, 90, 270, 180):
        tot = 0.0
        for t in ts:
            fr, _ = quadros(fonte, t, 0.05, 30, rot, 720, w0, h0)
            if len(fr):
                f = melhor_rosto(fr[0])
                tot += f[4] if f else 0
        placar[rot] = round(tot, 2)
        if rot == 0 and tot >= 0.85 * len(ts):
            break                                   # em pé já na orientação original
    return max(placar, key=placar.get), placar


def recorte(cx: float, cy: float, fw: float, rw: int, rh: int, larg_rosto: float, cy_alvo: float,
            aspecto: float) -> tuple[list[float], float]:
    """Recorte [x, y, w, h] (aspecto = w/h) com o rosto ocupando larg_rosto da largura e o centro do
    rosto em cy_alvo da altura. Limitado ao quadro e a UPSCALE_MAX. Devolve (rect, larg_real_do_rosto)."""
    w_max = min(rw, rh * aspecto)
    w = min(max(fw / larg_rosto, min(W / UPSCALE_MAX, w_max)), w_max)
    h = w / aspecto
    x = min(max(cx - w / 2, 0), rw - w)
    y = min(max(cy - cy_alvo * h, 0), rh - h)
    return [round(x, 1), round(y, 1), round(w, 1), round(h, 1)], fw / w


def enquadramento_fixo(todos: np.ndarray, rw: int, rh: int, avisos: list[str]) -> dict:
    """UM aberto e UMA dividida para o vídeo inteiro (usuário, 14/12/2026: "CLAILTON A CADA CORTE SUBINDO E
    DESCENDO, MANTENHA O MESMO ENQUADRAMENTO"; "CORTOU A CABEÇA DO CLAILTON"; "RESPEITE A SAFE ZONE").
    A câmera é parada: recortar pela mediana de cada tomada fazia o quadro pular a cada corte.
    todos = amostras de 0,5 s [x, y, w, h, olhos x, olhos y, topo da cabeça] (px do bruto girado).
    - aberto: rosto ROSTO_ABERTO da largura, centro do rosto em ROSTO_CY_ABERTO; o topo da cabeça no PIOR caso
      (ponto mais alto que ele chega) fica abaixo de TOPO_CHEIA e a boca acima de BOCA_MAX. Bruto apertado
      (cabeça perto do topo do bruto): o recorte encosta no topo do bruto e APROXIMA até a cabeça descer para
      TOPO_CHEIA (aproximar a partir da borda de cima desce a cabeça no quadro);
    - dividida: faixa 1080 x (1920-EMENDA); topo da cabeça no pior caso abaixo de DIVIDIDA_TOPO_MIN (emenda +
      desfoque + folga); escala o mais perto possível da do aberto que deixe a boca acima de DIVIDIDA_BOCA_MAX."""
    fw = todos[:, 2]
    cx = float(np.median(todos[:, 0] + fw / 2))
    cy = float(np.median(todos[:, 1] + todos[:, 3] / 2))
    topo = float(np.min(todos[:, 6]))                         # pior caso: o ponto mais alto da cabeça no vídeo (dividida)
    topo_cheia = float(np.percentile(todos[:, 6], 5))         # tela cheia: 5º percentil (picos breves podem subir um pouco)
    boca = float(np.percentile(todos[:, 5] + BOCA_K * fw, 95))
    fw_med = float(np.median(fw))

    # ---- aberto
    w_max = min(rw, rh * W / H)
    w = min(max(fw_med / ROSTO_ABERTO, min(W / UPSCALE_MAX, w_max)), w_max)
    w_min = W / UPSCALE_MAX
    while True:
        h = w * H / W
        y_cab = topo_cheia - TOPO_CHEIA / H * h               # y máximo para a cabeça caber com folga
        y_boca = boca - BOCA_MAX / H * h                      # y mínimo para a boca não descer demais
        y = min(cy - ROSTO_CY_ABERTO * h, y_cab)
        y = max(y, min(y_boca, y_cab))                        # a cabeça inteira tem prioridade sobre a boca
        y = min(max(y, 0.0), rh - h)
        if y <= y_cab + 0.5 or w <= w_min + 0.5:
            break
        w = max(w_min, w * 0.98)                              # encostado no topo do bruto: aproxima 2% e tenta de novo
    x = min(max(cx - w / 2, 0.0), rw - w)
    ab = [round(x, 1), round(y, 1), round(w, 1), round(h, 1)]
    topo_ab = (topo - y) / h * H
    if topo_ab < TOPO_CHEIA - 1:
        avisos.append(f"aberto: no pior caso o topo da cabeça fica em y={topo_ab:.0f} (área segura {TOPO_CHEIA:.0f}); "
                      f"o bruto não tem espaço acima da cabeça")

    # ---- dividida
    alt = H - EMENDA
    esc_max = min(rw / W, rh / alt)
    esc = min(max(w / W, (boca - topo) / max(1.0, DIVIDIDA_BOCA_MAX - DIVIDIDA_TOPO_MIN)), esc_max)
    dw, dh = W * esc, alt * esc
    y_cab = topo - (DIVIDIDA_TOPO_MIN - EMENDA) * esc
    cy_band = (DIVIDIDA_ROSTO_CY * H - EMENDA) / alt
    dy = min(max(min(cy - cy_band * dh, y_cab), 0.0), rh - dh)
    dx = min(max(cx - dw / 2, 0.0), rw - dw)
    dv = [round(dx, 1), round(dy, 1), round(dw, 1), round(dh, 1)]
    topo_dv = EMENDA + (topo - dy) / esc
    boca_dv = EMENDA + (boca - dy) / esc
    if topo_dv < DIVIDIDA_TOPO_MIN - 1:
        avisos.append(f"dividida: no pior caso o topo da cabeça fica em y={topo_dv:.0f} (mínimo {DIVIDIDA_TOPO_MIN})")
    if boca_dv > DIVIDIDA_BOCA_MAX + 1:
        avisos.append(f"dividida: com a cabeça inteira a boca chega a y={boca_dv:.0f} quando ele se inclina")
    print(f"enquadramento fixo: aberto {ab} (topo da cabeça no pior caso y={topo_ab:.0f}), "
          f"dividida {dv} (topo y={topo_dv:.0f}, boca p95 y={boca_dv:.0f})", flush=True)
    return {"aberto": ab, "dividida": dv, "topo_pior": round(topo, 1), "boca_p95": round(boca, 1),
            "topo_aberto_px": round(topo_ab, 1), "topo_dividida_px": round(topo_dv, 1)}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("trabalho")
    ap.add_argument("--rot", type=int, choices=[0, 90, 180, 270])
    a = ap.parse_args()
    T = Path(a.trabalho)
    corte = ler_json(T / "corte.json")
    fonte, segs = corte["fonte"], corte["segmentos"]
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                        "-of", "csv=p=0", fonte], capture_output=True, text=True)
    w0, h0 = [int(v) for v in r.stdout.strip().split("\n")[0].split(",")[:2]]
    if a.rot is None:
        rot, placar = detectar_rotacao(fonte, segs, w0, h0)
    else:
        rot, placar = a.rot, {}
    rw, rh = (h0, w0) if rot in (90, 270) else (w0, h0)
    print(f"bruto {w0}x{h0}, rotação {rot}° -> {rw}x{rh} {placar}", flush=True)

    def detectar(s: dict):
        fr, esc = quadros(fonte, s["src_in"], s["src_out"] - s["src_in"], 2, rot, 1080, w0, h0)
        out = []
        for k, img in enumerate(fr):
            f = melhor_rosto(img)
            if f:
                tc = topo_cabeca(img, f[0] + f[2] / 2, f[6], f[2])       # topo real da cabeça (pele)
                out.append((s["dst_in"] + k * 0.5, [f[0] * esc, f[1] * esc, f[2] * esc, f[3] * esc, f[5] * esc, f[6] * esc,
                                                    (tc * esc) if tc is not None else (f[6] - 0.85 * f[2]) * esc]))
        return out

    with ThreadPoolExecutor(PARALELO) as ex:
        res = list(ex.map(detectar, segs))
    todos = np.array([f for r_ in res for _, f in r_])
    if not len(todos):
        raise SystemExit("nenhum rosto encontrado no bruto")
    g = np.median(todos, axis=0)
    avisos = []
    saida = []
    alt_div = H - EMENDA
    fixo = None if ENQ_POR_TOMADA else enquadramento_fixo(todos, rw, rh, avisos)
    for k, (s, r_) in enumerate(zip(segs, res)):
        fs_k = np.array([f for _, f in r_]) if r_ else np.array([g])
        if not r_:
            avisos.append(f"seg{k:02d}: rosto não achado, uso a mediana geral")
        fx, fy, fw, fh, ox, oy, _ = np.median(fs_k, axis=0)
        cx, cy = fx + fw / 2, fy + fh / 2
        if fixo:                                             # 14/12/2026: o mesmo recorte em todas as tomadas
            ab = fixo["aberto"]
            la = fw / ab[2]
        else:
            ab, la = recorte(cx, cy, fw, rw, rh, ROSTO_ABERTO, ROSTO_CY_ABERTO, W / H)
        fator = FECHADO_FATOR if la <= ROSTO_ABERTO * 1.12 else FECHADO_FATOR_MIN
        fator = min(fator, ROSTO_MAX / la, ab[2] / (W / UPSCALE_MAX))
        # regra do usuário (28/09/2026, TD e edição simples): todo zoom mantém a altura dos olhos. O
        # fechado é o aberto ampliado em volta do ponto entre os olhos, que fica parado no quadro
        olhos = [round(float(ox), 1), round(float(oy), 1)]
        fe = [round(v, 1) for v in rect_zoom(ab, olhos, fator)]
        lf = la * fator
        if fixo:
            dv = fixo["dividida"]
        else:
            # dividida: mesma escala do aberto; a faixa de baixo mostra o rosto a 62% do quadro
            esc_ab = ab[2] / W                                   # px do bruto por px do quadro
            dw, dh = W * esc_ab, alt_div * esc_ab
            cy_band = (DIVIDIDA_ROSTO_CY * H - EMENDA) / alt_div
            dv = [min(max(cx - dw / 2, 0), rw - dw), min(max(cy - cy_band * dh, 0), rh - dh), dw, dh]
        if fe[2] < W / UPSCALE_MAX:
            avisos.append(f"seg{k:02d}: fechado ampliado {W / fe[2]:.2f}x")
        # olhos a cada 0,5 s (tempo do corte): o plano_td põe os olhos na mesma linha em cada troca de zoom
        olhos_t = [[round(t, 2), round(float(f[4]), 1), round(float(f[5]), 1), round(float(f[2]), 1), round(float(f[6]), 1)]
                   for t, f in r_]                          # [t, olhos x, olhos y, largura do rosto, topo da cabeça]
        saida.append({"k": k, "rosto": [round(float(cx), 1), round(float(cy), 1), round(float(fw), 1)],
                      "olhos": olhos, "olhos_t": olhos_t, "aberto": ab, "fechado": fe,
                      "dividida": [round(v, 1) for v in dv],
                      "rosto_aberto": round(la, 3), "rosto_fechado": round(lf, 3), "amostras": len(r_)})
    la_med = float(np.median([s["rosto_aberto"] for s in saida]))
    if la_med > ROSTO_ABERTO * 1.15:
        avisos.append(f"bruto fechado: no plano mais aberto possível o rosto ocupa {la_med:.0%} da largura "
                      f"(padrão {ROSTO_ABERTO:.0%}); o fechado usa {FECHADO_FATOR_MIN}x")
    # queixo no quadro aberto (para a legenda não subir no rosto)
    gravar_json(T / "enquadramento_td.json", {"fonte": fonte, "rot": rot, "wh0": [w0, h0], "wh_rot": [rw, rh],
                                              "rotacao_placar": placar, "fixo": fixo, "segmentos": saida,
                                              "avisos": avisos})
    print(f"ok: {len(saida)} segmentos; rosto no aberto ~{la_med:.0%} da largura")
    for av in avisos:
        print("  aviso:", av)


if __name__ == "__main__":
    main()

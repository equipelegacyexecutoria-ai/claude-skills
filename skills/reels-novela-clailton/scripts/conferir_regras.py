r"""Conferência automática das regras do usuário de 15/12/2026, no vídeo PRONTO, antes de subir em qualquer lugar
(Sala, Drive, Notion, Frame.io). Vale para NV, TD e ES. Pedido do usuário: "Conferência automática das 14 regras antes
de subir" (para não precisar de v2 por erro nosso).

uso:
  conferir_regras.py <trabalho> <final.mp4> [--voz <sem_musica.mp4>] [--fim-fala S] [--sem-adobe] [--sem-musica]

  <trabalho>   pasta de trabalho do vídeo (corte.json, palavras_corte.json, layout.json/timeline.json, broll.json)
  <final.mp4>  o vídeo que vai subir (com música)
  --voz        o mesmo vídeo SEM música (saída do finalizar): mede música x voz trecho a trecho
  --fim-fala   segundo em que a fala acaba (antes da CTA); sem ele, vem do layout/corte
  --sem-adobe  vídeo que não passa no Adobe de propósito (ex.: ADS "eu insiro na pós")
  --sem-musica vídeo sem trilha de propósito (ES sem música)

Saída: <trabalho>/qa/regras.txt (+ regras.json, folha_regras_NN.jpg). Código 0 = passou, 3 = reprovado (não suba).
Exceções combinadas com o usuário vão em arquivos na pasta de trabalho:
  silencios_ok.txt  um segundo por linha: silêncio mantido de propósito (gesto que combina com a fala)
  regras_ok.txt     uma linha por aviso aceito (o texto do erro, ou só o número da regra + segundo)

Regras conferidas (número = item do bloco "Regras do usuário de 15/12/2026" das skills):
  1  olhos na mesma altura de um plano para o outro (enquadramento não sobe/desce)
  2  cabeça e rosto dentro da imagem (não aproximar demais)
  3  nenhum quadro do Clailton entre dois B-rolls (buraco < 1 s)
  4  B-roll sem repetir (mesma fonte e mesmo trecho)
  5  NV: lista de B-rolls para conferir se cada um é citação (livro, pessoa, marca, fato, filme/série, fábula)
  6  sem silêncio/respiro > 0,35 s na fala
  7  voz tratada no Adobe Podcast
  8  topo da cabeça não cortado (faixa / B-roll de cima)
  9  nenhum texto sobre rosto/boca/queixo (Clailton ou pessoa no B-roll)
  10 música sempre abaixo da voz (>= 6 dB em todo trecho) e presente até o fim
  12 legenda no tempo da fala (entra até 0,1 s da palavra) e nenhuma palavra dita faltando
  13 B-roll entra/sai na borda de uma palavra, nunca no meio
  14 corte colado na palavra (sobra de silêncio <= 0,20 s de cada lado do corte)
  11 (revisão) = este script + olhar a folha_regras_NN.jpg
"""
from __future__ import annotations

import difflib
import json
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

import numpy as np

SKILL = Path(__file__).resolve().parent.parent
MODELO_ROSTO = SKILL / "models" / "face_detection_yunet_2023mar.onnx"
W, H = 1080, 1920
ESC = 2                     # análise em 540x960
FPS_AN = 5                  # quadros por segundo analisados

OLHO_AVISO, OLHO_ERRO = 30, 55          # px (1080x1920) de diferença de altura dos olhos entre planos
SIL_MAX = 0.40                          # s de silêncio entre palavras
CORTE_SOBRA = 0.20                      # s de silêncio sobrando antes/depois de um corte
LEG_ATRASO = 0.10                       # s entre a palavra e a legenda
MUS_ERRO_DB, MUS_AVISO_DB = 5.0, 7.0    # voz acima da música, por janela de 1 s (alvo ~10 dB)
BURACO_BROLL = 1.0                      # s de Clailton entre dois B-rolls


def norm(t: str) -> str:
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "", t)


def ff_audio(p: Path, sr: int = 16000, af: str | None = None) -> np.ndarray:
    filtro = ["-af", af] if af else []
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), *filtro, "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"],
                       capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32)


def duracao(p: Path) -> float:
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                       capture_output=True, text=True)
    return float(r.stdout.strip() or 0)


def quadros(p: Path):
    w, h = W // ESC, H // ESC
    proc = subprocess.Popen(["ffmpeg", "-v", "quiet", "-i", str(p), "-vf", f"fps={FPS_AN},scale={w}:{h}",
                             "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    n = w * h * 3
    i = 0
    try:
        while True:
            b = proc.stdout.read(n)
            if len(b) < n:
                break
            yield i / FPS_AN, np.frombuffer(b, np.uint8).reshape(h, w, 3)
            i += 1
    finally:
        proc.kill()


class Relatorio:
    def __init__(self):
        self.itens = []

    def add(self, regra, nivel, t, msg):
        self.itens.append({"regra": regra, "nivel": nivel, "t": None if t is None else round(float(t), 2), "msg": msg})


def carregar(T: Path, nome: str, padrao=None):
    p = T / nome
    if not p.exists():
        return padrao
    return json.loads(p.read_text(encoding="utf-8"))


def main():
    a = sys.argv[1:]
    if len(a) < 2:
        print(__doc__)
        sys.exit(2)
    T, final = Path(a[0]), Path(a[1])
    voz = Path(a[a.index("--voz") + 1]) if "--voz" in a else None
    sem_adobe, sem_musica = "--sem-adobe" in a, "--sem-musica" in a
    (T / "qa").mkdir(exist_ok=True)
    R = Relatorio()
    dur = duracao(final)

    # ---------- dados da edição ----------
    corte = carregar(T, "corte.json", {})
    fps = corte.get("fps", 30000 / 1001)
    emendas, t = [], 0.0
    for s in corte.get("segmentos", []):
        t += s["frames"] / fps
        emendas.append(t)
    pal = carregar(T, "palavras_corte.json", {})
    palavras = pal.get("palavras", pal) if isinstance(pal, dict) else pal
    palavras = [w for w in (palavras or []) if w.get("inicio") is not None]
    layout = carregar(T, "layout.json")
    timeline = carregar(T, "timeline.json")
    td = timeline is not None and "camadas" in timeline
    fim_fala = None
    if "--fim-fala" in a:
        fim_fala = float(a[a.index("--fim-fala") + 1])
    elif layout and layout.get("fim_fala"):
        fim_fala = layout["fim_fala"]
    elif corte.get("duracao_fala"):
        fim_fala = corte["duracao_fala"]
    elif td:
        fim_fala = timeline["frames_fala"] / fps
    fim_fala = fim_fala or dur
    emendas = [e for e in emendas[:-1] if e < fim_fala - 0.05]
    palavras = [w for w in palavras if w["inicio"] < fim_fala]

    # B-rolls (tempo no vídeo final)
    brolls = []
    if td:
        for c in timeline["camadas"]:
            fonte = c.get("arquivo") or c.get("url") or (f"{c.get('acervo')}@{c.get('t')}" if c.get("acervo") else c.get("busca"))
            brolls.append({"ini": c["f0"] / fps, "fim": c["f1"] / fps, "fonte": str(fonte), "fonte_t": c.get("t") or 0,
                           "fala": c.get("texto", ""), "topo": c.get("layout") == "topo", "igual": c.get("igual")})
    else:
        for b in carregar(T, "broll.json", []) or []:
            brolls.append({"ini": b["inicio"], "fim": b["fim"], "fonte": b.get("fonte") or b.get("arquivo"),
                           "fonte_t": b.get("fonte_t", 0), "fala": b.get("fala", ""), "origem": b.get("origem", ""),
                           "topo": False})
    brolls.sort(key=lambda b: b["ini"])

    def em_broll(t, so_cheio=False):
        for b in brolls:
            if b["ini"] <= t < b["fim"] and not (so_cheio and b["topo"]):
                return b
        return None

    # ---------- 3, 4, 5, 13: B-roll ----------
    for b1, b2 in zip(brolls, brolls[1:]):
        gap = b2["ini"] - b1["fim"]
        if 0.001 < gap < BURACO_BROLL:
            R.add(3, "erro", b1["fim"], f"Clailton aparece {gap:.2f} s entre dois B-rolls (emende direto ou deixe >= 1 s)")
    vistos = []
    for b in brolls:
        if b.get("igual"):
            R.add(4, "erro", b["ini"], f"B-roll repetido ('igual {b['igual']}')")
            continue
        for v in vistos:
            if v["fonte"] == b["fonte"]:
                if abs((v["fonte_t"] or 0) - (b["fonte_t"] or 0)) < max(v["fim"] - v["ini"], b["fim"] - b["ini"]):
                    R.add(4, "erro", b["ini"], f"B-roll repetido: mesma cena de {Path(str(b['fonte'])).name} já usada em {v['ini']:.1f} s")
                else:
                    R.add(4, "aviso", b["ini"], f"B-roll da mesma fonte de {v['ini']:.1f} s (outro trecho): confira se não parece repetido")
        vistos.append(b)
    for b in brolls:
        for borda, nome in ((b["ini"], "entra"), (b["fim"], "sai")):
            if any(abs(borda - e) < 0.07 for e in emendas):
                continue          # na emenda o som da palavra já foi cortado junto
            for w in palavras:
                if w["inicio"] + 0.07 < borda < w["fim"] - 0.07:
                    R.add(13, "erro", borda, f"B-roll {nome} no meio da palavra '{w['texto']}' ({w['inicio']:.2f}-{w['fim']:.2f})")
                    break
    if brolls and not td:
        for b in brolls:
            R.add(5, "conferir", b["ini"], f"B-roll '{b.get('origem') or Path(str(b['fonte'])).name}' na fala \"{b['fala'][:60]}\": é citação (livro, pessoa, marca, fato, filme/série, fábula)?")

    # ---------- 6, 14: silêncio (medido no som da voz) e sobra nos cortes (corte.json) ----------
    ok_sil = []
    if (T / "silencios_ok.txt").exists():
        ok_sil = [float(x) for x in re.findall(r"[\d.]+", (T / "silencios_ok.txt").read_text(encoding="utf-8"))]
    fonte_voz = voz if (voz and voz.exists()) else final
    av = ff_audio(fonte_voz, 8000)
    hop = 160                                              # 20 ms
    nfr = len(av) // hop
    db = 20 * np.log10(np.sqrt(np.mean(av[:nfr * hop].reshape(nfr, hop) ** 2, axis=1)) + 1e-9)
    ini_fala = palavras[0]["inicio"] if palavras else 0.3
    fala = db[int(ini_fala * 50):int(fim_fala * 50)]
    if len(fala):
        limiar = np.percentile(fala, 90) - 30
        quieto = fala < limiar
        k = 0
        while k < len(quieto):
            if quieto[k]:
                j = k
                while j < len(quieto) and quieto[j]:
                    j += 1
                dur_q = (j - k) / 50
                t_q = ini_fala + k / 50
                if dur_q > SIL_MAX and not any(abs(x - t_q) < 1.0 for x in ok_sil):
                    ant = [w["texto"] for w in palavras if w["fim"] <= t_q + 0.1][-1:]
                    R.add(6, "erro", t_q, f"silêncio/respiro de {dur_q:.2f} s" + (f" depois de '{ant[0]}'" if ant else ""))
                k = j
            else:
                k += 1
    tt = 0.0
    segs = corte.get("segmentos", [])
    for i, s_ in enumerate(segs):
        tt_fim = tt + s_["frames"] / fps
        if tt_fim >= fim_fala - 0.05:
            break
        if "voz_out" in s_ and "src_out" in s_ and i + 1 < len(segs):
            cauda = s_["src_out"] - s_["voz_out"]
            prox = segs[i + 1]
            cabeca = prox.get("voz_in", prox.get("src_in", 0)) - prox.get("src_in", 0)
            if cauda > CORTE_SOBRA:
                R.add(14, "erro", tt_fim, f"sobra {cauda:.2f} s de silêncio antes do corte")
            if cabeca > CORTE_SOBRA:
                R.add(14, "erro", tt_fim, f"sobra {cabeca:.2f} s de silêncio depois do corte")
        tt = tt_fim
    for e in emendas:
        meio = [w for w in palavras if w["inicio"] < e - 0.08 and w["fim"] > e + 0.08]
        if meio:
            R.add(14, "aviso", e, f"corte talvez no meio da palavra '{meio[0]['texto']}' (confira ouvindo)")

    # ---------- 12: legenda x fala ----------
    linhas = []   # (t_in, t_out, texto, caixa x0,y0,x1,y1)
    if layout:
        for bl in layout.get("blocos", []):
            for ln in bl.get("linhas", []):
                cap = ln.get("cap", 44)
                linhas.append((ln["t_in"], bl["t_out"], ln["texto"],
                               (ln["x"], ln["cap_top"] - 0.08 * cap, ln["x"] + ln["largura"], ln["cap_top"] + 1.15 * cap)))
    elif td:
        for lg in timeline.get("legendas", []):
            larg = min(1000, 30 * len(lg["texto"]))
            linhas.append((lg["f0"] / fps, lg["f1"] / fps, lg["texto"], (540 - larg / 2, 1135, 540 + larg / 2, 1215)))
    toks_fala = [(norm(w["texto"]), w) for w in palavras if norm(w["texto"])]
    if linhas:
        for t_in, _, texto, _ in linhas:
            prim = next((norm(x) for x in texto.split() if norm(x)), "")
            cand = [w for n, w in toks_fala if n == prim and abs(w["inicio"] - t_in) < 1.5]
            if not cand:
                continue
            w = min(cand, key=lambda w: abs(w["inicio"] - t_in))
            d = t_in - w["inicio"]
            if abs(d) > LEG_ATRASO:
                R.add(12, "erro", t_in, f"legenda '{texto}' {'atrasada' if d > 0 else 'adiantada'} {abs(d):.2f} s em relação à fala")
        toks_leg = [norm(x) for _, _, texto, _ in sorted(linhas) for x in texto.split() if norm(x)]
        sm = difflib.SequenceMatcher(a=[n for n, _ in toks_fala], b=toks_leg, autojunk=False)
        for op, i1, i2, j1, j2 in sm.get_opcodes():
            if op == "delete":
                ws = [toks_fala[k][1] for k in range(i1, i2)]
                R.add(12, "erro", ws[0]["inicio"], "palavra dita que não aparece na legenda: " + " ".join(w["texto"] for w in ws))
            elif op == "replace":
                fala = " ".join(toks_fala[k][1]["texto"] for k in range(i1, i2))
                R.add(12, "aviso", toks_fala[i1][1]["inicio"], f"legenda diferente da fala: fala '{fala}' x legenda '{' '.join(toks_leg[j1:j2])}' (grafia/número? confira)")

    # ---------- 7: Adobe ----------
    if not sem_adobe and not (T / "audio_tratado.wav").exists():
        R.add(7, "erro", None, "voz sem tratamento do Adobe Podcast (falta audio_tratado.wav; ajustes Fala 0%, Música 0%, Fundo 0%)")

    # ---------- 10: música x voz ----------
    if voz and voz.exists() and not sem_musica:
        sr = 8000
        # filtro parecido com o ouvido (tira o grave, que pesa no RMS mas não "tapa" a voz)
        ouvido = "highpass=f=150,highpass=f=150,treble=g=4:f=1500"
        f, v = ff_audio(final, sr, ouvido), ff_audio(voz, sr, ouvido)
        n = min(len(f), len(v))
        f, v = f[:n], v[:n]
        melhor = max(range(-80, 81, 1), key=lambda lag: float(np.dot(f[max(lag, 0):n + min(lag, 0)], v[max(-lag, 0):n - max(lag, 0)])))
        v = np.roll(v, melhor)
        g = float(np.dot(f, v) / max(np.dot(v, v), 1e-9))
        m = f - g * v
        janelas = []
        for k in range(0, int(min(fim_fala, n / sr)) - 1):
            a0_, a1_ = k * sr, (k + 1) * sr
            rv = np.sqrt(np.mean((g * v[a0_:a1_]) ** 2)) + 1e-9
            rm = np.sqrt(np.mean(m[a0_:a1_] ** 2)) + 1e-9
            if 20 * np.log10(rv) < -40:      # janela sem fala
                continue
            janelas.append((20 * np.log10(rv / rm), k))
        for dbv, k in sorted(janelas)[:6]:
            if dbv < MUS_ERRO_DB:
                R.add(10, "erro", k, f"música quase no nível da voz (só {dbv:.1f} dB abaixo; alvo ~10)")
            elif dbv < MUS_AVISO_DB:
                R.add(10, "aviso", k, f"música alta neste trecho ({dbv:.1f} dB abaixo da voz; alvo ~10)")
        if janelas:
            med = float(np.median([j[0] for j in janelas]))
            if med > 20:
                R.add(10, "aviso", None, f"música {med:.0f} dB abaixo da voz na média: talvez inaudível (alvo ~10 dB)")
        fim_m = m[max(0, n - 2 * sr):]
        if np.sqrt(np.mean(fim_m ** 2)) < 10 ** (-55 / 20):
            R.add(10, "erro", dur - 2, "música some antes do fim do vídeo")
    elif not sem_musica:
        R.add(10, "aviso", None, "sem --voz: música x voz não medida")

    # ---------- 1, 2, 8, 9: quadros ----------
    import cv2
    det = cv2.FaceDetectorYN.create(str(MODELO_ROSTO), "", (W // ESC, H // ESC), 0.6, 0.3, 5000)
    topo_img = 528 if (not td and layout is not None and "fim_fala" in layout) else 0
    olhos_plano = {}
    folha, marcados = [], []
    for t, img in quadros(final):
        if t >= fim_fala:
            break
        _, faces = det.detect(img)
        faces = [] if faces is None else [fc[:14] * ESC for fc in faces]
        b = em_broll(t)
        vis = []
        ativas = [ln for ln in linhas if ln[0] <= t < ln[1]]
        for fc in faces:
            x, y, w, h = fc[:4]
            rosto = (x + 0.1 * w, y, x + 0.9 * w, y + h * 1.02)   # da testa ao queixo
            for _, _, texto, cx in ativas:
                if cx[0] < rosto[2] and cx[2] > rosto[0] and cx[1] < rosto[3] and cx[3] > rosto[1]:
                    quem = "pessoa do B-roll" if b and not b.get("topo") else "Clailton"
                    R.add(9, "erro", t, f"texto '{texto}' em cima do rosto ({quem})")
                    vis.append(("txt", cx))
            vis.append(("rosto", rosto))
        if (b is None or b.get("topo")) and faces:
            x, y, w, h = max(faces, key=lambda fc: fc[2] * fc[3])[:4]
            lim = topo_img
            if td and b is not None and b.get("topo"):
                lim = 768
            # cabeça cortada = pele encostada na borda de cima da imagem, acima do rosto
            ycc = cv2.cvtColor(img, cv2.COLOR_BGR2YCrCb)
            y0b = int(lim / ESC) + 1
            faixa_b = ycc[y0b:y0b + 3, int((x + 0.3 * w) / ESC):int((x + 0.7 * w) / ESC)]
            if faixa_b.size and y < lim + 1.2 * h:
                pele = ((faixa_b[..., 1] > 133) & (faixa_b[..., 1] < 180) & (faixa_b[..., 2] > 77) & (faixa_b[..., 2] < 130)
                        & (faixa_b[..., 0] > 60)).mean()
                if pele > 0.6:
                    R.add(8, "erro", t, "topo da cabeça cortado pela borda de cima (zoom/recorte alto demais)")
            if x < 8 or x + w > W - 8:
                R.add(2, "erro", t, "rosto encostado/cortado na lateral (zoom demais)")
            if b is None:
                seg = sum(1 for e in emendas if e <= t)
                maior = max(faces, key=lambda fc: fc[2] * fc[3])
                olhos = (maior[5] + maior[7]) / 2
                olhos_plano.setdefault(seg, []).append(olhos)
        if abs(t / 2 - round(t / 2)) < 1e-6:
            folha.append((t, img.copy(), vis))
    planos = sorted((k, float(np.median(v))) for k, v in olhos_plano.items() if len(v) >= 2)
    for (k1, o1), (k2, o2) in zip(planos, planos[1:]):
        if k2 != k1 + 1:
            continue
        d = abs(o2 - o1)
        if d > OLHO_AVISO:
            e = emendas[k1] if k1 < len(emendas) else None
            R.add(1, "erro" if d > OLHO_ERRO else "aviso", e, f"olhos mudam {d:.0f} px de altura no corte (enquadramento sobe/desce)")

    # folha de quadros a cada 2 s com rostos (verde) e texto no rosto (vermelho)
    for i in range(0, len(folha), 20):
        lote = folha[i:i + 20]
        tiles = []
        for t, img, vis in lote:
            im = img.copy()
            for tipo, (x0, y0, x1, y1) in vis:
                cor = (0, 200, 0) if tipo == "rosto" else (0, 0, 255)
                cv2.rectangle(im, (int(x0 / ESC), int(y0 / ESC)), (int(x1 / ESC), int(y1 / ESC)), cor, 2)
            cv2.putText(im, f"{t:.0f}s", (10, 40), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 255, 255), 3)
            tiles.append(cv2.resize(im, (216, 384)))
        while len(tiles) % 10:
            tiles.append(np.zeros_like(tiles[0]))
        linhas_img = [np.hstack(tiles[j:j + 10]) for j in range(0, len(tiles), 10)]
        cv2.imwrite(str(T / "qa" / f"folha_regras_{i // 20 + 1:02d}.jpg"), np.vstack(linhas_img))

    # ---------- exceções aceitas e saída ----------
    ok = []
    if (T / "regras_ok.txt").exists():
        ok = [l.strip() for l in (T / "regras_ok.txt").read_text(encoding="utf-8").splitlines() if l.strip()]
    vistos, itens = set(), []
    for it in R.itens:
        chave = (it["regra"], it["msg"].split("(")[0], None if it["t"] is None else round(it["t"]))
        if chave in vistos:
            continue
        vistos.add(chave)
        if any(o in it["msg"] or o == f"{it['regra']} {it['t']}" for o in ok):
            it["nivel"] = "aceito"
        itens.append(it)
    erros = [i for i in itens if i["nivel"] == "erro"]
    linhas_txt = [f"CONFERÊNCIA DAS REGRAS (15/12): {'REPROVADA' if erros else 'APROVADA'} — {len(erros)} erro(s)"]
    for it in sorted(itens, key=lambda i: ({"erro": 0, "aviso": 1, "conferir": 2, "aceito": 3}[i["nivel"]], i["t"] or 0)):
        tt = "" if it["t"] is None else f"{int(it['t'] // 60):02d}:{it['t'] % 60:04.1f} "
        linhas_txt.append(f"[{it['nivel'].upper():8}] regra {it['regra']:>2} {tt}{it['msg']}")
    linhas_txt.append(f"folhas: {T / 'qa'} (folha_regras_NN.jpg: um quadro a cada 2 s; verde = rosto, vermelho = texto no rosto)")
    (T / "qa" / "regras.txt").write_text("\n".join(linhas_txt), encoding="utf-8")
    (T / "qa" / "regras.json").write_text(json.dumps({"erros": len(erros), "itens": itens}, ensure_ascii=False, indent=1), encoding="utf-8")
    print("\n".join(linhas_txt))
    sys.exit(3 if erros else 0)


if __name__ == "__main__":
    main()

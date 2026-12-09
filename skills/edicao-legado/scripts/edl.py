"""Lista de cortes (edl.json) a partir de prep.json + aula.json.
uso: python edl.py <trabalho>"""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).parent))
from comum import fmt, ler_json, gravar_json, envelope, lufs, sonda, ALVO_LUFS

T = Path(sys.argv[1]); prep = ler_json(T / "prep.json"); aula = ler_json(T / "aula.json")
GAP_MIN = aula.get("silencio_min", 6.0); FOLGA = aula.get("folga", 1.0)
pal = ler_json(T / "transcricao.json")["palavras"]
INI = aula["inicio"]; FIM = aula.get("fim") or pal[-1]["fim"] + 1.5

vids = []
for v in aula.get("videos", []):
    i = sonda(v["arquivo"]); v = dict(v, dur=v.get("dur") or i["dur"])
    if v["modo"] == "troca" and "ganho_db" not in v:
        l = lufs(v["arquivo"]); v["ganho_db"] = round(ALVO_LUFS - l, 1) if l else 0.0
    vids.append(v)
trocas = [(v["ini"], v.get("retomar") or v["ini"] + v["dur"], v) for v in vids if v["modo"] == "troca"]

a = envelope(T / "b1_16k.wav"); b = envelope(T / "b2_16k.wav")
n = min(len(a), len(b)); a, b = a[:n], b[:n]
act = (a > 40) | ((b > 40) & (np.arange(n) > prep["b2_ini"] * 10))
cortes = []; i = int(INI * 10)
while i < min(int(FIM * 10), n):
    if not act[i]:
        j = i
        while j < n and not act[j]: j += 1
        g0, g1 = i / 10, j / 10
        if g1 - g0 >= GAP_MIN and g1 < FIM and not any(g0 - 1 < y and g1 + 1 > x for x, y, _ in trocas):
            cortes.append((g0 + FOLGA, g1 - FOLGA))
        i = j
    i += 1
# cortes manuais (ex.: pausa do expert com barulho de fundo): "cortar": [[ini, fim], ...] em aula.json
for x, y in aula.get("cortar", []):
    cortes = [(a0, a1) for a0, a1 in cortes if a1 < x or a0 > y] + [(x, y)]
cortes.sort()

itens, t = [], INI
for x, y, k in sorted([(x, y, None) for x, y in cortes] + trocas, key=lambda z: z[0]):
    if x > t: itens.append({"tipo": "b1", "t0": round(t, 3), "t1": round(x, 3)})
    if k: itens.append({"tipo": "video", "nome": Path(k["arquivo"]).stem, "arquivo": k["arquivo"], "dur": k["dur"],
                        "ganho_db": k["ganho_db"]})
    t = max(t, y)
itens.append({"tipo": "b1", "t0": round(t, 3), "t1": round(FIM, 3)})
for v in vids:
    if v["modo"] != "sobre": continue
    for it in itens:
        if it["tipo"] == "b1" and it["t0"] <= v["ini"] < it["t1"]:
            it.setdefault("sobre", []).append({"arquivo": v["arquivo"], "ini": v["ini"], "dur": min(v["dur"], it["t1"] - v["ini"])})
cfg = dict(prep, itens=itens, cortes=cortes, saida=aula.get("saida", "aula"))
gravar_json(T / "edl.json", cfg)
dur = sum((it["t1"] - it["t0"]) if it["tipo"] == "b1" else it["dur"] for it in itens)
print(f"{len(itens)} trechos · {len(cortes)} silêncios cortados ({sum(y - x for x, y in cortes):.0f}s) · duração final {fmt(dur)}")

"""Projeto para o Premiere (XML Final Cut 7 / xmeml v5) com a mesma montagem do MP4.
V1 expert + vídeos trocados · V2 vídeos por cima · A1/A2 expert · A3/A4 alunos (Zoom) · A5/A6 som dos vídeos
uso: python premiere.py <trabalho> <saida.xml>   (no Premiere: Arquivo > Importar)"""
import sys, html
from pathlib import Path
from urllib.parse import quote
sys.path.insert(0, str(Path(__file__).parent))
from comum import ler_json, sonda, FPS

T, OUT = Path(sys.argv[1]), Path(sys.argv[2]); cfg = ler_json(T / "edl.json"); itens = cfg["itens"]
esc = lambda s: html.escape(str(s), quote=False)
url = lambda p: "file://localhost/" + quote(str(Path(p)).replace("\\", "/"), safe="/:")
rate = lambda ntsc=True, tb=30: f"<rate><timebase>{tb}</timebase><ntsc>{'TRUE' if ntsc else 'FALSE'}</ntsc></rate>"
SEQ = rate(); ARQ = {}; N = [0]


def fref(p):
    if p in ARQ: return f'<file id="{ARQ[p][0]}"/>', ARQ[p][1]
    i = sonda(p); fid = f"file-{len(ARQ) + 1}"; ARQ[p] = (fid, i); r = rate(i["ntsc"], i["tb"])
    m = (f"<video><samplecharacteristics>{r}<width>{i['w']}</width><height>{i['h']}</height>"
         "<pixelaspectratio>square</pixelaspectratio></samplecharacteristics></video>")
    if i["ch"]:
        m += (f"<audio><samplecharacteristics><depth>16</depth><samplerate>48000</samplerate></samplecharacteristics>"
              f"<channelcount>{i['ch']}</channelcount></audio>")
    return (f'<file id="{fid}"><name>{esc(Path(p).name)}</name><pathurl>{url(p)}</pathurl>{r}'
            f"<duration>{round(i['dur'] * i['fps'])}</duration><media>{m}</media></file>"), i


def nivel(db):
    return ("<filter><effect><name>Audio Levels</name><effectid>audiolevels</effectid><effectcategory>audiolevels</effectcategory>"
            "<effecttype>audiolevels</effecttype><mediatype>audio</mediatype><parameter><parameterid>level</parameterid>"
            f"<name>Level</name><valuemin>0</valuemin><valuemax>3.98109</valuemax><value>{10 ** (db / 20):.5f}</value></parameter></effect></filter>")


def clip(nome, p, ini, fim, t_in, mt, extra=""):
    N[0] += 1; ref, i = fref(p)
    fin = round(t_in * i["fps"]); fout = fin + round((fim - ini) / FPS * i["fps"])
    return (f'<clipitem id="clip-{N[0]}"><name>{esc(nome)}</name><enabled>TRUE</enabled>'
            f"<duration>{round(i['dur'] * i['fps'])}</duration>{rate(i['ntsc'], i['tb'])}<start>{ini}</start><end>{fim}</end>"
            f"<in>{fin}</in><out>{fout}</out>{ref}<sourcetrack><mediatype>{mt[0]}</mediatype><trackindex>{mt[1]}</trackindex>"
            f"</sourcetrack>{extra}</clipitem>")

v1, v2, a = [], [], {k: [] for k in range(1, 7)}; F = 0
for it in itens:
    if it["tipo"] == "b1":
        f0 = round(it["t0"] * FPS); nf = round(it["t1"] * FPS) - f0; t0 = f0 / FPS
        v1.append(clip("Expert", cfg["b1"], F, F + nf, t0, ("video", 1)))
        for c in (1, 2): a[c].append(clip("Expert", cfg["b1"], F, F + nf, t0, ("audio", c), nivel(cfg["ganho_b1_db"])))
        s = max(t0, cfg["b2_ini"]); fs = F + round((s - t0) * FPS)
        if fs < F + nf:
            for c, tr in ((1, 3), (2, 4)):
                a[tr].append(clip("Alunos (Zoom)", cfg["b2"], fs, F + nf, s - cfg["b2_atraso"], ("audio", c), nivel(cfg["ganho_b2_db"])))
        for o in it.get("sobre", []):
            fo = F + round((o["ini"] - t0) * FPS); v2.append(clip(Path(o["arquivo"]).stem, o["arquivo"], fo, fo + round(o["dur"] * FPS), 0, ("video", 1)))
    else:
        nf = round(it["dur"] * FPS)
        v1.append(clip(it["nome"], it["arquivo"], F, F + nf, 0, ("video", 1)))
        for c, tr in ((1, 5), (2, 6)): a[tr].append(clip(it["nome"], it["arquivo"], F, F + nf, 0, ("audio", c), nivel(it["ganho_db"])))
    F += nf
tr = lambda xs: "<track>" + "".join(xs) + "</track>"
xml = ('<?xml version="1.0" encoding="UTF-8"?>\n<!DOCTYPE xmeml>\n<xmeml version="5">'
       f'<sequence id="sequence-1"><name>{esc(OUT.stem)}</name><duration>{F}</duration>{SEQ}'
       f"<timecode>{SEQ}<string>00:00:00;00</string><frame>0</frame><displayformat>DF</displayformat></timecode>"
       f"<media><video><format><samplecharacteristics>{SEQ}<width>1920</width><height>1080</height><anamorphic>FALSE</anamorphic>"
       "<pixelaspectratio>square</pixelaspectratio><fielddominance>none</fielddominance></samplecharacteristics></format>"
       + tr(v1) + tr(v2) + "</video><audio><format><samplecharacteristics><depth>16</depth><samplerate>48000</samplerate>"
       "</samplecharacteristics></format>" + "".join(tr(a[k]) for k in range(1, 7)) + "</audio></media></sequence></xmeml>\n")
import xml.dom.minidom as md; md.parseString(xml.encode("utf-8"))
OUT.parent.mkdir(parents=True, exist_ok=True); OUT.write_text(xml, encoding="utf-8")
print("ok", OUT, F, "quadros")

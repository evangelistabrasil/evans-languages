#!/usr/bin/env python3
"""Evans Languages — gera o Livro do Aluno e o Caderno de Exercícios em PDF.

Uso:  python3 material/gerar.py            → todos os livros do catálogo (www/livros.js)
      python3 material/gerar.py en A1 pt es → só um curso/nível, nas línguas pedidas
      --saida <pasta>                         → onde gravar (padrão: material/pdf)
Precisa de: node, python3, playwright (pip install playwright && python3 -m playwright install chromium), qrcode
Os PDFs saem em material/pdf/<curso>/<nível>/.
Made by Evangelista PS
"""
import sys, json, html, random, base64, io, subprocess, pathlib, asyncio, re
import qrcode
from textos import T
import extras as X

AQUI = pathlib.Path(__file__).resolve().parent
WWW = AQUI.parent / "www"
ARTE = json.loads((AQUI / "arte" / "arte.json").read_text())
# logo nova (designer, 18/12/2026): setas + nome EVANS LANGUAGES em imagem
SETAS = f'<img class="setas" src="{(AQUI / "arte" / "setas-nova.png").as_uri()}" alt="">'
NOME_LOGO = f'<img class="nome" src="{(AQUI / "arte" / "nome-nova.png").as_uri()}" alt="EVANS Languages">'

CURSOS = {  # arquivos de dados e campos de cada curso
    "en": {"nome": "English", "var": "LICOES_EN", "arqs": [f"en{i:02d}.js" for i in range(1, 15)], "tit": "en",
           "tema": {"pt": "pt", "es": "es"}, "dlg": {"pt": 2, "es": 3}, "voc": {"pt": 1, "es": 2}},
}
NIVEIS = {"A1": (1, 20, "#FFC23D"), "A2": (21, 40, "#FF7A45"), "B1": (41, 60, "#2FD08A"),
          "B2": (61, 80, "#38B6FF"), "C1": (81, 100, "#B08BFF"), "C2": (101, 120, "#FF5A8C"), "EX": (121, 140, "#14C3B8")}
SITE = "https://evanslanguages.com"
ROTULO = {"EX": "TOEFL & IELTS"}   # nome que aparece no livro, quando não é o código do nível
def nome_nivel(n): return ROTULO.get(n, n)


def dados(curso, de, ate):
    c = CURSOS[curso]
    js = "global.window={};" + "".join(f'require("{WWW / a}");' for a in c["arqs"]) + \
         f'console.log(JSON.stringify(window.{c["var"]}.filter(l=>l.id>={de}&&l.id<={ate}).sort((a,b)=>a.id-b.id)))'
    return json.loads(subprocess.run(["node", "-e", js], capture_output=True, text=True, check=True).stdout)


def e(s):
    return html.escape(str(s), quote=False)


def img64(p):
    # caminho do arquivo (e não base64): o Chrome guarda cada imagem uma vez só no PDF
    return (AQUI / "arte" / p).as_uri()


def qr(url):
    q = qrcode.QRCode(border=1, box_size=10, error_correction=qrcode.constants.ERROR_CORRECT_M)
    q.add_data(url); q.make(fit=True)
    b = io.BytesIO(); q.make_image(fill_color="#0A2452", back_color="white").save(b, format="PNG")
    return "data:image/png;base64," + base64.b64encode(b.getvalue()).decode()


def dica(frase, lang):
    """'Good ___ (bom dia / buenos días)' → só a língua do aluno."""
    def tr(m):
        partes = m.group(1).split(" / ")
        if len(partes) == 2:
            return "(" + (partes[0] if lang == "pt" else partes[1]) + ")"
        return m.group(0)
    return re.sub(r"\(([^)]*)\)", tr, frase)


def dividir(lista, k):
    """Divide a lista em k pedaços quase iguais (mantendo a ordem)."""
    k = max(1, min(k, len(lista))); n = -(-len(lista) // k)
    return [lista[i:i + n] for i in range(0, len(lista), n)]


def dividir_gram(g, k):
    """Divide a explicação de gramática em k partes, nos separadores (---) ou entre parágrafos."""
    if k <= 1: return [g.replace('<hr class="gram-sep">', "<hr>")]
    blocos = [b for b in re.split(r'<hr class="gram-sep">|<br><br>', g) if b.strip()]
    tam = [len(re.sub("<[^>]+>", "", b)) for b in blocos]; alvo = sum(tam) / k
    partes, atual, soma = [], [], 0
    for b, n in zip(blocos, tam):
        if atual and soma + n / 2 > alvo * (len(partes) + 1) and len(partes) < k - 1:
            partes.append(atual); atual = []
        atual.append(b); soma += n
    partes.append(atual)
    return ["<br><br>".join(p) for p in partes]


# ---------------------------------------------------------------- fauna e cenário
BICHOS = [k for k in ARTE if k.startswith("bicho")]
CSS_FAUNA = """
.alga{fill:none;stroke-width:9;stroke-linecap:round;opacity:.85}
.coral path{fill:none;stroke-width:7;stroke-linecap:round;stroke-linejoin:round}.coral{opacity:.8}
.anemona path{fill:none;stroke:#FF8FB1;stroke-width:3.2;stroke-linecap:round;opacity:.85}.anemona ellipse{fill:#C2477A}
.estrela-mar{fill:#FF7A45;opacity:.85}.concha{fill:#E9D3C2;stroke:#B8977F;stroke-width:1.2;opacity:.8}
.agua-viva .sino{fill:rgba(176,139,255,.55);stroke:rgba(220,200,255,.7);stroke-width:1.2}
.agua-viva .tent{fill:none;stroke:rgba(200,180,255,.55);stroke-width:1.6;stroke-linecap:round}
.cardume-s svg{fill:rgba(150,200,255,.9)}
"""


FAUNA_N = 12          # variações da marca-d'água; viram PNG uma vez só (o Chrome guarda cada imagem uma vez no PDF)
FAUNA_PNG = {}


def fauna_pagina(i):
    if FAUNA_PNG: return f'<div class="fauna"><img src="{FAUNA_PNG[i % FAUNA_N]}" style="position:absolute;inset:0;width:100%;height:100%"></div>'
    return fauna_svg(i)


async def preparar_fauna(pg):
    """Desenha cada variação da marca-d'água numa imagem PNG transparente (deixa os PDFs bem mais leves)."""
    pasta = AQUI / "tmp" / "fauna"; pasta.mkdir(parents=True, exist_ok=True)
    for k in range(FAUNA_N):
        png = pasta / f"fauna{k}.png"
        if not png.exists():
            await pg.set_viewport_size({"width": 794, "height": 1123})
            await pg.set_content(f"""<html><head><style>html,body{{margin:0;background:transparent}}{CSS_FAUNA}
              .fauna{{position:absolute;left:0;top:0;width:210mm;height:297mm}}.fauna svg{{width:100%;height:auto;display:block;overflow:visible}}
              .f-cardume{{position:absolute;width:46mm}}.f-bicho{{position:absolute;width:52mm}}.f-agua{{position:absolute;width:12mm}}
              .f-bolhas i{{position:absolute;border-radius:50%;border:.35mm solid #3C8FD6}}
              .f-leito{{position:absolute;left:0;right:0;bottom:0;height:30mm}}.f-leito svg{{height:30mm;width:100%}}</style></head>
              <body>{fauna_svg(k)}</body></html>""")
            await pg.screenshot(path=str(png), omit_background=True, full_page=False)
        FAUNA_PNG[k] = png.as_uri()


def fauna_svg(i):
    """Marca-d'água bem clara: cardume no alto, um bicho na margem, bolhas e o fundo do mar no rodapé."""
    r = random.Random(1000 + i)
    b = ARTE[BICHOS[i % len(BICHOS)]]
    lado = "left:-6mm" if i % 2 else "right:-6mm"
    flip = "transform:scaleX(-1);" if i % 2 else ""
    bolhas = "".join(
        f'<i style="left:{r.uniform(4, 96):.1f}%;top:{r.uniform(18, 80):.1f}%;width:{(s := r.uniform(2, 5.5)):.1f}mm;height:{s:.1f}mm"></i>'
        for _ in range(9))
    return f"""<div class="fauna">
      <div class="f-cardume cardume-s" style="top:{r.uniform(30, 48):.0f}mm;{'right' if i % 2 else 'left'}:{r.uniform(8, 40):.0f}mm">{ARTE['cardume']}</div>
      <div class="f-bicho" style="{lado};top:{r.uniform(95, 170):.0f}mm;{flip}">{b}</div>
      <div class="f-agua" style="{'right' if i % 2 == 0 else 'left'}:6mm;top:{r.uniform(60, 120):.0f}mm">{ARTE['agua']}</div>
      <div class="f-bolhas">{bolhas}</div>
      <div class="f-leito">{ARTE['leito']}</div>
    </div>"""


def capa(t, tipo, nivel, cor_nivel, curso_nome, lang, verso=False):
    r = random.Random(7 if tipo == "livro" else 9)
    fundo = "linear-gradient(180deg,#0F4C86 0%,#0C3468 30%,#0A2452 60%,#081A3C 85%,#061430 100%)" if tipo == "livro" \
        else "linear-gradient(180deg,#0E6E86 0%,#0B5068 30%,#08384F 60%,#06283C 85%,#041A2C 100%)"
    raios = "".join(f'<i style="left:{8 + k * 16 + r.uniform(-4, 4):.0f}%;width:{r.uniform(14, 34):.0f}mm"></i>' for k in range(6))
    pts = []
    while len(pts) < 26:   # bolhas fora da área do título e do mascote
        x, y = r.uniform(3, 97), r.uniform(8, 88)
        if 18 < x < 82 and 18 < y < 72: continue
        pts.append((x, y))
    bolhas = "".join(
        f'<b style="left:{x:.0f}%;top:{y:.0f}%;width:{(s := r.uniform(2, 7)):.1f}mm;height:{s:.1f}mm"></b>' for x, y in pts)
    pos = [("bicho0_bicho_esq_longe", "left:-10mm;top:62mm;width:120mm;opacity:.35"),
           ("bicho1_bicho_longe", "right:-8mm;top:150mm;width:70mm;opacity:.35"),
           ("bicho2_bicho_meio", "left:14mm;top:178mm;width:44mm;opacity:.8"),
           ("bicho3_bicho_esq_meio", "right:18mm;top:212mm;width:52mm;opacity:.7"),
           ("bicho5_bicho_cavalo", "right:22mm;top:128mm;width:14mm;opacity:.85"),
           ("bicho6_bicho_perto", "left:30mm;top:142mm;width:17mm;opacity:.9"),
           ("bicho7_bicho_esq_perto", "right:44mm;top:178mm;width:15mm;opacity:.9"),
           ("bicho9_bicho_esq_perto", "left:70mm;top:232mm;width:14mm;opacity:.9")]
    bichos = "".join(f'<div class="c-bicho" style="{s}">{ARTE[k]}</div>' for k, s in pos)
    if verso:
        meio = f"""<div class="verso-box">
            <img class="c-logo" src="{img64(f'logo-{lang if lang in ("pt","es") else "pt"}.png')}">
            <p>{e(t['site'])}</p>
            <img class="c-qr" src="{qr(SITE + '/?curso=en')}">
            <p class="c-made">{e(t['creditos'])}</p></div>"""
    else:
        meio = f"""<img class="c-logo" src="{img64(f'logo-{lang if lang in ("pt","es") else "pt"}.png')}">
          <div class="c-tit">
            <div class="c-curso">{curso_nome}</div>
            <div class="c-nivel" style="background:{cor_nivel}">{e(nome_nivel(nivel))}</div>
            <div class="c-tipo">{e(t[tipo])}</div>
            <div class="c-tipo-en">{e(t[tipo + '_en'])}</div>
            <div class="c-desc">{e(t['nivel'][nivel])}</div>
          </div>
          <img class="c-masc" src="{img64('mascote.png')}">
          <div class="c-made">Made by Evangelista PS · evanslanguages.com</div>"""
    return f"""<section class="page capa" style="background:{fundo}">
      <div class="c-luz"></div><div class="c-raios">{raios}</div>
      <div class="c-cardume cardume-s" style="left:110mm;top:104mm">{ARTE['cardume']}</div>
      <div class="c-cardume cardume-s" style="left:12mm;top:250mm;width:40mm">{ARTE['cardume']}</div>
      {bichos}
      <div class="c-agua" style="right:12mm;top:96mm">{ARTE['agua']}</div>
      <div class="c-bolhas">{bolhas}</div>
      <div class="c-leito">{ARTE['leito']}</div>
      <div class="c-caranguejo">{ARTE['caranguejo']}</div>
      {meio}
    </section>"""


# ---------------------------------------------------------------- páginas internas
class Livro:
    def __init__(self, curso, nivel, lang, tipo, div=None):
        self.curso, self.nivel, self.lang, self.tipo = curso, nivel, lang, tipo
        self.div = div or {}   # chave da página → em quantas partes dividir (quando o conteúdo não cabe)
        self.t = T[lang]; self.c = CURSOS[curso]
        self.de, self.ate, self.cor = NIVEIS[nivel]
        self.L = dados(curso, self.de, self.ate)
        self.pags = []   # (html, rótulo do cabeçalho)

    def tema(self, l): return l[self.c["tema"][self.lang]]
    def dlg_tr(self, d): return d[self.c["dlg"][self.lang]]
    def voc_tr(self, v): return v[self.c["voc"][self.lang]]
    def url(self, l): return f"{SITE}/?curso={self.curso}#licao/{l['id']}"
    def num(self, l): return l["id"] - self.de + 1

    def add(self, corpo, rot="", chave=""):
        self.pags.append((corpo, rot, chave))

    def partes(self, chave): return self.div.get(chave, 1)

    def cab(self, rot):
        t = self.t
        return f"""<header class="cab"><div class="logo-v">{SETAS}<div>{NOME_LOGO}<small>{e(t['slogan'])}</small></div></div>
          <span><b>{self.c['nome']} {e(nome_nivel(self.nivel))}</b> · {e(t[self.tipo])}{(' · ' + rot) if rot else ''}</span></header>"""

    def render(self):
        t = self.t; out = []
        for i, (corpo, rot, chave) in enumerate(self.pags):
            if corpo.startswith("<section"):
                out.append(corpo); continue
            comp = " compacto" if chave and self.div.get(chave, 1) > 1 else ""
            out.append(f"""<section class="page{comp}" data-chave="{chave}"><div class="fundo-pag">{fauna_pagina(i)}</div>{self.cab(rot)}
              <div class="inner">{corpo}</div>
              <footer class="rod"><span>Evans Languages · evanslanguages.com</span><b>{i + 1}</b></footer></section>""")
        return out

    def abertura(self, l, extra=""):
        t = self.t
        return f"""<div class="abre"><div class="abre-txt">
            <div class="chip" style="background:{self.cor}">{e(t['licao'])} {self.num(l)} · Lesson {self.num(l)}</div>
            <h1>{e(l[self.c['tit']])}</h1><div class="tema">{e(self.tema(l))}</div>{extra}</div>
          <div class="qrbox"><img src="{qr(self.url(l))}"><div><b>{e(t['ouca'])}</b><small>{e(t['ouca_det'])}</small></div></div></div>"""


def doc(paginas, titulo):
    f = (WWW / "fonts").as_uri()
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><title>{e(titulo)}</title><style>
@font-face{{font-family:Bricolage;src:url({f}/bricolage.woff2) format("woff2");font-weight:200 800;font-stretch:75% 100%}}
@font-face{{font-family:Lexend;src:url({f}/lexend.woff2) format("woff2");font-weight:100 900}}
@page{{size:A4;margin:0}}
*{{box-sizing:border-box}}
html,body{{margin:0;padding:0;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
body{{font:400 10.5pt/1.45 Lexend,sans-serif;color:#1B2A4A}}
.page{{width:210mm;height:297mm;position:relative;overflow:hidden;page-break-after:always;background:#fff}}
{CSS_FAUNA}
.fundo-pag{{position:absolute;inset:0;z-index:0}}
.fauna{{position:absolute;inset:0;opacity:.13}}
.fauna svg{{width:100%;height:auto;display:block;overflow:visible}}
.f-cardume{{position:absolute;width:46mm}}.f-bicho{{position:absolute;width:52mm}}.f-agua{{position:absolute;width:12mm}}
.f-bolhas i{{position:absolute;border-radius:50%;border:.35mm solid #3C8FD6}}
.f-leito{{position:absolute;left:0;right:0;bottom:0;height:30mm}}.f-leito svg{{height:30mm;width:100%}}
.cab{{position:absolute;left:0;right:0;top:0;height:19mm;z-index:2;display:flex;align-items:center;justify-content:space-between;padding:0 14mm;
  background:linear-gradient(180deg,#0F4C86,#0A2452);color:#fff;font-size:8.5pt}}
.logo-v{{display:flex;align-items:center;gap:2mm}}.logo-v img.setas{{height:9.5mm;width:auto;display:block}}.logo-v img.nome{{height:6.4mm;width:auto;display:block}}.logo-v small{{display:block;font:700 5.2pt/1.2 Bricolage;letter-spacing:.11em;text-transform:uppercase;color:#FFB3A6;margin-top:.6mm}}.cab span{{opacity:.92}}
.rod{{position:absolute;left:14mm;right:14mm;bottom:7mm;z-index:2;display:flex;justify-content:space-between;align-items:center;font-size:7.5pt;color:#55698F}}
.rod b{{display:grid;place-items:center;width:9mm;height:9mm;border-radius:50%;background:#0C3468;color:#fff;font:700 8.5pt Lexend}}
.inner{{position:absolute;z-index:1;top:26mm;left:16mm;right:16mm;bottom:22mm;overflow:hidden}}
h1,h2,h3{{font-family:Bricolage,Lexend,sans-serif;color:#0C3468;margin:0}}
h2{{font-size:17pt;font-weight:800;margin:0 0 3mm;display:flex;align-items:center;gap:2.5mm}}
h2::before{{content:"";width:3mm;height:6mm;border-radius:1.5mm;background:var(--cor,#FFC23D)}}
.chip{{display:inline-block;padding:1mm 3.5mm;border-radius:10mm;font:700 8.5pt Lexend;color:#0A2452;letter-spacing:.03em;text-transform:uppercase}}
.abre{{display:flex;gap:6mm;align-items:stretch;margin-bottom:5mm}}
.abre-txt{{flex:1}}.abre h1{{font-size:30pt;line-height:1.05;margin:2.5mm 0 1mm;font-weight:800}}
.tema{{font-size:12pt;color:#3D5A8A}}
.qrbox{{width:70mm;display:flex;gap:3mm;align-items:center;background:#fff;border:.4mm solid #CFE0F5;border-radius:4mm;padding:2.5mm}}
.qrbox img{{width:26mm;height:26mm;flex:none}}.qrbox b{{display:block;font-size:8.5pt;color:#0C3468;line-height:1.25}}.qrbox small{{display:block;font-size:7pt;color:#55698F;margin-top:1mm;line-height:1.3}}
.caixa{{background:rgba(255,255,255,.92);border:.35mm solid #D7E5F7;border-radius:4mm;padding:4mm 5mm}}
table{{border-collapse:collapse;width:100%}}
.dlg td{{padding:1.6mm 2mm;vertical-align:top;border-bottom:.25mm solid #E3ECF8}}
.dlg td.p{{font-weight:700;color:#C2477A;white-space:nowrap;width:24mm}}
.dlg td.en{{font-weight:500;color:#0C2A57;width:52%}}.dlg td.tr{{color:#5F7396;font-style:italic;font-size:9.5pt}}
.voc td{{padding:1.7mm 3mm;border-bottom:.25mm solid #E3ECF8}}.voc tr:nth-child(odd) td{{background:rgba(237,245,255,.85)}}
.voc td.en{{font-weight:600;color:#0C2A57;width:48%}}.voc td.tr{{color:#3D5A8A}}
.gram{{font-size:11.5pt;line-height:1.65}}.gram b{{color:#0C3468}}.gram i{{color:#B23A5E;font-style:normal;font-weight:500}}
.gram hr{{border:0;border-top:.4mm dashed #BCD3F0;margin:4mm 0}}
.nota{{margin-top:5mm;display:flex;gap:4mm;align-items:center;background:#FFF8E6;border:.35mm solid #FFE2A0;border-radius:4mm;padding:3mm 4mm;font-size:9.5pt}}
.nota img{{width:13mm}}
.compacto .inner{{font-size:9.3pt}}.compacto h2{{font-size:15pt;margin-bottom:2mm}}.compacto .abre h1{{font-size:24pt}}.compacto .masc-abre{{display:none}}
.compacto .caixa{{padding:3mm 4mm}}.compacto .chips span{{padding:1mm 3mm;font-size:9pt}}.compacto .escr{{height:8.5mm}}.compacto .objs{{font-size:10pt}}.compacto .objs li{{margin:.8mm 0}}
.compacto .sum td{{padding:.7mm 2mm;font-size:8.8pt}}.compacto .dlg td{{padding:1.1mm 2mm}}.compacto .gram{{font-size:10.3pt;line-height:1.5}}.compacto h3.sub{{margin:3mm 0 1.5mm}}
.mini{{font-size:11pt;margin-bottom:1.5mm}}.objs{{margin:0;padding-left:5mm;font-size:11.5pt}}.objs li{{margin:1.8mm 0}}
h3.sub{{font-size:11.5pt;margin:5mm 0 2mm}}
.chips{{display:flex;flex-wrap:wrap;gap:2mm;margin-top:2mm}}.chips span{{background:#EEF5FF;border:.3mm solid #CFE0F5;border-radius:10mm;padding:1.6mm 4mm;font-size:10.3pt;color:#3D5A8A}}
.chips span b{{color:#0C2A57}}.chips.grade{{display:grid;grid-template-columns:1fr 1fr;gap:1.6mm}}.chips.grade span{{border-radius:2.5mm}}
.masc-abre{{position:absolute;right:0;bottom:0;width:44mm;opacity:.95}}
.det{{display:block;color:#55698F;font-size:8.8pt;margin-bottom:1mm}}.det2{{margin:0 0 3mm;color:#55698F;font-size:9pt}}
.sabia{{background:#EAF7F2;border-color:#BFE8D6}}
.consigo td{{padding:2mm;border-bottom:.25mm solid #E3ECF8;font-size:9.8pt}}.consigo td.op{{white-space:nowrap;color:#55698F;font-size:8.8pt;width:22mm}}
.cx{{display:inline-block;width:3.5mm;height:3.5mm;border:.35mm solid #7E93B8;border-radius:1mm;margin-right:1.5mm;vertical-align:-.5mm}}
.resp-mini{{font-size:7.5pt;color:#7A8BAA;margin-top:3mm;transform:rotate(180deg);text-align:right}}
.verbos td,.verbos th{{padding:.9mm 2mm;font-size:8.6pt;border-bottom:.2mm solid #E3ECF8;text-align:left}}.verbos th{{color:#0C3468}}.verbos tr:nth-child(even) td{{background:rgba(237,245,255,.85)}}.verbos td.en{{font-weight:700;color:#0C2A57}}.verbos td.tr{{color:#5F7396}}
.sum th{{text-align:left;font-size:8pt;color:#55698F;padding:1mm 2mm}}
.banco{{border:.4mm dashed #9FB2D2;border-radius:3mm;padding:2mm 3mm;margin:0 0 2mm;text-align:center;font-weight:600;color:#0C2A57;background:#fff}}
.emb{{font-weight:600;color:#0C2A57;letter-spacing:.01em}}
.voc2{{columns:2;column-gap:8mm}}.voc2 p{{margin:0 0 3.2mm;font-size:9.8pt;break-inside:avoid}}
.teste-cab{{display:flex;gap:6mm;align-items:center;font-size:9.5pt;margin-bottom:2mm;flex-wrap:wrap}}.nota-t{{margin-left:auto;font-weight:700;color:#0C3468;border:.4mm solid #0C3468;border-radius:2mm;padding:1mm 3mm}}

.como li{{margin:0 0 4mm;list-style:none;display:flex;gap:4mm;align-items:flex-start}}.como ol{{padding:0;margin:0}}
.como .n{{flex:none;width:9mm;height:9mm;border-radius:50%;background:#0C3468;color:#fff;display:grid;place-items:center;font:700 10pt Lexend}}
.como b{{display:block;color:#0C3468;font-size:11pt}}
.sum td{{padding:1.25mm 2mm;border-bottom:.25mm dotted #BCD3F0}}.sum td.n{{width:10mm;font-weight:700;color:#0C3468}}.sum td.en{{font-weight:600}}.sum td.tr{{color:#5F7396}}.sum td.p{{text-align:right;width:18mm;white-space:nowrap;color:#55698F}}
.glos{{columns:3;column-gap:6mm;font-size:8pt;line-height:1.35}}.glos div{{break-inside:avoid;padding:.5mm 0;border-bottom:.2mm solid #EEF3FA}}.glos b{{color:#0C2A57;font-weight:600}}.glos span{{color:#5F7396}}.glos em{{color:#B0BED6;font-style:normal;font-size:7pt}}
.ex{{margin-bottom:4.5mm}}.ex h3{{font-size:11.5pt;font-weight:700;margin-bottom:2mm;display:flex;gap:2mm;align-items:center}}
.ex h3 .l{{display:grid;place-items:center;width:6.5mm;height:6.5mm;border-radius:50%;background:var(--cor);color:#0A2452;font:800 9pt Lexend}}
.exA td{{padding:2.2mm 1.5mm;font-size:10.3pt;vertical-align:bottom}}.exA td.k{{width:6mm;color:#55698F}}.exA td.op{{color:#7A8BAA;font-size:8.3pt;white-space:nowrap;text-align:right}}.exA .op2{{color:#7A8BAA;font-size:8.3pt;margin-top:1.2mm;line-height:1.35}}
.linha{{display:inline-block;border-bottom:.3mm solid #7E93B8;min-width:26mm}}
.liga{{display:flex;gap:10mm}}.liga div{{flex:1}}.liga p{{margin:0 0 3.2mm;font-size:10.3pt}}.liga .en{{font-weight:600;color:#0C2A57}}
.escr{{height:10.5mm;border-bottom:.3mm solid #9FB2D2;background:#fff}}
.tr-q{{font-size:9.8pt;color:#3D5A8A;margin-top:2mm}}
.auto{{display:flex;gap:6mm;font-size:9.5pt;align-items:center;margin-top:2mm}}.auto span::before{{content:"";display:inline-block;width:3.5mm;height:3.5mm;border:.35mm solid #7E93B8;border-radius:1mm;margin-right:1.5mm;vertical-align:-.5mm}}
.gab{{columns:2;column-gap:7mm;font-size:8.2pt;line-height:1.4}}.gab div{{break-inside:avoid;margin-bottom:3mm}}.gab b{{color:#0C3468}}
.prog td,.prog th{{border:.3mm solid #CFDDF0;padding:1.6mm 2mm;font-size:8.8pt}}.prog th{{background:#0C3468;color:#fff}}
/* capa */
.capa{{color:#fff}}
.capa>*{{position:absolute}}
.c-luz{{inset:-10% -10% auto;height:55%;background:radial-gradient(60% 70% at 50% 0%,rgba(120,200,255,.3),transparent 70%)}}
.c-raios{{inset:0}}.c-raios i{{position:absolute;top:-10%;height:105%;background:linear-gradient(180deg,rgba(170,220,255,.22),rgba(170,220,255,.05) 50%,transparent 80%);transform:skewX(-14deg);transform-origin:top}}
.c-bicho svg,.c-agua svg,.c-cardume svg,.c-caranguejo svg{{width:100%;height:auto;display:block;overflow:visible}}
.c-bicho{{position:absolute}}.c-cardume{{position:absolute;width:60mm;opacity:.5}}.c-agua{{position:absolute;width:16mm;opacity:.7}}
.c-bolhas{{inset:0}}.c-bolhas b{{position:absolute;border-radius:50%;border:.3mm solid rgba(190,230,255,.5);background:radial-gradient(circle at 30% 30%,rgba(255,255,255,.5),transparent 60%)}}
.c-leito{{left:0;right:0;bottom:0;height:55mm}}.c-leito svg{{width:100%;height:55mm}}
.c-caranguejo{{left:150mm;bottom:8mm;width:20mm}}
.c-logo{{left:50%;transform:translateX(-50%);top:15mm;width:105mm}}
.c-tit{{left:0;right:0;top:66mm;text-align:center}}
.c-curso{{font:800 50pt/1 Bricolage;letter-spacing:.02em;text-shadow:0 2mm 4mm rgba(0,20,60,.45)}}
.c-nivel{{display:inline-block;margin:4mm 0 5mm;padding:1.5mm 9mm;border-radius:12mm;color:#0A2452;font:800 26pt/1.1 Bricolage;box-shadow:0 1.5mm 0 rgba(0,0,0,.25)}}
.c-tipo{{font:800 24pt/1.1 Bricolage}}.c-tipo-en{{font:500 13pt Lexend;opacity:.8;margin-top:1mm}}
.c-desc{{margin:5mm auto 0;font-size:11pt;opacity:.85}}
.c-masc{{left:50%;transform:translateX(-50%);top:150mm;width:62mm}}
.c-made{{left:0;right:0;bottom:6mm;text-align:center;font-size:8pt;opacity:.85;z-index:3}}
.verso-box{{left:30mm;right:30mm;top:60mm;text-align:center;font-size:12pt}}
.verso-box .c-logo{{position:static;transform:none;width:105mm;margin-bottom:8mm}}
.verso-box .c-qr{{width:38mm;border-radius:3mm;margin:6mm 0}}.verso-box .c-made{{position:static;margin-top:10mm}}
</style></head><body>{''.join(paginas)}</body></html>"""


# ---------------------------------------------------------------- Livro do Aluno
def h2(B, txt, extra=""):
    return f'<h2 style="--cor:{B.cor}">{e(txt)}{extra}</h2>'


def nota(txt, negrito=""):
    return f"""<div class="nota"><img src="{img64('mascote-p.png')}"><div>{f'<b>{e(negrito)}</b> ' if negrito else ''}{e(txt)}</div></div>"""


def linhas(n):
    return "".join('<div class="escr"></div>' for _ in range(n))


def blocos_de(B, n=5):
    return [B.L[i:i + n] for i in range(0, len(B.L), n)]


def livro(curso, nivel, lang, div=None):
    B = Livro(curso, nivel, lang, "livro", div); t = B.t
    lingua = t["lingua_curso"].get(curso, B.c["nome"])
    B.add(capa(t, "livro", nivel, B.cor, B.c["nome"], lang))
    como = "".join(f'<li><span class="n">{k + 1}</span><div><b>{e(a)}</b>{e(b)}</div></li>' for k, (a, b) in enumerate(t["como"]))
    B.add(f"""{h2(B, t['como_t'])}<div class="caixa como"><ol>{como}</ol></div>{nota(t['site'] + ' ' + t['creditos'])}""")
    sum_i = len(B.pags); B.add("")   # sumário (preenchido no fim, quando já se sabe as páginas)
    inicio, revs = {}, []
    cont = f' <small style="font:500 10pt Lexend;color:#7A8BAA">({e(t["continua"])})</small>'
    for bloco in blocos_de(B):
        for l in bloco:
            n = B.num(l); rot = f"{t['licao']} {n}"; r = random.Random(500 + l["id"]); lid = l["id"]
            inicio[lid] = len(B.pags) + 1
            g = l["gram"].get(lang) or l["gram"].get("pt", "")
            # 1) abertura
            tops = X.topicos_gram(g)
            objs = [t["obj1"].format(x=B.tema(l)), t["obj2"].format(x=len(l["voc"]))] + ([t["obj3"].format(x="; ".join(tops))] if tops else []) + [t["obj4"]]
            dest = r.sample(l["voc"], min(8, len(l["voc"])))
            B.add(f"""{B.abertura(l)}
              <div class="caixa"><h3 class="mini">{e(t['obj_t'])}…</h3><ul class="objs">{''.join(f'<li>{e(o)}</li>' for o in objs)}</ul></div>
              <h3 class="sub">{e(t['destaque'])}</h3><div class="chips">{''.join(f'<span><b>{e(v[0])}</b> {e(B.voc_tr(v))}</span>' for v in dest)}</div>
              <h3 class="sub">{e(t['antes_t'])}</h3><div class="caixa" style="margin-right:40mm"><small class="det">{e(t['antes'].format(x=lingua))}</small>{linhas(5)}</div>
              <img class="masc-abre" src="{img64('mascote.png')}">""", rot, f"abre{lid}")
            # 2) diálogo
            for j, fat in enumerate(dividir(l["dlg"], B.partes(f"dlg{lid}"))):
                dl = "".join(f'<tr><td class="p">{e(d[0])}</td><td class="en">{e(d[1])}</td><td class="tr">{e(B.dlg_tr(d))}</td></tr>' for d in fat)
                B.add(f"""{h2(B, t['dialogo'] + ' · ' + l[B.c['tit']], cont if j else '')}<div class="caixa"><table class="dlg">{dl}</table></div>
                  {nota(t['ouca_det'], t['ouca'] + '.') if j == 0 else ''}""", rot, f"dlg{lid}")
            # 3) vocabulário
            vc = "".join(f'<tr><td class="en">{e(v[0])}</td><td class="tr">{e(B.voc_tr(v))}</td></tr>' for v in l["voc"])
            B.add(f"""{h2(B, t['vocabulario'] + ' · ' + l[B.c['tit']])}<div class="caixa"><table class="voc">{vc}</table></div>{nota(t['fale'], t['fale_t'])}""", rot, f"voc{lid}")
            # 4) gramática
            gp = dividir_gram(g, B.partes(f"gram{lid}"))
            for j, gg in enumerate(gp):
                B.add(f"""{h2(B, t['gramatica'], cont if j else '')}<div class="caixa gram">{gg}</div>""", rot, f"gram{lid}")
            # 5) prática
            pron = r.sample(l["voc"], min(10, len(l["voc"])))
            qs = X.perguntas(l) or t["resp_gen"]
            sab = X.curiosidade(g)
            fala = f"{SITE}/?curso={curso}#licao/{lid}/fala"
            kp = B.partes(f"prat{lid}")
            p1 = f"""<div class="ex"><h3><span class="l">1</span>{e(t['pron_t'])}</h3><div class="caixa" style="display:flex;gap:5mm;align-items:center">
                <div style="flex:1"><small class="det">{e(t['pron'])}</small><div class="chips">{''.join(f'<span><b>{e(v[0])}</b></span>' for v in pron)}</div></div>
                <img src="{qr(fala)}" style="width:22mm;height:22mm;flex:none"></div></div>"""
            p2 = f"""<div class="ex"><h3><span class="l">2</span>{e(t['resp_t'])}</h3><div class="caixa"><small class="det">{e(t['resp'].format(x=lingua))}</small>
                {''.join(f'<div class="tr-q"><b>{e(q)}</b></div>' + linhas(1) for q in qs)}</div></div>"""
            p3 = f"""<div class="ex"><h3><span class="l">3</span>{e(t['dupla_t'])}</h3><div class="caixa"><small class="det" style="font-size:9.5pt">{e(t['dupla'])}</small></div></div>"""
            p4 = f"""<div class="ex"><h3><span class="l">4</span>{e(t['desafio_t'])}</h3><div class="caixa"><small class="det">{e(t['desafio'])}</small>{linhas(5 if kp == 1 else 3 if kp == 2 else 8)}</div></div>"""
            p5 = f'<div class="nota sabia"><img src="{img64("mascote-p.png")}"><div><b>{e(t["sabia_t"])}</b> {e(sab)}</div></div>' if sab else nota(t['agora'].format(n=n))
            arr = [[p1, p2, p3, p4, p5]] if kp <= 2 else [[p1, p2, p3], [p4, p5]]
            for j, bl in enumerate(arr):
                B.add(f"""{h2(B, t['pratica'] + ' · ' + t['licao'] + ' ' + str(n), cont if j else '')}{''.join(bl)}""", rot, f"prat{lid}")
        # revisão a cada 5 lições
        a, b = B.num(bloco[0]), B.num(bloco[-1]); rotr = f"{t['revisao']} {a}–{b}"; r = random.Random(900 + a)
        revs.append((a, b, len(B.pags) + 1))
        tab = "".join(f'<tr><td class="n">{B.num(l)}</td><td class="en">{e(l[B.c["tit"]])}</td><td class="tr">{e(B.tema(l))}</td><td class="tr">{e("; ".join(X.topicos_gram(l["gram"].get(lang) or l["gram"].get("pt", ""), 1)))}</td></tr>' for l in bloco)
        pal = [v for l in bloco for v in r.sample(l["voc"], min(4, len(l["voc"])))]
        B.add(f"""{h2(B, t['revisao'] + ' · ' + t['rev_licoes'].format(a=a, b=b))}
          <h3 class="sub">{e(t['rev_aprendeu'])}</h3><div class="caixa"><table class="sum"><tr><th></th><th></th><th>{e(t['col_tema'])}</th><th>{e(t['col_gram'])}</th></tr>{tab}</table></div>
          <h3 class="sub">{e(t['rev_palavras'])}</h3><div class="chips grade">{''.join(f'<span><b>{e(v[0])}</b> {e(B.voc_tr(v))}</span>' for v in pal)}</div>""", rotr, f"rev{a}")
        itens = [x for l in bloco for x in r.sample(l["ex"], 2)]
        ex = "".join(f'<tr><td class="k">{k + 1}.</td><td>{e(dica(x[0], lang)).replace("___", "<span class=linha></span>")}</td><td class="op">( {" · ".join(e(o) for o in sorted(x[2], key=lambda _: r.random()))} )</td></tr>' for k, x in enumerate(itens))
        cons = "".join(f'<tr><td>{e(t["obj1"].format(x=B.tema(l)).capitalize())}</td>{"".join(f"<td class=op><span class=cx></span>{e(o)}</td>" for o in t["rev_ops"])}</tr>' for l in bloco)
        B.add(f"""{h2(B, t['rev_consigo'])}<div class="caixa"><table class="consigo">{cons}</table></div>
          <h3 class="sub">{e(t['rev_pratica'])}</h3><div class="caixa"><table class="exA">{ex}</table></div>
          <p class="resp-mini"><b>{e(t['rev_resp'])}:</b> {" · ".join(f"{k + 1}. {e(x[1])}" for k, x in enumerate(itens))}</p>""", rotr, f"rev2{a}")
    # verbos irregulares (inglês)
    if curso == "en" and nivel != "EX":
        col = 3 if lang == "pt" else 4
        for j, fat in enumerate(dividir(X.VERBOS_EN, B.partes("verbos"))):
            vb = "".join(f'<tr><td class="en">{e(v[0])}</td><td>{e(v[1])}</td><td>{e(v[2])}</td><td class="tr">{e(v[col])}</td></tr>' for v in fat)
            B.add(f"""{h2(B, t['verbos_t'], cont if j else '')}{f'<p class="det2">{e(t["verbos_det"])}</p>' if j == 0 else ''}<div class="caixa"><table class="verbos">
              <tr><th>{e(t['col_base'])}</th><th>{e(t['col_passado'])}</th><th>{e(t['col_part'])}</th><th>{e(t['col_trad'])}</th></tr>{vb}</table></div>""", t["verbos_t"], "verbos")
    # glossário
    pal = {}
    for l in B.L:
        for v in l["voc"]:
            pal.setdefault(v[0].lower(), (v[0], B.voc_tr(v), B.num(l)))
    itens = sorted(pal.values(), key=lambda x: x[0].lower())
    por = {1: 120, 2: 100, 3: 84}.get(B.partes("glos"), 70)
    for k in range(0, len(itens), por):
        gl = "".join(f'<div><b>{e(a)}</b> <span>{e(b)}</span> <em>{n}</em></div>' for a, b, n in itens[k:k + por])
        topo = f'{h2(B, t["glossario"])}<p class="det2">{e(t["glossario_det"].format(n=nome_nivel(nivel)))}</p>' if k == 0 else ""
        B.add(f'{topo}<div class="glos">{gl}</div>', t["glossario"], "glos")
    B.add(f"""<div style="text-align:center;margin-top:40mm"><img src="{img64('mascote.png')}" style="width:60mm">
       <h1 style="font-size:24pt;margin:6mm 0 3mm">{e(t['fim'])}</h1><p style="font-size:12pt;color:#3D5A8A;max-width:140mm;margin:0 auto">{e(t['parabens'][nivel])}</p></div>""")
    B.add(capa(t, "livro", nivel, B.cor, B.c["nome"], lang, verso=True))
    sm = "".join(f'<tr><td class="n">{B.num(l)}</td><td class="en">{e(l[B.c["tit"]])}</td><td class="tr">{e(B.tema(l))}</td><td class="p">{t["pag"]} {inicio[l["id"]]}</td></tr>' for l in B.L)
    sm += "".join(f'<tr><td class="n">★</td><td class="en">{e(t["revisao"])}</td><td class="tr">{e(t["rev_licoes"].format(a=a, b=b))}</td><td class="p">{t["pag"]} {pg}</td></tr>' for a, b, pg in revs)
    B.pags[sum_i] = (f'{h2(B, t["sumario"])}<div class="caixa"><table class="sum">{sm}</table></div>', "", "sum")
    return B


# ---------------------------------------------------------------- Caderno de Exercícios
def ex_escolha(itens, lang, r, ini=0):
    def um(k, x):
        frase = e(dica(x[0], lang)).replace("___", "<span class=linha></span>")
        ops = f'( {" · ".join(e(o) for o in sorted(x[2], key=lambda _: r.random()))} )'
        # opções longas (frases inteiras, ex.: "Ordem certa") vão numa linha própria, embaixo da frase
        if sum(len(o) for o in x[2]) > 45:
            return f'<tr><td class="k">{ini + k + 1}.</td><td colspan="2">{frase}<div class="op2">{ops}</div></td></tr>'
        return f'<tr><td class="k">{ini + k + 1}.</td><td>{frase}</td><td class="op">{ops}</td></tr>'
    return "".join(um(k, x) for k, x in enumerate(itens))


def ex_liga(B, pares, r):
    dir_ = pares[:]; r.shuffle(dir_)
    letras = "abcdefghij"
    esq = "".join(f'<p class="en">{k + 1}. {e(p[0])} &nbsp;<span class="linha" style="min-width:8mm"></span></p>' for k, p in enumerate(pares))
    dirh = "".join(f'<p>{letras[k]}) {e(B.voc_tr(p))}</p>' for k, p in enumerate(dir_))
    return f'<div class="caixa liga"><div>{esq}</div><div>{dirh}</div></div>', ", ".join(f"{k + 1}-{letras[dir_.index(p)]}" for k, p in enumerate(pares))


def ex_ordem(itens):
    return "".join(f'<div class="tr-q">{k + 1}. <span class="emb">{e(a)}</span></div>{linhas(1)}' for k, (a, _) in enumerate(itens))


def ex_traduz(B, linhas_dlg):
    return "".join(f'<div class="tr-q">{k + 1}. {e(B.dlg_tr(d))}</div>' + linhas(2 if len(d[1]) > 70 else 1) for k, d in enumerate(linhas_dlg))


def bloco_ex(letra, titulo, corpo, det=""):
    return f"""<div class="ex"><h3><span class="l">{letra}</span>{e(titulo)}</h3>{f'<small class="det">{e(det)}</small>' if det else ''}{corpo}</div>"""


def caderno(curso, nivel, lang, div=None):
    B = Livro(curso, nivel, lang, "caderno", div); t = B.t
    lingua = t["lingua_curso"].get(curso, B.c["nome"])
    B.add(capa(t, "caderno", nivel, B.cor, B.c["nome"], lang))
    como = "".join(f'<li><span class="n">{k + 1}</span><div><b>{e(a)}</b>{e(b)}</div></li>' for k, (a, b) in enumerate(t["como_cad"]))
    B.add(f"""{h2(B, t['como_t'].replace('livro', 'caderno').replace('libro', 'cuaderno'))}<div class="caixa como"><ol>{como}</ol></div>{nota(t['site'] + ' ' + t['creditos'])}""")
    sum_i = len(B.pags); B.add("")
    inicio, gab, extras_sum = {}, [], []
    cor = f"--cor:{B.cor}"
    blocos = blocos_de(B)
    for bi, bloco in enumerate(blocos):
        for l in bloco:
            n = B.num(l); rot = f"{t['licao']} {n}"; r = random.Random(l["id"]); lid = l["id"]
            inicio[lid] = len(B.pags) + 1
            bA = bloco_ex("A", t["exA"], f'<div class="caixa"><table class="exA">{ex_escolha(l["ex"], lang, r)}</table></div>')
            liga, resp_b = ex_liga(B, r.sample(l["voc"], min(6, len(l["voc"]))), r)
            bB = bloco_ex("B", t["exB"], liga)
            idx = [i for i in range(len(l["dlg"])) if 3 <= len(l["dlg"][i][1].split()) <= 12][1:5] or list(range(1, 5))
            bC = bloco_ex("C", t["exC"], f'<div class="caixa">{ex_traduz(B, [l["dlg"][i] for i in idx])}</div>')
            bD = bloco_ex("D", t["exD"], f"""<div class="caixa" style="display:flex;gap:5mm;align-items:center">
                 <img src="{qr(B.url(l))}" style="width:22mm;height:22mm"><div style="flex:1"><small class="det">{e(t['exD_det'])}</small>{linhas(3)}</div></div>""")
            lac = X.lacunas_dialogo(l, r)
            banco = [p for _, _, p in lac]; r.shuffle(banco)
            bF = bloco_ex("E", t["exF"], f"""<div class="banco">{' · '.join(e(p) for p in banco)}</div><div class="caixa"><table class="dlg">
                 {''.join(f'<tr><td class="p">{e(pe)}</td><td class="en">{e(f).replace("____", "<span class=linha></span>")}</td></tr>' for pe, f, _ in lac)}</table></div>""") if lac else ""
            ordem = X.embaralhar(l, r)
            bG = bloco_ex("F", t["exG"], f'<div class="caixa">{ex_ordem(ordem)}</div>') if ordem else ""
            bE = bloco_ex("G", t["exE"], f'<div class="caixa">{linhas(6)}</div>', t["exE_det"]) + \
                f"""<div class="auto"><b>{e(t['auto'])}</b>{''.join(f'<span>{e(o)}</span>' for o in t['auto_ops'])}</div>"""
            arranjo = {1: [[bA, bB], [bC, bD, bF], [bG, bE]], 2: [[bA, bB], [bC, bD], [bF, bG, bE]], 3: [[bA], [bB, bC], [bD, bF], [bG, bE]]}.get(
                B.partes(f"cad{lid}"), [[bA], [bB], [bC], [bD], [bF], [bG, bE]])
            for j, bl in enumerate([x for x in arranjo if any(x)]):
                B.add(f"""<div style="{cor}">{B.abertura(l) if j == 0 else ''}{''.join(bl)}</div>""", rot, f"cad{lid}")
            gab.append(f"""<div><b>{e(t['licao'])} {n} — {e(l[B.c['tit']])}</b><br>
              A: {" · ".join(f"{k + 1}. {e(x[1])}" for k, x in enumerate(l["ex"]))}<br>
              B: {resp_b}<br>C: {" / ".join(f"{k + 1}. {e(l['dlg'][i][1])}" for k, i in enumerate(idx))}<br>
              D: {" / ".join(e(l['dlg'][i][1]) for i in range(3))}<br>
              {f'E: {" · ".join(f"{k + 1}. {e(p)}" for k, (_, _, p) in enumerate(lac))}<br>' if lac else ''}
              {f'F: {" / ".join(f"{k + 1}. {e(c)}" for k, (_, c) in enumerate(ordem))}' if ordem else ''}</div>""")
        # revisão do bloco
        a, b = B.num(bloco[0]), B.num(bloco[-1]); rotr = f"{t['revisao']} {a}–{b}"; r = random.Random(700 + a)
        extras_sum.append((t["revisao"], t["rev_licoes"].format(a=a, b=b), len(B.pags) + 1))
        itens = [x for l in bloco for x in r.sample(l["ex"], 2)]
        liga, resp_b = ex_liga(B, [v for l in bloco for v in r.sample(l["voc"], 2)][:8], r)
        ordem = [o for l in bloco for o in X.embaralhar(l, random.Random(l["id"] + 77), 1, 5, 11)][:4]
        trad = [r.choice([d for d in l["dlg"] if 3 <= len(d[1].split()) <= 12] or l["dlg"]) for l in bloco[:4]]
        rv1 = bloco_ex("1", t["exA"], f'<div class="caixa"><table class="exA">{ex_escolha(itens, lang, r)}</table></div>')
        rv2 = bloco_ex("2", t["exB"], liga)
        rv3 = bloco_ex("3", t["exG"], f'<div class="caixa">{ex_ordem(ordem)}</div>') if ordem else ""
        rv4 = bloco_ex("4", t["exC"], f'<div class="caixa">{ex_traduz(B, trad)}</div>')
        ar = {1: [[rv1], [rv2, rv3, rv4]], 2: [[rv1], [rv2, rv3], [rv4]]}.get(B.partes(f"rev{a}"), [[rv1], [rv2], [rv3], [rv4]])
        for j, bl in enumerate(ar):
            B.add(f"""<div style="{cor}">{h2(B, t['revisao'] + ' · ' + t['rev_licoes'].format(a=a, b=b)) if j == 0 else ''}{''.join(bl)}</div>""", rotr, f"rev{a}")
        gab.append(f"""<div><b>{e(t['revisao'])} — {e(t['rev_licoes'].format(a=a, b=b))}</b><br>
          1: {" · ".join(f"{k + 1}. {e(x[1])}" for k, x in enumerate(itens))}<br>2: {resp_b}<br>
          3: {" / ".join(f"{k + 1}. {e(c)}" for k, (_, c) in enumerate(ordem))}<br>4: {" / ".join(f"{k + 1}. {e(d[1])}" for k, d in enumerate(trad))}</div>""")
        # testes: do meio (depois da metade) e final
        if bi == len(blocos) // 2 - 1 or bi == len(blocos) - 1:
            final = bi == len(blocos) - 1
            ls = B.L if final else [l for bl in blocos[:bi + 1] for l in bl]
            titulo = t["teste_final"] if final else t["teste_meio"]
            ta, tb = B.num(ls[0]), B.num(ls[-1]); r = random.Random(1300 + tb)
            extras_sum.append((titulo, t["rev_licoes"].format(a=ta, b=tb), len(B.pags) + 1))
            lo = r.choice(ls)
            vv = r.sample([v for l in ls for v in l["voc"]], 10)
            gi = r.sample([x for l in ls for x in l["ex"]], 12)
            oi = r.sample([o for l in ls for o in X.embaralhar(l, random.Random(l["id"] + 31), 2, 5, 11)], 4)
            cab = f"""<div class="teste-cab"><span>{e(t['nome'])}: <span class="linha" style="min-width:70mm"></span></span><span>{e(t['data'])}: <span class="linha" style="min-width:25mm"></span></span>
                 <span class="nota-t">{e(t['pontos'])}: ____ / 40</span></div><p class="det2">{e(t['teste_det'].format(a=ta, b=tb))}</p>"""
            p1 = bloco_ex("1", f"{t['t_ouvir']} (4 {t['pts']})", f"""<div class="caixa" style="display:flex;gap:5mm;align-items:center"><img src="{qr(B.url(lo))}" style="width:22mm;height:22mm">
                 <div style="flex:1"><small class="det">{e(t['t_ouvir_det'].format(n=B.num(lo)))}</small>{linhas(2)}</div></div>""")
            p2 = bloco_ex("2", f"{t['t_voc'].format(x=lingua)} (10 {t['pts']})", '<div class="caixa voc2">' + "".join(f'<p>{k + 1}. {e(B.voc_tr(v))} <span class="linha" style="min-width:38mm"></span></p>' for k, v in enumerate(vv)) + "</div>")
            p3 = bloco_ex("3", f"{t['t_gram']} (12 {t['pts']})", f'<div class="caixa"><table class="exA">{ex_escolha(gi, lang, r)}</table></div>')
            p4 = bloco_ex("4", f"{t['t_ordem']} (8 {t['pts']})", f'<div class="caixa">{ex_ordem(oi)}</div>')
            p5 = bloco_ex("5", f"{t['t_escrita']} (6 {t['pts']})", f'<div class="caixa">{linhas(8)}</div>', t["t_escrita_det"])
            ar = {1: [[p1, p2], [p3], [p4, p5]], 2: [[p1], [p2], [p3], [p4], [p5]]}.get(B.partes(f"teste{tb}"), [[p1], [p2], [p3], [p4], [p5]])
            for j, bl in enumerate(ar):
                B.add(f"""<div style="{cor}">{(h2(B, titulo) + cab) if j == 0 else ''}{''.join(bl)}</div>""", titulo, f"teste{tb}")
            gab.append(f"""<div><b>{e(titulo)} — {e(t['rev_licoes'].format(a=ta, b=tb))}</b><br>
              1: {" / ".join(e(d[1]) for d in lo["dlg"][:2])}<br>2: {" · ".join(f"{k + 1}. {e(v[0])}" for k, v in enumerate(vv))}<br>
              3: {" · ".join(f"{k + 1}. {e(x[1])}" for k, x in enumerate(gi))}<br>4: {" / ".join(f"{k + 1}. {e(c)}" for k, (_, c) in enumerate(oi))}</div>""")
    por = {1: 6, 2: 5, 3: 4}.get(B.partes("gab"), 3)
    for k in range(0, len(gab), por):
        topo = h2(B, t["gabarito"]) if k == 0 else ""
        B.add(f'{topo}<div class="gab">{"".join(gab[k:k + por])}</div>', t["gabarito"], "gab")
    linhas_p = "".join(f'<tr><td><b>{B.num(l)}</b> · {e(l[B.c["tit"]])}</td><td></td><td></td><td></td><td></td></tr>' for l in B.L)
    B.add(f"""{h2(B, t['progresso'])}<p class="det2">{e(t['progresso_det'])}</p>
      <table class="prog"><tr><th style="text-align:left">{e(t['licao'])}</th><th>{e(t['col_livro'])}</th><th>{e(t['col_caderno'])}</th><th>{e(t['col_app'])}</th><th>{e(t['col_data'])}</th></tr>{linhas_p}</table>""", t["progresso"], "prog")
    B.add(capa(t, "caderno", nivel, B.cor, B.c["nome"], lang, verso=True))
    sm = "".join(f'<tr><td class="n">{B.num(l)}</td><td class="en">{e(l[B.c["tit"]])}</td><td class="tr">{e(B.tema(l))}</td><td class="p">{t["pag"]} {inicio[l["id"]]}</td></tr>' for l in B.L)
    sm += "".join(f'<tr><td class="n">★</td><td class="en">{e(a)}</td><td class="tr">{e(b)}</td><td class="p">{t["pag"]} {pg}</td></tr>' for a, b, pg in extras_sum)
    B.pags[sum_i] = (f'{h2(B, t["sumario"])}<div class="caixa"><table class="sum">{sm}</table></div>', "", "sum")
    return B


async def estouros(pg, html_arq):
    await pg.goto(html_arq.as_uri()); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(200)
    return await pg.evaluate("""() => [...document.querySelectorAll('.page')].map((p,i)=>{
        const inn=p.querySelector('.inner'); if(!inn) return null;
        return inn.scrollHeight > inn.clientHeight + 2 ? [i+1, p.dataset.chave||''] : null }).filter(Boolean)""")


async def construir(pedidos):
    """Monta cada livro; se uma página não couber, divide essa parte e monta de novo (até 5 vezes)."""
    from playwright.async_api import async_playwright
    tmp = AQUI / "tmp"; tmp.mkdir(exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--allow-file-access-from-files"])
        pg = await b.new_page()
        await preparar_fauna(pg)
        await pg.set_viewport_size({"width": 1280, "height": 720})
        for curso, nivel, lang, tipo, saida, vol in pedidos:
            if vol:   # inglês novo (v2), por volume
                import gerar_en2 as G2
                f = (lambda c, n, lg, dv, _v=vol: G2.livro2(c, n, lg, _v, dv)) if tipo == "livro" else (lambda c, n, lg, dv, _v=vol: G2.caderno2(c, n, lg, _v, dv))
            else:
                f = livro if tipo == "livro" else caderno
            if pular(saida, curso, nivel, lang, tipo, vol): print(f"  = {saida.name} (sem mudanças)"); continue
            div = {}
            for volta in range(6):
                B = f(curso, nivel, lang, div)
                h = tmp / f"{curso}-{nivel}-{tipo}-{lang}{'-v' + str(vol) if vol else ''}.html"
                html_ = doc(B.render(), f"Evans {B.c['nome']} {nome_nivel(nivel)}{' · Vol. ' + str(vol) if vol else ''} — {T[lang][tipo]}")
                if vol: html_ = html_.replace("</style>", G2.CSS2 + "</style>", 1)
                h.write_text(html_)
                est = await estouros(pg, h)
                chaves = {c for _, c in est if c}
                if not chaves: break
                for c in chaves: div[c] = div.get(c, 1) + 1
            if est: print(f"  ⚠ {saida.name}: páginas com texto cortado: {[n for n, _ in est]}")
            await pg.pdf(path=str(saida), format="A4", print_background=True, prefer_css_page_size=True)
            marcar(saida, curso, nivel, lang, tipo, vol)
            print(f"  ✔ {saida}  ({len(B.pags)} págs.{', divididas: ' + str(len(div)) if div else ''})")
        await b.close()


# ---------------------------------------------------------------- não refazer o que não mudou
# Cada PDF guarda ao lado (.hash) a impressão digital das lições e do código que o geraram;
# se nada mudou, o PDF é reaproveitado (o site.yml guarda a pasta entre as publicações).
def impressao(curso, nivel, lang, tipo, vol):
    import hashlib
    h = hashlib.sha256(f"{curso}|{nivel}|{lang}|{tipo}|{vol}".encode())
    arqs = sorted(AQUI.glob("*.py")) + sorted((AQUI / "arte").glob("*")) + [WWW / "livros.js"]
    arqs += sorted((WWW / "en2").glob("*.js")) if vol else [WWW / a for a in CURSOS[curso]["arqs"]]
    for a in arqs: h.update(a.read_bytes())
    return h.hexdigest()


def pular(saida, *k):
    hs = saida.with_suffix(".hash")
    return saida.exists() and hs.exists() and hs.read_text().strip() == impressao(*k)


def marcar(saida, *k):
    saida.with_suffix(".hash").write_text(impressao(*k))


def catalogo():
    """Lê o catálogo de www/livros.js (curso → nível → línguas)."""
    txt = (WWW / "livros.js").read_text()
    return json.loads(txt.split("/*CATALOGO*/", 1)[1].split("/*FIM*/", 1)[0])


def main():
    args = sys.argv[1:]
    saida_base = AQUI / "pdf"
    if "--saida" in args:
        i = args.index("--saida"); saida_base = pathlib.Path(args[i + 1]).resolve(); del args[i:i + 2]
    if "--vol" in args:
        i = args.index("--vol"); del args[i:i + 2]
    if not args or args == ["--tudo"]:
        pedidos = [(c, n, ls) for c, nv in catalogo().items() for n, ls in nv.items()]
    else:
        pedidos = [(args[0], args[1], args[2:] or ["pt"])]
    import gerar_en2 as G2
    trab = []
    for curso, nivel, linguas in pedidos:
        saida = saida_base / curso / nivel; saida.mkdir(parents=True, exist_ok=True)
        # níveis em volumes (inglês novo): só os volumes novos — o livro antigo desse nível não é mais gerado
        vols = list(range(1, len(G2.VOLUMES[(curso, nivel)]) + 1)) if (curso, nivel) in G2.VOLUMES else [0]
        if "--vol" in sys.argv: vols = [int(sys.argv[sys.argv.index("--vol") + 1])]
        for lang in linguas:
            for vol in vols:
                for tipo in ("livro", "caderno"):
                    trab.append((curso, nivel, lang, tipo, saida / f"{curso}-{nivel}-{tipo}-{lang}{'-v' + str(vol) if vol else ''}.pdf", vol))
    asyncio.run(construir(trab))
    # geração completa: apaga os PDFs que não fazem mais parte do catálogo (ex.: o livro antigo do A1),
    # inclusive os que voltaram do cache do GitHub Actions
    if not args or args == ["--tudo"]:
        validos = {t[4].resolve() for t in trab}
        for f in sorted(saida_base.rglob("*")):
            if f.suffix in (".pdf", ".hash") and f.with_suffix(".pdf").resolve() not in validos:
                f.unlink(); print("apagado:", f.relative_to(saida_base))


if __name__ == "__main__":
    sys.modules["gerar"] = sys.modules["__main__"]   # gerar_en2 usa este mesmo módulo (e as mesmas imagens da fauna)
    main()

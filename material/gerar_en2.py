#!/usr/bin/env python3
"""Evans Languages — Livro do Aluno e Caderno de Exercícios do inglês novo (v2), por volume.

O A1 e o A2 novos têm 200 lições cada (20 unidades); cada volume reúne 5 unidades (50 lições).
Usado por gerar.py (VOLUMES): python3 material/gerar.py en A1 pt es · python3 material/gerar.py en A2 pt es
Made by Evangelista PS
"""
import json, random, subprocess, re
from gerar import (WWW, SITE, NIVEIS, T, X, e, img64, qr, dica, dividir, dividir_gram, capa, Livro, h2, nota, linhas,
                   ex_escolha, ex_liga, ex_ordem, ex_traduz, bloco_ex, nome_nivel)

# volumes do inglês novo: vêm de www/livros.js (/*VOLUMES*/ … /*FIMVOL*/): curso → nível → [[primeira lição, última], ...]
def _volumes():
    txt = (WWW / "livros.js").read_text()
    if "/*VOLUMES*/" not in txt: return {}
    d = json.loads(txt.split("/*VOLUMES*/", 1)[1].split("/*FIMVOL*/", 1)[0])
    return {(c, n): [tuple(x) for x in v] for c, nv in d.items() for n, v in nv.items()}


VOLUMES = _volumes()

T2 = {
  "pt": {"unidade": "Unidade", "vol": "Volume", "vol_det": "Unidades {a} a {b} · Lições {c} a {d}",
         "cena": "Cena", "leitura": "Leitura", "perguntas": "Responda sobre o texto", "palavras_txt": "Palavras do texto",
         "escrita": "Escrita", "usar": "Use estas palavras:", "escreva": "Escreva aqui (mínimo de {n} palavras):",
         "fala": "Fale!", "fala_det": "Leia cada frase em voz alta. Depois, escaneie o código e treine a pronúncia no app, na aba Fala.",
         "respostas": "Respostas", "respostas_det": "Respostas da leitura e um modelo de resposta para cada escrita.",
         "r_leitura": "Leitura", "r_modelo": "Modelo de escrita", "def": "em inglês",
         "obj_leitura": "ler o texto “{x}”", "obj_escrita": "escrever um texto curto em inglês",
         "exAB": "Escolha a palavra certa e complete", "exR": "Reescreva as frases",
         "ti": {"neg": "Escreva na negativa", "perg": "Transforme em pergunta", "curta": "Escreva com a forma curta (contração)", "completa": "Escreva sem contração", "sim": "Responda que sim (resposta curta)", "nao": "Responda que não (resposta curta)", "sujeito": "Troque o sujeito por", "corrigir": "Corrija o erro", "plural": "Passe para o plural", "completar": "Escreva em inglês"},
         "rev_unid": "Revisão da Unidade {n}", "teste_vol": "Teste do volume"},
  "es": {"unidade": "Unidad", "vol": "Volumen", "vol_det": "Unidades {a} a {b} · Lecciones {c} a {d}",
         "cena": "Escena", "leitura": "Lectura", "perguntas": "Responde sobre el texto", "palavras_txt": "Palabras del texto",
         "escrita": "Escritura", "usar": "Usa estas palabras:", "escreva": "Escribe aquí (mínimo de {n} palabras):",
         "fala": "¡Habla!", "fala_det": "Lee cada frase en voz alta. Después, escanea el código y practica la pronunciación en la app, en la pestaña Hablar.",
         "respostas": "Respuestas", "respostas_det": "Respuestas de la lectura y un modelo de respuesta para cada escritura.",
         "r_leitura": "Lectura", "r_modelo": "Modelo de escritura", "def": "en inglés",
         "obj_leitura": "leer el texto «{x}»", "obj_escrita": "escribir un texto corto en inglés",
         "exAB": "Elige la palabra correcta y completa", "exR": "Reescribe las frases",
         "ti": {"neg": "Escribe en negativo", "perg": "Conviértelo en pregunta", "curta": "Escribe con la forma corta (contracción)", "completa": "Escribe sin contracción", "sim": "Responde que sí (respuesta corta)", "nao": "Responde que no (respuesta corta)", "sujeito": "Cambia el sujeto por", "corrigir": "Corrige el error", "plural": "Pásalo al plural", "completar": "Escríbelo en inglés"},
         "rev_unid": "Repaso de la Unidad {n}", "teste_vol": "Examen del volumen"},
}

CSS2 = """
.unid{position:absolute;inset:0;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;color:#fff;
  background:linear-gradient(180deg,#0F4C86 0%,#0C3468 40%,#081A3C 100%)}
.unid .u-n{font:800 16pt Lexend;letter-spacing:.2em;text-transform:uppercase;opacity:.85}
.unid .u-num{font:800 110pt/1 Bricolage;color:var(--cor);margin:4mm 0}
.unid .u-tit{font:800 30pt/1.15 Bricolage;max-width:160mm}.unid .u-en{font:500 14pt Lexend;opacity:.8;margin-top:3mm}
.unid ul{list-style:none;padding:0;margin:12mm 0 0;font-size:11pt;line-height:1.9;text-align:left;background:rgba(255,255,255,.08);border-radius:5mm;padding:5mm 9mm}
.unid ul b{color:var(--cor);display:inline-block;min-width:12mm}
.cena-t{font:700 10pt Lexend;color:#C2477A;text-transform:uppercase;letter-spacing:.05em;margin:0 0 1.5mm}
.voc td{padding:1.3mm 2.5mm}.voc td.en{width:34%}.voc td.tr{width:33%}.voc td.def{color:#8A9BBA;font-size:8pt;font-style:italic}
.texto p{margin:0 0 2.6mm;font-size:10.8pt;line-height:1.6;text-align:justify}
.texto h3{font-size:13pt;margin:0 0 3mm}
.perg li{margin:0 0 2.6mm;font-size:10pt}.perg ol{margin:0;padding-left:5mm}.perg .ops{display:block;color:#3D5A8A;font-size:9.3pt;margin-top:.6mm}
.perg .ops i{font-style:normal;margin-right:5mm}.perg .ops i b{color:#0C3468}
.falar td{padding:1.4mm 2mm;border-bottom:.25mm solid #E3ECF8;font-size:9.8pt}.falar td.en{font-weight:600;color:#0C2A57;width:55%}.falar td.tr{color:#5F7396;font-style:italic}
.tarefa{font-size:10.8pt;line-height:1.55}
.rq td{padding:1.4mm 1.5mm;font-size:9.8pt;vertical-align:top}.rq td.k{width:6mm;color:#55698F}.rq .ins{display:block;color:#55698F;font-size:8.3pt}
.rq .base{font-weight:600;color:#0C2A57}
.resp div{break-inside:avoid;margin-bottom:3.5mm;font-size:8.4pt;line-height:1.45}.resp{columns:2;column-gap:7mm}.resp b{color:#0C3468}
"""


def dados_v2(de, ate):
    js = ("global.window={};" + f'require("{WWW / "en2" / "indice.js"}");'
          + "const I=window.EN2_INDICE;const us=[...new Set(I.licoes.filter(l=>l.id>=%d&&l.id<=%d).map(l=>l.u))];" % (de, ate)
          + f'us.forEach(u=>require("{WWW / "en2"}/u"+String(u).padStart(3,"0")+".js"));'
          + "const out=[];us.forEach(u=>(window.EN2_LICOES[u]||[]).forEach(x=>{const i=I.licoes.find(l=>l.id===x.id);if(x.id>=%d&&x.id<=%d)out.push(Object.assign({},i,x))}));" % (de, ate)
          + "console.log(JSON.stringify({L:out.sort((a,b)=>a.id-b.id),U:I.unidades.filter(u=>us.includes(u.u))}))")
    return json.loads(subprocess.run(["node", "-e", js], capture_output=True, text=True, check=True).stdout)


def tema_curto(s, n=80):
    import re
    if len(s) <= n: return s
    partes = re.split(r"(:| \(| — |; |, e )", s)
    out, i = partes[0], 1
    while len(out) < 28 and i + 1 < len(partes):
        out += partes[i] + partes[i + 1]; i += 2
    out = out.rstrip(" ,;:(—")
    if len(out) > n: out = out[:n].rsplit(" ", 1)[0].rstrip(" ,;:(—") + "…"
    return out


class Livro2(Livro):
    def __init__(self, curso, nivel, lang, tipo, vol, div=None):
        self.curso, self.nivel, self.lang, self.tipo, self.vol = curso, nivel, lang, tipo, vol
        self.div = div or {}
        self.t = dict(T[lang]); self.t2 = T2[lang]
        self.c = {"nome": "English", "tit": "tit", "tema": {"pt": "pt", "es": "es"}, "dlg": {"pt": 2, "es": 3}, "voc": {"pt": 1, "es": 2}}
        _, _, self.cor = NIVEIS[nivel]
        self.de, self.ate = VOLUMES[(curso, nivel)][vol - 1]
        d = dados_v2(self.de, self.ate); self.L, self.U = d["L"], d["U"]
        self.pags = []

    def num(self, l): return l["id"]
    def tema(self, l):
        # a partir do B2 (lição 801) a descrição da lição é longa: no livro vai só a primeira parte
        x = super().tema(l)
        return tema_curto(x) if l["id"] > 800 else x
    def cab(self, rot):
        s = super().cab(rot)
        return s.replace(f"· {e(self.t[self.tipo])}", f"· {e(self.t[self.tipo])} · {e(self.t2['vol'])} {self.vol}", 1)

    def unidades(self):
        return [(u, [l for l in self.L if l["u"] == u["u"]]) for u in self.U]

    def pag_unidade(self, u, ls):
        tl = lambda x: x.get(self.lang) or x.get("pt")
        lista = "".join(f"<li><b>{l['id']}</b>{e(l['tit'])} · <span style='opacity:.8'>{e(self.tema(l))}</span></li>" for l in ls)
        return f"""<section class="page" style="--cor:{self.cor}"><div class="unid">
          <div class="u-n">{e(self.t2['unidade'])}</div><div class="u-num">{u['u']}</div>
          <div class="u-tit">{e(tl(u['tit']))}</div><div class="u-en">{e(u['tit']['en'])}</div><ul>{lista}</ul></div></section>"""


def capa2(B, verso=False):
    s = capa(B.t, B.tipo, B.nivel, B.cor, "English", B.lang, verso)
    if verso: return s
    a, b = B.U[0]["u"], B.U[-1]["u"]
    vol = f'<div class="c-desc" style="font-weight:700;opacity:1">{e(B.t2["vol"])} {B.vol} · {e(B.t2["vol_det"].format(a=a, b=b, c=B.de, d=B.ate))}</div>'
    return s.replace('<div class="c-desc">', vol + '<div class="c-desc">', 1)


def tl(d, lang): return d.get(lang) or d.get("pt") or ""


def dica2(frase, lang):
    if lang == "pt": return dica(frase, lang)
    return re.sub(r"\s*\((?![^)]*/)[^)]*\)", "", dica(frase, lang))


def esc_ex(itens, lang, r, ini=0):
    return ex_escolha([(dica2(x[0], lang), x[1], x[2]) for x in itens], "pt", r, ini)


# ---------------------------------------------------------------- Livro do Aluno (v2)
def livro2(curso, nivel, lang, vol, div=None):
    B = Livro2(curso, nivel, lang, "livro", vol, div); t, t2 = B.t, B.t2
    B.add(capa2(B))
    como = "".join(f'<li><span class="n">{k + 1}</span><div><b>{e(a)}</b>{e(b)}</div></li>' for k, (a, b) in enumerate(t["como"]))
    B.add(f"""{h2(B, t['como_t'])}<div class="caixa como"><ol>{como}</ol></div>{nota(t['site'] + ' ' + t['creditos'])}""")
    ns = max(2, B.partes("sum"))   # páginas do sumário (2; mais se o conteúdo não couber)
    sum_i = len(B.pags)
    for _ in range(ns): B.add("")
    inicio, revs, resp = {}, [], []
    cont = f' <small style="font:500 10pt Lexend;color:#7A8BAA">({e(t["continua"])})</small>'
    for u, ls in B.unidades():
        B.add(B.pag_unidade(u, ls))
        for l in ls:
            n = l["id"]; lid = n; rot = f"{t['licao']} {n}"; r = random.Random(500 + lid)
            inicio[lid] = len(B.pags) + 1
            g = tl(l["gram"], lang)
            tops = X.topicos_gram(g)
            objs = [t["obj1"].format(x=B.tema(l)), t["obj2"].format(x=len(l["voc"]))] + ([t["obj3"].format(x="; ".join(tops))] if tops else []) + \
                   [t2["obj_leitura"].format(x=l["leitura"]["tit"]), t2["obj_escrita"]]
            dest = r.sample(l["voc"], min(8, len(l["voc"])))
            B.add(f"""{B.abertura(l)}
              <div class="caixa"><h3 class="mini">{e(t['obj_t'])}…</h3><ul class="objs">{''.join(f'<li>{e(o)}</li>' for o in objs)}</ul></div>
              <h3 class="sub">{e(t['destaque'])}</h3><div class="chips">{''.join(f'<span><b>{e(v[0])}</b> {e(B.voc_tr(v))}</span>' for v in dest)}</div>
              <img class="masc-abre" src="{img64('mascote.png')}">""", rot, f"abre{lid}")
            # diálogo: cena 1 e cena 2
            c2 = l.get("cena2") or len(l["dlg"])
            cenas = [(0, l["dlg"][:c2]), (1, l["dlg"][c2:])]
            blocos = []
            for k, falas in cenas:
                if not falas: continue
                tt = f'{t2["cena"]} {k + 1}' + (f' · {tl(l["cenas"][k], lang)}' if l.get("cenas") and len(l["cenas"]) > k else "")
                blocos.append((tt, falas))
            # 1 = as duas cenas numa página; 2 = uma cena por página; 3+ = cada cena dividida em partes
            kd = B.partes(f"dlg{lid}"); pedacos = []
            for tt, falas in blocos:
                for j, fat in enumerate(dividir(falas, max(1, kd - 1))):
                    pedacos.append((tt if j == 0 else tt + " (" + t["continua"] + ")", fat))
            por_pag = 2 if kd == 1 else 1
            for j in range(0, len(pedacos), por_pag):
                corpo = "".join(f'<p class="cena-t">{e(tt)}</p><div class="caixa" style="margin-bottom:4mm"><table class="dlg">' +
                                "".join(f'<tr><td class="p">{e(d[0])}</td><td class="en">{e(d[1])}</td><td class="tr">{e(B.dlg_tr(d))}</td></tr>' for d in fat) +
                                "</table></div>" for tt, fat in pedacos[j:j + por_pag])
                B.add(f"""{h2(B, t['dialogo'] + ' · ' + l['tit'], cont if j else '')}{corpo}{nota(t['ouca_det'], t['ouca'] + '.') if j == 0 else ''}""", rot, f"dlg{lid}")
            # vocabulário
            for j, fat in enumerate(dividir(l["voc"], B.partes(f"voc{lid}"))):
                vc = "".join(f'<tr><td class="en">{e(v[0])}</td><td class="tr">{e(B.voc_tr(v))}</td><td class="def">{e(v[3]) if len(v) > 3 else ""}</td></tr>' for v in fat)
                B.add(f"""{h2(B, t['vocabulario'] + ' · ' + l['tit'], cont if j else '')}<div class="caixa"><table class="voc">{vc}</table></div>{nota(t['fale'], t['fale_t']) if j == 0 else ''}""", rot, f"voc{lid}")
            # gramática
            for j, gg in enumerate(dividir_gram(g, B.partes(f"gram{lid}"))):
                B.add(f"""{h2(B, t['gramatica'], cont if j else '')}<div class="caixa gram">{gg}</div>""", rot, f"gram{lid}")
            # leitura
            L_ = l["leitura"]; letras = "abc"
            txt = "".join(f"<p>{e(p)}</p>" for p in L_["texto"].split("\n") if p.strip())
            pergs, gabl = "", []
            for q in L_["perguntas"]:
                ops = q[2][:]; random.Random(lid * 7 + len(q[0])).shuffle(ops)
                pergs += f'<li>{e(q[0])}<span class="ops">{"".join(f"<i><b>{letras[k]})</b> {e(o)}</i>" for k, o in enumerate(ops))}</span></li>'
                gabl.append(letras[ops.index(q[1])])
            glos = "".join(f'<span><b>{e(g_[0])}</b> {e(g_[1] if lang == "pt" else g_[2])}</span>' for g_ in L_["glossario"])
            pl = B.partes(f"leit{lid}")
            p_txt = f'<div class="caixa texto"><h3>{e(L_["tit"])}</h3>{txt}</div>'
            p_q = f'<h3 class="sub">{e(t2["perguntas"])}</h3><div class="caixa perg"><ol>{pergs}</ol></div><h3 class="sub">{e(t2["palavras_txt"])}</h3><div class="chips">{glos}</div>'
            blocos = [p_txt + p_q] if pl == 1 else [p_txt, p_q]
            if pl >= 3 and lid > 800:   # B2: texto longo demais para uma página → o texto vai em duas
                ps = [x for x in L_["texto"].split("\n") if x.strip()]; m = (len(ps) + 1) // 2
                blocos = [f'<div class="caixa texto"><h3>{e(L_["tit"])}</h3>{"".join(f"<p>{e(x)}</p>" for x in ps[:m])}</div>',
                          f'<div class="caixa texto">{"".join(f"<p>{e(x)}</p>" for x in ps[m:])}</div>', p_q]
            for j, corpo in enumerate(blocos):
                B.add(f"""{h2(B, t2['leitura'] + ' · ' + t['licao'] + ' ' + str(n), cont if j else '')}{corpo}""", rot, f"leit{lid}")
            # escrita + fala
            E = l["escrita"]
            fala_url = f"{SITE}/?curso={curso}#licao/{lid}/fala"
            p_esc = f"""<div class="ex"><h3><span class="l">1</span>{e(t2['escrita'])}</h3><div class="caixa"><p class="tarefa">{e(tl(E['tarefa'], lang))}</p>
                <small class="det">{e(t2['usar'])}</small><div class="chips" style="margin-bottom:2mm">{''.join(f'<span><b>{e(w)}</b></span>' for w in E.get('usar', []))}</div>
                {f'<small class="det">{e(tl(E["dicas"], lang))}</small>' if E.get('dicas') else ''}
                <small class="det" style="margin-top:2mm">{e(t2['escreva'].format(n=E.get('min', 0)))}</small>{linhas(6 if B.partes(f'esc{lid}') == 1 else 12)}</div></div>"""
            fr = "".join(f'<tr><td class="en">{e(f[0])}</td><td class="tr">{e(f[1] if lang == "pt" else f[2])}</td></tr>' for f in l.get("falar", []))
            p_fala = f"""<div class="ex"><h3><span class="l">2</span>{e(t2['fala'])}</h3><div class="caixa" style="display:flex;gap:4mm;align-items:flex-start">
                <div style="flex:1"><small class="det">{e(t2['fala_det'])}</small><table class="falar">{fr}</table></div>
                <img src="{qr(fala_url)}" style="width:22mm;height:22mm;flex:none"></div></div>"""
            arr = [[p_esc, p_fala]] if B.partes(f"esc{lid}") == 1 else [[p_esc], [p_fala]]
            for j, bl in enumerate(arr):
                B.add(f"""{h2(B, t['pratica'] + ' · ' + t['licao'] + ' ' + str(n), cont if j else '')}{''.join(bl)}""", rot, f"esc{lid}")
            resp.append(f"""<div><b>{e(t['licao'])} {n} — {e(l['tit'])}</b><br>{e(t2['r_leitura'])}: {" · ".join(f"{k + 1}{x}" for k, x in enumerate(gabl))}<br>
              <i>{e(t2['r_modelo'])}:</i> {e(E['modelo'])}</div>""")
        # revisão da unidade
        un = u["u"]; rotr = t2["rev_unid"].format(n=un); r = random.Random(900 + un)
        revs.append((un, len(B.pags) + 1))
        tab = "".join(f'<tr><td class="n">{l["id"]}</td><td class="en">{e(l["tit"])}</td><td class="tr">{e(B.tema(l))}</td><td class="tr">{e("; ".join(X.topicos_gram(tl(l["gram"], lang), 1)))}</td></tr>' for l in ls)
        pal = [v for l in ls for v in r.sample(l["voc"], min(2, len(l["voc"])))][:{1: 20, 2: 20, 3: 16}.get(B.partes(f"rev{un}"), 12)]
        B.add(f"""{h2(B, rotr)}
          <h3 class="sub">{e(t['rev_aprendeu'])}</h3><div class="caixa"><table class="sum">{tab}</table></div>
          <h3 class="sub">{e(t['rev_palavras'])}</h3><div class="chips grade">{''.join(f'<span><b>{e(v[0])}</b> {e(B.voc_tr(v))}</span>' for v in pal)}</div>""", rotr, f"rev{un}")
        itens = [x for l in ls for x in r.sample(l["ex"], 1)]
        ex = esc_ex(itens, lang, r)
        cons = "".join(f'<tr><td>{e(t["obj1"].format(x=B.tema(l)).capitalize())}</td>{"".join(f"<td class=op><span class=cx></span>{e(o)}</td>" for o in t["rev_ops"])}</tr>' for l in ls)
        pc = f"""{h2(B, t['rev_consigo'])}<div class="caixa"><table class="consigo">{cons}</table></div>"""
        pp = f"""<h3 class="sub">{e(t['rev_pratica'])}</h3><div class="caixa"><table class="exA">{ex}</table></div>
          <p class="resp-mini"><b>{e(t['rev_resp'])}:</b> {" · ".join(f"{k + 1}. {e(x[1])}" for k, x in enumerate(itens))}</p>"""
        for bl in ([pc + pp] if B.partes(f"rev2{un}") == 1 else [pc, pp]):
            B.add(bl, rotr, f"rev2{un}")
    # verbos irregulares (no último volume)
    if vol == len(VOLUMES[(curso, nivel)]):
        col = 3 if lang == "pt" else 4
        for j, fat in enumerate(dividir(X.VERBOS_EN, B.partes("verbos"))):
            vb = "".join(f'<tr><td class="en">{e(v[0])}</td><td>{e(v[1])}</td><td>{e(v[2])}</td><td class="tr">{e(v[col])}</td></tr>' for v in fat)
            B.add(f"""{h2(B, t['verbos_t'], cont if j else '')}{f'<p class="det2">{e(t["verbos_det"])}</p>' if j == 0 else ''}<div class="caixa"><table class="verbos">
              <tr><th>{e(t['col_base'])}</th><th>{e(t['col_passado'])}</th><th>{e(t['col_part'])}</th><th>{e(t['col_trad'])}</th></tr>{vb}</table></div>""", t["verbos_t"], "verbos")
    # respostas (leitura + modelos de escrita)
    por = {1: 8, 2: 6, 3: 5, 4: 4, 5: 3}.get(B.partes("resp"), 2)   # C2: modelos de 280+ palavras podem pedir 3 ou 2 por página
    for k in range(0, len(resp), por):
        topo = f'{h2(B, t2["respostas"])}<p class="det2">{e(t2["respostas_det"])}</p>' if k == 0 else ""
        B.add(f'{topo}<div class="resp">{"".join(resp[k:k + por])}</div>', t2["respostas"], "resp")
    # glossário
    pal = {}
    for l in B.L:
        for v in l["voc"]:
            pal.setdefault(v[0].lower(), (v[0], B.voc_tr(v), l["id"]))
    itens = sorted(pal.values(), key=lambda x: x[0].lower())
    por = {1: 120, 2: 100, 3: 84}.get(B.partes("glos"), 70)
    for k in range(0, len(itens), por):
        gl = "".join(f'<div><b>{e(a)}</b> <span>{e(b)}</span> <em>{n}</em></div>' for a, b, n in itens[k:k + por])
        topo = f'{h2(B, t["glossario"])}<p class="det2">{e(t["glossario_det"].format(n=nome_nivel(nivel) + " · " + t2["vol"] + " " + str(vol)))}</p>' if k == 0 else ""
        B.add(f'{topo}<div class="glos">{gl}</div>', t["glossario"], "glos")
    ultimo = vol == len(VOLUMES[(curso, nivel)])
    fim = t["parabens"][nivel] if ultimo else t["agora"].replace("{n}", str(B.ate))
    B.add(f"""<div style="text-align:center;margin-top:40mm"><img src="{img64('mascote.png')}" style="width:60mm">
       <h1 style="font-size:24pt;margin:6mm 0 3mm">{e(t['fim'])}</h1><p style="font-size:12pt;color:#3D5A8A;max-width:140mm;margin:0 auto">{e(fim)}</p></div>""")
    B.add(capa2(B, verso=True))
    sm = "".join(f'<tr><td class="n">{l["id"]}</td><td class="en">{e(l["tit"])}</td><td class="tr">{e(B.tema(l))}</td><td class="p">{t["pag"]} {inicio[l["id"]]}</td></tr>' for l in B.L)
    sm += "".join(f'<tr><td class="n">★</td><td class="en">{e(t2["rev_unid"].format(n=un))}</td><td class="tr"></td><td class="p">{t["pag"]} {pg}</td></tr>' for un, pg in revs)
    for j, fat in enumerate(dividir(sm.split("</tr>")[:-1], ns)):
        B.pags[sum_i + j] = (f'{h2(B, t["sumario"], cont if j else "")}<div class="caixa"><table class="sum">{"</tr>".join(fat)}</tr></table></div>', "", "sum")
    return B


# ---------------------------------------------------------------- Caderno de Exercícios (v2)
def trans_de(l, t2):
    # "completar" traz a frase em português: no caderno em espanhol fica de fora
    return [tr for tr in l.get("trans", []) if not (t2 is T2["es"] and tr[0] == "completar")]


def rq_bloco(l, t2):
    rows = []
    for k, tr in enumerate(trans_de(l, t2)):
        cod, base = tr[0], tr[1]; extra = tr[3] if len(tr) > 3 else ""
        ins = t2["ti"].get(cod, "") + (f": {extra}" if extra else "")
        rows.append(f'<tr><td class="k">{k + 1}.</td><td><span class="ins">{e(ins)}</span><span class="base">{e(base)}</span>{linhas(1)}</td></tr>')
    return f'<div class="caixa"><table class="rq">{"".join(rows)}</table></div>'


def caderno2(curso, nivel, lang, vol, div=None):
    B = Livro2(curso, nivel, lang, "caderno", vol, div); t, t2 = B.t, B.t2
    B.add(capa2(B))
    como = "".join(f'<li><span class="n">{k + 1}</span><div><b>{e(a)}</b>{e(b)}</div></li>' for k, (a, b) in enumerate(t["como_cad"]))
    B.add(f"""{h2(B, t['como_t'].replace('livro', 'caderno').replace('libro', 'cuaderno'))}<div class="caixa como"><ol>{como}</ol></div>{nota(t['site'] + ' ' + t['creditos'])}""")
    ns = max(2, B.partes("sum"))   # páginas do sumário (2; mais se o conteúdo não couber)
    sum_i = len(B.pags)
    for _ in range(ns): B.add("")
    inicio, gab, extras_sum = {}, [], []
    cor = f"--cor:{B.cor}"
    unids = B.unidades()
    for ui, (u, ls) in enumerate(unids):
        B.add(B.pag_unidade(u, ls))
        for l in ls:
            n = l["id"]; lid = n; rot = f"{t['licao']} {n}"; r = random.Random(lid)
            inicio[lid] = len(B.pags) + 1
            exA, exB = l["ex"][:12], l["ex"][12:]
            bA = bloco_ex("A", t2["exAB"], f'<div class="caixa"><table class="exA">{esc_ex(exA, lang, r)}</table></div>')
            bB = bloco_ex("B", t2["exAB"], f'<div class="caixa"><table class="exA">{esc_ex(exB, lang, r, 12)}</table></div>') if exB else ""
            liga, resp_c = ex_liga(B, r.sample(l["voc"], min(6, len(l["voc"]))), r)
            bC = bloco_ex("C", t["exB"], liga)
            bD = bloco_ex("D", t2["exR"], rq_bloco(l, t2)) if l.get("trans") else ""
            lac = X.lacunas_dialogo(l, r)
            banco = [p for _, _, p in lac]; r.shuffle(banco)
            bE = bloco_ex("E", t["exF"], f"""<div class="banco">{' · '.join(e(p) for p in banco)}</div><div class="caixa"><table class="dlg">
                 {''.join(f'<tr><td class="p">{e(pe)}</td><td class="en">{e(f).replace("____", "<span class=linha></span>")}</td></tr>' for pe, f, _ in lac)}</table></div>""") if lac else ""
            ordem = X.embaralhar(l, r)
            bF = bloco_ex("F", t["exG"], f'<div class="caixa">{ex_ordem(ordem)}</div>') if ordem else ""
            bG = bloco_ex("G", t["exD"], f"""<div class="caixa" style="display:flex;gap:5mm;align-items:center">
                 <img src="{qr(B.url(l))}" style="width:22mm;height:22mm"><div style="flex:1"><small class="det">{e(t['exD_det'])}</small>{linhas(3)}</div></div>""") + \
                f"""<div class="auto"><b>{e(t['auto'])}</b>{''.join(f'<span>{e(o)}</span>' for o in t['auto_ops'])}</div>"""
            arranjo = {1: [[bA, bB], [bC, bD], [bE, bF, bG]], 2: [[bA], [bB, bC], [bD], [bE, bF], [bG]]}.get(
                B.partes(f"cad{lid}"), [[bA], [bB], [bC], [bD], [bE], [bF], [bG]])
            for j, bl in enumerate([x for x in arranjo if any(x)]):
                B.add(f"""<div style="{cor}">{B.abertura(l) if j == 0 else ''}{''.join(bl)}</div>""", rot, f"cad{lid}")
            gab.append(f"""<div><b>{e(t['licao'])} {n} — {e(l['tit'])}</b><br>
              A: {" · ".join(f"{k + 1}. {e(x[1])}" for k, x in enumerate(exA))}<br>
              {f'B: {" · ".join(f"{k + 13}. {e(x[1])}" for k, x in enumerate(exB))}<br>' if exB else ''}
              C: {resp_c}<br>
              {f'D: {" / ".join(f"{k + 1}. {e(tr[2][0])}" for k, tr in enumerate(trans_de(l, t2)))}<br>' if l.get("trans") else ''}
              {f'E: {" · ".join(f"{k + 1}. {e(p)}" for k, (_, _, p) in enumerate(lac))}<br>' if lac else ''}
              {f'F: {" / ".join(f"{k + 1}. {e(c)}" for k, (_, c) in enumerate(ordem))}<br>' if ordem else ''}
              G: {" / ".join(e(d[1]) for d in l['dlg'][:3])}</div>""")
        # revisão da unidade
        un = u["u"]; rotr = t2["rev_unid"].format(n=un); r = random.Random(700 + un)
        extras_sum.append((rotr, "", len(B.pags) + 1))
        itens = [x for l in ls for x in r.sample(l["ex"], 1)][:12]
        liga, resp_b = ex_liga(B, [v for l in ls for v in r.sample(l["voc"], 1)][:8], r)
        ordem = [o for l in ls for o in X.embaralhar(l, random.Random(l["id"] + 77), 1, 5, 11)][:5]
        trad = [r.choice([d for d in l["dlg"] if 3 <= len(d[1].split()) <= 12] or l["dlg"]) for l in ls[:5]]
        rv1 = bloco_ex("1", t["exA"], f'<div class="caixa"><table class="exA">{esc_ex(itens, lang, r)}</table></div>')
        rv2 = bloco_ex("2", t["exB"], liga)
        rv3 = bloco_ex("3", t["exG"], f'<div class="caixa">{ex_ordem(ordem)}</div>') if ordem else ""
        rv4 = bloco_ex("4", t["exC"], f'<div class="caixa">{ex_traduz(B, trad)}</div>')
        ar = {1: [[rv1], [rv2, rv3, rv4]], 2: [[rv1], [rv2, rv3], [rv4]]}.get(B.partes(f"rev{un}"), [[rv1], [rv2], [rv3], [rv4]])
        for j, bl in enumerate(ar):
            B.add(f"""<div style="{cor}">{h2(B, rotr) if j == 0 else ''}{''.join(bl)}</div>""", rotr, f"rev{un}")
        gab.append(f"""<div><b>{e(rotr)}</b><br>
          1: {" · ".join(f"{k + 1}. {e(x[1])}" for k, x in enumerate(itens))}<br>2: {resp_b}<br>
          3: {" / ".join(f"{k + 1}. {e(c)}" for k, (_, c) in enumerate(ordem))}<br>4: {" / ".join(f"{k + 1}. {e(d[1])}" for k, d in enumerate(trad))}</div>""")
    # teste do volume
    ls = B.L; r = random.Random(1300 + B.ate); titulo = t2["teste_vol"] + f" {vol}"
    extras_sum.append((titulo, t["rev_licoes"].format(a=B.de, b=B.ate), len(B.pags) + 1))
    lo = r.choice(ls)
    vv = r.sample([v for l in ls for v in l["voc"]], 10)
    gi = r.sample([x for l in ls for x in l["ex"]], 12)
    oi = r.sample([o for l in ls for o in X.embaralhar(l, random.Random(l["id"] + 31), 2, 5, 11)], 4)
    lingua = t["lingua_curso"].get(curso, "English")
    cab = f"""<div class="teste-cab"><span>{e(t['nome'])}: <span class="linha" style="min-width:70mm"></span></span><span>{e(t['data'])}: <span class="linha" style="min-width:25mm"></span></span>
         <span class="nota-t">{e(t['pontos'])}: ____ / 40</span></div><p class="det2">{e(t['teste_det'].format(a=B.de, b=B.ate))}</p>"""
    p1 = bloco_ex("1", f"{t['t_ouvir']} (4 {t['pts']})", f"""<div class="caixa" style="display:flex;gap:5mm;align-items:center"><img src="{qr(B.url(lo))}" style="width:22mm;height:22mm">
         <div style="flex:1"><small class="det">{e(t['t_ouvir_det'].format(n=lo['id']))}</small>{linhas(2)}</div></div>""")
    p2 = bloco_ex("2", f"{t['t_voc'].format(x=lingua)} (10 {t['pts']})", '<div class="caixa voc2">' + "".join(f'<p>{k + 1}. {e(B.voc_tr(v))} <span class="linha" style="min-width:38mm"></span></p>' for k, v in enumerate(vv)) + "</div>")
    p3 = bloco_ex("3", f"{t['t_gram']} (12 {t['pts']})", f'<div class="caixa"><table class="exA">{esc_ex(gi, lang, r)}</table></div>')
    p4 = bloco_ex("4", f"{t['t_ordem']} (8 {t['pts']})", f'<div class="caixa">{ex_ordem(oi)}</div>')
    p5 = bloco_ex("5", f"{t['t_escrita']} (6 {t['pts']})", f'<div class="caixa">{linhas(8)}</div>', t["t_escrita_det"])
    ar = {1: [[p1, p2], [p3], [p4, p5]]}.get(B.partes("teste"), [[p1], [p2], [p3], [p4], [p5]])
    for j, bl in enumerate(ar):
        B.add(f"""<div style="{cor}">{(h2(B, titulo) + cab) if j == 0 else ''}{''.join(bl)}</div>""", titulo, "teste")
    gab.append(f"""<div><b>{e(titulo)}</b><br>
      1: {" / ".join(e(d[1]) for d in lo["dlg"][:2])}<br>2: {" · ".join(f"{k + 1}. {e(v[0])}" for k, v in enumerate(vv))}<br>
      3: {" · ".join(f"{k + 1}. {e(x[1])}" for k, x in enumerate(gi))}<br>4: {" / ".join(f"{k + 1}. {e(c)}" for k, (_, c) in enumerate(oi))}</div>""")
    por = {1: 6, 2: 5, 3: 4}.get(B.partes("gab"), 3)
    for k in range(0, len(gab), por):
        topo = h2(B, t["gabarito"]) if k == 0 else ""
        B.add(f'{topo}<div class="gab">{"".join(gab[k:k + por])}</div>', t["gabarito"], "gab")
    # a partir do C1 (lição 1201) os títulos são longos: a tabela de progresso vai em três páginas
    for j, fat in enumerate(dividir(B.L, 3 if B.L[0]["id"] > 1200 else 2)):
        linhas_p = "".join(f'<tr><td><b>{l["id"]}</b> · {e(l["tit"])}</td><td></td><td></td><td></td><td></td></tr>' for l in fat)
        B.add(f"""{h2(B, t['progresso'])}{f'<p class="det2">{e(t["progresso_det"])}</p>' if j == 0 else ''}
          <table class="prog"><tr><th style="text-align:left">{e(t['licao'])}</th><th>{e(t['col_livro'])}</th><th>{e(t['col_caderno'])}</th><th>{e(t['col_app'])}</th><th>{e(t['col_data'])}</th></tr>{linhas_p}</table>""", t["progresso"], "prog")
    B.add(capa2(B, verso=True))
    sm = "".join(f'<tr><td class="n">{l["id"]}</td><td class="en">{e(l["tit"])}</td><td class="tr">{e(B.tema(l))}</td><td class="p">{t["pag"]} {inicio[l["id"]]}</td></tr>' for l in B.L)
    sm += "".join(f'<tr><td class="n">★</td><td class="en">{e(a)}</td><td class="tr">{e(b)}</td><td class="p">{t["pag"]} {pg}</td></tr>' for a, b, pg in extras_sum)
    for j, fat in enumerate(dividir(sm.split("</tr>")[:-1], ns)):
        B.pags[sum_i + j] = (f'{h2(B, t["sumario"])}<div class="caixa"><table class="sum">{"</tr>".join(fat)}</tr></table></div>', "", "sum")
    return B

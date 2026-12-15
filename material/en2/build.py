# Gera www/en2/indice.js (títulos + vocabulário de todas as lições) e www/en2/uNNN.js (lições completas por unidade)
import json, sys, os, glob, importlib.util
AQUI = os.path.dirname(os.path.abspath(__file__))
W = os.path.join(AQUI, '..', '..', 'www', 'en2') + os.sep
os.makedirs(W, exist_ok=True)
UNIDADES = {
 1: dict(pt="Olá! Primeiros contatos", es="¡Hola! Primeros contactos", en="Hello! First contacts"),
 2: dict(pt="Família", es="Familia", en="Family"),
 3: dict(pt="Números, dias e horas", es="Números, días y horas", en="Numbers, days and time"),
 4: dict(pt="Coisas ao meu redor", es="Cosas a mi alrededor", en="Things around me"),
 5: dict(pt="Minha casa", es="Mi casa", en="My home"),
 6: dict(pt="Rotina diária", es="Rutina diaria", en="Daily routine"),
 7: dict(pt="A rotina dos outros", es="La rutina de los demás", en="Other people's routines"),
 8: dict(pt="Tempo livre", es="Tiempo libre", en="Free time"),
 9: dict(pt="Comida e bebida", es="Comida y bebida", en="Food and drink"),
 10: dict(pt="Compras", es="Compras", en="Shopping"),
 11: dict(pt="Na cidade", es="En la ciudad", en="In town"),
 12: dict(pt="Habilidades", es="Habilidades", en="Abilities"),
 13: dict(pt="Agora mesmo", es="Ahora mismo", en="Right now"),
 14: dict(pt="Tempo, meses e datas", es="El tiempo, meses y fechas", en="Weather, months and dates"),
 15: dict(pt="Trabalho e estudo", es="Trabajo y estudio", en="Work and study"),
 16: dict(pt="Ontem: was e were", es="Ayer: was y were", en="Yesterday: was and were"),
 17: dict(pt="O passado (verbos regulares)", es="El pasado (verbos regulares)", en="The past (regular verbs)"),
 18: dict(pt="O passado (verbos irregulares)", es="El pasado (verbos irregulares)", en="The past (irregular verbs)"),
 19: dict(pt="Planos", es="Planes", en="Plans"),
 20: dict(pt="Revisão e prova do A1", es="Repaso y examen del A1", en="Review and A1 test"),
 # A2
 21: dict(pt="Experiências", es="Experiencias", en="Experiences"),
 22: dict(pt="Novidades: just, already, yet", es="Novedades: just, already, yet", en="What's new? just, already, yet"),
 23: dict(pt="Há quanto tempo? for e since", es="¿Desde cuándo? for y since", en="How long? for and since"),
 24: dict(pt="Comparar: o maior, o melhor", es="Comparar: el mayor, el mejor", en="Comparing: the biggest, the best"),
 25: dict(pt="O futuro com will", es="El futuro con will", en="The future with will"),
 26: dict(pt="Saúde e conselhos", es="Salud y consejos", en="Health and advice"),
 27: dict(pt="Histórias: o passado contínuo", es="Historias: el pasado continuo", en="Stories: the past continuous"),
 28: dict(pt="Quantidades: too, enough, a few", es="Cantidades: too, enough, a few", en="Quantities: too, enough, a few"),
 29: dict(pt="Regras: must e mustn't", es="Normas: must y mustn't", en="Rules: must and mustn't"),
 30: dict(pt="Descrever: who, which, that", es="Describir: who, which, that", en="Describing: who, which, that"),
 31: dict(pt="Sentimentos e opiniões", es="Sentimientos y opiniones", en="Feelings and opinions"),
 32: dict(pt="Se… (primeiro condicional)", es="Si… (primer condicional)", en="If… (first conditional)"),
 33: dict(pt="Gostar de fazer: -ing e to", es="Gustar de hacer: -ing y to", en="Verb patterns: -ing and to"),
 34: dict(pt="Antigamente: used to", es="Antes: used to", en="In the past: used to"),
 35: dict(pt="Tecnologia: a voz passiva", es="Tecnología: la voz pasiva", en="Technology: the passive"),
 36: dict(pt="Phrasal verbs do dia a dia", es="Phrasal verbs del día a día", en="Everyday phrasal verbs"),
 37: dict(pt="Notícias: passado ou present perfect", es="Noticias: pasado o present perfect", en="News: past simple or present perfect"),
 38: dict(pt="Meio ambiente: might e will", es="Medio ambiente: might y will", en="The environment: might and will"),
 39: dict(pt="No trabalho: e-mails e telefonemas", es="En el trabajo: correos y llamadas", en="At work: emails and phone calls"),
 40: dict(pt="Revisão e prova do A2", es="Repaso y examen del A2", en="Review and A2 test"),
}
lic = {}
for f in sorted(glob.glob(os.path.join(AQUI, 'u[0-9][0-9][0-9][ab].py'))):
    sp = importlib.util.spec_from_file_location(os.path.basename(f)[:-3], f); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    u = int(os.path.basename(f)[1:4])
    for l in m.L: l['u'] = u; lic[l['id']] = l
# extras escritos na própria lição (unidades 2 em diante): cena2 = lista de falas
for l in lic.values():
    if isinstance(l.get('cena2'), list):
        c2 = l.pop('cena2'); l['cena2'] = len(l['dlg']); l['dlg'] = l['dlg'] + c2
    l['ex'] = l['ex'] + l.pop('ex2', [])
# conteúdo extra (uNNNx.py): 2ª cena do diálogo, mais lacunas, frases de fala e exercícios de reescrever
for f in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'u[0-9][0-9][0-9]x.py'))):
    sp = importlib.util.spec_from_file_location(os.path.basename(f)[:-3], f); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    for i, x in m.X.items():
        l = lic[i]
        if x.get('cena2'): l['cena2'] = len(l['dlg']); l['dlg'] = l['dlg'] + x['cena2']; l['cenas'] = x.get('cenas')
        l['ex'] = l['ex'] + x.get('ex2', []); l['falar'] = x.get('falar', []); l['trans'] = x.get('trans', [])
ids = sorted(lic)
# reescritas: também valem o inglês americano e "have" no lugar de "have got" (5º campo; o app mostra a forma do curso como "também")
import re
US = [(r"\bcolour", "color"), (r"\bfavourite", "favorite"), (r"\bcentre\b", "center"), (r"\bgrey\b", "gray"), (r"\btheatre\b", "theater"),
      (r"\bneighbour", "neighbor"), (r"\borganis", "organiz"), (r"\b(kilo)?metres?\b", lambda m: m.group(0).replace("metre", "meter")),
      (r"\btravell(ing|ed|er)\b", r"travel\1"), (r"\bprogramme\b", "program"), (r"\b[Mm]um\b", lambda m: m.group(0)[0] + "om"),
      (r"\bfilms?\b", lambda m: "movie" + m.group(0)[4:]), (r"\bflats?\b", lambda m: "apartment" + m.group(0)[4:]),
      (r"\bon holiday\b", "on vacation"), (r"\b(summer|Christmas) holidays\b", r"\1 vacation"), (r"\bfootball\b", "soccer"),
      (r"\bmobile( phone)?\b", "cell phone"), (r"\bthe lift\b", "the elevator"), (r"\bthe underground\b", "the subway"),
      (r"\bautumn\b", "fall"), (r"\btrousers\b", "pants"), (r"\bjumpers?\b", lambda m: "sweater" + m.group(0)[6:]),
      (r"\bbiscuits\b", "cookies"), (r"\bsweets\b", "candy"), (r"\bat the weekend\b", "on the weekend"), (r"\bat weekends\b", "on weekends")]
HG = [(r"\b(I|you|we|they|You|We|They)'ve got\b", r"\1 have"), (r"\b(he|she|it|He|She|It)'s got\b", r"\1 has"),
      (r"\bhave got\b", "have"), (r"\bhas got\b", "has"), (r"\bhaven't got\b", "don't have"), (r"\bhasn't got\b", "doesn't have"),
      (r"\bHave (\w+) got\b", r"Do \1 have"), (r"\bHas (\w+) got\b", r"Does \1 have")]
def troca(x, regras):
    for r, n in regras: x = re.sub(r, n, x)
    return x
def variantes(resps):
    out = list(resps)
    for r in resps:
        for v in (troca(r, US), troca(r, HG), troca(troca(r, US), HG)):
            if v not in out: out.append(v)
    return out
for i in ids:
    for t in lic[i].get('trans', []):
        if t[0] in ('curta', 'completa'): continue
        extra = [v for v in variantes(t[2]) if v not in t[2]]
        if extra:
            while len(t) < 4: t.append('')
            t[4:] = [extra]   # 5º campo: respostas que também valem, mas não aparecem como "resposta correta"

# app em espanhol: versão em espanhol das dicas e frases em português dos exercícios (trad_es.py) → exEs / trEs
sys.path.insert(0, AQUI)
import trad_es
for i in ids:
    exEs, trEs = trad_es.lesson_es(lic[i], trad_es.ES, trad_es.FRASES)
    for e in exEs.values(): assert e[1] in e[2] and len(set(e[2])) == len(e[2]), (i, e)
    if exEs: lic[i]['exEs'] = exEs
    if trEs: lic[i]['trEs'] = trEs

CODS = {'neg', 'perg', 'curta', 'completa', 'sim', 'nao', 'sujeito', 'corrigir', 'plural', 'completar'}
for i in ids:
    for t in lic[i].get('trans', []): assert t[0] in CODS and isinstance(t[2], list) and t[2], (i, t)
    for f in lic[i].get('falar', []): assert len(f) == 3, (i, f)
for i in ids:
    l = lic[i]
    assert all(len(d) == 4 for d in l['dlg']) and len(l['dlg']) >= 8, i
    assert all(len(v) == 4 for v in l['voc']) and len(l['voc']) >= 15, i
    assert len(l['ex']) >= 12, i
    for e in l['ex']: assert '___' in e[0] and e[1] in e[2] and len(set(e[2])) == len(e[2]), (i, e)
    for q in l['leitura']['perguntas']: assert q[1] in q[2], (i, q)
    for k in ('pt', 'es', 'en'):
        g = l['gram'][k]
        for t in ('b', 'i'): assert g.count('<%s>' % t) == g.count('</%s>' % t), (i, k, t)
        assert l['escrita']['tarefa'][k]
j = lambda x: json.dumps(x, ensure_ascii=False, separators=(',', ':'))
NIVEIS = [dict(cod="A1", de=1, ate=200), dict(cod="A2", de=201, ate=400), dict(cod="B1", de=401, ate=800), dict(cod="B2", de=801, ate=1200), dict(cod="C1", de=1201, ate=1600), dict(cod="C2", de=1601, ate=2400)]
# completo = todas as lições do nível prontas; só então o app troca as lições antigas desse nível pelas novas
for n in NIVEIS: n['completo'] = all(i in lic for i in range(n['de'], n['ate'] + 1))
indice = dict(
  niveis=NIVEIS,
  unidades=[dict(u=u, n=u, tit=t) for u, t in sorted(UNIDADES.items()) if any(lic[i]['u'] == u for i in ids)],
  primeiraPaga=401,
  sub=dict(pt="Curso novo de inglês, do A1 ao C2. O A1 e o A2 são todos novos; os outros níveis estão sendo renovados.", es="Nuevo curso de inglés, del A1 al C2. El A1 y el A2 son todos nuevos; los demás niveles se están renovando.", fr="Nouveau cours d'anglais, du A1 au C2. Les niveaux A1 et A2 sont entièrement nouveaux ; les autres niveaux sont en cours de rénovation.", de="Neuer Englischkurs von A1 bis C2. A1 und A2 sind komplett neu; die anderen Stufen werden gerade erneuert."),
  licoes=[dict(id=i, u=lic[i]['u'], tit=lic[i]['tit'], pt=lic[i]['pt'], es=lic[i]['es'], en=lic[i]['en'], voc=lic[i]['voc']) for i in ids])
open(W + 'indice.js', 'w').write("// Evans Languages — inglês v2: índice (títulos e vocabulário). Gerado por build.py · Made by Evangelista PS\nwindow.EN2_INDICE = " + j(indice) + ";\n")
for u in sorted(set(lic[i]['u'] for i in ids)):
    full = [{k: lic[i][k] for k in ('id', 'dlg', 'gram', 'leitura', 'escrita', 'ex', 'cena2', 'cenas', 'falar', 'trans', 'exEs', 'trEs') if k in lic[i]} for i in ids if lic[i]['u'] == u]
    open(W + 'u%03d.js' % u, 'w').write("// Evans Languages — inglês v2: unidade %d. Gerado por build.py · Made by Evangelista PS\n(window.EN2_LICOES = window.EN2_LICOES || {})[%d] = %s;\n" % (u, u, j(full)))
print('ok', len(ids), 'lições;', sum(len(lic[i]['dlg']) for i in ids), 'falas;', sum(len(lic[i].get('falar', [])) for i in ids), 'frases de fala;', sum(len(lic[i].get('trans', [])) for i in ids), 'reescritas;', sum(len(lic[i]['voc']) for i in ids), 'palavras;', sum(len(lic[i]['ex']) for i in ids), 'exercícios;', sum(len(lic[i]['leitura']['texto'].split()) for i in ids), 'palavras de leitura')

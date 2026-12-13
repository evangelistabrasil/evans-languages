# Gera www/en2/indice.js (títulos + vocabulário de todas as lições) e www/en2/uNNN.js (lições completas por unidade)
import json, sys, os, glob, importlib.util
AQUI = os.path.dirname(os.path.abspath(__file__))
W = os.path.join(AQUI, '..', '..', 'www', 'en2') + os.sep
os.makedirs(W, exist_ok=True)
UNIDADES = {
 1: dict(pt="Olá! Primeiros contatos", es="¡Hola! Primeros contactos", en="Hello! First contacts"),
}
lic = {}
for f in sorted(glob.glob(os.path.join(AQUI, 'u[0-9][0-9][0-9][ab].py'))):
    sp = importlib.util.spec_from_file_location(os.path.basename(f)[:-3], f); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    u = int(os.path.basename(f)[1:4])
    for l in m.L: l['u'] = u; lic[l['id']] = l
# conteúdo extra (uNNNx.py): 2ª cena do diálogo, mais lacunas, frases de fala e exercícios de reescrever
for f in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'u[0-9][0-9][0-9]x.py'))):
    sp = importlib.util.spec_from_file_location(os.path.basename(f)[:-3], f); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    for i, x in m.X.items():
        l = lic[i]
        if x.get('cena2'): l['cena2'] = len(l['dlg']); l['dlg'] = l['dlg'] + x['cena2']; l['cenas'] = x.get('cenas')
        l['ex'] = l['ex'] + x.get('ex2', []); l['falar'] = x.get('falar', []); l['trans'] = x.get('trans', [])
ids = sorted(lic)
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
indice = dict(
  niveis=[dict(cod="A1", de=1, ate=200), dict(cod="A2", de=201, ate=400), dict(cod="B1", de=401, ate=800), dict(cod="B2", de=801, ate=1200), dict(cod="C1", de=1201, ate=1600), dict(cod="C2", de=1601, ate=2400)],
  unidades=[dict(u=u, n=u, tit=t) for u, t in sorted(UNIDADES.items()) if any(lic[i]['u'] == u for i in ids)],
  primeiraPaga=401,
  sub=dict(pt="Curso novo de inglês, do A1 ao C2 — em construção (versão de teste).", es="Nuevo curso de inglés, del A1 al C2 — en construcción (versión de prueba).", fr="Nouveau cours d'anglais, du A1 au C2 — en construction (version de test).", de="Neuer Englischkurs von A1 bis C2 — im Aufbau (Testversion)."),
  licoes=[dict(id=i, u=lic[i]['u'], tit=lic[i]['tit'], pt=lic[i]['pt'], es=lic[i]['es'], en=lic[i]['en'], voc=lic[i]['voc']) for i in ids])
open(W + 'indice.js', 'w').write("// Evans Languages — inglês v2: índice (títulos e vocabulário). Gerado por build.py · Made by Evangelista PS\nwindow.EN2_INDICE = " + j(indice) + ";\n")
for u in sorted(set(lic[i]['u'] for i in ids)):
    full = [{k: lic[i][k] for k in ('id', 'dlg', 'gram', 'leitura', 'escrita', 'ex', 'cena2', 'cenas', 'falar', 'trans') if k in lic[i]} for i in ids if lic[i]['u'] == u]
    open(W + 'u%03d.js' % u, 'w').write("// Evans Languages — inglês v2: unidade %d. Gerado por build.py · Made by Evangelista PS\n(window.EN2_LICOES = window.EN2_LICOES || {})[%d] = %s;\n" % (u, u, j(full)))
print('ok', len(ids), 'lições;', sum(len(lic[i]['dlg']) for i in ids), 'falas;', sum(len(lic[i].get('falar', [])) for i in ids), 'frases de fala;', sum(len(lic[i].get('trans', [])) for i in ids), 'reescritas;', sum(len(lic[i]['voc']) for i in ids), 'palavras;', sum(len(lic[i]['ex']) for i in ids), 'exercícios;', sum(len(lic[i]['leitura']['texto'].split()) for i in ids), 'palavras de leitura')

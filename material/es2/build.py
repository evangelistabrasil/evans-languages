# Evans Languages — espanhol v2: gera www/es2/indice.js (títulos + vocabulário de todas as lições) e www/es2/uNNN.js (lições completas por unidade)
# Fontes: material/es2/uNNN.py, cada uma com a lista L das 10 lições da unidade.
# Colunas: diálogo [pessoa, espanhol, pt, en, fr, de] · vocabulário [espanhol, pt, en, fr, de, definição em espanhol]
#          frases de fala [espanhol, pt, en, fr, de] · glossário da leitura [espanhol, pt, en, fr, de, definição]
# Explicações (gram, tarefa e dicas da escrita, títulos das cenas) em pt, en, fr e de. Temas da lição: pt, en, tfr (francês), de.
# Made by Evangelista PS
import json, os, glob, importlib.util
AQUI = os.path.dirname(os.path.abspath(__file__))
W = os.path.join(AQUI, '..', '..', 'www', 'es2') + os.sep
os.makedirs(W, exist_ok=True)
LGS = ('pt', 'en', 'fr', 'de')

def U(pt, es, en, fr, de): return dict(pt=pt, es=es, en=en, fr=fr, de=de)
UNIDADES = {
 # A1 (lições 1–200)
 1: U("Olá! Primeiros contatos", "¡Hola! Primeros contactos", "Hello! First contacts", "Bonjour ! Premiers contacts", "Hallo! Erste Kontakte"),
 2: U("Países, nacionalidades e línguas", "Países, nacionalidades y lenguas", "Countries, nationalities and languages", "Pays, nationalités et langues", "Länder, Nationalitäten und Sprachen"),
 3: U("Números, idade e dados pessoais", "Números, edad y datos personales", "Numbers, age and personal details", "Nombres, âge et coordonnées", "Zahlen, Alter und persönliche Daten"),
 4: U("A família", "La familia", "Family", "La famille", "Die Familie"),
 5: U("Minha casa e meu bairro", "Mi casa y mi barrio", "My home and my neighbourhood", "Ma maison et mon quartier", "Meine Wohnung und mein Viertel"),
 6: U("Objetos, cores e formas", "Objetos, colores y formas", "Objects, colours and shapes", "Objets, couleurs et formes", "Gegenstände, Farben und Formen"),
 7: U("Rotina diária", "La rutina diaria", "Daily routine", "La routine quotidienne", "Der Tagesablauf"),
 8: U("As horas e os dias da semana", "La hora y los días de la semana", "Time and days of the week", "L'heure et les jours de la semaine", "Uhrzeit und Wochentage"),
 9: U("Comer e beber", "Comer y beber", "Food and drink", "Manger et boire", "Essen und Trinken"),
 10: U("Gostos e tempo livre", "Gustos y tiempo libre", "Likes and free time", "Goûts et temps libre", "Vorlieben und Freizeit"),
 11: U("Compras e roupa", "De compras: la ropa", "Shopping and clothes", "Shopping et vêtements", "Einkaufen und Kleidung"),
 12: U("Na cidade", "En la ciudad", "In town", "En ville", "In der Stadt"),
 13: U("Transportes e viagens", "Transportes y viajes", "Transport and travel", "Transports et voyages", "Verkehr und Reisen"),
 14: U("Como é? Descrever pessoas", "¿Cómo es? Describir personas", "What are they like? Describing people", "Comment est-il ? Décrire des personnes", "Wie ist er/sie? Personen beschreiben"),
 15: U("O tempo, meses e estações", "El tiempo, los meses y las estaciones", "Weather, months and seasons", "La météo, les mois et les saisons", "Wetter, Monate und Jahreszeiten"),
 16: U("O corpo e a saúde", "El cuerpo y la salud", "The body and health", "Le corps et la santé", "Körper und Gesundheit"),
 17: U("Trabalho e estudos", "Trabajo y estudios", "Work and studies", "Travail et études", "Arbeit und Studium"),
 18: U("Agora mesmo: estar + gerúndio", "Ahora mismo: estar + gerundio", "Right now: estar + gerund", "En ce moment : estar + gérondif", "Gerade jetzt: estar + Gerundium"),
 19: U("Planos e convites", "Planes e invitaciones", "Plans and invitations", "Projets et invitations", "Pläne und Einladungen"),
 20: U("Revisão e prova do A1", "Repaso y examen del A1", "Review and A1 test", "Révision et examen A1", "Wiederholung und A1-Prüfung"),
}

lic = {}
for f in sorted(glob.glob(os.path.join(AQUI, 'u[0-9][0-9][0-9].py'))):
    sp = importlib.util.spec_from_file_location(os.path.basename(f)[:-3], f); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    u = int(os.path.basename(f)[1:4])
    for l in m.L:
        assert l['id'] not in lic, ('id repetido', l['id'])
        l['u'] = u; lic[l['id']] = l
# 2ª cena do diálogo e lacunas extras escritas na própria lição
for l in lic.values():
    if l.get('cena2'):
        c2 = l.pop('cena2'); l['cena2'] = len(l['dlg']); l['dlg'] = l['dlg'] + c2
    l['ex'] = l['ex'] + l.pop('ex2', [])
ids = sorted(lic)

# ---------- conferências (o build para se algo estiver incompleto) ----------
CODS = {'neg', 'perg', 'curta', 'completa', 'sim', 'nao', 'sujeito', 'corrigir', 'plural', 'completar'}
def tags_ok(h, i, k):
    for t in ('b', 'i'): assert h.count('<%s>' % t) == h.count('</%s>' % t), (i, k, t)
for i in ids:
    l = lic[i]
    for k in ('tit', 'pt', 'en', 'tfr', 'de'): assert l.get(k), (i, 'tema', k)
    assert all(len(d) == 6 and all(d) for d in l['dlg']) and len(l['dlg']) >= 8, (i, 'dlg')
    assert all(len(v) == 6 and all(v) for v in l['voc']) and len(l['voc']) >= 15, (i, 'voc')
    assert len(l['ex']) >= 12, (i, 'ex')
    for e in l['ex']: assert '___' in e[0] and e[1] in e[2] and len(set(e[2])) == len(e[2]), (i, e)
    for k in LGS: assert l['gram'].get(k), (i, 'gram', k); tags_ok(l['gram'][k], i, k)
    R = l['leitura']
    assert R['tit'] and R['texto'] and len(R['perguntas']) >= 4, (i, 'leitura')
    for q in R['perguntas']: assert q[1] in q[2] and len(set(q[2])) == len(q[2]), (i, q)
    for g in R.get('glossario', []): assert len(g) == 6 and all(g), (i, 'glossario', g)
    E = l['escrita']
    for k in LGS: assert E['tarefa'].get(k) and E['dicas'].get(k), (i, 'escrita', k)
    assert E['modelo'] and E['min'] > 0, (i, 'escrita')
    if 'cenas' in l: assert len(l['cenas']) == 2 and all(c.get(k) for c in l['cenas'] for k in LGS), (i, 'cenas')
    for f in l.get('falar', []): assert len(f) == 5 and all(f), (i, 'falar', f)
    assert len(l.get('falar', [])) >= 6, (i, 'falar')
    for t in l.get('trans', []): assert t[0] in CODS and isinstance(t[2], list) and t[2], (i, t)

j = lambda x: json.dumps(x, ensure_ascii=False, separators=(',', ':'))
NIVEIS = [dict(cod="A1", de=1, ate=200), dict(cod="A2", de=201, ate=400), dict(cod="B1", de=401, ate=800), dict(cod="B2", de=801, ate=1200), dict(cod="C1", de=1201, ate=1600), dict(cod="C2", de=1601, ate=2400)]
# completo = todas as lições do nível prontas; só então o app troca as lições antigas desse nível pelas novas (?es2teste=1 mostra antes)
for n in NIVEIS: n['completo'] = all(i in lic for i in range(n['de'], n['ate'] + 1))
# trilha extra DELE & SIELE: entra quando as 100 lições estiverem prontas
EXTRAS = [dict(cod="EX", de=2401, ate=2500)]
for n in EXTRAS: n['completo'] = all(i in lic for i in range(n['de'], n['ate'] + 1))
indice = dict(
  niveis=NIVEIS, extras=EXTRAS,
  unidades=[dict(u=u, n=u, tit=t) for u, t in sorted(UNIDADES.items()) if any(lic[i]['u'] == u for i in ids)],
  primeiraPaga=401,
  sub=dict(pt="Curso novo de espanhol, do A1 ao C2: 2.400 lições, mais 100 lições de preparação para o DELE e o SIELE.",
           es="Nuevo curso de español, del A1 al C2: 2.400 lecciones, más 100 lecciones de preparación para el DELE y el SIELE.",
           en="New Spanish course, from A1 to C2: 2,400 lessons, plus 100 lessons of preparation for the DELE and the SIELE.",
           fr="Nouveau cours d'espagnol, du A1 au C2 : 2 400 leçons, plus 100 leçons de préparation au DELE et au SIELE.",
           de="Neuer Spanischkurs von A1 bis C2: 2.400 Lektionen, dazu 100 Lektionen Vorbereitung auf DELE und SIELE."),
  licoes=[dict(id=i, u=lic[i]['u'], tit=lic[i]['tit'], pt=lic[i]['pt'], en=lic[i]['en'], tfr=lic[i]['tfr'], de=lic[i]['de'], voc=lic[i]['voc']) for i in ids])
open(W + 'indice.js', 'w').write("// Evans Languages — espanhol v2: índice (títulos e vocabulário). Gerado por build.py · Made by Evangelista PS\nwindow.ES2_INDICE = " + j(indice) + ";\n")
for u in sorted(set(lic[i]['u'] for i in ids)):
    full = [{k: lic[i][k] for k in ('id', 'dlg', 'gram', 'leitura', 'escrita', 'ex', 'cena2', 'cenas', 'falar', 'trans') if k in lic[i]} for i in ids if lic[i]['u'] == u]
    open(W + 'u%03d.js' % u, 'w').write("// Evans Languages — espanhol v2: unidade %d. Gerado por build.py · Made by Evangelista PS\n(window.ES2_LICOES = window.ES2_LICOES || {})[%d] = %s;\n" % (u, u, j(full)))
print('ok', len(ids), 'lições;', sum(len(lic[i]['dlg']) for i in ids), 'falas;', sum(len(lic[i].get('falar', [])) for i in ids), 'frases de fala;',
      sum(len(lic[i].get('trans', [])) for i in ids), 'reescritas;', sum(len(lic[i]['voc']) for i in ids), 'palavras;', sum(len(lic[i]['ex']) for i in ids), 'exercícios;',
      sum(len(lic[i]['leitura']['texto'].split()) for i in ids), 'palavras de leitura')

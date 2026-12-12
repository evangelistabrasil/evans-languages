# Evans Languages — conteúdo de apoio do material impresso, tirado das próprias lições do app.
# Made by Evangelista PS
import re, html, random

# verbos irregulares do inglês: base, passado, particípio, português, espanhol
VERBOS_EN = [
    ("be", "was / were", "been", "ser, estar", "ser, estar"), ("become", "became", "become", "tornar-se", "convertirse"),
    ("begin", "began", "begun", "começar", "empezar"), ("break", "broke", "broken", "quebrar", "romper"),
    ("bring", "brought", "brought", "trazer", "traer"), ("build", "built", "built", "construir", "construir"),
    ("buy", "bought", "bought", "comprar", "comprar"), ("catch", "caught", "caught", "pegar, apanhar", "atrapar"),
    ("choose", "chose", "chosen", "escolher", "elegir"), ("come", "came", "come", "vir", "venir"),
    ("cost", "cost", "cost", "custar", "costar"), ("cut", "cut", "cut", "cortar", "cortar"),
    ("do", "did", "done", "fazer", "hacer"), ("draw", "drew", "drawn", "desenhar", "dibujar"),
    ("drink", "drank", "drunk", "beber", "beber"), ("drive", "drove", "driven", "dirigir", "conducir"),
    ("eat", "ate", "eaten", "comer", "comer"), ("fall", "fell", "fallen", "cair", "caer"),
    ("feel", "felt", "felt", "sentir", "sentir"), ("find", "found", "found", "encontrar", "encontrar"),
    ("fly", "flew", "flown", "voar", "volar"), ("forget", "forgot", "forgotten", "esquecer", "olvidar"),
    ("get", "got", "got / gotten", "conseguir, receber", "conseguir, recibir"), ("give", "gave", "given", "dar", "dar"),
    ("go", "went", "gone", "ir", "ir"), ("grow", "grew", "grown", "crescer", "crecer"),
    ("have", "had", "had", "ter", "tener"), ("hear", "heard", "heard", "ouvir", "oír"),
    ("keep", "kept", "kept", "manter, guardar", "mantener, guardar"), ("know", "knew", "known", "saber, conhecer", "saber, conocer"),
    ("leave", "left", "left", "sair, deixar", "salir, dejar"), ("lend", "lent", "lent", "emprestar", "prestar"),
    ("let", "let", "let", "deixar, permitir", "dejar, permitir"), ("lose", "lost", "lost", "perder", "perder"),
    ("make", "made", "made", "fazer, fabricar", "hacer, fabricar"), ("mean", "meant", "meant", "significar", "significar"),
    ("meet", "met", "met", "encontrar, conhecer", "quedar, conocer"), ("pay", "paid", "paid", "pagar", "pagar"),
    ("put", "put", "put", "colocar", "poner"), ("read", "read", "read", "ler", "leer"),
    ("ride", "rode", "ridden", "andar (de bicicleta, a cavalo)", "montar (en bici, a caballo)"), ("ring", "rang", "rung", "tocar (telefone)", "sonar (teléfono)"),
    ("run", "ran", "run", "correr", "correr"), ("say", "said", "said", "dizer", "decir"),
    ("see", "saw", "seen", "ver", "ver"), ("sell", "sold", "sold", "vender", "vender"),
    ("send", "sent", "sent", "enviar", "enviar"), ("sing", "sang", "sung", "cantar", "cantar"),
    ("sit", "sat", "sat", "sentar-se", "sentarse"), ("sleep", "slept", "slept", "dormir", "dormir"),
    ("speak", "spoke", "spoken", "falar", "hablar"), ("spend", "spent", "spent", "gastar, passar (tempo)", "gastar, pasar (tiempo)"),
    ("stand", "stood", "stood", "ficar de pé", "estar de pie"), ("swim", "swam", "swum", "nadar", "nadar"),
    ("take", "took", "taken", "pegar, levar", "tomar, llevar"), ("teach", "taught", "taught", "ensinar", "enseñar"),
    ("tell", "told", "told", "contar, dizer", "contar, decir"), ("think", "thought", "thought", "pensar", "pensar"),
    ("throw", "threw", "thrown", "jogar, atirar", "lanzar"), ("understand", "understood", "understood", "entender", "entender"),
    ("wake", "woke", "woken", "acordar", "despertar"), ("wear", "wore", "worn", "vestir, usar", "llevar puesto"),
    ("win", "won", "won", "ganhar, vencer", "ganar"), ("write", "wrote", "written", "escrever", "escribir"),
]

PALAVRAS_FRACAS = {"the", "a", "an", "to", "of", "and", "or", "is", "are", "am", "it", "in", "on", "at", "i", "you", "be"}


def texto(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s or "")).strip()


def topicos_gram(g, n=2):
    """Os primeiros títulos em negrito da explicação de gramática (para os objetivos e a revisão)."""
    tit = []
    for m in re.finditer(r"<b>(.*?)</b>", g or ""):
        x = texto(m.group(1)).rstrip(":").strip()
        if len(x) < 4 or len(x) > 70: continue
        if re.match(r"^(dica|cultura|tip|culture|consejo|ojo|atenção|atención|nota|cuidado|exemplo|ejemplo)\b", x, re.I): continue
        if x not in tit: tit.append(x)
        if len(tit) >= n: break
    return tit


def curiosidade(g):
    """Trecho 'Cultura:' ou 'Dica:' da explicação, para o box 'Você sabia?'."""
    m = re.search(r"<b>\s*(Cultura|Dica|Culture|Consejo|Curiosidade|Curiosidad)\s*:?\s*</b>(.*?)(?:<br><br>|<hr[^>]*>|$)", g or "", re.S | re.I)
    return texto(m.group(2)).lstrip(":").strip() if m else ""


def palavra_limpa(v):
    """'good morning' de 'good morning (formal)'; ignora expressões com barra."""
    p = re.sub(r"\(.*?\)", "", v).split("/")[0].strip()
    return p


def lacunas_dialogo(l, r, n=6):
    """Falas do diálogo com uma palavra do vocabulário trocada por lacuna. Devolve [(personagem, frase_com_lacuna, palavra)]."""
    vocs = sorted({palavra_limpa(v[0]) for v in l["voc"]}, key=len, reverse=True)
    vocs = [v for v in vocs if len(v) >= 3 and v.lower() not in PALAVRAS_FRACAS]
    out, usadas = [], set()
    for d in l["dlg"]:
        for v in vocs:
            if v.lower() in usadas: continue
            m = re.search(r"(?<![\w'])" + re.escape(v) + r"(?![\w'])", d[1], re.I)
            if m:
                frase = d[1][:m.start()] + "____" + d[1][m.end():]
                out.append((d[0], frase, d[1][m.start():m.end()])); usadas.add(v.lower()); break
        if len(out) >= n: break
    return out


def embaralhar(l, r, n=4, minp=4, maxp=10):
    """Frases curtas do diálogo com as palavras fora de ordem. Devolve [(palavras_embaralhadas, frase_certa)]."""
    out = []
    for d in l["dlg"]:
        f = d[1].strip()
        if "…" in f or '"' in f: continue
        ws = f.split()
        if not (minp <= len(ws) <= maxp): continue
        ws = [w.strip() for w in ws]
        alvo = ws[:]
        for _ in range(10):
            r.shuffle(ws)
            if ws != alvo: break
        out.append((" / ".join(w.rstrip(".,!?") if i != len(ws) else w for i, w in enumerate(ws)), f))
        if len(out) >= n: break
    return out


def perguntas(l, n=4):
    """Perguntas do diálogo (para o aluno responder sobre si mesmo)."""
    q = []
    for d in l["dlg"]:
        for parte in re.split(r"(?<=[.!?])\s+", d[1]):
            parte = parte.strip()
            parte = re.sub(r"^(\w+[,!]\s+)+", "", parte) if parte.endswith("?") else parte   # tira o "Hi, Emma!" do começo
            parte = re.sub(r",\s*(Mr\.|Mrs\.|Ms\.)?\s*[A-Z][a-z]+\?$", "?", parte)   # tira o nome do fim
            parte = parte[:1].upper() + parte[1:]
            if parte.endswith("?") and 3 <= len(parte.split()) <= 12 and parte not in q:
                q.append(parte)
    return q[:n]

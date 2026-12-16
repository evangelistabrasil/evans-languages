#!/usr/bin/env python3
# Evans Languages — amostras de voz (Google Cloud Text-to-Speech)
# Gera uma frase curta com cada voz disponível e monta uma página para ouvir e escolher.
#   Diálogos: vozes Chirp 3 HD (as mais naturais), em inglês, francês, espanhol, alemão e português.
#   Narrador (explicações e vocabulário): vozes WaveNet em português e espanhol.
# Uso:
#   python3 ferramentas/vozes/amostras_vozes.py            -> gera as amostras em ~/evans-amostras
#   python3 ferramentas/vozes/amostras_vozes.py --simular  -> só testa, sem chamar o Google
# A chave da API fica em ~/.evans-tts-chave (uma linha), fora do repositório.
# Gasta cerca de 15 mil caracteres, dentro da cota grátis do Google.
# Made by Evangelista PS
import base64, json, os, sys, urllib.error, urllib.request, html
from pathlib import Path

SAIDA = Path.home() / "evans-amostras"
CHAVE_ARQ = Path.home() / ".evans-tts-chave"
API = "https://texttospeech.googleapis.com/v1"

# idioma do curso -> código de voz e frase de teste (frases próprias do Evans)
DIALOGO = {
    "en": ("en-US", "Hi! I'm Anna. Nice to meet you. Would you like a coffee?"),
    "fr": ("fr-FR", "Bonjour ! Je m'appelle Élise. Vous voulez un café ?"),
    "es": ("es-ES", "¡Hola! Me llamo Lucía. ¿Quieres tomar un café?"),
    "de": ("de-DE", "Hallo! Ich heiße Lena. Möchtest du einen Kaffee?"),
    "pt": ("pt-BR", "Oi! Eu sou a Bia. Prazer em te conhecer. Quer um café?"),
}
NARRADOR = {
    "pt": ("pt-BR", "Nesta lição você aprende a se apresentar e a cumprimentar as pessoas de manhã, à tarde e à noite."),
    "es": ("es-ES", "En esta lección aprendes a presentarte y a saludar a las personas por la mañana, por la tarde y por la noche."),
}
GENERO = {"FEMALE": "Mulher", "MALE": "Homem", "NEUTRAL": "Neutra"}


def chave():
    k = os.environ.get("EVANS_TTS_CHAVE") or (CHAVE_ARQ.read_text().strip() if CHAVE_ARQ.exists() else "")
    if not k:
        sys.exit(f"Falta a chave da API. Salve-a em {CHAVE_ARQ} (uma linha só).")
    return k


def pedir(caminho, k, corpo=None):
    url = f"{API}/{caminho}{'&' if '?' in caminho else '?'}key={k}"
    dados = json.dumps(corpo).encode() if corpo is not None else None
    req = urllib.request.Request(url, data=dados, headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        msg = e.read().decode(errors="replace")
        sys.exit(f"Erro do Google ({e.code}): {msg[:400]}")


def vozes_falsas():
    v = []
    for cod, _ in list(DIALOGO.values()):
        v += [{"name": f"{cod}-Chirp3-HD-Aoede", "languageCodes": [cod], "ssmlGender": "FEMALE"},
              {"name": f"{cod}-Chirp3-HD-Charon", "languageCodes": [cod], "ssmlGender": "MALE"}]
    for cod, _ in NARRADOR.values():
        v += [{"name": f"{cod}-Wavenet-A", "languageCodes": [cod], "ssmlGender": "FEMALE"},
              {"name": f"{cod}-Wavenet-B", "languageCodes": [cod], "ssmlGender": "MALE"}]
    return v


def main():
    simular = "--simular" in sys.argv
    k = "" if simular else chave()
    todas = vozes_falsas() if simular else pedir("voices", k).get("voices", [])
    grupos = []  # (titulo, codigo, frase, [vozes])
    for idi, (cod, frase) in DIALOGO.items():
        vs = [v for v in todas if cod in v["languageCodes"] and "Chirp3-HD" in v["name"]]
        grupos.append((f"Diálogos — {idi.upper()} ({cod})", cod, frase, vs))
    for idi, (cod, frase) in NARRADOR.items():
        vs = [v for v in todas if cod in v["languageCodes"] and "Wavenet" in v["name"]]
        grupos.append((f"Narrador — {idi.upper()} ({cod})", cod, frase, vs))

    SAIDA.mkdir(exist_ok=True)
    total = 0
    partes = []
    for titulo, cod, frase, vs in grupos:
        vs.sort(key=lambda v: (v.get("ssmlGender", ""), v["name"]))
        linhas = []
        for v in vs:
            arq = SAIDA / f"{v['name']}.mp3"
            if not simular and not arq.exists():
                r = pedir("text:synthesize", k, {
                    "input": {"text": frase},
                    "voice": {"languageCode": cod, "name": v["name"]},
                    "audioConfig": {"audioEncoding": "MP3"},
                })
                arq.write_bytes(base64.b64decode(r["audioContent"]))
                total += len(frase)
                print(f"  ✓ {v['name']}")
            g = GENERO.get(v.get("ssmlGender", ""), "?")
            linhas.append(f"<tr><td>{g}</td><td><code>{html.escape(v['name'])}</code></td>"
                          f"<td><audio controls preload=none src='{html.escape(arq.name)}'></audio></td></tr>")
        if not vs:
            linhas.append("<tr><td colspan=3>Nenhuma voz deste tipo para este idioma.</td></tr>")
        partes.append(f"<h2>{html.escape(titulo)}</h2><p class=f>{html.escape(frase)}</p>"
                      f"<table><tr><th>Voz</th><th>Nome</th><th>Ouvir</th></tr>{''.join(linhas)}</table>")

    pagina = ("<!doctype html><meta charset=utf-8><title>Evans Languages — amostras de voz</title>"
              "<style>body{font-family:sans-serif;max-width:900px;margin:24px auto;padding:0 12px}"
              "table{border-collapse:collapse;width:100%}td,th{border-bottom:1px solid #ddd;padding:6px;text-align:left}"
              "audio{height:32px}.f{color:#555;font-style:italic}</style>"
              "<h1>Evans Languages — amostras de voz</h1>"
              "<p>Ouça e anote o <b>nome</b> das vozes de que mais gostar: para cada idioma, 2 ou 3 de mulher e "
              "2 ou 3 de homem nos diálogos, e 1 de narrador em português e 1 em espanhol.</p>" + "".join(partes))
    (SAIDA / "index.html").write_text(pagina, encoding="utf-8")
    print(f"\nPronto: {SAIDA / 'index.html'}")
    print(f"Caracteres usados agora: {total}" + (" (simulação, nada foi gasto)" if simular else ""))


if __name__ == "__main__":
    main()

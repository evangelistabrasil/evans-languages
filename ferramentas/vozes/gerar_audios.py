#!/usr/bin/env python3
# Evans Languages — gera os áudios das lições com vozes do Google (Text-to-Speech).
#
#   Diálogos ....... voz Chirp 3 HD de mulher ou de homem, conforme o personagem
#                    (ferramentas/vozes/personagens.json); personagens diferentes na
#                    mesma lição nunca repetem a voz.
#   Vocabulário .... voz WaveNet feminina do idioma estudado.
#   Explicações .... narradora WaveNet em português ou espanhol; os exemplos em itálico
#                    são lidos com a voz WaveNet feminina do idioma estudado.
#   O gênero vem de personagens.json (conferido pelas falas com conferir_generos.py),
#   inclusive lição por lição quando o mesmo nome é de outra pessoa.
#
# Cada áudio é salvo em ~/evans-audio/<curso>/<código>.mp3, onde o código vem do texto.
# Se um texto ou a voz dele mudar, só aquele áudio é gerado de novo; o resto é pulado.
#
# Cota grátis do Google (por mês): Chirp 3 HD 1 milhão de caracteres, WaveNet 4 milhões.
# O gerador para sozinho antes de passar dela (guarda o gasto em ~/evans-audio/uso.json).
# Para continuar no mês seguinte, é só rodar de novo. Com --pagar ele passa da cota.
#
# Uso:
#   python3 ferramentas/vozes/gerar_audios.py --simular          conta o que seria gasto, sem chamar o Google
#   python3 ferramentas/vozes/gerar_audios.py --licao fr:1 --licao en:1   gera só essas lições e monta a prévia
#   python3 ferramentas/vozes/gerar_audios.py                   gera tudo (até a cota grátis do mês)
#   python3 ferramentas/vozes/gerar_audios.py --curso de        só um curso
# Made by Evangelista PS
import argparse, base64, datetime, fcntl, hashlib, html, json, os, random, re, subprocess, sys, threading, time
import urllib.error, urllib.request
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
from pathlib import Path

AQUI = Path(__file__).resolve().parent
SAIDA = Path.home() / "evans-audio"
CHAVE_ARQ = Path.home() / ".evans-tts-chave"
API = "https://texttospeech.googleapis.com/v1"

IDIOMA = {"en": "en-US", "fr": "fr-FR", "es": "es-ES", "de": "de-DE", "pt": "pt-BR"}
NARRADOR = {"pt": "pt-BR", "es": "es-ES"}
PREF_CHIRP = {
    "FEMALE": ["Aoede", "Kore", "Leda", "Zephyr", "Callirrhoe", "Autonoe", "Despina", "Erinome"],
    "MALE": ["Puck", "Charon", "Fenrir", "Orus", "Iapetus", "Enceladus", "Umbriel", "Algieba"],
}
POR_GENERO = 4                       # vozes diferentes de cada gênero por idioma nos diálogos
LIMITE = {"chirp": 950_000, "wavenet": 3_900_000}   # um pouco abaixo da cota grátis
PRECO = {"chirp": 30.0, "wavenet": 4.0}             # US$ por milhão de caracteres depois da cota
COTA = {"chirp": 1_000_000, "wavenet": 4_000_000}


# ---------- texto ----------
def limpar_fala(s):
    """Igual ao limparFala do app: tira parênteses, troca ' / ' por vírgula e ___ por reticências."""
    s = re.sub(r"\([^)]*\)", "", s)
    s = re.sub(r"\s*/\s*", ", ", s)
    return s.replace("___", "…").strip()


def codigo(curso, papel, texto):
    """Código do arquivo: o app calcula o mesmo código para achar o áudio."""
    return hashlib.sha1(f"{curso}|{papel}|{texto}".encode("utf-8")).hexdigest()[:24]


class Partes(HTMLParser):
    """Separa a explicação em trechos da narradora e trechos em itálico (idioma estudado)."""
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.it = 0
        self.partes = []  # [tipo, texto]

    def handle_starttag(self, tag, attrs):
        if tag in ("i", "em"):
            self.it += 1
        elif tag in ("br", "hr", "p", "li", "div"):
            self.add("narr", "\n")

    def handle_endtag(self, tag):
        if tag in ("i", "em"):
            self.it = max(0, self.it - 1)
        elif tag in ("p", "li", "div"):
            self.add("narr", "\n")

    def handle_data(self, d):
        self.add("alvo" if self.it else "narr", d)

    def add(self, tipo, txt):
        if self.partes and self.partes[-1][0] == tipo:
            self.partes[-1][1] += txt
        else:
            self.partes.append([tipo, txt])


def trechos_explicacao(htm):
    p = Partes()
    p.feed(htm)
    saida = []
    for tipo, txt in p.partes:
        txt = txt.replace("•", " ").replace("→", ", ").replace("·", ", ").replace("=", " = ")
        linhas = [re.sub(r"\s+", " ", l).strip() for l in txt.split("\n")]
        linhas = [l for l in linhas if re.search(r"\w", l)]
        if not linhas:
            continue
        # cada quebra de linha vira uma pausa (ponto final se a linha não termina com pontuação)
        txt = " ".join(l if re.search(r"[.!?:;…]$", l) else l + "." for l in linhas[:-1]) + (" " if len(linhas) > 1 else "") + linhas[-1]
        txt = re.sub(r"\(\s*\)", "", txt)
        txt = re.sub(r"\s+([,.;:!?])", r"\1", txt).strip(" ,")
        if re.search(r"\w", txt):
            saida.append((tipo, txt))
    return saida


# ---------- Google ----------
def chave_api():
    k = os.environ.get("EVANS_TTS_CHAVE") or (CHAVE_ARQ.read_text().strip() if CHAVE_ARQ.exists() else "")
    k = "".join(k.split())
    if not k:
        sys.exit(f"Falta a chave da API em {CHAVE_ARQ}.")
    return k


def pedir(caminho, k, corpo=None):
    url = f"{API}/{caminho}?key={k}"
    dados = json.dumps(corpo).encode() if corpo is not None else None
    for tentativa in range(9):
        req = urllib.request.Request(url, data=dados, headers={"Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=90) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            msg = e.read().decode(errors="replace")
            if e.code in (429, 500, 503) and tentativa < 8:
                # 429 = pedidos demais por minuto: espera cada vez mais (até 1 min) e tenta de novo
                time.sleep(min(60, 2 ** tentativa) + random.random() * 2)
                continue
            raise RuntimeError(f"Erro do Google ({e.code}): {msg[:300]}")
        except (urllib.error.URLError, TimeoutError) as e:
            if tentativa < 8:
                time.sleep(2 ** tentativa + 1)
                continue
            raise RuntimeError(f"Sem conexão com o Google: {e}")


def vozes_falsas():
    v = []
    for cod in set(IDIOMA.values()):
        for g, nomes in PREF_CHIRP.items():
            v += [{"name": f"{cod}-Chirp3-HD-{n}", "languageCodes": [cod], "ssmlGender": g} for n in nomes]
        v += [{"name": f"{cod}-Wavenet-A", "languageCodes": [cod], "ssmlGender": "FEMALE"},
              {"name": f"{cod}-Wavenet-B", "languageCodes": [cod], "ssmlGender": "MALE"}]
    return v


def escolher_vozes(todas):
    """Monta, para cada idioma, as vozes dos diálogos (por gênero), do vocabulário e da narradora."""
    esc = {"dialogo": {}, "alvo": {}, "narradora": {}}
    for idi, cod in IDIOMA.items():
        chirp = [v for v in todas if cod in v["languageCodes"] and "Chirp3-HD" in v["name"]]
        esc["dialogo"][idi] = {}
        for g in ("FEMALE", "MALE"):
            doG = [v["name"] for v in chirp if v.get("ssmlGender") == g]
            pref = [n for p in PREF_CHIRP[g] for n in doG if n.endswith("-" + p)]
            resto = sorted(n for n in doG if n not in pref)
            lista = (pref + resto)[:POR_GENERO]
            if not lista:
                sys.exit(f"Nenhuma voz Chirp 3 HD de {g} para {cod}.")
            esc["dialogo"][idi][g] = lista
        wn = sorted((v for v in todas if cod in v["languageCodes"] and "Wavenet" in v["name"]), key=lambda v: v["name"])
        # vocabulário e exemplos das explicações: voz feminina do idioma estudado,
        # para soar como a mesma professora (a narradora) lendo no outro idioma
        mulher = [v["name"] for v in wn if v.get("ssmlGender") == "FEMALE"]
        esc["alvo"][idi] = (mulher or [v["name"] for v in wn])[0]
    for idi, cod in NARRADOR.items():
        wn = sorted((v for v in todas if cod in v["languageCodes"] and "Wavenet" in v["name"]), key=lambda v: v["name"])
        mulher = [v["name"] for v in wn if v.get("ssmlGender") == "FEMALE"]
        esc["narradora"][idi] = (mulher or [v["name"] for v in wn])[0]
    return esc


def tipo_voz(nome):
    return "chirp" if "Chirp3-HD" in nome else "wavenet"


def cod_da_voz(nome):
    return "-".join(nome.split("-")[:2])


# ---------- personagens ----------
def carregar_generos():
    g = {}
    for o in json.loads((AQUI / "personagens.json").read_text(encoding="utf-8")):
        g[(o["curso"], o["personagem"])] = (o["genero"], o.get("licoes", {}))
    return g


def vozes_da_licao(curso, licao, generos, esc):
    """Voz de cada personagem: sempre a mesma para o mesmo nome, sem repetir na mesma lição."""
    usadas, mapa = set(), {}  # a voz é por pessoa: o mesmo nome com outro gênero vira outra pessoa
    for nome, _ in licao["dlg"]:
        if nome in mapa:
            continue
        geral, por_licao = generos.get((curso, nome), ("F", {}))
        gen = por_licao.get(licao["id"], geral)
        if gen == "N":
            mapa[nome] = esc["alvo"][curso]
            continue
        lista = esc["dialogo"][curso]["FEMALE" if gen == "F" else "MALE"]
        ini = int(hashlib.md5(f"{curso}|{nome}|{gen}".encode()).hexdigest(), 16) % len(lista)
        voz = next((lista[(ini + j) % len(lista)] for j in range(len(lista)) if lista[(ini + j) % len(lista)] not in usadas), lista[ini])
        usadas.add(voz)
        mapa[nome] = voz
    return mapa


# ---------- trabalhos ----------
def montar_trabalhos(dados, cursos, licoes_sel, generos, esc):
    trab = []  # dict(arquivo, partes=[(voz, texto)], fase, rotulo)
    for curso in cursos:
        for l in dados[curso]:
            if licoes_sel and (curso, l["id"]) not in licoes_sel:
                continue
            mapa = vozes_da_licao(curso, l, generos, esc)
            for nome, fala in l["dlg"]:
                t = limpar_fala(fala)
                if t:
                    trab.append(dict(curso=curso, licao=l["id"], fase=1, rotulo=f"{nome}",
                                     arquivo=SAIDA / curso / f"{codigo(curso, nome, fala)}.mp3", partes=[(mapa[nome], t)], texto=fala))
            for v in l["voc"]:
                t = limpar_fala(v)
                if t:
                    trab.append(dict(curso=curso, licao=l["id"], fase=2, rotulo="vocabulário",
                                     arquivo=SAIDA / curso / f"{codigo(curso, 'voc', v)}.mp3", partes=[(esc["alvo"][curso], t)], texto=v))
            for lg, htm in l["gram"].items():
                partes = [(esc["narradora"][lg] if tp == "narr" else esc["alvo"][curso], tx) for tp, tx in trechos_explicacao(htm)]
                if partes:
                    trab.append(dict(curso=curso, licao=l["id"], fase=3, rotulo=f"explicação ({lg})",
                                     arquivo=SAIDA / curso / f"{codigo(curso, 'expl-' + lg, htm)}.mp3", partes=partes, texto=""))
    # o mesmo arquivo pode aparecer em várias lições (fala repetida): gera uma vez só
    vistos, unicos = set(), []
    for t in sorted(trab, key=lambda x: x["fase"]):
        if t["arquivo"] not in vistos:
            vistos.add(t["arquivo"])
            unicos.append(t)
    return unicos


class Uso:
    def __init__(self, pagar):
        self.arq = SAIDA / "uso.json"
        self.mes = datetime.date.today().strftime("%Y-%m")
        self.dados = json.loads(self.arq.read_text()) if self.arq.exists() else {}
        self.atual = self.dados.setdefault(self.mes, {"chirp": 0, "wavenet": 0})
        self.pagar = pagar
        self.trava = threading.Lock()

    def reservar(self, por_tipo):
        with self.trava:
            if not self.pagar and any(self.atual[t] + n > LIMITE[t] for t, n in por_tipo.items()):
                return False
            for t, n in por_tipo.items():
                self.atual[t] += n
            return True

    def devolver(self, por_tipo):
        with self.trava:
            for t, n in por_tipo.items():
                self.atual[t] -= n

    def salvar(self):
        with self.trava:
            SAIDA.mkdir(exist_ok=True)
            self.arq.write_text(json.dumps(self.dados, indent=1))


def caracteres(t):
    por = {}
    for voz, tx in t["partes"]:
        por[tipo_voz(voz)] = por.get(tipo_voz(voz), 0) + len(tx)
    return por


def gerar(t, k, uso):
    por = caracteres(t)
    if not uso.reservar(por):
        return "cota"
    try:
        audio = b""
        for voz, tx in t["partes"]:
            r = pedir("text:synthesize", k, {
                "input": {"text": tx},
                "voice": {"languageCode": cod_da_voz(voz), "name": voz},
                "audioConfig": {"audioEncoding": "MP3", "sampleRateHertz": 24000},
            })
            audio += base64.b64decode(r["audioContent"])
        t["arquivo"].parent.mkdir(parents=True, exist_ok=True)
        tmp = t["arquivo"].with_suffix(".tmp")
        tmp.write_bytes(audio)
        tmp.replace(t["arquivo"])
        return "ok"
    except Exception as e:
        uso.devolver(por)
        return f"erro: {e}"


class Assinaturas:
    """Guarda qual voz gerou cada arquivo, para refazer só o que mudou de voz."""
    def __init__(self):
        self.arq = SAIDA / "vozes-dos-arquivos.json"
        self.d = json.loads(self.arq.read_text()) if self.arq.exists() else {}
        self.trava = threading.Lock()

    @staticmethod
    def de(t):
        return "+".join(v for v, _ in t["partes"])

    def ok(self, t):
        return t["arquivo"].exists() and self.d.get(str(t["arquivo"].relative_to(SAIDA))) == self.de(t)

    def marcar(self, t):
        with self.trava:
            self.d[str(t["arquivo"].relative_to(SAIDA))] = self.de(t)

    def salvar(self):
        with self.trava:
            SAIDA.mkdir(exist_ok=True)
            self.arq.write_text(json.dumps(self.d))


def custo(total):
    return sum(max(0, total.get(tp, 0) - COTA[tp]) / 1e6 * PRECO[tp] for tp in COTA)


def previa(trabs, esc):
    linhas = []
    por_licao = {}
    for t in trabs:
        por_licao.setdefault((t["curso"], t["licao"]), []).append(t)
    for (curso, lic), ts in por_licao.items():
        linhas.append(f"<h2>{curso.upper()} — lição {html.escape(lic)}</h2><table>")
        for t in ts:
            rel = t["arquivo"].relative_to(SAIDA)
            vozes = ", ".join(sorted({v.split("-")[-1] for v, _ in t["partes"]}))
            txt = html.escape(t["texto"] if t["texto"] else t["partes"][0][1][:90] + "…")
            linhas.append(f"<tr><td><b>{html.escape(t['rotulo'])}</b><br><small>{html.escape(vozes)}</small></td>"
                          f"<td>{txt}</td><td><audio controls preload=none src='{rel}'></audio></td></tr>")
        linhas.append("</table>")
    pag = ("<!doctype html><meta charset=utf-8><title>Evans Languages — prévia dos áudios</title>"
           "<style>body{font-family:sans-serif;max-width:1000px;margin:24px auto;padding:0 12px}"
           "table{border-collapse:collapse;width:100%}td{border-bottom:1px solid #ddd;padding:6px;vertical-align:top}"
           "small{color:#666}audio{height:32px}</style><h1>Evans Languages — prévia dos áudios</h1>" + "".join(linhas))
    (SAIDA / "previa.html").write_text(pag, encoding="utf-8")


def main():
    ap = argparse.ArgumentParser(description="Gera os áudios das lições do Evans Languages.")
    ap.add_argument("--simular", action="store_true", help="só conta os caracteres, sem chamar o Google")
    ap.add_argument("--licao", action="append", default=[], help="curso:id, por exemplo fr:1 (pode repetir)")
    ap.add_argument("--curso", action="append", default=[], choices=list(IDIOMA), help="só estes cursos")
    ap.add_argument("--pagar", action="store_true", help="passa da cota grátis do mês (gera custo)")
    ap.add_argument("--paralelo", type=int, default=4)
    a = ap.parse_args()

    # um gerador de cada vez: dois ao mesmo tempo estouram o limite de pedidos do Google e bagunçam a contagem da cota
    SAIDA.mkdir(exist_ok=True)
    trava = open(SAIDA / ".gerador-rodando", "w")
    try:
        fcntl.flock(trava, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        sys.exit("Já tem um gerador rodando (veja a outra aba do terminal). Espere ele terminar e rode de novo.")

    dados = json.loads(subprocess.run(["node", str(AQUI / "extrair.js")], capture_output=True, text=True, check=True).stdout)
    sel = set()
    for x in a.licao:
        c, _, i = x.partition(":")
        sel.add((c, i))
    cursos = a.curso or sorted({c for c, _ in sel}) or list(IDIOMA)

    k = "" if a.simular else chave_api()
    if a.simular:
        todas = vozes_falsas()
    else:
        cache = SAIDA / "vozes-google.json"
        if cache.exists():
            todas = json.loads(cache.read_text())
        else:
            todas = pedir("voices", k).get("voices", [])
            SAIDA.mkdir(exist_ok=True)
            cache.write_text(json.dumps(todas))
    esc = escolher_vozes(todas)
    # personagens novos e gêneros conferidos pelas falas (atualiza personagens.json se precisar)
    sys.path.insert(0, str(AQUI))
    import conferir_generos
    conferir_generos.main(silencioso=True)
    generos = carregar_generos()
    trabs = montar_trabalhos(dados, cursos, sel, generos, esc)

    ass = Assinaturas()
    falta = [t for t in trabs if not ass.ok(t)]
    total = {}
    for t in falta:
        for tp, n in caracteres(t).items():
            total[tp] = total.get(tp, 0) + n
    print(f"Áudios: {len(trabs)} no total, {len(trabs) - len(falta)} já prontos, {len(falta)} para gerar.")
    print(f"Caracteres a gerar: Chirp 3 HD {total.get('chirp', 0):,} · WaveNet {total.get('wavenet', 0):,}".replace(",", "."))
    if a.simular:
        print(f"Custo se tudo fosse gerado num mês só: cerca de US$ {custo(total):.2f} (o resto cabe na cota grátis).")
        print("Simulação: nada foi gerado nem gasto.")
        return

    SAIDA.mkdir(exist_ok=True)
    (SAIDA / "vozes-escolhidas.json").write_text(json.dumps(esc, indent=1, ensure_ascii=False))
    uso = Uso(a.pagar)
    cont = {"ok": 0, "cota": 0, "erro": 0}
    erros = []
    feitos = 0

    def um(t):
        r = gerar(t, k, uso)
        if r == "ok":
            ass.marcar(t)
        return t, r

    try:
        with ThreadPoolExecutor(max_workers=a.paralelo) as ex:
            for t, r in ex.map(um, falta):
                feitos += 1
                if r == "ok":
                    cont["ok"] += 1
                elif r == "cota":
                    cont["cota"] += 1
                else:
                    cont["erro"] += 1
                    erros.append(f"{t['curso']} {t['licao']} {t['rotulo']}: {r}")
                    if len(erros) >= 20:
                        print("Muitos erros seguidos; parando. Primeiros erros:")
                        print("\n".join(erros[:5]))
                        ex.shutdown(wait=False, cancel_futures=True)
                        break
                if feitos % 200 == 0 or feitos == len(falta):
                    uso.salvar()
                    ass.salvar()
                    print(f"  {feitos}/{len(falta)} · gerados {cont['ok']} · fora da cota {cont['cota']} · erros {cont['erro']}")
    finally:
        uso.salvar()
        ass.salvar()

    print(f"\nGerados agora: {cont['ok']}. Gasto do mês {uso.mes}: Chirp 3 HD {uso.atual['chirp']:,} · WaveNet {uso.atual['wavenet']:,} caracteres.".replace(",", "."))
    if cont["cota"]:
        print(f"{cont['cota']} áudios ficaram para depois, para não passar da cota grátis deste mês.")
        print("Rode o mesmo comando de novo no dia 1º do próximo mês (ou use --pagar).")
    if erros:
        print("Erros:\n  " + "\n  ".join(erros[:10]))
    if sel:
        previa(trabs, esc)
        print(f"Prévia: {SAIDA / 'previa.html'}")


if __name__ == "__main__":
    main()

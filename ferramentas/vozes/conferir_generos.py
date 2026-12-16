#!/usr/bin/env python3
# Evans Languages — confere o gênero dos personagens pelas próprias falas.
# Usa as traduções em português e espanhol das falas:
#   a própria pessoa diz "obrigada"/"obrigado", "estou cansada"/"cansado", "eu mesma"/"eu mesmo";
#   os outros dizem "da Ana", "minha amiga Ola", "a senhora Bennett", "o senhor Becker"...
# Resultado gravado em personagens.json:
#   "genero"  -> corrigido quando as lições mostram outro gênero com clareza;
#   "licoes"  -> gênero lição por lição, para nomes que mudam de pessoa entre lições.
# Uso: python3 ferramentas/vozes/conferir_generos.py   (mostra e grava as correções)
# Made by Evangelista PS
import json, re, subprocess, sys
from collections import defaultdict
from pathlib import Path

AQUI = Path(__file__).resolve().parent
# colunas das traduções em português/espanhol em cada curso ([nome, fala, tradução...])
COLS = {"en": [2, 3], "fr": [2, 3], "es": [2], "de": [2], "pt": [1, 2]}

REF_F = r"\b(?:da|na|pela|à|minha|nossa|esta|essa|amiga|senhora|sra\.?|dona|la|señora|doña|mi amiga|tu amiga)\s+"
REF_M = r"\b(?:do|no|pelo|ao|meu|nosso|este|esse|amigo|senhor|sr\.?|el|señor|don|mi amigo|tu amigo)\s+"
ADJ = (r"(?:cansad|preocupad|nervos|nervios|animad|sozinh|ocupad|satisfeit|orgulhos|casad|solteir|aposentad|"
       r"convencid|chatead|empolgad|apaixonad|encantad|agradecid|perdid|atrasad|confus|emocionad|decepcionad|"
       r"assustad|cansadíssim|grat|acostumad|interessad|preparad|obrigad)")
EU = (r"\b(?:estou|fiquei|fico|sou|eu estava|eu era|me sinto|me senti|ando|estoy|soy|yo estaba|me siento|me sentí|quedé|estuve)\s+"
      r"(?:muito\s+|tão\s+|um pouco\s+|bem\s+|super\s+|meio\s+|muy\s+|tan\s+|un poco\s+|bastante\s+)?")
# "obrigada/o" como agradecimento (não "obrigado a fazer", nem dentro de aspas)
OBRIG = r"(?<![\"“'])\bobrigad([ao])\b(?!\s+a\s)"
SELF_F = re.compile(r"\b(?:eu mesma|yo misma|encantada|agradecida)\b|" + EU + ADJ + r"a\b", re.I)
SELF_M = re.compile(r"\b(?:eu mesmo|yo mismo|encantado|agradecido)\b|" + EU + ADJ + r"o\b", re.I)


def evidencia(curso, licao):
    """Gênero de cada personagem nesta lição, quando as falas deixam claro."""
    res = {}
    nomes = {d[0] for d in licao["dlg"]}
    for nome in nomes:
        n = re.escape(nome)
        f = m = 0
        for d in licao["dlg"]:
            txt = " ".join(d[i] for i in COLS[curso] if i < len(d))
            f += len(re.findall(REF_F + n + r"\b", txt))
            m += len(re.findall(REF_M + n + r"\b", txt))
            if d[0] == nome:
                f += len(SELF_F.findall(txt))
                m += len(SELF_M.findall(txt))
                for x in re.findall(OBRIG, txt, re.I):
                    f += x.lower() == "a"
                    m += x.lower() == "o"
        if f != m:
            res[nome] = "F" if f > m else "M"
    return res


def main():
    dados = json.loads(subprocess.run(["node", str(AQUI / "extrair.js"), "--completo"], capture_output=True, text=True, check=True).stdout)
    arq = AQUI / "personagens.json"
    pers = json.loads(arq.read_text(encoding="utf-8"))
    idx = {(o["curso"], o["personagem"]): o for o in pers}

    por_licao = defaultdict(dict)       # (curso, nome) -> {id: F/M}
    for curso, licoes in dados.items():
        for l in licoes:
            for nome, g in evidencia(curso, l).items():
                por_licao[(curso, nome)][l["id"]] = g

    mudou = []
    for chave, lic in por_licao.items():
        o = idx.get(chave)
        if not o or o["genero"] == "N":
            continue
        nf = sum(g == "F" for g in lic.values())
        nm = sum(g == "M" for g in lic.values())
        # gênero geral do personagem: muda só quando as lições mostram o outro com clareza
        novo = o["genero"]
        if nf > 0 and nf >= 2 * nm and o["genero"] != "F":
            novo = "F"
        elif nm > 0 and nm >= 2 * nf and o["genero"] != "M":
            novo = "M"
        if novo != o["genero"]:
            mudou.append(f"{o['curso']} · {o['personagem']}: {o['genero']} → {novo} (lições F {nf}, M {nm})")
            o["genero"] = novo
            o["origem"] = "conferido pelas falas"
        # lições em que este nome é de outra pessoa (outro gênero)
        exc = {i: g for i, g in lic.items() if g != o["genero"]}
        if exc:
            o["licoes"] = dict(sorted(exc.items(), key=lambda x: (len(x[0]), x[0])))
        else:
            o.pop("licoes", None)

    arq.write_text(json.dumps(pers, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Personagens corrigidos: {len(mudou)}")
    for m in mudou:
        print("  " + m)
    exc = sum(len(o.get("licoes", {})) for o in pers)
    print(f"Lições com gênero próprio para o personagem: {exc}")


if __name__ == "__main__":
    main()

// Evans Languages — extrai das lições o que vira áudio (diálogos, vocabulário e explicações).
// Uso: node ferramentas/vozes/extrair.js            > lições em JSON na saída padrão
//      node ferramentas/vozes/extrair.js --completo  > idem, com as traduções das falas (para conferir gêneros)
// Os arquivos são carregados na mesma ordem do index.html, como no app: assim o conteúdo extra
// (licoes-*-mais.js) já vem juntado às lições, e o texto é exatamente o que o app mostra.
// Cursos: fr, es, de, pt e en (inglês novo, v2). Made by Evangelista PS
const fs = require("fs"), vm = require("vm"), path = require("path");
const WWW = path.join(__dirname, "..", "..", "www");
const COMPLETO = process.argv.includes("--completo");

// scripts do index.html, na ordem
const ordem = [...fs.readFileSync(path.join(WWW, "index.html"), "utf8").matchAll(/<script src="([^"]+\.js)"/g)].map((m) => m[1]);

function contexto(arqs) {
  const ctx = { window: {} }; ctx.window.window = ctx.window; vm.createContext(ctx);
  for (const arq of arqs) {
    if (fs.existsSync(path.join(WWW, arq))) vm.runInContext(fs.readFileSync(path.join(WWW, arq), "utf8"), ctx, { filename: arq });
  }
  return ctx.window;
}
const lista = (v) => (Array.isArray(v) ? v : v ? Object.values(v) : []);

const CURSOS = {
  fr: { re: /^licoes(\d+|-.*)\.js$/, chave: "LICOES" },
  es: { re: /^es(\d\d|-exames)\.js$/, chave: "LICOES_ES" },
  de: { re: /^de\d\d\.js$/, chave: "LICOES_DE" },
  pt: { re: /^pt\d\d\.js$/, chave: "LICOES_PT" },
};

function licao(l, id, vocExtra) {
  const gram = {};
  if (l.gram && typeof l.gram === "object") for (const lg of ["pt", "es"]) if (l.gram[lg]) gram[lg] = l.gram[lg];
  return {
    id: String(id),
    dlg: (l.dlg || []).map((d) => (COMPLETO ? d.map(String) : [String(d[0]), String(d[1])])),
    voc: (vocExtra || l.voc || []).map((v) => String(v[0])),
    gram,
  };
}

const saida = {};
for (const [curso, cfg] of Object.entries(CURSOS)) {
  const w = contexto(ordem.filter((a) => cfg.re.test(a)));
  saida[curso] = lista(w[cfg.chave]).filter(Boolean).map((l, i) => licao(l, l.id != null ? l.id : i + 1));
}

// inglês v2: unidades baixadas sob demanda pelo app (en2/uNNN.js); o vocabulário fica no índice
const unidades = fs.readdirSync(path.join(WWW, "en2")).filter((f) => /^u\d+\.js$/.test(f)).sort().map((f) => "en2/" + f);
const w2 = contexto(["en2/indice.js", ...unidades]);
const vocIndice = {};
for (const x of (w2.EN2_INDICE && w2.EN2_INDICE.licoes) || []) vocIndice[x.id] = x.voc;
saida.en = [];
for (const u of Object.keys(w2.EN2_LICOES || {}).map(Number).sort((a, b) => a - b)) {
  for (const l of lista(w2.EN2_LICOES[u])) if (l) saida.en.push(licao(l, l.id, vocIndice[l.id]));
}

process.stdout.write(JSON.stringify(saida));

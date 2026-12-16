// Evans Languages — extrai das lições o que vira áudio (diálogos, vocabulário e explicações).
// Uso: node ferramentas/vozes/extrair.js            > lições em JSON na saída padrão
//      node ferramentas/vozes/extrair.js --completo  > idem, com as traduções das falas (para conferir gêneros)
// Cursos: fr, es, de, pt e en (inglês novo, v2). Made by Evangelista PS
const fs = require("fs"), vm = require("vm"), path = require("path");
const WWW = path.join(__dirname, "..", "..", "www");

function carregar(arq) {
  const ctx = { window: {} }; ctx.window.window = ctx.window; vm.createContext(ctx);
  vm.runInContext(fs.readFileSync(path.join(WWW, arq), "utf8"), ctx, { filename: arq });
  return ctx.window;
}
const lista = (v) => (Array.isArray(v) ? v : v ? Object.values(v) : []);
const arquivos = (re, pasta = "") => fs.readdirSync(path.join(WWW, pasta)).filter((f) => re.test(f)).sort().map((f) => (pasta ? pasta + "/" : "") + f);

const CURSOS = {
  fr: { arqs: [...arquivos(/^licoes\d+\.js$/).sort((a, b) => parseInt(a.match(/\d+/)) - parseInt(b.match(/\d+/))), "licoes-exames.js", ...arquivos(/^licoes-[a-c][12]-mais\.js$/)], chaves: ["LICOES", "LICOES_MAIS"] },
  es: { arqs: [...arquivos(/^es\d\d\.js$/), "es-exames.js"], chaves: ["LICOES_ES"] },
  de: { arqs: arquivos(/^de\d\d\.js$/), chaves: ["LICOES_DE"] },
  pt: { arqs: arquivos(/^pt\d\d\.js$/), chaves: ["LICOES_PT"] },
  en: { arqs: arquivos(/^u\d+\.js$/, "en2"), chaves: ["EN2_LICOES"] },
};

const COMPLETO = process.argv.includes("--completo");
const saida = {};
for (const [curso, cfg] of Object.entries(CURSOS)) {
  const licoes = [];
  for (const arq of cfg.arqs) {
    if (!fs.existsSync(path.join(WWW, arq))) continue;
    const w = carregar(arq);
    for (const k of cfg.chaves) {
      if (!w[k]) continue;
      let itens = k === "EN2_LICOES" ? lista(w[k][parseInt(arq.match(/u(\d+)/)[1])]) : lista(w[k]);
      itens.forEach((l, i) => {
        if (!l) return;
        const gram = {};
        if (l.gram && typeof l.gram === "object") for (const lg of ["pt", "es"]) if (l.gram[lg]) gram[lg] = l.gram[lg];
        licoes.push({
          id: l.id != null ? String(l.id) : `${arq.replace(/\.js$/, "")}-${i + 1}`,
          dlg: (l.dlg || []).map((d) => (COMPLETO ? d.map(String) : [String(d[0]), String(d[1])])),
          voc: (l.voc || []).map((v) => String(v[0])),
          gram,
        });
      });
    }
  }
  saida[curso] = licoes;
}
process.stdout.write(JSON.stringify(saida));

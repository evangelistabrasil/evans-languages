// Evans Languages — livros em PDF (Livro do Aluno e Caderno de Exercícios) para baixar.
// CATÁLOGO: curso → nível → línguas do aluno com PDF pronto. O gerador (material/gerar.py) lê esta lista.
// Made by Evangelista PS
window.EVANS_LIVROS = /*CATALOGO*/{
  "en": { "A1": ["pt", "es"], "A2": ["pt", "es"], "B1": ["pt", "es"], "B2": ["pt", "es"], "C1": ["pt", "es"], "C2": ["pt", "es"], "EX": ["pt", "es"] }
}/*FIM*/;
// Níveis em volumes (o inglês novo): curso → nível → [primeira lição, última] de cada volume.
window.EVANS_LIVROS_VOL = /*VOLUMES*/{
  "en": { "A1": [[1, 50], [51, 100], [101, 150], [151, 200]], "A2": [[201, 250], [251, 300], [301, 350], [351, 400]],
         "B1": [[401, 450], [451, 500], [501, 550], [551, 600], [601, 650], [651, 700], [701, 750], [751, 800]],
         "B2": [[801, 850], [851, 900], [901, 950], [951, 1000], [1001, 1050], [1051, 1100], [1101, 1150], [1151, 1200]],
         "C1": [[1201, 1250], [1251, 1300], [1301, 1350], [1351, 1400], [1401, 1450], [1451, 1500], [1501, 1550], [1551, 1600]],
         "C2": [[1601, 1650], [1651, 1700], [1701, 1750], [1751, 1800], [1801, 1850], [1851, 1900], [1901, 1950], [1951, 2000], [2001, 2050], [2051, 2100], [2101, 2150], [2151, 2200], [2201, 2250], [2251, 2300], [2301, 2350], [2351, 2400]],
         "EX": [[2401, 2450], [2451, 2500]] }
}/*FIMVOL*/;

(function () {
  const NOMES = { pt: "Português", es: "Español", fr: "Français", de: "Deutsch", en: "English" };
  const TX = {
    pt: { vol: "Volume", licoes: "Lições", bt: "Livro e caderno (PDF)", tit: "Baixar o material do {n}", lingua: "Explicações em:", livro: "Livro do Aluno", caderno: "Caderno de Exercícios", fechar: "Fechar", dica: "Imprima ou estude no celular. Os QR codes do livro abrem cada lição no app, com o áudio." },
    es: { vol: "Volumen", licoes: "Lecciones", bt: "Libro y cuaderno (PDF)", tit: "Descargar el material del {n}", lingua: "Explicaciones en:", livro: "Libro del Alumno", caderno: "Cuaderno de Ejercicios", fechar: "Cerrar", dica: "Imprímelo o estudia en el móvil. Los códigos QR del libro abren cada lección en la app, con el audio." },
    en: { vol: "Volume", licoes: "Lessons", bt: "Book and workbook (PDF)", tit: "Download the {n} material", lingua: "Explanations in:", livro: "Student's Book", caderno: "Workbook", fechar: "Close", dica: "Print it or study on your phone. The QR codes in the book open each lesson in the app, with the audio." },
    fr: { vol: "Volume", licoes: "Leçons", bt: "Livre et cahier (PDF)", tit: "Télécharger le matériel du {n}", lingua: "Explications en :", livro: "Livre de l'élève", caderno: "Cahier d'exercices", fechar: "Fermer", dica: "Imprime-le ou étudie sur ton téléphone. Les QR codes du livre ouvrent chaque leçon dans l'app, avec l'audio." },
    de: { vol: "Band", licoes: "Lektionen", bt: "Buch und Arbeitsheft (PDF)", tit: "Material für {n} herunterladen", lingua: "Erklärungen auf:", livro: "Kursbuch", caderno: "Arbeitsheft", fechar: "Schließen", dica: "Drucke es aus oder lerne am Handy. Die QR-Codes im Buch öffnen jede Lektion in der App, mit Audio." }
  };
  const tx = lang => TX[lang] || TX.pt;
  // no app (Android) os PDFs abrem no navegador; no site, baixam direto
  const BASE = window.Capacitor ? "https://evanslanguages.com/livros/" : "livros/";
  const url = (curso, nivel, tipo, lg, v) => `${BASE}${curso}/${nivel}/${curso}-${nivel}-${tipo}-${lg}${v ? "-v" + v : ""}.pdf`;
  const vols = (curso, nivel) => ((window.EVANS_LIVROS_VOL || {})[curso] || {})[nivel] || null;
  const tem = (curso, nivel) => ((window.EVANS_LIVROS[curso] || {})[nivel] || []);

  if (!document.getElementById("livros-css")) {
    const st = document.createElement("style"); st.id = "livros-css";
    st.textContent = `
.bt-livros{display:inline-flex;align-items:center;gap:8px;margin:10px 0 2px;padding:8px 14px;border-radius:999px;border:1px solid color-mix(in srgb,var(--cor,#FFC23D) 60%,transparent);background:color-mix(in srgb,var(--cor,#FFC23D) 14%,transparent);color:inherit;font:600 .9rem var(--texto,inherit);cursor:pointer}
.bt-livros:hover{background:color-mix(in srgb,var(--cor,#FFC23D) 26%,transparent)}
.bt-livros svg{width:18px;height:18px;flex:none}
.livros-fundo{position:fixed;inset:0;z-index:200;display:grid;place-items:center;padding:20px;background:rgba(6,12,34,.72)}
.livros-caixa{width:min(440px,100%);background:#0E2A57;border:1px solid rgba(160,200,255,.25);border-radius:20px;padding:22px;color:#fff;box-shadow:0 20px 50px rgba(0,0,0,.45)}
.livros-caixa h3{margin:0 0 14px;font-size:1.2rem}
.livros-caixa .lgs{display:flex;flex-wrap:wrap;gap:8px;margin:6px 0 16px}
.livros-caixa .lgs button{padding:7px 12px;border-radius:999px;border:1px solid rgba(160,200,255,.35);background:transparent;color:#fff;cursor:pointer;font:inherit}
.livros-caixa .lgs button.ativa{background:var(--cor,#FFC23D);color:#0A2452;border-color:transparent;font-weight:700}
.livros-caixa a.baixar{display:flex;align-items:center;gap:10px;margin:8px 0;padding:12px 14px;border-radius:14px;background:rgba(255,255,255,.08);color:#fff;text-decoration:none;font-weight:600}
.livros-caixa a.baixar svg{width:22px;height:22px;flex:none}
.livros-caixa a.baixar:hover{background:rgba(255,255,255,.16)}
.livros-caixa a.baixar span{margin-left:auto;font-size:.8rem;opacity:.7}
.livros-caixa p{font-size:.85rem;opacity:.8;margin:12px 0}
.livros-caixa{max-height:calc(100vh - 40px);overflow:auto}
.livros-caixa .vol{margin:14px 0 2px;font-size:.8rem;font-weight:700;letter-spacing:.04em;text-transform:uppercase;color:var(--cor,#FFC23D)}
.livros-caixa .fechar{margin-top:6px;width:100%;padding:10px;border-radius:12px;border:0;background:rgba(255,255,255,.12);color:#fff;font:inherit;cursor:pointer}`;
    document.head.appendChild(st);
  }
  const ICO = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20V3H6.5A2.5 2.5 0 0 0 4 5.5z"/><path d="M12 7v6m-3-3 3 3 3-3"/></svg>';

  function abrir(curso, nivel, lang, cor) {
    const lgs = tem(curso, nivel); if (!lgs.length) return;
    let lg = lgs.includes(lang) ? lang : lgs[0];
    const d = document.createElement("div"); d.className = "livros-fundo";
    const desenhar = () => {
      const T = tx(lang);
      d.innerHTML = `<div class="livros-caixa" style="--cor:${cor || "#FFC23D"}" role="dialog" aria-modal="true">
        <h3>${T.tit.replace("{n}", nivel === "EX" ? "TOEFL & IELTS" : nivel)}</h3>
        ${lgs.length > 1 ? `<div>${T.lingua}</div><div class="lgs">${lgs.map(x => `<button data-l="${x}" class="${x === lg ? "ativa" : ""}">${NOMES[x] || x}</button>`).join("")}</div>` : ""}
        ${(vs => vs ? vs.map(([a, b], k) => `<div class="vol">${T.vol} ${k + 1} · ${T.licoes} ${a}–${b}</div>
          <a class="baixar" href="${url(curso, nivel, "livro", lg, k + 1)}" target="_blank" rel="noopener" download>${ICO} ${T.livro}<span>PDF</span></a>
          <a class="baixar" href="${url(curso, nivel, "caderno", lg, k + 1)}" target="_blank" rel="noopener" download>${ICO} ${T.caderno}<span>PDF</span></a>`).join("")
        : `<a class="baixar" href="${url(curso, nivel, "livro", lg)}" target="_blank" rel="noopener" download>${ICO} ${T.livro}<span>PDF</span></a>
        <a class="baixar" href="${url(curso, nivel, "caderno", lg)}" target="_blank" rel="noopener" download>${ICO} ${T.caderno}<span>PDF</span></a>`)(vols(curso, nivel))}
        <p>${T.dica}</p><button class="fechar">${T.fechar}</button></div>`;
      d.querySelectorAll(".lgs button").forEach(b => b.onclick = () => { lg = b.dataset.l; desenhar(); });
      d.querySelector(".fechar").onclick = () => d.remove();
    };
    desenhar();
    d.onclick = e => { if (e.target === d) d.remove(); };
    document.body.appendChild(d);
  }

  window.EvansLivros = {
    // botão para a seção do nível na tela inicial (vazio se ainda não há PDF desse curso/nível)
    botao: (curso, nivel, lang) => tem(curso, nivel).length ? `<button class="bt-livros" data-livros="${nivel}">${ICO}${tx(lang).bt}</button>` : "",
    ligar: (alvo, curso, lang) => alvo.querySelectorAll("[data-livros]").forEach(b => b.onclick = ev => {
      ev.stopPropagation();
      const sec = b.closest("[style*='--cor']"); const cor = sec ? getComputedStyle(sec).getPropertyValue("--cor").trim() : "";
      abrir(curso, b.dataset.livros, lang, cor);
    }),
    abrir
  };
})();

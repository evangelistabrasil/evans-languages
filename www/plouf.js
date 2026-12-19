// Plouf, mascote do Evans Languages: desenho (SVG), expressões, olhos, piscar e a festa do mar.
// Desenho refinado por Evangelista PS. Made by Evangelista PS
window.Plouf = (() => {
let N = 0;
const defs = (u) => `<defs>
  <radialGradient id="gCorpo${u}" cx=".34" cy=".26" r=".92"><stop offset="0" class="s1"/><stop offset=".42" class="s2"/><stop offset="1" class="s3"/></radialGradient>
  <linearGradient id="gBarb${u}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" class="s2" stop-opacity=".95"/><stop offset="1" class="s3" stop-opacity=".75"/></linearGradient>
  <radialGradient id="gBarriga${u}" cx=".5" cy=".3" r=".8"><stop offset="0" stop-color="#fffaf2"/><stop offset="1" stop-color="#ffdcbc"/></radialGradient>
  <radialGradient id="gOlho${u}" cx=".4" cy=".35" r=".75"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#dfe8f6"/></radialGradient>
  <radialGradient id="gIris${u}" cx=".42" cy=".38" r=".7"><stop offset="0" stop-color="#7fd0ff"/><stop offset=".55" stop-color="#2b6fd6"/><stop offset="1" stop-color="#0b1e52"/></radialGradient>
  <linearGradient id="gCurso${u}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" class="k1"/><stop offset=".33" class="k1"/><stop offset=".33" class="k2"/><stop offset=".66" class="k2"/><stop offset=".66" class="k3"/><stop offset="1" class="k3"/></linearGradient>
  <linearGradient id="gEvans${u}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ff5e45"/><stop offset=".5" stop-color="#ff9a3d"/><stop offset="1" stop-color="#ffc23d"/></linearGradient>
  <linearGradient id="gCapTopo${u}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3a4f9a"/><stop offset=".5" stop-color="#1f2f66"/><stop offset="1" stop-color="#14204a"/></linearGradient>
  <linearGradient id="gCapBase${u}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#22336e"/><stop offset="1" stop-color="#0f1a3d"/></linearGradient>
  <filter id="fDesfoque${u}" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="4"/></filter>
  <filter id="fSuave${u}"><feGaussianBlur stdDeviation="1.4"/></filter>
  <clipPath id="cCorpo${u}"><path d="M120 58 C146 58 168 76 174 108 C178 138 170 170 150 192 C136 206 120 210 120 210 C120 210 104 206 90 192 C70 170 62 138 66 108 C72 76 94 58 120 58 Z"/></clipPath>
  <clipPath id="cOlhoE${u}"><ellipse cx="96" cy="118" rx="19" ry="22"/></clipPath>
  <clipPath id="cOlhoD${u}"><ellipse cx="144" cy="118" rx="19" ry="22"/></clipPath>
  <clipPath id="cCorpoL${u}"><ellipse cx="142" cy="100" rx="76" ry="54"/></clipPath>
  <clipPath id="cOlhoL${u}"><ellipse cx="184" cy="86" rx="16" ry="18"/></clipPath>
 </defs>`;
function escamas(cx, cy, rx, ry) {
  let d = "";
  for (let y = cy - ry + 18, r = 0; y < cy + ry; y += 13, r++)
    for (let x = cx - rx + (r % 2 ? 8 : 0); x < cx + rx; x += 17) d += `M${x} ${y} q8.5 -8 17 0 `;
  return d;
}
const FRENTE = (u) => `<svg class="pl" viewBox="0 0 240 240" aria-hidden="true">${defs(u)}
 <ellipse cx="120" cy="220" rx="52" ry="9" fill="#000" opacity=".3" filter="url(#fDesfoque${u})"/>
 <g class="nado">
  <g class="dorsal"><path fill="url(#gBarb${u})" d="M94 70 C102 30 126 16 150 38 C144 50 140 58 144 70 Z"/>
   <path d="M110 64 L116 38 M124 62 L130 30 M138 62 L144 36" stroke="#fff" stroke-opacity=".35" stroke-width="2" stroke-linecap="round"/></g>
  <ellipse cx="100" cy="200" rx="13" ry="7.5" fill="var(--p3)"/><ellipse cx="140" cy="200" rx="13" ry="7.5" fill="var(--p3)"/>
  <g class="pe1"><path fill="url(#gBarb${u})" d="M66 136 C40 116 18 128 20 152 C32 164 52 160 68 148 Z"/><path d="M64 142 L32 136 M64 146 L28 150 M64 148 L36 160" stroke="#fff" stroke-opacity=".3" stroke-width="1.6" stroke-linecap="round"/></g>
  <g class="pe2"><path fill="url(#gBarb${u})" d="M174 136 C200 116 222 128 220 152 C208 164 188 160 172 148 Z"/><path d="M176 142 L208 136 M176 146 L212 150 M176 148 L204 160" stroke="#fff" stroke-opacity=".3" stroke-width="1.6" stroke-linecap="round"/></g>
  <g class="tronco">
   <path fill="url(#gCorpo${u})" d="M120 58
     C146 58 168 76 174 108
     C178 138 170 170 150 192
     C136 206 120 210 120 210
     C120 210 104 206 90 192
     C70 170 62 138 66 108
     C72 76 94 58 120 58 Z"/>
   <g clip-path="url(#cCorpo${u})">
    <path class="escamas" d="${escamas(120, 132, 56, 74)}"/>
    <ellipse cx="120" cy="200" rx="68" ry="26" fill="#000" opacity=".17" filter="url(#fDesfoque${u})"/>
    <ellipse cx="172" cy="128" rx="14" ry="58" fill="#fff" opacity=".15" filter="url(#fDesfoque${u})"/>
    <ellipse cx="68" cy="128" rx="11" ry="48" fill="#000" opacity=".09" filter="url(#fDesfoque${u})"/>
   </g>
   <ellipse cx="120" cy="172" rx="36" ry="28" fill="url(#gBarriga${u})"/>
   <ellipse cx="92" cy="80" rx="22" ry="10" fill="#fff" opacity=".55" transform="rotate(-20 92 80)" filter="url(#fSuave${u})"/>
   <ellipse class="bochecha" cx="76" cy="152" rx="10" ry="6.5"/><ellipse class="bochecha" cx="164" cy="152" rx="10" ry="6.5"/>
   ${olhoF(96, "cOlhoE" + u, "", u)}${olhoF(144, "cOlhoD" + u, "d", u)}
   <path class="sobr e" d="M78 94 Q96 84 112 92"/><path class="sobr d" d="M128 92 Q144 84 162 94"/>
   <g>
    <path class="boca m-sorriso" d="M104 152 Q120 166 136 152"/>
    <g class="boca m-aberta cheia"><path d="M100 150 Q120 178 140 150 Q120 156 100 150 Z"/><path class="lingua" d="M110 162 Q120 172 130 162 Q120 158 110 162 Z"/></g>
    <g class="boca m-grande cheia"><path d="M96 148 Q120 188 144 148 Q120 154 96 148 Z"/><path class="lingua" d="M108 166 Q120 180 132 166 Q120 160 108 166 Z"/></g>
    <path class="boca m-triste" d="M106 164 Q120 150 134 164"/>
    <ellipse class="boca m-o cheia" cx="120" cy="160" rx="8" ry="10"/>
    <path class="boca m-pensa" d="M110 158 Q122 154 132 160"/>
    <path class="boca m-torta" d="M104 158 Q112 152 120 158 T136 154"/>
    <path class="boca m-orgulho" d="M104 154 Q124 166 138 148"/>
    <ellipse class="boca m-sono cheia" cx="120" cy="158" rx="5" ry="4"/>
   </g>
   <path class="extra x-lagrima" d="M80 138 Q74 148 80 153 Q86 148 80 138 Z" fill="#8fd8ff"/>
  </g>
  <g class="acc a-lenco-vermelho"><path d="M56 168 Q120 204 184 168 L180 184 Q120 220 60 184 Z" fill="#e63946"/>
   <circle cx="80" cy="186" r="2.4" fill="#fff"/><circle cx="104" cy="194" r="2.4" fill="#fff"/><circle cx="136" cy="194" r="2.4" fill="#fff"/><circle cx="160" cy="186" r="2.4" fill="#fff"/>
   <path d="M150 192 L166 214 L148 210 Z" fill="#c22d39"/></g>
  <g class="acc a-lenco-evans"><path d="M56 168 Q120 204 184 168 L180 184 Q120 220 60 184 Z" fill="url(#gEvans${u})"/>
   <path d="M150 192 L166 214 L148 210 Z" fill="#ff5e45"/><path d="M112 192 l10 6 -10 6 z M124 192 l10 6 -10 6 z" fill="#fff" opacity=".9"/></g>
  <g class="acc a-lenco-curso"><path d="M56 168 Q120 204 184 168 L180 184 Q120 220 60 184 Z" fill="url(#gCurso${u})" stroke="#00000030"/>
   <path d="M150 192 L166 214 L148 210 Z" fill="var(--c3)"/></g>
  <g class="acc a-boina" transform="rotate(-9 120 66)"><ellipse cx="120" cy="66" rx="48" ry="14" fill="#1b2a5c"/><ellipse cx="108" cy="61" rx="22" ry="4" fill="#fff" opacity=".18"/><rect x="117" y="46" width="6" height="12" rx="3" fill="#1b2a5c"/></g>
  <g class="acc a-fone"><path d="M54 116 C54 52 186 52 186 116" fill="none" stroke="#1b2a5c" stroke-width="9" stroke-linecap="round"/>
   <rect x="38" y="100" width="24" height="40" rx="11" fill="#1b2a5c"/><rect x="42" y="106" width="10" height="28" rx="5" fill="#ff6b4a"/>
   <rect x="178" y="100" width="24" height="40" rx="11" fill="#1b2a5c"/><rect x="188" y="106" width="10" height="28" rx="5" fill="#ff6b4a"/></g>
  <g class="acc a-capelo">
   <path d="M90 66 L90 84 Q120 98 150 84 L150 66 Z" fill="url(#gCapBase${u})"/>
   <path d="M90 84 Q120 98 150 84" fill="none" stroke="#0b1433" stroke-width="2" opacity=".6"/>
   <path d="M66 60 L120 36 L174 60 L120 84 Z" fill="#0f1a3d"/>
   <path d="M66 56 L120 32 L174 56 L120 80 Z" fill="url(#gCapTopo${u})"/>
   <path d="M80 54 L120 36 L134 42" fill="none" stroke="#fff" stroke-opacity=".22" stroke-width="2" stroke-linecap="round"/>
   <circle cx="120" cy="56" r="4" fill="#ffc23d"/>
   <g class="borla"><path d="M120 56 L166 64 L166 90" fill="none" stroke="#ffc23d" stroke-width="2.6" stroke-linejoin="round"/>
    <path d="M161 88 h10 l3 16 q-8 4 -16 0 z" fill="#ffc23d"/><path d="M162 92 v12 M166 92 v13 M170 92 v12" stroke="#d99a12" stroke-width="1.2"/></g>
  </g>
 </g>
 <g class="extra x-brilho" fill="#ffe45c"><path d="M30 60 l3 9 9 3 -9 3 -3 9 -3 -9 -9 -3 9 -3z"/><path d="M206 52 l2.4 7 7 2.4 -7 2.4 -2.4 7 -2.4 -7 -7 -2.4 7 -2.4z"/><path d="M214 170 l2 6 6 2 -6 2 -2 6 -2 -6 -6 -2 6 -2z"/></g>
 <g class="extra x-confete"><rect x="30" y="40" width="8" height="4" fill="#ff5e45" transform="rotate(30 34 42)"/><rect x="200" y="30" width="8" height="4" fill="#3fc6f0" transform="rotate(-20 204 32)"/><rect x="60" y="20" width="6" height="6" fill="#7df5b8"/><rect x="180" y="80" width="8" height="4" fill="#c79bff" transform="rotate(50 184 82)"/><circle cx="214" cy="110" r="3.5" fill="#ffc23d"/><circle cx="24" cy="110" r="3.5" fill="#ff6f8e"/></g>
 <g class="extra x-nuvem"><path d="M150 26 a10 10 0 0 1 18 -6 a12 12 0 0 1 22 4 a9 9 0 0 1 4 16 h-40 a9 9 0 0 1 -4 -14z" fill="#a9b6d9"/><path d="M160 44 l-2 7 M172 44 l-2 7 M184 44 l-2 7" stroke="#7fd3ff" stroke-width="2.4" stroke-linecap="round"/></g>
 <g class="extra x-exclama" fill="#ffe45c"><rect x="190" y="30" width="8" height="24" rx="4"/><circle cx="194" cy="62" r="4.5"/></g>
 <g class="extra x-pensa" fill="#dbe8ff"><circle cx="168" cy="62" r="4"/><circle cx="182" cy="46" r="6"/><ellipse cx="204" cy="24" rx="20" ry="13"/><text x="204" y="29" text-anchor="middle" font-size="14" font-weight="800" fill="#13468f" font-family="Lexend">abc</text></g>
 <text class="extra x-interroga" x="192" y="62" font-size="44" font-weight="800" fill="#ffe45c" font-family="Lexend">?</text>
 <g class="extra x-estrelas" fill="#ffe45c"><path d="M120 6 l4 10 10 1 -8 7 3 10 -9 -6 -9 6 3 -10 -8 -7 10 -1z"/><path d="M196 92 l3 8 8 1 -6 5 2 8 -7 -4 -7 4 2 -8 -6 -5 8 -1z"/><path d="M44 92 l3 8 8 1 -6 5 2 8 -7 -4 -7 4 2 -8 -6 -5 8 -1z"/></g>
 <g class="extra x-zzz" fill="#dbe8ff" font-family="Lexend" font-weight="800"><text x="170" y="60" font-size="18">z</text><text x="184" y="44" font-size="22">z</text><text x="200" y="26" font-size="28">Z</text></g>
</svg>`;
function olhoF(cx, clip, d, u) {
  return `<g><ellipse class="olho" cx="${cx}" cy="118" rx="19" ry="22"/>
   <g clip-path="url(#${clip})">
    <g class="iris"><circle cx="${cx + 2}" cy="120" r="11.5" fill="url(#gIris${u})"/><circle cx="${cx + 2}" cy="120" r="6" fill="#050b22"/>
     <circle cx="${cx + 6}" cy="114" r="3.6" fill="#fff"/><circle cx="${cx - 1}" cy="125" r="1.6" fill="#fff" opacity=".9"/></g>
    <ellipse class="tampa sup ${d}" cx="${cx}" cy="72" rx="28" ry="26"/>
    <ellipse class="tampa inf ${d}" cx="${cx}" cy="164" rx="28" ry="24"/>
   </g>
</g>`;
}

// ---------- desenho de lado, nadando (viewBox 260×200) ----------
const LADO = (u) => `<svg class="pl" viewBox="0 0 260 200" aria-hidden="true">${defs(u)}
 <g class="nado">
  <g class="cauda"><path fill="url(#gBarb${u})" d="M74 100 C56 76 38 64 16 62 C28 84 28 116 16 138 C38 136 56 124 74 100 Z"/><path d="M68 100 L26 76 M68 100 L22 100 M68 100 L26 124" stroke="#fff" stroke-opacity=".3" stroke-width="1.8" stroke-linecap="round"/></g>
  <g class="dorsal"><path fill="url(#gBarb${u})" d="M106 54 C118 18 162 16 180 54 Z"/></g>
  <path fill="url(#gBarb${u})" d="M120 146 C126 170 150 172 158 148 Z"/>
  <g class="tronco">
   <ellipse cx="142" cy="100" rx="76" ry="54" fill="url(#gCorpo${u})"/>
   <g clip-path="url(#cCorpoL${u})"><path class="escamas" d="${escamas(142, 100, 76, 54)}"/><ellipse cx="142" cy="160" rx="90" ry="26" fill="#000" opacity=".15" filter="url(#fDesfoque${u})"/></g>
   <path d="M90 124 C120 154 186 156 214 120 C192 140 120 142 90 124 Z" fill="url(#gBarriga${u})"/>
   <ellipse cx="128" cy="62" rx="30" ry="9" fill="#fff" opacity=".45" transform="rotate(-8 128 62)" filter="url(#fSuave${u})"/>
   <ellipse class="bochecha" cx="196" cy="114" rx="9" ry="5.5"/>
   <g><ellipse class="olho" cx="184" cy="86" rx="16" ry="18"/>
    <g clip-path="url(#cOlhoL${u})"><g class="iris"><circle cx="188" cy="88" r="9.5" fill="url(#gIris${u})"/><circle cx="189" cy="88" r="5" fill="#050b22"/><circle cx="192" cy="83" r="3" fill="#fff"/></g>
     <g class="lado"><ellipse class="tampa sup" cx="184" cy="46" rx="24" ry="22"/><ellipse class="tampa inf" cx="184" cy="124" rx="24" ry="20"/></g></g></g>
   <path class="sobr e" d="M170 62 Q186 54 200 62"/>
   <g>
    <path class="boca m-sorriso m-orgulho m-pensa" d="M206 114 Q214 120 220 112"/>
    <g class="boca m-aberta m-grande cheia"><path d="M204 110 Q214 128 222 108 Q214 112 204 110 Z"/></g>
    <path class="boca m-triste m-torta" d="M206 120 Q213 112 220 118"/>
    <ellipse class="boca m-o m-sono cheia" cx="214" cy="114" rx="5" ry="6"/>
   </g>
  </g>
  <g class="peitL"><path fill="url(#gBarb${u})" d="M150 112 C132 112 124 130 134 140 C146 138 154 128 154 116 Z"/></g>
  <g class="acc a-lenco-vermelho"><path d="M100 52 C92 80 92 120 100 148 L114 150 C106 120 106 80 114 50 Z" fill="#e63946"/><path d="M104 140 L92 166 L110 158 Z" fill="#c22d39"/></g>
  <g class="acc a-lenco-evans"><path d="M100 52 C92 80 92 120 100 148 L114 150 C106 120 106 80 114 50 Z" fill="url(#gEvans${u})"/><path d="M104 140 L92 166 L110 158 Z" fill="#ff5e45"/></g>
  <g class="acc a-lenco-curso"><path d="M100 52 C92 80 92 120 100 148 L114 150 C106 120 106 80 114 50 Z" fill="url(#gCurso${u})"/><path d="M104 140 L92 166 L110 158 Z" fill="var(--c3)"/></g>
  <g class="acc a-boina" transform="rotate(12 170 44)"><ellipse cx="170" cy="44" rx="36" ry="11" fill="#1b2a5c"/><rect x="167" y="28" width="6" height="10" rx="3" fill="#1b2a5c"/></g>
  <g class="acc a-fone"><path d="M150 70 C150 30 206 30 206 62" fill="none" stroke="#1b2a5c" stroke-width="8" stroke-linecap="round"/><rect x="138" y="62" width="22" height="34" rx="10" fill="#1b2a5c"/><rect x="142" y="68" width="9" height="22" rx="4.5" fill="#ff6b4a"/></g>
  <g class="acc a-capelo">
   <path d="M150 44 L150 58 Q172 68 194 58 L194 44 Z" fill="url(#gCapBase${u})"/>
   <path d="M130 40 L172 22 L214 40 L172 58 Z" fill="#0f1a3d"/>
   <path d="M130 37 L172 19 L214 37 L172 55 Z" fill="url(#gCapTopo${u})"/>
   <circle cx="172" cy="37" r="3.4" fill="#ffc23d"/>
   <g class="borla l"><path d="M172 37 L208 42 L208 64" fill="none" stroke="#ffc23d" stroke-width="2.4"/><path d="M203 62 h10 l3 14 q-8 4 -16 0 z" fill="#ffc23d"/></g>
  </g>
 </g>
</svg>`;



// um Plouf pronto: Plouf.html({ exp, acc, vista: "frente" | "lado" | "duas", cls })
function html({ exp = "normal", acc = "capelo", curso = "", vista = "frente", cls = "" } = {}) {
  const u = "pf" + (++N);
  const svg = vista === "lado" ? LADO(u) : vista === "duas" ? `<span class="duas"><span class="v vf">${FRENTE(u + "a")}</span><span class="v vl">${LADO(u + "b")}</span></span>` : FRENTE(u);
  return `<span class="plouf ${cls}" data-exp="${exp}" data-acc="${acc}"${curso ? ` data-curso="${curso}"` : ""}>${svg}</span>`;
}
// olhos: deslocamento das pupilas em px (≈ -5 a 5), em todos os Ploufs da tela (ou só em um elemento)
function olhar(x, y, el = document.body) { el.style.setProperty("--ix", x + "px"); el.style.setProperty("--iy", y + "px"); }
// pisca sozinho de vez em quando
function piscar() {
  document.body.classList.add("pisca"); setTimeout(() => document.body.classList.remove("pisca"), 150);
  setTimeout(piscar, 2200 + Math.random() * 3200);
}
setTimeout(piscar, 1500);

// ---------- festa do mar: bichinhos vivos caindo por cima da lição ----------
const COR = ["#ff8a5c", "#ffc23d", "#ff6f8e", "#c79bff", "#7fd0ff", "#7df5b8"];
const anima = (v, dur, extra = "") => `<animateTransform attributeName="transform" type="rotate" values="${v}" dur="${dur}s" repeatCount="indefinite" ${extra}/>`;
const cara = (x, y, s = 1) => `<g transform="translate(${x} ${y}) scale(${s})"><path d="M-6 0 q2 -3 4 0 M2 0 q2 -3 4 0" stroke="#13204a" stroke-width="1.8" fill="none" stroke-linecap="round"/><path d="M-3 3 q3 4 6 0 z" fill="#13204a"/><circle cx="-7" cy="3" r="1.6" fill="#ff4f7a" opacity=".55"/><circle cx="7" cy="3" r="1.6" fill="#ff4f7a" opacity=".55"/></g>`;
const brilho = (x, y, d) => `<path d="M${x} ${y - 4} l1 3 3 1 -3 1 -1 3 -1 -3 -3 -1 3 -1z" fill="#fff59a"><animate attributeName="opacity" values="0;1;0" dur="${d}s" repeatCount="indefinite"/></path>`;
function estrela(c) { let d = ""; for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, r = i % 2 ? 7.5 : 17; d += (i ? "L" : "M") + (22 + r * Math.cos(a)).toFixed(1) + " " + (23 + r * Math.sin(a)).toFixed(1); }
  return `<svg viewBox="0 0 44 46"><g>${anima("-16 22 23;16 22 23;-16 22 23", .7)}<path d="${d}Z" fill="${c}" stroke="#00000026" stroke-width="2.4" stroke-linejoin="round"/>${cara(22, 23, .95)}</g>${brilho(5, 8, .9)}${brilho(39, 10, 1.2)}</svg>`; }
const lula = (c) => `<svg viewBox="0 0 48 52"><g>${anima("-8 24 20;8 24 20;-8 24 20", .8)}
  <path d="M6 16 q-4 -8 2 -12" stroke="${c}" stroke-width="3" fill="none" stroke-linecap="round">${anima("0 8 16;-25 8 16;0 8 16", .4)}</path>
  <path d="M42 16 q4 -8 -2 -12" stroke="${c}" stroke-width="3" fill="none" stroke-linecap="round">${anima("0 40 16;25 40 16;0 40 16", .4)}</path>
  <path d="M24 3 C33 7 35 18 31 27 L17 27 C13 18 15 7 24 3Z" fill="${c}"/>${cara(24, 17, .95)}
  <path stroke="${c}" stroke-width="2.8" fill="none" stroke-linecap="round" d="M18 27 q-3 7 1 15 M22 27 q-1 8 0 16 M26 27 q1 8 0 16 M30 27 q3 7 -1 15"><animate attributeName="d" values="M18 27 q-3 7 1 15 M22 27 q-1 8 0 16 M26 27 q1 8 0 16 M30 27 q3 7 -1 15;M18 27 q3 7 -1 15 M22 27 q2 8 -1 16 M26 27 q-2 8 1 16 M30 27 q-3 7 1 15;M18 27 q-3 7 1 15 M22 27 q-1 8 0 16 M26 27 q1 8 0 16 M30 27 q3 7 -1 15" dur=".6s" repeatCount="indefinite"/></path></g>${brilho(6, 40, 1)}</svg>`;
const peixinho = (c) => `<svg viewBox="0 0 48 34"><g>${anima("-10 26 17;10 26 17;-10 26 17", .9)}
  <path d="M9 17 L1 7 L1 27 Z" fill="${c}">${anima("-22 9 17;22 9 17;-22 9 17", .28)}</path>
  <ellipse cx="26" cy="17" rx="17" ry="12" fill="${c}"/><path d="M20 6 q6 -6 12 0" fill="${c}"/>
  <path d="M30 13 q2 -3 4 0" stroke="#13204a" stroke-width="1.8" fill="none" stroke-linecap="round"/><path d="M33 19 q3 4 6 0 z" fill="#13204a"/><circle cx="29" cy="20" r="1.6" fill="#ff4f7a" opacity=".55"/></g></svg>`;
const concha = (c) => `<svg viewBox="0 0 44 44"><g>${anima("-10 22 30;10 22 30;-10 22 30", .8)}
  <path d="M6 30 Q22 44 38 30 Z" fill="${c}"/><circle cx="22" cy="29" r="4.5" fill="#fff6e8"><animate attributeName="r" values="4.5;5.2;4.5" dur=".6s" repeatCount="indefinite"/></circle>
  <g>${anima("0 22 30;-28 22 30;0 22 30", .6)}<path d="M22 30 L6 30 C8 14 36 14 38 30 Z" fill="${c}"/><path d="M22 30 L12 18 M22 30 L18 15 M22 30 L26 15 M22 30 L32 18" stroke="#fff7" stroke-width="1.8" stroke-linecap="round"/></g>
  ${cara(22, 37, .8)}</g>${brilho(40, 12, .9)}</svg>`;
const aguaviva = (c) => `<svg viewBox="0 0 44 52"><g><animateTransform attributeName="transform" type="translate" values="0 0;0 -4;0 0" dur=".6s" repeatCount="indefinite"/>
  <path d="M5 20 C5 4 39 4 39 20 Q35 24 31 20 Q27 24 22 20 Q17 24 13 20 Q9 24 5 20Z" fill="${c}" opacity=".92"><animate attributeName="d" values="M5 20 C5 4 39 4 39 20 Q35 24 31 20 Q27 24 22 20 Q17 24 13 20 Q9 24 5 20Z;M3 20 C3 7 41 7 41 20 Q37 24 32 20 Q27 24 22 20 Q17 24 12 20 Q7 24 3 20Z;M5 20 C5 4 39 4 39 20 Q35 24 31 20 Q27 24 22 20 Q17 24 13 20 Q9 24 5 20Z" dur=".6s" repeatCount="indefinite"/></path>
  ${cara(22, 14, .9)}
  <path stroke="${c}" stroke-width="2.2" fill="none" stroke-linecap="round" opacity=".85" d="M11 22 q-3 9 1 18 M18 23 q-2 11 1 22 M26 23 q2 11 -1 22 M33 22 q3 9 -1 18"><animate attributeName="d" values="M11 22 q-3 9 1 18 M18 23 q-2 11 1 22 M26 23 q2 11 -1 22 M33 22 q3 9 -1 18;M11 22 q3 9 -1 18 M18 23 q2 11 -1 22 M26 23 q-2 11 1 22 M33 22 q-3 9 1 18;M11 22 q-3 9 1 18 M18 23 q-2 11 1 22 M26 23 q2 11 -1 22 M33 22 q3 9 -1 18" dur=".7s" repeatCount="indefinite"/></path></g></svg>`;
const bolha = () => `<svg viewBox="0 0 30 30"><circle cx="15" cy="15" r="12" fill="#ffffff22" stroke="#ffffffcc" stroke-width="2"><animate attributeName="r" values="11;13;11" dur=".8s" repeatCount="indefinite"/></circle><circle cx="10" cy="10" r="3" fill="#fff"/></svg>`;
const BICHOS = [estrela, estrela, lula, lula, peixinho, concha, aguaviva, bolha];
function festaDoMar(n = 24, area = null) {
  if (matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  const r = area ? area.getBoundingClientRect() : { left: 0, width: innerWidth };
  for (let i = 0; i < n; i++) {
    const m = document.createElement("i"), t = 30 + Math.random() * 28;
    m.className = "mar";
    m.innerHTML = `<span style="animation-delay:${-Math.random() * 1.6}s">${BICHOS[Math.random() * BICHOS.length | 0](COR[Math.random() * COR.length | 0])}</span>`;
    m.style.cssText = `left:${r.left + Math.random() * (r.width - t)}px;width:${t}px;--dx:${(Math.random() - .5) * 120}px;--r:${Math.random() * 360 - 180}deg;animation-duration:${2.6 + Math.random() * 2.2}s;animation-delay:${Math.random() * .8}s`;
    document.body.appendChild(m); setTimeout(() => m.remove(), 6500);
  }
}
return { html, olhar, festaDoMar };
})();

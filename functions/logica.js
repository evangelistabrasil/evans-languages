// Evans Languages — regras puras do servidor (sem Firebase), usadas pelo index.js e pelos testes.
// Made by Evangelista PS
"use strict";
const agora = () => new Date();
const iso = d => new Date(d).toISOString();
const valido = f => !!f && (f.tipo === "vitalicio" || (f.tipo === "anual" && !!f.ate && new Date(f.ate) > agora()));
const limparEmail = e => String(e || "").trim().toLowerCase();
const emailOk = e => /^[^\s@]{1,64}@[^\s@]{1,190}\.[^\s@]{2,}$/.test(e);
const umAno = d => { const x = new Date(d); x.setFullYear(x.getFullYear() + 1); return x.toISOString(); };

// junta dois direitos e fica com o melhor (vitalício ganha; entre anuais, a data mais longe)
function melhor(a, b) {
  if (!valido(a)) return valido(b) ? b : null;
  if (!valido(b)) return a;
  if (a.tipo === "vitalicio") return a;
  if (b.tipo === "vitalicio") return b;
  return new Date(a.ate) >= new Date(b.ate) ? a : b;
}

// relatório de progresso de um aluno a partir do documento /alunos/{uid}
const CURSOS = { estado: "Francês", estado_en: "Inglês (antigo)", estado_en2: "Inglês", estado_es: "Espanhol", estado_de: "Alemão", estado_pt: "Português" };
function resumoAluno(d) {
  const cursos = [];
  let ultimoDia = null, dias30 = 0;
  const limite30 = new Date(Date.now() - 30 * 864e5).toISOString().slice(0, 10);
  Object.keys(CURSOS).forEach(campo => {
    if (!d[campo]) return;
    let s; try { s = JSON.parse(d[campo]); } catch (e) { return; }
    const prog = Object.values(s.prog || {});
    const feitas = prog.filter(p => p && p.feita).length;
    const notas = prog.map(p => (p && p.melhor) || 0).filter(n => n > 0);
    const media = notas.length ? Math.round(notas.reduce((a, b) => a + b, 0) / notas.length) : null;
    const diasC = (s.dias || []);
    diasC.forEach(x => { if (!ultimoDia || x > ultimoDia) ultimoDia = x; });
    dias30 = Math.max(dias30, diasC.filter(x => x >= limite30).length);
    cursos.push({ curso: CURSOS[campo], licoesFeitas: feitas, media, abaixoDe60: notas.filter(n => n < 60).length });
  });
  const ultimo = d.atualizado ? iso(d.atualizado) : (ultimoDia ? ultimoDia + "T12:00:00Z" : null);
  const diasSem = ultimo ? Math.floor((Date.now() - new Date(ultimo)) / 864e5) : null;
  const medias = cursos.map(c => c.media).filter(m => m !== null);
  const mediaGeral = medias.length ? Math.round(medias.reduce((a, b) => a + b, 0) / medias.length) : null;
  let diagnostico = "Em dia";
  if (!ultimo) diagnostico = "Ainda não começou";
  else if (diasSem >= 14) diagnostico = "Inativo há " + diasSem + " dias";
  else if (mediaGeral !== null && mediaGeral < 60) diagnostico = "Precisa de reforço (média abaixo de 60)";
  else if (mediaGeral !== null && mediaGeral >= 90) diagnostico = "Ótimo desempenho";
  return { ultimoAcesso: ultimo, diasEstudo30: dias30, mediaGeral, cursos, diagnostico };
}

const listaEmails = v => (Array.isArray(v) ? v : String(v || "").split(/[\s,;]+/)).map(limparEmail).filter(emailOk).filter((e, i, a) => a.indexOf(e) === i);

// ---------------------------------------------------------------- ligas semanais
// A semana vai de segunda 00:00 a domingo 23:59 no horário de Brasília (UTC-3).
const LIGAS = ["Bronze", "Prata", "Ouro", "Rubi", "Diamante"];
const BRT = 3 * 3600e3;
const diaDe = (d = agora()) => new Date(new Date(d).getTime() - BRT).toISOString().slice(0, 10);
function semanaDe(d = agora()) {
  const t = new Date(new Date(d).getTime() - BRT);                     // "relógio" de Brasília
  const dow = (t.getUTCDay() + 6) % 7;                                  // 0 = segunda
  const seg = new Date(Date.UTC(t.getUTCFullYear(), t.getUTCMonth(), t.getUTCDate() - dow));
  return { chave: seg.toISOString().slice(0, 10), fim: new Date(seg.getTime() + 7 * 864e5 + BRT).toISOString() };
}
// zonas do grupo: quantos sobem e quantos descem
function zonas(n, liga) {
  const sobem = liga >= LIGAS.length - 1 ? 0 : n <= 3 ? 1 : Math.min(7, Math.ceil(n / 4));
  const descem = liga <= 0 ? 0 : n >= 10 ? 5 : 0;
  return { sobem, descem };
}
const PTS_SUBIR = 50;          // precisa de pelo menos 50 pontos na semana para subir
// ordena o grupo: mais pontos primeiro; empate fica com quem chegou antes a essa pontuação
function ordenar(membros) {
  return Object.entries(membros || {}).map(([uid, m]) => Object.assign({ uid }, m))
    .sort((a, b) => (b.p || 0) - (a.p || 0) || String(a.t || "").localeCompare(String(b.t || "")) || a.uid.localeCompare(b.uid));
}
// resultado da semana de um aluno: posição e nova liga
function resultado(membros, liga, uid) {
  const lista = ordenar(membros), n = lista.length, i = lista.findIndex(m => m.uid === uid);
  if (i < 0) return { posicao: null, liga, mudou: 0 };
  const { sobem, descem } = zonas(n, liga), p = lista[i].p || 0;
  let nova = liga;
  if (i < sobem && p >= PTS_SUBIR) nova = liga + 1;
  else if (liga > 0 && (p === 0 || (descem && i >= n - descem))) nova = liga - 1;
  return { posicao: i + 1, de: n, pontos: p, liga: nova, mudou: nova - liga };
}

// conquistas (medalhas) a partir das estatísticas do perfil das ligas
const CONQUISTAS = [
  ["seq7", p => (p.maxSeq || 0) >= 7], ["seq30", p => (p.maxSeq || 0) >= 30], ["seq100", p => (p.maxSeq || 0) >= 100],
  ["liga1", p => (p.maiorLiga || 0) >= 1], ["liga2", p => (p.maiorLiga || 0) >= 2], ["liga3", p => (p.maiorLiga || 0) >= 3], ["liga4", p => (p.maiorLiga || 0) >= 4],
  ["podio", p => (p.podios || 0) >= 1], ["vitoria", p => (p.vitorias || 0) >= 1], ["vitoria5", p => (p.vitorias || 0) >= 5],
  ["semana1000", p => (p.recordeSemana || 0) >= 1000], ["semana5000", p => (p.recordeSemana || 0) >= 5000],
  ["amigos1", p => (p.amigos || []).length >= 1], ["amigos5", p => (p.amigos || []).length >= 5], ["premio", p => (p.premios || 0) >= 1]
];
const conquistas = p => CONQUISTAS.filter(([, f]) => f(p || {})).map(([id]) => id);

module.exports = { agora, iso, valido, limparEmail, emailOk, umAno, melhor, CURSOS, resumoAluno, listaEmails, LIGAS, diaDe, semanaDe, zonas, ordenar, resultado, PTS_SUBIR, conquistas };

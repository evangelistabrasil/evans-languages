// Evans Languages — servidor (Firebase Functions)
// Uma regra única de acesso aos níveis B1–C2, que junta todas as origens:
//   • compra no Google Play (individual, família, upgrade, convênio)
//   • membro de uma família (o titular convida pelo e-mail)
//   • aluno de uma turma de instituição (faculdade, escola, ONG, empresa)
//   • presente do administrador (liberado pelo e-mail no painel)
// O resultado fica em /direitos/{uid}: o aluno só lê; só estas funções escrevem.
// Made by Evangelista PS
const { onCall, HttpsError } = require("firebase-functions/v2/https");
const { initializeApp } = require("firebase-admin/app");
const { getFirestore, FieldValue } = require("firebase-admin/firestore");
const { getAuth } = require("firebase-admin/auth");
const { androidpublisher, auth } = require("@googleapis/androidpublisher");
const { getMessaging } = require("firebase-admin/messaging");
const { onSchedule } = require("firebase-functions/v2/scheduler");
const { textoPush } = require("./avisos");
const crypto = require("crypto");

initializeApp();
const REGIAO = { region: "southamerica-east1", maxInstances: 5 };
const PACOTE = "com.evangelistapsilva.evans";
// quem pode criar instituições e convênios no painel
const ADMINS = ["evangelistaps@gmail.com"];
const MAX_MEMBROS = 4;                     // família = titular + 4 pessoas
const DIAS_TROCA = 30;                      // o titular pode remover alguém só 1 vez a cada 30 dias
const ATIVOS = ["SUBSCRIPTION_STATE_ACTIVE", "SUBSCRIPTION_STATE_IN_GRACE_PERIOD"];

// produtos do Google Play (os mesmos IDs ficam em www/config.js e loja-play/produtos.py)
const PRODUTOS = {
  vitalicio:                 { id: "evangelista_premium_b1_c2",       loja: "inapp", plano: "vitalicio" },
  anual:                     { id: "evans_premium_anual",             loja: "subs",  plano: "anual" },
  familia_vitalicio:         { id: "evans_familia_vitalicio",         loja: "inapp", plano: "vitalicio", familia: true },
  familia_anual:             { id: "evans_familia_anual",             loja: "subs",  plano: "anual",     familia: true },
  upgrade_familia_vitalicio: { id: "evans_upgrade_familia_vitalicio", loja: "inapp", plano: "vitalicio", familia: true, upgrade: true },
  upgrade_familia_anual:     { id: "evans_upgrade_familia_anual",     loja: "inapp", plano: "anual",     familia: true, upgrade: true },
  convenio_vitalicio:        { id: "evans_convenio_vitalicio",        loja: "inapp", plano: "vitalicio", convenio: true },
  convenio_anual:            { id: "evans_convenio_anual",            loja: "subs",  plano: "anual",     convenio: true }
};

const db = () => getFirestore();
const { agora, iso, valido, limparEmail, emailOk, umAno, melhor, resumoAluno, listaEmails, LIGAS, diaDe, semanaDe, zonas, ordenar, resultado, conquistas } = require("./logica");
function exigirConta(req) {
  if (!req.auth) throw new HttpsError("unauthenticated", "Entre na sua conta primeiro.");
  const email = limparEmail(req.auth.token.email);
  const verificado = req.auth.token.email_verified === true;
  return { uid: req.auth.uid, email, verificado };
}
function exigirVerificado(req) {
  const c = exigirConta(req);
  if (!c.verificado || !c.email) throw new HttpsError("permission-denied", "Confirme o seu e-mail primeiro.");
  return c;
}
const ehAdmin = c => c.verificado && ADMINS.includes(c.email);

// ---------------------------------------------------------------- Google Play
let api = null;
const play = () => api || (api = androidpublisher({
  version: "v3",
  auth: new auth.GoogleAuth({ scopes: ["https://www.googleapis.com/auth/androidpublisher"] })
}));

async function conferir(prod, token) {
  try {
    if (prod.loja === "inapp") {
      const r = await play().purchases.products.get({ packageName: PACOTE, productId: prod.id, token });
      if (r.data.purchaseState !== 0) return null;          // 0 = comprado (1 = cancelado, 2 = pendente)
      return { tipo: prod.plano, ate: prod.plano === "anual" ? umAno(Number(r.data.purchaseTimeMillis) || Date.now()) : null };
    }
    const r = await play().purchases.subscriptionsv2.get({ packageName: PACOTE, token });
    const item = (r.data.lineItems || []).find(l => l.productId === prod.id);
    if (!item || !ATIVOS.includes(r.data.subscriptionState)) return null;
    return { tipo: "anual", ate: item.expiryTime };          // data real de vencimento, vinda do Google
  } catch (e) {
    console.warn("play", prod.id, e.code || "", e.message);
    if (e.code === 401 || e.code === 403) throw new HttpsError("internal", "Sem permissão para consultar o Google Play.");
    return null;
  }
}

// ---------------------------------------------------------------- regra única de acesso
// Lê todas as origens do aluno e grava o resultado em /direitos/{uid}.
async function recalcular(uid, email, verificado) {
  const base = db();
  const [fSnap, dSnap, famSnap] = await Promise.all([
    base.doc(`fontes/${uid}`).get(), base.doc(`direitos/${uid}`).get(), base.doc(`familias/${uid}`).get()]);
  const fontes = fSnap.exists ? fSnap.data() : {};
  const antigo = dSnap.exists ? dSnap.data() : {};
  const opcoes = [];

  // compra própria no Google Play (contas antigas: o direito gravado antes desta versão vale como compra)
  let compra = fontes.play || null;
  if (!fSnap.exists && antigo.tipo && !antigo.origem) compra = { tipo: antigo.tipo, ate: antigo.ate || null };
  if (valido(compra)) opcoes.push({ tipo: compra.tipo, ate: compra.ate || null, origem: "play" });
  // prêmio das ligas (1º lugar da semana)
  if (valido(fontes.premio)) opcoes.push({ tipo: "anual", ate: fontes.premio.ate, origem: "premio" });

  // só com e-mail confirmado: família e instituição são ligadas pelo e-mail
  if (verificado && email) {
    const pres = await base.doc(`presentes/${email}`).get();
    if (pres.exists) { const p = pres.data(); if (p.ativo !== false && valido(p)) opcoes.push({ tipo: p.tipo, ate: p.ate || null, origem: "presente" }); }

    const fams = await base.collection("familias").where("membros", "array-contains", email).get();
    fams.forEach(f => { const d = f.data(); if (valido(d)) opcoes.push({ tipo: d.tipo, ate: d.ate || null, origem: "familia", familiaDe: d.titularNome || "" }); });

    const turmas = await base.collection("turmas").where("alunos", "array-contains", email).get();
    const insts = {};
    for (const t of turmas.docs) {
      const td = t.data();
      if (!insts[td.instituicaoId]) { const i = await base.doc(`instituicoes/${td.instituicaoId}`).get(); insts[td.instituicaoId] = i.exists ? i.data() : null; }
      const inst = insts[td.instituicaoId];
      if (inst && inst.ativa !== false && inst.ate && new Date(inst.ate) > agora()) {
        opcoes.push({ tipo: "anual", ate: inst.ate, origem: "instituicao", instituicao: inst.nome || "", turma: td.nome || "" });
      }
    }
  }

  let final = null;
  opcoes.forEach(o => { final = melhor(final, o); });
  const fam = famSnap.exists ? famSnap.data() : null;
  const doc = {
    tipo: final ? final.tipo : null,
    ate: final ? final.ate : null,
    origem: final ? final.origem : null,
    familiaDe: final && final.familiaDe ? final.familiaDe : null,
    instituicao: final && final.instituicao ? final.instituicao : null,
    turma: final && final.turma ? final.turma : null,
    // o aluno de turma vê que a instituição acompanha o progresso dele
    acompanhadoPor: opcoes.filter(o => o.origem === "instituicao").map(o => o.instituicao).filter((v, i, a) => a.indexOf(v) === i),
    titularFamilia: !!(fam && valido(fam)),
    convenio: antigo.convenio || null,
    atualizado: iso(agora())
  };
  await base.doc(`direitos/${uid}`).set(doc);
  return doc;
}
async function recalcularPorEmail(email) {
  try { const u = await getAuth().getUserByEmail(email); await recalcular(u.uid, limparEmail(u.email), !!u.emailVerified); }
  catch (e) { /* ainda não tem conta: o acesso é calculado quando ela entrar */ }
}

// ---------------------------------------------------------------- compras
exports.verificarCompra = onCall(REGIAO, async req => {
  const c = exigirConta(req);
  const { tipo, token } = req.data || {};
  const prod = PRODUTOS[tipo];
  if (!prod || typeof token !== "string" || token.length < 10 || token.length > 4096) throw new HttpsError("invalid-argument", "Compra inválida.");
  const direito = await conferir(prod, token);
  if (!direito) throw new HttpsError("failed-precondition", "O Google Play não confirmou esta compra.");

  const base = db(), uid = c.uid;
  const hash = crypto.createHash("sha256").update(token).digest("hex");
  const refCompra = base.doc(`compras/${hash}`), refFontes = base.doc(`fontes/${uid}`), refDir = base.doc(`direitos/${uid}`), refFam = base.doc(`familias/${uid}`);

  await base.runTransaction(async tx => {
    const [compra, fontes, dir, fam] = await Promise.all([tx.get(refCompra), tx.get(refFontes), tx.get(refDir), tx.get(refFam)]);
    // uma compra só pode liberar UMA conta do Evans
    if (compra.exists && compra.data().uid !== uid) throw new HttpsError("permission-denied", "Esta compra já está ligada a outra conta do Evans Languages.");
    const f = fontes.exists ? fontes.data() : {};
    const d = dir.exists ? dir.data() : {};
    // direito gravado pela versão antiga (antes de existir /fontes) conta como compra própria
    let play = f.play || (!fontes.exists && d.tipo && !d.origem ? { tipo: d.tipo, ate: d.ate || null } : null);

    if (prod.upgrade) {
      // o upgrade transforma o plano individual que a pessoa já tem em plano família, com a mesma validade
      if (compra.exists) return;                               // já usado nesta conta: nada muda
      if (!valido(play) || play.tipo !== prod.plano) throw new HttpsError("failed-precondition", "O upgrade precisa de um plano individual " + (prod.plano === "anual" ? "anual" : "vitalício") + " ativo nesta conta.");
      direito.ate = play.ate || null;
    } else {
      play = melhor(play, direito);
    }
    tx.set(refCompra, { uid, tipo, em: iso(agora()) });
    tx.set(refFontes, { play: play ? { tipo: play.tipo, ate: play.ate || null } : null, atualizado: iso(agora()) }, { merge: true });
    if (prod.familia) {
      const atual = fam.exists ? fam.data() : {};
      const nova = melhor(valido(atual) ? { tipo: atual.tipo, ate: atual.ate || null } : null, { tipo: direito.tipo, ate: direito.ate || null });
      tx.set(refFam, {
        titularUid: uid, titularEmail: c.email, titularNome: (req.auth.token.name || c.email.split("@")[0] || "").slice(0, 80),
        tipo: nova.tipo, ate: nova.ate || null, membros: atual.membros || [], desde: atual.desde || {},
        ultimaRemocao: atual.ultimaRemocao || null, criada: atual.criada || iso(agora()), atualizado: iso(agora())
      });
    }
  });
  const resultado = await recalcular(uid, c.email, c.verificado);
  // quem já estava na família ganha a nova validade também
  if (prod.familia) { const f = await refFam.get(); for (const m of (f.data().membros || [])) await recalcularPorEmail(m); }
  return resultado;
});

// o app e o site chamam ao entrar: junta todas as origens e devolve o acesso atual
exports.meuAcesso = onCall(REGIAO, async req => {
  const c = exigirConta(req);
  return recalcular(c.uid, c.email, c.verificado);
});

// ---------------------------------------------------------------- família
exports.familia = onCall(REGIAO, async req => {
  const c = exigirVerificado(req);
  const { acao } = req.data || {};
  const ref = db().doc(`familias/${c.uid}`);
  const snap = await ref.get();
  const fam = snap.exists ? snap.data() : null;
  if (!fam || !valido(fam)) throw new HttpsError("failed-precondition", "Esta conta não tem um plano Família ativo.");
  const resumo = f => ({ tipo: f.tipo, ate: f.ate || null, membros: f.membros || [], max: MAX_MEMBROS,
    podeRemoverEm: f.ultimaRemocao ? iso(new Date(f.ultimaRemocao).getTime() + DIAS_TROCA * 864e5) : null });
  if (acao === "ver") return resumo(fam);

  const email = limparEmail((req.data || {}).email);
  if (!emailOk(email)) throw new HttpsError("invalid-argument", "E-mail inválido.");
  const membros = fam.membros || [];

  if (acao === "adicionar") {
    if (email === c.email) throw new HttpsError("invalid-argument", "Você já é o titular da família.");
    if (membros.includes(email)) return resumo(fam);
    if (membros.length >= MAX_MEMBROS) throw new HttpsError("resource-exhausted", `A família já tem ${MAX_MEMBROS} pessoas além de você.`);
    const desde = Object.assign({}, fam.desde, { [email]: iso(agora()) });
    await ref.update({ membros: FieldValue.arrayUnion(email), desde, atualizado: iso(agora()) });
    await recalcularPorEmail(email);
    return resumo(Object.assign({}, fam, { membros: [...membros, email] }));
  }
  if (acao === "remover") {
    if (!membros.includes(email)) return resumo(fam);
    if (fam.ultimaRemocao && agora() - new Date(fam.ultimaRemocao) < DIAS_TROCA * 864e5) {
      throw new HttpsError("failed-precondition", `Você só pode remover alguém da família uma vez a cada ${DIAS_TROCA} dias.`);
    }
    const desde = Object.assign({}, fam.desde); delete desde[email];
    const quando = iso(agora());
    await ref.update({ membros: FieldValue.arrayRemove(email), desde, ultimaRemocao: quando, atualizado: quando });
    await recalcularPorEmail(email);
    return resumo(Object.assign({}, fam, { membros: membros.filter(m => m !== email), ultimaRemocao: quando }));
  }
  throw new HttpsError("invalid-argument", "Ação desconhecida.");
});

// ---------------------------------------------------------------- convênio (desconto para alunos/funcionários de instituições conveniadas)
exports.usarConvenio = onCall(REGIAO, async req => {
  const c = exigirVerificado(req);
  const codigo = String((req.data || {}).codigo || "").trim().toUpperCase().replace(/[^A-Z0-9-]/g, "").slice(0, 40);
  if (!codigo) throw new HttpsError("invalid-argument", "Digite o código do convênio.");
  const snap = await db().doc(`convenios/${codigo}`).get();
  const cv = snap.exists ? snap.data() : null;
  if (!cv || cv.ativo === false || (cv.ate && new Date(cv.ate) < agora())) throw new HttpsError("not-found", "Código de convênio inválido ou vencido.");
  if (cv.dominio && !c.email.endsWith("@" + String(cv.dominio).toLowerCase())) {
    throw new HttpsError("permission-denied", `Este convênio vale só para e-mails @${cv.dominio}.`);
  }
  const convenio = { codigo, nome: cv.nome || codigo, desconto: cv.desconto || 30 };
  await db().doc(`direitos/${c.uid}`).set({ convenio }, { merge: true });
  return convenio;
});

// ---------------------------------------------------------------- ligas semanais (só para quem entra; aparece com apelido)
// /ligaPerfis/{uid}: apelido, avatar, liga atual, grupo da semana, pontos já contados de cada curso
// /ligaGrupos/{id}:  grupo de até 30 alunos da mesma liga na mesma semana (apelido, avatar e pontos da semana)
// /ligaVagas/{semana}_{liga}: grupo que está recebendo alunos agora
const MAX_GRUPO = 30;
const LIMITE_DIA = 2000;                   // mais do que isso num dia não conta (protege contra trapaça)
const AVATARES = 16;
// prêmio para o 1º lugar da semana: dias de Premium grátis conforme a liga em que ganhou
const PREMIO_DIAS = [7, 7, 15, 15, 30];        // Bronze, Prata, Ouro, Rubi, Diamante
const PREMIO_MIN_PTS = 300;                     // pontos mínimos na semana para ganhar
const PREMIO_MIN_ATIVOS = 5;                    // o grupo precisa ter pelo menos 5 alunos que estudaram na semana
const REACOES = ["👏", "🔥", "💪", "🎉"];
const DENUNCIAS_TROCAM = 3;                    // com 3 denúncias de pessoas diferentes, o apelido é trocado na hora
const PROIBIDOS = ["porra", "caralho", "merda", "puta", "puto", "buceta", "foda", "fdp", "viado", "bosta", "piroca", "cacete", "arrombad", "vagabund", "corno",
  "cono", "mierda", "joder", "gilipollas", "pendejo", "verga", "cabron", "fuck", "shit", "bitch", "cunt", "dick", "nigg", "nazi", "hitler", "porn", "sexo",
  "hure", "scheisse", "fotze", "merde", "salope", "connard", "admin", "moderador", "evans", "suporte", "oficial"];
function apelidoValido(v, admin) {
  const a = String(v || "").trim().replace(/\s+/g, " ");
  if (a.length < 3 || a.length > 20) throw new HttpsError("invalid-argument", "O apelido precisa ter de 3 a 20 letras.");
  if (!/^[\p{L}\p{N} ._-]+$/u.test(a)) throw new HttpsError("invalid-argument", "Use só letras, números, espaço, ponto, hífen ou sublinhado.");
  const limpo = a.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase().replace(/[^a-z0-9]/g, "").replace(/0/g, "o").replace(/1/g, "i").replace(/3/g, "e").replace(/4/g, "a").replace(/5/g, "s");
  if (!admin && PROIBIDOS.some(w => limpo.includes(w))) throw new HttpsError("invalid-argument", "Escolha outro apelido.");
  return a;
}
const refPerfil = uid => db().doc(`ligaPerfis/${uid}`);
const refGrupo = id => db().doc(`ligaGrupos/${id}`);

// coloca o aluno no grupo desta semana (fechando a semana anterior: sobe, desce ou fica)
async function garantirGrupo(uid, conta) {
  const base = db(), sem = semanaDe();
  const ps = await refPerfil(uid).get();
  if (!ps.exists) return null;
  const perfil = ps.data();
  if (perfil.semana === sem.chave && perfil.grupo) return perfil;
  let liga = perfil.liga || 0, res = perfil.resultado || null, premioDias = 0;
  const stats = {};
  if (perfil.grupo) {
    const g = await refGrupo(perfil.grupo).get();
    const membrosAntes = g.exists ? g.data().membros : {};
    const r = resultado(membrosAntes, liga, uid);
    const ativos = Object.values(membrosAntes || {}).filter(m => (m.p || 0) > 0).length;
    if (r.posicao === 1 && (r.pontos || 0) >= PREMIO_MIN_PTS && ativos >= PREMIO_MIN_ATIVOS) premioDias = PREMIO_DIAS[liga] || 7;
    res = { semana: perfil.semana, posicao: r.posicao, de: r.de || 0, pontos: r.pontos || 0, ligaAntes: liga, liga: r.liga, mudou: r.mudou, premioDias };
    if (r.pontos > 0 && r.posicao === 1) stats.vitorias = (perfil.vitorias || 0) + 1;
    if (r.pontos > 0 && r.posicao && r.posicao <= 3) stats.podios = (perfil.podios || 0) + 1;
    if (premioDias) stats.premios = (perfil.premios || 0) + 1;
    stats.recordeSemana = Math.max(perfil.recordeSemana || 0, r.pontos || 0);
    liga = r.liga;
  }
  stats.maiorLiga = Math.max(perfil.maiorLiga || 0, liga);
  const refFontes = base.doc(`fontes/${uid}`);
  const refVaga = base.doc(`ligaVagas/${sem.chave}_${liga}`);
  return base.runTransaction(async tx => {
    const [vaga, p2, fontes] = await Promise.all([tx.get(refVaga), tx.get(refPerfil(uid)), tx.get(refFontes)]);
    const atual = p2.exists ? p2.data() : null;
    if (!atual) return null;
    if (atual.semana === sem.chave && atual.grupo) return atual;           // outra chamada já fez
    let grupoId = vaga.exists && (vaga.data().n || 0) < MAX_GRUPO ? vaga.data().grupo : null;
    let membros = {};
    if (grupoId) { const g = await tx.get(refGrupo(grupoId)); membros = g.exists ? g.data().membros || {} : {}; }
    else grupoId = `${sem.chave}_${liga}_${crypto.randomBytes(5).toString("hex")}`;
    const pid = atual.pid || novoPid();
    membros[uid] = { a: atual.apelido, v: atual.avatar || 0, p: 0, t: iso(agora()), i: pid };
    const grupos = [...(atual.grupos || []).filter(x => x !== grupoId), grupoId].slice(-60);   // para apagar o apelido de todos ao sair
    const novo = Object.assign({}, atual, stats, { pid, liga, semana: sem.chave, grupo: grupoId, grupos, resultado: res, ptsSemana: 0, atualizado: iso(agora()) });
    if (premioDias) {   // soma os dias ao prêmio que ainda estiver valendo
      const ant = fontes.exists && fontes.data().premio && new Date(fontes.data().premio.ate) > agora() ? new Date(fontes.data().premio.ate) : agora();
      tx.set(refFontes, { premio: { tipo: "anual", ate: iso(ant.getTime() + premioDias * 864e5), dias: premioDias, semana: res.semana }, atualizado: iso(agora()) }, { merge: true });
    }
    tx.set(refGrupo(grupoId), { semana: sem.chave, liga, membros, atualizado: iso(agora()) });
    tx.set(refVaga, { grupo: grupoId, n: Object.keys(membros).length });
    tx.set(refPerfil(uid), novo);
    return novo;
  }).then(async novo => {
    if (premioDias && novo && conta) await recalcular(uid, conta.email, conta.verificado);
    return novo;
  });
}
const novoPid = () => crypto.randomBytes(6).toString("hex");
async function uidDoPid(pid) {
  if (typeof pid !== "string" || !/^[0-9a-f]{12}$/.test(pid)) throw new HttpsError("invalid-argument", "Aluno inválido.");
  const q = await db().collection("ligaPerfis").where("pid", "==", pid).get();
  if (!q.docs.length) throw new HttpsError("not-found", "Aluno não encontrado.");
  return q.docs[0].id;
}
const bloqueou = (perfil, pid) => (perfil.bloqueados || []).includes(pid);
async function visaoLiga(uid, perfil) {
  if (!perfil) return { participa: false };
  const g = await refGrupo(perfil.grupo).get();
  const lista = ordenar(g.exists ? g.data().membros : {});
  const { sobem, descem } = zonas(lista.length, perfil.liga || 0);
  return {
    participa: true, apelido: perfil.apelido, avatar: perfil.avatar || 0,
    liga: perfil.liga || 0, ligas: LIGAS, semana: perfil.semana, fim: semanaDe().fim, sobem, descem,
    resultado: perfil.resultado || null, limiteDia: LIMITE_DIA,
    conquistas: conquistas(perfil),
    // quem eu bloqueei continua contando no ranking, mas sem apelido nem avatar
    membros: lista.map((m, i) => bloqueou(perfil, m.i) ? { pos: i + 1, a: "", v: -1, p: m.p || 0, id: m.i, oculto: true }
      : { pos: i + 1, a: m.a, v: m.v || 0, p: m.p || 0, eu: m.uid === uid, id: m.uid === uid ? undefined : m.i })
  };
}

async function sairLigas(uid) {
  const ps = await refPerfil(uid).get();
  const grupos = ps.exists ? Array.from(new Set([...(ps.data().grupos || []), ps.data().grupo].filter(Boolean))) : [];
  for (const id of grupos) {
    await db().runTransaction(async tx => {
      const g = await tx.get(refGrupo(id));
      if (!g.exists) return;
      const gd = g.data(), membros = Object.assign({}, gd.membros); delete membros[uid];
      tx.set(refGrupo(id), Object.assign({}, gd, { membros }));
    });
  }
  if (ps.exists) {
    const pd = ps.data();
    for (const a of pd.amigos || []) {
      const r = refPerfil(a), s2 = await r.get();
      if (s2.exists) await r.set({ amigos: (s2.data().amigos || []).filter(x => x !== uid) }, { merge: true });
    }
    if (pd.codigo) await db().doc(`ligaCodigos/${pd.codigo}`).delete();
  }
  await refPerfil(uid).delete();
}

exports.ligas = onCall(REGIAO, async req => {
  const c = exigirVerificado(req);
  const d = req.data || {}, uid = c.uid;

  if (d.acao === "entrar") {
    const apelido = apelidoValido(d.apelido, ehAdmin(c));
    const avatar = Math.max(0, Math.min(AVATARES - 1, parseInt(d.avatar, 10) || 0));
    const ps = await refPerfil(uid).get();
    if (!ps.exists) await refPerfil(uid).set({ apelido, avatar, liga: 0, totais: {}, dia: diaDe(), ptsDia: 0, criado: iso(agora()), atualizado: iso(agora()) });
    else await refPerfil(uid).set({ apelido, avatar, atualizado: iso(agora()) }, { merge: true });
  }
  if (d.acao === "sair") { await sairLigas(uid); return { participa: false }; }

  let perfil = await garantirGrupo(uid, c);
  if (!perfil) {
    if (d.acao === "ver" || d.acao === "pontuar") return { participa: false };
    if (d.acao === "verCodigo") {          // convite aberto por quem ainda não está nas ligas: mostra só quem convidou
      const s2 = await refPerfil(await uidDoCodigo(d.codigo)).get();
      if (!s2.exists) throw new HttpsError("not-found", "Não encontramos ninguém com esse código.");
      return { amigo: cartaoAmigo(s2.data()), participa: false };
    }
    throw new HttpsError("failed-precondition", "Entre nas ligas primeiro.");
  }
  if (!perfil.pid) perfil = await garantirPid(uid, perfil);

  if (d.acao === "entrar" || d.acao === "perfil") {
    // muda apelido/avatar também no grupo desta semana
    const apelido = d.acao === "perfil" ? apelidoValido(d.apelido, ehAdmin(c)) : perfil.apelido;
    const avatar = d.acao === "perfil" ? Math.max(0, Math.min(AVATARES - 1, parseInt(d.avatar, 10) || 0)) : perfil.avatar;
    perfil = await db().runTransaction(async tx => {
      const [p, g] = await Promise.all([tx.get(refPerfil(uid)), tx.get(refGrupo(perfil.grupo))]);
      const gd = g.data(), membros = Object.assign({}, gd.membros);
      membros[uid] = Object.assign({}, membros[uid], { a: apelido, v: avatar });
      tx.set(refGrupo(perfil.grupo), Object.assign({}, gd, { membros }));
      const novo = Object.assign({}, p.data(), { apelido, avatar, apelidoTrocado: d.acao === "perfil" ? false : !!p.data().apelidoTrocado, atualizado: iso(agora()) });
      tx.set(refPerfil(uid), novo);
      return novo;
    });
  }

  if (d.acao === "pontuar") {
    const curso = String(d.curso || "");
    const total = Number(d.total);
    if (!/^[a-z]{2}2?$/.test(curso) || !Number.isFinite(total) || total < 0 || total > 1e7) throw new HttpsError("invalid-argument", "Pontos inválidos.");
    let passados = [];
    perfil = await db().runTransaction(async tx => {
      passados = [];
      const [p, g] = await Promise.all([tx.get(refPerfil(uid)), tx.get(refGrupo(perfil.grupo))]);
      const pf = p.data(), gd = g.data();
      const totais = Object.assign({}, pf.totais), hoje = diaDe();
      let ptsDia = pf.dia === hoje ? pf.ptsDia || 0 : 0;
      // a primeira vez de cada curso só marca o ponto de partida: o que conta é o que se ganha daqui para frente
      let ganho = totais[curso] === undefined ? 0 : Math.max(0, Math.round(total - totais[curso]));
      ganho = Math.max(0, Math.min(ganho, LIMITE_DIA - ptsDia));
      totais[curso] = Math.round(total);
      ptsDia += ganho;
      const seq = Math.max(0, Math.min(3650, parseInt(d.seq, 10) || 0));       // dias seguidos (só para mostrar aos amigos)
      const novo = Object.assign({}, pf, { totais, dia: hoje, ptsDia, ptsSemana: (pf.ptsSemana || 0) + ganho, seq, maxSeq: Math.max(pf.maxSeq || 0, seq), atualizado: iso(agora()) });
      tx.set(refPerfil(uid), novo);
      if (ganho > 0) {
        const membros = Object.assign({}, gd.membros);
        const antes = membros[uid].p || 0, depois = antes + ganho;
        // quem estava na minha frente (ou empatado) e agora ficou para trás
        passados = Object.entries(membros).filter(([u, m]) => u !== uid && (m.p || 0) > 0 && (m.p || 0) >= antes && (m.p || 0) < depois).sort((x, y) => (y[1].p || 0) - (x[1].p || 0)).map(([u]) => u);   // primeiro quem ficou logo atrás de mim
        membros[uid] = Object.assign({}, membros[uid], { p: depois, t: iso(agora()) });
        tx.set(refGrupo(perfil.grupo), Object.assign({}, gd, { membros, atualizado: iso(agora()) }));
      }
      return novo;
    });
    for (const u of passados.slice(0, 3)) {
      const op = await refPerfil(u).get();
      if (op.exists && !bloqueou(op.data(), perfil.pid)) await avisarCelular(u, "passou", { nome: perfil.apelido, liga: op.data().liga || 0 }, "ligas");
    }
  }
  if (["cutucar", "reagir", "denunciar", "bloquear", "desbloquear", "verPerfil"].includes(d.acao)) return interagir(uid, perfil, d);
  if (["amigos", "verCodigo", "adicionarAmigo", "removerAmigo"].includes(d.acao)) return entregarRecados(uid, await amigos(uid, perfil, d));
  return entregarRecados(uid, await visaoLiga(uid, perfil));
});

async function garantirPid(uid, perfil) {
  const pid = novoPid();
  await db().runTransaction(async tx => {
    const g = perfil.grupo ? await tx.get(refGrupo(perfil.grupo)) : null;
    if (g && g.exists && g.data().membros[uid]) {
      const gd = g.data(), membros = Object.assign({}, gd.membros);
      membros[uid] = Object.assign({}, membros[uid], { i: pid });
      tx.set(refGrupo(perfil.grupo), Object.assign({}, gd, { membros }));
    }
    tx.set(refPerfil(uid), { pid }, { merge: true });
  });
  return Object.assign({}, perfil, { pid });
}
// recados (cutucadas e reações) chegam uma vez e são apagados
async function entregarRecados(uid, resposta) {
  const p = await refPerfil(uid).get();
  const recados = p.exists ? p.data().recados || [] : [];
  if (recados.length) { resposta.recados = recados; await refPerfil(uid).set({ recados: [] }, { merge: true }); }
  return resposta;
}
// troca o apelido por "Aluno XXXX" (denúncias ou administrador)
async function trocarApelido(alvo) {
  await db().runTransaction(async tx => {
    const p = await tx.get(refPerfil(alvo));
    if (!p.exists) return;
    const pd = p.data(), novo = "Aluno " + String(pd.pid || "").slice(0, 4).toUpperCase();
    const g = pd.grupo ? await tx.get(refGrupo(pd.grupo)) : null;
    if (g && g.exists && g.data().membros[alvo]) {
      const gd = g.data(), membros = Object.assign({}, gd.membros);
      membros[alvo] = Object.assign({}, membros[alvo], { a: novo });
      tx.set(refGrupo(pd.grupo), Object.assign({}, gd, { membros }));
    }
    tx.set(refPerfil(alvo), Object.assign({}, pd, { apelido: novo, apelidoTrocado: true, atualizado: iso(agora()) }));
  });
}
async function interagir(uid, perfil, d) {
  const alvo = await uidDoPid(d.id);
  if (alvo === uid) throw new HttpsError("invalid-argument", "Esse é você.");
  const ap = await refPerfil(alvo).get();
  if (!ap.exists) throw new HttpsError("not-found", "Aluno não encontrado.");
  const a = ap.data(), hoje = diaDe();
  const amigo = (perfil.amigos || []).includes(alvo);
  const mesmoGrupo = await (async () => { const g = await refGrupo(perfil.grupo).get(); return g.exists && !!g.data().membros[alvo]; })();
  if (!amigo && !mesmoGrupo) throw new HttpsError("permission-denied", "Você só pode ver amigos e alunos do seu grupo da semana.");

  if (d.acao === "verPerfil") {
    return { id: d.id, a: bloqueou(perfil, d.id) ? "" : a.apelido, v: bloqueou(perfil, d.id) ? -1 : a.avatar || 0, liga: a.liga || 0,
      p: a.semana === semanaDe().chave ? a.ptsSemana || 0 : 0, seq: a.seq || 0, conquistas: conquistas(a),
      amigo, bloqueado: bloqueou(perfil, d.id), estudouHoje: a.dia === hoje && (a.ptsDia || 0) > 0,
      cutucouHoje: (perfil.enviados || {})["c" + d.id] === hoje, reagiuHoje: (perfil.enviados || {})["r" + d.id] === hoje };
  }
  if (d.acao === "bloquear" || d.acao === "desbloquear") {
    const lista = (perfil.bloqueados || []).filter(x => x !== d.id);
    if (d.acao === "bloquear") lista.push(d.id);
    await refPerfil(uid).set({ bloqueados: lista.slice(-300), amigos: (perfil.amigos || []).filter(x => d.acao === "desbloquear" || x !== alvo) }, { merge: true });
    if (d.acao === "bloquear" && amigo) await refPerfil(alvo).set({ amigos: (a.amigos || []).filter(x => x !== uid) }, { merge: true });
    return { ok: true, bloqueado: d.acao === "bloquear" };
  }
  if (d.acao === "denunciar") {
    const motivo = ["apelido", "outro"].includes(d.motivo) ? d.motivo : "apelido";
    await db().doc(`ligaDenuncias/${d.id}_${uid}`).set({ alvoUid: alvo, alvoPid: d.id, alvoApelido: a.apelido, porUid: uid, porApelido: perfil.apelido,
      motivo, em: iso(agora()), aberta: true });
    // quem denuncia também deixa de ver o apelido
    await refPerfil(uid).set({ bloqueados: [...(perfil.bloqueados || []).filter(x => x !== d.id), d.id].slice(-300) }, { merge: true });
    const abertas = await db().collection("ligaDenuncias").where("alvoPid", "==", d.id).where("aberta", "==", true).get();
    if (abertas.docs.length >= DENUNCIAS_TROCAM && !a.apelidoTrocado) await trocarApelido(alvo);
    return { ok: true };
  }
  // cutucar (lembrar de estudar) e reagir: uma vez por dia para cada pessoa
  if (d.acao === "reagir" && !REACOES.includes(d.emoji)) throw new HttpsError("invalid-argument", "Reação inválida.");
  const chave = (d.acao === "cutucar" ? "c" : "r") + d.id;
  if ((perfil.enviados || {})[chave] === hoje) throw new HttpsError("resource-exhausted", d.acao === "cutucar" ? "Você já lembrou essa pessoa hoje." : "Você já reagiu hoje.");
  let recado;
  if (d.acao === "cutucar") {
    if (!amigo) throw new HttpsError("permission-denied", "Só dá para lembrar amigos.");
    if (a.dia === hoje && (a.ptsDia || 0) > 0) throw new HttpsError("failed-precondition", "Essa pessoa já estudou hoje!");
    recado = { t: "cutucar", a: perfil.apelido, v: perfil.avatar || 0, em: iso(agora()) };
  } else {
    if (!REACOES.includes(d.emoji)) throw new HttpsError("invalid-argument", "Reação inválida.");
    recado = { t: "reacao", e: d.emoji, a: perfil.apelido, v: perfil.avatar || 0, em: iso(agora()) };
  }
  // limpa as marcas de dias anteriores para o perfil não crescer
  const enviados = Object.fromEntries(Object.entries(perfil.enviados || {}).filter(([, dia]) => dia === hoje));
  enviados[chave] = hoje;
  await refPerfil(uid).set({ enviados }, { merge: true });
  if (!bloqueou(a, perfil.pid)) {
    await refPerfil(alvo).set({ recados: [...(a.recados || []), recado].slice(-20) }, { merge: true });
    await avisarCelular(alvo, d.acao === "cutucar" ? "cutucar" : "reacao", { nome: perfil.apelido, e: d.emoji || "" }, d.acao === "cutucar" ? "ligas/amigos" : "ligas");
  }
  return { ok: true };
}

// ---------------------------------------------------------------- notificações no celular (Firebase Cloud Messaging)
// /push/{uid}: tokens dos aparelhos, idioma, fuso horário, ligado/desligado e controle de quantos avisos já foram hoje
const MAX_TOKENS = 5;
const MAX_AVISOS_DIA = 6;
// tempo mínimo entre dois avisos do mesmo tipo (para não incomodar)
const INTERVALO_AVISO = { cutucar: 36e5, reacao: 36e5, amigo: 0, passou: 3 * 36e5, fechandoDesce: 20 * 36e5, fechandoQuase: 20 * 36e5,
  fechandoLider: 20 * 36e5, sequencia: 20 * 36e5, subiu: 20 * 36e5, desceu: 20 * 36e5, ficou: 20 * 36e5, premio: 0 };
const SILENCIO = ["cutucar", "reacao", "amigo", "passou"];     // estes não tocam de noite (22h–8h no horário do aluno)
function horaLocal(tz) {
  try { return parseInt(new Intl.DateTimeFormat("en-GB", { hour: "numeric", hourCycle: "h23", timeZone: tz || "America/Sao_Paulo" }).format(agora()), 10); }
  catch (e) { return 12; }
}
async function avisarCelular(uid, tipo, vars, rota) {
  try {
    const ref = db().doc(`push/${uid}`), s = await ref.get();
    if (!s.exists) return false;
    const p = s.data(), tokens = (p.tokens || []).map(t => t.t);
    if (!tokens.length || p.desligado) return false;
    const ult = p.ultimos || {}, hoje = diaDe();
    if (ult[tipo] && agora() - new Date(ult[tipo]) < (INTERVALO_AVISO[tipo] || 0)) return false;
    const nDia = p.dia === hoje ? p.nDia || 0 : 0;
    if (nDia >= MAX_AVISOS_DIA) return false;
    if (SILENCIO.includes(tipo)) { const h = horaLocal(p.tz); if (h >= 22 || h < 8) return false; }
    const [title, body] = textoPush(p.lang, tipo, vars || {});
    const r = await getMessaging().sendEachForMulticast({
      tokens, notification: { title, body }, data: { rota: rota || "ligas", tipo },
      android: { priority: "high", notification: { channelId: "ligas", icon: "ic_stat_evans", color: "#FFC23D" } }
    });
    // aparelhos que desinstalaram o app ou trocaram de token saem da lista
    const ruins = r.responses.map((x, i) => !x.success && /not-registered|invalid-registration-token|invalid-argument/.test((x.error && x.error.code) || "") ? tokens[i] : null).filter(Boolean);
    await ref.set({ tokens: (p.tokens || []).filter(t => !ruins.includes(t.t)), ultimos: Object.assign({}, ult, { [tipo]: iso(agora()) }), dia: hoje, nDia: nDia + 1 }, { merge: true });
    return r.successCount > 0;
  } catch (e) { console.warn("push", tipo, e.message); return false; }
}
exports.notificacoes = onCall(REGIAO, async req => {
  const c = exigirConta(req);
  const d = req.data || {}, ref = db().doc(`push/${c.uid}`);
  const s = await ref.get(), p = s.exists ? s.data() : {};
  const token = typeof d.token === "string" && d.token.length > 20 && d.token.length < 4096 ? d.token : null;
  if (d.acao === "registrar") {
    if (!token) throw new HttpsError("invalid-argument", "Token inválido.");
    const tokens = [...(p.tokens || []).filter(t => t.t !== token), { t: token, em: iso(agora()) }].slice(-MAX_TOKENS);
    const lang = ["pt", "es", "en", "fr", "de"].includes(d.lang) ? d.lang : p.lang || "pt";
    const tz = typeof d.tz === "string" && /^[A-Za-z_\/+-]{3,40}$/.test(d.tz) ? d.tz : p.tz || "America/Sao_Paulo";
    await ref.set({ tokens, lang, tz, desligado: d.ligar === false ? true : d.ligar === true ? false : !!p.desligado, atualizado: iso(agora()) }, { merge: true });
    return { ligado: !(d.ligar === false || (d.ligar === undefined && p.desligado)) };
  }
  if (d.acao === "ligar" || d.acao === "desligar") { await ref.set({ desligado: d.acao === "desligar", atualizado: iso(agora()) }, { merge: true }); return { ligado: d.acao === "ligar" }; }
  if (d.acao === "removerToken") { if (s.exists && token) await ref.set({ tokens: (p.tokens || []).filter(t => t.t !== token) }, { merge: true }); return { ok: true }; }
  if (d.acao === "apagar") { if (s.exists) await ref.delete(); return { ok: true }; }
  if (d.acao === "estado") return { ligado: s.exists && !p.desligado && (p.tokens || []).length > 0 };
  throw new HttpsError("invalid-argument", "Ação desconhecida.");
});

// domingo 15h (Brasília): avisa quem pode subir, cair ou ganhar o prêmio antes de a liga fechar à meia-noite
const AGENDA = { region: "southamerica-east1", timeZone: "America/Sao_Paulo" };
async function avisarLigaFechando() {
  const q = await db().collection("ligaGrupos").where("semana", "==", semanaDe().chave).get();
  let n = 0;
  for (const g of q.docs) {
    const gd = g.data(), lista = ordenar(gd.membros), liga = gd.liga || 0, { sobem, descem } = zonas(lista.length, liga);
    const ativos = lista.filter(m => (m.p || 0) > 0).length;
    for (let i = 0; i < lista.length; i++) {
      const m = lista[i], p = m.p || 0;
      let tipo = null, vars = { liga };
      if (i === 0 && p >= PREMIO_MIN_PTS && ativos >= PREMIO_MIN_ATIVOS) { tipo = "fechandoLider"; vars.d = PREMIO_DIAS[liga] || 7; }
      else if (liga > 0 && (p === 0 || (descem && i >= lista.length - descem))) tipo = "fechandoDesce";
      else if (sobem && i === sobem && p > 0) tipo = "fechandoQuase";
      if (tipo && await avisarCelular(m.uid, tipo, vars, "ligas")) n++;
    }
  }
  return n;
}
// todo dia 19h (Brasília): lembra quem tem sequência de 3+ dias e ainda não estudou hoje
async function avisarSequencia() {
  const q = await db().collection("ligaPerfis").where("seq", ">=", 3).get(), hoje = diaDe();
  let n = 0;
  for (const s of q.docs) {
    const p = s.data();
    if (p.dia === hoje && (p.ptsDia || 0) > 0) continue;
    if (await avisarCelular(s.id, "sequencia", { n: p.seq }, "inicio")) n++;
  }
  return n;
}
// segunda 9h (Brasília): resultado da semana que fechou (subiu, desceu, ficou, prêmio)
async function avisarResultado() {
  const anterior = semanaDe(new Date(agora().getTime() - 3 * 864e5)).chave;
  const q = await db().collection("ligaGrupos").where("semana", "==", anterior).get();
  let n = 0;
  for (const g of q.docs) {
    const gd = g.data(), liga = gd.liga || 0, ativos = Object.values(gd.membros || {}).filter(m => (m.p || 0) > 0).length;
    for (const uid of Object.keys(gd.membros || {})) {
      const r = resultado(gd.membros, liga, uid);
      if (!r.posicao) continue;
      const premio = r.posicao === 1 && (r.pontos || 0) >= PREMIO_MIN_PTS && ativos >= PREMIO_MIN_ATIVOS;
      const tipo = premio ? "premio" : r.mudou > 0 ? "subiu" : r.mudou < 0 ? "desceu" : (r.pontos || 0) > 0 ? "ficou" : null;
      if (tipo && await avisarCelular(uid, tipo, { liga: premio ? liga : r.liga, n: r.posicao, d: PREMIO_DIAS[liga] || 7 }, "ligas")) n++;
    }
  }
  return n;
}
exports.avisoLigaFechando = onSchedule(Object.assign({ schedule: "0 15 * * 0" }, AGENDA), avisarLigaFechando);
exports.avisoSequencia = onSchedule(Object.assign({ schedule: "0 19 * * *" }, AGENDA), avisarSequencia);
exports.avisoResultado = onSchedule(Object.assign({ schedule: "0 9 * * 1" }, AGENDA), avisarResultado);

// ---------------------------------------------------------------- amigos (ranking só entre quem se adicionou)
// Cada aluno das ligas tem um código (ex.: K7P2QXAB); quem digita o código ou abre o link vira amigo dos dois lados.
const MAX_AMIGOS = 100;
const LETRAS = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789";       // sem 0/O e 1/I, para não confundir
const limparCodigo = v => String(v || "").toUpperCase().replace(/[^A-Z0-9]/g, "").slice(0, 12);
async function garantirCodigo(uid, perfil) {
  if (perfil.codigo) return perfil;
  for (let i = 0; i < 6; i++) {
    const codigo = Array.from(crypto.randomBytes(8)).map(b => LETRAS[b % LETRAS.length]).join("");
    const ref = db().doc(`ligaCodigos/${codigo}`);
    const livre = await db().runTransaction(async tx => {
      if ((await tx.get(ref)).exists) return false;
      tx.set(ref, { uid, criado: iso(agora()) });
      return true;
    });
    if (livre) { await refPerfil(uid).set({ codigo }, { merge: true }); return Object.assign({}, perfil, { codigo }); }
  }
  throw new HttpsError("internal", "Não foi possível criar o código. Tente de novo.");
}
async function uidDoCodigo(v) {
  const codigo = limparCodigo(v);
  if (codigo.length < 6) throw new HttpsError("invalid-argument", "Código inválido.");
  const s = await db().doc(`ligaCodigos/${codigo}`).get();
  if (!s.exists) throw new HttpsError("not-found", "Não encontramos ninguém com esse código.");
  return s.data().uid;
}
const semanaAtual = p => p && p.semana === semanaDe().chave;
const cartaoAmigo = (p, eu) => ({ codigo: p.codigo || "", id: eu ? undefined : p.pid, a: p.apelido, v: p.avatar || 0, liga: p.liga || 0, p: semanaAtual(p) ? p.ptsSemana || 0 : 0, seq: p.seq || 0, eu: !!eu });
async function amigos(uid, perfil, d) {
  perfil = await garantirCodigo(uid, perfil);
  if (d.acao === "verCodigo") {
    const outro = await uidDoCodigo(d.codigo);
    const s = await refPerfil(outro).get();
    if (!s.exists) throw new HttpsError("not-found", "Não encontramos ninguém com esse código.");
    return { amigo: cartaoAmigo(s.data()), voceMesmo: outro === uid, jaAmigo: (perfil.amigos || []).includes(outro) };
  }
  if (d.acao === "adicionarAmigo") {
    const outro = await uidDoCodigo(d.codigo);
    if (outro === uid) throw new HttpsError("invalid-argument", "Esse é o seu próprio código.");
    const ob = await refPerfil(outro).get();
    if (ob.exists && (bloqueou(ob.data(), perfil.pid) || bloqueou(perfil, ob.data().pid))) throw new HttpsError("not-found", "Não encontramos ninguém com esse código.");
    await db().runTransaction(async tx => {
      const [a, b] = await Promise.all([tx.get(refPerfil(uid)), tx.get(refPerfil(outro))]);
      if (!b.exists) throw new HttpsError("not-found", "Não encontramos ninguém com esse código.");
      const la = a.data().amigos || [], lb = b.data().amigos || [];
      if (la.includes(outro)) return;
      if (la.length >= MAX_AMIGOS) throw new HttpsError("resource-exhausted", `Você já tem ${MAX_AMIGOS} amigos.`);
      if (lb.length >= MAX_AMIGOS) throw new HttpsError("resource-exhausted", "Essa pessoa já tem o número máximo de amigos.");
      tx.set(refPerfil(uid), Object.assign({}, a.data(), { amigos: [...la, outro] }));
      tx.set(refPerfil(outro), Object.assign({}, b.data(), { amigos: [...lb.filter(x => x !== uid), uid] }));
    });
    await avisarCelular(outro, "amigo", { nome: perfil.apelido }, "ligas/amigos");
  }
  if (d.acao === "removerAmigo") {
    const outro = d.id ? await uidDoPid(d.id) : await uidDoCodigo(d.codigo);
    for (const [x, y] of [[uid, outro], [outro, uid]]) {
      const s = await refPerfil(x).get();
      if (s.exists) await refPerfil(x).set({ amigos: (s.data().amigos || []).filter(z => z !== y) }, { merge: true });
    }
  }
  const eu = (await refPerfil(uid).get()).data();
  const snaps = await Promise.all((eu.amigos || []).map(a => refPerfil(a).get()));
  const lista = [cartaoAmigo(eu, true), ...snaps.filter(s => s.exists).map(s => cartaoAmigo(s.data()))]
    .sort((a, b) => b.p - a.p || (a.eu ? -1 : b.eu ? 1 : 0) || a.a.localeCompare(b.a))
    .map((m, i) => Object.assign(m, { pos: i + 1 }));
  return { codigo: eu.codigo, amigos: lista, max: MAX_AMIGOS, fim: semanaDe().fim, conquistas: conquistas(eu) };
}

// ---------------------------------------------------------------- painel das instituições (professores) e do administrador
async function instDoProfessor(c, instituicaoId) {
  if (typeof instituicaoId !== "string" || !instituicaoId || instituicaoId.includes("/")) throw new HttpsError("invalid-argument", "Instituição inválida.");
  const snap = await db().doc(`instituicoes/${instituicaoId}`).get();
  if (!snap.exists) throw new HttpsError("not-found", "Instituição não encontrada.");
  const inst = snap.data();
  if (!ehAdmin(c) && !(inst.professores || []).includes(c.email)) throw new HttpsError("permission-denied", "Você não é professor desta instituição.");
  return inst;
}
async function turmaDoProfessor(c, turmaId) {
  if (typeof turmaId !== "string" || !turmaId || turmaId.includes("/")) throw new HttpsError("invalid-argument", "Turma inválida.");
  const snap = await db().doc(`turmas/${turmaId}`).get();
  if (!snap.exists) throw new HttpsError("not-found", "Turma não encontrada.");
  const t = snap.data();
  const inst = await instDoProfessor(c, t.instituicaoId);
  return { t, inst, ref: snap.ref };
}
const texto = (v, max) => String(v || "").trim().slice(0, max);
const dataValida = v => { const d = new Date(v); if (isNaN(d)) throw new HttpsError("invalid-argument", "Data inválida."); return d.toISOString(); };

exports.painel = onCall(Object.assign({}, REGIAO, { timeoutSeconds: 120 }), async req => {
  const c = exigirVerificado(req);
  const d = req.data || {};
  const base = db();

  switch (d.acao) {
    case "eu": {
      const q = ehAdmin(c) ? await base.collection("instituicoes").get()
                           : await base.collection("instituicoes").where("professores", "array-contains", c.email).get();
      return { admin: ehAdmin(c), email: c.email, instituicoes: q.docs.map(s => Object.assign({ id: s.id }, s.data())) };
    }

    // ---------- só o administrador ----------
    case "salvarInstituicao": {
      if (!ehAdmin(c)) throw new HttpsError("permission-denied", "Só o administrador.");
      const tipos = ["privada", "publica", "ong", "empresa", "piloto"];
      const dados = {
        nome: texto(d.nome, 120), tipo: tipos.includes(d.tipo) ? d.tipo : "privada", cnpj: texto(d.cnpj, 30),
        contato: texto(d.contato, 160), licencas: Math.max(1, Math.min(100000, parseInt(d.licencas, 10) || 1)),
        precoAluno: Number(d.precoAluno) || 0, ate: dataValida(d.ate), ativa: d.ativa !== false,
        professores: listaEmails(d.professores), observacoes: texto(d.observacoes, 1000), atualizado: iso(agora())
      };
      if (!dados.nome) throw new HttpsError("invalid-argument", "Digite o nome da instituição.");
      const ref = d.id ? base.doc(`instituicoes/${String(d.id).replace(/\//g, "")}`) : base.collection("instituicoes").doc();
      await ref.set(Object.assign(d.id ? {} : { criada: iso(agora()) }, dados), { merge: true });
      // validade nova vale na hora para todos os alunos das turmas
      const turmas = await base.collection("turmas").where("instituicaoId", "==", ref.id).get();
      const todos = new Set(); turmas.forEach(t => (t.data().alunos || []).forEach(a => todos.add(a)));
      for (const e of todos) await recalcularPorEmail(e);
      return { id: ref.id };
    }
    case "listarConvenios": {
      if (!ehAdmin(c)) throw new HttpsError("permission-denied", "Só o administrador.");
      const q = await base.collection("convenios").get();
      return q.docs.map(s => Object.assign({ codigo: s.id }, s.data()));
    }
    case "salvarConvenio": {
      if (!ehAdmin(c)) throw new HttpsError("permission-denied", "Só o administrador.");
      const codigo = texto(d.codigo, 40).toUpperCase().replace(/[^A-Z0-9-]/g, "");
      if (!codigo) throw new HttpsError("invalid-argument", "Digite o código.");
      await base.doc(`convenios/${codigo}`).set({
        nome: texto(d.nome, 120), desconto: 30, dominio: texto(d.dominio, 120).toLowerCase().replace(/^@/, "") || null,
        ate: d.ate ? dataValida(d.ate) : null, ativo: d.ativo !== false, atualizado: iso(agora())
      }, { merge: true });
      return { codigo };
    }

    // presentes: o administrador libera o Premium para um e-mail (vale no app e no site)
    case "listarPresentes": {
      if (!ehAdmin(c)) throw new HttpsError("permission-denied", "Só o administrador.");
      const q = await base.collection("presentes").get();
      return q.docs.map(s => Object.assign({ email: s.id }, s.data())).sort((a, b) => String(b.criado).localeCompare(String(a.criado)));
    }
    case "darPresente": {
      if (!ehAdmin(c)) throw new HttpsError("permission-denied", "Só o administrador.");
      const email = limparEmail(d.email);
      if (!emailOk(email)) throw new HttpsError("invalid-argument", "E-mail inválido.");
      let tipo = "vitalicio", ate = null;
      if (d.duracao === "anual") { tipo = "anual"; ate = umAno(agora()); }
      else if (d.duracao === "data") {
        tipo = "anual"; ate = dataValida(d.ate);
        if (new Date(ate) <= agora()) throw new HttpsError("invalid-argument", "Escolha uma data no futuro.");
      } else if (d.duracao !== "vitalicio") throw new HttpsError("invalid-argument", "Escolha a duração do presente.");
      const ref = base.doc(`presentes/${email}`), antes = await ref.get();
      await ref.set({ tipo, ate, ativo: true, nome: texto(d.nome, 120), observacoes: texto(d.observacoes, 500), por: c.email,
        criado: antes.exists ? antes.data().criado : iso(agora()), atualizado: iso(agora()) });
      await recalcularPorEmail(email);
      let temConta = true; try { await getAuth().getUserByEmail(email); } catch (e) { temConta = false; }
      return { email, tipo, ate, temConta };
    }
    case "cancelarPresente": {
      if (!ehAdmin(c)) throw new HttpsError("permission-denied", "Só o administrador.");
      const email = limparEmail(d.email);
      const ref = base.doc(`presentes/${email}`);
      if (!(await ref.get()).exists) throw new HttpsError("not-found", "Presente não encontrado.");
      await ref.set({ ativo: false, cancelado: iso(agora()), atualizado: iso(agora()) }, { merge: true });
      await recalcularPorEmail(email);
      return { email };
    }

    // denúncias de apelidos das ligas
    case "listarDenuncias": {
      if (!ehAdmin(c)) throw new HttpsError("permission-denied", "Só o administrador.");
      const q = await base.collection("ligaDenuncias").where("aberta", "==", true).get();
      const por = {};
      q.docs.forEach(x => { const v = x.data(); const k = v.alvoPid; por[k] = por[k] || { alvoPid: k, apelido: v.alvoApelido, total: 0, motivos: [], ultima: "" };
        por[k].total++; if (!por[k].motivos.includes(v.motivo)) por[k].motivos.push(v.motivo); if (v.em > por[k].ultima) por[k].ultima = v.em; });
      for (const k of Object.keys(por)) {   // apelido atual (pode já ter sido trocado)
        const pq = await base.collection("ligaPerfis").where("pid", "==", k).get();
        por[k].apelidoAtual = pq.docs.length ? pq.docs[0].data().apelido : null;
      }
      return Object.values(por).sort((a, b) => b.total - a.total || b.ultima.localeCompare(a.ultima));
    }
    case "resolverDenuncia": {
      if (!ehAdmin(c)) throw new HttpsError("permission-denied", "Só o administrador.");
      const pid = String(d.alvoPid || "");
      if (!["renomear", "remover", "ignorar"].includes(d.resolucao)) throw new HttpsError("invalid-argument", "Escolha o que fazer.");
      const pq = await base.collection("ligaPerfis").where("pid", "==", pid).get();
      const alvo = pq.docs.length ? pq.docs[0].id : null;
      if (alvo && d.resolucao === "renomear") await trocarApelido(alvo);
      if (alvo && d.resolucao === "remover") await sairLigas(alvo);
      const q = await base.collection("ligaDenuncias").where("alvoPid", "==", pid).where("aberta", "==", true).get();
      for (const x of q.docs) await x.ref.set({ aberta: false, resolucao: d.resolucao, resolvida: iso(agora()), por: c.email }, { merge: true });
      return { ok: true };
    }

    // ---------- professor (ou administrador) ----------
    case "turmas": {
      const inst = await instDoProfessor(c, d.instituicaoId);
      const q = await base.collection("turmas").where("instituicaoId", "==", d.instituicaoId).get();
      const turmas = q.docs.map(s => ({ id: s.id, nome: s.data().nome, alunos: (s.data().alunos || []).length, professores: s.data().professores || [] }));
      const usados = new Set(); q.forEach(s => (s.data().alunos || []).forEach(a => usados.add(a)));
      return { instituicao: { nome: inst.nome, ate: inst.ate, licencas: inst.licencas, usadas: usados.size }, turmas };
    }
    case "criarTurma": {
      await instDoProfessor(c, d.instituicaoId);
      const nome = texto(d.nome, 80);
      if (!nome) throw new HttpsError("invalid-argument", "Digite o nome da turma.");
      const ref = await base.collection("turmas").add({ instituicaoId: d.instituicaoId, nome, professores: [c.email], alunos: [], criada: iso(agora()) });
      return { id: ref.id };
    }
    case "apagarTurma": {
      const { t, ref } = await turmaDoProfessor(c, d.turmaId);
      await ref.delete();
      for (const e of (t.alunos || [])) await recalcularPorEmail(e);
      return { ok: true };
    }
    case "alunos": {
      const { t, inst, ref } = await turmaDoProfessor(c, d.turmaId);
      const adicionar = listaEmails(d.adicionar).filter(e => !(t.alunos || []).includes(e));
      const remover = listaEmails(d.remover).filter(e => (t.alunos || []).includes(e));
      if (adicionar.length) {
        // não passar do número de licenças contratadas (um aluno em várias turmas conta uma vez)
        const q = await base.collection("turmas").where("instituicaoId", "==", t.instituicaoId).get();
        const usados = new Set(); q.forEach(s => (s.data().alunos || []).forEach(a => usados.add(a)));
        const novos = adicionar.filter(e => !usados.has(e));
        if (usados.size + novos.length > (inst.licencas || 0)) {
          throw new HttpsError("resource-exhausted", `Licenças insuficientes: ${inst.licencas} contratadas, ${usados.size} em uso, ${novos.length} novas.`);
        }
        if ((t.alunos || []).length + adicionar.length > 2000) throw new HttpsError("resource-exhausted", "Uma turma pode ter até 2000 alunos.");
        await ref.update({ alunos: FieldValue.arrayUnion(...adicionar) });
      }
      if (remover.length) await ref.update({ alunos: FieldValue.arrayRemove(...remover) });
      for (const e of [...adicionar, ...remover]) await recalcularPorEmail(e);
      return { adicionados: adicionar.length, removidos: remover.length };
    }
    case "relatorio": {
      const { t } = await turmaDoProfessor(c, d.turmaId);
      const linhas = [];
      for (const email of (t.alunos || [])) {
        let u = null; try { u = await getAuth().getUserByEmail(email); } catch (e) {}
        if (!u) { linhas.push({ email, nome: "", temConta: false, diagnostico: "Ainda não criou a conta" }); continue; }
        const s = await base.doc(`alunos/${u.uid}`).get();
        const r = s.exists ? resumoAluno(s.data()) : { diagnostico: "Ainda não começou", cursos: [] };
        linhas.push(Object.assign({ email, nome: (s.exists && s.data().nome) || u.displayName || "", temConta: true, emailConfirmado: !!u.emailVerified }, r));
      }
      return { turma: t.nome, alunos: linhas };
    }
  }
  throw new HttpsError("invalid-argument", "Ação desconhecida.");
});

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
const { agora, iso, valido, limparEmail, emailOk, umAno, melhor, resumoAluno, listaEmails, LIGAS, diaDe, semanaDe, zonas, ordenar, resultado } = require("./logica");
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
async function garantirGrupo(uid) {
  const base = db(), sem = semanaDe();
  const ps = await refPerfil(uid).get();
  if (!ps.exists) return null;
  const perfil = ps.data();
  if (perfil.semana === sem.chave && perfil.grupo) return perfil;
  let liga = perfil.liga || 0, res = perfil.resultado || null;
  if (perfil.grupo) {
    const g = await refGrupo(perfil.grupo).get();
    const r = resultado(g.exists ? g.data().membros : {}, liga, uid);
    res = { semana: perfil.semana, posicao: r.posicao, de: r.de || 0, pontos: r.pontos || 0, ligaAntes: liga, liga: r.liga, mudou: r.mudou };
    liga = r.liga;
  }
  const refVaga = base.doc(`ligaVagas/${sem.chave}_${liga}`);
  return base.runTransaction(async tx => {
    const [vaga, p2] = await Promise.all([tx.get(refVaga), tx.get(refPerfil(uid))]);
    const atual = p2.exists ? p2.data() : null;
    if (!atual) return null;
    if (atual.semana === sem.chave && atual.grupo) return atual;           // outra chamada já fez
    let grupoId = vaga.exists && (vaga.data().n || 0) < MAX_GRUPO ? vaga.data().grupo : null;
    let membros = {};
    if (grupoId) { const g = await tx.get(refGrupo(grupoId)); membros = g.exists ? g.data().membros || {} : {}; }
    else grupoId = `${sem.chave}_${liga}_${crypto.randomBytes(5).toString("hex")}`;
    membros[uid] = { a: atual.apelido, v: atual.avatar || 0, p: 0, t: iso(agora()) };
    const grupos = [...(atual.grupos || []).filter(x => x !== grupoId), grupoId].slice(-60);   // para apagar o apelido de todos ao sair
    const novo = Object.assign({}, atual, { liga, semana: sem.chave, grupo: grupoId, grupos, resultado: res, ptsSemana: 0, atualizado: iso(agora()) });
    tx.set(refGrupo(grupoId), { semana: sem.chave, liga, membros, atualizado: iso(agora()) });
    tx.set(refVaga, { grupo: grupoId, n: Object.keys(membros).length });
    tx.set(refPerfil(uid), novo);
    return novo;
  });
}
async function visaoLiga(uid, perfil) {
  if (!perfil) return { participa: false };
  const g = await refGrupo(perfil.grupo).get();
  const lista = ordenar(g.exists ? g.data().membros : {});
  const { sobem, descem } = zonas(lista.length, perfil.liga || 0);
  return {
    participa: true, apelido: perfil.apelido, avatar: perfil.avatar || 0,
    liga: perfil.liga || 0, ligas: LIGAS, semana: perfil.semana, fim: semanaDe().fim, sobem, descem,
    resultado: perfil.resultado || null, limiteDia: LIMITE_DIA,
    membros: lista.map((m, i) => ({ pos: i + 1, a: m.a, v: m.v || 0, p: m.p || 0, eu: m.uid === uid }))
  };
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
  if (d.acao === "sair") {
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
    return { participa: false };
  }

  let perfil = await garantirGrupo(uid);
  if (!perfil) {
    if (d.acao === "ver" || d.acao === "pontuar") return { participa: false };
    if (d.acao === "verCodigo") {          // convite aberto por quem ainda não está nas ligas: mostra só quem convidou
      const s2 = await refPerfil(await uidDoCodigo(d.codigo)).get();
      if (!s2.exists) throw new HttpsError("not-found", "Não encontramos ninguém com esse código.");
      return { amigo: cartaoAmigo(s2.data()), participa: false };
    }
    throw new HttpsError("failed-precondition", "Entre nas ligas primeiro.");
  }

  if (d.acao === "entrar" || d.acao === "perfil") {
    // muda apelido/avatar também no grupo desta semana
    const apelido = d.acao === "perfil" ? apelidoValido(d.apelido, ehAdmin(c)) : perfil.apelido;
    const avatar = d.acao === "perfil" ? Math.max(0, Math.min(AVATARES - 1, parseInt(d.avatar, 10) || 0)) : perfil.avatar;
    perfil = await db().runTransaction(async tx => {
      const [p, g] = await Promise.all([tx.get(refPerfil(uid)), tx.get(refGrupo(perfil.grupo))]);
      const gd = g.data(), membros = Object.assign({}, gd.membros);
      membros[uid] = Object.assign({}, membros[uid], { a: apelido, v: avatar });
      tx.set(refGrupo(perfil.grupo), Object.assign({}, gd, { membros }));
      const novo = Object.assign({}, p.data(), { apelido, avatar, atualizado: iso(agora()) });
      tx.set(refPerfil(uid), novo);
      return novo;
    });
  }

  if (d.acao === "pontuar") {
    const curso = String(d.curso || "");
    const total = Number(d.total);
    if (!/^[a-z]{2}2?$/.test(curso) || !Number.isFinite(total) || total < 0 || total > 1e7) throw new HttpsError("invalid-argument", "Pontos inválidos.");
    perfil = await db().runTransaction(async tx => {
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
      const novo = Object.assign({}, pf, { totais, dia: hoje, ptsDia, ptsSemana: (pf.ptsSemana || 0) + ganho, seq, atualizado: iso(agora()) });
      tx.set(refPerfil(uid), novo);
      if (ganho > 0) {
        const membros = Object.assign({}, gd.membros);
        membros[uid] = Object.assign({}, membros[uid], { p: (membros[uid].p || 0) + ganho, t: iso(agora()) });
        tx.set(refGrupo(perfil.grupo), Object.assign({}, gd, { membros, atualizado: iso(agora()) }));
      }
      return novo;
    });
  }
  if (["amigos", "verCodigo", "adicionarAmigo", "removerAmigo"].includes(d.acao)) return amigos(uid, perfil, d);
  return visaoLiga(uid, perfil);
});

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
const cartaoAmigo = (p, eu) => ({ codigo: p.codigo || "", a: p.apelido, v: p.avatar || 0, liga: p.liga || 0, p: semanaAtual(p) ? p.ptsSemana || 0 : 0, seq: p.seq || 0, eu: !!eu });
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
  }
  if (d.acao === "removerAmigo") {
    const outro = await uidDoCodigo(d.codigo);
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
  return { codigo: eu.codigo, amigos: lista, max: MAX_AMIGOS, fim: semanaDe().fim };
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

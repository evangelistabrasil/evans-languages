// Testes do servidor com Firestore e Google Play falsos (não usa a internet): npm --prefix functions test
const Module = require("module");
const path = require("path");
const DIR = __dirname;
const store = new Map();
const clone = o => o === undefined ? undefined : JSON.parse(JSON.stringify(o));
class AU { constructor(v) { this.v = v; } } class AR { constructor(v) { this.v = v; } }
function aplicar(atual, novo) {
  const r = Object.assign({}, atual);
  for (const [k, v] of Object.entries(novo)) {
    if (v instanceof AU) r[k] = Array.from(new Set([...(r[k] || []), ...v.v]));
    else if (v instanceof AR) r[k] = (r[k] || []).filter(x => !v.v.includes(x));
    else r[k] = clone(v);
  }
  return r;
}
let auto = 0;
function docRef(p) {
  return { id: p.split("/").pop(), path: p,
    get: async () => snap(p),
    set: async (d, o) => { store.set(p, o && o.merge ? aplicar(store.get(p) || {}, d) : aplicar({}, d)); },
    update: async d => { if (!store.has(p)) throw new Error("no doc " + p); store.set(p, aplicar(store.get(p), d)); },
    delete: async () => { store.delete(p); } };
}
function snap(p) { const d = store.get(p); return { exists: !!d, id: p.split("/").pop(), ref: docRef(p), data: () => clone(d) }; }
function coll(name, filtros = []) {
  const docs = () => [...store.keys()].filter(k => k.startsWith(name + "/") && k.split("/").length === 2).map(snap)
    .filter(s => filtros.every(([f, op, v]) => op === "==" ? s.data()[f] === v : op === ">=" ? s.data()[f] >= v : (s.data()[f] || []).includes(v)));
  return { where: (f, op, v) => coll(name, [...filtros, [f, op, v]]),
    get: async () => { const d = docs(); return { docs: d, forEach: fn => d.forEach(fn) }; },
    doc: () => docRef(name + "/auto" + (++auto)),
    add: async d => { const r = docRef(name + "/auto" + (++auto)); await r.set(d); return r; } };
}
const db = { doc: p => docRef(p), collection: n => coll(n),
  runTransaction: async fn => fn({ get: r => r.get(), set: (r, d, o) => r.set(d, o) }) };
const usuarios = {};
const compras = {};   // token -> resposta do Play
const enviados = [];  // notificações enviadas (Firebase Cloud Messaging falso)
class HttpsError extends Error { constructor(c, m) { super(m); this.code = c; } }
const mocks = {
  "firebase-functions/v2/https": { onCall: (o, fn) => fn, HttpsError },
  "firebase-admin/app": { initializeApp: () => {} },
  "firebase-admin/messaging": { getMessaging: () => ({ sendEachForMulticast: async m => { enviados.push(m);
    return { successCount: m.tokens.filter(t => !t.startsWith("ruim")).length, responses: m.tokens.map(t => t.startsWith("ruim") ? { success: false, error: { code: "messaging/registration-token-not-registered" } } : { success: true }) }; } }) },
  "firebase-functions/v2/scheduler": { onSchedule: (o, fn) => fn },
  "firebase-admin/firestore": { getFirestore: () => db, FieldValue: { arrayUnion: (...v) => new AU(v), arrayRemove: (...v) => new AR(v) } },
  "firebase-admin/auth": { getAuth: () => ({ getUserByEmail: async e => { if (!usuarios[e]) throw new Error("nf"); return usuarios[e]; } }) },
  "@googleapis/androidpublisher": { auth: { GoogleAuth: class {} }, androidpublisher: () => ({ purchases: {
    products: { get: async ({ productId, token }) => { const c = compras[token]; if (!c || c.productId !== productId) throw Object.assign(new Error("x"), { code: 400 }); return { data: c }; } },
    subscriptionsv2: { get: async ({ token }) => { const c = compras[token]; if (!c) throw Object.assign(new Error("x"), { code: 400 }); return { data: c }; } } } }) }
};
const orig = Module._load;
Module._load = function (req, parent, isMain) { if (mocks[req]) return mocks[req]; return orig.apply(this, arguments); };
const F = require(path.join(DIR, "index.js"));

const conta = (uid, email, verif = true, name) => { usuarios[email] = { uid, email, emailVerified: verif, displayName: name }; return { auth: { uid, token: { email, email_verified: verif, name } } }; };
const chama = (fn, c, data) => F[fn](Object.assign({}, c, { data }));
let falhas = 0;
const ok = (cond, msg) => { console.log((cond ? "✔ " : "✘ ") + msg); if (!cond) falhas++; };
const erro = async (p, code, msg) => { try { await p; ok(false, msg + " (não deu erro)"); } catch (e) { ok(e.code === code, msg + " → " + e.code + ": " + e.message); } };
const daqui = dias => new Date(Date.now() + dias * 864e5).toISOString();

(async () => {
  const titular = conta("u1", "pai@x.com", true, "Pai");
  const filho = conta("u2", "filho@x.com");
  const naoVerif = conta("u3", "tia@x.com", false);
  // 1. compra individual vitalícia
  compras["TOKEN-TESTE-1"] = { productId: "evangelista_premium_b1_c2", purchaseState: 0 };
  let r = await chama("verificarCompra", titular, { tipo: "vitalicio", token: "TOKEN-TESTE-1" });
  ok(r.tipo === "vitalicio" && r.origem === "play", "vitalício individual libera");
  await erro(chama("verificarCompra", filho, { tipo: "vitalicio", token: "TOKEN-TESTE-1" }), "permission-denied", "mesma compra em outra conta é recusada");
  // 2. upgrade para família vitalícia
  compras["TOKEN-TESTE-2"] = { productId: "evans_upgrade_familia_vitalicio", purchaseState: 0 };
  r = await chama("verificarCompra", titular, { tipo: "upgrade_familia_vitalicio", token: "TOKEN-TESTE-2" });
  ok(r.titularFamilia === true, "upgrade cria a família");
  // 3. convidar membros
  let f = await chama("familia", titular, { acao: "adicionar", email: "Filho@X.com " });
  ok(f.membros.includes("filho@x.com"), "membro adicionado (e-mail normalizado)");
  ok(store.get("direitos/u2").tipo === "vitalicio" && store.get("direitos/u2").origem === "familia" && store.get("direitos/u2").familiaDe === "Pai", "membro com conta já ganha acesso");
  await chama("familia", titular, { acao: "adicionar", email: "tia@x.com" });
  r = await chama("meuAcesso", naoVerif, {});
  ok(r.tipo === null, "membro com e-mail NÃO confirmado não ganha acesso");
  await chama("familia", titular, { acao: "adicionar", email: "a@x.com" });
  await chama("familia", titular, { acao: "adicionar", email: "b@x.com" });
  await erro(chama("familia", titular, { acao: "adicionar", email: "c@x.com" }), "resource-exhausted", "limite de 4 membros");
  await erro(chama("familia", titular, { acao: "adicionar", email: "pai@x.com" }), "invalid-argument", "titular não se adiciona");
  await erro(chama("familia", filho, { acao: "ver" }), "failed-precondition", "membro não gerencia a família");
  f = await chama("familia", titular, { acao: "remover", email: "filho@x.com" });
  ok(!f.membros.includes("filho@x.com") && store.get("direitos/u2").tipo === null, "removido perde o acesso na hora");
  await erro(chama("familia", titular, { acao: "remover", email: "a@x.com" }), "failed-precondition", "só 1 remoção a cada 30 dias");
  // 4. upgrade sem plano individual é recusado
  const outro = conta("u4", "outro@x.com");
  compras["TOKEN-TESTE-3"] = { productId: "evans_upgrade_familia_anual", purchaseState: 0 };
  await erro(chama("verificarCompra", outro, { tipo: "upgrade_familia_anual", token: "TOKEN-TESTE-3" }), "failed-precondition", "upgrade anual sem plano anual é recusado");
  // 5. família anual (assinatura pré-paga)
  compras["TOKEN-TESTE-4"] = { subscriptionState: "SUBSCRIPTION_STATE_ACTIVE", lineItems: [{ productId: "evans_familia_anual", expiryTime: daqui(365) }] };
  r = await chama("verificarCompra", outro, { tipo: "familia_anual", token: "TOKEN-TESTE-4" });
  ok(r.tipo === "anual" && r.titularFamilia, "família anual libera o titular");
  // 6. upgrade anual com plano anual
  const mae = conta("u5", "mae@x.com");
  compras["TOKEN-TESTE-5"] = { subscriptionState: "SUBSCRIPTION_STATE_ACTIVE", lineItems: [{ productId: "evans_premium_anual", expiryTime: daqui(200) }] };
  await chama("verificarCompra", mae, { tipo: "anual", token: "TOKEN-TESTE-5" });
  compras["TOKEN-TESTE-6"] = { productId: "evans_upgrade_familia_anual", purchaseState: 0 };
  r = await chama("verificarCompra", mae, { tipo: "upgrade_familia_anual", token: "TOKEN-TESTE-6" });
  ok(r.titularFamilia && store.get("familias/u5").ate === store.get("fontes/u5").play.ate, "upgrade anual: família com a mesma validade do plano individual");
  // 7. conta antiga (direito sem origem) continua valendo
  const antigo = conta("u6", "antigo@x.com");
  store.set("direitos/u6", { tipo: "anual", ate: daqui(100) });
  r = await chama("meuAcesso", antigo, {});
  ok(r.tipo === "anual" && r.origem === "play", "direito antigo (antes desta versão) é mantido");
  // 8. painel: só admin cria instituição
  const admin = conta("a0", "evangelistaps@gmail.com");
  const prof = conta("p1", "prof@facul.edu.br");
  await erro(chama("painel", prof, { acao: "salvarInstituicao", nome: "X", ate: daqui(30) }), "permission-denied", "professor não cria instituição");
  const { id: inst } = await chama("painel", admin, { acao: "salvarInstituicao", nome: "Faculdade Teste", tipo: "piloto", licencas: 2, ate: daqui(30), professores: "prof@facul.edu.br" });
  let eu = await chama("painel", prof, { acao: "eu" });
  ok(eu.instituicoes.length === 1 && !eu.admin, "professor vê a sua instituição");
  const { id: turma } = await chama("painel", prof, { acao: "criarTurma", instituicaoId: inst, nome: "Inglês 1" });
  await chama("painel", prof, { acao: "alunos", turmaId: turma, adicionar: "filho@x.com, aluna@facul.edu.br" });
  ok(store.get("direitos/u2").origem === "instituicao" && store.get("direitos/u2").instituicao === "Faculdade Teste", "aluno com conta ganha acesso pela instituição");
  ok((store.get("direitos/u2").acompanhadoPor || []).includes("Faculdade Teste"), "aluno sabe que a instituição acompanha o progresso");
  await erro(chama("painel", prof, { acao: "alunos", turmaId: turma, adicionar: ["terceiro@facul.edu.br"] }), "resource-exhausted", "não passa do número de licenças");
  const estranho = conta("p2", "intruso@x.com");
  await erro(chama("painel", estranho, { acao: "relatorio", turmaId: turma }), "permission-denied", "outro professor não vê a turma");
  // relatório
  store.set("alunos/u2", { nome: "Filho", atualizado: Date.now(), estado_en2: JSON.stringify({ prog: { 401: { melhor: 50, feita: true }, 402: { melhor: 40, feita: true } }, dias: [new Date().toISOString().slice(0, 10)] }) });
  const rel = await chama("painel", prof, { acao: "relatorio", turmaId: turma });
  const linha = rel.alunos.find(a => a.email === "filho@x.com");
  ok(linha && linha.mediaGeral === 45 && /reforço/.test(linha.diagnostico) && linha.cursos[0].licoesFeitas === 2, "relatório: média 45 → precisa de reforço");
  ok(rel.alunos.find(a => a.email === "aluna@facul.edu.br").temConta === false, "relatório: aluno sem conta aparece");
  // instituição vencida tira o acesso
  await chama("painel", admin, { acao: "salvarInstituicao", id: inst, nome: "Faculdade Teste", licencas: 2, ate: daqui(-1), professores: ["prof@facul.edu.br"] });
  ok(store.get("direitos/u2").tipo === null, "licença vencida tira o acesso na hora");
  // vitalício + família: fica o melhor
  await chama("painel", admin, { acao: "salvarInstituicao", id: inst, nome: "Faculdade Teste", licencas: 2, ate: daqui(60), professores: ["prof@facul.edu.br"] });
  // 9. convênio
  await chama("painel", admin, { acao: "salvarConvenio", codigo: "facul30", nome: "Faculdade Teste", dominio: "@facul.edu.br" });
  await erro(chama("usarConvenio", filho, { codigo: "FACUL30" }), "permission-denied", "convênio com domínio recusa outro e-mail");
  const aluna = conta("u7", "aluna@facul.edu.br");
  const cv = await chama("usarConvenio", aluna, { codigo: "facul30" });
  ok(cv.codigo === "FACUL30" && cv.desconto === 30, "convênio aceito");
  r = await chama("meuAcesso", aluna, {});
  ok(r.convenio && r.convenio.codigo === "FACUL30" && r.origem === "instituicao", "convênio e instituição convivem");
  compras["TOKEN-TESTE-7"] = { productId: "evans_convenio_vitalicio", purchaseState: 0 };
  r = await chama("verificarCompra", aluna, { tipo: "convenio_vitalicio", token: "TOKEN-TESTE-7" });
  ok(r.tipo === "vitalicio" && r.origem === "play", "compra com desconto do convênio: vitalício vale mais que a licença");
  await erro(chama("verificarCompra", aluna, { tipo: "qualquer", token: "TTTTTTTTTTT" }), "invalid-argument", "produto desconhecido");
  // 10. presentes do administrador
  await erro(chama("painel", prof, { acao: "darPresente", email: "amigo@x.com", duracao: "vitalicio" }), "permission-denied", "professor não dá presente");
  let pr = await chama("painel", admin, { acao: "darPresente", email: " Amigo@X.com ", duracao: "anual", nome: "Amigo" });
  ok(pr.email === "amigo@x.com" && pr.tipo === "anual" && pr.temConta === false, "presente de 1 ano para quem ainda não tem conta");
  const amigo = conta("u8", "amigo@x.com");
  r = await chama("meuAcesso", amigo, {});
  ok(r.tipo === "anual" && r.origem === "presente", "ao entrar, o presenteado ganha o acesso");
  const falso = conta("u9", "amigo2@x.com", false);
  await chama("painel", admin, { acao: "darPresente", email: "amigo2@x.com", duracao: "vitalicio" });
  r = await chama("meuAcesso", falso, {});
  ok(r.tipo === null, "presente não vale com e-mail não confirmado");
  await chama("painel", admin, { acao: "darPresente", email: "amigo@x.com", duracao: "vitalicio" });
  ok(store.get("direitos/u8").tipo === "vitalicio", "trocar para vitalício vale na hora");
  await erro(chama("painel", admin, { acao: "darPresente", email: "amigo@x.com", duracao: "data", ate: daqui(-2) }), "invalid-argument", "data no passado é recusada");
  await chama("painel", admin, { acao: "darPresente", email: "amigo@x.com", duracao: "data", ate: daqui(10) });
  ok(store.get("direitos/u8").tipo === "anual", "presente até uma data");
  const lista = await chama("painel", admin, { acao: "listarPresentes" });
  ok(lista.length === 2 && lista.some(p => p.email === "amigo@x.com"), "lista de presentes");
  await chama("painel", admin, { acao: "cancelarPresente", email: "amigo@x.com" });
  ok(store.get("direitos/u8").tipo === null, "presente cancelado tira o acesso na hora");
  await chama("painel", admin, { acao: "darPresente", email: "pai@x.com", duracao: "anual" });
  ok(store.get("direitos/u1").tipo === "vitalicio" && store.get("direitos/u1").origem === "play", "presente anual não tira o vitalício que a pessoa já comprou");
  // 11. ligas semanais
  const lg = require("./logica");
  r = await chama("ligas", titular, { acao: "ver" });
  ok(r.participa === false, "ligas: quem não entrou não participa");
  await erro(chama("ligas", naoVerif, { acao: "entrar", apelido: "Tia" }), "permission-denied", "ligas: precisa de e-mail confirmado");
  await erro(chama("ligas", titular, { acao: "entrar", apelido: "a@b.com" }), "invalid-argument", "ligas: apelido com @ é recusado");
  await erro(chama("ligas", titular, { acao: "entrar", apelido: "M3rd4 total" }), "invalid-argument", "ligas: palavrão disfarçado é recusado");
  r = await chama("ligas", titular, { acao: "entrar", apelido: "  Pai   Leão ", avatar: 3 });
  ok(r.participa && r.apelido === "Pai Leão" && r.liga === 0 && r.membros.length === 1 && r.membros[0].eu, "ligas: entrou na liga Bronze");
  r = await chama("ligas", titular, { acao: "pontuar", curso: "en2", total: 5000 });
  ok(r.membros[0].p === 0, "ligas: o progresso antigo não conta (só marca o ponto de partida)");
  r = await chama("ligas", titular, { acao: "pontuar", curso: "en2", total: 5300 });
  ok(r.membros[0].p === 300, "ligas: ganhou 300 pontos");
  await chama("ligas", filho, { acao: "entrar", apelido: "Filhão" });
  await chama("ligas", filho, { acao: "pontuar", curso: "es", total: 100 });
  r = await chama("ligas", filho, { acao: "pontuar", curso: "es", total: 600 });
  ok(r.membros.length === 2 && r.membros[0].a === "Filhão" && r.membros[0].p === 500 && r.membros[0].eu && !r.membros[0].uid, "ligas: ranking do grupo, sem expor o uid");
  r = await chama("ligas", filho, { acao: "pontuar", curso: "es", total: 99999 });
  ok(r.membros[0].p === 2000 && r.limiteDia === 2000, "ligas: limite de pontos por dia");
  r = await chama("ligas", filho, { acao: "pontuar", curso: "es", total: 50 });
  ok(r.membros[0].p === 2000, "ligas: pontos que diminuem não tiram nada");
  await erro(chama("ligas", filho, { acao: "pontuar", curso: "../x", total: 1 }), "invalid-argument", "ligas: curso inválido");
  // virada da semana: filho (1º) sobe, pai fica
  for (const u of ["u1", "u2"]) { const p = store.get("ligaPerfis/" + u); p.semana = "2000-01-03"; store.set("ligaPerfis/" + u, p); }
  r = await chama("ligas", filho, { acao: "ver" });
  ok(r.liga === 1 && r.resultado && r.resultado.mudou === 1 && r.resultado.posicao === 1 && r.membros.length === 1, "ligas: o 1º colocado sobe para a Prata");
  r = await chama("ligas", titular, { acao: "ver" });
  ok(r.liga === 0 && r.resultado.posicao === 2, "ligas: o 2º de 2 fica no Bronze");
  // na Prata, semana sem estudar: desce
  { const p = store.get("ligaPerfis/u2"); p.semana = "2000-01-10"; store.set("ligaPerfis/u2", p); }
  r = await chama("ligas", filho, { acao: "ver" });
  ok(r.liga === 0 && r.resultado.mudou === -1, "ligas: semana com 0 pontos desce de liga");
  r = await chama("ligas", filho, { acao: "perfil", apelido: "Filho Novo", avatar: 5 });
  ok(r.membros.find(m => m.eu).a === "Filho Novo", "ligas: trocar o apelido muda no ranking");
  ok(lg.zonas(30, 2).sobem === 7 && lg.zonas(30, 2).descem === 5 && lg.zonas(1, 0).sobem === 1 && lg.zonas(5, 4).sobem === 0, "ligas: zonas de subida e descida");
  r = await chama("ligas", filho, { acao: "sair" });
  ok(r.participa === false && !store.get("ligaPerfis/u2") && [...store.entries()].every(([k, v]) => !k.startsWith("ligaGrupos/") || !v.membros.u2), "ligas: sair apaga o perfil e tira do grupo");
  r = await chama("ligas", titular, { acao: "ver" });
  ok(r.membros.length === 1 && r.membros[0].eu, "ligas: quem saiu some do ranking");
  // 12. amigos
  const ana = conta("u20", "ana@x.com"), beto = conta("u21", "beto@x.com");
  await chama("ligas", ana, { acao: "entrar", apelido: "Ana" });
  await chama("ligas", beto, { acao: "entrar", apelido: "Beto" });
  let am = await chama("ligas", ana, { acao: "amigos" });
  ok(/^[A-Z2-9]{8}$/.test(am.codigo) && am.amigos.length === 1 && am.amigos[0].eu, "amigos: código criado e lista só comigo");
  const codAna = am.codigo;
  const caio = conta("u22", "caio@x.com");
  let vc = await chama("ligas", caio, { acao: "verCodigo", codigo: codAna });
  ok(vc.amigo.a === "Ana" && vc.participa === false, "amigos: convite mostra quem convidou para quem ainda não está nas ligas");
  await erro(chama("ligas", caio, { acao: "adicionarAmigo", codigo: codAna }), "failed-precondition", "amigos: precisa entrar nas ligas para adicionar");
  vc = await chama("ligas", beto, { acao: "verCodigo", codigo: codAna.toLowerCase().slice(0, 4) + "-" + codAna.slice(4) });
  ok(vc.amigo.a === "Ana" && !vc.jaAmigo && !vc.voceMesmo, "amigos: ver quem é pelo código (aceita minúscula e hífen)");
  await erro(chama("ligas", ana, { acao: "adicionarAmigo", codigo: codAna }), "invalid-argument", "amigos: não adiciona a si mesmo");
  await erro(chama("ligas", beto, { acao: "adicionarAmigo", codigo: "ZZZZZZZZ" }), "not-found", "amigos: código que não existe");
  await chama("ligas", beto, { acao: "pontuar", curso: "en2", total: 10, seq: 4 });
  await chama("ligas", beto, { acao: "pontuar", curso: "en2", total: 410, seq: 4 });
  am = await chama("ligas", beto, { acao: "adicionarAmigo", codigo: codAna });
  ok(am.amigos.length === 2 && am.amigos[0].a === "Beto" && am.amigos[0].p === 400 && am.amigos[0].seq === 4 && am.amigos[1].a === "Ana", "amigos: ranking com pontos da semana e dias seguidos");
  ok(!JSON.stringify(am).includes("u20"), "amigos: não expõe o uid");
  am = await chama("ligas", ana, { acao: "amigos" });
  ok(am.amigos.some(m => m.a === "Beto"), "amigos: amizade vale dos dois lados");
  { const p = store.get("ligaPerfis/u21"); p.semana = "2000-01-03"; store.set("ligaPerfis/u21", p); }
  am = await chama("ligas", ana, { acao: "amigos" });
  ok(am.amigos.find(m => m.a === "Beto").p === 0, "amigos: semana passada não conta");
  await chama("ligas", ana, { acao: "removerAmigo", codigo: am.amigos.find(m => m.a === "Beto").codigo });
  am = await chama("ligas", beto, { acao: "amigos" });
  ok(am.amigos.length === 1, "amigos: remover desfaz dos dois lados");
  await chama("ligas", beto, { acao: "adicionarAmigo", codigo: codAna });
  await chama("ligas", ana, { acao: "sair" });
  am = await chama("ligas", beto, { acao: "amigos" });
  ok(am.amigos.length === 1 && !store.get("ligaCodigos/" + codAna), "amigos: quem sai das ligas some da lista e o código é apagado");
  // 13. denunciar, bloquear, cutucar, reagir, perfil, conquistas
  const d1 = conta("u30", "d1@x.com"), d2 = conta("u31", "d2@x.com"), d3 = conta("u32", "d3@x.com"), d4 = conta("u33", "d4@x.com");
  for (const [cc, nome] of [[d1, "Dora"], [d2, "Davi"], [d3, "Dani"], [d4, "Malcriado"]]) await chama("ligas", cc, { acao: "entrar", apelido: nome });
  let vg = await chama("ligas", d1, { acao: "ver" });
  const idMal = vg.membros.find(m => m.a === "Malcriado").id;
  ok(/^[0-9a-f]{12}$/.test(idMal) && !vg.membros.find(m => m.eu).id, "ranking: cada aluno tem um id opaco (o meu não aparece)");
  let pf = await chama("ligas", d1, { acao: "verPerfil", id: idMal });
  ok(pf.a === "Malcriado" && !pf.amigo && Array.isArray(pf.conquistas), "perfil de aluno do mesmo grupo");
  await erro(chama("ligas", d1, { acao: "verPerfil", id: "000000000000" }), "not-found", "perfil: id que não existe");
  const idBeto = store.get("ligaPerfis/u21").pid;
  { const gg = store.get("ligaGrupos/" + store.get("ligaPerfis/u30").grupo); delete gg.membros.u21; store.set("ligaGrupos/" + store.get("ligaPerfis/u30").grupo, gg); }
  await erro(chama("ligas", d1, { acao: "verPerfil", id: idBeto }), "permission-denied", "perfil: não vê quem não é amigo nem do grupo");
  await chama("ligas", d1, { acao: "reagir", id: idMal, emoji: "👏" });
  await erro(chama("ligas", d1, { acao: "reagir", id: idMal, emoji: "👏" }), "resource-exhausted", "reação: uma por dia");
  await erro(chama("ligas", d1, { acao: "reagir", id: idMal, emoji: "💩" }), "invalid-argument", "reação: só as prontas");
  await erro(chama("ligas", d1, { acao: "cutucar", id: idMal }), "permission-denied", "cutucar: só amigos");
  let vm = await chama("ligas", d4, { acao: "ver" });
  ok(vm.recados && vm.recados[0].e === "👏" && vm.recados[0].a === "Dora", "reação chega para quem recebeu");
  vm = await chama("ligas", d4, { acao: "ver" });
  ok(!vm.recados, "reação chega só uma vez");
  // amizade d1-d2 e cutucada
  const cd2 = (await chama("ligas", d2, { acao: "amigos" })).codigo;
  await chama("ligas", d1, { acao: "adicionarAmigo", codigo: cd2 });
  const idDavi = vg.membros.find(m => m.a === "Davi").id;
  await chama("ligas", d1, { acao: "cutucar", id: idDavi });
  vm = await chama("ligas", d2, { acao: "amigos" });
  ok(vm.recados && vm.recados[0].t === "cutucar" && vm.recados[0].a === "Dora", "cutucada chega para o amigo");
  ok(vm.conquistas.includes("amigos1"), "conquista: primeiro amigo");
  await chama("ligas", d2, { acao: "pontuar", curso: "es", total: 0, seq: 8 });
  await chama("ligas", d2, { acao: "pontuar", curso: "es", total: 100, seq: 8 });
  pf = await chama("ligas", d1, { acao: "verPerfil", id: idDavi });
  ok(pf.amigo && pf.estudouHoje && pf.seq === 8 && pf.conquistas.includes("seq7") && pf.cutucouHoje, "perfil do amigo: estudou hoje, sequência e conquista");
  { const e = store.get("ligaPerfis/u30"); e.enviados = {}; store.set("ligaPerfis/u30", e); }
  await erro(chama("ligas", d1, { acao: "cutucar", id: idDavi }), "failed-precondition", "cutucar: não lembra quem já estudou hoje");
  // denúncias: 3 pessoas trocam o apelido
  await chama("ligas", d1, { acao: "denunciar", id: idMal, motivo: "apelido" });
  vg = await chama("ligas", d1, { acao: "ver" });
  ok(vg.membros.find(m => m.id === idMal).oculto, "quem denuncia deixa de ver o apelido");
  await chama("ligas", d2, { acao: "denunciar", id: idMal });
  ok(store.get("ligaPerfis/u33").apelido === "Malcriado", "2 denúncias ainda não trocam");
  await chama("ligas", d3, { acao: "denunciar", id: idMal });
  vg = await chama("ligas", d3, { acao: "ver" });
  ok(/^Aluno [0-9A-F]{4}$/.test(store.get("ligaPerfis/u33").apelido), "3 denúncias trocam o apelido na hora");
  let den = await chama("painel", admin, { acao: "listarDenuncias" });
  ok(den.length === 1 && den[0].total === 3 && den[0].apelido === "Malcriado" && /^Aluno/.test(den[0].apelidoAtual), "painel: lista de denúncias");
  await erro(chama("painel", prof, { acao: "listarDenuncias" }), "permission-denied", "painel: professor não vê denúncias");
  await chama("painel", admin, { acao: "resolverDenuncia", alvoPid: idMal, resolucao: "remover" });
  ok(!store.get("ligaPerfis/u33") && (await chama("painel", admin, { acao: "listarDenuncias" })).length === 0, "painel: tirar das ligas resolve a denúncia");
  // bloquear desfaz a amizade e impede adicionar de novo
  await chama("ligas", d2, { acao: "bloquear", id: vg.membros.find(m => m.a === "Dora").id });
  ok(!(store.get("ligaPerfis/u30").amigos || []).includes("u31") && !(store.get("ligaPerfis/u31").amigos || []).includes("u30"), "bloquear desfaz a amizade");
  await erro(chama("ligas", d1, { acao: "adicionarAmigo", codigo: cd2 }), "not-found", "bloqueado não consegue adicionar de novo");
  // prêmio: 1º lugar com grupo de 5 ativos e 300+ pontos
  const gid = store.get("ligaPerfis/u30").grupo, g = store.get("ligaGrupos/" + gid);
  const extra = ["x1", "x2", "x3"]; extra.forEach((u, k) => { g.membros[u] = { a: "Extra" + k, v: 0, p: 50 + k, t: new Date().toISOString(), i: "abcdef00000" + k }; });
  g.membros.u30.p = 900; g.membros.u31.p = 400; g.membros.u32.p = 100; store.set("ligaGrupos/" + gid, g);
  for (const u of ["u30", "u31"]) { const p = store.get("ligaPerfis/" + u); p.semana = "2000-01-03"; store.set("ligaPerfis/" + u, p); }
  vg = await chama("ligas", d1, { acao: "ver" });
  ok(vg.resultado.posicao === 1 && vg.resultado.premioDias === 7 && vg.conquistas.includes("vitoria") && vg.conquistas.includes("premio"), "prêmio: 1º lugar ganha 7 dias de Premium");
  r = await chama("meuAcesso", d1, {});
  ok(r.tipo === "anual" && r.origem === "premio" && Math.round((new Date(r.ate) - Date.now()) / 864e5) === 7, "prêmio: Premium liberado por 7 dias");
  vg = await chama("ligas", d2, { acao: "ver" });
  ok(!vg.resultado.premioDias && store.get("ligaPerfis/u31").podios === 1, "prêmio: 2º lugar não ganha (mas conta pódio)");
  // 14. notificações no celular
  const n1 = conta("u40", "n1@x.com"), n2 = conta("u41", "n2@x.com");
  await chama("ligas", n1, { acao: "entrar", apelido: "Nina" });
  await chama("ligas", n2, { acao: "entrar", apelido: "Nuno" });
  await erro(chama("notificacoes", n1, { acao: "registrar", token: "x" }), "invalid-argument", "push: token inválido");
  let nt = await chama("notificacoes", n1, { acao: "registrar", token: "token-nina-aparelho-1-aaaaaaaaaaaa", lang: "es", tz: "Europe/Madrid" });
  ok(nt.ligado && store.get("push/u40").lang === "es", "push: aparelho registrado com idioma e fuso");
  await chama("notificacoes", n1, { acao: "registrar", token: "ruim-token-desinstalado-aaaaaaaaaaaa", lang: "es", tz: "Europe/Madrid" });
  await chama("notificacoes", n2, { acao: "registrar", token: "token-nuno-aparelho-1-aaaaaaaaaaaa", lang: "pt" });
  const cn2 = (await chama("ligas", n2, { acao: "amigos" })).codigo;
  enviados.length = 0;
  await chama("ligas", n1, { acao: "adicionarAmigo", codigo: cn2 });
  ok(enviados.length === 1 && enviados[0].notification.body.includes("Nina") && enviados[0].data.rota === "ligas/amigos", "push: novo amigo avisa o outro");
  // ultrapassagem: Nuno faz 300, Nina passa com 500
  await chama("ligas", n2, { acao: "pontuar", curso: "en2", total: 0 }); await chama("ligas", n2, { acao: "pontuar", curso: "en2", total: 300 });
  await chama("ligas", n1, { acao: "pontuar", curso: "en2", total: 0 });
  const hLocal = new Intl.DateTimeFormat("en-GB", { hour: "numeric", hourCycle: "h23", timeZone: "America/Sao_Paulo" }).format(new Date());
  enviados.length = 0;
  await chama("ligas", n1, { acao: "pontuar", curso: "en2", total: 500 });
  const noturno = +hLocal >= 22 || +hLocal < 8;
  ok(noturno ? enviados.length === 0 : enviados.some(m => m.tokens[0].startsWith("token-nuno") && /Nina passou você/.test(m.notification.title)), "push: avisa quem foi ultrapassado (em silêncio de noite)");
  enviados.length = 0;
  await chama("ligas", n2, { acao: "pontuar", curso: "en2", total: 900 });
  const pr2 = enviados.find(m => m.tokens.includes("token-nina-aparelho-1-aaaaaaaaaaaa"));
  const hMad = +new Intl.DateTimeFormat("en-GB", { hour: "numeric", hourCycle: "h23", timeZone: "Europe/Madrid" }).format(new Date());
  ok(hMad >= 22 || hMad < 8 ? !pr2 : pr2 && /te ha adelantado/.test(pr2.notification.title) && !(store.get("push/u40").tokens || []).some(t => t.t.startsWith("ruim")), "push: no idioma do aluno e apaga o aparelho que saiu");
  enviados.length = 0;
  await chama("ligas", n2, { acao: "pontuar", curso: "en2", total: 900 });
  await chama("ligas", n1, { acao: "pontuar", curso: "en2", total: 1500 });
  ok(!enviados.some(m => m.tokens[0].startsWith("token-nuno")), "push: no máximo 1 aviso de ultrapassagem a cada 3 horas");
  await chama("notificacoes", n2, { acao: "desligar" });
  enviados.length = 0;
  { const e = store.get("push/u41"); e.ultimos = {}; store.set("push/u41", e); }
  await chama("ligas", n1, { acao: "reagir", id: (await chama("ligas", n1, { acao: "amigos" })).amigos.find(m => m.a === "Nuno").id, emoji: "🎉" });
  ok(enviados.length === 0, "push: desligado não recebe");
  await chama("notificacoes", n2, { acao: "ligar" });
  // agendados
  { const e = store.get("push/u41"); e.ultimos = {}; e.nDia = 0; store.set("push/u41", e); const f = store.get("push/u40"); f.ultimos = {}; f.nDia = 0; store.set("push/u40", f); }
  { const p = store.get("ligaPerfis/u41"); p.seq = 9; p.dia = "2000-01-01"; store.set("ligaPerfis/u41", p); }
  enviados.length = 0;
  const ns = await F.avisoSequencia();
  ok(ns >= 1 && enviados.some(m => /9 dias/.test(m.notification.title)), "push: lembrete de sequência para quem não estudou hoje");
  enviados.length = 0;
  const nf = await F.avisoLigaFechando();
  ok(typeof nf === "number", "push: aviso de liga fechando roda (" + nf + " avisos)");
  const gN = store.get("ligaPerfis/u40").grupo, gg = store.get("ligaGrupos/" + gN);
  gg.semana = new Date(Date.now() - 7 * 864e5).toISOString().slice(0, 10);   // finge que foi a semana passada
  { const t = new Date(Date.now() - 3 * 864e5 - 3 * 36e5); const dow = (t.getUTCDay() + 6) % 7; gg.semana = new Date(Date.UTC(t.getUTCFullYear(), t.getUTCMonth(), t.getUTCDate() - dow)).toISOString().slice(0, 10); }
  store.set("ligaGrupos/" + gN, gg);
  enviados.length = 0;
  const nr = await F.avisoResultado();
  ok(nr >= 1 && enviados.some(m => /subiu|Subiste|continua|Sigues/.test(m.notification.title)), "push: resultado da semana na segunda");
  await chama("notificacoes", n1, { acao: "apagar" });
  ok(!store.get("push/u40"), "push: apagar ao excluir a conta");
  console.log(falhas ? `\n${falhas} FALHA(S)` : "\nTudo certo.");
  process.exit(falhas ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });

// Evans Languages — painel do professor e do administrador (só no site)
// Tudo passa pela função "painel" do servidor, que confere quem é professor de qual instituição.
// Made by Evangelista PS
const CFG = window.EF_CONFIG || {};
const $ = id => document.getElementById(id);
const esc = s => String(s == null ? "" : s).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const data = iso => iso ? new Date(iso).toLocaleDateString("pt-BR", { timeZone: "America/Sao_Paulo" }) : "—";   // datas das licenças no horário de Brasília
const mostrar = (id, sim) => $(id).classList.toggle("oculto", !sim);
const TIPOS = { privada: "Institucional", publica: "Social (escola pública)", ong: "Social (ONG)", empresa: "Empresa", piloto: "Turma piloto" };

let fb = null, eu = null, instAtual = null, turmaAtual = null, relatorio = null;

async function carregarFirebase() {
  const base = new URL("vendor/firebase/", document.baseURI).href;
  let M, A;
  try { [M, A] = await Promise.all([import(base + "firebase-app.js"), import(base + "firebase-auth.js")]); }
  catch (e) { const v = CFG.firebaseVersao || "12.19.0"; [M, A] = await Promise.all([import(`https://www.gstatic.com/firebasejs/${v}/firebase-app.js`), import(`https://www.gstatic.com/firebasejs/${v}/firebase-auth.js`)]); }
  const app = M.initializeApp(CFG.firebase);
  const auth = A.getAuth(app);
  fb = { auth, A };
}

const urlFuncao = nome => (CFG.funcoesUrl || String(CFG.verificarCompraUrl || "").replace(/[^/]+$/, "")) + nome;
async function painel(acao, dados) {
  const u = fb.auth.currentUser;
  const r = await fetch(urlFuncao("painel"), { method: "POST",
    headers: { "Content-Type": "application/json", Authorization: "Bearer " + await u.getIdToken() },
    body: JSON.stringify({ data: Object.assign({ acao }, dados || {}) }) });
  const j = await r.json().catch(() => ({}));
  if (j.error) throw new Error(j.error.message || "Erro no servidor.");
  if (!r.ok) throw new Error("Erro no servidor (" + r.status + ").");
  return j.result;
}
async function tentar(fn, msgEl) {
  try { return await fn(); } catch (e) { if (msgEl) { msgEl.textContent = e.message; msgEl.className = "erro"; } else alert(e.message); return null; }
}

// ---------- entrar / sair ----------
$("bGoogle").onclick = async () => {
  $("eErro").textContent = "";
  try { await fb.A.signInWithPopup(fb.auth, new fb.A.GoogleAuthProvider()); } catch (e) { $("eErro").textContent = "Não foi possível entrar com o Google."; }
};
$("fEntrar").onsubmit = async e => {
  e.preventDefault(); $("eErro").textContent = "";
  try { await fb.A.signInWithEmailAndPassword(fb.auth, $("eEmail").value.trim(), $("eSenha").value); }
  catch (er) { $("eErro").textContent = "E-mail ou senha incorretos."; }
};
$("bSair").onclick = () => fb.A.signOut(fb.auth);

async function iniciarPainel(u) {
  if (!u.emailVerified) {
    $("status").textContent = "Confirme o seu e-mail (veja a caixa de entrada) e depois recarregue esta página.";
    mostrar("vEntrar", false); mostrar("vPainel", true); return;
  }
  $("quem").textContent = "Conectado como " + u.email;
  eu = await tentar(() => painel("eu"), $("status"));
  if (!eu) return;
  $("status").textContent = eu.admin ? "Você é o administrador: cadastre instituições, professores e convênios, e dê o curso de presente." : "Escolha a instituição para ver as turmas.";
  mostrar("vEntrar", false); mostrar("vPainel", true); mostrar("vAdmin", eu.admin);
  desenharInstituicoes();
  if (eu.admin) { carregarConvenios(); carregarPresentes(); carregarDenuncias(); }
  if (eu.instituicoes.length === 1) abrirInstituicao(eu.instituicoes[0].id);
}

// ---------- instituições ----------
function desenharInstituicoes() {
  const lista = eu.instituicoes.slice().sort((a, b) => String(a.nome).localeCompare(b.nome));
  mostrar("semInst", !lista.length && !eu.admin);
  $("instLista").innerHTML = lista.map(i => {
    const vencida = i.ate && new Date(i.ate) < new Date();
    return `<tr><td><b>${esc(i.nome)}</b>${i.ativa === false ? ' <span class="erro">(suspensa)</span>' : ""}</td><td>${esc(TIPOS[i.tipo] || i.tipo)}</td><td>${esc(i.licencas)}</td>
      <td class="${vencida ? "erro" : ""}">${data(i.ate)}</td>
      <td class="linha"><button class="bt sec" data-abrir="${esc(i.id)}">Turmas</button>${eu.admin ? `<button class="bt sec" data-editar="${esc(i.id)}">Editar</button>` : ""}</td></tr>`;
  }).join("") || `<tr><td colspan="5" class="nota">Nenhuma instituição ainda.</td></tr>`;
  document.querySelectorAll("[data-abrir]").forEach(b => b.onclick = () => abrirInstituicao(b.dataset.abrir));
  document.querySelectorAll("[data-editar]").forEach(b => b.onclick = () => editarInstituicao(b.dataset.editar));
}
function editarInstituicao(id) {
  const i = eu.instituicoes.find(x => x.id === id); if (!i) return;
  const f = $("fInst");
  f.id.value = i.id; f.nome.value = i.nome || ""; f.tipo.value = i.tipo || "privada"; f.cnpj.value = i.cnpj || ""; f.contato.value = i.contato || "";
  f.licencas.value = i.licencas || 1; f.precoAluno.value = i.precoAluno || ""; f.ate.value = (i.ate || "").slice(0, 10);
  f.ativa.value = i.ativa === false ? "0" : "1"; f.professores.value = (i.professores || []).join("\n"); f.observacoes.value = i.observacoes || "";
  $("tInst").textContent = "Editar: " + i.nome; f.scrollIntoView({ behavior: "smooth" });
}
function limparInst() {
  const f = $("fInst"); f.reset(); f.id.value = ""; $("tInst").textContent = "Nova instituição";
  const d = new Date(); d.setFullYear(d.getFullYear() + 1); f.ate.value = d.toISOString().slice(0, 10);
}
$("bNovaInst").onclick = limparInst;
$("fInst").tipo.onchange = e => {   // turma piloto: 30 alunos por 30 dias; social: 50 alunos grátis
  const f = $("fInst"), d = new Date();
  if (e.target.value === "piloto") { f.licencas.value = 30; f.precoAluno.value = 0; d.setDate(d.getDate() + 30); f.ate.value = d.toISOString().slice(0, 10); }
  if (e.target.value === "publica" || e.target.value === "ong") { f.licencas.value = 50; f.precoAluno.value = 0; }
};
$("fInst").onsubmit = async e => {
  e.preventDefault();
  const f = e.target, bt = f.querySelector("button"); bt.disabled = true;
  const r = await tentar(() => painel("salvarInstituicao", {
    id: f.id.value || undefined, nome: f.nome.value, tipo: f.tipo.value, cnpj: f.cnpj.value, contato: f.contato.value,
    licencas: Number(f.licencas.value), precoAluno: Number(f.precoAluno.value || 0), ate: f.ate.value + "T23:59:59-03:00",
    ativa: f.ativa.value === "1", professores: f.professores.value, observacoes: f.observacoes.value
  }), $("instMsg"));
  bt.disabled = false;
  if (r) { $("instMsg").textContent = "Instituição salva."; $("instMsg").className = "ok"; eu = await painel("eu"); desenharInstituicoes(); limparInst(); }
};

// ---------- convênios ----------
async function carregarConvenios() {
  const lista = await tentar(() => painel("listarConvenios")) || [];
  $("convLista").innerHTML = lista.map(c => `<tr><td><b>${esc(c.codigo)}</b></td><td>${esc(c.nome)}</td><td>${esc(c.dominio || "qualquer e-mail")}</td><td>${data(c.ate)}</td></tr>`).join("")
    || `<tr><td colspan="4" class="nota">Nenhum convênio ainda.</td></tr>`;
}
$("fConv").onsubmit = async e => {
  e.preventDefault();
  const f = e.target;
  const r = await tentar(() => painel("salvarConvenio", { codigo: f.codigo.value, nome: f.nome.value, dominio: f.dominio.value, ate: f.ate.value ? f.ate.value + "T23:59:59-03:00" : null }));
  if (r) { f.reset(); carregarConvenios(); }
};

// ---------- presentes ----------
const fPres = $("fPres");
fPres.duracao.onchange = () => { mostrar("presAteL", fPres.duracao.value === "data"); fPres.ate.required = fPres.duracao.value === "data"; };
const nomePresente = p => p.tipo === "vitalicio" ? "Vitalício" : "Até " + data(p.ate);
async function carregarPresentes() {
  const lista = await tentar(() => painel("listarPresentes")) || [];
  $("presLista").innerHTML = lista.map(p => {
    const ativo = p.ativo !== false && (p.tipo === "vitalicio" || new Date(p.ate) > new Date());
    const sit = p.ativo === false ? "Cancelado" : ativo ? "Ativo" : "Vencido";
    return `<tr><td><b>${esc(p.email)}</b>${p.observacoes ? `<div class="nota">${esc(p.observacoes)}</div>` : ""}</td><td>${esc(p.nome || "")}</td><td>${nomePresente(p)}</td><td>${data(p.criado)}</td>
      <td class="${ativo ? "ok" : "nota"}">${sit}</td><td>${ativo ? `<button class="bt nao" data-cancelar="${esc(p.email)}">Cancelar</button>` : ""}</td></tr>`;
  }).join("") || `<tr><td colspan="6" class="nota">Nenhum presente ainda.</td></tr>`;
}
fPres.onsubmit = async e => {
  e.preventDefault();
  const bt = fPres.querySelector("button"); bt.disabled = true; $("presMsg").textContent = "";
  const r = await tentar(() => painel("darPresente", { email: fPres.email.value, nome: fPres.nome.value, duracao: fPres.duracao.value,
    ate: fPres.ate.value ? fPres.ate.value + "T23:59:59-03:00" : null, observacoes: fPres.observacoes.value }), $("presMsg"));
  bt.disabled = false;
  if (!r) return;
  $("presMsg").className = "ok";
  $("presMsg").textContent = `Presente liberado para ${r.email} (${nomePresente(r)}). ` + (r.temConta
    ? "A pessoa já tem conta: o Premium aparece na próxima vez que ela abrir o app ou o site."
    : "A pessoa ainda não tem conta: avise para ela entrar no Evans com este mesmo e-mail.");
  fPres.reset(); mostrar("presAteL", false); fPres.ate.required = false;
  carregarPresentes();
};
$("presLista").onclick = async e => {
  const email = e.target.dataset && e.target.dataset.cancelar;
  if (!email || !confirm(`Cancelar o presente de ${email}? A pessoa perde o Premium na hora.`)) return;
  if (await tentar(() => painel("cancelarPresente", { email }))) carregarPresentes();
};

// ---------- denúncias das ligas ----------
async function carregarDenuncias() {
  const lista = await tentar(() => painel("listarDenuncias")) || [];
  $("denLista").innerHTML = lista.map(d => `<tr><td><b>${esc(d.apelido)}</b></td><td>${d.apelidoAtual ? esc(d.apelidoAtual) : '<span class="nota">saiu das ligas</span>'}</td><td>${d.total}</td><td>${data(d.ultima)}</td>
    <td class="linha"><button class="bt sec" data-den="${esc(d.alvoPid)}" data-r="renomear">Trocar apelido</button><button class="bt nao" data-den="${esc(d.alvoPid)}" data-r="remover">Tirar das ligas</button><button class="bt sec" data-den="${esc(d.alvoPid)}" data-r="ignorar">Ignorar</button></td></tr>`).join("")
    || `<tr><td colspan="5" class="nota">Nenhuma denúncia aberta.</td></tr>`;
}
$("denLista").onclick = async e => {
  const b = e.target.closest("[data-den]"); if (!b) return;
  const txt = { renomear: "Trocar o apelido por \"Aluno XXXX\"?", remover: "Tirar este aluno das ligas? O apelido some de todos os rankings.", ignorar: "Ignorar as denúncias deste apelido?" }[b.dataset.r];
  if (!confirm(txt)) return;
  if (await tentar(() => painel("resolverDenuncia", { alvoPid: b.dataset.den, resolucao: b.dataset.r }))) carregarDenuncias();
};

// ---------- turmas ----------
async function abrirInstituicao(id) {
  instAtual = id; turmaAtual = null; mostrar("vTurma", false);
  const r = await tentar(() => painel("turmas", { instituicaoId: id }));
  if (!r) return;
  mostrar("vInst", true);
  $("instNome").textContent = r.instituicao.nome;
  $("instResumo").textContent = `Licenças: ${r.instituicao.usadas} em uso de ${r.instituicao.licencas} · válida até ${data(r.instituicao.ate)}`;
  desenharTurmas(r.turmas);
  $("vInst").scrollIntoView({ behavior: "smooth" });
}
function desenharTurmas(turmas) {
  $("turmaLista").innerHTML = turmas.map(t => `<tr><td><b>${esc(t.nome)}</b></td><td>${t.alunos}</td><td><button class="bt sec" data-turma="${esc(t.id)}" data-nome="${esc(t.nome)}">Abrir</button></td></tr>`).join("")
    || `<tr><td colspan="3" class="nota">Nenhuma turma ainda. Crie a primeira acima.</td></tr>`;
  document.querySelectorAll("[data-turma]").forEach(b => b.onclick = () => abrirTurma(b.dataset.turma, b.dataset.nome));
}
$("fTurma").onsubmit = async e => {
  e.preventDefault();
  const nome = e.target.nome.value;
  const r = await tentar(() => painel("criarTurma", { instituicaoId: instAtual, nome }));
  if (r) { e.target.reset(); await abrirInstituicao(instAtual); abrirTurma(r.id, nome); }
};
async function abrirTurma(id, nome) {
  turmaAtual = id; relatorio = null; $("bCsv").disabled = true;
  mostrar("vTurma", true); $("turmaNome").textContent = nome; $("turmaMsg").textContent = "";
  await carregarRelatorio();
  $("vTurma").scrollIntoView({ behavior: "smooth" });
}
function classeDiag(d) { return /reforço|Inativo|não/i.test(d) ? "diag-ruim" : /Ótimo/.test(d) ? "diag-bom" : /Ainda/.test(d) ? "diag-alerta" : ""; }
async function carregarRelatorio() {
  $("relLista").innerHTML = `<tr><td colspan="7" class="nota">Carregando…</td></tr>`;
  relatorio = await tentar(() => painel("relatorio", { turmaId: turmaAtual }), $("turmaMsg"));
  if (!relatorio) return;
  $("bCsv").disabled = !relatorio.alunos.length;
  $("relLista").innerHTML = relatorio.alunos.map(a => `<tr>
      <td><b>${esc(a.nome || "—")}</b><br><span class="nota">${esc(a.email)}</span></td>
      <td>${a.ultimoAcesso ? data(a.ultimoAcesso) : "—"}</td><td>${a.diasEstudo30 != null ? a.diasEstudo30 : "—"}</td>
      <td>${(a.cursos || []).map(c => `${esc(c.curso)}: ${c.licoesFeitas}`).join("<br>") || "—"}</td>
      <td>${a.mediaGeral != null ? a.mediaGeral : "—"}</td>
      <td class="${classeDiag(a.diagnostico)}">${esc(a.diagnostico)}</td>
      <td><button class="bt sec" data-rem="${esc(a.email)}">Remover</button></td></tr>`).join("")
    || `<tr><td colspan="7" class="nota">Nenhum aluno nesta turma ainda.</td></tr>`;
  document.querySelectorAll("[data-rem]").forEach(b => b.onclick = async () => {
    if (!confirm("Remover " + b.dataset.rem + " da turma? Ele perde o acesso liberado pela instituição.")) return;
    const r = await tentar(() => painel("alunos", { turmaId: turmaAtual, remover: [b.dataset.rem] }), $("turmaMsg"));
    if (r) { carregarRelatorio(); abrirInstituicaoQuieto(); }
  });
}
// atualiza o número de licenças e de alunos por turma, sem fechar a turma aberta
async function abrirInstituicaoQuieto() {
  const r = await tentar(() => painel("turmas", { instituicaoId: instAtual }));
  if (!r) return;
  $("instResumo").textContent = `Licenças: ${r.instituicao.usadas} em uso de ${r.instituicao.licencas} · válida até ${data(r.instituicao.ate)}`;
  desenharTurmas(r.turmas);
}
$("bAdd").onclick = async () => {
  const v = $("tAdd").value.trim(); if (!v) return;
  $("bAdd").disabled = true;
  const r = await tentar(() => painel("alunos", { turmaId: turmaAtual, adicionar: v }), $("turmaMsg"));
  $("bAdd").disabled = false;
  if (r) { $("tAdd").value = ""; $("turmaMsg").textContent = `${r.adicionados} aluno(s) adicionado(s).`; $("turmaMsg").className = "ok"; carregarRelatorio(); abrirInstituicaoQuieto(); }
};
$("bRel").onclick = carregarRelatorio;
$("bApagar").onclick = async () => {
  if (!confirm("Apagar esta turma? Os alunos perdem o acesso liberado por ela.")) return;
  const r = await tentar(() => painel("apagarTurma", { turmaId: turmaAtual }), $("turmaMsg"));
  if (r) { mostrar("vTurma", false); abrirInstituicao(instAtual); }
};
$("bCsv").onclick = () => {
  if (!relatorio) return;
  const cel = v => `"${String(v == null ? "" : v).replace(/"/g, '""')}"`;
  const linhas = [["Nome", "E-mail", "Tem conta", "Último acesso", "Dias de estudo (30 dias)", "Lições feitas", "Média", "Diagnóstico"]]
    .concat(relatorio.alunos.map(a => [a.nome, a.email, a.temConta ? "sim" : "não", a.ultimoAcesso ? data(a.ultimoAcesso) : "", a.diasEstudo30 ?? "",
      (a.cursos || []).map(c => `${c.curso}: ${c.licoesFeitas}`).join(" | "), a.mediaGeral ?? "", a.diagnostico]));
  const csv = "﻿" + linhas.map(l => l.map(cel).join(";")).join("\r\n");
  const a = document.createElement("a");
  a.href = URL.createObjectURL(new Blob([csv], { type: "text/csv;charset=utf-8" }));
  a.download = `relatorio-${(relatorio.turma || "turma").replace(/[^\w-]+/g, "-")}.csv`; a.click();
};

// ---------- início ----------
(async () => {
  if (!CFG.firebase || !CFG.firebase.apiKey) { $("status").textContent = "O Firebase não está configurado."; return; }
  try { await carregarFirebase(); } catch (e) { $("status").textContent = "Não foi possível carregar. Verifique a internet."; return; }
  limparInst();
  fb.A.onAuthStateChanged(fb.auth, u => {
    if (u) iniciarPainel(u);
    else { $("status").textContent = "Entre com o e-mail de professor."; mostrar("vEntrar", true); mostrar("vPainel", false); }
  });
})();

// Evans Languages — ligas semanais: grupos de até 30 alunos; quem faz mais pontos na semana sobe de liga.
// Só participa quem entra (botão em Progresso); o aluno aparece com apelido e avatar, nunca com nome ou e-mail.
// Os pontos são conferidos pelo servidor (função "ligas"), com limite por dia.
// Made by Evangelista PS
(function () {
  const AVATARES = ["🦊", "🐼", "🐯", "🦁", "🐸", "🐵", "🐧", "🦉", "🐢", "🐬", "🦄", "🐝", "🐙", "🦋", "🐨", "🐺"];
  const CORES = ["#CD7F32", "#B8C4D6", "#FFC23D", "#FF5A8C", "#7FE3FF"];
  const TX = {
    pt: {
      tit: "Ligas semanais", desc: "Dispute com até 30 alunos do mundo inteiro. Quem faz mais pontos na semana sobe de liga!",
      priv: "Você aparece só com o apelido e o avatar que escolher, junto com os seus pontos da semana. O seu nome e o seu e-mail nunca aparecem. Você pode sair quando quiser.",
      entrar: "Entrar nas ligas", apelido: "Apelido (3 a 20 letras)", avatar: "Avatar", comecar: "Começar a competir",
      liga: "Liga {nome}", ver: "Ver ranking", lugar: "{n}º lugar", pts: "pontos esta semana", termina: "Termina em {t}",
      dias: "{d} d {h} h", horas: "{h} h", sobe: "sobem de liga", desce: "descem de liga", voce: "você",
      subiu: "🎉 Você subiu para a liga {nome}! Terminou a semana em {n}º lugar com {p} pontos.",
      desceu: "Você caiu para a liga {nome} (terminou em {n}º lugar). Nesta semana dá para voltar!",
      ficou: "Você continua na liga {nome}: terminou a semana em {n}º lugar com {p} pontos.",
      passou: "🏁 {nome} passou você na liga!", passouVoce: "🔥 Você passou {nome} na liga!",
      sozinho: "Por enquanto só você no grupo. Outros alunos entram ao longo da semana.",
      como: "Como funciona",
      regras: "• A semana vai de segunda a domingo (horário de Brasília).\n• Os pontos que você ganha estudando, em qualquer curso, contam para a liga.\n• No fim da semana, os primeiros colocados sobem de liga (com pelo menos 50 pontos) e os últimos descem.\n• Quem não estudar na semana desce uma liga.\n• Ligas: Bronze, Prata, Ouro, Rubi e Diamante.\n• Contam no máximo {lim} pontos por dia.",
      mudar: "Mudar apelido ou avatar", salvar: "Salvar", sair: "Sair das ligas", sairOk: "Toque de novo para confirmar: o seu apelido sai do ranking.",
      atualizar: "Atualizar", erro: "Não foi possível falar com o servidor. Tente de novo.", carregando: "Carregando o ranking…",
      nomes: ["Bronze", "Prata", "Ouro", "Rubi", "Diamante"]
    },
    es: {
      tit: "Ligas semanales", desc: "Compite con hasta 30 alumnos de todo el mundo. ¡Quien hace más puntos en la semana sube de liga!",
      priv: "Apareces solo con el apodo y el avatar que elijas, junto con tus puntos de la semana. Tu nombre y tu correo nunca aparecen. Puedes salir cuando quieras.",
      entrar: "Entrar en las ligas", apelido: "Apodo (de 3 a 20 letras)", avatar: "Avatar", comecar: "Empezar a competir",
      liga: "Liga {nome}", ver: "Ver clasificación", lugar: "{n}.º puesto", pts: "puntos esta semana", termina: "Termina en {t}",
      dias: "{d} d {h} h", horas: "{h} h", sobe: "suben de liga", desce: "bajan de liga", voce: "tú",
      subiu: "🎉 ¡Subiste a la liga {nome}! Terminaste la semana en el puesto {n} con {p} puntos.",
      desceu: "Bajaste a la liga {nome} (terminaste en el puesto {n}). ¡Esta semana puedes volver a subir!",
      ficou: "Sigues en la liga {nome}: terminaste la semana en el puesto {n} con {p} puntos.",
      passou: "🏁 ¡{nome} te ha adelantado en la liga!", passouVoce: "🔥 ¡Has adelantado a {nome} en la liga!",
      sozinho: "Por ahora estás solo en el grupo. Otros alumnos entran durante la semana.",
      como: "Cómo funciona",
      regras: "• La semana va de lunes a domingo (hora de Brasilia).\n• Los puntos que ganas estudiando, en cualquier curso, cuentan para la liga.\n• Al final de la semana, los primeros suben de liga (con al menos 50 puntos) y los últimos bajan.\n• Quien no estudia en la semana baja una liga.\n• Ligas: Bronce, Plata, Oro, Rubí y Diamante.\n• Cuentan como máximo {lim} puntos por día.",
      mudar: "Cambiar apodo o avatar", salvar: "Guardar", sair: "Salir de las ligas", sairOk: "Toca de nuevo para confirmar: tu apodo saldrá de la clasificación.",
      atualizar: "Actualizar", erro: "No se pudo conectar con el servidor. Inténtalo de nuevo.", carregando: "Cargando la clasificación…",
      nomes: ["Bronce", "Plata", "Oro", "Rubí", "Diamante"]
    },
    en: {
      tit: "Weekly leagues", desc: "Compete with up to 30 learners from around the world. Whoever scores the most points in the week moves up a league!",
      priv: "You appear only with the nickname and avatar you choose, together with your points for the week. Your name and email never appear. You can leave at any time.",
      entrar: "Join the leagues", apelido: "Nickname (3 to 20 letters)", avatar: "Avatar", comecar: "Start competing",
      liga: "{nome} League", ver: "See ranking", lugar: "#{n}", pts: "points this week", termina: "Ends in {t}",
      dias: "{d}d {h}h", horas: "{h}h", sobe: "move up", desce: "move down", voce: "you",
      subiu: "🎉 You moved up to the {nome} League! You finished the week at #{n} with {p} points.",
      desceu: "You dropped to the {nome} League (you finished at #{n}). You can climb back this week!",
      ficou: "You stay in the {nome} League: you finished the week at #{n} with {p} points.",
      passou: "🏁 {nome} just passed you in the league!", passouVoce: "🔥 You passed {nome} in the league!",
      sozinho: "For now you're the only one in the group. Other learners join during the week.",
      como: "How it works",
      regras: "• The week runs Monday to Sunday (Brasília time).\n• Points you earn studying, in any course, count for the league.\n• At the end of the week, the top learners move up (with at least 50 points) and the bottom ones move down.\n• If you don't study during the week, you drop one league.\n• Leagues: Bronze, Silver, Gold, Ruby and Diamond.\n• At most {lim} points count per day.",
      mudar: "Change nickname or avatar", salvar: "Save", sair: "Leave the leagues", sairOk: "Tap again to confirm: your nickname will leave the ranking.",
      atualizar: "Refresh", erro: "Couldn't reach the server. Please try again.", carregando: "Loading the ranking…",
      nomes: ["Bronze", "Silver", "Gold", "Ruby", "Diamond"]
    },
    fr: {
      tit: "Ligues hebdomadaires", desc: "Affrontez jusqu'à 30 élèves du monde entier. Celui qui marque le plus de points dans la semaine monte de ligue !",
      priv: "Vous apparaissez seulement avec le pseudo et l'avatar choisis, avec vos points de la semaine. Votre nom et votre e-mail n'apparaissent jamais. Vous pouvez quitter quand vous voulez.",
      entrar: "Rejoindre les ligues", apelido: "Pseudo (3 à 20 lettres)", avatar: "Avatar", comecar: "Commencer la compétition",
      liga: "Ligue {nome}", ver: "Voir le classement", lugar: "{n}ᵉ place", pts: "points cette semaine", termina: "Se termine dans {t}",
      dias: "{d} j {h} h", horas: "{h} h", sobe: "montent", desce: "descendent", voce: "vous",
      subiu: "🎉 Vous montez en ligue {nome} ! Vous avez fini la semaine à la {n}ᵉ place avec {p} points.",
      desceu: "Vous descendez en ligue {nome} ({n}ᵉ place). Vous pouvez remonter cette semaine !",
      ficou: "Vous restez en ligue {nome} : {n}ᵉ place avec {p} points.",
      passou: "🏁 {nome} vous a dépassé dans la ligue !", passouVoce: "🔥 Vous avez dépassé {nome} dans la ligue !",
      sozinho: "Pour l'instant, vous êtes seul dans le groupe. D'autres élèves arrivent pendant la semaine.",
      como: "Comment ça marche",
      regras: "• La semaine va du lundi au dimanche (heure de Brasília).\n• Les points gagnés en étudiant, dans n'importe quel cours, comptent pour la ligue.\n• En fin de semaine, les premiers montent (avec au moins 50 points) et les derniers descendent.\n• Sans étude dans la semaine, on descend d'une ligue.\n• Ligues : Bronze, Argent, Or, Rubis et Diamant.\n• Au maximum {lim} points comptent par jour.",
      mudar: "Changer de pseudo ou d'avatar", salvar: "Enregistrer", sair: "Quitter les ligues", sairOk: "Touchez encore pour confirmer : votre pseudo quittera le classement.",
      atualizar: "Actualiser", erro: "Impossible de joindre le serveur. Réessayez.", carregando: "Chargement du classement…",
      nomes: ["Bronze", "Argent", "Or", "Rubis", "Diamant"]
    },
    de: {
      tit: "Wochenligen", desc: "Tritt gegen bis zu 30 Lernende aus aller Welt an. Wer in der Woche die meisten Punkte sammelt, steigt auf!",
      priv: "Du erscheinst nur mit dem gewählten Spitznamen und Avatar und deinen Wochenpunkten. Dein Name und deine E-Mail erscheinen nie. Du kannst jederzeit austreten.",
      entrar: "Den Ligen beitreten", apelido: "Spitzname (3 bis 20 Zeichen)", avatar: "Avatar", comecar: "Los geht's",
      liga: "{nome}-Liga", ver: "Rangliste ansehen", lugar: "Platz {n}", pts: "Punkte diese Woche", termina: "Endet in {t}",
      dias: "{d} T {h} Std.", horas: "{h} Std.", sobe: "steigen auf", desce: "steigen ab", voce: "du",
      subiu: "🎉 Du bist in die {nome}-Liga aufgestiegen! Platz {n} mit {p} Punkten.",
      desceu: "Du bist in die {nome}-Liga abgestiegen (Platz {n}). Diese Woche kannst du wieder aufsteigen!",
      ficou: "Du bleibst in der {nome}-Liga: Platz {n} mit {p} Punkten.",
      passou: "🏁 {nome} hat dich in der Liga überholt!", passouVoce: "🔥 Du hast {nome} in der Liga überholt!",
      sozinho: "Im Moment bist du allein in der Gruppe. Im Lauf der Woche kommen weitere Lernende dazu.",
      como: "So funktioniert's",
      regras: "• Die Woche läuft von Montag bis Sonntag (Brasília-Zeit).\n• Punkte aus allen Kursen zählen für die Liga.\n• Am Wochenende steigen die Besten auf (mit mindestens 50 Punkten), die Letzten steigen ab.\n• Wer in der Woche nicht lernt, steigt eine Liga ab.\n• Ligen: Bronze, Silber, Gold, Rubin und Diamant.\n• Pro Tag zählen höchstens {lim} Punkte.",
      mudar: "Spitzname oder Avatar ändern", salvar: "Speichern", sair: "Ligen verlassen", sairOk: "Zum Bestätigen noch einmal tippen: dein Spitzname verschwindet aus der Rangliste.",
      atualizar: "Aktualisieren", erro: "Der Server ist nicht erreichbar. Bitte erneut versuchen.", carregando: "Rangliste wird geladen…",
      nomes: ["Bronze", "Silber", "Gold", "Rubin", "Diamant"]
    }
  };
  const LCACHE = "evans-ligas", LVISTO = "evans-ligas-resultado-visto";
  let c = null, timer = null, ocupado = false;
  const x = k => { const l = c.lang(); return (TX[l] || TX.en)[k] !== undefined ? (TX[l] || TX.en)[k] : TX.pt[k]; };
  const troca = (s, o) => Object.entries(o).reduce((r, [k, v]) => r.split("{" + k + "}").join(v), s);
  const esc = s => c.esc(String(s == null ? "" : s));
  const ler = () => { try { return JSON.parse(localStorage.getItem(LCACHE) || "null"); } catch (e) { return null; } };
  const gravar = v => { try { if (v && v.participa) localStorage.setItem(LCACHE, JSON.stringify(v)); else localStorage.removeItem(LCACHE); } catch (e) {} };
  const nomeLiga = i => x("nomes")[i] || "";
  const fmt = n => Number(n || 0).toLocaleString(c.locale());
  const eu = v => (v && v.membros || []).find(m => m.eu);
  const disponivel = () => c.Conta && c.Conta.logado() && c.Conta.funcao;

  async function chamar(acao, dados) {
    const v = await c.Conta.funcao("ligas", Object.assign({ acao }, dados || {}));
    avisarMudancas(ler(), v);
    gravar(v);
    return v;
  }
  // "fulano passou você" / "você passou fulano", comparando com a última vez
  function avisarMudancas(antes, depois) {
    if (!antes || !depois || !antes.participa || !depois.participa || antes.semana !== depois.semana) return;
    const acima = v => { const m = eu(v); return m ? v.membros.filter(o => o.pos < m.pos).map(o => o.a) : []; };
    const a = new Set(acima(antes)), d = new Set(acima(depois));
    const passaram = [...d].filter(n => !a.has(n) && antes.membros.some(o => o.a === n));
    const passei = [...a].filter(n => !d.has(n) && depois.membros.some(o => o.a === n));
    if (passaram.length) c.avisar(troca(x("passou"), { nome: passaram[0] }));
    else if (passei.length) c.avisar(troca(x("passouVoce"), { nome: passei[0] }));
  }
  function tempoRestante(fim) {
    const ms = Math.max(0, new Date(fim) - Date.now()), h = Math.floor(ms / 36e5), d = Math.floor(h / 24);
    return troca(x("termina"), { t: d ? troca(x("dias"), { d, h: h % 24 }) : troca(x("horas"), { h: Math.max(1, h) }) });
  }

  // ---------- formulário de entrada / troca de apelido ----------
  function formulario(v) {
    const av = v ? v.avatar : Math.floor(Math.random() * AVATARES.length);
    return `<form class="liga-form">
      <label class="rot" style="margin-top:0">${x("apelido")}<input name="apelido" maxlength="20" minlength="3" required value="${esc(v ? v.apelido : "")}" autocomplete="nickname"></label>
      <div class="rot">${x("avatar")}</div>
      <div class="liga-avatares">${AVATARES.map((e, i) => `<label><input type="radio" name="avatar" value="${i}" ${i === av ? "checked" : ""}><span>${e}</span></label>`).join("")}</div>
      ${v ? "" : `<p class="dica">${esc(x("priv"))}</p>`}
      <p class="liga-erro erro"></p>
      <div class="botoes"><button class="bt">${v ? x("salvar") : x("comecar")}</button></div></form>`;
  }
  function ligarFormulario(el, v, depois) {
    const f = el.querySelector(".liga-form"); if (!f) return;
    f.onsubmit = async e => {
      e.preventDefault();
      const bt = f.querySelector("button"); bt.disabled = true; f.querySelector(".liga-erro").textContent = "";
      try {
        const r = await chamar(v ? "perfil" : "entrar", { apelido: f.apelido.value, avatar: +f.avatar.value });
        if (!v) { try { gravar(await c.Conta.funcao("ligas", { acao: "pontuar", curso: c.curso(), total: c.pontos() })); } catch (er) {} }
        depois(r);
      } catch (er) { f.querySelector(".liga-erro").textContent = (er && er.message) || x("erro"); bt.disabled = false; }
    };
  }

  // ---------- cartão em Progresso ----------
  function cartao() {
    if (!disponivel()) return "";
    const v = ler(), m = eu(v);
    if (!v || !m) return `<div class="cartao liga-cartao" id="ligaCartao"><h3>🏆 ${x("tit")}</h3><p class="dica">${esc(x("desc"))}</p>
      <div class="botoes" style="margin-bottom:0"><button class="bt" id="ligaEntrar" type="button">${x("entrar")}</button></div></div>`;
    return `<a class="cartao liga-cartao liga-resumo" href="#ligas" style="--lc:${CORES[v.liga]}"><span class="liga-escudo">🛡️</span>
      <span><b>${esc(troca(x("liga"), { nome: nomeLiga(v.liga) }))}</b><span class="tr">${esc(troca(x("lugar"), { n: m.pos }))} · ${fmt(m.p)} ${x("pts")}</span></span><span class="liga-ir">${x("ver")} ›</span></a>`;
  }
  function ligar(el) {
    const b = el.querySelector("#ligaEntrar"); if (!b) return;
    b.onclick = () => { location.hash = "ligas"; };
  }
  const chip = () => { const v = ler(), m = eu(v); return v && m ? `<a class="liga-chip" href="#ligas" style="--lc:${CORES[v.liga]}">🏆 <b>${esc(troca(x("lugar"), { n: m.pos }))}</b></a>` : ""; };

  // ---------- tela #ligas ----------
  async function tela(el) {
    c.cabecalho(x("tit"), true);
    if (!disponivel()) { el.innerHTML = `<div class="cartao"><p>${esc(x("erro"))}</p></div>`; return; }
    const v0 = ler();
    if (v0) desenhar(el, v0); else el.innerHTML = `<div class="cartao"><p class="dica">${esc(x("carregando"))}</p></div>`;
    try { const v = await chamar("ver"); if (location.hash.slice(1) === "ligas") desenhar(el, v); }
    catch (e) { if (!v0) el.innerHTML = `<div class="cartao"><p>${esc(x("erro"))}</p></div>`; }
  }
  function desenhar(el, v) {
    if (!v || !v.participa) {
      el.innerHTML = `<div class="cartao"><h3>🏆 ${x("tit")}</h3><p class="dica">${esc(x("desc"))}</p>${formulario(null)}</div>${regras(2000)}`;
      ligarFormulario(el, null, r => desenhar(el, ler() || r));
      return;
    }
    const m = eu(v) || { pos: 0, p: 0 };
    let banner = "";
    const res = v.resultado;
    if (res && res.posicao && localStorage.getItem(LVISTO) !== res.semana) {
      const k = res.mudou > 0 ? "subiu" : res.mudou < 0 ? "desceu" : "ficou";
      banner = `<div class="cartao liga-banner ${k}">${esc(troca(x(k), { nome: nomeLiga(res.liga), n: res.posicao, p: fmt(res.pontos) }))}</div>`;
      try { localStorage.setItem(LVISTO, res.semana); } catch (e) {}
    }
    const n = v.membros.length;
    const linhas = v.membros.map((o, i) => {
      const zona = i < v.sobem ? "sobe" : v.descem && i >= n - v.descem ? "desce" : "";
      const corte = v.sobem && i === v.sobem && i < n ? `<li class="liga-corte sobe">⬆ ${x("sobe")}</li>` : "";
      const corte2 = v.descem && i === n - v.descem && i > 0 ? `<li class="liga-corte desce">⬇ ${x("desce")}</li>` : "";
      return `${corte}${corte2}<li class="${zona} ${o.eu ? "eu" : ""}"><span class="liga-pos">${o.pos}</span><span class="liga-av">${AVATARES[o.v] || "🙂"}</span>
        <span class="liga-nome">${esc(o.a)}${o.eu ? ` <small>(${x("voce")})</small>` : ""}</span><b>${fmt(o.p)}</b></li>`;
    }).join("");
    el.innerHTML = `${banner}<div class="cartao liga-topo" style="--lc:${CORES[v.liga]}"><span class="liga-escudo xl">🛡️</span>
        <div><b class="liga-tit">${esc(troca(x("liga"), { nome: nomeLiga(v.liga) }))}</b><div class="tr">${esc(tempoRestante(v.fim))}</div>
        <div class="tr"><b>${esc(troca(x("lugar"), { n: m.pos }))}</b> · ${fmt(m.p)} ${x("pts")}</div></div></div>
      <ol class="liga-lista">${linhas}</ol>
      ${n === 1 ? `<p class="dica" style="text-align:center">${esc(x("sozinho"))}</p>` : ""}
      <div class="botoes"><button class="bt sec" id="ligaAtu" type="button">${x("atualizar")}</button></div>
      ${regras(v.limiteDia)}
      <details class="cartao"><summary>${x("mudar")}</summary>${formulario(v)}</details>
      <div class="botoes"><button class="bt nao" id="ligaSair" type="button">${x("sair")}</button></div>`;
    el.querySelector("#ligaAtu").onclick = async e => { e.target.disabled = true; try { await pontuarAgora(); desenhar(el, await chamar("ver")); } catch (er) { c.avisar(x("erro")); e.target.disabled = false; } };
    ligarFormulario(el, v, r => desenhar(el, r));
    el.querySelector("#ligaSair").onclick = async e => {
      if (e.target.dataset.ok !== "1") { e.target.dataset.ok = "1"; e.target.textContent = x("sairOk"); return; }
      try { await chamar("sair"); desenhar(el, null); } catch (er) { c.avisar(x("erro")); }
    };
  }
  const regras = lim => `<details class="cartao"><summary>${x("como")}</summary><p class="dica" style="white-space:pre-line">${esc(troca(x("regras"), { lim: fmt(lim || 2000) }))}</p></details>`;

  // ---------- pontos: enviados alguns segundos depois de estudar ----------
  async function pontuarAgora() {
    if (!ler() || !disponivel() || ocupado) return;
    ocupado = true;
    try { await chamar("pontuar", { curso: c.curso(), total: c.pontos() }); } catch (e) {} finally { ocupado = false; }
  }
  const agendar = () => { if (!ler() || !disponivel()) return; clearTimeout(timer); timer = setTimeout(pontuarAgora, 8000); };

  window.EvansLigas = {
    iniciar: ctx => { c = ctx; if (ler()) setTimeout(pontuarAgora, 3000); },
    cartao, ligar, chip, tela, agendar, pontuarAgora,
    sairAoExcluir: async () => { if (!ler() || !disponivel()) return; try { await c.Conta.funcao("ligas", { acao: "sair" }); } catch (e) {} gravar(null); }
  };
})();

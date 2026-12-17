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
      abaLiga: "Minha liga", abaAmigos: "Amigos", amigosTit: "Ranking dos amigos", amigosDesc: "Só você e quem você adicionar. Os pontos são os desta semana.",
      seuCodigo: "Seu código de amigo", convidar: "Convidar amigos", copiar: "Copiar código", copiado: "Copiado!",
      convite: "Vamos estudar idiomas juntos no Evans Languages? Me adicione como amigo: {link} (código {codigo})",
      addTit: "Adicionar pelo código", addPh: "Ex.: K7P2QXAB", procurar: "Procurar", adicionar: "Adicionar como amigo",
      addPerg: "Adicionar {nome} como amigo?", addOk: "{nome} agora é seu amigo!", jaAmigo: "{nome} já é seu amigo.", proprio: "Esse é o seu próprio código.",
      remover: "Remover", removerOk: "Toque de novo para remover", semAmigos: "Você ainda não tem amigos aqui. Mande o seu código ou o link do convite!",
      seqDias: "{n} dias seguidos", conviteEntrar: "{nome} convidou você para estudar juntos! Entre nas ligas para virar amigo.", cancelar: "Agora não",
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
      abaLiga: "Mi liga", abaAmigos: "Amigos", amigosTit: "Clasificación de amigos", amigosDesc: "Solo tú y quienes agregues. Los puntos son los de esta semana.",
      seuCodigo: "Tu código de amigo", convidar: "Invitar amigos", copiar: "Copiar código", copiado: "¡Copiado!",
      convite: "¿Estudiamos idiomas juntos en Evans Languages? Agrégame como amigo: {link} (código {codigo})",
      addTit: "Agregar por código", addPh: "Ej.: K7P2QXAB", procurar: "Buscar", adicionar: "Agregar como amigo",
      addPerg: "¿Agregar a {nome} como amigo?", addOk: "¡{nome} ahora es tu amigo!", jaAmigo: "{nome} ya es tu amigo.", proprio: "Ese es tu propio código.",
      remover: "Quitar", removerOk: "Toca de nuevo para quitar", semAmigos: "Aún no tienes amigos aquí. ¡Envía tu código o el enlace de invitación!",
      seqDias: "{n} días seguidos", conviteEntrar: "¡{nome} te invitó a estudiar juntos! Entra en las ligas para ser su amigo.", cancelar: "Ahora no",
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
      abaLiga: "My league", abaAmigos: "Friends", amigosTit: "Friends ranking", amigosDesc: "Only you and the people you add. Points are for this week.",
      seuCodigo: "Your friend code", convidar: "Invite friends", copiar: "Copy code", copiado: "Copied!",
      convite: "Let's learn languages together on Evans Languages! Add me as a friend: {link} (code {codigo})",
      addTit: "Add by code", addPh: "E.g. K7P2QXAB", procurar: "Search", adicionar: "Add as friend",
      addPerg: "Add {nome} as a friend?", addOk: "{nome} is now your friend!", jaAmigo: "{nome} is already your friend.", proprio: "That's your own code.",
      remover: "Remove", removerOk: "Tap again to remove", semAmigos: "You don't have friends here yet. Send your code or the invite link!",
      seqDias: "{n}-day streak", conviteEntrar: "{nome} invited you to study together! Join the leagues to become friends.", cancelar: "Not now",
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
      abaLiga: "Ma ligue", abaAmigos: "Amis", amigosTit: "Classement des amis", amigosDesc: "Seulement vous et les personnes ajoutées. Points de cette semaine.",
      seuCodigo: "Votre code ami", convidar: "Inviter des amis", copiar: "Copier le code", copiado: "Copié !",
      convite: "On apprend des langues ensemble sur Evans Languages ? Ajoute-moi en ami : {link} (code {codigo})",
      addTit: "Ajouter avec un code", addPh: "Ex. : K7P2QXAB", procurar: "Chercher", adicionar: "Ajouter en ami",
      addPerg: "Ajouter {nome} en ami ?", addOk: "{nome} est maintenant votre ami !", jaAmigo: "{nome} est déjà votre ami.", proprio: "C'est votre propre code.",
      remover: "Retirer", removerOk: "Touchez encore pour retirer", semAmigos: "Vous n'avez pas encore d'amis ici. Envoyez votre code ou le lien d'invitation !",
      seqDias: "{n} jours d'affilée", conviteEntrar: "{nome} vous invite à étudier ensemble ! Rejoignez les ligues pour devenir amis.", cancelar: "Pas maintenant",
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
      abaLiga: "Meine Liga", abaAmigos: "Freunde", amigosTit: "Freundes-Rangliste", amigosDesc: "Nur du und die Leute, die du hinzufügst. Punkte dieser Woche.",
      seuCodigo: "Dein Freundescode", convidar: "Freunde einladen", copiar: "Code kopieren", copiado: "Kopiert!",
      convite: "Lernen wir zusammen Sprachen mit Evans Languages? Füge mich als Freund hinzu: {link} (Code {codigo})",
      addTit: "Per Code hinzufügen", addPh: "z. B. K7P2QXAB", procurar: "Suchen", adicionar: "Als Freund hinzufügen",
      addPerg: "{nome} als Freund hinzufügen?", addOk: "{nome} ist jetzt dein Freund!", jaAmigo: "{nome} ist schon dein Freund.", proprio: "Das ist dein eigener Code.",
      remover: "Entfernen", removerOk: "Zum Entfernen noch einmal tippen", semAmigos: "Du hast hier noch keine Freunde. Schick deinen Code oder den Einladungslink!",
      seqDias: "{n} Tage in Folge", conviteEntrar: "{nome} hat dich zum gemeinsamen Lernen eingeladen! Tritt den Ligen bei, um Freunde zu werden.", cancelar: "Jetzt nicht",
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
        if (!v) { try { gravar(await c.Conta.funcao("ligas", { acao: "pontuar", curso: c.curso(), total: c.pontos(), seq: c.seq ? c.seq() : 0 })); } catch (er) {} }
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
  const abas = qual => `<div class="liga-abas"><a href="#ligas" class="${qual === "liga" ? "ativa" : ""}">🏆 ${x("abaLiga")}</a><a href="#ligas/amigos" class="${qual === "amigos" ? "ativa" : ""}">👥 ${x("abaAmigos")}</a></div>`;
  async function tela(el) {
    c.cabecalho(x("tit"), true);
    if (location.hash.slice(1) === "ligas/amigos" && ler()) return telaAmigos(el);
    if (!disponivel()) { el.innerHTML = `<div class="cartao"><p>${esc(x("erro"))}</p></div>`; return; }
    const v0 = ler();
    if (v0) desenhar(el, v0); else el.innerHTML = `<div class="cartao"><p class="dica">${esc(x("carregando"))}</p></div>`;
    try { const v = await chamar("ver"); if (location.hash.slice(1) === "ligas") desenhar(el, v); else if (location.hash.slice(1) === "ligas/amigos" && v.participa) telaAmigos(el); }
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
    el.innerHTML = `${abas("liga")}${banner}<div class="cartao liga-topo" style="--lc:${CORES[v.liga]}"><span class="liga-escudo xl">🛡️</span>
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
      try { await chamar("sair"); try { localStorage.removeItem(LAMIGOS); } catch (e2) {} desenhar(el, null); } catch (er) { c.avisar(x("erro")); }
    };
  }
  const regras = lim => `<details class="cartao"><summary>${x("como")}</summary><p class="dica" style="white-space:pre-line">${esc(troca(x("regras"), { lim: fmt(lim || 2000) }))}</p></details>`;

  // ---------- amigos ----------
  const LAMIGOS = "evans-ligas-amigos";
  const site = () => "https://evanslanguages.com/";
  const fmtCodigo = k => String(k || "").replace(/^(.{4})(.+)$/, "$1-$2");
  async function telaAmigos(el) {
    let a = null; try { a = JSON.parse(localStorage.getItem(LAMIGOS) || "null"); } catch (e) {}
    if (a) desenharAmigos(el, a); else el.innerHTML = `${abas("amigos")}<div class="cartao"><p class="dica">${esc(x("carregando"))}</p></div>`;
    try { a = await c.Conta.funcao("ligas", { acao: "amigos" }); salvarAmigos(a); if (location.hash.slice(1) === "ligas/amigos") desenharAmigos(el, a); }
    catch (e) { if (!a) el.innerHTML = `${abas("amigos")}<div class="cartao"><p>${esc(x("erro"))}</p></div>`; }
  }
  const salvarAmigos = a => { try { localStorage.setItem(LAMIGOS, JSON.stringify(a)); } catch (e) {} };
  function desenharAmigos(el, a) {
    const ligaTag = i => `<span class="liga-tag" style="--lc:${CORES[i]}">${esc(nomeLiga(i))}</span>`;
    const linhas = a.amigos.map(o => `<li class="${o.eu ? "eu" : ""}"><span class="liga-pos">${o.pos}</span><span class="liga-av">${AVATARES[o.v] || "🙂"}</span>
      <span class="liga-nome">${esc(o.a)}${o.eu ? ` <small>(${x("voce")})</small>` : ""}<small class="liga-sub">${ligaTag(o.liga)}${o.seq ? ` · 🔥 ${esc(troca(x("seqDias"), { n: o.seq }))}` : ""}</small></span>
      <b>${fmt(o.p)}</b>${o.eu ? "" : `<button class="liga-x" type="button" data-rem="${esc(o.codigo)}" aria-label="${esc(x("remover"))}">✕</button>`}</li>`).join("");
    el.innerHTML = `${abas("amigos")}
      <div class="cartao"><h3>👥 ${x("amigosTit")}</h3><p class="dica" style="margin-top:0">${esc(x("amigosDesc"))} ${esc(tempoRestante(a.fim))}.</p></div>
      <ol class="liga-lista">${linhas}</ol>
      ${a.amigos.length === 1 ? `<p class="dica" style="text-align:center">${esc(x("semAmigos"))}</p>` : ""}
      <div class="cartao liga-codigo"><div class="rot" style="margin-top:0">${x("seuCodigo")}</div><b class="liga-cod">${esc(fmtCodigo(a.codigo))}</b>
        <div class="botoes" style="margin-bottom:0"><button class="bt" id="amConvidar" type="button">${x("convidar")}</button><button class="bt sec" id="amCopiar" type="button">${x("copiar")}</button></div></div>
      <div class="cartao"><h3>${x("addTit")}</h3><form class="liga-add"><input name="codigo" maxlength="12" placeholder="${esc(x("addPh"))}" autocapitalize="characters" autocomplete="off" required>
        <button class="bt sec">${x("procurar")}</button></form><div id="amAchado"></div></div>`;
    const link = site() + "#amigo/" + a.codigo;
    const texto = troca(x("convite"), { link, codigo: fmtCodigo(a.codigo) });
    el.querySelector("#amConvidar").onclick = async () => {
      try { if (navigator.share) { await navigator.share({ text: texto }); return; } } catch (e) { if (e && e.name === "AbortError") return; }
      copiar(texto);
    };
    el.querySelector("#amCopiar").onclick = () => copiar(fmtCodigo(a.codigo));
    el.querySelector(".liga-add").onsubmit = async e => { e.preventDefault(); await procurar(el.querySelector("#amAchado"), e.target.codigo.value, () => telaAmigos(el)); };
    el.querySelectorAll("[data-rem]").forEach(b => b.onclick = async () => {
      if (b.dataset.ok !== "1") { b.dataset.ok = "1"; b.textContent = x("removerOk"); b.classList.add("confirma"); return; }
      try { const r = await c.Conta.funcao("ligas", { acao: "removerAmigo", codigo: b.dataset.rem }); salvarAmigos(r); desenharAmigos(el, r); } catch (er) { c.avisar((er && er.message) || x("erro")); }
    });
  }
  async function copiar(t) {
    try { await navigator.clipboard.writeText(t); c.avisar(x("copiado")); }
    catch (e) { const i = document.createElement("textarea"); i.value = t; document.body.appendChild(i); i.select(); try { document.execCommand("copy"); c.avisar(x("copiado")); } catch (er) {} i.remove(); }
  }
  // procura o código e pergunta se quer adicionar
  async function procurar(caixa, codigo, depois) {
    caixa.innerHTML = "";
    try {
      const r = await c.Conta.funcao("ligas", { acao: "verCodigo", codigo });
      const nome = r.amigo.a;
      if (r.voceMesmo) { caixa.innerHTML = `<p class="dica">${esc(x("proprio"))}</p>`; return; }
      if (r.jaAmigo) { caixa.innerHTML = `<p class="dica">${esc(troca(x("jaAmigo"), { nome }))}</p>`; return; }
      caixa.innerHTML = `<div class="liga-achado"><span class="liga-av">${AVATARES[r.amigo.v] || "🙂"}</span><span><b>${esc(troca(x("addPerg"), { nome }))}</b><small class="liga-sub">${esc(troca(x("liga"), { nome: nomeLiga(r.amigo.liga) }))}</small></span></div>
        <div class="botoes" style="margin-bottom:0"><button class="bt" type="button" id="amSim">${x("adicionar")}</button><button class="bt sec" type="button" id="amNao">${x("cancelar")}</button></div>`;
      caixa.querySelector("#amNao").onclick = () => { caixa.innerHTML = ""; if (location.hash.startsWith("#amigo/")) location.hash = "ligas/amigos"; };
      caixa.querySelector("#amSim").onclick = async ev => {
        ev.target.disabled = true;
        try { const a = await c.Conta.funcao("ligas", { acao: "adicionarAmigo", codigo }); salvarAmigos(a); c.avisar(troca(x("addOk"), { nome })); depois(); }
        catch (er) { caixa.innerHTML = `<p class="erro">${esc((er && er.message) || x("erro"))}</p>`; }
      };
    } catch (er) { caixa.innerHTML = `<p class="erro">${esc((er && er.message) || x("erro"))}</p>`; }
  }
  // link de convite: evanslanguages.com/#amigo/CODIGO
  async function convite(el, codigo) {
    c.cabecalho(x("abaAmigos"), true);
    if (!disponivel()) { el.innerHTML = `<div class="cartao"><p>${esc(x("erro"))}</p></div>`; return; }
    const irAmigos = () => { location.hash = "ligas/amigos"; };
    if (!ler()) {
      el.innerHTML = `<div class="cartao"><h3>🏆 ${x("tit")}</h3><p class="dica" id="cvTxt">${esc(x("desc"))}</p>${formulario(null)}</div>`;
      ligarFormulario(el, null, () => convite(el, codigo));
      try {   // mostra quem convidou
        const r = await c.Conta.funcao("ligas", { acao: "verCodigo", codigo });
        const t = el.querySelector("#cvTxt"); if (t && r.amigo) t.innerHTML = `<b>${AVATARES[r.amigo.v] || "🙂"} ${esc(troca(x("conviteEntrar"), { nome: r.amigo.a }))}</b>`;
      } catch (e) {}
      return;
    }
    el.innerHTML = `<div class="cartao"><h3>👥 ${x("abaAmigos")}</h3><div id="amAchado"></div></div>`;
    await procurar(el.querySelector("#amAchado"), codigo, irAmigos);
  }

  // ---------- pontos: enviados alguns segundos depois de estudar ----------
  async function pontuarAgora() {
    if (!ler() || !disponivel() || ocupado) return;
    ocupado = true;
    try { await chamar("pontuar", { curso: c.curso(), total: c.pontos(), seq: c.seq ? c.seq() : 0 }); } catch (e) {} finally { ocupado = false; }
  }
  const agendar = () => { if (!ler() || !disponivel()) return; clearTimeout(timer); timer = setTimeout(pontuarAgora, 8000); };

  window.EvansLigas = {
    iniciar: ctx => { c = ctx; if (ler()) setTimeout(pontuarAgora, 3000); },
    cartao, ligar, chip, tela, convite, agendar, pontuarAgora,
    sairAoExcluir: async () => { if (!ler() || !disponivel()) return; try { await c.Conta.funcao("ligas", { acao: "sair" }); } catch (e) {} gravar(null); try { localStorage.removeItem(LAMIGOS); } catch (e) {} }
  };
})();

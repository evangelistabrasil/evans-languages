// Evans Languages — aviso de nova versão.
// • App Android: pergunta ao Google Play se há versão nova (In-App Updates, modo flexível):
//   "Nova versão disponível → Atualizar" baixa em segundo plano; depois "Reiniciar" instala.
//   Se a versão for publicada com prioridade alta (4 ou 5) no Play, a atualização é imediata (obrigatória).
// • Site: quando o site é publicado de novo, mostra "Nova versão do site → Recarregar".
// Made by Evangelista PS
(function () {
  const TX = {
    pt: { nova: "Nova versão do Evans Languages disponível!", atualizar: "Atualizar", depois: "Depois", baixando: "Baixando a atualização…", pronta: "Atualização pronta!", reiniciar: "Reiniciar", site: "Há uma nova versão do site.", recarregar: "Recarregar" },
    es: { nova: "¡Hay una nueva versión de Evans Languages!", atualizar: "Actualizar", depois: "Más tarde", baixando: "Descargando la actualización…", pronta: "¡Actualización lista!", reiniciar: "Reiniciar", site: "Hay una nueva versión del sitio.", recarregar: "Recargar" },
    en: { nova: "A new version of Evans Languages is available!", atualizar: "Update", depois: "Later", baixando: "Downloading the update…", pronta: "Update ready!", reiniciar: "Restart", site: "A new version of the site is available.", recarregar: "Reload" },
    fr: { nova: "Une nouvelle version d'Evans Languages est disponible !", atualizar: "Mettre à jour", depois: "Plus tard", baixando: "Téléchargement de la mise à jour…", pronta: "Mise à jour prête !", reiniciar: "Redémarrer", site: "Une nouvelle version du site est disponible.", recarregar: "Recharger" },
    de: { nova: "Eine neue Version von Evans Languages ist verfügbar!", atualizar: "Aktualisieren", depois: "Später", baixando: "Update wird heruntergeladen…", pronta: "Update bereit!", reiniciar: "Neu starten", site: "Eine neue Version der Website ist verfügbar.", recarregar: "Neu laden" }
  };
  const lingua = () => { let l = ""; try { l = localStorage.getItem("evans-lingua") || ""; } catch (e) {} l = l || (navigator.language || "pt").slice(0, 2); return TX[l] ? l : "pt"; };
  const t = k => TX[lingua()][k];
  const ler = k => { try { return localStorage.getItem(k); } catch (e) { return null; } };
  const gravar = (k, v) => { try { localStorage.setItem(k, v); } catch (e) {} };

  // ---------- faixa de aviso (embaixo da tela) ----------
  const css = document.createElement("style");
  css.textContent = `
.evans-atualiza{position:fixed;left:12px;right:12px;bottom:calc(84px + env(safe-area-inset-bottom));z-index:70;max-width:560px;margin:0 auto;display:flex;align-items:center;gap:12px;
  padding:12px 14px;border-radius:16px;background:#0E2A57;color:#fff;border:1px solid rgba(160,200,255,.3);box-shadow:0 14px 36px rgba(0,0,0,.45);font:500 .95rem/1.3 var(--texto,inherit);animation:evans-sobe .35s ease-out}
.evans-atualiza span{flex:1}
.evans-atualiza button{border:0;border-radius:999px;padding:8px 14px;font:700 .9rem var(--texto,inherit);cursor:pointer}
.evans-atualiza .sim{background:#FFC23D;color:#0A2452}.evans-atualiza .nao{background:transparent;color:#cfe0ff}
.evans-atualiza .barra{position:absolute;left:14px;right:14px;bottom:6px;height:3px;border-radius:3px;background:rgba(255,255,255,.15);overflow:hidden}
.evans-atualiza .barra i{display:block;height:100%;width:0;background:#FFC23D;transition:width .3s}
@media (min-width:1000px){.evans-atualiza{bottom:24px}}
@keyframes evans-sobe{from{transform:translateY(20px);opacity:0}}`;
  document.head.appendChild(css);
  let faixa = null;
  function aviso(texto, botoes, progresso) {
    if (!faixa) { faixa = document.createElement("div"); faixa.className = "evans-atualiza"; faixa.setAttribute("role", "status"); document.body.appendChild(faixa); }
    faixa.innerHTML = `<span>${texto}</span>${(botoes || []).map((b, i) => `<button class="${b.cls || "sim"}" data-i="${i}">${b.txt}</button>`).join("")}${progresso != null ? `<div class="barra"><i style="width:${progresso}%"></i></div>` : ""}`;
    faixa.querySelectorAll("button").forEach(el => el.onclick = () => botoes[+el.dataset.i].acao());
  }
  function fechar() { if (faixa) { faixa.remove(); faixa = null; } }

  // ---------- app Android (Google Play) ----------
  const P = window.Capacitor && window.Capacitor.Plugins;
  const AU = P && P.AppUpdate;
  if (AU && window.Capacitor.getPlatform && window.Capacitor.getPlatform() === "android") {
    const DISPONIVEL = 2, BAIXADA = 11, BAIXANDO = 2, FALHOU = 5, CANCELADA = 6;   // AppUpdateAvailability.UPDATE_AVAILABLE · FlexibleUpdateInstallStatus
    let ouvindo = false, emAndamento = false;
    const pronta = () => aviso(t("pronta"), [{ txt: t("reiniciar"), acao: () => AU.completeFlexibleUpdate().catch(() => {}) }]);
    const ouvir = () => {
      if (ouvindo) return; ouvindo = true;
      AU.addListener("onFlexibleUpdateStateChange", s => {
        if (s.installStatus === BAIXADA) { emAndamento = false; pronta(); }
        else if (s.installStatus === BAIXANDO) {
          const p = s.totalBytesToDownload ? Math.round(s.bytesDownloaded / s.totalBytesToDownload * 100) : 0;
          aviso(t("baixando"), [], p);
        } else if (s.installStatus === FALHOU || s.installStatus === CANCELADA) { emAndamento = false; fechar(); }
      });
    };
    async function verificar() {
      try {
        const info = await AU.getAppUpdateInfo();
        if (info.installStatus === BAIXADA) { ouvir(); return pronta(); }          // já baixada antes: só falta reiniciar
        if (info.updateAvailability !== DISPONIVEL || emAndamento) return;
        // versão marcada como obrigatória no Play (prioridade 4 ou 5): atualização imediata
        if ((info.updatePriority || 0) >= 4 && info.immediateUpdateAllowed) { await AU.performImmediateUpdate(); return; }
        if (!info.flexibleUpdateAllowed) return;
        // "Depois": não insiste de novo no mesmo dia
        const hoje = new Date().toISOString().slice(0, 10), chave = "evans-atualizar-depois";
        if (ler(chave) === hoje + ":" + info.availableVersionCode) return;
        aviso(t("nova"), [
          { txt: t("atualizar"), acao: async () => { ouvir(); emAndamento = true; aviso(t("baixando"), [], 0); try { await AU.startFlexibleUpdate(); } catch (e) { emAndamento = false; fechar(); } } },
          { txt: t("depois"), cls: "nao", acao: () => { gravar(chave, hoje + ":" + info.availableVersionCode); fechar(); } }
        ]);
      } catch (e) { /* app instalado fora da Play Store, ou sem internet: segue sem aviso */ }
    }
    const iniciar = () => setTimeout(verificar, 2500);
    if (document.readyState === "complete") iniciar(); else window.addEventListener("load", iniciar);
    // quando o aluno volta para o app depois de um tempo
    if (P.App) P.App.addListener("resume", () => verificar());
    return;
  }

  // ---------- site (service worker) ----------
  if ("serviceWorker" in navigator && !window.Capacitor) {
    const tinhaVersao = !!navigator.serviceWorker.controller;   // na primeira visita não há o que avisar
    let recarregando = false;
    navigator.serviceWorker.addEventListener("controllerchange", () => {
      if (!tinhaVersao || recarregando) return;
      aviso(t("site"), [{ txt: t("recarregar"), acao: () => { recarregando = true; location.reload(); } }]);
    });
    // procura versão nova quando o aluno volta para a aba (no máximo a cada 30 min)
    let ultima = Date.now();
    document.addEventListener("visibilitychange", () => {
      if (document.visibilityState !== "visible" || Date.now() - ultima < 30 * 60 * 1000) return;
      ultima = Date.now();
      navigator.serviceWorker.getRegistration().then(r => r && r.update()).catch(() => {});
    });
  }
})();

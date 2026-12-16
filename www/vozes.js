// Evans Languages — vozes gravadas das lições (Google Text-to-Speech, geradas por ferramentas/vozes/gerar_audios.py).
// Cada áudio fica em <audioBase>/<curso>/<código>.mp3 (no Firebase Storage: pasta audio/<curso>/); o código é o SHA-1 de "curso|papel|texto" (24 primeiros dígitos),
// o mesmo que o gerador usa. papel = nome do personagem (diálogo), "voc" (vocabulário) ou "expl-pt"/"expl-es" (explicação).
// Sem endereço configurado, sem internet ou sem o áudio, o app usa a voz do aparelho, como antes.
// Made by Evangelista PS
(function () {
  const BASE = String((window.EF_CONFIG && window.EF_CONFIG.audioBase) || "").replace(/\/+$/, "");
  const faltam = new Set();   // áudios que não existem: não tenta de novo nesta sessão
  let atual = null;           // { a: elemento de áudio, fim: função que encerra a espera }

  async function codigo(curso, papel, texto) {
    if (!(window.crypto && crypto.subtle && window.TextEncoder)) return null;
    const b = await crypto.subtle.digest("SHA-1", new TextEncoder().encode(curso + "|" + papel + "|" + texto));
    return Array.from(new Uint8Array(b), x => x.toString(16).padStart(2, "0")).join("").slice(0, 24);
  }

  function parar() {
    const x = atual; atual = null;
    if (!x) return;
    x.fim();
    try { x.a.pause(); x.a.removeAttribute("src"); x.a.load(); } catch (e) { /* nada */ }
  }

  // Toca a gravação. Resolve true quando tocou (até o fim ou até ser parada) e false quando não há gravação.
  async function tocar(curso, papel, texto, velocidade) {
    if (!BASE || !texto) return false;
    let k;
    try { k = await codigo(curso, papel, texto); } catch (e) { return false; }
    if (!k) return false;
    // Firebase Storage (".../o/audio") usa o caminho codificado e ?alt=media; outros servidores, o caminho normal
    const url = /\/o\/[^/]+$/.test(BASE) ? BASE + "%2F" + curso + "%2F" + k + ".mp3?alt=media" : BASE + "/" + curso + "/" + k + ".mp3";
    if (faltam.has(url)) return false;
    parar();
    return new Promise(res => {
      const a = new Audio();
      let comecou = false, fim = false;
      const acabar = v => { if (fim) return; fim = true; clearTimeout(espera); if (atual && atual.a === a) atual = null; res(v); };
      // parado pelo app: conta como "tocou" se já tinha começado (não cai para a voz do aparelho)
      atual = { a, fim: () => acabar(true) };
      // sem começar em 5 s (internet lenta ou arquivo ausente): usa a voz do aparelho
      const espera = setTimeout(() => { if (!comecou) { if (atual && atual.a === a) parar(); acabar(false); } }, 5000);
      a.onplaying = () => { comecou = true; clearTimeout(espera); };
      a.onended = () => acabar(true);
      a.onpause = () => { if (comecou) acabar(true); };
      a.onerror = () => { if (!comecou && !fim) faltam.add(url); acabar(comecou); };
      a.preload = "auto";
      a.playbackRate = Math.min(2, Math.max(0.5, velocidade || 1));
      if ("preservesPitch" in a) a.preservesPitch = true;
      a.src = url;
      const p = a.play();
      if (p && p.catch) p.catch(() => { if (!comecou) acabar(false); });
    });
  }

  window.EvansVozes = { tocar, parar, ativo: () => !!BASE, codigo };
})();

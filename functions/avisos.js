// Evans Languages — textos das notificações no celular, nos 5 idiomas da interface.
// Cada aviso: [título, texto]. {nome}, {liga}, {n}, {e}, {d}, {pts} são trocados na hora.
// Made by Evangelista PS
"use strict";
const LIGAS = {
  pt: ["Bronze", "Prata", "Ouro", "Rubi", "Diamante"], es: ["Bronce", "Plata", "Oro", "Rubí", "Diamante"],
  en: ["Bronze", "Silver", "Gold", "Ruby", "Diamond"], fr: ["Bronze", "Argent", "Or", "Rubis", "Diamant"], de: ["Bronze", "Silber", "Gold", "Rubin", "Diamant"]
};
const T = {
  pt: {
    cutucar: ["👋 {nome} lembrou você", "Que tal uma lição hoje? Seu amigo está de olho!"],
    reacao: ["{e} {nome} reagiu ao seu progresso", "Continue assim!"],
    amigo: ["🤝 Novo amigo nas ligas", "{nome} agora é seu amigo. Veja quem está na frente!"],
    passou: ["🏁 {nome} passou você!", "Você perdeu uma posição na liga {liga}. Faça uma lição para recuperar!"],
    fechandoDesce: ["⏰ A liga fecha hoje à meia-noite", "Você está na zona de descida da liga {liga}. Faça uma lição para se salvar!"],
    fechandoQuase: ["⏰ Falta pouco para subir!", "A liga {liga} fecha hoje à meia-noite e você está a uma posição da zona de subida."],
    fechandoLider: ["👑 Você está em 1º lugar!", "Segure a liderança até a meia-noite e ganhe {d} dias de Premium grátis."],
    sequencia: ["🔥 Sua sequência de {n} dias acaba hoje", "Faça uma lição rapidinha para não perder!"],
    subiu: ["🎉 Você subiu para a liga {liga}!", "Terminou a semana em {n}º lugar. Nova semana, nova disputa!"],
    desceu: ["Você caiu para a liga {liga}", "Terminou em {n}º lugar. Nesta semana dá para voltar!"],
    ficou: ["Você continua na liga {liga}", "Terminou a semana em {n}º lugar. Bora subir nesta semana?"],
    premio: ["🏆 Você ganhou {d} dias de Premium!", "1º lugar na liga {liga}! Abra o Evans para receber o prêmio."]
  },
  es: {
    cutucar: ["👋 {nome} te recordó estudiar", "¿Una lección hoy? ¡Tu amigo te está mirando!"],
    reacao: ["{e} {nome} reaccionó a tu progreso", "¡Sigue así!"],
    amigo: ["🤝 Nuevo amigo en las ligas", "{nome} ahora es tu amigo. ¡Mira quién va delante!"],
    passou: ["🏁 ¡{nome} te ha adelantado!", "Perdiste un puesto en la liga {liga}. ¡Haz una lección para recuperarlo!"],
    fechandoDesce: ["⏰ La liga cierra hoy a medianoche", "Estás en la zona de descenso de la liga {liga}. ¡Haz una lección para salvarte!"],
    fechandoQuase: ["⏰ ¡Te falta poco para subir!", "La liga {liga} cierra hoy a medianoche y estás a un puesto de la zona de ascenso."],
    fechandoLider: ["👑 ¡Vas en 1.er lugar!", "Mantén el liderato hasta medianoche y gana {d} días de Premium gratis."],
    sequencia: ["🔥 Tu racha de {n} días termina hoy", "¡Haz una lección rápida para no perderla!"],
    subiu: ["🎉 ¡Subiste a la liga {liga}!", "Terminaste la semana en el puesto {n}. ¡Nueva semana, nueva competición!"],
    desceu: ["Bajaste a la liga {liga}", "Terminaste en el puesto {n}. ¡Esta semana puedes volver a subir!"],
    ficou: ["Sigues en la liga {liga}", "Terminaste la semana en el puesto {n}. ¿Subimos esta semana?"],
    premio: ["🏆 ¡Ganaste {d} días de Premium!", "¡1.er lugar en la liga {liga}! Abre Evans para recibir el premio."]
  },
  en: {
    cutucar: ["👋 {nome} sent you a nudge", "How about a lesson today? Your friend is watching!"],
    reacao: ["{e} {nome} reacted to your progress", "Keep it up!"],
    amigo: ["🤝 New friend in the leagues", "{nome} is now your friend. See who's ahead!"],
    passou: ["🏁 {nome} just passed you!", "You lost a spot in the {liga} League. Do a lesson to win it back!"],
    fechandoDesce: ["⏰ The league closes tonight at midnight", "You're in the demotion zone of the {liga} League. Do a lesson to stay up!"],
    fechandoQuase: ["⏰ You're close to moving up!", "The {liga} League closes tonight and you're one spot away from the promotion zone."],
    fechandoLider: ["👑 You're in 1st place!", "Hold the lead until midnight and win {d} days of free Premium."],
    sequencia: ["🔥 Your {n}-day streak ends today", "Do a quick lesson so you don't lose it!"],
    subiu: ["🎉 You moved up to the {liga} League!", "You finished the week at #{n}. New week, new race!"],
    desceu: ["You dropped to the {liga} League", "You finished at #{n}. You can climb back this week!"],
    ficou: ["You stay in the {liga} League", "You finished the week at #{n}. Ready to move up this week?"],
    premio: ["🏆 You won {d} days of Premium!", "#1 in the {liga} League! Open Evans to claim your prize."]
  },
  fr: {
    cutucar: ["👋 {nome} vous fait signe", "Une leçon aujourd'hui ? Votre ami vous regarde !"],
    reacao: ["{e} {nome} a réagi à vos progrès", "Continuez comme ça !"],
    amigo: ["🤝 Nouvel ami dans les ligues", "{nome} est maintenant votre ami. Voyez qui est devant !"],
    passou: ["🏁 {nome} vous a dépassé !", "Vous avez perdu une place en ligue {liga}. Faites une leçon pour la reprendre !"],
    fechandoDesce: ["⏰ La ligue ferme ce soir à minuit", "Vous êtes en zone de relégation de la ligue {liga}. Faites une leçon pour vous sauver !"],
    fechandoQuase: ["⏰ Vous y êtes presque !", "La ligue {liga} ferme ce soir et vous êtes à une place de la zone de promotion."],
    fechandoLider: ["👑 Vous êtes 1er !", "Gardez la tête jusqu'à minuit et gagnez {d} jours de Premium gratuit."],
    sequencia: ["🔥 Votre série de {n} jours se termine aujourd'hui", "Faites une petite leçon pour ne pas la perdre !"],
    subiu: ["🎉 Vous montez en ligue {liga} !", "Vous avez fini la semaine à la {n}ᵉ place. Nouvelle semaine, nouvelle course !"],
    desceu: ["Vous descendez en ligue {liga}", "{n}ᵉ place. Vous pouvez remonter cette semaine !"],
    ficou: ["Vous restez en ligue {liga}", "{n}ᵉ place cette semaine. On monte cette fois ?"],
    premio: ["🏆 Vous gagnez {d} jours de Premium !", "1er en ligue {liga} ! Ouvrez Evans pour recevoir votre prix."]
  },
  de: {
    cutucar: ["👋 {nome} erinnert dich", "Wie wäre es heute mit einer Lektion? Dein Freund schaut zu!"],
    reacao: ["{e} {nome} hat auf deinen Fortschritt reagiert", "Weiter so!"],
    amigo: ["🤝 Neuer Freund in den Ligen", "{nome} ist jetzt dein Freund. Schau, wer vorne liegt!"],
    passou: ["🏁 {nome} hat dich überholt!", "Du hast in der {liga}-Liga einen Platz verloren. Mach eine Lektion, um ihn zurückzuholen!"],
    fechandoDesce: ["⏰ Die Liga schließt heute um Mitternacht", "Du bist in der Abstiegszone der {liga}-Liga. Mach eine Lektion, um drinzubleiben!"],
    fechandoQuase: ["⏰ Der Aufstieg ist ganz nah!", "Die {liga}-Liga schließt heute und dir fehlt nur ein Platz zur Aufstiegszone."],
    fechandoLider: ["👑 Du bist auf Platz 1!", "Halte die Führung bis Mitternacht und gewinne {d} Tage Premium gratis."],
    sequencia: ["🔥 Deine Serie von {n} Tagen endet heute", "Mach schnell eine Lektion, damit sie nicht reißt!"],
    subiu: ["🎉 Aufstieg in die {liga}-Liga!", "Du hast die Woche auf Platz {n} beendet. Neue Woche, neues Rennen!"],
    desceu: ["Abstieg in die {liga}-Liga", "Platz {n}. Diese Woche kannst du wieder aufsteigen!"],
    ficou: ["Du bleibst in der {liga}-Liga", "Platz {n} diese Woche. Steigst du diesmal auf?"],
    premio: ["🏆 Du hast {d} Tage Premium gewonnen!", "Platz 1 in der {liga}-Liga! Öffne Evans, um deinen Preis zu holen."]
  }
};
function textoPush(lang, tipo, vars) {
  const l = T[lang] ? lang : "pt";
  const v = Object.assign({}, vars);
  if (typeof v.liga === "number") v.liga = LIGAS[l][v.liga] || "";
  const troca = s => Object.entries(v).reduce((r, [k, x]) => r.split("{" + k + "}").join(String(x)), s);
  const [titulo, corpo] = T[l][tipo] || T.pt[tipo];
  return [troca(titulo), troca(corpo)];
}
module.exports = { textoPush, TIPOS: Object.keys(T.pt) };

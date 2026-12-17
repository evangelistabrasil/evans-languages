# Evans Languages — inglês v2 · C1 · Unidade 138 "Liderança e gestão" · lições 1376–1380
L = []
HR = '<hr class="gram-sep">'

L.append(dict(
 id=1376, tit="What worked really well was…: giving and receiving constructive feedback", pt="Dar e receber feedback construtivo: começar pelo positivo (What worked really well was…, I was really impressed by…), sugerir melhorias (It might be even better if…, One thing you could consider is…, I'd encourage you to…, Next time, perhaps…), ser específico, e responder ao feedback (Thanks, that's really helpful, Could you give me an example?, I take your point, That's fair)", es="Dar y recibir comentarios constructivos: empezar por lo positivo (What worked really well was…, I was really impressed by…), proponer mejoras (It might be even better if…, One thing you could consider is…, I'd encourage you to…, Next time, perhaps…), ser concreto, y responder a los comentarios (Thanks, that's really helpful, Could you give me an example?, I take your point, That's fair)", en="Giving and receiving constructive feedback: starting with the positive (What worked really well was…, I was really impressed by…), suggesting improvements (It might be even better if…, One thing you could consider is…, I'd encourage you to…, Next time, perhaps…), being specific, and responding to feedback (Thanks, that's really helpful, Could you give me an example?, I take your point, That's fair)",
 cenas=[dict(pt="Depois da apresentação", es="Después de la presentación", en="After the presentation"), dict(pt="Tomás recebe feedback", es="Tomás recibe comentarios", en="Tomás receives feedback")],
 dlg=[
  ["Tomás", "Leire, could I give you some feedback on your presentation this morning?", "Leire, posso te dar um retorno sobre a sua apresentação de hoje de manhã?", "Leire, ¿te puedo comentar algo sobre tu presentación de esta mañana?"],
  ["Leire", "Of course. Be honest!", "Claro. Seja sincero!", "Claro. ¡Sé sincero!"],
  ["Tomás", "What worked really well was your opening. The story about the hospital data grabbed everyone's attention.", "O que funcionou muito bem foi a sua abertura. A história sobre os dados hospitalares prendeu a atenção de todos.", "Lo que funcionó muy bien fue el inicio. La historia de los datos del hospital captó la atención de todos."],
  ["Leire", "Thanks, I was nervous about that.", "Obrigada, eu estava nervosa com isso.", "Gracias, eso me tenía nerviosa."],
  ["Tomás", "I was also really impressed by how clearly you explained the charts. One thing you could consider is slowing down a little in the second half.", "Também fiquei muito impressionado com a clareza com que você explicou os gráficos. Uma coisa que você poderia considerar é desacelerar um pouco na segunda metade.", "También me impresionó lo claro que explicaste los gráficos. Algo que podrías plantearte es ir un poco más despacio en la segunda mitad."],
  ["Leire", "Was I speaking too fast? Could you give me an example?", "Eu estava falando rápido demais? Você poderia me dar um exemplo?", "¿Hablaba demasiado rápido? ¿Me pones un ejemplo?"],
  ["Tomás", "When you described the budget, a few people seemed lost. It might be even better if you paused after each figure.", "Quando você descreveu o orçamento, algumas pessoas pareciam perdidas. Talvez ficasse ainda melhor se você fizesse uma pausa depois de cada número.", "Cuando describiste el presupuesto, algunos parecían perdidos. Quizá quedaría aún mejor si hicieras una pausa después de cada cifra."],
  ["Leire", "That's fair. Thanks, that's really helpful.", "Justo. Obrigada, isso é muito útil.", "Es justo. Gracias, me ayuda mucho."],
 ],
 cena2=[
  ["Amaia", "Tomás, I'd like to give you some feedback on the project plan.", "Tomás, gostaria de te dar um retorno sobre o plano do projeto.", "Tomás, me gustaría comentarte algunas cosas sobre el plan del proyecto."],
  ["Amaia", "The structure is excellent. However, I'd encourage you to involve the team more in the planning stage. Next time, perhaps share a draft before finalising it.", "A estrutura está excelente. No entanto, eu te incentivaria a envolver mais a equipe na fase de planejamento. Da próxima vez, talvez compartilhe um rascunho antes de finalizá-lo.", "La estructura es excelente. Sin embargo, te animaría a implicar más al equipo en la fase de planificación. La próxima vez, quizá podrías compartir un borrador antes de cerrarlo."],
  ["Tomás", "I take your point. I suppose I wanted to impress you with a finished plan.", "Entendo o seu ponto. Acho que eu queria te impressionar com um plano pronto.", "Entiendo lo que dices. Supongo que quería impresionarte con un plan terminado."],
  ["Amaia", "Your work is always impressive. But a plan the team has helped to build is a plan the team will follow.", "O seu trabalho é sempre impressionante. Mas um plano que a equipe ajudou a construir é um plano que a equipe vai seguir.", "Tu trabajo siempre impresiona. Pero un plan que el equipo ha ayudado a construir es un plan que el equipo seguirá."],
 ],
 voc=[
  ["give feedback", "dar um retorno", "dar comentarios, valorar", "tell someone how well they did"],
  ["what worked really well", "o que funcionou muito bem", "lo que funcionó muy bien", "the most successful part"],
  ["grab attention", "prender a atenção", "captar la atención", "make people notice"],
  ["be impressed by", "ficar impressionado com", "impresionarse por", "admire"],
  ["one thing you could consider", "uma coisa que você poderia considerar", "algo que podrías plantearte", "a polite suggestion"],
  ["slow down", "desacelerar", "ir más despacio", "go more slowly"],
  ["could you give me an example?", "você poderia me dar um exemplo?", "¿me pones un ejemplo?", "a request for specific detail"],
  ["seem lost", "parecer perdido", "parecer perdido", "look confused"],
  ["it might be even better if", "talvez ficasse ainda melhor se", "quizá quedaría aún mejor si", "a positive way to suggest improvement"],
  ["pause", "fazer uma pausa", "hacer una pausa", "stop briefly"],
  ["that's fair", "justo", "es justo", "I accept that"],
  ["I'd encourage you to", "eu te incentivaria a", "te animaría a", "a polite recommendation"],
  ["involve", "envolver", "implicar", "include someone in an activity"],
  ["planning stage", "fase de planejamento", "fase de planificación", "the time when plans are made"],
  ["finalise", "finalizar", "cerrar, ultimar", "complete the final version"],
  ["I take your point", "entendo o seu ponto", "entiendo lo que dices", "I accept your argument"],
 ],
 gram=dict(
  pt="<b>Começar pelo positivo</b><br>• <i>What worked really well was… · I was really impressed by… · You did a great job of + -ing</i>" + HR +
     "<b>Sugerir melhorias</b><br>• <i>One thing you could consider is + -ing · It might be even better if you + passado · I'd encourage you to… · Next time, perhaps…</i><br>• <b>Específico</b>: <i>When you described the budget, a few people seemed lost.</i> (✘ <i>It was confusing.</i>)" + HR +
     "<b>Receber feedback</b><br>• <i>Thanks, that's really helpful. · Could you give me an example? · That's fair. · I take your point. · I hadn't thought of that.</i>" + HR +
     "<b>Clivadas e condicionais</b><br>• <i>What worked well was… · It might be better if you paused…</i> (passado = hipótese suave)",
  es="<b>Empezar por lo positivo</b><br>• <i>What worked really well was… · I was really impressed by… · You did a great job of + -ing</i>" + HR +
     "<b>Proponer mejoras</b><br>• <i>One thing you could consider is + -ing · It might be even better if you + pasado · I'd encourage you to… · Next time, perhaps…</i><br>• <b>Concreto</b>: <i>When you described the budget, a few people seemed lost.</i> (✘ <i>It was confusing.</i>)" + HR +
     "<b>Recibir comentarios</b><br>• <i>Thanks, that's really helpful. · Could you give me an example? · That's fair. · I take your point. · I hadn't thought of that.</i>" + HR +
     "<b>Escindidas y condicionales</b><br>• <i>What worked well was… · It might be better if you paused…</i> (pasado = hipótesis suave)",
  en="<i>What worked really well was · I was really impressed by · You did a great job of</i>" + HR +
     "<i>One thing you could consider is · It might be even better if you… · I'd encourage you to · Next time, perhaps</i> · be specific" + HR +
     "<i>Thanks, that's really helpful · Could you give me an example? · That's fair · I take your point</i>" + HR +
     "<i>It might be better if you paused</i>",
 ),
 leitura=dict(
  tit="The art of feedback",
  texto="Feedback is one of the most powerful tools a leader has — and one of the most frequently misused. Research suggests that well-delivered feedback can significantly improve performance, while poorly delivered feedback can damage motivation and relationships for months.\nOne popular technique is the so-called \"feedback sandwich\": positive comment, criticism, positive comment. While it can soften difficult messages, many experts now argue that it has serious weaknesses. Employees quickly learn to recognise the pattern and may either ignore the praise or miss the criticism altogether. A more effective approach, they suggest, is to be specific and honest about both strengths and areas for improvement.\nSpecificity is essential. \"Good job\" or \"That wasn't very clear\" gives the listener little to act on. Compare this with \"Your opening story grabbed everyone's attention\" or \"When you explained the budget, several people seemed lost — it might help to pause after each figure.\" Specific feedback focuses on behaviour rather than personality, which makes it easier to accept and to use.\nTiming matters too. Feedback is most useful when it comes soon after the event, while details are fresh, and in private when it involves criticism. Many organisations now encourage regular informal conversations rather than relying on a single annual review.\nReceiving feedback well is a skill in itself. Natural reactions such as defensiveness or justification can prevent people from learning. Experts recommend listening fully, asking for examples, thanking the person and taking time to reflect before responding.\nUltimately, feedback works best within a relationship of trust. When people believe that their manager genuinely wants them to succeed, even difficult messages can be heard as help rather than attack.",
  perguntas=[
   ["What is the \"feedback sandwich\"?", "positive comment, criticism, positive comment", ["positive comment, criticism, positive comment", "only criticism", "feedback given at lunch"]],
   ["What weakness of the sandwich do experts mention?", "Employees recognise the pattern and may ignore parts of it.", ["Employees recognise the pattern and may ignore parts of it.", "It is too short.", "It is only used by bad managers."]],
   ["Why is specific feedback better?", "It gives the listener something to act on.", ["It gives the listener something to act on.", "It is longer.", "It focuses on personality."]],
   ["When is feedback most useful?", "soon after the event", ["soon after the event", "once a year", "never"]],
   ["What do experts recommend when receiving feedback?", "listen fully, ask for examples and reflect", ["listen fully, ask for examples and reflect", "defend yourself immediately", "ignore it"]],
  ],
  glossario=[["misused", "mal utilizado", "mal utilizado", "used wrongly"], ["praise", "elogio", "elogio", "words of approval"], ["specificity", "especificidade", "concreción", "the quality of being precise"], ["annual review", "avaliação anual", "evaluación anual", "a yearly assessment of an employee"], ["defensiveness", "postura defensiva", "actitud defensiva", "reacting as if being attacked"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva uma mensagem de feedback (cerca de 120 palavras) para um colega que fez uma apresentação, escreveu um relatório ou organizou um evento. Comece pelo positivo, faça duas sugestões específicas e termine de forma encorajadora, usando pelo menos seis expressões da lição.",
   es="Escribe un mensaje con comentarios (unas 120 palabras) para un compañero que hizo una presentación, redactó un informe u organizó un evento. Empieza por lo positivo, haz dos sugerencias concretas y termina con ánimo, usando al menos seis expresiones de la lección.",
   en="Write a feedback message (about 120 words) to a colleague who gave a presentation, wrote a report or organised an event. Start with the positive, make two specific suggestions and finish encouragingly, using at least six expressions from the lesson."),
  min=110, usar=["What worked really well was", "I was really impressed by", "One thing you could consider", "It might be even better if", "I'd encourage you to", "Next time"],
  modelo="Hi Iker,\nThanks for organising the team-building day on Saturday. What worked really well was the treasure hunt in the old quarter — everyone was laughing, and people from different departments got to know each other.\nI was really impressed by how calmly you dealt with the rain at lunchtime.\nOne thing you could consider for future events is sending the timetable a few days earlier, as some people weren't sure when to arrive. It might be even better if each group had a mixture of new and experienced staff.\nI'd encourage you to collect quick feedback from everyone this week while it's still fresh. Next time, I'd be happy to help with the planning.\nGreat job overall!\nTomás",
  dicas=dict(pt="Hi…, Thanks for… What worked really well was… · I was really impressed by… · One thing you could consider for future… is… · It might be even better if… · I'd encourage you to… · Next time, … · Great job overall!", es="Hi…, Thanks for… What worked really well was… · I was really impressed by… · One thing you could consider for future… is… · It might be even better if… · I'd encourage you to… · Next time, … · Great job overall!", en="Hi…, Thanks for… What worked really well was… · I was really impressed by… · One thing you could consider for future… is… · It might be even better if… · I'd encourage you to… · Next time, … · Great job overall!"),
 ),
 ex=[
  ["Could I give you some ___ on your presentation?", "feedback", ["feedback", "feed", "backfeed"]],
  ["What ___ really well was your opening.", "worked", ["worked", "work", "working"]],
  ["The story ___ everyone's attention.", "grabbed", ["grabbed", "grabbing", "grab"]],
  ["I was really ___ by how clearly you explained the charts.", "impressed", ["impressed", "impressive", "impressing"]],
  ["One thing you could ___ is slowing down.", "consider", ["consider", "considerate", "considering"]],
  ["One thing you could consider is ___ down.", "slowing", ["slowing", "slow", "to slow"]],
  ["Could you give me an ___?", "example", ["example", "sample", "exam"]],
  ["A few people seemed ___.", "lost", ["lost", "lose", "losing"]],
  ["It might be even better if you ___ after each figure.", "paused", ["paused", "pause", "pausing"]],
  ["That's ___. Thanks, that's really helpful.", "fair", ["fair", "fare", "fear"]],
  ["I'd ___ you to involve the team more.", "encourage", ["encourage", "courage", "encouraging"]],
  ["…in the planning ___.", "stage", ["stage", "stadium", "step"]],
 ],
 ex2=[
  ["Share a draft before ___ it.", "finalising", ["finalising", "finalise", "finally"]],
  ["I take your ___.", "point", ["point", "pint", "part"]],
  ["You did a great job ___ organising the event.", "of", ["of", "for", "in"]],
  ["Leire said she hadn't ___ of pausing after each figure.", "thought", ["thought", "think", "taught"]],
  ["The feedback ___ is a well-known technique.", "sandwich", ["sandwich", "sandbag", "sandwiches of"]],
  ["Good feedback focuses on behaviour, not ___.", "personality", ["personality", "personal", "person"]],
  ["Leire asked for ___ examples.", "specific", ["specific", "specify", "specifically"]],
  ["Thanks, that's really ___.", "helpful", ["helpful", "helpless", "helping"]],
 ],
 falar=[
  ["Could I give you some feedback on your presentation?", "Posso te dar um retorno sobre a sua apresentação?", "¿Te puedo comentar algo sobre tu presentación?"],
  ["What worked really well was your opening.", "O que funcionou muito bem foi a sua abertura.", "Lo que funcionó muy bien fue el inicio."],
  ["I was really impressed by how clearly you explained the charts.", "Fiquei muito impressionado com a clareza com que você explicou os gráficos.", "Me impresionó lo claro que explicaste los gráficos."],
  ["One thing you could consider is slowing down a little.", "Uma coisa que você poderia considerar é desacelerar um pouco.", "Algo que podrías plantearte es ir un poco más despacio."],
  ["Could you give me an example?", "Você poderia me dar um exemplo?", "¿Me pones un ejemplo?"],
  ["It might be even better if you paused after each figure.", "Talvez ficasse ainda melhor se você fizesse uma pausa depois de cada número.", "Quizá quedaría aún mejor si hicieras una pausa después de cada cifra."],
  ["That's fair. Thanks, that's really helpful.", "Justo. Obrigada, isso é muito útil.", "Es justo. Gracias, me ayuda mucho."],
  ["I'd encourage you to involve the team more.", "Eu te incentivaria a envolver mais a equipe.", "Te animaría a implicar más al equipo."],
  ["I take your point about involving the team.", "Entendo o seu ponto sobre envolver a equipe.", "Entiendo lo que dices sobre implicar al equipo."],
  ["A plan the team has helped to build is a plan the team will follow.", "Um plano que a equipe ajudou a construir é um plano que a equipe vai seguir.", "Un plan que el equipo ha ayudado a construir es un plan que el equipo seguirá."],
 ],
 trans=[
  ["neg", "Leire spoke too slowly.", ["Leire didn't speak too slowly.", "Leire did not speak too slowly."]],
  ["perg", "The opening grabbed everyone's attention.", ["Did the opening grab everyone's attention?"]],
  ["sujeito", "Tomás gave Leire feedback.", ["Tomás and Amaia gave Leire feedback."], "Tomás and Amaia"],
  ["corrigir", "One thing you could consider is to slow down.", ["One thing you could consider is slowing down."]],
  ["corrigir", "It might be even better if you pause after each figure.", ["It might be even better if you paused after each figure."]],
  ["corrigir", "I was really impressed for your opening.", ["I was really impressed by your opening.", "I was really impressed with your opening."]],
  ["corrigir", "I'd encourage you involving the team.", ["I'd encourage you to involve the team."]],
  ["completar", "(…a fase de planejamento) …the planning ___", ["stage"]],
  ["completar", "(…o plano do projeto) …the project ___", ["plan"]],
  ["completar", "(…a segunda metade) …the second ___", ["half"]],
 ],
))

L.append(dict(
 id=1377, tit="Clearing the air and meeting halfway: idioms and phrasal verbs for managing conflict", pt="Expressões e phrasal verbs para gerir conflitos na equipe: fall out (with), clash, not see eye to eye, get on someone's nerves, clear the air, sort out, iron out, smooth things over, meet halfway, come to a compromise, bury the hatchet, agree to disagree, put yourself in someone's shoes, e o papel do mediador", es="Expresiones y phrasal verbs para gestionar conflictos en el equipo: fall out (with), clash, not see eye to eye, get on someone's nerves, clear the air, sort out, iron out, smooth things over, meet halfway, come to a compromise, bury the hatchet, agree to disagree, put yourself in someone's shoes, y el papel del mediador", en="Idioms and phrasal verbs for managing conflict in a team: fall out (with), clash, not see eye to eye, get on someone's nerves, clear the air, sort out, iron out, smooth things over, meet halfway, come to a compromise, bury the hatchet, agree to disagree, put yourself in someone's shoes, and the role of the mediator",
 cenas=[dict(pt="O conflito na equipe", es="El conflicto del equipo", en="The team conflict"), dict(pt="A conversa", es="La conversación", en="The conversation")],
 dlg=[
  ["Amaia", "Tomás, I've noticed that Xabier and Leire haven't been speaking much lately. Have they fallen out?", "Tomás, notei que o Xabier e a Leire não têm conversado muito ultimamente. Eles brigaram?", "Tomás, he notado que Xabier y Leire apenas se hablan últimamente. ¿Se han enfadado?"],
  ["Tomás", "I think so. They don't see eye to eye on the marketing plan. Their styles clash — Xabier likes detailed plans, Leire prefers to improvise.", "Acho que sim. Eles não concordam sobre o plano de marketing. Os estilos deles se chocam — o Xabier gosta de planos detalhados, a Leire prefere improvisar.", "Creo que sí. No están de acuerdo con el plan de marketing. Sus estilos chocan: a Xabier le gustan los planes detallados y Leire prefiere improvisar."],
  ["Amaia", "And it's affecting the whole team. We need to sort this out before it gets worse.", "E isso está afetando a equipe inteira. Precisamos resolver isso antes que piore.", "Y está afectando a todo el equipo. Tenemos que arreglarlo antes de que vaya a más."],
  ["Tomás", "Should we have a meeting to clear the air?", "Deveríamos fazer uma reunião para desanuviar o clima?", "¿Deberíamos hacer una reunión para aclarar las cosas?"],
  ["Amaia", "Yes, but separately first. I'll ask each of them to put themselves in the other's shoes.", "Sim, mas separadamente primeiro. Vou pedir a cada um que se coloque no lugar do outro.", "Sí, pero primero por separado. Le pediré a cada uno que se ponga en el lugar del otro."],
  ["Tomás", "Good idea. Maybe they can meet halfway — a basic plan with room for improvisation.", "Boa ideia. Talvez eles possam chegar a um meio-termo — um plano básico com espaço para improvisação.", "Buena idea. Quizá puedan llegar a un punto intermedio: un plan básico con margen para improvisar."],
  ["Amaia", "Exactly. I'm sure we can iron out the details together.", "Exatamente. Tenho certeza de que podemos acertar os detalhes juntos.", "Exacto. Seguro que entre todos podemos limar los detalles."],
  ["Tomás", "I hope so. To be honest, the tension was starting to get on my nerves too!", "Espero que sim. Para ser sincero, a tensão estava começando a me irritar também!", "Eso espero. ¡La verdad es que la tensión también estaba empezando a sacarme de quicio!"],
 ],
 cena2=[
  ["Leire", "We talked it through with Amaia. We've come to a compromise: Xabier writes the plan, and I have freedom with the social media.", "Conversamos com a Amaia. Chegamos a um acordo: o Xabier escreve o plano, e eu tenho liberdade com as redes sociais.", "Lo hablamos con Amaia. Hemos llegado a un acuerdo: Xabier redacta el plan y yo tengo libertad con las redes sociales."],
  ["Tomás", "That's great news! So you've buried the hatchet?", "Que ótima notícia! Então vocês fizeram as pazes?", "¡Qué buena noticia! ¿Así que habéis hecho las paces?"],
  ["Leire", "More or less. On some things we've agreed to disagree.", "Mais ou menos. Em algumas coisas concordamos em discordar.", "Más o menos. En algunas cosas hemos acordado no estar de acuerdo."],
  ["Tomás", "Well, Amaia did a great job of smoothing things over.", "Bom, a Amaia fez um ótimo trabalho para acalmar os ânimos.", "Bueno, Amaia hizo un gran trabajo calmando los ánimos."],
 ],
 voc=[
  ["fall out (with)", "brigar (com)", "enfadarse, pelearse (con)", "stop being friendly after an argument"],
  ["not see eye to eye", "não concordar", "no estar de acuerdo", "have different opinions"],
  ["clash", "chocar", "chocar", "be in conflict"],
  ["improvise", "improvisar", "improvisar", "do something without planning"],
  ["sort out", "resolver", "arreglar, solucionar", "solve a problem"],
  ["get worse", "piorar", "empeorar, ir a más", "become more serious"],
  ["clear the air", "desanuviar o clima", "aclarar las cosas", "talk openly to end bad feelings"],
  ["put yourself in someone's shoes", "colocar-se no lugar de alguém", "ponerse en el lugar de alguien", "imagine their situation"],
  ["meet halfway", "chegar a um meio-termo", "llegar a un punto intermedio", "each accept part of the other's position"],
  ["iron out", "acertar, aparar arestas", "limar", "solve small problems"],
  ["get on someone's nerves", "irritar alguém", "sacar de quicio a alguien", "annoy someone"],
  ["talk it through", "conversar a fundo", "hablarlo detenidamente", "discuss something thoroughly"],
  ["come to a compromise", "chegar a um acordo", "llegar a un acuerdo", "agree by each giving something"],
  ["bury the hatchet", "fazer as pazes", "hacer las paces", "stop arguing and become friends again"],
  ["agree to disagree", "concordar em discordar", "acordar no estar de acuerdo", "accept different opinions"],
  ["smooth things over", "acalmar os ânimos", "calmar los ánimos", "make a difficult situation better"],
 ],
 gram=dict(
  pt="<b>O conflito</b><br>• <i>fall out (with someone) · not see eye to eye (on something) · their styles clash · get on someone's nerves · tension</i>" + HR +
     "<b>Resolver</b><br>• <i>sort out · iron out (the details) · clear the air · talk it through · smooth things over</i>" + HR +
     "<b>O acordo</b><br>• <i>meet (someone) halfway · come to / reach a compromise · bury the hatchet · agree to disagree</i>" + HR +
     "<b>Empatia</b><br>• <i>put yourself in someone's shoes · see things from someone's point of view</i><br>• Separáveis: <i>sort it out · iron them out</i> · Inseparável: <i>fall out with</i>",
  es="<b>El conflicto</b><br>• <i>fall out (with someone) · not see eye to eye (on something) · their styles clash · get on someone's nerves · tension</i>" + HR +
     "<b>Resolver</b><br>• <i>sort out · iron out (the details) · clear the air · talk it through · smooth things over</i>" + HR +
     "<b>El acuerdo</b><br>• <i>meet (someone) halfway · come to / reach a compromise · bury the hatchet · agree to disagree</i>" + HR +
     "<b>Empatía</b><br>• <i>put yourself in someone's shoes · see things from someone's point of view</i><br>• Separables: <i>sort it out · iron them out</i> · Inseparable: <i>fall out with</i>",
  en="<i>fall out with · not see eye to eye · clash · get on someone's nerves</i>" + HR +
     "<i>sort out · iron out · clear the air · talk it through · smooth things over</i>" + HR +
     "<i>meet halfway · come to a compromise · bury the hatchet · agree to disagree</i>" + HR +
     "<i>put yourself in someone's shoes</i> · <i>sort it out</i> (separable)",
 ),
 leitura=dict(
  tit="Conflict isn't always bad",
  texto="Most people instinctively see conflict at work as something negative, to be avoided or resolved as quickly as possible. Yet organisational psychologists distinguish between different kinds of conflict, not all of which are harmful.\nTask conflict — disagreement about ideas, plans or methods — can actually be productive. When team members who don't see eye to eye discuss their views openly, they often reach better decisions than teams in which everyone agrees too quickly. A team that never argues may simply be one in which people are afraid to speak.\nRelationship conflict is different. When disagreements become personal, and colleagues fall out or start to get on each other's nerves, performance and wellbeing usually suffer. Problems arise especially when task conflict turns into relationship conflict: a debate about a marketing plan, for example, may gradually become a feud between two people whose working styles clash.\nManagers play a vital role in preventing this escalation. Experts recommend addressing tension early rather than hoping it will disappear. Private conversations allow each person to express their frustrations, and asking them to put themselves in the other's shoes can reduce hostility. A joint meeting can then help to clear the air and to iron out practical differences.\nThe aim is not necessarily complete agreement. Sometimes colleagues will come to a compromise, with each meeting the other halfway; sometimes they will simply agree to disagree on certain issues while continuing to work together respectfully.\nPerhaps the most important lesson is that well-managed conflict can strengthen a team. Colleagues who have successfully sorted out a disagreement often trust each other more afterwards than they did before.",
  perguntas=[
   ["What is task conflict?", "disagreement about ideas, plans or methods", ["disagreement about ideas, plans or methods", "personal dislike", "a physical fight"]],
   ["Why can task conflict be productive?", "Open discussion often leads to better decisions.", ["Open discussion often leads to better decisions.", "It makes meetings shorter.", "It stops people speaking."]],
   ["What happens when conflict becomes personal?", "Performance and wellbeing usually suffer.", ["Performance and wellbeing usually suffer.", "Teams become stronger immediately.", "Nothing changes."]],
   ["What do experts recommend managers do?", "address tension early", ["address tension early", "wait for it to disappear", "fire both people"]],
   ["What can happen after a disagreement is sorted out?", "Colleagues may trust each other more.", ["Colleagues may trust each other more.", "They never speak again.", "The team breaks up."]],
  ],
  glossario=[["instinctively", "instintivamente", "instintivamente", "without thinking"], ["feud", "rixa, inimizade", "enemistad", "a long, bitter dispute"], ["escalation", "escalada", "escalada", "becoming more serious"], ["hostility", "hostilidade", "hostilidad", "unfriendly behaviour"], ["joint meeting", "reunião conjunta", "reunión conjunta", "a meeting with both sides"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um relato (cerca de 120 palavras) de um conflito numa equipe, turma ou família e como ele foi resolvido (real ou imaginado). Use pelo menos oito expressões e phrasal verbs de conflito da lição.",
   es="Escribe un relato (unas 120 palabras) de un conflicto en un equipo, clase o familia y cómo se resolvió (real o imaginado). Usa al menos ocho expresiones y phrasal verbs del conflicto de la lección.",
   en="Write an account (about 120 words) of a conflict in a team, class or family and how it was resolved (real or imagined). Use at least eight conflict idioms and phrasal verbs from the lesson."),
  min=110, usar=["fell out", "didn't see eye to eye", "clashed", "get on", "nerves", "clear the air", "put", "shoes", "meet halfway", "agreed to disagree"],
  modelo="Last year, two members of my university project group fell out just before our final presentation. They didn't see eye to eye on the design of the app: one wanted a simple interface, the other wanted lots of features. Their personalities clashed, and the tension began to get on everyone's nerves.\nIn the end, our tutor suggested a meeting to clear the air. She asked each of them to put themselves in the other's shoes and explain the other person's idea.\nThat changed everything. They managed to meet halfway: a simple main screen with advanced options hidden in a menu.\nOn the colours, they agreed to disagree, so we let the users vote. Our presentation was a success, and they are now good friends.",
  dicas=dict(pt="Last year, two members of… fell out just before… · They didn't see eye to eye on…: … · Their personalities clashed, and the tension began to get on everyone's nerves · In the end, … suggested a meeting to clear the air · She asked each of them to put themselves in the other's shoes… · They managed to meet halfway: … · On…, they agreed to disagree…", es="Last year, two members of… fell out just before… · They didn't see eye to eye on…: … · Their personalities clashed, and the tension began to get on everyone's nerves · In the end, … suggested a meeting to clear the air · She asked each of them to put themselves in the other's shoes… · They managed to meet halfway: … · On…, they agreed to disagree…", en="Last year, two members of… fell out just before… · They didn't see eye to eye on…: … · Their personalities clashed, and the tension began to get on everyone's nerves · In the end, … suggested a meeting to clear the air · She asked each of them to put themselves in the other's shoes… · They managed to meet halfway: … · On…, they agreed to disagree…"),
 ),
 ex=[
  ["Have Xabier and Leire fallen ___?", "out", ["out", "off", "down"]],
  ["They don't see eye to ___ on the marketing plan.", "eye", ["eye", "ear", "face"]],
  ["Their styles ___.", "clash", ["clash", "crash", "clasp"]],
  ["Leire prefers to ___.", "improvise", ["improvise", "improve", "imprison"]],
  ["We need to sort this ___.", "out", ["out", "off", "up"]],
  ["…before it gets ___.", "worse", ["worse", "worst", "bad"]],
  ["Should we have a meeting to clear the ___?", "air", ["air", "sky", "room"]],
  ["…to put themselves in the other's ___.", "shoes", ["shoes", "feet", "boots"]],
  ["Maybe they can meet ___.", "halfway", ["halfway", "half", "midway of"]],
  ["We can iron ___ the details together.", "out", ["out", "off", "up"]],
  ["The tension was starting to get on my ___.", "nerves", ["nerves", "nerve", "nervous"]],
  ["We've come ___ a compromise.", "to", ["to", "at", "in"]],
 ],
 ex2=[
  ["So you've buried the ___?", "hatchet", ["hatchet", "hammer", "hatch"]],
  ["On some things we've agreed to ___.", "disagree", ["disagree", "disagreement", "agree"]],
  ["Amaia did a great job of smoothing things ___.", "over", ["over", "out", "down"]],
  ["We talked it ___ with Amaia.", "through", ["through", "over of", "out of"]],
  ["Patxi fell out ___ his neighbour over a parking space.", "with", ["with", "to", "against"]],
  ["Leire and Xabier reached a ___ after the meeting.", "compromise", ["compromise", "commitment", "compromised"]],
  ["Their working styles ___ constantly.", "clashed", ["clashed", "crashed", "classed"]],
  ["The manager helped them sort ___ out.", "it", ["it", "out it", "them of"]],
 ],
 falar=[
  ["Have they fallen out?", "Eles brigaram?", "¿Se han enfadado?"],
  ["They don't see eye to eye on the marketing plan.", "Eles não concordam sobre o plano de marketing.", "No están de acuerdo con el plan de marketing."],
  ["Their styles clash.", "Os estilos deles se chocam.", "Sus estilos chocan."],
  ["We need to sort this out before it gets worse.", "Precisamos resolver isso antes que piore.", "Tenemos que arreglarlo antes de que vaya a más."],
  ["Should we have a meeting to clear the air?", "Deveríamos fazer uma reunião para desanuviar o clima?", "¿Deberíamos hacer una reunión para aclarar las cosas?"],
  ["I'll ask each of them to put themselves in the other's shoes.", "Vou pedir a cada um que se coloque no lugar do outro.", "Le pediré a cada uno que se ponga en el lugar del otro."],
  ["Maybe they can meet halfway.", "Talvez eles possam chegar a um meio-termo.", "Quizá puedan llegar a un punto intermedio."],
  ["We've come to a compromise.", "Chegamos a um acordo.", "Hemos llegado a un acuerdo."],
  ["So you've buried the hatchet?", "Então vocês fizeram as pazes?", "¿Así que habéis hecho las paces?"],
  ["On some things we've agreed to disagree.", "Em algumas coisas concordamos em discordar.", "En algunas cosas hemos acordado no estar de acuerdo."],
 ],
 trans=[
  ["neg", "Xabier and Leire see eye to eye.", ["Xabier and Leire don't see eye to eye.", "Xabier and Leire do not see eye to eye."]],
  ["perg", "They have come to a compromise.", ["Have they come to a compromise?"]],
  ["sujeito", "Amaia smoothed things over.", ["Amaia and Tomás smoothed things over."], "Amaia and Tomás"],
  ["corrigir", "They don't see eyes to eyes.", ["They don't see eye to eye."]],
  ["corrigir", "We need to sort out it.", ["We need to sort it out."]],
  ["corrigir", "We've come at a compromise.", ["We've come to a compromise."]],
  ["corrigir", "Put yourself in her feet.", ["Put yourself in her shoes."]],
  ["completar", "(…o plano de marketing) …the marketing ___", ["plan"]],
  ["completar", "(…as redes sociais) …social ___", ["media"]],
  ["completar", "(…a equipe inteira) …the whole ___", ["team"]],
 ],
))

L.append(dict(
 id=1378, tit="Weighing up the pros and cons: the language of decision-making", pt="A linguagem da tomada de decisões: weigh up, the pros and cons, the upside / the downside, on the one hand… on the other hand, a trade-off, rule out, opt for, go ahead with, put on hold, it boils down to, the bottom line, sleep on it, a calculated risk, e estruturas para comparar opções (X outweighs Y, the advantages of X far outweigh…)", es="El lenguaje de la toma de decisiones: weigh up, the pros and cons, the upside / the downside, on the one hand… on the other hand, a trade-off, rule out, opt for, go ahead with, put on hold, it boils down to, the bottom line, sleep on it, a calculated risk, y estructuras para comparar opciones (X outweighs Y, the advantages of X far outweigh…)", en="The language of decision-making: weigh up, the pros and cons, the upside / the downside, on the one hand… on the other hand, a trade-off, rule out, opt for, go ahead with, put on hold, it boils down to, the bottom line, sleep on it, a calculated risk, and structures for comparing options (X outweighs Y, the advantages of X far outweigh…)",
 cenas=[dict(pt="Três opções", es="Tres opciones", en="Three options"), dict(pt="A decisão", es="La decisión", en="The decision")],
 dlg=[
  ["Amaia", "We have to decide how to launch the app in Latin America. Let's weigh up the options.", "Temos que decidir como lançar o app na América Latina. Vamos avaliar as opções.", "Tenemos que decidir cómo lanzar la app en Latinoamérica. Sopesemos las opciones."],
  ["Tomás", "Option one: launch in all countries at once. The upside is speed; the downside is cost.", "Opção um: lançar em todos os países de uma vez. A vantagem é a velocidade; a desvantagem é o custo.", "Opción uno: lanzar en todos los países a la vez. La ventaja es la rapidez; el inconveniente, el coste."],
  ["Leire", "Option two: start with Brazil and Mexico. On the one hand, it's cheaper; on the other hand, we might lose time.", "Opção dois: começar com o Brasil e o México. Por um lado, é mais barato; por outro, podemos perder tempo.", "Opción dos: empezar por Brasil y México. Por un lado, es más barato; por otro, podríamos perder tiempo."],
  ["Xabier", "And option three — wait a year — I think we can rule out. Competitors are moving too fast.", "E a opção três — esperar um ano — acho que podemos descartar. Os concorrentes estão andando rápido demais.", "Y la opción tres, esperar un año, creo que la podemos descartar. La competencia avanza demasiado rápido."],
  ["Amaia", "Agreed. So it boils down to a trade-off between speed and cost.", "Concordo. Então tudo se resume a um equilíbrio entre velocidade e custo.", "De acuerdo. O sea, que todo se reduce a elegir entre rapidez y coste."],
  ["Tomás", "In my view, the advantages of option two far outweigh the disadvantages. We can learn from two markets before expanding.", "Na minha opinião, as vantagens da opção dois superam em muito as desvantagens. Podemos aprender com dois mercados antes de expandir.", "En mi opinión, las ventajas de la opción dos superan con creces los inconvenientes. Podemos aprender de dos mercados antes de expandirnos."],
  ["Leire", "It's a calculated risk, but I agree. Let's opt for option two.", "É um risco calculado, mas concordo. Vamos optar pela opção dois.", "Es un riesgo calculado, pero estoy de acuerdo. Optemos por la opción dos."],
  ["Amaia", "Before we go ahead with it, let's sleep on it and confirm tomorrow morning.", "Antes de seguirmos em frente, vamos pensar com calma e confirmar amanhã de manhã.", "Antes de seguir adelante, consultémoslo con la almohada y lo confirmamos mañana por la mañana."],
 ],
 cena2=[
  ["Amaia", "Good morning. Having slept on it, I'm happy to go ahead with Brazil and Mexico.", "Bom dia. Depois de pensar com calma, estou de acordo em seguir com o Brasil e o México.", "Buenos días. Tras consultarlo con la almohada, me parece bien seguir adelante con Brasil y México."],
  ["Xabier", "And the Argentinian version? Should we put it on hold?", "E a versão argentina? Devemos colocá-la em espera?", "¿Y la versión argentina? ¿La dejamos en suspenso?"],
  ["Amaia", "Yes, let's put it on hold until we see the first results.", "Sim, vamos colocá-la em espera até vermos os primeiros resultados.", "Sí, dejémosla en suspenso hasta ver los primeros resultados."],
  ["Tomás", "The bottom line is: start small, learn fast and grow carefully.", "A conclusão é: começar pequeno, aprender rápido e crescer com cuidado.", "Lo esencial: empezar con poco, aprender rápido y crecer con cuidado."],
 ],
 voc=[
  ["weigh up", "avaliar, ponderar", "sopesar", "consider carefully"],
  ["option", "opção", "opción", "a possible choice"],
  ["upside", "vantagem, lado positivo", "ventaja", "the positive aspect"],
  ["downside", "desvantagem, lado negativo", "inconveniente", "the negative aspect"],
  ["on the one hand… on the other hand", "por um lado… por outro", "por un lado… por otro", "presenting two sides"],
  ["rule out", "descartar", "descartar", "decide something is not possible"],
  ["competitor", "concorrente", "competidor", "a rival company"],
  ["it boils down to", "tudo se resume a", "todo se reduce a", "the main point is"],
  ["trade-off", "equilíbrio, compensação", "compromiso, compensación", "a balance between two things you can't have together"],
  ["outweigh", "superar, pesar mais que", "superar, pesar más que", "be more important than"],
  ["expand", "expandir", "expandirse", "grow larger"],
  ["calculated risk", "risco calculado", "riesgo calculado", "a risk taken after careful thought"],
  ["opt for", "optar por", "optar por", "choose"],
  ["go ahead with", "seguir em frente com", "seguir adelante con", "start doing something planned"],
  ["sleep on it", "pensar com calma (até o dia seguinte)", "consultarlo con la almohada", "wait until tomorrow to decide"],
  ["put on hold", "colocar em espera", "dejar en suspenso", "delay"],
 ],
 gram=dict(
  pt="<b>Avaliar opções</b><br>• <i>weigh up the options · the pros and cons · the upside / the downside · on the one hand… on the other (hand)…</i>" + HR +
     "<b>Comparar</b><br>• <i>The advantages far outweigh the disadvantages. · It boils down to a trade-off between X and Y.</i>" + HR +
     "<b>Decidir</b><br>• <i>rule out (option three) · opt for · go ahead with · put (it) on hold · sleep on it · take a calculated risk</i>" + HR +
     "<b>Concluir</b><br>• <i>The bottom line is… · All things considered… · On balance, I'd go for…</i><br>• Separável: <i>rule it out · put it on hold</i>",
  es="<b>Valorar opciones</b><br>• <i>weigh up the options · the pros and cons · the upside / the downside · on the one hand… on the other (hand)…</i>" + HR +
     "<b>Comparar</b><br>• <i>The advantages far outweigh the disadvantages. · It boils down to a trade-off between X and Y.</i>" + HR +
     "<b>Decidir</b><br>• <i>rule out (option three) · opt for · go ahead with · put (it) on hold · sleep on it · take a calculated risk</i>" + HR +
     "<b>Concluir</b><br>• <i>The bottom line is… · All things considered… · On balance, I'd go for…</i><br>• Separable: <i>rule it out · put it on hold</i>",
  en="<i>weigh up · pros and cons · upside / downside · on the one hand… on the other</i>" + HR +
     "<i>far outweigh · it boils down to · a trade-off between</i>" + HR +
     "<i>rule out · opt for · go ahead with · put on hold · sleep on it · a calculated risk</i>" + HR +
     "<i>The bottom line is · On balance</i> · <i>rule it out</i>",
 ),
 leitura=dict(
  tit="Why good teams make bad decisions",
  texto="Making decisions is at the heart of leadership, yet research in psychology and behavioural economics has shown that even experienced managers are vulnerable to predictable errors. Understanding these traps can help teams weigh up options more effectively.\nOne of the best known is groupthink, a term coined by the psychologist Irving Janis in the 1970s. In cohesive groups, members may be so keen to maintain harmony that they fail to question a popular idea, rule out alternatives too quickly and ignore warning signs. Many historical failures, from military disasters to corporate scandals, have been attributed partly to groupthink.\nAnother common problem is confirmation bias: the tendency to look for information that supports what we already believe. A manager who is enthusiastic about a project may unconsciously focus on its upside while downplaying its downside.\nTo counter these biases, experts recommend several practices. Assigning someone the role of \"devil's advocate\" ensures that every option is challenged. Listing the pros and cons explicitly, ideally before anyone states a preference, reduces the influence of senior voices. Some companies conduct a \"pre-mortem\": imagining that a decision has failed a year from now and asking why. This simple exercise often reveals risks that nobody had mentioned.\nTiming also matters. Important decisions made late in the day, under time pressure or in a state of excitement tend to be less rational. The traditional advice to sleep on it has some scientific support: a pause allows emotions to settle and new perspectives to emerge.\nUltimately, most decisions involve trade-offs, and no method can eliminate uncertainty. But teams that recognise their own biases are far more likely to take calculated risks rather than reckless ones.",
  perguntas=[
   ["What is groupthink?", "failing to question ideas in order to maintain harmony", ["failing to question ideas in order to maintain harmony", "thinking very fast", "working alone"]],
   ["What is confirmation bias?", "looking for information that supports existing beliefs", ["looking for information that supports existing beliefs", "confirming every decision twice", "asking many questions"]],
   ["What does a devil's advocate do?", "challenges every option", ["challenges every option", "makes the final decision", "agrees with everyone"]],
   ["What is a pre-mortem?", "imagining a decision has failed and asking why", ["imagining a decision has failed and asking why", "a medical examination", "a meeting after a project ends"]],
   ["Why is \"sleep on it\" good advice?", "A pause allows emotions to settle.", ["A pause allows emotions to settle.", "Sleeping makes people agree.", "Decisions are better at night."]],
  ],
  glossario=[["trap", "armadilha", "trampa", "a situation that catches you"], ["coin (a term)", "cunhar (um termo)", "acuñar (un término)", "invent a new word or phrase"], ["cohesive", "coeso", "cohesionado", "closely united"], ["downplay", "minimizar", "restar importancia a", "make something seem less important"], ["reckless", "imprudente", "temerario", "not thinking about danger"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um parágrafo (cerca de 120 palavras) sobre uma decisão importante que você tomou ou vai tomar (estudar fora, mudar de emprego, comprar algo grande), avaliando as opções. Use pelo menos oito expressões de tomada de decisão da lição.",
   es="Escribe un párrafo (unas 120 palabras) sobre una decisión importante que tomaste o vas a tomar (estudiar fuera, cambiar de trabajo, una compra grande), valorando las opciones. Usa al menos ocho expresiones de toma de decisiones de la lección.",
   en="Write a paragraph (about 120 words) about an important decision you made or will make (studying abroad, changing jobs, a big purchase), weighing up the options. Use at least eight decision-making expressions from the lesson."),
  min=110, usar=["weigh up", "the pros and cons", "On the one hand", "on the other hand", "the upside", "the downside", "ruled out", "it boils down to", "outweigh", "slept on it"],
  modelo="Two years ago I had to decide whether to stay in São Paulo or move to Spain. I spent weeks trying to weigh up the pros and cons.\nOn the one hand, staying meant being close to my family and friends. On the other hand, moving offered better study opportunities and a safer environment. The upside of Spain was clear; the downside was leaving everything I knew.\nI quickly ruled out moving to a big city like Madrid, because it was too expensive.\nIn the end, it boils down to what you value most. For me, the advantages of a new start seemed to outweigh the risks.\nI slept on it for a week, then took the calculated risk. I have never regretted it.",
  dicas=dict(pt="Two years ago I had to decide whether to… I spent weeks trying to weigh up the pros and cons · On the one hand, … On the other hand, … · The upside of… was…; the downside was… · I quickly ruled out…, because… · In the end, it boils down to… For me, … seemed to outweigh… · I slept on it…, then took the calculated risk", es="Two years ago I had to decide whether to… I spent weeks trying to weigh up the pros and cons · On the one hand, … On the other hand, … · The upside of… was…; the downside was… · I quickly ruled out…, because… · In the end, it boils down to… For me, … seemed to outweigh… · I slept on it…, then took the calculated risk", en="Two years ago I had to decide whether to… I spent weeks trying to weigh up the pros and cons · On the one hand, … On the other hand, … · The upside of… was…; the downside was… · I quickly ruled out…, because… · In the end, it boils down to… For me, … seemed to outweigh… · I slept on it…, then took the calculated risk"),
 ),
 ex=[
  ["Let's ___ up the options.", "weigh", ["weigh", "way", "weight"]],
  ["The ___ is speed; the downside is cost.", "upside", ["upside", "upstairs", "uptake"]],
  ["The upside is speed; the ___ is cost.", "downside", ["downside", "downstairs", "downturn"]],
  ["On the one ___, it's cheaper.", "hand", ["hand", "side", "way"]],
  ["Option three I think we can rule ___.", "out", ["out", "off", "away"]],
  ["___ are moving too fast.", "Competitors", ["Competitors", "Competitions", "Compositors"]],
  ["So it boils ___ to a trade-off.", "down", ["down", "up", "out"]],
  ["…a ___ between speed and cost.", "trade-off", ["trade-off", "trade-in", "trademark"]],
  ["The advantages far ___ the disadvantages.", "outweigh", ["outweigh", "overweigh", "outway"]],
  ["We can learn from two markets before ___.", "expanding", ["expanding", "expand", "expanded"]],
  ["It's a calculated ___.", "risk", ["risk", "risky", "rise"]],
  ["Let's ___ for option two.", "opt", ["opt", "option", "opted of"]],
 ],
 ex2=[
  ["Before we go ___ with it, let's sleep on it.", "ahead", ["ahead", "forward of", "on"]],
  ["Let's sleep ___ it.", "on", ["on", "over", "with"]],
  ["Should we put it ___ hold?", "on", ["on", "in", "at"]],
  ["The ___ line is: start small.", "bottom", ["bottom", "base", "final"]],
  ["Let's list the pros and ___.", "cons", ["cons", "cones", "counts"]],
  ["The council ruled ___ the new bridge because of the cost.", "out", ["out", "off", "down"]],
  ["On ___, I'd go for option two.", "balance", ["balance", "balanced", "the whole of"]],
  ["Patxi decided to go ahead ___ the kitchen renovation.", "with", ["with", "to", "for"]],
 ],
 falar=[
  ["Let's weigh up the options.", "Vamos avaliar as opções.", "Sopesemos las opciones."],
  ["The upside is speed; the downside is cost.", "A vantagem é a velocidade; a desvantagem é o custo.", "La ventaja es la rapidez; el inconveniente, el coste."],
  ["On the one hand, it's cheaper; on the other hand, we might lose time.", "Por um lado, é mais barato; por outro, podemos perder tempo.", "Por un lado, es más barato; por otro, podríamos perder tiempo."],
  ["I think we can rule out option three.", "Acho que podemos descartar a opção três.", "Creo que podemos descartar la opción tres."],
  ["It boils down to a trade-off between speed and cost.", "Tudo se resume a um equilíbrio entre velocidade e custo.", "Todo se reduce a elegir entre rapidez y coste."],
  ["The advantages far outweigh the disadvantages.", "As vantagens superam em muito as desvantagens.", "Las ventajas superan con creces los inconvenientes."],
  ["It's a calculated risk, but I agree.", "É um risco calculado, mas concordo.", "Es un riesgo calculado, pero estoy de acuerdo."],
  ["Let's sleep on it and confirm tomorrow.", "Vamos pensar com calma e confirmar amanhã.", "Consultémoslo con la almohada y lo confirmamos mañana."],
  ["Let's put it on hold until we see the first results.", "Vamos colocá-la em espera até vermos os primeiros resultados.", "Dejémosla en suspenso hasta ver los primeros resultados."],
  ["The bottom line is: start small, learn fast and grow carefully.", "A conclusão é: começar pequeno, aprender rápido e crescer com cuidado.", "Lo esencial: empezar con poco, aprender rápido y crecer con cuidado."],
 ],
 trans=[
  ["neg", "The team ruled out option two.", ["The team didn't rule out option two.", "The team did not rule out option two."]],
  ["perg", "The advantages outweigh the disadvantages.", ["Do the advantages outweigh the disadvantages?"]],
  ["sujeito", "Amaia slept on it.", ["Amaia and the rest of the team slept on it."], "Amaia and the rest of the team"],
  ["corrigir", "Let's weight up the options.", ["Let's weigh up the options."]],
  ["corrigir", "It boils up to a trade-off.", ["It boils down to a trade-off."]],
  ["corrigir", "Let's put it in hold.", ["Let's put it on hold."]],
  ["corrigir", "The advantages overweight the disadvantages.", ["The advantages outweigh the disadvantages."]],
  ["completar", "(…a versão argentina) …the Argentinian ___", ["version"]],
  ["completar", "(…um risco calculado) …a calculated ___", ["risk"]],
  ["completar", "(…os primeiros resultados) …the first ___", ["results"]],
 ],
))

L.append(dict(
 id=1379, tit="Reading and writing: the C1 follow-up email after a meeting", pt="Leitura e escrita: o e-mail de acompanhamento depois de uma reunião — assunto claro, agradecimento breve, resumo das decisões, pontos de ação com responsável e prazo, questões pendentes, próximos passos, tom profissional e conciso, uso de linguagem de reuniões, tomada de decisão e suavização", es="Lectura y escritura: el correo de seguimiento tras una reunión — asunto claro, agradecimiento breve, resumen de las decisiones, tareas con responsable y plazo, cuestiones pendientes, próximos pasos, tono profesional y conciso, uso del lenguaje de reuniones, toma de decisiones y atenuación", en="Reading and writing: the follow-up email after a meeting — a clear subject line, a brief thank-you, a summary of decisions, action points with owners and deadlines, outstanding issues, next steps, a professional and concise tone, using the language of meetings, decision-making and softening",
 cenas=[dict(pt="Quem escreve a ata?", es="¿Quién redacta el acta?", en="Who writes the summary?"), dict(pt="Revisando o e-mail", es="Revisando el correo", en="Checking the email")],
 dlg=[
  ["Amaia", "Great meeting, everyone. Tomás, could you send a follow-up email summarising what we agreed?", "Ótima reunião, pessoal. Tomás, você poderia mandar um e-mail de acompanhamento resumindo o que combinamos?", "Buena reunión, chicos. Tomás, ¿podrías enviar un correo de seguimiento resumiendo lo que hemos acordado?"],
  ["Tomás", "Of course. Should I include everything we discussed?", "Claro. Devo incluir tudo o que discutimos?", "Claro. ¿Incluyo todo lo que hemos hablado?"],
  ["Amaia", "No — just the decisions, the action points and anything still outstanding. People won't read a long email.", "Não — só as decisões, os pontos de ação e o que ainda estiver pendente. As pessoas não vão ler um e-mail longo.", "No, solo las decisiones, las tareas y lo que quede pendiente. Nadie va a leer un correo largo."],
  ["Tomás", "Should each action point have a name and a deadline?", "Cada ponto de ação deve ter um nome e um prazo?", "¿Cada tarea debe llevar un nombre y un plazo?"],
  ["Amaia", "Absolutely. If nobody owns a task, nobody does it.", "Com certeza. Se ninguém é dono de uma tarefa, ninguém a faz.", "Por supuesto. Si una tarea no tiene responsable, nadie la hace."],
  ["Leire", "And put the action points in a list so they're easy to find.", "E coloque os pontos de ação numa lista para serem fáceis de encontrar.", "Y pon las tareas en una lista para que se encuentren fácilmente."],
  ["Tomás", "Got it. Clear subject line, short summary, numbered action points, next meeting date.", "Entendi. Assunto claro, resumo curto, pontos de ação numerados, data da próxima reunião.", "Entendido. Asunto claro, resumen breve, tareas numeradas y fecha de la próxima reunión."],
  ["Amaia", "Perfect. And please send it today, while everything's still fresh.", "Perfeito. E por favor mande hoje, enquanto tudo ainda está fresco.", "Perfecto. Y envíalo hoy, por favor, mientras todo está fresco."],
 ],
 cena2=[
  ["Leire", "I read your draft. One thing you could consider is making the subject line more specific.", "Li o seu rascunho. Uma coisa que você poderia considerar é deixar o assunto mais específico.", "He leído tu borrador. Algo que podrías plantearte es hacer el asunto más concreto."],
  ["Tomás", "\"Meeting\" is a bit vague, isn't it? How about \"Latin America launch: decisions and action points\"?", "\"Meeting\" é meio vago, não é? Que tal \"Latin America launch: decisions and action points\"?", "\"Meeting\" es un poco vago, ¿no? ¿Qué tal \"Latin America launch: decisions and action points\"?"],
  ["Leire", "Much better. And you wrote \"Xabier must finish the budget.\" It might be better to say \"Xabier will finalise the budget\".", "Muito melhor. E você escreveu \"Xabier must finish the budget.\" Talvez fosse melhor dizer \"Xabier will finalise the budget\".", "Mucho mejor. Y has puesto \"Xabier must finish the budget.\" Quizá sería mejor decir \"Xabier will finalise the budget\"."],
  ["Tomás", "True — less bossy, same message. Thanks, that's really helpful.", "Verdade — menos mandão, mesma mensagem. Obrigado, isso é muito útil.", "Cierto: menos mandón, mismo mensaje. Gracias, me ayuda mucho."],
 ],
 voc=[
  ["follow-up email", "e-mail de acompanhamento", "correo de seguimiento", "an email sent after a meeting"],
  ["summarise", "resumir", "resumir", "give the main points"],
  ["agree", "combinar, acordar", "acordar", "decide together"],
  ["include", "incluir", "incluir", "put in"],
  ["action point", "ponto de ação", "tarea", "a task to be done after a meeting"],
  ["outstanding", "pendente", "pendiente", "not yet done or decided"],
  ["deadline", "prazo", "plazo", "the latest time to finish"],
  ["own a task", "ser responsável por uma tarefa", "ser responsable de una tarea", "be responsible for a task"],
  ["numbered", "numerado", "numerado", "with numbers"],
  ["subject line", "assunto (do e-mail)", "asunto", "the title of an email"],
  ["while everything's still fresh", "enquanto tudo ainda está fresco", "mientras todo está fresco", "while people still remember"],
  ["specific", "específico", "concreto", "clear and exact"],
  ["vague", "vago", "vago", "not clear"],
  ["finalise", "finalizar", "cerrar, ultimar", "complete"],
  ["bossy", "mandão", "mandón", "giving orders too much"],
  ["next steps", "próximos passos", "próximos pasos", "what will happen next"],
 ],
 gram=dict(
  pt="<b>Estrutura do e-mail de acompanhamento</b><br>• <b>Assunto</b> específico: <i>Latin America launch: decisions and action points</i><br>• <b>Abertura</b>: <i>Thank you all for a productive meeting this morning. Please find below a summary of…</i><br>• <b>Decisões</b>: <i>We agreed to… · It was decided that…</i><br>• <b>Pontos de ação</b>: nome + tarefa + prazo<br>• <b>Pendências</b> e <b>próximos passos</b>: <i>The following issues remain outstanding… · Our next meeting will be on…</i>" + HR +
     "<b>Tom</b><br>• Conciso e neutro: <i>Xabier will finalise the budget by Friday.</i> (✘ <i>Xabier must…</i>)<br>• Passiva para decisões coletivas: <i>It was agreed that…</i>" + HR +
     "<b>Encerramento</b><br>• <i>Please let me know if I have missed anything. · Do get in touch if you have any questions.</i>" + HR +
     "<b>Formato</b><br>• Listas numeradas, frases curtas, datas exatas",
  es="<b>Estructura del correo de seguimiento</b><br>• <b>Asunto</b> concreto: <i>Latin America launch: decisions and action points</i><br>• <b>Inicio</b>: <i>Thank you all for a productive meeting this morning. Please find below a summary of…</i><br>• <b>Decisiones</b>: <i>We agreed to… · It was decided that…</i><br>• <b>Tareas</b>: nombre + tarea + plazo<br>• <b>Pendientes</b> y <b>próximos pasos</b>: <i>The following issues remain outstanding… · Our next meeting will be on…</i>" + HR +
     "<b>Tono</b><br>• Conciso y neutro: <i>Xabier will finalise the budget by Friday.</i> (✘ <i>Xabier must…</i>)<br>• Pasiva para decisiones colectivas: <i>It was agreed that…</i>" + HR +
     "<b>Cierre</b><br>• <i>Please let me know if I have missed anything. · Do get in touch if you have any questions.</i>" + HR +
     "<b>Formato</b><br>• Listas numeradas, frases cortas, fechas exactas",
  en="Specific subject · thank-you · decisions · action points (who + what + when) · outstanding issues · next meeting" + HR +
     "<i>Xabier will finalise the budget by Friday</i> (✘ <i>must</i>) · <i>It was agreed that…</i>" + HR +
     "<i>Please let me know if I have missed anything</i>" + HR +
     "Numbered lists, short sentences, exact dates",
 ),
 leitura=dict(
  tit="Model email: Latin America launch — decisions and action points",
  texto="Subject: Latin America launch — decisions and action points (meeting of 12 March)\nDear all,\nThank you for a very productive meeting this morning. Please find below a summary of what we agreed, together with the action points and next steps.\nDecisions\nAfter weighing up the three options presented, we agreed to launch the app in Brazil and Mexico first, rather than in all Latin American countries at once. It was felt that this approach would allow us to learn from two different markets while keeping costs under control. Waiting a further year was ruled out, given the speed at which competitors are moving. The Argentinian version will be put on hold until we have seen the first results.\nAction points\n1. Xabier will finalise the marketing budget for both countries and circulate it by Friday 15 March.\n2. Leire will contact our two partner schools in São Paulo and Monterrey to arrange pilot testing, and report back at the next meeting.\n3. Tomás will complete the Mexican Spanish adaptation of the first twenty lessons by 29 March.\n4. Amaia will prepare a short presentation of the plan for the board.\nOutstanding issues\nWe still need to decide on pricing for the premium version, as it was felt that more market research is needed. Leire has kindly offered to look into what similar apps charge in each country.\nNext meeting\nOur next meeting will take place on Tuesday 26 March at 10:00 in the small meeting room. We will review progress on the action points above and discuss pricing.\nPlease let me know if I have missed anything or if any of the deadlines are not realistic.\nBest regards,\nTomás",
  perguntas=[
   ["What was decided about the launch?", "to launch in Brazil and Mexico first", ["to launch in Brazil and Mexico first", "to launch everywhere at once", "to wait a year"]],
   ["Why was waiting a further year ruled out?", "Competitors are moving fast.", ["Competitors are moving fast.", "It was too cheap.", "The app was not ready."]],
   ["What will Leire do?", "contact partner schools to arrange pilot testing", ["contact partner schools to arrange pilot testing", "finalise the budget", "adapt the lessons"]],
   ["What issue is still outstanding?", "pricing for the premium version", ["pricing for the premium version", "the launch countries", "the next meeting date"]],
   ["How does Tomás close the email?", "He asks to be told if anything is missing or unrealistic.", ["He asks to be told if anything is missing or unrealistic.", "He gives orders.", "He cancels the next meeting."]],
  ],
  glossario=[["circulate", "fazer circular, enviar", "hacer circular, enviar", "send to all members"], ["partner school", "escola parceira", "colegio colaborador", "a school working with you"], ["report back", "relatar, dar retorno", "informar", "give information after doing a task"], ["board", "conselho (de administração)", "consejo de administración", "the group that directs a company"], ["pricing", "precificação", "fijación de precios", "deciding prices"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um e-mail de acompanhamento C1 (250–290 palavras) depois de uma reunião (de trabalho, de uma associação, de um grupo de estudo ou de organização de um evento). Inclua assunto específico, agradecimento, decisões, pelo menos quatro pontos de ação numerados com nome e prazo, uma questão pendente e a próxima reunião.",
   es="Escribe un correo de seguimiento C1 (250–290 palabras) tras una reunión (de trabajo, de una asociación, de un grupo de estudio o de organización de un evento). Incluye asunto concreto, agradecimiento, decisiones, al menos cuatro tareas numeradas con nombre y plazo, una cuestión pendiente y la próxima reunión.",
   en="Write a C1 follow-up email (250–290 words) after a meeting (at work, in an association, a study group or for organising an event). Include a specific subject line, a thank-you, decisions, at least four numbered action points with names and deadlines, one outstanding issue and the next meeting."),
  min=250, usar=["Subject", "Thank you for", "Please find below", "we agreed to", "was ruled out", "will", "by", "Outstanding issues", "Our next meeting", "Please let me know if I have missed anything"],
  modelo="Subject: Irurtzun summer festival — decisions and action points (meeting of 4 May)\nDear all,\nThank you for coming to last night's meeting at the library, and for all your ideas. Please find below a summary of what was decided, together with the action points.\nDecisions\nAfter weighing up the pros and cons of the two possible dates, we agreed to hold the festival on Saturday 20 July, as it does not clash with the fiestas in neighbouring villages. Holding it over a whole weekend was ruled out because of the cost of security. We also agreed to combine traditional Basque music with a performance by the local school band, which should attract more families.\nAction points\n1. Patxi will contact the three bands on our list and confirm prices by Friday 10 May.\n2. Nekane will speak to the council about closing the main square and report back at the next meeting.\n3. Iratxe will design a poster in Basque, Spanish and English and circulate a draft by 17 May.\n4. Tomás will set up an online form for volunteers and share the link by 12 May.\n5. Leire will ask local shops whether they would be willing to sponsor the event.\nOutstanding issues\nWe still need to decide whether to sell food ourselves or invite food trucks. It was felt that we need more information about costs before making a decision, so this has been put on hold for now.\nNext meeting\nOur next meeting will take place on Thursday 23 May at 19:00 in the library. We will review progress on the action points and make a final decision about the food.\nPlease let me know if I have missed anything or if any of the deadlines are not realistic.\nBest wishes,\nTomás",
  dicas=dict(pt="Subject: … — decisions and action points (meeting of…) · Dear all, Thank you for… Please find below a summary of… · Decisions: After weighing up…, we agreed to… … was ruled out because… · Action points: 1. … will… by… · Outstanding issues: We still need to decide… It was felt that… · Next meeting: Our next meeting will take place on… · Please let me know if I have missed anything… Best wishes,", es="Subject: … — decisions and action points (meeting of…) · Dear all, Thank you for… Please find below a summary of… · Decisions: After weighing up…, we agreed to… … was ruled out because… · Action points: 1. … will… by… · Outstanding issues: We still need to decide… It was felt that… · Next meeting: Our next meeting will take place on… · Please let me know if I have missed anything… Best wishes,", en="Subject: … — decisions and action points (meeting of…) · Dear all, Thank you for… Please find below a summary of… · Decisions: After weighing up…, we agreed to… … was ruled out because… · Action points: 1. … will… by… · Outstanding issues: We still need to decide… It was felt that… · Next meeting: Our next meeting will take place on… · Please let me know if I have missed anything… Best wishes,"),
 ),
 ex=[
  ["Could you send a ___ email summarising what we agreed?", "follow-up", ["follow-up", "following", "follow of"]],
  ["…summarising what we ___.", "agreed", ["agreed", "agree", "agreement"]],
  ["Just the decisions, the action points and anything still ___.", "outstanding", ["outstanding", "standing out", "outside"]],
  ["Should each action point have a name and a ___?", "deadline", ["deadline", "headline", "dead end"]],
  ["If nobody ___ a task, nobody does it.", "owns", ["owns", "owes", "owners"]],
  ["Put the action points in a ___.", "list", ["list", "last", "lost"]],
  ["Clear subject line, short summary, ___ action points.", "numbered", ["numbered", "numbers of", "numerous"]],
  ["Send it today, while everything's still ___.", "fresh", ["fresh", "flesh", "fresher"]],
  ["One thing you could consider is making the subject line more ___.", "specific", ["specific", "special", "specify"]],
  ["\"Meeting\" is a bit ___.", "vague", ["vague", "vogue", "valve"]],
  ["Xabier will ___ the budget.", "finalise", ["finalise", "final", "finally"]],
  ["Less ___, same message.", "bossy", ["bossy", "busy", "bossily"]],
 ],
 ex2=[
  ["Please find ___ a summary of what we agreed.", "below", ["below", "under of", "down"]],
  ["It was ___ that more research is needed.", "felt", ["felt", "feel", "fell"]],
  ["Leire will report ___ at the next meeting.", "back", ["back", "again", "out"]],
  ["Xabier will ___ the budget by Friday.", "circulate", ["circulate", "circle", "circular"]],
  ["Please let me know if I have ___ anything.", "missed", ["missed", "miss", "missing"]],
  ["Our next meeting will take ___ on Tuesday.", "place", ["place", "part", "time"]],
  ["The Argentinian version will be put ___ hold.", "on", ["on", "in", "at"]],
  ["Amaia will present the plan to the ___.", "board", ["board", "bored", "border"]],
 ],
 falar=[
  ["Could you send a follow-up email summarising what we agreed?", "Você poderia mandar um e-mail de acompanhamento resumindo o que combinamos?", "¿Podrías enviar un correo de seguimiento resumiendo lo que hemos acordado?"],
  ["Just the decisions, the action points and anything outstanding.", "Só as decisões, os pontos de ação e o que estiver pendente.", "Solo las decisiones, las tareas y lo que quede pendiente."],
  ["People won't read a long email.", "As pessoas não vão ler um e-mail longo.", "Nadie va a leer un correo largo."],
  ["If nobody owns a task, nobody does it.", "Se ninguém é dono de uma tarefa, ninguém a faz.", "Si una tarea no tiene responsable, nadie la hace."],
  ["Put the action points in a list.", "Coloque os pontos de ação numa lista.", "Pon las tareas en una lista."],
  ["Please send it today, while everything's still fresh.", "Por favor mande hoje, enquanto tudo ainda está fresco.", "Envíalo hoy, por favor, mientras todo está fresco."],
  ["One thing you could consider is making the subject line more specific.", "Uma coisa que você poderia considerar é deixar o assunto mais específico.", "Algo que podrías plantearte es hacer el asunto más concreto."],
  ["\"Meeting\" is a bit vague, isn't it?", "\"Meeting\" é meio vago, não é?", "\"Meeting\" es un poco vago, ¿no?"],
  ["Xabier will finalise the budget by Friday.", "O Xabier vai finalizar o orçamento até sexta.", "Xabier cerrará el presupuesto el viernes."],
  ["Please let me know if I have missed anything.", "Por favor, me avisem se eu esqueci alguma coisa.", "Avisadme si se me ha pasado algo."],
 ],
 trans=[
  ["neg", "Tomás included everything they discussed.", ["Tomás didn't include everything they discussed.", "Tomás did not include everything they discussed."]],
  ["perg", "Each action point has a deadline.", ["Does each action point have a deadline?"]],
  ["sujeito", "Tomás wrote the follow-up email.", ["Tomás and Leire wrote the follow-up email."], "Tomás and Leire"],
  ["corrigir", "Please find above a summary of what we agreed. (the summary follows)", ["Please find below a summary of what we agreed."]],
  ["corrigir", "Please let me know if I have miss anything.", ["Please let me know if I have missed anything."]],
  ["corrigir", "Our next meeting will take part on Tuesday.", ["Our next meeting will take place on Tuesday."]],
  ["corrigir", "Xabier must to finish the budget.", ["Xabier will finalise the budget.", "Xabier must finish the budget."]],
  ["completar", "(…o e-mail de acompanhamento) …the follow-up ___", ["email"]],
  ["completar", "(…os pontos de ação) …the action ___", ["points"]],
  ["completar", "(…as escolas parceiras) …partner ___", ["schools"]],
 ],
))

L.append(dict(
 id=1380, tit="Unit 138 review: leadership and management", pt="Revisão da unidade 138: linguagem de reuniões, técnicas de persuasão, sinalização e descrição de tendências em apresentações, linguagem diplomática, vocabulário de liderança, feedback construtivo, expressões de conflito, tomada de decisões e o e-mail de acompanhamento", es="Repaso de la unidad 138: lenguaje de reuniones, técnicas de persuasión, señalización y descripción de tendencias en presentaciones, lenguaje diplomático, vocabulario de liderazgo, comentarios constructivos, expresiones de conflicto, toma de decisiones y el correo de seguimiento", en="Unit 138 review: meeting language, persuasion techniques, signposting and describing trends in presentations, diplomatic language, leadership vocabulary, constructive feedback, conflict expressions, decision-making and the follow-up email",
 cenas=[dict(pt="Seis meses depois", es="Seis meses después", en="Six months later"), dict(pt="A promoção", es="El ascenso", en="The promotion")],
 dlg=[
  ["Amaia", "Shall we get started? The purpose of today's meeting is to review the first six months in Latin America.", "Vamos começar? O objetivo da reunião de hoje é avaliar os primeiros seis meses na América Latina.", "¿Empezamos? El objetivo de la reunión de hoy es revisar los seis primeros meses en Latinoamérica."],
  ["Tomás", "As you can see from this chart, downloads in Brazil rose sharply in the first month and have increased steadily since then.", "Como vocês podem ver neste gráfico, os downloads no Brasil subiram fortemente no primeiro mês e têm aumentado de forma constante desde então.", "Como pueden ver en este gráfico, las descargas en Brasil subieron bruscamente el primer mes y desde entonces han aumentado de forma constante."],
  ["Xabier", "And Mexico?", "E o México?", "¿Y México?"],
  ["Tomás", "I'm afraid the results there have been slightly disappointing. Downloads levelled off after two months.", "Infelizmente, os resultados lá foram um pouco decepcionantes. Os downloads se estabilizaram depois de dois meses.", "Me temo que allí los resultados han sido algo decepcionantes. Las descargas se estancaron tras dos meses."],
  ["Leire", "If I could just come in here — the partner school in Monterrey says the lessons are a bit too long for their students.", "Se eu puder só acrescentar — a escola parceira em Monterrey diz que as lições são um pouco longas demais para os alunos deles.", "Si me permitís intervenir: el colegio colaborador de Monterrey dice que las lecciones son algo largas para sus alumnos."],
  ["Amaia", "That's useful feedback. So it boils down to adapting the content rather than changing the strategy.", "Esse é um retorno útil. Então tudo se resume a adaptar o conteúdo em vez de mudar a estratégia.", "Es un comentario útil. O sea, que todo se reduce a adaptar el contenido en lugar de cambiar la estrategia."],
  ["Tomás", "Agreed. Wouldn't it be better to test shorter lessons before expanding to Argentina?", "Concordo. Não seria melhor testar lições mais curtas antes de expandir para a Argentina?", "De acuerdo. ¿No sería mejor probar lecciones más cortas antes de ampliar a Argentina?"],
  ["Amaia", "Good point. To sum up: we'll go ahead with shorter lessons in Mexico and put Argentina on hold until September. Tomás, could you send the follow-up email?", "Bom ponto. Resumindo: vamos seguir com lições mais curtas no México e colocar a Argentina em espera até setembro. Tomás, você poderia mandar o e-mail de acompanhamento?", "Buena observación. Para resumir: seguiremos adelante con lecciones más cortas en México y dejaremos Argentina en suspenso hasta septiembre. Tomás, ¿podrías enviar el correo de seguimiento?"],
 ],
 cena2=[
  ["Amaia", "Tomás, can I have a word? I'd like you to lead the Latin America team from now on.", "Tomás, posso falar com você um minuto? Gostaria que você liderasse a equipe da América Latina a partir de agora.", "Tomás, ¿tienes un momento? Me gustaría que dirigieras el equipo de Latinoamérica a partir de ahora."],
  ["Tomás", "Really? I'm honoured. What made you decide?", "Sério? Fico honrado. O que te fez decidir?", "¿De verdad? Es un honor. ¿Qué te hizo decidirte?"],
  ["Amaia", "What impressed me most was how you handled the conflict between Xabier and Leire, and how you always give credit to the team.", "O que mais me impressionou foi como você lidou com o conflito entre o Xabier e a Leire, e como você sempre dá o crédito à equipe.", "Lo que más me impresionó fue cómo gestionaste el conflicto entre Xabier y Leire, y cómo siempre reconoces el mérito del equipo."],
  ["Tomás", "Thank you. I'll do my best to lead by example — and I promise not to micromanage!", "Obrigado. Vou fazer o meu melhor para liderar pelo exemplo — e prometo não microgerenciar!", "Gracias. Haré lo posible por predicar con el ejemplo, ¡y prometo no controlar cada detalle!"],
 ],
 voc=[
  ["review", "avaliar, revisar", "revisar", "examine again"],
  ["disappointing", "decepcionante", "decepcionante", "not as good as hoped"],
  ["level off", "estabilizar-se", "estancarse", "stop rising"],
  ["content", "conteúdo", "contenido", "the material in an app or book"],
  ["strategy", "estratégia", "estrategia", "a long-term plan"],
  ["expand to", "expandir para", "ampliar a", "grow into new areas"],
  ["can I have a word?", "posso falar com você um minuto?", "¿tienes un momento?", "can I speak to you privately?"],
  ["be honoured", "sentir-se honrado", "ser un honor", "feel proud and grateful"],
  ["handle", "lidar com", "gestionar", "deal with"],
  ["give credit", "dar o crédito", "reconocer el mérito", "say who deserves praise"],
  ["do your best", "fazer o seu melhor", "hacer lo posible", "try as hard as you can"],
  ["lead by example", "liderar pelo exemplo", "predicar con el ejemplo", "behave as you want others to"],
  ["micromanage", "microgerenciar", "controlar cada detalle", "control every small detail"],
  ["promise", "prometer", "prometer", "say you will certainly do something"],
  ["partner school", "escola parceira", "colegio colaborador", "a school working with a company"],
  ["from now on", "a partir de agora", "a partir de ahora", "starting now"],
 ],
 gram=dict(
  pt="<b>Reuniões e apresentações</b><br>• <i>Shall we get started? · If I could just come in here… · To sum up… · As you can see from this chart, downloads rose sharply… levelled off · increased steadily</i>" + HR +
     "<b>Diplomacia e persuasão</b><br>• <i>I'm afraid the results have been slightly disappointing. · Wouldn't it be better to…? · The bottom line is…</i>" + HR +
     "<b>Decisões e liderança</b><br>• <i>it boils down to · go ahead with · put on hold · weigh up · rule out</i><br>• <i>lead by example · give credit · delegate · don't micromanage</i>" + HR +
     "<b>Feedback e conflito</b><br>• <i>What impressed me most was… · One thing you could consider… · meet halfway · clear the air · agree to disagree</i>",
  es="<b>Reuniones y presentaciones</b><br>• <i>Shall we get started? · If I could just come in here… · To sum up… · As you can see from this chart, downloads rose sharply… levelled off · increased steadily</i>" + HR +
     "<b>Diplomacia y persuasión</b><br>• <i>I'm afraid the results have been slightly disappointing. · Wouldn't it be better to…? · The bottom line is…</i>" + HR +
     "<b>Decisiones y liderazgo</b><br>• <i>it boils down to · go ahead with · put on hold · weigh up · rule out</i><br>• <i>lead by example · give credit · delegate · don't micromanage</i>" + HR +
     "<b>Comentarios y conflicto</b><br>• <i>What impressed me most was… · One thing you could consider… · meet halfway · clear the air · agree to disagree</i>",
  en="<i>Shall we get started? · If I could just come in here · To sum up · rose sharply · levelled off · increased steadily</i>" + HR +
     "<i>I'm afraid… slightly disappointing · Wouldn't it be better to…? · The bottom line is</i>" + HR +
     "<i>it boils down to · go ahead with · put on hold · lead by example · give credit · don't micromanage</i>" + HR +
     "<i>What impressed me most was · One thing you could consider · meet halfway · clear the air</i>",
 ),
 leitura=dict(
  tit="Company newsletter: \"Meet our new Latin America team leader\"",
  texto="This month we are delighted to announce that Tomás Ribeiro has been appointed leader of our Latin America team. Tomás, who joined Evans Languages as a developer just over a year ago, has played a central role in the launch of our app in Brazil and Mexico.\nColleagues describe him as a calm and thoughtful leader. \"What impresses everyone is the way he listens,\" says Amaia Etxeberria, head of product. \"In meetings, he makes sure that everyone has the chance to speak, and he always gives credit to the team rather than taking it himself.\"\nTomás has also shown a talent for presenting complex data clearly. His quarterly presentation, in which he explained how downloads in Brazil rose sharply before increasing steadily, was praised by the board for its clarity. When results in Mexico were slightly disappointing, he was the first to suggest shorter lessons rather than abandoning the market.\nPerhaps his most important contribution, however, came during a difficult period last spring, when two team members did not see eye to eye on the marketing strategy. Rather than taking sides, Tomás encouraged them to put themselves in each other's shoes and helped them come to a compromise. \"He didn't impose a solution,\" one of them recalls. \"He helped us find our own.\"\nAsked about his leadership style, Tomás laughs. \"I've worked with managers who micromanaged everything, and I promised myself I'd never do that. I try to set clear goals, delegate real responsibility and lead by example. And when something goes wrong, I take the blame.\"\nHis first task in his new role will be to weigh up the options for expanding into Argentina. We wish him every success.",
  perguntas=[
   ["What role has Tomás been appointed to?", "leader of the Latin America team", ["leader of the Latin America team", "head of product", "chief financial officer"]],
   ["What impresses colleagues most about Tomás?", "the way he listens", ["the way he listens", "his strict rules", "his long emails"]],
   ["What did Tomás suggest when results in Mexico were disappointing?", "shorter lessons", ["shorter lessons", "abandoning the market", "raising prices"]],
   ["How did Tomás handle the conflict last spring?", "He helped the team members find their own compromise.", ["He helped the team members find their own compromise.", "He took sides.", "He imposed a solution."]],
   ["What will be his first task in the new role?", "weighing up options for Argentina", ["weighing up options for Argentina", "hiring new developers", "closing the Mexican office"]],
  ],
  glossario=[["appoint", "nomear", "nombrar", "officially choose for a job"], ["thoughtful", "ponderado, atencioso", "reflexivo, considerado", "careful and considerate"], ["quarterly", "trimestral", "trimestral", "every three months"], ["take sides", "tomar partido", "tomar partido", "support one side in a dispute"], ["impose", "impor", "imponer", "force someone to accept"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um texto (cerca de 150 palavras) para o boletim de uma empresa ou associação apresentando um novo líder (real ou imaginado). Use pelo menos dez estruturas da unidade: reuniões, apresentações, diplomacia, liderança, feedback, conflito e decisões.",
   es="Escribe un texto (unas 150 palabras) para el boletín de una empresa o asociación presentando a un nuevo líder (real o imaginado). Usa al menos diez estructuras de la unidad: reuniones, presentaciones, diplomacia, liderazgo, comentarios, conflicto y decisiones.",
   en="Write a text (about 150 words) for a company or association newsletter introducing a new leader (real or imagined). Use at least ten structures from the unit: meetings, presentations, diplomacy, leadership, feedback, conflict and decisions."),
  min=140, usar=["appointed", "leads by example", "gives credit", "delegate", "micromanage", "didn't see eye to eye", "come to a compromise", "weigh up", "What impresses", "the way"],
  modelo="We are pleased to announce that Iratxe Goñi has been appointed coordinator of the Irurtzun Learning Circle.\nIratxe, who has taught Basque conversation classes for three years, is known for her calm, positive style. What impresses everyone is the way she runs meetings: she listens carefully, keeps to the agenda and always gives credit to the volunteers.\nShe leads by example, arriving early to set up the room and staying late to tidy up. She is also happy to delegate real responsibility and has promised never to micromanage.\nLast year, when two volunteers didn't see eye to eye on the timetable, Iratxe helped them come to a compromise that everyone accepted.\nHer first task will be to weigh up the options for a new photography course. If anyone has ideas, she would be delighted to hear them.\nWe wish her every success!",
  dicas=dict(pt="We are pleased to announce that… has been appointed… · …, who has…, is known for… · What impresses everyone is the way she…: … gives credit to… · She leads by example, … She is also happy to delegate… and has promised never to micromanage · Last year, when… didn't see eye to eye on…, … helped them come to a compromise… · Her first task will be to weigh up… · We wish her every success!", es="We are pleased to announce that… has been appointed… · …, who has…, is known for… · What impresses everyone is the way she…: … gives credit to… · She leads by example, … She is also happy to delegate… and has promised never to micromanage · Last year, when… didn't see eye to eye on…, … helped them come to a compromise… · Her first task will be to weigh up… · We wish her every success!", en="We are pleased to announce that… has been appointed… · …, who has…, is known for… · What impresses everyone is the way she…: … gives credit to… · She leads by example, … She is also happy to delegate… and has promised never to micromanage · Last year, when… didn't see eye to eye on…, … helped them come to a compromise… · Her first task will be to weigh up… · We wish her every success!"),
 ),
 ex=[
  ["The purpose of today's meeting is to ___ the first six months.", "review", ["review", "revue", "revise of"]],
  ["Downloads in Brazil ___ sharply in the first month.", "rose", ["rose", "raised", "risen"]],
  ["…and have increased ___ since then.", "steadily", ["steadily", "steady", "steadiness"]],
  ["I'm afraid the results have been ___ disappointing.", "slightly", ["slightly", "slight", "slighter"]],
  ["Downloads levelled ___ after two months.", "off", ["off", "out", "up"]],
  ["Leire said, \"If I could just come ___ here — the lessons are too long.\"", "in", ["in", "on", "up"]],
  ["So it boils ___ to adapting the content.", "down", ["down", "up", "out"]],
  ["___ it be better to test shorter lessons?", "Wouldn't", ["Wouldn't", "Won't", "Didn't"]],
  ["We'll go ahead ___ shorter lessons in Mexico.", "with", ["with", "to", "for"]],
  ["…and put Argentina on ___ until September.", "hold", ["hold", "wait", "stop"]],
  ["Tomás, can I have a ___?", "word", ["word", "world", "talk of"]],
  ["What impressed me most was how you ___ the conflict.", "handled", ["handled", "handed", "handle"]],
 ],
 ex2=[
  ["You always give ___ to the team.", "credit", ["credit", "blame", "trust"]],
  ["I'll do my ___ to lead by example.", "best", ["best", "better", "good"]],
  ["I promise not to ___!", "micromanage", ["micromanage", "manage of", "macromanage"]],
  ["Tomás has been ___ leader of the Latin America team.", "appointed", ["appointed", "pointed", "disappointed"]],
  ["Rather than taking ___, Tomás encouraged them to talk.", "sides", ["sides", "side of", "parts"]],
  ["The board praised his ___ presentation.", "quarterly", ["quarterly", "quarter", "quarters of"]],
  ["Tomás, could you send the follow-up ___?", "email", ["email", "mail of", "e-message"]],
  ["The partner school in Monterrey gave useful ___.", "feedback", ["feedback", "feedbacks", "feed"]],
 ],
 falar=[
  ["The purpose of today's meeting is to review the first six months.", "O objetivo da reunião de hoje é avaliar os primeiros seis meses.", "El objetivo de la reunión de hoy es revisar los seis primeros meses."],
  ["Downloads in Brazil rose sharply and have increased steadily since then.", "Os downloads no Brasil subiram fortemente e têm aumentado de forma constante desde então.", "Las descargas en Brasil subieron bruscamente y desde entonces han aumentado de forma constante."],
  ["I'm afraid the results have been slightly disappointing.", "Infelizmente, os resultados foram um pouco decepcionantes.", "Me temo que los resultados han sido algo decepcionantes."],
  ["It boils down to adapting the content.", "Tudo se resume a adaptar o conteúdo.", "Todo se reduce a adaptar el contenido."],
  ["Wouldn't it be better to test shorter lessons first?", "Não seria melhor testar lições mais curtas primeiro?", "¿No sería mejor probar primero lecciones más cortas?"],
  ["We'll go ahead with shorter lessons and put Argentina on hold.", "Vamos seguir com lições mais curtas e colocar a Argentina em espera.", "Seguiremos adelante con lecciones más cortas y dejaremos Argentina en suspenso."],
  ["Can I have a word?", "Posso falar com você um minuto?", "¿Tienes un momento?"],
  ["I'd like you to lead the team from now on.", "Gostaria que você liderasse a equipe a partir de agora.", "Me gustaría que dirigieras el equipo a partir de ahora."],
  ["What impressed me most was how you handled the conflict.", "O que mais me impressionou foi como você lidou com o conflito.", "Lo que más me impresionó fue cómo gestionaste el conflicto."],
  ["I'll do my best to lead by example.", "Vou fazer o meu melhor para liderar pelo exemplo.", "Haré lo posible por predicar con el ejemplo."],
 ],
 trans=[
  ["neg", "The results in Mexico were excellent.", ["The results in Mexico weren't excellent.", "The results in Mexico were not excellent."]],
  ["perg", "Tomás will lead the Latin America team.", ["Will Tomás lead the Latin America team?"]],
  ["sujeito", "Amaia praised Tomás.", ["Amaia and the board praised Tomás."], "Amaia and the board"],
  ["corrigir", "Downloads raised sharply in the first month.", ["Downloads rose sharply in the first month."]],
  ["corrigir", "The results have been slight disappointing.", ["The results have been slightly disappointing."]],
  ["corrigir", "We'll go ahead to shorter lessons.", ["We'll go ahead with shorter lessons."]],
  ["corrigir", "I'll do my better to lead by example.", ["I'll do my best to lead by example."]],
  ["completar", "(…a escola parceira) …the partner ___", ["school"]],
  ["completar", "(…a equipe da América Latina) …the Latin America ___", ["team"]],
  ["completar", "(…os primeiros seis meses) …the first six ___", ["months"]],
 ],
))

ES = {
 "…a fase de planejamento": "…la fase de planificación",
 "…o plano do projeto": "…el plan del proyecto",
 "…a segunda metade": "…la segunda mitad",
 "…o plano de marketing": "…el plan de marketing",
 "…as redes sociais": "…las redes sociales",
 "…a equipe inteira": "…todo el equipo",
 "…a versão argentina": "…la versión argentina",
 "…um risco calculado": "…un riesgo calculado",
 "…os primeiros resultados": "…los primeros resultados",
 "…o e-mail de acompanhamento": "…el correo de seguimiento",
 "…os pontos de ação": "…las tareas",
 "…as escolas parceiras": "…los colegios colaboradores",
 "…a escola parceira": "…el colegio colaborador",
 "…a equipe da América Latina": "…el equipo de Latinoamérica",
 "…os primeiros seis meses": "…los seis primeros meses",
}

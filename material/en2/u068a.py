# Evans Languages — inglês v2 · B1 · Unidade 68 "Viagem: perguntas indiretas e question tags" · lições 671–675
L = []
HR = '<hr class="gram-sep">'

L.append(dict(
 id=671, tit="Could you tell me where the museum is?", pt="Perguntas indiretas com wh-: Could you tell me where… is?", es="Preguntas indirectas con wh-: Could you tell me where… is?", en="Indirect wh- questions: Could you tell me where… is?",
 cenas=[dict(pt="No centro de informações turísticas", es="En la oficina de turismo", en="At the tourist information centre"), dict(pt="Na rua", es="En la calle", en="In the street")],
 dlg=[
  ["Clerk", "Good morning. How can I help?", "Bom dia. Como posso ajudar?", "Buenos días. ¿En qué puedo ayudarle?"],
  ["Hugo", "Hi. Could you tell me where the Science Museum is?", "Oi. Você poderia me dizer onde fica o Museu de Ciências?", "Hola. ¿Podría decirme dónde está el Museo de la Ciencia?"],
  ["Clerk", "Of course. It's about ten minutes' walk from here, next to the river.", "Claro. Fica a uns dez minutos a pé daqui, ao lado do rio.", "Claro. Está a unos diez minutos a pie de aquí, junto al río."],
  ["Hugo", "Great. And do you know what time it opens?", "Ótimo. E você sabe que horas abre?", "Genial. ¿Y sabe a qué hora abre?"],
  ["Clerk", "At ten. But it's closed on Mondays.", "Às dez. Mas fecha às segundas.", "A las diez. Pero los lunes cierra."],
  ["Hugo", "Can you tell me how much the tickets cost?", "Pode me dizer quanto custam os ingressos?", "¿Me puede decir cuánto cuestan las entradas?"],
  ["Clerk", "It's free, but the special exhibition is twelve pounds.", "É grátis, mas a exposição especial custa doze libras.", "Es gratis, pero la exposición especial cuesta doce libras."],
  ["Hugo", "Perfect. I'd also like to know where I can buy a travel card.", "Perfeito. Também queria saber onde posso comprar um cartão de transporte.", "Perfecto. También quería saber dónde puedo comprar una tarjeta de transporte."],
 ],
 cena2=[
  ["Hugo", "Excuse me, could you tell me which bus goes to the station?", "Com licença, você poderia me dizer qual ônibus vai para a estação?", "Perdone, ¿podría decirme qué autobús va a la estación?"],
  ["Woman", "The number 24. The stop is over there.", "O 24. O ponto é ali.", "El 24. La parada está allí."],
  ["Hugo", "Do you know how often it comes?", "Você sabe de quanto em quanto tempo ele passa?", "¿Sabe cada cuánto pasa?"],
  ["Woman", "Every ten minutes, I think. Have a good trip!", "A cada dez minutos, acho. Boa viagem!", "Cada diez minutos, creo. ¡Buen viaje!"],
 ],
 voc=[
  ["tourist information centre", "centro de informações turísticas", "oficina de turismo", "an office that helps visitors"],
  ["How can I help?", "Como posso ajudar?", "¿En qué puedo ayudarle?", "what staff say to customers"],
  ["Could you tell me…?", "Você poderia me dizer…?", "¿Podría decirme…?", "a polite way to ask"],
  ["ten minutes' walk", "dez minutos a pé", "diez minutos a pie", "the distance you walk in ten minutes"],
  ["next to the river", "ao lado do rio", "junto al río", "beside the river"],
  ["Do you know…?", "Você sabe…?", "¿Sabe…?", "a polite way to ask"],
  ["closed on Mondays", "fechado às segundas", "cerrado los lunes", "not open every Monday"],
  ["ticket", "ingresso, bilhete", "entrada, billete", "a paper that lets you enter or travel"],
  ["exhibition", "exposição", "exposición", "a show of art or objects"],
  ["pound (£)", "libra", "libra", "British money"],
  ["I'd like to know…", "Queria saber…", "Quería saber…", "a polite way to ask"],
  ["travel card", "cartão de transporte", "tarjeta de transporte", "a ticket for buses and trains"],
  ["which bus", "qual ônibus", "qué autobús", "what bus (from a few)"],
  ["stop", "ponto, parada", "parada", "where a bus stops"],
  ["how often", "de quanto em quanto tempo", "cada cuánto", "how many times in a period"],
  ["Have a good trip!", "Boa viagem!", "¡Buen viaje!", "a wish for someone travelling"],
 ],
 gram=dict(
  pt="<b>Pergunta direta × indireta</b><br>• Direta: <i>Where <b>is</b> the museum?</i><br>• Indireta: <i>Could you tell me where the museum <b>is</b>?</i><br>• Na indireta, a ordem é de <b>frase afirmativa</b>: sujeito + verbo." + HR +
     "<b>Sem do / does / did</b> na indireta<br>• <i>What time <b>does it open</b>?</i> → <i>Do you know what time <b>it opens</b>?</i><br>• <i>How much <b>do the tickets cost</b>?</i> → <i>Can you tell me how much <b>the tickets cost</b>?</i><br>• ✘ <i>Do you know what time does it open?</i>" + HR +
     "<b>Começos úteis</b><br>• <i>Could you tell me…? · Can you tell me…? · Do you know…?</i> (terminam com <b>?</b>)<br>• <i>I'd like to know… · I was wondering…</i> (terminam com <b>.</b>)" + HR +
     "<b>Quando a wh- é o sujeito</b>, a ordem não muda<br>• <i>Which bus goes to the station?</i> → <i>Could you tell me <b>which bus goes</b> to the station?</i><br>• Por que usar? Indiretas soam <b>mais educadas</b> — ideais com desconhecidos.",
  es="<b>Pregunta directa × indirecta</b><br>• Directa: <i>Where <b>is</b> the museum?</i><br>• Indirecta: <i>Could you tell me where the museum <b>is</b>?</i><br>• En la indirecta, el orden es de <b>frase afirmativa</b>: sujeto + verbo." + HR +
     "<b>Sin do / does / did</b> en la indirecta<br>• <i>What time <b>does it open</b>?</i> → <i>Do you know what time <b>it opens</b>?</i><br>• <i>How much <b>do the tickets cost</b>?</i> → <i>Can you tell me how much <b>the tickets cost</b>?</i><br>• ✘ <i>Do you know what time does it open?</i>" + HR +
     "<b>Comienzos útiles</b><br>• <i>Could you tell me…? · Can you tell me…? · Do you know…?</i> (terminan con <b>?</b>)<br>• <i>I'd like to know… · I was wondering…</i> (terminan con <b>.</b>)" + HR +
     "<b>Cuando la wh- es el sujeto</b>, el orden no cambia<br>• <i>Which bus goes to the station?</i> → <i>Could you tell me <b>which bus goes</b> to the station?</i><br>• ¿Por qué usarlas? Las indirectas suenan <b>más educadas</b>, ideales con desconocidos.",
  en="Direct: <i>Where is the museum?</i> → Indirect: <i>Could you tell me where the museum is?</i> (subject + verb)" + HR +
     "No <i>do/does/did</i>: <i>Do you know what time it opens?</i>" + HR +
     "<i>Could you tell me…? Do you know…?</i> (?) · <i>I'd like to know…</i> (.)" + HR +
     "Subject questions keep the order: <i>which bus goes…</i>",
 ),
 leitura=dict(
  tit="How to ask for help abroad",
  texto="When you're travelling in a foreign country, you'll often need to ask strangers for information. But how you ask can make a big difference to the answer you get.\nIn English-speaking countries, especially the UK, direct questions can sometimes sound rude. If you stop someone in the street and say \"Where is the station?\", they will probably help you — but they might think you're a little impolite. It's much better to start with \"Excuse me\" and use an indirect question: \"Excuse me, could you tell me where the station is?\"\nIndirect questions are longer, but they show respect. They're especially useful when you're talking to people you don't know, like hotel staff, shop assistants or police officers. Phrases like \"Do you know if…\", \"Could you tell me…\" and \"I was wondering…\" are used all the time by native speakers.\nThe most common mistake learners make is the word order. Many people say \"Can you tell me where is the bank?\" instead of \"Can you tell me where the bank is?\" Remember: after the opening phrase, the rest of the sentence is like a normal statement.\nFinally, don't forget to thank people, even if they couldn't help you. A simple \"Thanks anyway!\" is polite and friendly. And if you didn't understand the answer, it's fine to say: \"Sorry, could you say that again, please?\"",
  perguntas=[
   ["How can direct questions sound in the UK?", "a little rude", ["a little rude", "very friendly", "too formal"]],
   ["How should you start a question to a stranger?", "with \"Excuse me\"", ["with \"Excuse me\"", "with \"Hello, friend\"", "with \"Listen\""]],
   ["Why are indirect questions useful?", "They show respect.", ["They show respect.", "They're shorter.", "They're easier."]],
   ["What is the most common mistake?", "the word order", ["the word order", "the pronunciation", "using \"please\""]],
   ["What can you say if someone couldn't help you?", "Thanks anyway!", ["Thanks anyway!", "Never mind you!", "Goodbye forever!"]],
  ],
  glossario=[["stranger", "desconhecido", "desconocido", "a person you don't know"], ["rude", "mal-educado", "maleducado", "not polite"], ["impolite", "indelicado", "descortés", "not polite"], ["respect", "respeito", "respeto", "good manners towards others"], ["statement", "afirmação", "afirmación", "a sentence that is not a question"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Você chegou a uma cidade nova. Escreva seis perguntas indiretas que faria no centro de informações turísticas e uma frase de abertura e uma de agradecimento (cerca de 90 palavras). Use Could you tell me…?, Do you know…?, Can you tell me…? e I'd like to know…",
   es="Acabas de llegar a una ciudad nueva. Escribe seis preguntas indirectas que harías en la oficina de turismo, con una frase de saludo y otra de agradecimiento (unas 90 palabras). Usa Could you tell me…?, Do you know…?, Can you tell me…? e I'd like to know…",
   en="You've just arrived in a new city. Write six indirect questions you would ask at the tourist information centre, with an opening and a thank-you sentence (about 90 words). Use Could you tell me…?, Do you know…?, Can you tell me…? and I'd like to know…"),
  min=80, usar=["Could you tell me", "Do you know", "Can you tell me", "I'd like to know"],
  modelo="Good morning! I've just arrived in Edinburgh, and I have a few questions. First, could you tell me where the castle is? Do you know what time it closes today? I'd also like to know how much a student ticket costs. My friend recommended a traditional restaurant, but I've forgotten the name. Can you tell me which restaurants serve Scottish food near here? Do you know if there's a free walking tour this afternoon? And finally, I'd like to know where I can buy a SIM card for my phone. Thank you so much for your help!",
  dicas=dict(pt="Good morning! I've just arrived in…, and I have a few questions · First, could you tell me where… is? · Do you know what time…? · I'd also like to know how much… · Can you tell me which…? · Do you know if…? · Thank you so much for your help!", es="Good morning! I've just arrived in…, and I have a few questions · First, could you tell me where… is? · Do you know what time…? · I'd also like to know how much… · Can you tell me which…? · Do you know if…? · Thank you so much for your help!", en="Good morning! I've just arrived in…, and I have a few questions · First, could you tell me where… is? · Do you know what time…? · I'd also like to know how much… · Can you tell me which…? · Do you know if…? · Thank you so much for your help!"),
 ),
 ex=[
  ["Good morning. How can I ___?", "help", ["help", "helping", "helped"]],
  ["Could you tell me where the Science Museum ___?", "is", ["is", "it is", "does"]],
  ["It's about ten minutes' ___ from here.", "walk", ["walk", "walking", "walked"]],
  ["Do you know what time it ___?", "opens", ["opens", "does open", "open"]],
  ["But it's closed ___ Mondays.", "on", ["on", "in", "at"]],
  ["Can you tell me how much the tickets ___?", "cost", ["cost", "do cost", "costs they"]],
  ["The special ___ is twelve pounds.", "exhibition", ["exhibition", "exhibit of", "exhibiting"]],
  ["I'd also like to know where I ___ buy a travel card.", "can", ["can", "can I", "do"]],
  ["Could you tell me which bus ___ to the station?", "goes", ["goes", "does go", "go"]],
  ["The ___ is over there.", "stop", ["stop", "stops of", "stopping"]],
  ["Do you know how ___ it comes?", "often", ["often", "many", "long of"]],
  ["Have a good ___!", "trip", ["trip", "travel", "tour of"]],
 ],
 ex2=[
  ["Can you tell me where the toilets ___?", "are", ["are", "are they", "do"]],
  ["Do you know when the train ___?", "leaves", ["leaves", "does leave", "leave"]],
  ["Could you tell me what this word ___?", "means", ["means", "does mean", "mean"]],
  ["I'd like to know how long the tour ___.", "takes", ["takes", "does take", "take"]],
  ["Do you know where she ___ yesterday?", "went", ["went", "did go", "goes to"]],
  ["Could you tell me who ___ this painting?", "painted", ["painted", "did paint", "paints of"]],
  ["Can you tell me ___ far it is to the beach?", "how", ["how", "what", "which"]],
  ["Do you know ___ the shops close on Sundays?", "when", ["when", "which", "who"]],
 ],
 falar=[
  ["Could you tell me where the Science Museum is?", "Você poderia me dizer onde fica o Museu de Ciências?", "¿Podría decirme dónde está el Museo de la Ciencia?"],
  ["It's about ten minutes' walk from here, next to the river.", "Fica a uns dez minutos a pé daqui, ao lado do rio.", "Está a unos diez minutos a pie de aquí, junto al río."],
  ["Do you know what time it opens?", "Você sabe que horas abre?", "¿Sabe a qué hora abre?"],
  ["At ten. But it's closed on Mondays.", "Às dez. Mas fecha às segundas.", "A las diez. Pero los lunes cierra."],
  ["Can you tell me how much the tickets cost?", "Pode me dizer quanto custam os ingressos?", "¿Me puede decir cuánto cuestan las entradas?"],
  ["It's free, but the special exhibition is twelve pounds.", "É grátis, mas a exposição especial custa doze libras.", "Es gratis, pero la exposición especial cuesta doce libras."],
  ["I'd also like to know where I can buy a travel card.", "Também queria saber onde posso comprar um cartão de transporte.", "También quería saber dónde puedo comprar una tarjeta de transporte."],
  ["Could you tell me which bus goes to the station?", "Você poderia me dizer qual ônibus vai para a estação?", "¿Podría decirme qué autobús va a la estación?"],
  ["Do you know how often it comes?", "Você sabe de quanto em quanto tempo ele passa?", "¿Sabe cada cuánto pasa?"],
  ["Every ten minutes, I think. Have a good trip!", "A cada dez minutos, acho. Boa viagem!", "Cada diez minutos, creo. ¡Buen viaje!"],
 ],
 trans=[
  ["neg", "The castle opens on Mondays.", ["The castle doesn't open on Mondays.", "The castle does not open on Mondays."]],
  ["perg", "The tickets cost twelve pounds.", ["Do the tickets cost twelve pounds?"]],
  ["sujeito", "I'd like to know where I can buy a travel card.", ["We'd like to know where we can buy a travel card.", "We would like to know where we can buy a travel card."], "We"],
  ["corrigir", "Could you tell me where is the museum?", ["Could you tell me where the museum is?"]],
  ["corrigir", "Do you know what time does it open?", ["Do you know what time it opens?"]],
  ["corrigir", "Can you tell me how much do the tickets cost?", ["Can you tell me how much the tickets cost?"]],
  ["corrigir", "I'd like to know where can I buy a ticket.", ["I'd like to know where I can buy a ticket."]],
  ["completar", "(Você poderia me dizer onde fica…?) Could you tell me where the station ___?", ["is"]],
  ["completar", "(Você sabe que horas abre?) Do you know what time it ___?", ["opens"]],
  ["completar", "(Queria saber…) I'd like ___ where I can buy it.", ["to know"]],
 ],
))

L.append(dict(
 id=672, tit="Do you know if there's a pharmacy near here?", pt="Perguntas indiretas sim/não: if / whether", es="Preguntas indirectas de sí/no: if / whether", en="Indirect yes/no questions: if / whether",
 cenas=[dict(pt="Na recepção do hotel", es="En la recepción del hotel", en="At the hotel reception"), dict(pt="No restaurante", es="En el restaurante", en="At the restaurant")],
 dlg=[
  ["Nina", "Excuse me, do you know if there's a pharmacy near here?", "Com licença, você sabe se tem uma farmácia aqui perto?", "Perdone, ¿sabe si hay una farmacia cerca?"],
  ["Receptionist", "Yes, there's one on the corner, opposite the bank.", "Sim, tem uma na esquina, em frente ao banco.", "Sí, hay una en la esquina, enfrente del banco."],
  ["Nina", "Thanks. Could you tell me if it's open on Sundays?", "Obrigada. Você poderia me dizer se ela abre aos domingos?", "Gracias. ¿Podría decirme si abre los domingos?"],
  ["Receptionist", "I'm not sure whether it opens on Sundays. I'll check for you.", "Não tenho certeza se ela abre aos domingos. Vou verificar para você.", "No estoy seguro de si abre los domingos. Se lo compruebo."],
  ["Nina", "That's very kind. I'd also like to know whether breakfast is included.", "Muito gentil. Também queria saber se o café da manhã está incluído.", "Muy amable. También quería saber si el desayuno está incluido."],
  ["Receptionist", "Yes, it is. It's served from seven to ten.", "Sim, está. É servido das sete às dez.", "Sí, lo está. Se sirve de siete a diez."],
  ["Nina", "And can you tell me if I can leave my suitcase here after I check out?", "E pode me dizer se posso deixar a mala aqui depois do check-out?", "¿Y me puede decir si puedo dejar la maleta aquí después de dejar la habitación?"],
  ["Receptionist", "Of course. We'll keep it for you until the evening.", "Claro. Guardamos para você até a noite.", "Por supuesto. Se la guardamos hasta la noche."],
 ],
 cena2=[
  ["Nina", "Do you know whether this dish contains nuts?", "Você sabe se esse prato tem nozes?", "¿Sabe si este plato lleva frutos secos?"],
  ["Waiter", "I'm not sure. I'll ask the chef.", "Não tenho certeza. Vou perguntar ao chef.", "No estoy seguro. Se lo pregunto al chef."],
  ["Nina", "Thanks. And could you tell me if you take cards?", "Obrigada. E você poderia me dizer se vocês aceitam cartão?", "Gracias. ¿Y podría decirme si aceptan tarjeta?"],
  ["Waiter", "Yes, we do — but not American Express, I'm afraid.", "Sim, aceitamos — mas não American Express, infelizmente.", "Sí — pero me temo que American Express no."],
 ],
 voc=[
  ["pharmacy", "farmácia", "farmacia", "a shop that sells medicine"],
  ["Do you know if…?", "Você sabe se…?", "¿Sabe si…?", "a polite yes/no question"],
  ["on the corner", "na esquina", "en la esquina", "where two streets meet"],
  ["opposite", "em frente a", "enfrente de", "on the other side from"],
  ["whether", "se", "si", "if (a little more formal)"],
  ["check", "verificar", "comprobar", "find out if something is true"],
  ["That's very kind.", "Muito gentil.", "Muy amable.", "thank you for helping"],
  ["included", "incluído", "incluido", "part of the price"],
  ["served", "servido", "servido", "given to customers"],
  ["suitcase", "mala", "maleta", "a bag for travelling"],
  ["check out", "fazer o check-out", "dejar la habitación", "leave a hotel and pay"],
  ["keep", "guardar", "guardar", "look after something"],
  ["dish", "prato", "plato", "food prepared in a particular way"],
  ["contain", "conter, ter", "llevar, contener", "have inside"],
  ["nuts", "nozes, castanhas", "frutos secos", "hard fruits like almonds"],
  ["I'm afraid", "infelizmente", "me temo que", "used to give bad news politely"],
 ],
 gram=dict(
  pt="<b>Perguntas sim/não indiretas: if / whether</b><br>• Direta: <i><b>Is there</b> a pharmacy near here?</i><br>• Indireta: <i>Do you know <b>if there is</b> a pharmacy near here?</i><br>• <i>Is breakfast included?</i> → <i>I'd like to know <b>whether breakfast is</b> included.</i>" + HR +
     "<b>Sem do / does / did</b><br>• <i><b>Do you take</b> cards?</i> → <i>Could you tell me <b>if you take</b> cards?</i><br>• <i><b>Does it open</b> on Sundays?</i> → <i>I'm not sure <b>whether it opens</b> on Sundays.</i>" + HR +
     "<b>if × whether</b><br>• Quase sempre iguais. <i>whether</i> é um pouco mais formal.<br>• Só <b>whether</b>: <i>whether <b>or not</b></i> e depois de preposição — <i>It depends <b>on whether</b> it rains.</i>" + HR +
     "<b>Cuidado!</b><br>• ✘ <i>Do you know is there a pharmacy?</i> → ✔ <i>Do you know <b>if</b> there is…?</i><br>• Não esqueça o <b>if</b>: em português <i>se</i> também é obrigatório.",
  es="<b>Preguntas indirectas de sí/no: if / whether</b><br>• Directa: <i><b>Is there</b> a pharmacy near here?</i><br>• Indirecta: <i>Do you know <b>if there is</b> a pharmacy near here?</i><br>• <i>Is breakfast included?</i> → <i>I'd like to know <b>whether breakfast is</b> included.</i>" + HR +
     "<b>Sin do / does / did</b><br>• <i><b>Do you take</b> cards?</i> → <i>Could you tell me <b>if you take</b> cards?</i><br>• <i><b>Does it open</b> on Sundays?</i> → <i>I'm not sure <b>whether it opens</b> on Sundays.</i>" + HR +
     "<b>if × whether</b><br>• Casi siempre iguales. <i>whether</i> es un poco más formal.<br>• Solo <b>whether</b>: <i>whether <b>or not</b></i> y después de preposición — <i>It depends <b>on whether</b> it rains.</i>" + HR +
     "<b>¡Ojo!</b><br>• ✘ <i>Do you know is there a pharmacy?</i> → ✔ <i>Do you know <b>if</b> there is…?</i><br>• No olvides el <b>if</b>: en español <i>si</i> también es obligatorio.",
  en="<i>Is there a pharmacy?</i> → <i>Do you know if there is a pharmacy?</i>" + HR +
     "No <i>do/does/did</i>: <i>Could you tell me if you take cards?</i>" + HR +
     "<i>if</i> = <i>whether</i> (more formal) · only <i>whether</i>: <i>whether or not</i>, after prepositions" + HR +
     "✘ <i>Do you know is there…?</i>",
 ),
 leitura=dict(
  tit="Ask the concierge",
  texto="In many big hotels, there's a person whose job is to answer guests' questions: the concierge. At the famous Savoy Hotel in London, head concierge Dimitri has been helping guests for over twenty years. We asked him about the strangest questions he has heard.\n\"Most questions are simple,\" he says. \"Guests want to know if the museums are open, whether they need to book a restaurant or how long it takes to get to the airport. But sometimes I get very unusual requests.\"\nOnce, a guest asked him whether it was possible to get a live elephant for a birthday party. \"I had to tell him I wasn't sure if London Zoo would agree,\" Dimitri laughs. Another guest wanted to know if Dimitri could find a specific type of chocolate that was only sold in one small shop in Belgium. \"I called the shop, and they sent it by train the same day.\"\nThe most common question? \"People always ask me if it's going to rain. In London! The answer is usually yes.\"\nDimitri says the secret of his job is never saying \"no\" immediately. \"When a guest asks if something is possible, I say: 'Let me see what I can do.' Then I make some phone calls. You'd be surprised how often the answer ends up being yes.\"\nHis advice for travellers? \"Don't be shy. If you don't know whether something is possible, just ask. The worst answer is no.\"",
  perguntas=[
   ["What is a concierge's job?", "to answer guests' questions", ["to answer guests' questions", "to clean the rooms", "to cook breakfast"]],
   ["What unusual thing did one guest want?", "a live elephant", ["a live elephant", "a private plane", "a famous singer"]],
   ["How did the Belgian chocolate arrive?", "by train the same day", ["by train the same day", "by plane a week later", "by post"]],
   ["What is the most common question?", "if it's going to rain", ["if it's going to rain", "where the toilets are", "how much the room costs"]],
   ["What does Dimitri say instead of \"no\"?", "Let me see what I can do.", ["Let me see what I can do.", "I'm afraid not.", "Ask someone else."]],
  ],
  glossario=[["concierge", "concierge", "conserje", "a hotel employee who helps guests"], ["guest", "hóspede", "huésped", "a person staying at a hotel"], ["request", "pedido", "petición", "something you ask for"], ["specific", "específico", "específico", "particular, exact"], ["shy", "tímido", "tímido", "nervous about talking to people"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva uma mensagem curta para a recepção de um hotel antes da sua chegada (cerca de 90 palavras). Faça pelo menos cinco perguntas indiretas de sim/não com if e whether.",
   es="Escribe un mensaje corto a la recepción de un hotel antes de tu llegada (unas 90 palabras). Haz al menos cinco preguntas indirectas de sí/no con if y whether.",
   en="Write a short message to a hotel reception before your arrival (about 90 words). Ask at least five indirect yes/no questions with if and whether."),
  min=80, usar=["if", "whether", "Could you tell me", "like to know", "Do you know"],
  modelo="Dear Sir or Madam,\nI have a reservation at your hotel from 3 to 7 May, and I have a few questions. Could you tell me if the room has a desk? I need to work in the evenings. I'd also like to know whether there is a gym in the hotel. My train arrives at eight in the morning, so I wonder if I can leave my luggage at reception before check-in. Do you know whether the airport bus stops near the hotel? Finally, could you tell me if parking is available for bikes?\nThank you in advance.\nBest regards,\nTiago Lima",
  dicas=dict(pt="Dear Sir or Madam, · I have a reservation… from… to… · Could you tell me if the room has…? · I'd also like to know whether there is… · …so I wonder if I can… · Do you know whether…? · Finally, could you tell me if…? · Thank you in advance.", es="Dear Sir or Madam, · I have a reservation… from… to… · Could you tell me if the room has…? · I'd also like to know whether there is… · …so I wonder if I can… · Do you know whether…? · Finally, could you tell me if…? · Thank you in advance.", en="Dear Sir or Madam, · I have a reservation… from… to… · Could you tell me if the room has…? · I'd also like to know whether there is… · …so I wonder if I can… · Do you know whether…? · Finally, could you tell me if…? · Thank you in advance."),
 ),
 ex=[
  ["Do you know ___ there's a pharmacy near here?", "if", ["if", "that", "what"]],
  ["There's one on the corner, ___ the bank.", "opposite", ["opposite", "in front", "across of"]],
  ["Could you tell me if it's ___ on Sundays?", "open", ["open", "opened", "opening"]],
  ["I'm not sure whether it ___ on Sundays.", "opens", ["opens", "does open", "open"]],
  ["I'll ___ for you.", "check", ["check", "checking", "checked"]],
  ["That's very ___.", "kind", ["kind", "kindly", "kindness"]],
  ["I'd also like to know whether breakfast is ___.", "included", ["included", "including", "include"]],
  ["Can you tell me if I can leave my ___ here?", "suitcase", ["suitcase", "suit", "case of"]],
  ["We'll ___ it for you until the evening.", "keep", ["keep", "kept", "keeping"]],
  ["Do you know whether this dish ___ nuts?", "contains", ["contains", "does contain", "contain"]],
  ["Could you tell me if you ___ cards?", "take", ["take", "do take", "takes"]],
  ["Not American Express, I'm ___.", "afraid", ["afraid", "fear", "scared of"]],
 ],
 ex2=[
  ["Do you know if the train ___ late?", "is", ["is", "is it", "does"]],
  ["Could you tell me ___ the hotel has Wi-Fi?", "whether", ["whether", "that", "what"]],
  ["I wonder if they ___ English.", "speak", ["speak", "do speak", "speaks"]],
  ["Can you tell me if the tour ___ lunch?", "includes", ["includes", "does include", "include"]],
  ["I'm not sure if she ___ the message yesterday.", "got", ["got", "did get", "gets"]],
  ["It depends on ___ the weather is good.", "whether", ["whether", "if", "that"]],
  ["Do you know if there ___ any seats left?", "are", ["are", "are there", "is there"]],
  ["Ask him whether ___ not he's coming.", "or", ["or", "if", "and"]],
 ],
 falar=[
  ["Excuse me, do you know if there's a pharmacy near here?", "Com licença, você sabe se tem uma farmácia aqui perto?", "Perdone, ¿sabe si hay una farmacia cerca?"],
  ["Yes, there's one on the corner, opposite the bank.", "Sim, tem uma na esquina, em frente ao banco.", "Sí, hay una en la esquina, enfrente del banco."],
  ["Could you tell me if it's open on Sundays?", "Você poderia me dizer se ela abre aos domingos?", "¿Podría decirme si abre los domingos?"],
  ["I'm not sure whether it opens on Sundays. I'll check for you.", "Não tenho certeza se ela abre aos domingos. Vou verificar para você.", "No estoy seguro de si abre los domingos. Se lo compruebo."],
  ["I'd also like to know whether breakfast is included.", "Também queria saber se o café da manhã está incluído.", "También quería saber si el desayuno está incluido."],
  ["Can you tell me if I can leave my suitcase here after I check out?", "Pode me dizer se posso deixar a mala aqui depois do check-out?", "¿Me puede decir si puedo dejar la maleta aquí después de dejar la habitación?"],
  ["Of course. We'll keep it for you until the evening.", "Claro. Guardamos para você até a noite.", "Por supuesto. Se la guardamos hasta la noche."],
  ["Do you know whether this dish contains nuts?", "Você sabe se esse prato tem nozes?", "¿Sabe si este plato lleva frutos secos?"],
  ["Could you tell me if you take cards?", "Você poderia me dizer se vocês aceitam cartão?", "¿Podría decirme si aceptan tarjeta?"],
  ["Yes, we do — but not American Express, I'm afraid.", "Sim, aceitamos — mas não American Express, infelizmente.", "Sí, pero me temo que American Express no."],
 ],
 trans=[
  ["neg", "Breakfast is included.", ["Breakfast isn't included.", "Breakfast is not included."]],
  ["perg", "There's a pharmacy near here.", ["Is there a pharmacy near here?"]],
  ["sujeito", "I'd like to know whether breakfast is included.", ["She'd like to know whether breakfast is included.", "She would like to know whether breakfast is included."], "She"],
  ["corrigir", "Do you know is there a pharmacy near here?", ["Do you know if there is a pharmacy near here?", "Do you know if there's a pharmacy near here?", "Do you know whether there is a pharmacy near here?"]],
  ["corrigir", "Could you tell me if do you take cards?", ["Could you tell me if you take cards?"]],
  ["corrigir", "I'm not sure whether does it open on Sundays.", ["I'm not sure whether it opens on Sundays."]],
  ["corrigir", "Can you tell me that breakfast is included?", ["Can you tell me if breakfast is included?", "Can you tell me whether breakfast is included?"]],
  ["completar", "(Você sabe se tem…?) Do you know ___ there's a pharmacy?", ["if", "whether"]],
  ["completar", "(…se vocês aceitam cartão) if you ___ cards", ["take", "accept"]],
  ["completar", "(Não tenho certeza se…) I'm not sure ___ it opens.", ["whether", "if"]],
 ],
))

L.append(dict(
 id=673, tit="It's a beautiful city, isn't it?", pt="Question tags com be e presente simples", es="Question tags con be y presente simple", en="Question tags with be and present simple",
 cenas=[dict(pt="No ônibus turístico", es="En el autobús turístico", en="On the tour bus"), dict(pt="Na fila do museu", es="En la cola del museo", en="In the museum queue")],
 dlg=[
  ["Mia", "It's a beautiful city, isn't it?", "É uma cidade linda, não é?", "Es una ciudad preciosa, ¿verdad?"],
  ["Sam", "Yes, it's amazing. You're from Spain, aren't you?", "Sim, é incrível. Você é da Espanha, não é?", "Sí, es increíble. Eres de España, ¿no?"],
  ["Mia", "That's right, from Bilbao. And you're not British, are you?", "Isso mesmo, de Bilbao. E você não é britânico, é?", "Eso es, de Bilbao. Y tú no eres británico, ¿verdad?"],
  ["Sam", "No, I'm Canadian. You speak English very well, don't you?", "Não, sou canadense. Você fala inglês muito bem, não fala?", "No, soy canadiense. Hablas inglés muy bien, ¿no?"],
  ["Mia", "Thanks! I work in tourism, so I practise every day.", "Obrigada! Trabalho com turismo, então pratico todo dia.", "¡Gracias! Trabajo en turismo, así que practico todos los días."],
  ["Sam", "The tour doesn't stop at the cathedral, does it?", "O passeio não para na catedral, para?", "El recorrido no para en la catedral, ¿verdad?"],
  ["Mia", "Yes, it does. It's the next stop, I think.", "Para sim. É a próxima parada, acho.", "Sí que para. Es la próxima parada, creo."],
  ["Sam", "Great. These buses are really useful, aren't they?", "Ótimo. Esses ônibus são muito úteis, não são?", "Genial. Estos autobuses son muy útiles, ¿verdad?"],
 ],
 cena2=[
  ["Sam", "This queue is really long, isn't it?", "Essa fila está bem longa, não está?", "Esta cola es larguísima, ¿verdad?"],
  ["Mia", "Yes. But it moves quickly, doesn't it?", "Sim. Mas ela anda rápido, não anda?", "Sí. Pero avanza rápido, ¿no?"],
  ["Sam", "I hope so. We aren't in a hurry, are we?", "Espero que sim. A gente não está com pressa, está?", "Eso espero. No tenemos prisa, ¿verdad?"],
  ["Mia", "No, we aren't. We've got all afternoon.", "Não, não estamos. Temos a tarde toda.", "No, no la tenemos. Tenemos toda la tarde."],
 ],
 voc=[
  ["question tag", "pergunta de confirmação (… não é?)", "coletilla interrogativa (¿verdad?)", "a short question at the end of a sentence"],
  ["isn't it?", "não é?", "¿verdad?, ¿no?", "a tag after 'it is'"],
  ["aren't you?", "não é?", "¿no?", "a tag after 'you are'"],
  ["That's right.", "Isso mesmo.", "Eso es.", "yes, correct"],
  ["Canadian", "canadense", "canadiense", "from Canada"],
  ["don't you?", "não é?", "¿no?", "a tag after a positive present verb"],
  ["tourism", "turismo", "turismo", "the business of travel and holidays"],
  ["tour", "passeio, excursão", "recorrido, excursión", "a trip to visit places"],
  ["cathedral", "catedral", "catedral", "a large important church"],
  ["does it?", "é?, faz?", "¿verdad?", "a tag after 'doesn't'"],
  ["next stop", "próxima parada", "próxima parada", "the following place where it stops"],
  ["useful", "útil", "útil", "helpful"],
  ["queue", "fila", "cola", "a line of people waiting"],
  ["move quickly", "andar rápido", "avanzar rápido", "advance fast"],
  ["I hope so.", "Espero que sim.", "Eso espero.", "I want that to be true"],
  ["all afternoon", "a tarde toda", "toda la tarde", "the whole afternoon"],
 ],
 gram=dict(
  pt="<b>Question tags</b> = <i>… não é? / … né?</i><br>• Frase <b>positiva</b> → tag <b>negativa</b>: <i>It's beautiful, <b>isn't it</b>?</i><br>• Frase <b>negativa</b> → tag <b>positiva</b>: <i>You're not British, <b>are you</b>?</i>" + HR +
     "<b>Com be</b>: repita o verbo be<br>• <i>You're from Spain, <b>aren't you</b>? · We aren't in a hurry, <b>are we</b>?</i><br>• <i>These buses are useful, <b>aren't they</b>?</i>" + HR +
     "<b>Com presente simples</b>: use do / does<br>• <i>You speak English well, <b>don't you</b>?</i><br>• <i>It moves quickly, <b>doesn't it</b>? · The tour doesn't stop there, <b>does it</b>?</i><br>• O tag usa <b>pronome</b>: <i>The queue is long, isn't <b>it</b>?</i> (✘ <i>isn't the queue</i>)" + HR +
     "<b>Entonação</b><br>• ↘ (desce): você tem certeza e só quer concordância — <i>It's beautiful, isn't it?</i> ↘<br>• ↗ (sobe): é uma pergunta de verdade — <i>You're Spanish, aren't you?</i> ↗<br>• Português usa sempre <i>né?</i>; inglês muda o tag conforme o verbo!",
  es="<b>Question tags</b> = <i>…, ¿verdad? / …, ¿no?</i><br>• Frase <b>positiva</b> → tag <b>negativa</b>: <i>It's beautiful, <b>isn't it</b>?</i><br>• Frase <b>negativa</b> → tag <b>positiva</b>: <i>You're not British, <b>are you</b>?</i>" + HR +
     "<b>Con be</b>: repite el verbo be<br>• <i>You're from Spain, <b>aren't you</b>? · We aren't in a hurry, <b>are we</b>?</i><br>• <i>These buses are useful, <b>aren't they</b>?</i>" + HR +
     "<b>Con presente simple</b>: usa do / does<br>• <i>You speak English well, <b>don't you</b>?</i><br>• <i>It moves quickly, <b>doesn't it</b>? · The tour doesn't stop there, <b>does it</b>?</i><br>• La tag usa <b>pronombre</b>: <i>The queue is long, isn't <b>it</b>?</i> (✘ <i>isn't the queue</i>)" + HR +
     "<b>Entonación</b><br>• ↘ (baja): estás seguro y solo buscas acuerdo — <i>It's beautiful, isn't it?</i> ↘<br>• ↗ (sube): es una pregunta de verdad — <i>You're Spanish, aren't you?</i> ↗<br>• El español usa siempre <i>¿verdad?</i>; ¡el inglés cambia la tag según el verbo!",
  en="Positive sentence → negative tag; negative → positive: <i>It's beautiful, isn't it? · You're not British, are you?</i>" + HR +
     "<b>be</b>: <i>aren't you? · are we? · aren't they?</i>" + HR +
     "<b>Present simple</b>: <i>don't you? · doesn't it? · does it?</i> · pronoun in the tag" + HR +
     "Falling intonation = checking · rising = real question",
 ),
 leitura=dict(
  tit="Small talk: the British art of conversation",
  texto="If you travel to the UK, you'll soon notice that British people love small talk — short, friendly conversations about unimportant topics. And one of their favourite tools for small talk is the question tag.\n\"Lovely day, isn't it?\" \"Terrible traffic this morning, wasn't it?\" \"You don't see many tourists here in winter, do you?\" These questions don't really ask for information. Their purpose is to start a conversation and show that you're friendly.\nThe most popular topic is, of course, the weather. A study found that British people spend about four months of their lives talking about it! Because the weather changes so often, there's always something to say. Other safe topics include travel, sport, pets and food. Topics like money, politics and religion are usually avoided, especially with people you don't know.\nFor foreign visitors, small talk can be confusing. \"At first, I didn't understand why people asked me questions they knew the answer to,\" says Yuki, a student from Japan. \"When the shop assistant said 'Cold today, isn't it?', I just said 'Yes' and walked away. Now I know I should answer with something like 'Yes, it's freezing! I hope it gets warmer at the weekend.'\"\nThe secret, experts say, is to keep the conversation going. Agree, add a little information and maybe ask a question back. It's not difficult, is it?",
  perguntas=[
   ["What is small talk?", "short, friendly conversations about unimportant topics", ["short, friendly conversations about unimportant topics", "serious discussions", "business meetings"]],
   ["What is the purpose of tags like \"Lovely day, isn't it?\"", "to start a conversation and be friendly", ["to start a conversation and be friendly", "to get information", "to complain"]],
   ["How long do British people spend talking about the weather?", "about four months of their lives", ["about four months of their lives", "about four years", "about four hours a week"]],
   ["Which topics are usually avoided?", "money, politics and religion", ["money, politics and religion", "sport and pets", "travel and food"]],
   ["What did Yuki learn?", "to answer and add something to keep the conversation going", ["to answer and add something to keep the conversation going", "to walk away quickly", "to only say yes"]],
  ],
  glossario=[["small talk", "conversa fiada", "charla trivial", "polite conversation about unimportant things"], ["tool", "ferramenta", "herramienta", "something that helps you do a job"], ["safe topic", "assunto seguro", "tema seguro", "a subject that won't cause problems"], ["avoid", "evitar", "evitar", "keep away from"], ["freezing", "congelante", "helador", "very cold"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um diálogo curto (cerca de 90 palavras) entre dois turistas que se conhecem num passeio. Use pelo menos seis question tags diferentes com be e presente simples (positivas e negativas).",
   es="Escribe un diálogo corto (unas 90 palabras) entre dos turistas que se conocen en una excursión. Usa al menos seis question tags diferentes con be y presente simple (positivas y negativas).",
   en="Write a short dialogue (about 90 words) between two tourists who meet on a tour. Use at least six different question tags with be and present simple (positive and negative)."),
  min=80, usar=["isn't it", "aren't you", "don't you", "doesn't it", "are you"],
  modelo="A: This view is incredible, isn't it?\nB: It really is. You're on the same tour as me, aren't you?\nA: Yes, I am. You're not from here, are you?\nB: No, I'm from Brazil. I'm studying in Dublin for a year.\nA: Oh, you speak English very well, don't you?\nB: Thanks, I try! The tour guide talks very fast, doesn't she?\nA: She does! And this tour doesn't include lunch, does it?\nB: No, it doesn't. But there's a nice café near the castle. Shall we go together?\nA: Good idea. The castle opens at two, doesn't it?\nB: Yes, so we've got time.",
  dicas=dict(pt="This view is incredible, isn't it? · You're on the same tour as me, aren't you? · You're not from here, are you? · You speak English very well, don't you? · The tour guide talks very fast, doesn't she? · This tour doesn't include lunch, does it?", es="This view is incredible, isn't it? · You're on the same tour as me, aren't you? · You're not from here, are you? · You speak English very well, don't you? · The tour guide talks very fast, doesn't she? · This tour doesn't include lunch, does it?", en="This view is incredible, isn't it? · You're on the same tour as me, aren't you? · You're not from here, are you? · You speak English very well, don't you? · The tour guide talks very fast, doesn't she? · This tour doesn't include lunch, does it?"),
 ),
 ex=[
  ["It's a beautiful city, ___ it?", "isn't", ["isn't", "is", "doesn't"]],
  ["You're from Spain, ___ you?", "aren't", ["aren't", "are", "don't"]],
  ["And you're not British, ___ you?", "are", ["are", "aren't", "do"]],
  ["You speak English very well, ___ you?", "don't", ["don't", "do", "aren't"]],
  ["I work in ___, so I practise every day.", "tourism", ["tourism", "tourist", "touring"]],
  ["The tour doesn't stop at the cathedral, ___ it?", "does", ["does", "doesn't", "is"]],
  ["It's the ___ stop, I think.", "next", ["next", "nearest of", "near"]],
  ["These buses are really useful, ___ they?", "aren't", ["aren't", "are", "don't"]],
  ["This ___ is really long, isn't it?", "queue", ["queue", "cue", "queen"]],
  ["But it moves quickly, ___ it?", "doesn't", ["doesn't", "does", "isn't"]],
  ["We aren't in a hurry, ___ we?", "are", ["are", "aren't", "do"]],
  ["We've got ___ afternoon.", "all", ["all", "whole", "every"]],
 ],
 ex2=[
  ["She lives in London, ___ she?", "doesn't", ["doesn't", "isn't", "does"]],
  ["They aren't coming, ___ they?", "are", ["are", "aren't", "do"]],
  ["You like coffee, ___ you?", "don't", ["don't", "do", "aren't"]],
  ["The museum is free, ___ it?", "isn't", ["isn't", "is", "doesn't"]],
  ["He doesn't eat meat, ___ he?", "does", ["does", "doesn't", "is"]],
  ["Your parents are teachers, ___ they?", "aren't", ["aren't", "are", "don't"]],
  ["We don't need tickets, ___ we?", "do", ["do", "don't", "are"]],
  ["The bus stops here, doesn't ___?", "it", ["it", "the bus", "he"]],
 ],
 falar=[
  ["It's a beautiful city, isn't it?", "É uma cidade linda, não é?", "Es una ciudad preciosa, ¿verdad?"],
  ["Yes, it's amazing. You're from Spain, aren't you?", "Sim, é incrível. Você é da Espanha, não é?", "Sí, es increíble. Eres de España, ¿no?"],
  ["That's right. And you're not British, are you?", "Isso mesmo. E você não é britânico, é?", "Eso es. Y tú no eres británico, ¿verdad?"],
  ["No, I'm Canadian. You speak English very well, don't you?", "Não, sou canadense. Você fala inglês muito bem, não fala?", "No, soy canadiense. Hablas inglés muy bien, ¿no?"],
  ["The tour doesn't stop at the cathedral, does it?", "O passeio não para na catedral, para?", "El recorrido no para en la catedral, ¿verdad?"],
  ["Yes, it does. It's the next stop, I think.", "Para sim. É a próxima parada, acho.", "Sí que para. Es la próxima parada, creo."],
  ["These buses are really useful, aren't they?", "Esses ônibus são muito úteis, não são?", "Estos autobuses son muy útiles, ¿verdad?"],
  ["This queue is really long, isn't it?", "Essa fila está bem longa, não está?", "Esta cola es larguísima, ¿verdad?"],
  ["But it moves quickly, doesn't it?", "Mas ela anda rápido, não anda?", "Pero avanza rápido, ¿no?"],
  ["We aren't in a hurry, are we?", "A gente não está com pressa, está?", "No tenemos prisa, ¿verdad?"],
 ],
 trans=[
  ["neg", "The tour stops at the cathedral.", ["The tour doesn't stop at the cathedral.", "The tour does not stop at the cathedral."]],
  ["perg", "You speak English very well.", ["Do you speak English very well?"]],
  ["sujeito", "You're from Spain, aren't you?", ["She's from Spain, isn't she?", "She is from Spain, isn't she?"], "She"],
  ["corrigir", "It's a beautiful city, is it?", ["It's a beautiful city, isn't it?"]],
  ["corrigir", "You speak English, aren't you?", ["You speak English, don't you?"]],
  ["corrigir", "The queue is long, isn't the queue?", ["The queue is long, isn't it?"]],
  ["corrigir", "He doesn't eat meat, doesn't he?", ["He doesn't eat meat, does he?"]],
  ["completar", "(É uma cidade linda, não é?) It's a beautiful city, ___?", ["isn't it"]],
  ["completar", "(Você fala inglês, não fala?) You speak English, ___?", ["don't you"]],
  ["completar", "(Você não é britânico, é?) You're not British, ___?", ["are you"]],
 ],
))

L.append(dict(
 id=674, tit="You've been here before, haven't you?", pt="Question tags: passado, present perfect, will e modais", es="Question tags: pasado, present perfect, will y modales", en="Question tags: past, present perfect, will and modals",
 cenas=[dict(pt="Reencontro no albergue", es="Reencuentro en el albergue", en="Meeting again at the hostel"), dict(pt="Antes do passeio de barco", es="Antes del paseo en barco", en="Before the boat trip")],
 dlg=[
  ["Leo", "Hey, we met in Lisbon last year, didn't we?", "Ei, a gente se conheceu em Lisboa no ano passado, não foi?", "Oye, nos conocimos en Lisboa el año pasado, ¿no?"],
  ["Eva", "Yes! You were travelling with your brother, weren't you?", "Sim! Você estava viajando com o seu irmão, não estava?", "¡Sí! Viajabas con tu hermano, ¿verdad?"],
  ["Leo", "That's right. You've been to Prague before, haven't you?", "Isso. Você já esteve em Praga antes, não esteve?", "Eso es. Ya has estado en Praga, ¿no?"],
  ["Eva", "No, it's my first time. You haven't seen the castle yet, have you?", "Não, é a minha primeira vez. Você ainda não viu o castelo, viu?", "No, es mi primera vez. Todavía no has visto el castillo, ¿verdad?"],
  ["Leo", "Not yet. We could go together tomorrow, couldn't we?", "Ainda não. A gente podia ir junto amanhã, não podia?", "Todavía no. Podríamos ir juntos mañana, ¿no?"],
  ["Eva", "Good idea. It won't be too crowded in the morning, will it?", "Boa ideia. Não vai estar muito cheio de manhã, vai?", "Buena idea. Por la mañana no estará muy lleno, ¿verdad?"],
  ["Leo", "I don't think so. You can wake up early, can't you?", "Acho que não. Você consegue acordar cedo, não consegue?", "Creo que no. Puedes madrugar, ¿no?"],
  ["Eva", "Me? Of course! I'll be ready at eight.", "Eu? Claro! Vou estar pronta às oito.", "¿Yo? ¡Claro! Estaré lista a las ocho."],
 ],
 cena2=[
  ["Eva", "We should bring jackets, shouldn't we?", "A gente devia levar casaco, não devia?", "Deberíamos llevar chaqueta, ¿no?"],
  ["Leo", "Yes, it'll be windy on the river, won't it?", "Sim, vai ventar no rio, não vai?", "Sí, hará viento en el río, ¿verdad?"],
  ["Eva", "You didn't forget the tickets, did you?", "Você não esqueceu os ingressos, esqueceu?", "No te habrás olvidado las entradas, ¿verdad?"],
  ["Leo", "No, they're on my phone. Relax!", "Não, estão no meu celular. Relaxa!", "No, están en el móvil. ¡Tranquila!"],
 ],
 voc=[
  ["didn't we?", "não foi?", "¿no?", "a tag after a positive past"],
  ["weren't you?", "não estava?", "¿verdad?", "a tag after 'you were'"],
  ["haven't you?", "não é?, não esteve?", "¿no?", "a tag after 'you have done'"],
  ["have you?", "viu?, foi?", "¿verdad?", "a tag after 'you haven't done'"],
  ["first time", "primeira vez", "primera vez", "never before"],
  ["castle", "castelo", "castillo", "a large old building with strong walls"],
  ["not yet", "ainda não", "todavía no", "not until now"],
  ["couldn't we?", "não podia?", "¿no?", "a tag after 'we could'"],
  ["crowded", "cheio (de gente)", "lleno de gente", "with too many people"],
  ["will it?", "vai?", "¿verdad?", "a tag after 'won't'"],
  ["wake up early", "acordar cedo", "madrugar", "get up early"],
  ["can't you?", "não consegue?", "¿no?", "a tag after 'you can'"],
  ["jacket", "casaco, jaqueta", "chaqueta", "a short coat"],
  ["shouldn't we?", "não devia?", "¿no?", "a tag after 'we should'"],
  ["won't it?", "não vai?", "¿verdad?", "a tag after 'it will'"],
  ["Relax!", "Relaxa!", "¡Tranquilo!", "don't worry"],
 ],
 gram=dict(
  pt="<b>Regra</b>: o tag repete o <b>auxiliar</b> da frase (ou usa did no passado simples)<br>• Passado simples: <i>We met in Lisbon, <b>didn't we</b>? · You didn't forget, <b>did you</b>?</i><br>• Passado de be: <i>You were travelling, <b>weren't you</b>?</i>" + HR +
     "<b>Present perfect</b>: have / has<br>• <i>You've been here before, <b>haven't you</b>?</i><br>• <i>You haven't seen the castle, <b>have you</b>? · She's left, <b>hasn't she</b>?</i>" + HR +
     "<b>will e modais</b>: repita o modal<br>• <i>It'll be windy, <b>won't it</b>? · It won't be crowded, <b>will it</b>?</i><br>• <i>You can wake up early, <b>can't you</b>? · We could go, <b>couldn't we</b>?</i><br>• <i>We should bring jackets, <b>shouldn't we</b>?</i>" + HR +
     "<b>Cuidado com o 's</b><br>• <i>She's left</i> = <i>She <b>has</b> left</i> → <i>hasn't she?</i><br>• <i>She's nice</i> = <i>She <b>is</b> nice</i> → <i>isn't she?</i><br>• ✘ <i>We met in Lisbon, isn't it?</i> (não existe tag fixo como o <i>né?</i>)",
  es="<b>Regla</b>: la tag repite el <b>auxiliar</b> de la frase (o usa did en el pasado simple)<br>• Pasado simple: <i>We met in Lisbon, <b>didn't we</b>? · You didn't forget, <b>did you</b>?</i><br>• Pasado de be: <i>You were travelling, <b>weren't you</b>?</i>" + HR +
     "<b>Present perfect</b>: have / has<br>• <i>You've been here before, <b>haven't you</b>?</i><br>• <i>You haven't seen the castle, <b>have you</b>? · She's left, <b>hasn't she</b>?</i>" + HR +
     "<b>will y modales</b>: repite el modal<br>• <i>It'll be windy, <b>won't it</b>? · It won't be crowded, <b>will it</b>?</i><br>• <i>You can wake up early, <b>can't you</b>? · We could go, <b>couldn't we</b>?</i><br>• <i>We should bring jackets, <b>shouldn't we</b>?</i>" + HR +
     "<b>Cuidado con 's</b><br>• <i>She's left</i> = <i>She <b>has</b> left</i> → <i>hasn't she?</i><br>• <i>She's nice</i> = <i>She <b>is</b> nice</i> → <i>isn't she?</i><br>• ✘ <i>We met in Lisbon, isn't it?</i> (no existe una tag fija como <i>¿verdad?</i>)",
  en="The tag repeats the auxiliary: <i>didn't we? · weren't you? · haven't you? · have you?</i>" + HR +
     "<i>won't it? · will it? · can't you? · couldn't we? · shouldn't we?</i>" + HR +
     "<i>She's left</i> (has) → <i>hasn't she?</i> · <i>She's nice</i> (is) → <i>isn't she?</i>" + HR +
     "✘ <i>…, isn't it?</i> for everything",
 ),
 leitura=dict(
  tit="Hostels: not just for young backpackers",
  texto="Thirty years ago, hostels had a simple image: cheap beds in big shared rooms, cold showers and young backpackers with very little money. Today, things have changed a lot.\nModern hostels often look more like stylish hotels. Many have private rooms with their own bathrooms, cafés, rooftop bars and even swimming pools. Some, like the Generator chain, are in old buildings in city centres and have won design awards.\nAnd the guests have changed too. \"People think our guests are all students, don't they? But we get families, business travellers and retired couples,\" says Anna Kowalski, who manages a hostel in Kraków. \"Last month, we had a group of seventy-year-old friends who were travelling around Europe by train.\"\nSo why are hostels so popular? Price is still important — a private room in a hostel usually costs less than a hotel. But for many guests, the main attraction is the atmosphere. Hostels organise walking tours, cooking classes and evenings where guests can meet each other. \"In a hotel, you don't talk to anyone, do you?\" says Tom, a 55-year-old guest from Australia. \"Here I've made friends from ten different countries in one week.\"\nOf course, hostels aren't perfect for everyone. Shared rooms can be noisy, and you'll probably need earplugs. But if you want to meet people while you travel, a hostel might be the best choice — whatever your age.",
  perguntas=[
   ["What was the old image of hostels?", "cheap beds in shared rooms and young backpackers", ["cheap beds in shared rooms and young backpackers", "luxury hotels", "family holiday homes"]],
   ["What do modern hostels often have?", "private rooms, cafés and even pools", ["private rooms, cafés and even pools", "only shared rooms", "no showers"]],
   ["Who stayed at Anna's hostel last month?", "a group of seventy-year-old friends", ["a group of seventy-year-old friends", "a football team", "a school class"]],
   ["What is the main attraction for many guests?", "the atmosphere", ["the atmosphere", "the price", "the food"]],
   ["What might you need in a shared room?", "earplugs", ["earplugs", "a swimming pool", "a car"]],
  ],
  glossario=[["backpacker", "mochileiro", "mochilero", "a person travelling cheaply with a backpack"], ["stylish", "estiloso", "con estilo", "fashionable and attractive"], ["retired", "aposentado", "jubilado", "no longer working because of age"], ["atmosphere", "ambiente", "ambiente", "the feeling of a place"], ["earplugs", "protetores de ouvido", "tapones para los oídos", "small things you put in your ears to block noise"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um diálogo (cerca de 90 palavras) entre dois amigos planejando o último dia de uma viagem. Use question tags com passado, present perfect, will e modais (can, should, could).",
   es="Escribe un diálogo (unas 90 palabras) entre dos amigos que planean el último día de un viaje. Usa question tags con pasado, present perfect, will y modales (can, should, could).",
   en="Write a dialogue (about 90 words) between two friends planning the last day of a trip. Use question tags with the past, present perfect, will and modals (can, should, could)."),
  min=80, usar=["didn't we", "haven't", "won't it", "can't", "shouldn't we"],
  modelo="A: We've seen almost everything in Rome, haven't we?\nB: Almost! We visited the Colosseum on Monday, didn't we?\nA: Yes, and the Vatican yesterday. But we haven't been to Trastevere, have we?\nB: No. We could go there for dinner tonight, couldn't we?\nA: Perfect. It won't be expensive, will it?\nB: Not if we avoid the tourist places. You can find a good restaurant on your app, can't you?\nA: Sure. And we should pack our bags this afternoon, shouldn't we?\nB: Good idea. The flight leaves at seven tomorrow, so it'll be an early start, won't it?",
  dicas=dict(pt="We've seen almost everything…, haven't we? · We visited… on Monday, didn't we? · But we haven't been to…, have we? · We could go…, couldn't we? · It won't be expensive, will it? · You can…, can't you? · We should…, shouldn't we? · …it'll be an early start, won't it?", es="We've seen almost everything…, haven't we? · We visited… on Monday, didn't we? · But we haven't been to…, have we? · We could go…, couldn't we? · It won't be expensive, will it? · You can…, can't you? · We should…, shouldn't we? · …it'll be an early start, won't it?", en="We've seen almost everything…, haven't we? · We visited… on Monday, didn't we? · But we haven't been to…, have we? · We could go…, couldn't we? · It won't be expensive, will it? · You can…, can't you? · We should…, shouldn't we? · …it'll be an early start, won't it?"),
 ),
 ex=[
  ["We met in Lisbon last year, ___ we?", "didn't", ["didn't", "don't", "weren't"]],
  ["You were travelling with your brother, ___ you?", "weren't", ["weren't", "didn't", "wasn't"]],
  ["You've been to Prague before, ___ you?", "haven't", ["haven't", "didn't", "aren't"]],
  ["You haven't seen the castle yet, ___ you?", "have", ["have", "haven't", "did"]],
  ["We could go together tomorrow, ___ we?", "couldn't", ["couldn't", "can't", "didn't"]],
  ["It won't be too ___ in the morning, will it?", "crowded", ["crowded", "crowd", "crowding"]],
  ["It won't be too crowded, ___ it?", "will", ["will", "won't", "is"]],
  ["You can wake up early, ___ you?", "can't", ["can't", "can", "don't"]],
  ["We should bring jackets, ___ we?", "shouldn't", ["shouldn't", "should", "don't"]],
  ["It'll be windy on the river, ___ it?", "won't", ["won't", "will", "isn't"]],
  ["You didn't forget the tickets, ___ you?", "did", ["did", "didn't", "do"]],
  ["No, they're on my phone. ___!", "Relax", ["Relax", "Relaxing", "Relaxed"]],
 ],
 ex2=[
  ["She's already left, ___ she?", "hasn't", ["hasn't", "isn't", "didn't"]],
  ["She's very friendly, ___ she?", "isn't", ["isn't", "hasn't", "doesn't"]],
  ["You'll call me later, ___ you?", "won't", ["won't", "will", "don't"]],
  ["They couldn't find the hotel, ___ they?", "could", ["could", "couldn't", "did"]],
  ["He went home early, ___ he?", "didn't", ["didn't", "wasn't", "doesn't"]],
  ["We haven't paid yet, ___ we?", "have", ["have", "haven't", "did"]],
  ["You can't swim, ___ you?", "can", ["can", "can't", "do"]],
  ["The weather was terrible, ___ it?", "wasn't", ["wasn't", "didn't", "isn't"]],
 ],
 falar=[
  ["Hey, we met in Lisbon last year, didn't we?", "Ei, a gente se conheceu em Lisboa no ano passado, não foi?", "Oye, nos conocimos en Lisboa el año pasado, ¿no?"],
  ["You were travelling with your brother, weren't you?", "Você estava viajando com o seu irmão, não estava?", "Viajabas con tu hermano, ¿verdad?"],
  ["You've been to Prague before, haven't you?", "Você já esteve em Praga antes, não esteve?", "Ya has estado en Praga, ¿no?"],
  ["It's my first time. You haven't seen the castle yet, have you?", "É a minha primeira vez. Você ainda não viu o castelo, viu?", "Es mi primera vez. Todavía no has visto el castillo, ¿verdad?"],
  ["Not yet. We could go together tomorrow, couldn't we?", "Ainda não. A gente podia ir junto amanhã, não podia?", "Todavía no. Podríamos ir juntos mañana, ¿no?"],
  ["It won't be too crowded in the morning, will it?", "Não vai estar muito cheio de manhã, vai?", "Por la mañana no estará muy lleno, ¿verdad?"],
  ["You can wake up early, can't you?", "Você consegue acordar cedo, não consegue?", "Puedes madrugar, ¿no?"],
  ["We should bring jackets, shouldn't we?", "A gente devia levar casaco, não devia?", "Deberíamos llevar chaqueta, ¿no?"],
  ["Yes, it'll be windy on the river, won't it?", "Sim, vai ventar no rio, não vai?", "Sí, hará viento en el río, ¿verdad?"],
  ["You didn't forget the tickets, did you?", "Você não esqueceu os ingressos, esqueceu?", "No te habrás olvidado las entradas, ¿verdad?"],
 ],
 trans=[
  ["neg", "We met in Lisbon last year.", ["We didn't meet in Lisbon last year.", "We did not meet in Lisbon last year."]],
  ["perg", "You've been to Prague before.", ["Have you been to Prague before?"]],
  ["sujeito", "You've been here before, haven't you?", ["He's been here before, hasn't he?", "He has been here before, hasn't he?"], "He"],
  ["corrigir", "We met in Lisbon, isn't it?", ["We met in Lisbon, didn't we?"]],
  ["corrigir", "You've seen the castle, didn't you?", ["You've seen the castle, haven't you?"]],
  ["corrigir", "It'll be windy, isn't it?", ["It'll be windy, won't it?"]],
  ["corrigir", "You can wake up early, don't you?", ["You can wake up early, can't you?"]],
  ["completar", "(A gente se conheceu…, não foi?) We met last year, ___?", ["didn't we"]],
  ["completar", "(Você já esteve aqui, não esteve?) You've been here, ___?", ["haven't you"]],
  ["completar", "(Vai ventar, não vai?) It'll be windy, ___?", ["won't it"]],
 ],
))

L.append(dict(
 id=675, tit="Let's go, shall we?", pt="Tags especiais: I am, let's, imperativo, nobody / nothing", es="Tags especiales: I am, let's, imperativo, nobody / nothing", en="Special tags: I am, let's, imperatives, nobody / nothing",
 cenas=[dict(pt="Atrasados para o trem", es="Tarde para el tren", en="Late for the train"), dict(pt="Na plataforma", es="En el andén", en="On the platform")],
 dlg=[
  ["Ben", "Come on! Let's go, shall we? The train leaves in twenty minutes.", "Vamos! Vamos embora, que tal? O trem sai em vinte minutos.", "¡Venga! Vámonos, ¿no? El tren sale en veinte minutos."],
  ["Ivy", "Just a second. I'm late again, aren't I?", "Só um segundo. Estou atrasada de novo, não estou?", "Un segundo. Llego tarde otra vez, ¿verdad?"],
  ["Ben", "A little! Pass me my bag, will you?", "Um pouco! Me passa a minha mochila, por favor?", "¡Un poco! Pásame la bolsa, ¿quieres?"],
  ["Ivy", "Here you are. Nobody has seen my sunglasses, have they?", "Aqui está. Ninguém viu os meus óculos de sol, viu?", "Toma. Nadie ha visto mis gafas de sol, ¿verdad?"],
  ["Ben", "They're on your head!", "Estão na sua cabeça!", "¡Las llevas en la cabeza!"],
  ["Ivy", "Oh no! OK, nothing is missing now, is it?", "Ah, não! Tá, agora não falta nada, falta?", "¡Ay, no! Vale, ahora no falta nada, ¿no?"],
  ["Ben", "Passports, tickets, phone… Everything's here. Don't forget to lock the door, will you?", "Passaportes, passagens, celular… Está tudo aqui. Não esquece de trancar a porta, tá?", "Pasaportes, billetes, móvil… Está todo. No te olvides de cerrar con llave, ¿vale?"],
  ["Ivy", "Done! Let's take a taxi, shall we? It's quicker.", "Pronto! Vamos pegar um táxi, que tal? É mais rápido.", "¡Hecho! Cojamos un taxi, ¿no? Es más rápido."],
 ],
 cena2=[
  ["Ivy", "We made it! There's somebody in our seats, isn't there?", "Conseguimos! Tem alguém nos nossos lugares, não tem?", "¡Lo hemos conseguido! Hay alguien en nuestros asientos, ¿verdad?"],
  ["Ben", "I'll ask them. Excuse me, these are seats 14 and 15, aren't they?", "Vou perguntar. Com licença, esses são os lugares 14 e 15, não são?", "Voy a preguntar. Perdone, estos son los asientos 14 y 15, ¿verdad?"],
  ["Man", "Oh, sorry! I'm in the wrong coach, aren't I?", "Ah, desculpa! Estou no vagão errado, não estou?", "¡Ay, perdón! Estoy en el vagón equivocado, ¿no?"],
  ["Ivy", "No problem. Everybody makes mistakes, don't they?", "Sem problema. Todo mundo erra, não é?", "No pasa nada. Todos nos equivocamos, ¿no?"],
 ],
 voc=[
  ["Come on!", "Vamos!", "¡Venga!", "hurry up"],
  ["shall we?", "que tal?, vamos?", "¿no?, ¿vale?", "a tag after 'let's'"],
  ["Just a second.", "Só um segundo.", "Un segundo.", "wait a moment"],
  ["aren't I?", "não estou?, não sou?", "¿verdad?", "the tag for 'I am'"],
  ["will you?", "por favor?, tá?", "¿quieres?, ¿vale?", "a tag after an imperative"],
  ["Here you are.", "Aqui está.", "Toma.", "what you say when giving something"],
  ["sunglasses", "óculos de sol", "gafas de sol", "dark glasses for the sun"],
  ["on your head", "na sua cabeça", "en la cabeza", "on top of your head"],
  ["missing", "faltando", "faltando", "not there"],
  ["lock the door", "trancar a porta", "cerrar con llave", "close the door with a key"],
  ["Done!", "Pronto!", "¡Hecho!", "finished"],
  ["We made it!", "Conseguimos!", "¡Lo hemos conseguido!", "we arrived in time"],
  ["seat", "lugar, assento", "asiento", "a place to sit"],
  ["coach (train)", "vagão", "vagón", "one part of a train"],
  ["wrong", "errado", "equivocado", "not correct"],
  ["make mistakes", "errar", "equivocarse", "do something wrong"],
 ],
 gram=dict(
  pt="<b>I am → aren't I?</b> (não <i>amn't I</i>)<br>• <i>I'm late again, <b>aren't I</b>?</i> · <i>I'm in the wrong coach, <b>aren't I</b>?</i><br>• Negativo: <i>I'm not late, <b>am I</b>?</i>" + HR +
     "<b>Let's → shall we?</b> (sugestão)<br>• <i><b>Let's</b> go, <b>shall we</b>? · <b>Let's</b> take a taxi, <b>shall we</b>?</i>" + HR +
     "<b>Imperativo → will you? / can you? / could you?</b> (pedido)<br>• <i>Pass me my bag, <b>will you</b>?</i><br>• <i>Don't forget to lock the door, <b>will you</b>?</i>" + HR +
     "<b>nobody / everybody / somebody → they</b> · <b>nothing / everything → it</b><br>• <i>Nobody has seen them, <b>have they</b>?</i> (<i>nobody</i> é negativo → tag positivo!)<br>• <i>Everybody makes mistakes, <b>don't they</b>?</i><br>• <i>Nothing is missing, <b>is it</b>?</i><br>• <b>there is → isn't there?</b>: <i>There's somebody in our seats, <b>isn't there</b>?</i>",
  es="<b>I am → aren't I?</b> (no <i>amn't I</i>)<br>• <i>I'm late again, <b>aren't I</b>?</i> · <i>I'm in the wrong coach, <b>aren't I</b>?</i><br>• Negativo: <i>I'm not late, <b>am I</b>?</i>" + HR +
     "<b>Let's → shall we?</b> (sugerencia)<br>• <i><b>Let's</b> go, <b>shall we</b>? · <b>Let's</b> take a taxi, <b>shall we</b>?</i>" + HR +
     "<b>Imperativo → will you? / can you? / could you?</b> (petición)<br>• <i>Pass me my bag, <b>will you</b>?</i><br>• <i>Don't forget to lock the door, <b>will you</b>?</i>" + HR +
     "<b>nobody / everybody / somebody → they</b> · <b>nothing / everything → it</b><br>• <i>Nobody has seen them, <b>have they</b>?</i> (<i>nobody</i> es negativo → ¡tag positiva!)<br>• <i>Everybody makes mistakes, <b>don't they</b>?</i><br>• <i>Nothing is missing, <b>is it</b>?</i><br>• <b>there is → isn't there?</b>: <i>There's somebody in our seats, <b>isn't there</b>?</i>",
  en="<i>I'm late, aren't I?</i> (not <i>amn't I</i>)" + HR +
     "<i>Let's go, shall we?</i>" + HR +
     "Imperative: <i>Pass me my bag, will you? · Don't forget, will you?</i>" + HR +
     "<i>Nobody…, have they? · Everybody…, don't they? · Nothing…, is it? · There's…, isn't there?</i>",
 ),
 leitura=dict(
  tit="Slow travel: why the journey matters",
  texto="For many people, travelling means getting to a place as fast as possible. We take a cheap flight, spend two days rushing between famous sights, and fly home again. But a growing number of travellers are choosing a different approach: slow travel.\nThe idea is simple. Instead of visiting five cities in a week, you stay in one place longer and get to know it properly. You travel by train, bus or bike rather than by plane, and you see the journey as part of the holiday, not just a way of getting there.\n\"Everybody wants to see everything, don't they? But when you rush, you see nothing,\" says Clara Hughes, who writes a blog about slow travel. Last year, she travelled from London to Istanbul by train. \"It took four days, but I'll never forget it. I shared meals with strangers, watched the landscape change from green fields to mountains, and arrived feeling relaxed, not exhausted.\"\nThere are environmental reasons too. A train journey produces far less pollution than the same journey by plane. Night trains, which almost disappeared in Europe in the 2000s, are now coming back, with new routes between cities like Paris, Vienna and Berlin.\nOf course, slow travel isn't for everyone. It takes more time, and train tickets can sometimes be more expensive than flights. But as Clara says: \"Life isn't a race, is it? Why should holidays be?\"",
  perguntas=[
   ["What is slow travel?", "staying longer in one place and travelling by land", ["staying longer in one place and travelling by land", "visiting many cities quickly", "only travelling at night"]],
   ["How do slow travellers see the journey?", "as part of the holiday", ["as part of the holiday", "as a waste of time", "as something to avoid"]],
   ["How long did Clara's trip to Istanbul take?", "four days", ["four days", "four hours", "four weeks"]],
   ["What is happening to night trains in Europe?", "They are coming back.", ["They are coming back.", "They are disappearing.", "They are getting slower."]],
   ["What is a disadvantage of slow travel?", "It takes more time and can be expensive.", ["It takes more time and can be expensive.", "It's dangerous.", "It's boring."]],
  ],
  glossario=[["rush", "correr, apressar-se", "ir con prisas", "move or do something very quickly"], ["sights", "pontos turísticos", "lugares de interés", "famous places to visit"], ["properly", "direito, de verdade", "como es debido", "correctly, well"], ["landscape", "paisagem", "paisaje", "what you see in the countryside"], ["route", "rota", "ruta", "the way from one place to another"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um diálogo (cerca de 90 palavras) entre duas pessoas se preparando para sair numa viagem. Use I'm…, aren't I?; Let's…, shall we?; um imperativo com will you?; e uma frase com nobody, everybody ou nothing com tag.",
   es="Escribe un diálogo (unas 90 palabras) entre dos personas que se preparan para salir de viaje. Usa I'm…, aren't I?; Let's…, shall we?; un imperativo con will you?; y una frase con nobody, everybody o nothing con tag.",
   en="Write a dialogue (about 90 words) between two people getting ready to leave on a trip. Use I'm…, aren't I?; Let's…, shall we?; an imperative with will you?; and a sentence with nobody, everybody or nothing with a tag."),
  min=80, usar=["aren't I", "shall we", "will you", "is it", "Let's"],
  modelo="A: Right, the taxi will be here in ten minutes. Let's check everything, shall we?\nB: Good idea. I'm in charge of the passports, aren't I?\nA: Yes, and I've got the tickets. Close the windows, will you? It might rain.\nB: Done. Nothing is switched on in the kitchen, is it?\nA: No, I checked. And somebody needs to water the plants while we're away, don't they?\nB: Don't worry, I asked the neighbour.\nA: Perfect. Oh, take the rubbish out, will you?\nB: OK! Nobody can say we aren't organised, can they?\nA: Ha! Let's go, shall we?",
  dicas=dict(pt="Let's check everything, shall we? · I'm in charge of…, aren't I? · Close the windows, will you? · Nothing is switched on…, is it? · Somebody needs to…, don't they? · Nobody can say…, can they?", es="Let's check everything, shall we? · I'm in charge of…, aren't I? · Close the windows, will you? · Nothing is switched on…, is it? · Somebody needs to…, don't they? · Nobody can say…, can they?", en="Let's check everything, shall we? · I'm in charge of…, aren't I? · Close the windows, will you? · Nothing is switched on…, is it? · Somebody needs to…, don't they? · Nobody can say…, can they?"),
 ),
 ex=[
  ["Let's go, ___ we?", "shall", ["shall", "will", "don't"]],
  ["The train ___ in twenty minutes.", "leaves", ["leaves", "lefts", "leaving"]],
  ["I'm late again, ___ I?", "aren't", ["aren't", "am not", "don't"]],
  ["Pass me my bag, ___ you?", "will", ["will", "do", "shall"]],
  ["Nobody has seen my sunglasses, ___ they?", "have", ["have", "haven't", "has"]],
  ["They're on your ___!", "head", ["head", "hair of", "hat of"]],
  ["Nothing is missing now, ___ it?", "is", ["is", "isn't", "does"]],
  ["Don't forget to ___ the door, will you?", "lock", ["lock", "look", "luck"]],
  ["Let's take a taxi, ___ we? It's quicker.", "shall", ["shall", "will", "don't"]],
  ["There's somebody in our seats, ___ there?", "isn't", ["isn't", "is", "aren't"]],
  ["I'm in the wrong ___, aren't I?", "coach", ["coach", "couch", "cough"]],
  ["Everybody makes mistakes, ___ they?", "don't", ["don't", "doesn't", "do"]],
 ],
 ex2=[
  ["I'm right, ___ I?", "aren't", ["aren't", "am not", "don't"]],
  ["Let's have a break, ___ we?", "shall", ["shall", "will", "don't"]],
  ["Open the window, ___ you?", "will", ["will", "do", "shall"]],
  ["Nobody called, ___ they?", "did", ["did", "didn't", "do"]],
  ["Everything is ready, ___ it?", "isn't", ["isn't", "is", "aren't"]],
  ["There aren't any tickets left, ___ there?", "are", ["are", "aren't", "is"]],
  ["Somebody left this bag, didn't ___?", "they", ["they", "he", "somebody"]],
  ["I'm not too late, ___ I?", "am", ["am", "aren't", "do"]],
 ],
 falar=[
  ["Come on! Let's go, shall we?", "Vamos! Vamos embora, que tal?", "¡Venga! Vámonos, ¿no?"],
  ["Just a second. I'm late again, aren't I?", "Só um segundo. Estou atrasada de novo, não estou?", "Un segundo. Llego tarde otra vez, ¿verdad?"],
  ["A little! Pass me my bag, will you?", "Um pouco! Me passa a minha mochila, por favor?", "¡Un poco! Pásame la bolsa, ¿quieres?"],
  ["Nobody has seen my sunglasses, have they?", "Ninguém viu os meus óculos de sol, viu?", "Nadie ha visto mis gafas de sol, ¿verdad?"],
  ["They're on your head!", "Estão na sua cabeça!", "¡Las llevas en la cabeza!"],
  ["OK, nothing is missing now, is it?", "Tá, agora não falta nada, falta?", "Vale, ahora no falta nada, ¿no?"],
  ["Don't forget to lock the door, will you?", "Não esquece de trancar a porta, tá?", "No te olvides de cerrar con llave, ¿vale?"],
  ["Done! Let's take a taxi, shall we? It's quicker.", "Pronto! Vamos pegar um táxi, que tal? É mais rápido.", "¡Hecho! Cojamos un taxi, ¿no? Es más rápido."],
  ["We made it! There's somebody in our seats, isn't there?", "Conseguimos! Tem alguém nos nossos lugares, não tem?", "¡Lo hemos conseguido! Hay alguien en nuestros asientos, ¿verdad?"],
  ["No problem. Everybody makes mistakes, don't they?", "Sem problema. Todo mundo erra, não é?", "No pasa nada. Todos nos equivocamos, ¿no?"],
 ],
 trans=[
  ["neg", "I'm late again.", ["I'm not late again.", "I am not late again."]],
  ["perg", "There's somebody in our seats.", ["Is there somebody in our seats?", "Is there anybody in our seats?", "Is there anyone in our seats?"]],
  ["sujeito", "I'm late again, aren't I?", ["You're late again, aren't you?", "You are late again, aren't you?"], "You"],
  ["corrigir", "I'm late, amn't I?", ["I'm late, aren't I?"]],
  ["corrigir", "Let's go, don't we?", ["Let's go, shall we?"]],
  ["corrigir", "Nobody has seen it, haven't they?", ["Nobody has seen it, have they?"]],
  ["corrigir", "Everybody makes mistakes, doesn't he?", ["Everybody makes mistakes, don't they?"]],
  ["completar", "(Vamos embora, que tal?) Let's go, ___?", ["shall we"]],
  ["completar", "(Estou atrasada, não estou?) I'm late, ___?", ["aren't I"]],
  ["completar", "(Me passa a bolsa, por favor?) Pass me my bag, ___?", ["will you", "can you", "could you", "would you"]],
 ],
))

ES = {
 "Você poderia me dizer onde fica…?": "¿Podría decirme dónde está…?",
 "Você sabe que horas abre?": "¿Sabe a qué hora abre?",
 "Queria saber…": "Quería saber…",
 "Você sabe se tem…?": "¿Sabe si hay…?",
 "…se vocês aceitam cartão": "…si aceptan tarjeta",
 "Não tenho certeza se…": "No estoy seguro de si…",
 "É uma cidade linda, não é?": "Es una ciudad preciosa, ¿verdad?",
 "Você fala inglês, não fala?": "Hablas inglés, ¿no?",
 "Você não é britânico, é?": "No eres británico, ¿verdad?",
 "A gente se conheceu…, não foi?": "Nos conocimos…, ¿no?",
 "Você já esteve aqui, não esteve?": "Ya has estado aquí, ¿no?",
 "Vai ventar, não vai?": "Hará viento, ¿verdad?",
 "Vamos embora, que tal?": "Vámonos, ¿no?",
 "Estou atrasada, não estou?": "Llego tarde, ¿verdad?",
 "Me passa a bolsa, por favor?": "Pásame la bolsa, ¿quieres?",
}

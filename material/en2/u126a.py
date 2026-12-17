# Evans Languages — inglês v2 · C1 · Unidade 126 "Comunicação intercultural" · lições 1251–1255
L = []
HR = '<hr class="gram-sep">'

L.append(dict(
 id=1251, tit="With all due respect, I'm not sure that's quite right: disagreeing with tact", pt="Discordar com tato: suavizadores (I'm not sure that's quite right, I see it slightly differently, With all due respect, I take your point, but…), perguntas negativas para sugerir (Wouldn't it be better to…?, Couldn't we…?), understatement (not exactly ideal, a bit of a problem) e expressões para ganhar tempo (Let me think about that, That's an interesting point)", es="Discrepar con tacto: suavizadores (I'm not sure that's quite right, I see it slightly differently, With all due respect, I take your point, but…), preguntas negativas para sugerir (Wouldn't it be better to…?, Couldn't we…?), understatement (not exactly ideal, a bit of a problem) y expresiones para ganar tiempo (Let me think about that, That's an interesting point)", en="Disagreeing with tact: softeners (I'm not sure that's quite right, I see it slightly differently, With all due respect, I take your point, but…), negative questions to suggest (Wouldn't it be better to…?, Couldn't we…?), understatement (not exactly ideal, a bit of a problem) and phrases to buy time (Let me think about that, That's an interesting point)",
 cenas=[dict(pt="A reunião com os parceiros britânicos", es="La reunión con los socios británicos", en="The meeting with British partners"), dict(pt="Depois da reunião", es="Después de la reunión", en="After the meeting")],
 dlg=[
  ["Mr Hughes", "So, we propose moving the whole production to our plant in Wales by June.", "Então, propomos transferir toda a produção para a nossa fábrica no País de Gales até junho.", "Bien, proponemos trasladar toda la producción a nuestra planta de Gales antes de junio."],
  ["Tomás", "That's an interesting proposal. With all due respect, I'm not sure the timing is quite right.", "É uma proposta interessante. Com todo o respeito, não tenho certeza de que o prazo seja o mais adequado.", "Es una propuesta interesante. Con el debido respeto, no estoy seguro de que los plazos sean los adecuados."],
  ["Mr Hughes", "Oh? Why's that?", "Ah, é? Por quê?", "¿Ah, sí? ¿Por qué?"],
  ["Tomás", "Well, June is when our biggest client places its annual order. Moving everything then would be a bit of a problem.", "Bem, junho é quando o nosso maior cliente faz o pedido anual. Mudar tudo nessa época seria um pouco problemático.", "Bueno, en junio es cuando nuestro mayor cliente hace su pedido anual. Trasladarlo todo entonces sería un poco problemático."],
  ["Mr Hughes", "I take your point. But the Welsh plant is ready now.", "Entendo o seu ponto. Mas a fábrica galesa está pronta agora.", "Entiendo lo que dice. Pero la planta galesa ya está lista."],
  ["Tomás", "I see it slightly differently. Wouldn't it be better to move it in two stages, say September and January?", "Eu vejo de um jeito um pouco diferente. Não seria melhor transferir em duas etapas, por exemplo setembro e janeiro?", "Yo lo veo de forma algo distinta. ¿No sería mejor trasladarla en dos fases, por ejemplo en septiembre y enero?"],
  ["Mr Hughes", "Let me think about that. It's not exactly what we had in mind, but it might work.", "Deixe-me pensar sobre isso. Não é exatamente o que tínhamos em mente, mas pode funcionar.", "Déjeme pensarlo. No es exactamente lo que teníamos en mente, pero podría funcionar."],
  ["Tomás", "Couldn't we discuss the details next week, once you've had time to consider it?", "Não poderíamos discutir os detalhes na semana que vem, depois que o senhor tiver tempo de pensar?", "¿No podríamos hablar de los detalles la semana que viene, cuando haya tenido tiempo de pensarlo?"],
 ],
 cena2=[
  ["Maite", "You were very diplomatic in there. I would have just said \"No, that's a terrible idea.\"", "Você foi muito diplomático lá dentro. Eu teria simplesmente dito \"Não, é uma ideia péssima.\"", "Has estado muy diplomático ahí dentro. Yo habría dicho sin más \"No, es una idea pésima\"."],
  ["Tomás", "With British partners, that's not exactly ideal. They tend to avoid direct disagreement.", "Com parceiros britânicos, isso não é exatamente o ideal. Eles tendem a evitar discordância direta.", "Con socios británicos, eso no es precisamente lo ideal. Tienden a evitar el desacuerdo directo."],
  ["Maite", "So when he said \"Let me think about that\", did he mean yes or no?", "Então quando ele disse \"Let me think about that\", ele quis dizer sim ou não?", "Entonces, cuando dijo \"Let me think about that\", ¿quería decir sí o no?"],
  ["Tomás", "Probably \"maybe\". But \"It's not exactly what we had in mind\" usually means \"We don't like it\"!", "Provavelmente \"talvez\". Mas \"It's not exactly what we had in mind\" normalmente quer dizer \"Não gostamos\"!", "Probablemente \"quizá\". ¡Pero \"It's not exactly what we had in mind\" suele significar \"No nos gusta\"!"],
 ],
 voc=[
  ["propose", "propor", "proponer", "suggest formally"],
  ["plant", "fábrica", "planta", "a factory"],
  ["with all due respect", "com todo o respeito", "con el debido respeto", "a polite way to disagree"],
  ["timing", "momento, prazo", "plazos, momento", "when something happens"],
  ["place an order", "fazer um pedido", "hacer un pedido", "ask a company to supply something"],
  ["annual", "anual", "anual", "every year"],
  ["a bit of a problem", "um pouco problemático", "un poco problemático", "a real problem (understatement)"],
  ["I take your point", "entendo o seu ponto", "entiendo lo que dice", "I understand your argument"],
  ["slightly differently", "de um jeito um pouco diferente", "de forma algo distinta", "in a somewhat different way"],
  ["in two stages", "em duas etapas", "en dos fases", "in two parts at different times"],
  ["have in mind", "ter em mente", "tener en mente", "intend or imagine"],
  ["consider", "pensar, considerar", "pensar, considerar", "think carefully about"],
  ["diplomatic", "diplomático", "diplomático", "careful not to offend"],
  ["not exactly ideal", "não exatamente o ideal", "no precisamente lo ideal", "bad (understatement)"],
  ["tend to", "tender a", "tender a", "usually do"],
  ["direct", "direto", "directo", "saying exactly what you think"],
 ],
 gram=dict(
  pt="<b>Discordar com tato</b><br>• <i>I'm not sure that's quite right. · I see it slightly differently. · With all due respect, … · I take your point, but… · That's true to some extent, but…</i><br>• Suavizadores: <i>quite, slightly, a little, a bit, perhaps, I'm afraid</i>" + HR +
     "<b>Perguntas negativas para sugerir</b><br>• <i>Wouldn't it be better to move it in two stages? · Couldn't we discuss the details next week? · Shouldn't we wait?</i>" + HR +
     "<b>Understatement (atenuação)</b><br>• <i>a bit of a problem</i> (um problemão) · <i>not exactly ideal</i> (ruim) · <i>not quite what we had in mind</i> (não gostamos) · <i>slightly disappointing</i> (decepcionante)" + HR +
     "<b>Ganhar tempo</b><br>• <i>That's an interesting point / proposal. · Let me think about that. · I'll need to look into it.</i>",
  es="<b>Discrepar con tacto</b><br>• <i>I'm not sure that's quite right. · I see it slightly differently. · With all due respect, … · I take your point, but… · That's true to some extent, but…</i><br>• Suavizadores: <i>quite, slightly, a little, a bit, perhaps, I'm afraid</i>" + HR +
     "<b>Preguntas negativas para sugerir</b><br>• <i>Wouldn't it be better to move it in two stages? · Couldn't we discuss the details next week? · Shouldn't we wait?</i>" + HR +
     "<b>Understatement (atenuación)</b><br>• <i>a bit of a problem</i> (un problemón) · <i>not exactly ideal</i> (malo) · <i>not quite what we had in mind</i> (no nos gusta) · <i>slightly disappointing</i> (decepcionante)" + HR +
     "<b>Ganar tiempo</b><br>• <i>That's an interesting point / proposal. · Let me think about that. · I'll need to look into it.</i>",
  en="<i>I'm not sure that's quite right · I see it slightly differently · With all due respect · I take your point, but</i>" + HR +
     "<i>Wouldn't it be better to…? · Couldn't we…?</i>" + HR +
     "<i>a bit of a problem · not exactly ideal · not quite what we had in mind</i>" + HR +
     "<i>That's an interesting point · Let me think about that</i>",
 ),
 leitura=dict(
  tit="What the British say — and what they really mean",
  texto="For many people who learn English as a second language, the most challenging part of working with British colleagues is not their accent or their vocabulary. It is the gap between what they say and what they actually mean.\nBritish professional culture places a high value on politeness and on avoiding open conflict. As a result, criticism and disagreement are often expressed indirectly. A British manager who describes a proposal as \"interesting\" may be thinking that it is unworkable. \"I'll bear it in mind\" frequently means that nothing will be done. And \"With all due respect\" usually signals that the speaker is about to disagree strongly.\nUnderstatement is another common feature. A serious problem may be described as \"a bit of a challenge\", and a disastrous result as \"not ideal\". Conversely, criticism can be wrapped in praise: \"That's a very brave proposal\" may be a polite way of saying that it is risky or foolish.\nThis indirect style can cause real misunderstandings. Speakers from cultures that value directness — the Netherlands, Germany or Israel, for instance — sometimes leave meetings with British partners convinced that their ideas have been accepted, only to discover later that they were politely rejected. Some Spanish and Brazilian professionals, by contrast, find the indirectness familiar, although they may express disagreement more emotionally.\nNone of this means that British communication is dishonest. Within the culture, the codes are widely understood. The challenge for outsiders is to learn to read between the lines — and, when in doubt, to ask a clarifying question such as \"Just to be sure I understand, would you prefer that we change the plan?\"",
  perguntas=[
   ["What is the most challenging part of working with British colleagues, according to the text?", "the gap between what they say and what they mean", ["the gap between what they say and what they mean", "their accent", "their vocabulary"]],
   ["What does \"I'll bear it in mind\" frequently mean?", "Nothing will be done.", ["Nothing will be done.", "It will be done immediately.", "It is a great idea."]],
   ["What may \"That's a very brave proposal\" mean?", "It is risky or foolish.", ["It is risky or foolish.", "It is excellent.", "It was written by a soldier."]],
   ["Which speakers may misunderstand British indirectness?", "speakers from cultures that value directness", ["speakers from cultures that value directness", "only Spanish speakers", "only native English speakers"]],
   ["What does the text advise when in doubt?", "ask a clarifying question", ["ask a clarifying question", "leave the meeting", "agree with everything"]],
  ],
  glossario=[["unworkable", "inviável", "inviable", "not possible to put into practice"], ["bear in mind", "levar em conta", "tener en cuenta", "remember and consider"], ["conversely", "inversamente", "a la inversa", "in the opposite way"], ["wrap", "envolver", "envolver", "cover completely"], ["read between the lines", "ler nas entrelinhas", "leer entre líneas", "understand the hidden meaning"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um e-mail (cerca de 120 palavras) para um parceiro de negócios discordando de uma proposta com tato. Use pelo menos dois suavizadores, uma pergunta negativa para sugerir, um understatement e uma expressão para manter a porta aberta.",
   es="Escribe un correo (unas 120 palabras) a un socio comercial discrepando de una propuesta con tacto. Usa al menos dos suavizadores, una pregunta negativa para sugerir, un understatement y una expresión para dejar la puerta abierta.",
   en="Write an email (about 120 words) to a business partner disagreeing tactfully with a proposal. Use at least two softeners, one negative question to make a suggestion, one understatement and one expression to keep the door open."),
  min=110, usar=["Thank you for", "interesting", "I'm not sure", "slightly", "a bit of a", "Wouldn't it be better to", "I take your point", "Best regards"],
  modelo="Dear Mr Hughes,\nThank you for sending the revised plan for the move to Wales. It is a very interesting proposal, and I appreciate the work your team has put into it.\nHowever, I'm not sure the proposed timetable is quite realistic. June is our busiest month, and moving the whole production line then could be a bit of a risk for our main client.\nI take your point that the Welsh plant is ready now. Even so, I see the priorities slightly differently. Wouldn't it be better to start with a smaller pilot line in September and move the rest in January?\nI would be very happy to discuss this further whenever it suits you.\nBest regards,\nTomás Ribeiro",
  dicas=dict(pt="Dear… · Thank you for sending… It is a very interesting… · However, I'm not sure… is quite… · …could be a bit of a… · I take your point that… · Even so, I see… slightly differently · Wouldn't it be better to…? · I would be very happy to discuss this further… · Best regards", es="Dear… · Thank you for sending… It is a very interesting… · However, I'm not sure… is quite… · …could be a bit of a… · I take your point that… · Even so, I see… slightly differently · Wouldn't it be better to…? · I would be very happy to discuss this further… · Best regards", en="Dear… · Thank you for sending… It is a very interesting… · However, I'm not sure… is quite… · …could be a bit of a… · I take your point that… · Even so, I see… slightly differently · Wouldn't it be better to…? · I would be very happy to discuss this further… · Best regards"),
 ),
 ex=[
  ["We propose moving the whole production to our ___ in Wales.", "plant", ["plant", "planet", "plan"]],
  ["With all ___ respect, I'm not sure the timing is right.", "due", ["due", "dew", "do"]],
  ["I'm not sure the ___ is quite right.", "timing", ["timing", "time of", "timer"]],
  ["June is when our biggest client ___ its annual order.", "places", ["places", "puts on", "makes up"]],
  ["Moving everything then would be a bit ___ a problem.", "of", ["of", "from", "for"]],
  ["I ___ your point.", "take", ["take", "make", "get of"]],
  ["I see it ___ differently.", "slightly", ["slightly", "slight", "slighter"]],
  ["___ it be better to move it in two stages?", "Wouldn't", ["Wouldn't", "Won't", "Didn't"]],
  ["It's not exactly what we had in ___.", "mind", ["mind", "mine", "head of"]],
  ["___ we discuss the details next week?", "Couldn't", ["Couldn't", "Can't we", "Mustn't"]],
  ["You were very ___ in there.", "diplomatic", ["diplomatic", "diploma", "democratic"]],
  ["They ___ to avoid direct disagreement.", "tend", ["tend", "tent", "attend"]],
 ],
 ex2=[
  ["With British partners, that's not ___ ideal.", "exactly", ["exactly", "exact", "exactness"]],
  ["That's true to some ___, but I disagree with your conclusion.", "extent", ["extent", "extend", "extant"]],
  ["The weather in Wales was slightly ___ — it rained every day.", "disappointing", ["disappointing", "disappointed", "disappoint"]],
  ["I'll need to look ___ it before I can give you an answer.", "into", ["into", "after", "for"]],
  ["Shouldn't we ___ for the final figures before deciding?", "wait", ["wait", "waiting", "to wait"]],
  ["I'll bear your suggestion in ___.", "mind", ["mind", "head", "memory"]],
  ["Our partners in Cardiff ___ to prefer email to phone calls.", "tend", ["tend", "trend", "attend"]],
  ["I'm afraid I see it a ___ differently.", "little", ["little", "few", "less"]],
 ],
 falar=[
  ["That's an interesting proposal.", "É uma proposta interessante.", "Es una propuesta interesante."],
  ["With all due respect, I'm not sure the timing is quite right.", "Com todo o respeito, não tenho certeza de que o prazo seja o mais adequado.", "Con el debido respeto, no estoy seguro de que los plazos sean los adecuados."],
  ["Moving everything then would be a bit of a problem.", "Mudar tudo nessa época seria um pouco problemático.", "Trasladarlo todo entonces sería un poco problemático."],
  ["I take your point.", "Entendo o seu ponto.", "Entiendo lo que dice."],
  ["I see it slightly differently.", "Eu vejo de um jeito um pouco diferente.", "Yo lo veo de forma algo distinta."],
  ["Wouldn't it be better to move it in two stages?", "Não seria melhor transferir em duas etapas?", "¿No sería mejor trasladarla en dos fases?"],
  ["Let me think about that.", "Deixe-me pensar sobre isso.", "Déjeme pensarlo."],
  ["It's not exactly what we had in mind.", "Não é exatamente o que tínhamos em mente.", "No es exactamente lo que teníamos en mente."],
  ["Couldn't we discuss the details next week?", "Não poderíamos discutir os detalhes na semana que vem?", "¿No podríamos hablar de los detalles la semana que viene?"],
  ["They tend to avoid direct disagreement.", "Eles tendem a evitar discordância direta.", "Tienden a evitar el desacuerdo directo."],
 ],
 trans=[
  ["neg", "Mr Hughes accepted the proposal immediately.", ["Mr Hughes didn't accept the proposal immediately.", "Mr Hughes did not accept the proposal immediately."]],
  ["perg", "The Welsh plant is ready now.", ["Is the Welsh plant ready now?"]],
  ["sujeito", "Mr Hughes tends to avoid direct disagreement.", ["Many British managers tend to avoid direct disagreement."], "Many British managers"],
  ["corrigir", "With all the due respect, I disagree.", ["With all due respect, I disagree."]],
  ["corrigir", "Wouldn't be better to move it in two stages?", ["Wouldn't it be better to move it in two stages?"]],
  ["corrigir", "I take your point, so I see it slightly differently.", ["I take your point, but I see it slightly differently."]],
  ["corrigir", "No, that's a terrible idea. (diplomatic)", ["I'm not sure that's quite the right idea.", "That's not exactly what we had in mind."]],
  ["completar", "(…a fábrica no País de Gales) …the ___ in Wales", ["plant"]],
  ["completar", "(…o pedido anual do cliente) …the client's annual ___", ["order"]],
  ["completar", "(…em duas etapas) …in two ___", ["stages"]],
 ],
))

L.append(dict(
 id=1252, tit="Break the ice, bite your tongue and call a spade a spade: idioms of communication", pt="Expressões idiomáticas da comunicação: break the ice, beat about the bush, get to the point, call a spade a spade, bite your tongue, put your foot in it, read between the lines, be on the same page, get the wrong end of the stick, talk at cross purposes, get your wires crossed, and hit it off", es="Expresiones idiomáticas de la comunicación: break the ice, beat about the bush, get to the point, call a spade a spade, bite your tongue, put your foot in it, read between the lines, be on the same page, get the wrong end of the stick, talk at cross purposes, get your wires crossed, y hit it off", en="Idioms of communication: break the ice, beat about the bush, get to the point, call a spade a spade, bite your tongue, put your foot in it, read between the lines, be on the same page, get the wrong end of the stick, talk at cross purposes, get your wires crossed, and hit it off",
 cenas=[dict(pt="O jantar com os clientes alemães", es="La cena con los clientes alemanes", en="Dinner with the German clients"), dict(pt="Um mal-entendido", es="Un malentendido", en="A misunderstanding")],
 dlg=[
  ["Maite", "The dinner with the German clients was a bit awkward at first. Nobody knew how to break the ice.", "O jantar com os clientes alemães foi um pouco constrangedor no início. Ninguém sabia como quebrar o gelo.", "La cena con los clientes alemanes fue un poco incómoda al principio. Nadie sabía cómo romper el hielo."],
  ["Tomás", "And then Iker put his foot in it, asking Mr Weber whether his company was about to go bankrupt.", "E aí o Iker deu uma mancada, perguntando ao senhor Weber se a empresa dele estava prestes a falir.", "Y luego Iker metió la pata preguntándole al señor Weber si su empresa estaba a punto de quebrar."],
  ["Maite", "I had to bite my tongue. I wanted to kick him under the table!", "Eu tive que morder a língua. Queria chutá-lo por baixo da mesa!", "Tuve que morderme la lengua. ¡Quería darle una patada por debajo de la mesa!"],
  ["Tomás", "Surprisingly, Mr Weber didn't mind. He prefers people who call a spade a spade.", "Surpreendentemente, o senhor Weber não se importou. Ele prefere pessoas que dizem as coisas como são.", "Sorprendentemente, al señor Weber no le importó. Prefiere a la gente que llama a las cosas por su nombre."],
  ["Maite", "That's true. He hates it when people beat about the bush.", "É verdade. Ele detesta quando as pessoas fazem rodeios.", "Es verdad. Odia que la gente se ande con rodeos."],
  ["Tomás", "In the end, he and Iker really hit it off. They talked about football for an hour.", "No fim, ele e o Iker se deram muito bem. Conversaram sobre futebol por uma hora.", "Al final, él e Iker congeniaron de maravilla. Estuvieron una hora hablando de fútbol."],
  ["Maite", "And did we get to the point? The contract, I mean?", "E chegamos ao ponto? O contrato, quero dizer?", "¿Y fuimos al grano? Con lo del contrato, quiero decir."],
  ["Tomás", "Over dessert. I think we're finally on the same page about prices.", "Na sobremesa. Acho que finalmente estamos em sintonia sobre os preços.", "En el postre. Creo que por fin estamos en la misma onda con los precios."],
 ],
 cena2=[
  ["Iker", "Maite, why did you send the report to Mr Weber? I said I'd send it!", "Maite, por que você mandou o relatório para o senhor Weber? Eu disse que mandaria!", "Maite, ¿por qué le enviaste el informe al señor Weber? ¡Dije que lo enviaba yo!"],
  ["Maite", "I thought you said you wanted me to do it. We must have got our wires crossed.", "Achei que você tinha dito que queria que eu fizesse. A gente deve ter se desentendido.", "Pensé que habías dicho que querías que lo hiciera yo. Debe de haber habido un malentendido."],
  ["Iker", "No, you got the wrong end of the stick. I said I wanted you to check it, not send it.", "Não, você entendeu tudo errado. Eu disse que queria que você revisasse, não que enviasse.", "No, lo entendiste al revés. Dije que quería que lo revisaras, no que lo enviaras."],
  ["Maite", "We were talking at cross purposes, then. Sorry! Next time, put it in writing.", "Então estávamos falando de coisas diferentes. Desculpa! Da próxima vez, coloque por escrito.", "Entonces estábamos hablando de cosas distintas. ¡Perdona! La próxima vez, ponlo por escrito."],
 ],
 voc=[
  ["awkward", "constrangedor", "incómodo", "uncomfortable, embarrassing"],
  ["break the ice", "quebrar o gelo", "romper el hielo", "make people feel relaxed at the start"],
  ["put your foot in it", "dar uma mancada", "meter la pata", "say something embarrassing by mistake"],
  ["go bankrupt", "falir", "quebrar", "lose all your money as a company"],
  ["bite your tongue", "morder a língua", "morderse la lengua", "stop yourself from saying something"],
  ["kick", "chutar", "dar una patada", "hit with your foot"],
  ["call a spade a spade", "dizer as coisas como são", "llamar a las cosas por su nombre", "speak directly and honestly"],
  ["beat about the bush", "fazer rodeios", "andarse con rodeos", "avoid saying something directly"],
  ["hit it off", "se dar bem", "congeniar", "like each other immediately"],
  ["get to the point", "ir direto ao ponto", "ir al grano", "talk about the important thing"],
  ["dessert", "sobremesa", "postre", "sweet food at the end of a meal"],
  ["be on the same page", "estar em sintonia", "estar en la misma onda", "agree, understand each other"],
  ["get your wires crossed", "se desentender", "haber un malentendido", "misunderstand each other"],
  ["get the wrong end of the stick", "entender tudo errado", "entenderlo al revés", "misunderstand completely"],
  ["talk at cross purposes", "falar de coisas diferentes", "hablar de cosas distintas", "misunderstand because you mean different things"],
  ["put it in writing", "colocar por escrito", "ponerlo por escrito", "write it down"],
 ],
 gram=dict(
  pt="<b>Começar e se relacionar</b><br>• <i>break the ice</i> (quebrar o gelo) · <i>hit it off (with sb)</i> (se dar bem) · <i>get off on the wrong foot</i> (começar mal)" + HR +
     "<b>Ser direto ou indireto</b><br>• <i>get to the point</i> · <i>call a spade a spade</i> · <i>not mince your words</i> (não medir palavras)<br>• <i>beat about the bush</i> (fazer rodeios) · <i>read between the lines</i>" + HR +
     "<b>Erros e cuidado</b><br>• <i>put your foot in it</i> (mancada) · <i>bite your tongue</i> (segurar a língua) · <i>say the wrong thing</i>" + HR +
     "<b>Mal-entendidos</b><br>• <i>get your wires crossed · get the wrong end of the stick · talk at cross purposes</i><br>• Contrário: <i>be on the same page · see eye to eye</i><br>• As expressões são fixas: ✘ <i>break the ices</i>, ✘ <i>beat around the bushes</i> (o americano diz <i>beat around the bush</i>)",
  es="<b>Empezar y relacionarse</b><br>• <i>break the ice</i> (romper el hielo) · <i>hit it off (with sb)</i> (congeniar) · <i>get off on the wrong foot</i> (empezar con mal pie)" + HR +
     "<b>Ser directo o indirecto</b><br>• <i>get to the point</i> · <i>call a spade a spade</i> · <i>not mince your words</i> (no tener pelos en la lengua)<br>• <i>beat about the bush</i> (andarse con rodeos) · <i>read between the lines</i>" + HR +
     "<b>Errores y prudencia</b><br>• <i>put your foot in it</i> (meter la pata) · <i>bite your tongue</i> (morderse la lengua) · <i>say the wrong thing</i>" + HR +
     "<b>Malentendidos</b><br>• <i>get your wires crossed · get the wrong end of the stick · talk at cross purposes</i><br>• Lo contrario: <i>be on the same page · see eye to eye</i><br>• Las expresiones son fijas: ✘ <i>break the ices</i>, ✘ <i>beat around the bushes</i> (en EE. UU. se dice <i>beat around the bush</i>)",
  en="<i>break the ice · hit it off · get off on the wrong foot</i>" + HR +
     "<i>get to the point · call a spade a spade · not mince your words · beat about the bush</i>" + HR +
     "<i>put your foot in it · bite your tongue</i>" + HR +
     "<i>get your wires crossed · the wrong end of the stick · at cross purposes · on the same page · see eye to eye</i>",
 ),
 leitura=dict(
  tit="Direct or indirect? A guide to business cultures",
  texto="Few things cause more friction in international business than differences in how directly people communicate. What one culture regards as admirable honesty, another may see as shocking rudeness.\nAt one end of the spectrum are cultures such as the Netherlands, Germany and Israel, where people tend to call a spade a spade. Dutch managers are famous for giving negative feedback openly, even in front of colleagues, and they rarely soften it. For them, beating about the bush wastes time and can even seem dishonest.\nAt the other end are cultures such as Japan, Indonesia and, to a lesser extent, Britain, where maintaining harmony is a priority. In Japan, a direct \"no\" is often avoided altogether; instead, a business partner may say that a proposal is \"very difficult\" or promise to \"consider it\". Foreigners who cannot read between the lines may leave the meeting believing they have reached an agreement.\nMany other cultures sit somewhere in the middle. Spanish and Brazilian professionals, for example, can be quite direct in expressing opinions, yet they often prefer to build a personal relationship before getting to the point. In these countries, a business lunch may last two hours, with the contract mentioned only over coffee.\nWhen people from different styles meet, misunderstandings are almost inevitable. A Dutch engineer may put her foot in it by criticising a Japanese colleague's plan in a meeting, while the Japanese colleague may think the Dutch engineer has deliberately humiliated him.\nThe solution, experts suggest, is not to abandon one's own style, but to become aware of it. Simply saying \"In my culture, we tend to be quite direct — please don't take it personally\" can help everyone get on the same page.",
  perguntas=[
   ["What causes friction in international business, according to the text?", "differences in how directly people communicate", ["differences in how directly people communicate", "different currencies", "long meetings"]],
   ["How do Dutch managers usually give negative feedback?", "openly, without softening it", ["openly, without softening it", "only in writing", "never"]],
   ["What might a Japanese partner say instead of a direct \"no\"?", "that a proposal is \"very difficult\"", ["that a proposal is \"very difficult\"", "\"absolutely not\"", "nothing at all"]],
   ["What do Spanish and Brazilian professionals often prefer?", "to build a personal relationship first", ["to build a personal relationship first", "to sign contracts immediately", "to avoid lunch"]],
   ["What solution do experts suggest?", "becoming aware of your own style", ["becoming aware of your own style", "abandoning your own style", "avoiding international work"]],
  ],
  glossario=[["friction", "atrito", "fricción", "disagreement, tension"], ["spectrum", "espectro", "espectro", "a range between two extremes"], ["harmony", "harmonia", "armonía", "peaceful agreement"], ["humiliate", "humilhar", "humillar", "make someone feel ashamed"], ["take it personally", "levar para o lado pessoal", "tomárselo como algo personal", "feel personally offended"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Conte (cerca de 130 palavras) uma situação real ou inventada de mal-entendido ou constrangimento com pessoas de outra cultura. Use pelo menos sete expressões idiomáticas da lição.",
   es="Cuenta (unas 130 palabras) una situación real o inventada de malentendido o situación incómoda con personas de otra cultura. Usa al menos siete expresiones idiomáticas de la lección.",
   en="Describe (about 130 words) a real or invented situation involving a misunderstanding or awkward moment with people from another culture. Use at least seven idioms from the lesson."),
  min=120, usar=["break the ice", "put my foot in it", "bite my tongue", "get the wrong end of the stick", "beat about the bush", "get to the point", "hit it off", "on the same page"],
  modelo="When I first moved to Navarra, I was invited to a dinner at a txoko with my neighbours. I didn't know anyone, so I tried to break the ice by talking about football. Unfortunately, I put my foot in it immediately: I praised Real Madrid in a room full of Osasuna fans!\nThere was a long silence. I wanted to explain, but I decided to bite my tongue. Then an old man laughed and said I had clearly managed to get the wrong end of the stick about local football.\nLater, I learned that my neighbours don't beat about the bush. If they don't like something, they tell you. I actually prefer people who get to the point.\nBy the end of the night, the old man and I really hit it off. Now we're on the same page — at least about food!",
  dicas=dict(pt="When I first…, I was invited to… · I didn't know anyone, so I tried to break the ice by… · Unfortunately, I put my foot in it immediately: … · I wanted to…, but I decided to bite my tongue · … I had clearly got the wrong end of the stick about… · Later, I learned that… don't beat about the bush · I actually prefer people who get to the point · By the end…, … really hit it off · Now we're on the same page…", es="When I first…, I was invited to… · I didn't know anyone, so I tried to break the ice by… · Unfortunately, I put my foot in it immediately: … · I wanted to…, but I decided to bite my tongue · … I had clearly got the wrong end of the stick about… · Later, I learned that… don't beat about the bush · I actually prefer people who get to the point · By the end…, … really hit it off · Now we're on the same page…", en="When I first…, I was invited to… · I didn't know anyone, so I tried to break the ice by… · Unfortunately, I put my foot in it immediately: … · I wanted to…, but I decided to bite my tongue · … I had clearly got the wrong end of the stick about… · Later, I learned that… don't beat about the bush · I actually prefer people who get to the point · By the end…, … really hit it off · Now we're on the same page…"),
 ),
 ex=[
  ["The dinner with the German clients was a bit ___ at first.", "awkward", ["awkward", "awkwardly", "awake"]],
  ["Nobody knew how to break the ___.", "ice", ["ice", "ices", "eyes"]],
  ["Then Iker put his ___ in it.", "foot", ["foot", "feet", "hand"]],
  ["I had to bite my ___.", "tongue", ["tongue", "tone", "teeth"]],
  ["He prefers people who call a spade a ___.", "spade", ["spade", "spoon", "spice"]],
  ["He hates it when people beat about the ___.", "bush", ["bush", "bus", "brush"]],
  ["In the end, he and Iker really hit it ___.", "off", ["off", "on", "up"]],
  ["And did we get to the ___?", "point", ["point", "paint", "pint"]],
  ["We're finally on the same ___ about prices.", "page", ["page", "pace", "place"]],
  ["We must have got our wires ___.", "crossed", ["crossed", "cross", "crossing"]],
  ["You got the wrong end of the ___.", "stick", ["stick", "stock", "stack"]],
  ["We were talking at cross ___, then.", "purposes", ["purposes", "proposals", "purpose of"]],
 ],
 ex2=[
  ["Next time, put it in ___.", "writing", ["writing", "written", "write"]],
  ["Foreigners who can't read between the ___ may misunderstand.", "lines", ["lines", "lies", "links"]],
  ["Amaia and her new manager got off on the wrong ___.", "foot", ["foot", "leg", "hand"]],
  ["My grandmother doesn't mince her ___ — she says exactly what she thinks.", "words", ["words", "worlds", "word of"]],
  ["Xabier and I don't always see eye to ___.", "eye", ["eye", "eyes", "ear"]],
  ["The company was about to go ___.", "bankrupt", ["bankrupt", "bank", "bankruptcy"]],
  ["Please don't take it ___ — I just disagree with the plan.", "personally", ["personally", "personal", "person"]],
  ["Let's stop beating about the bush and get to the ___.", "point", ["point", "end", "top"]],
 ],
 falar=[
  ["Nobody knew how to break the ice.", "Ninguém sabia como quebrar o gelo.", "Nadie sabía cómo romper el hielo."],
  ["Then Iker put his foot in it.", "E aí o Iker deu uma mancada.", "Y luego Iker metió la pata."],
  ["I had to bite my tongue.", "Eu tive que morder a língua.", "Tuve que morderme la lengua."],
  ["He prefers people who call a spade a spade.", "Ele prefere pessoas que dizem as coisas como são.", "Prefiere a la gente que llama a las cosas por su nombre."],
  ["He hates it when people beat about the bush.", "Ele detesta quando as pessoas fazem rodeios.", "Odia que la gente se ande con rodeos."],
  ["He and Iker really hit it off.", "Ele e o Iker se deram muito bem.", "Él e Iker congeniaron de maravilla."],
  ["I think we're finally on the same page about prices.", "Acho que finalmente estamos em sintonia sobre os preços.", "Creo que por fin estamos en la misma onda con los precios."],
  ["We must have got our wires crossed.", "A gente deve ter se desentendido.", "Debe de haber habido un malentendido."],
  ["You got the wrong end of the stick.", "Você entendeu tudo errado.", "Lo entendiste al revés."],
  ["We were talking at cross purposes, then.", "Então estávamos falando de coisas diferentes.", "Entonces estábamos hablando de cosas distintas."],
 ],
 trans=[
  ["neg", "Iker put his foot in it.", ["Iker didn't put his foot in it.", "Iker did not put his foot in it."]],
  ["perg", "Mr Weber and Iker hit it off.", ["Did Mr Weber and Iker hit it off?"]],
  ["sujeito", "Maite had to bite her tongue.", ["Everyone at the table had to bite their tongue."], "Everyone at the table"],
  ["corrigir", "Nobody knew how to break the ices.", ["Nobody knew how to break the ice."]],
  ["corrigir", "He hates when people beat about the bushes.", ["He hates it when people beat about the bush."]],
  ["corrigir", "You got the wrong side of the stick.", ["You got the wrong end of the stick."]],
  ["corrigir", "We are finally in the same page.", ["We are finally on the same page."]],
  ["completar", "(…a sobremesa do jantar) …the dinner's ___", ["dessert"]],
  ["completar", "(…os clientes alemães) …the German ___", ["clients"]],
  ["completar", "(…colocar o pedido por escrito) …put the request in ___", ["writing"]],
 ],
))

L.append(dict(
 id=1253, tit="It's considered rude to arrive on time: reporting cultural norms", pt="Falar de normas culturais: it is considered / regarded / seen as + adjetivo, be expected to / be supposed to, it is customary to, it's the done thing / it's not the done thing, people tend to / are inclined to, would (hábito: People would…), e passivas impessoais (It is generally accepted that…)", es="Hablar de normas culturales: it is considered / regarded / seen as + adjetivo, be expected to / be supposed to, it is customary to, it's the done thing / it's not the done thing, people tend to / are inclined to, would (hábito), y pasivas impersonales (It is generally accepted that…)", en="Talking about cultural norms: it is considered / regarded / seen as + adjective, be expected to / be supposed to, it is customary to, it's (not) the done thing, people tend to / are inclined to, would (habit), and impersonal passives (It is generally accepted that…)",
 cenas=[dict(pt="O convite para jantar", es="La invitación a cenar", en="The dinner invitation"), dict(pt="Presentes e etiqueta", es="Regalos y etiqueta", en="Gifts and etiquette")],
 dlg=[
  ["Tomás", "Iratxe, I've been invited to dinner at Mr Weber's house in Munich. What time should I arrive?", "Iratxe, fui convidado para jantar na casa do senhor Weber em Munique. A que horas devo chegar?", "Iratxe, me han invitado a cenar a casa del señor Weber en Múnich. ¿A qué hora debería llegar?"],
  ["Iratxe", "Exactly on time. In Germany, being late is considered quite rude.", "Exatamente na hora. Na Alemanha, chegar atrasado é considerado bastante grosseiro.", "Exactamente a la hora. En Alemania, llegar tarde se considera bastante maleducado."],
  ["Tomás", "That's the opposite of Brazil. In São Paulo, it's almost regarded as rude to arrive on time!", "É o contrário do Brasil. Em São Paulo, chegar na hora é quase visto como falta de educação!", "Es lo contrario de Brasil. ¡En São Paulo casi se considera de mala educación llegar puntual!"],
  ["Iratxe", "Really? So guests are expected to be late?", "Sério? Então espera-se que os convidados se atrasem?", "¿En serio? ¿O sea que se espera que los invitados lleguen tarde?"],
  ["Tomás", "Not expected, but it's the done thing to arrive thirty minutes after the time on the invitation.", "Não é exigido, mas é costume chegar trinta minutos depois do horário do convite.", "No es que se espere, pero lo habitual es llegar treinta minutos después de la hora de la invitación."],
  ["Iratxe", "In Spain we tend to be relaxed too, but not that relaxed!", "Na Espanha também tendemos a ser tranquilos, mas não tanto assim!", "En España también solemos ser relajados, ¡pero no tanto!"],
  ["Tomás", "What about shoes? Am I supposed to take them off?", "E os sapatos? Devo tirá-los?", "¿Y los zapatos? ¿Se supone que me los tengo que quitar?"],
  ["Iratxe", "It's customary in many German homes, yes. They'll probably offer you slippers.", "É costume em muitas casas alemãs, sim. Provavelmente vão te oferecer chinelos.", "Es costumbre en muchas casas alemanas, sí. Seguramente te ofrecerán unas zapatillas."],
 ],
 cena2=[
  ["Tomás", "Should I bring a gift? In Brazil, people would always take something to the host.", "Devo levar um presente? No Brasil, as pessoas sempre levavam algo para o anfitrião.", "¿Debería llevar un regalo? En Brasil, la gente siempre le llevaba algo al anfitrión."],
  ["Iratxe", "Flowers or wine are generally seen as appropriate. But don't bring red roses — they're associated with romance.", "Flores ou vinho geralmente são vistos como adequados. Mas não leve rosas vermelhas — elas são associadas a romance.", "Flores o vino suelen considerarse adecuados. Pero no lleves rosas rojas: se asocian con el romance."],
  ["Tomás", "Good to know! And is it the done thing to open the gift immediately?", "Bom saber! E é costume abrir o presente imediatamente?", "¡Bueno saberlo! ¿Y es costumbre abrir el regalo enseguida?"],
  ["Iratxe", "In Germany, yes. In some Asian countries, it's not the done thing at all.", "Na Alemanha, sim. Em alguns países asiáticos, não é nada usual.", "En Alemania, sí. En algunos países asiáticos, no se hace en absoluto."],
 ],
 voc=[
  ["be invited to", "ser convidado para", "ser invitado a", "be asked to come to"],
  ["on time", "na hora", "puntual", "at the correct time"],
  ["be considered", "ser considerado", "considerarse", "be thought of as"],
  ["rude", "grosseiro, mal-educado", "maleducado", "not polite"],
  ["the opposite", "o contrário", "lo contrario", "completely different"],
  ["be regarded as", "ser visto como", "considerarse", "be considered"],
  ["guest", "convidado", "invitado", "a person invited to your home"],
  ["the done thing", "o costume, o usual", "lo que se hace, lo habitual", "socially correct behaviour"],
  ["invitation", "convite", "invitación", "a request to come to an event"],
  ["relaxed", "tranquilo", "relajado", "calm, not strict"],
  ["take off", "tirar (roupa, sapatos)", "quitarse", "remove clothes or shoes"],
  ["customary", "costumeiro, de costume", "habitual, de costumbre", "usual in a culture"],
  ["slippers", "chinelos, pantufas", "zapatillas de casa", "soft shoes for indoors"],
  ["host", "anfitrião", "anfitrión", "the person who invites guests"],
  ["appropriate", "adequado", "adecuado", "suitable"],
  ["be associated with", "ser associado a", "asociarse con", "be connected with"],
 ],
 gram=dict(
  pt="<b>Descrever o que é visto como certo ou errado</b><br>• <i>It is considered / regarded as / seen as + adjetivo + to-infinitivo</i>: <i>It's regarded as rude to arrive on time.</i><br>• <i>-ing como sujeito</i>: <i>Being late is considered rude.</i><br>• <i>X is associated with Y</i>: <i>Red roses are associated with romance.</i>" + HR +
     "<b>Expectativas e costumes</b><br>• <i>be expected to · be supposed to · it is customary to · it's (not) the done thing to</i><br>• <i>Am I supposed to take my shoes off? · It's customary in many German homes.</i>" + HR +
     "<b>Tendências</b><br>• <i>people tend to / are inclined to / generally / on the whole</i><br>• <i>would</i> para hábitos no passado: <i>People would always take something to the host.</i>" + HR +
     "<b>Passivas impessoais</b><br>• <i>It is generally accepted / believed / thought that… · Gifts are generally seen as appropriate.</i>",
  es="<b>Describir lo que se considera correcto o incorrecto</b><br>• <i>It is considered / regarded as / seen as + adjetivo + to-infinitivo</i>: <i>It's regarded as rude to arrive on time.</i><br>• <i>-ing como sujeto</i>: <i>Being late is considered rude.</i><br>• <i>X is associated with Y</i>: <i>Red roses are associated with romance.</i>" + HR +
     "<b>Expectativas y costumbres</b><br>• <i>be expected to · be supposed to · it is customary to · it's (not) the done thing to</i><br>• <i>Am I supposed to take my shoes off? · It's customary in many German homes.</i>" + HR +
     "<b>Tendencias</b><br>• <i>people tend to / are inclined to / generally / on the whole</i><br>• <i>would</i> para hábitos del pasado: <i>People would always take something to the host.</i>" + HR +
     "<b>Pasivas impersonales</b><br>• <i>It is generally accepted / believed / thought that… · Gifts are generally seen as appropriate.</i>",
  en="<i>It's considered / regarded as rude to… · Being late is considered rude · associated with</i>" + HR +
     "<i>be expected to · be supposed to · customary · the done thing</i>" + HR +
     "<i>tend to · are inclined to · on the whole · People would always…</i>" + HR +
     "<i>It is generally accepted that… · seen as appropriate</i>",
 ),
 leitura=dict(
  tit="Time, cultures and the art of being punctual",
  texto="Few cultural differences cause as much confusion as attitudes to time. In some countries, a meeting arranged for ten o'clock is expected to start at exactly ten. In others, ten o'clock is regarded as a rough guide, and nobody is surprised if it begins at half past.\nAnthropologists often distinguish between \"monochronic\" and \"polychronic\" cultures. In monochronic cultures — Germany, Switzerland, Scandinavia and, to a large extent, the United States and Britain — time is seen as a limited resource that can be saved, spent or wasted. People tend to do one thing at a time, follow schedules carefully and consider lateness a sign of disrespect.\nIn polychronic cultures — much of Latin America, southern Europe, the Middle East and Africa — time is regarded as more flexible. Relationships are generally considered more important than schedules, and it is not unusual for people to deal with several matters at once. Interrupting a meeting to greet a friend is not seen as rude; ending a conversation abruptly in order to be on time for the next appointment might be.\nNeither approach is better than the other, but each has its costs. Monochronic cultures may be efficient, yet they can seem cold and rigid. Polychronic cultures may be warm and adaptable, yet they can frustrate visitors who are used to precise timetables.\nFor anyone working internationally, the practical lesson is simple: find out what is customary before you arrive. In Germany, being five minutes early is generally the done thing. In Brazil, arriving at a dinner party on the exact time stated may leave you helping the hosts lay the table. As always, it is better to ask than to assume.",
  perguntas=[
   ["How is time seen in monochronic cultures?", "as a limited resource", ["as a limited resource", "as completely flexible", "as unimportant"]],
   ["What is considered more important in polychronic cultures?", "relationships", ["relationships", "schedules", "money"]],
   ["What might be seen as rude in a polychronic culture?", "ending a conversation abruptly to be on time", ["ending a conversation abruptly to be on time", "greeting a friend", "arriving late"]],
   ["What is a possible cost of monochronic cultures?", "They can seem cold and rigid.", ["They can seem cold and rigid.", "They are always late.", "They have no timetables."]],
   ["What may happen if you arrive exactly on time at a Brazilian dinner party?", "You may help the hosts lay the table.", ["You may help the hosts lay the table.", "You will be refused entry.", "The dinner will be finished."]],
  ],
  glossario=[["rough guide", "referência aproximada", "referencia aproximada", "an approximate indication"], ["anthropologist", "antropólogo", "antropólogo", "a scientist who studies human cultures"], ["abruptly", "bruscamente", "bruscamente", "suddenly and unexpectedly"], ["rigid", "rígido", "rígido", "not flexible"], ["lay the table", "pôr a mesa", "poner la mesa", "put plates, knives and forks on a table"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um guia curto (cerca de 130 palavras) para um estrangeiro sobre etiqueta social no seu país ou na sua região (horários, presentes, refeições, cumprimentos). Use it is considered / regarded / seen as, be expected / supposed to, it is customary, the done thing, tend to e would para hábitos antigos.",
   es="Escribe una breve guía (unas 130 palabras) para un extranjero sobre la etiqueta social en tu país o región (horarios, regalos, comidas, saludos). Usa it is considered / regarded / seen as, be expected / supposed to, it is customary, the done thing, tend to y would para hábitos antiguos.",
   en="Write a short guide (about 130 words) for a foreigner about social etiquette in your country or region (time, gifts, meals, greetings). Use it is considered / regarded / seen as, be expected / supposed to, it is customary, the done thing, tend to and would for past habits."),
  min=120, usar=["is considered", "is regarded as", "are expected to", "It is customary to", "the done thing", "tend to", "would", "is seen as"],
  modelo="A quick guide to social life in Navarra\nGreetings: Among friends, it is customary to kiss on both cheeks, starting with the right. In business, a firm handshake is generally seen as more appropriate.\nMeals: Lunch is the main meal of the day and usually starts around two o'clock. Eating dinner before nine is regarded as quite early, and a long lunch on Sunday is seen as sacred.\nTime: People tend to be relaxed about time with friends, but in professional settings being more than ten minutes late is considered rude.\nInvitations: If you are invited to someone's home, you are expected to bring something small, such as wine or pastries. It isn't the done thing to arrive empty-handed.\nTxokos: In the past, many gastronomic societies would not allow women to cook. Today, most are open to everyone, and the atmosphere is friendly and informal.",
  dicas=dict(pt="A quick guide to… · Greetings: it is customary to… In business, … is generally seen as… · Meals: … is regarded as… · Time: people tend to…, but… is considered… · Invitations: you are expected to… It isn't the done thing to… · In the past, … would… Today, …", es="A quick guide to… · Greetings: it is customary to… In business, … is generally seen as… · Meals: … is regarded as… · Time: people tend to…, but… is considered… · Invitations: you are expected to… It isn't the done thing to… · In the past, … would… Today, …", en="A quick guide to… · Greetings: it is customary to… In business, … is generally seen as… · Meals: … is regarded as… · Time: people tend to…, but… is considered… · Invitations: you are expected to… It isn't the done thing to… · In the past, … would… Today, …"),
 ),
 ex=[
  ["I've been ___ to dinner at Mr Weber's house in Munich.", "invited", ["invited", "invite", "inviting"]],
  ["In Germany, being late is ___ quite rude.", "considered", ["considered", "consider", "considering"]],
  ["In São Paulo, it's almost ___ as rude to arrive on time!", "regarded", ["regarded", "regard", "regards"]],
  ["So guests are ___ to be late?", "expected", ["expected", "expect", "expecting"]],
  ["It's the ___ thing to arrive thirty minutes late.", "done", ["done", "did", "doing"]],
  ["…thirty minutes after the time on the ___.", "invitation", ["invitation", "invite of", "inviting"]],
  ["In Spain we tend to be ___ too.", "relaxed", ["relaxed", "relaxing", "relax"]],
  ["Am I supposed to take them ___?", "off", ["off", "out", "away"]],
  ["It's ___ in many German homes.", "customary", ["customary", "customer", "costume"]],
  ["They'll probably offer you ___.", "slippers", ["slippers", "sleepers", "slips"]],
  ["In Brazil, people would always take something to the ___.", "host", ["host", "ghost", "hostel"]],
  ["Red roses are associated ___ romance.", "with", ["with", "to", "for"]],
 ],
 ex2=[
  ["Flowers or wine are generally seen as ___.", "appropriate", ["appropriate", "appropriately", "approximate"]],
  ["In some Asian countries, it's not the done thing at ___.", "all", ["all", "least", "once"]],
  ["It is generally ___ that punctuality matters in Switzerland.", "accepted", ["accepted", "excepted", "accept"]],
  ["When Patxi was young, his family ___ eat together every Sunday.", "would", ["would", "used", "was"]],
  ["Nekane is inclined ___ arrive early to every meeting.", "to", ["to", "for", "of"]],
  ["On the ___, people in Navarra are very welcoming.", "whole", ["whole", "hole", "all"]],
  ["___ late to a business meeting is seen as unprofessional.", "Arriving", ["Arriving", "Arrive", "Arrived"]],
  ["Don't forget to help the hosts ___ the table.", "lay", ["lay", "lie", "put on"]],
 ],
 falar=[
  ["What time should I arrive?", "A que horas devo chegar?", "¿A qué hora debería llegar?"],
  ["In Germany, being late is considered quite rude.", "Na Alemanha, chegar atrasado é considerado bastante grosseiro.", "En Alemania, llegar tarde se considera bastante maleducado."],
  ["In São Paulo, it's almost regarded as rude to arrive on time!", "Em São Paulo, chegar na hora é quase visto como falta de educação!", "¡En São Paulo casi se considera de mala educación llegar puntual!"],
  ["So guests are expected to be late?", "Então espera-se que os convidados se atrasem?", "¿O sea que se espera que los invitados lleguen tarde?"],
  ["It's the done thing to arrive thirty minutes late.", "É costume chegar trinta minutos depois.", "Lo habitual es llegar treinta minutos tarde."],
  ["Am I supposed to take my shoes off?", "Devo tirar os sapatos?", "¿Se supone que me tengo que quitar los zapatos?"],
  ["It's customary in many German homes.", "É costume em muitas casas alemãs.", "Es costumbre en muchas casas alemanas."],
  ["In Brazil, people would always take something to the host.", "No Brasil, as pessoas sempre levavam algo para o anfitrião.", "En Brasil, la gente siempre le llevaba algo al anfitrión."],
  ["Flowers or wine are generally seen as appropriate.", "Flores ou vinho geralmente são vistos como adequados.", "Flores o vino suelen considerarse adecuados."],
  ["Red roses are associated with romance.", "Rosas vermelhas são associadas a romance.", "Las rosas rojas se asocian con el romance."],
 ],
 trans=[
  ["neg", "Being late is considered rude in Germany.", ["Being late isn't considered rude in Germany.", "Being late is not considered rude in Germany."]],
  ["perg", "Guests are expected to bring a gift.", ["Are guests expected to bring a gift?"]],
  ["sujeito", "Tomás is supposed to take his shoes off.", ["All the guests are supposed to take their shoes off."], "All the guests"],
  ["corrigir", "It's considered rude arrive late.", ["It's considered rude to arrive late."]],
  ["corrigir", "Red roses are associated to romance.", ["Red roses are associated with romance."]],
  ["corrigir", "It's the made thing to arrive late.", ["It's the done thing to arrive late."]],
  ["corrigir", "Arrive late is seen as unprofessional.", ["Arriving late is seen as unprofessional."]],
  ["completar", "(…o horário do convite) …the time on the ___", ["invitation"]],
  ["completar", "(…os chinelos do anfitrião) …the host's ___", ["slippers"]],
  ["completar", "(…as rosas vermelhas) …red ___", ["roses"]],
 ],
))

L.append(dict(
 id=1254, tit="Culture shock, stereotypes and fitting in: the vocabulary of living abroad", pt="Vocabulário C1 da vida no exterior: culture shock, homesick, fit in, stand out, adapt / adjust to, integrate, stereotype, generalisation, prejudice, open-minded / narrow-minded, expat, the honeymoon phase, reverse culture shock, feel like a fish out of water, e collocations (overcome culture shock, challenge a stereotype)", es="Vocabulario C1 de la vida en el extranjero: culture shock, homesick, fit in, stand out, adapt / adjust to, integrate, stereotype, generalisation, prejudice, open-minded / narrow-minded, expat, the honeymoon phase, reverse culture shock, feel like a fish out of water, y colocaciones (overcome culture shock, challenge a stereotype)", en="C1 vocabulary of living abroad: culture shock, homesick, fit in, stand out, adapt / adjust to, integrate, stereotype, generalisation, prejudice, open-minded / narrow-minded, expat, the honeymoon phase, reverse culture shock, feel like a fish out of water, and collocations (overcome culture shock, challenge a stereotype)",
 cenas=[dict(pt="Os primeiros meses", es="Los primeros meses", en="The first months"), dict(pt="Estereótipos", es="Estereotipos", en="Stereotypes")],
 dlg=[
  ["Xabier", "Tomás, how long did it take you to adjust to life in Navarra?", "Tomás, quanto tempo você levou para se adaptar à vida em Navarra?", "Tomás, ¿cuánto tardaste en adaptarte a la vida en Navarra?"],
  ["Tomás", "The first three months were wonderful — the honeymoon phase. Everything seemed new and exciting.", "Os três primeiros meses foram maravilhosos — a fase da lua de mel. Tudo parecia novo e empolgante.", "Los tres primeros meses fueron maravillosos: la fase de luna de miel. Todo parecía nuevo y emocionante."],
  ["Xabier", "And then?", "E depois?", "¿Y luego?"],
  ["Tomás", "Then the culture shock hit me. I felt like a fish out of water — the language, the food, the timetable.", "Depois veio o choque cultural. Eu me sentia como um peixe fora d'água — a língua, a comida, os horários.", "Luego me golpeó el choque cultural. Me sentía como pez fuera del agua: el idioma, la comida, los horarios."],
  ["Xabier", "Were you homesick?", "Você sentia saudade de casa?", "¿Echabas de menos tu casa?"],
  ["Tomás", "Terribly. I missed my family, my friends, even the noise of São Paulo. I didn't fit in anywhere.", "Muito. Sentia falta da minha família, dos meus amigos, até do barulho de São Paulo. Eu não me encaixava em lugar nenhum.", "Muchísimo. Echaba de menos a mi familia, a mis amigos, hasta el ruido de São Paulo. No encajaba en ninguna parte."],
  ["Xabier", "What helped you overcome it?", "O que te ajudou a superar?", "¿Qué te ayudó a superarlo?"],
  ["Tomás", "Joining the local pelota club. I stood out at first, of course, but people were incredibly open-minded.", "Entrar no clube local de pelota basca. Eu chamava atenção no início, claro, mas as pessoas foram incrivelmente abertas.", "Apuntarme al club de pelota del pueblo. Al principio llamaba la atención, claro, pero la gente fue increíblemente abierta."],
 ],
 cena2=[
  ["Xabier", "Did people have stereotypes about Brazilians?", "As pessoas tinham estereótipos sobre os brasileiros?", "¿La gente tenía estereotipos sobre los brasileños?"],
  ["Tomás", "Of course. Everyone assumed I could samba and play football brilliantly. I can't do either!", "Claro. Todo mundo achava que eu sabia sambar e jogar futebol muito bem. Não sei fazer nenhum dos dois!", "Claro. Todos daban por hecho que sabía bailar samba y jugar al fútbol de maravilla. ¡No sé hacer ninguna de las dos cosas!"],
  ["Xabier", "Ha! And did you have stereotypes about the Basques?", "Ha! E você tinha estereótipos sobre os bascos?", "¡Ja! ¿Y tú tenías estereotipos sobre los vascos?"],
  ["Tomás", "I'd heard they were closed and serious. That generalisation turned out to be completely wrong.", "Eu tinha ouvido que eles eram fechados e sérios. Essa generalização acabou se mostrando completamente errada.", "Había oído que eran cerrados y serios. Esa generalización resultó ser completamente falsa."],
 ],
 voc=[
  ["adjust to", "adaptar-se a", "adaptarse a", "get used to a new situation"],
  ["the honeymoon phase", "a fase da lua de mel", "la fase de luna de miel", "the happy early period"],
  ["culture shock", "choque cultural", "choque cultural", "confusion caused by a new culture"],
  ["feel like a fish out of water", "sentir-se como um peixe fora d'água", "sentirse como pez fuera del agua", "feel uncomfortable in a new situation"],
  ["timetable", "horários", "horarios", "the times when things happen"],
  ["homesick", "com saudade de casa", "con morriña, echar de menos su casa", "sad because you are away from home"],
  ["fit in", "encaixar-se", "encajar", "be accepted by a group"],
  ["overcome", "superar", "superar", "succeed in dealing with a problem"],
  ["join", "entrar em, juntar-se a", "apuntarse a", "become a member of"],
  ["stand out", "chamar atenção, destacar-se", "llamar la atención, destacar", "be very noticeable"],
  ["open-minded", "aberto, de mente aberta", "abierto, de mente abierta", "willing to accept new ideas"],
  ["stereotype", "estereótipo", "estereotipo", "a fixed, oversimplified idea about a group"],
  ["assume", "presumir, achar", "dar por hecho", "think something is true without proof"],
  ["closed", "fechado", "cerrado", "not open to others"],
  ["generalisation", "generalização", "generalización", "a statement about all members of a group"],
  ["turn out", "acabar se mostrando", "resultar", "be discovered to be"],
 ],
 gram=dict(
  pt="<b>Etapas da adaptação</b><br>• <i>the honeymoon phase → culture shock → adjustment → adaptation · reverse culture shock</i> (choque ao voltar)<br>• <i>adjust to / adapt to / get used to + substantivo / -ing</i>: <i>adjust to life in Navarra · get used to eating late</i>" + HR +
     "<b>Sentimentos e integração</b><br>• <i>feel homesick · feel like a fish out of water · fit in (with) · stand out · integrate into · feel at home</i>" + HR +
     "<b>Estereótipos e atitudes</b><br>• <i>a stereotype · a generalisation · prejudice · bias</i><br>• <i>challenge / reinforce a stereotype · make generalisations about</i><br>• <i>open-minded × narrow-minded · tolerant · judgemental</i>" + HR +
     "<b>Collocations</b><br>• <i>overcome culture shock · cope with homesickness · settle in · an expat community · break down barriers</i>",
  es="<b>Etapas de la adaptación</b><br>• <i>the honeymoon phase → culture shock → adjustment → adaptation · reverse culture shock</i> (choque al volver)<br>• <i>adjust to / adapt to / get used to + sustantivo / -ing</i>: <i>adjust to life in Navarra · get used to eating late</i>" + HR +
     "<b>Sentimientos e integración</b><br>• <i>feel homesick · feel like a fish out of water · fit in (with) · stand out · integrate into · feel at home</i>" + HR +
     "<b>Estereotipos y actitudes</b><br>• <i>a stereotype · a generalisation · prejudice · bias</i><br>• <i>challenge / reinforce a stereotype · make generalisations about</i><br>• <i>open-minded × narrow-minded · tolerant · judgemental</i>" + HR +
     "<b>Colocaciones</b><br>• <i>overcome culture shock · cope with homesickness · settle in · an expat community · break down barriers</i>",
  en="<i>honeymoon phase → culture shock → adjustment · reverse culture shock · adjust to -ing</i>" + HR +
     "<i>homesick · a fish out of water · fit in · stand out · feel at home</i>" + HR +
     "<i>stereotype · generalisation · prejudice · challenge a stereotype · open-minded × narrow-minded</i>" + HR +
     "<i>overcome culture shock · settle in · expat community · break down barriers</i>",
 ),
 leitura=dict(
  tit="From honeymoon to home: the stages of adapting abroad",
  texto="The term \"culture shock\" was popularised in the 1950s by the anthropologist Kalervo Oberg, who described it as the anxiety that results from losing all our familiar signs and symbols of social interaction. Since then, researchers have identified several stages that many people go through when they move to a new country.\nThe first is often called the honeymoon phase. Newcomers are fascinated by everything around them: the food, the architecture, the way people dress and talk. Differences seem charming rather than frustrating, and many people feel that they have made the best decision of their lives.\nSooner or later, however, the novelty wears off. Simple tasks — opening a bank account, understanding a joke, making friends — become exhausting. Newcomers may feel homesick, irritable or isolated, and they may start making negative generalisations about the local people. This is the stage most commonly associated with culture shock itself.\nGradually, most people enter a phase of adjustment. They learn the language, develop routines and begin to understand why things are done the way they are. Stereotypes give way to individual friendships, and the new culture starts to feel less strange.\nFinally comes adaptation. People do not necessarily abandon their own culture, but they learn to function comfortably in the new one, often combining elements of both. Many describe feeling at home in two places at once.\nInterestingly, many expats experience a fifth stage when they return home: reverse culture shock. After years abroad, their own country may seem strangely unfamiliar, and friends may not understand how much they have changed. As one returning traveller put it: \"I had become a foreigner in my own home town.\"",
  perguntas=[
   ["How did Kalervo Oberg describe culture shock?", "anxiety from losing familiar signs of social interaction", ["anxiety from losing familiar signs of social interaction", "the joy of travelling", "a medical illness"]],
   ["What characterises the honeymoon phase?", "Newcomers are fascinated by everything.", ["Newcomers are fascinated by everything.", "Newcomers want to go home.", "Newcomers speak the language perfectly."]],
   ["What happens when the novelty wears off?", "Simple tasks become exhausting.", ["Simple tasks become exhausting.", "Everything becomes easier.", "People stop eating."]],
   ["What gives way to individual friendships in the adjustment phase?", "stereotypes", ["stereotypes", "routines", "language"]],
   ["What is reverse culture shock?", "feeling unfamiliar in your own country after returning", ["feeling unfamiliar in your own country after returning", "loving a new country", "never leaving home"]],
  ],
  glossario=[["popularise", "popularizar", "popularizar", "make well known"], ["newcomer", "recém-chegado", "recién llegado", "a person who has just arrived"], ["wear off", "passar, desaparecer aos poucos", "pasarse, desaparecer", "gradually disappear"], ["irritable", "irritadiço", "irritable", "easily annoyed"], ["give way to", "dar lugar a", "dar paso a", "be replaced by"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um post de blog (cerca de 140 palavras) sobre a sua experiência (real ou imaginada) de se adaptar a uma nova cidade, escola, trabalho ou país. Use pelo menos dez palavras e expressões da lição.",
   es="Escribe una entrada de blog (unas 140 palabras) sobre tu experiencia (real o imaginada) de adaptarte a una nueva ciudad, escuela, trabajo o país. Usa al menos diez palabras y expresiones de la lección.",
   en="Write a blog post (about 140 words) about your experience (real or imagined) of adjusting to a new city, school, job or country. Use at least ten words and expressions from the lesson."),
  min=130, usar=["honeymoon phase", "culture shock", "a fish out of water", "homesick", "fit in", "stood out", "adjust to", "stereotypes", "open-minded", "feel at home"],
  modelo="My first year in Spain\nWhen I arrived in Irurtzun, I was in the honeymoon phase. I loved the mountains, the bread and the quiet streets after the chaos of Brazil.\nAfter three months, the culture shock arrived. I felt like a fish out of water at the bank, at the doctor's and even at the supermarket. I was homesick, especially on Sundays, when everything was closed and I missed my family's noisy lunches.\nAt first I didn't fit in. My accent stood out every time I opened my mouth. But slowly I began to adjust to the timetable, the food and the language.\nI also noticed that many of my stereotypes were wrong. My neighbours were much more open-minded and generous than I had expected.\nToday, I can honestly say that I feel at home here.",
  dicas=dict(pt="My first year in… · When I arrived in…, I was in the honeymoon phase. I loved… · After… months, the culture shock arrived. I felt like a fish out of water at… · I was homesick, especially… · At first I didn't fit in. My… stood out… · But slowly I began to adjust to… · I also noticed that many of my stereotypes were wrong… · Today, I can honestly say that I feel at home…", es="My first year in… · When I arrived in…, I was in the honeymoon phase. I loved… · After… months, the culture shock arrived. I felt like a fish out of water at… · I was homesick, especially… · At first I didn't fit in. My… stood out… · But slowly I began to adjust to… · I also noticed that many of my stereotypes were wrong… · Today, I can honestly say that I feel at home…", en="My first year in… · When I arrived in…, I was in the honeymoon phase. I loved… · After… months, the culture shock arrived. I felt like a fish out of water at… · I was homesick, especially… · At first I didn't fit in. My… stood out… · But slowly I began to adjust to… · I also noticed that many of my stereotypes were wrong… · Today, I can honestly say that I feel at home…"),
 ),
 ex=[
  ["How long did it take you to ___ to life in Navarra?", "adjust", ["adjust", "adjustment", "adjusting"]],
  ["The first three months were the honeymoon ___.", "phase", ["phase", "face", "phrase"]],
  ["Then the culture ___ hit me.", "shock", ["shock", "shake", "shocked"]],
  ["In my first months in Irurtzun, I felt like a fish out of ___.", "water", ["water", "sea", "river"]],
  ["Were you ___?", "homesick", ["homesick", "seasick", "homeless"]],
  ["I didn't fit ___ anywhere.", "in", ["in", "on", "out"]],
  ["What helped you ___ it?", "overcome", ["overcome", "overcame", "come over"]],
  ["I stood ___ at first, of course.", "out", ["out", "up", "in"]],
  ["People were incredibly ___.", "open-minded", ["open-minded", "narrow-minded", "absent-minded"]],
  ["Did people have ___ about Brazilians?", "stereotypes", ["stereotypes", "stereos", "prototypes"]],
  ["Everyone ___ I could samba brilliantly.", "assumed", ["assumed", "assured", "resumed"]],
  ["That ___ turned out to be completely wrong.", "generalisation", ["generalisation", "general", "generation"]],
 ],
 ex2=[
  ["After a few months, the novelty began to wear ___.", "off", ["off", "out", "away"]],
  ["When she returned to Pamplona after ten years in Chile, Amaia suffered reverse culture ___.", "shock", ["shock", "shake", "choke"]],
  ["The film reinforces old ___ about Basque people.", "stereotypes", ["stereotypes", "types", "stereo"]],
  ["Iker's grandfather is quite narrow-___ about modern music.", "minded", ["minded", "mind", "minding"]],
  ["It took Leire a while to get used to ___ dinner at ten.", "having", ["having", "have", "had"]],
  ["The expat ___ in Bilbao organises monthly meetings.", "community", ["community", "commodity", "commune"]],
  ["Learning the language helps break ___ barriers.", "down", ["down", "up", "off"]],
  ["Within a year, Nekane's cousin felt completely at ___ in Dublin.", "home", ["home", "house", "ease of"]],
 ],
 falar=[
  ["How long did it take you to adjust to life in Navarra?", "Quanto tempo você levou para se adaptar à vida em Navarra?", "¿Cuánto tardaste en adaptarte a la vida en Navarra?"],
  ["The first three months were the honeymoon phase.", "Os três primeiros meses foram a fase da lua de mel.", "Los tres primeros meses fueron la fase de luna de miel."],
  ["Then the culture shock hit me.", "Depois veio o choque cultural.", "Luego me golpeó el choque cultural."],
  ["I felt like a fish out of water.", "Eu me sentia como um peixe fora d'água.", "Me sentía como pez fuera del agua."],
  ["Were you homesick?", "Você sentia saudade de casa?", "¿Echabas de menos tu casa?"],
  ["I didn't fit in anywhere.", "Eu não me encaixava em lugar nenhum.", "No encajaba en ninguna parte."],
  ["What helped you overcome it?", "O que te ajudou a superar?", "¿Qué te ayudó a superarlo?"],
  ["I stood out at first, but people were incredibly open-minded.", "Eu chamava atenção no início, mas as pessoas foram incrivelmente abertas.", "Al principio llamaba la atención, pero la gente fue increíblemente abierta."],
  ["Everyone assumed I could samba.", "Todo mundo achava que eu sabia sambar.", "Todos daban por hecho que sabía bailar samba."],
  ["That generalisation turned out to be completely wrong.", "Essa generalização acabou se mostrando completamente errada.", "Esa generalización resultó ser completamente falsa."],
 ],
 trans=[
  ["neg", "Tomás fitted in immediately.", ["Tomás didn't fit in immediately.", "Tomás did not fit in immediately."]],
  ["perg", "Tomás was homesick.", ["Was Tomás homesick?"]],
  ["sujeito", "Tomás felt like a fish out of water.", ["Most of the new students felt like fish out of water."], "Most of the new students"],
  ["corrigir", "It took me months to adjust to live in Navarra.", ["It took me months to adjust to living in Navarra.", "It took me months to adjust to life in Navarra."]],
  ["corrigir", "At the Pamplona bank, Tomás felt like a fish out of the sea.", ["At the Pamplona bank, Tomás felt like a fish out of water."]],
  ["corrigir", "At first I didn't fit on anywhere.", ["At first I didn't fit in anywhere."]],
  ["corrigir", "People were incredibly open-mind.", ["People were incredibly open-minded."]],
  ["completar", "(…o clube local de pelota) …the local pelota ___", ["club"]],
  ["completar", "(…a fase da lua de mel) …the honeymoon ___", ["phase"]],
  ["completar", "(…o choque cultural reverso) …reverse culture ___", ["shock"]],
 ],
))

L.append(dict(
 id=1255, tit="Not only is English a global language, but it's also changing: inversion for emphasis", pt="Inversão para ênfase em textos formais e discursos: Not only… but also…, Never (before) have I…, Rarely / Seldom do…, Little did I know…, Not until… did…, Only when / Only after / Only then…, No sooner… than…, Hardly / Scarcely… when…, Under no circumstances…, e o inglês como língua global", es="Inversión para dar énfasis en textos formales y discursos: Not only… but also…, Never (before) have I…, Rarely / Seldom do…, Little did I know…, Not until… did…, Only when / Only after / Only then…, No sooner… than…, Hardly / Scarcely… when…, Under no circumstances…, y el inglés como lengua global", en="Inversion for emphasis in formal texts and speeches: Not only… but also…, Never (before) have I…, Rarely / Seldom do…, Little did I know…, Not until… did…, Only when / Only after / Only then…, No sooner… than…, Hardly / Scarcely… when…, Under no circumstances…, and English as a global language",
 cenas=[dict(pt="O discurso de boas-vindas", es="El discurso de bienvenida", en="The welcome speech"), dict(pt="Inglês com sotaque", es="Inglés con acento", en="English with an accent")],
 dlg=[
  ["Tomás", "I have to give a welcome speech at the international conference. I want it to sound impressive.", "Tenho que fazer um discurso de boas-vindas no congresso internacional. Quero que soe impressionante.", "Tengo que dar un discurso de bienvenida en el congreso internacional. Quiero que suene impresionante."],
  ["Amaia", "Try some inversion. \"Never before have so many engineers from so many countries gathered in Pamplona.\"", "Experimente alguma inversão. \"Never before have so many engineers from so many countries gathered in Pamplona.\"", "Prueba con alguna inversión. \"Never before have so many engineers from so many countries gathered in Pamplona.\""],
  ["Tomás", "Nice! And then: \"Not only are we sharing knowledge, but we are also building friendships.\"", "Legal! E depois: \"Not only are we sharing knowledge, but we are also building friendships.\"", "¡Qué bien! Y luego: \"Not only are we sharing knowledge, but we are also building friendships.\""],
  ["Amaia", "Perfect. You could mention your own story too. \"Little did I know, when I arrived from São Paulo…\"", "Perfeito. Você poderia mencionar a sua própria história também. \"Little did I know, when I arrived from São Paulo…\"", "Perfecto. También podrías mencionar tu propia historia. \"Little did I know, when I arrived from São Paulo…\""],
  ["Tomás", "\"…that I would one day stand here.\" Rarely do I get this sentimental!", "\"…that I would one day stand here.\" Raramente fico tão sentimental!", "\"…that I would one day stand here.\" ¡Pocas veces me pongo tan sentimental!"],
  ["Amaia", "Just don't overdo it. Use two or three inversions, not twenty.", "Só não exagere. Use duas ou três inversões, não vinte.", "Pero no te pases. Usa dos o tres inversiones, no veinte."],
  ["Tomás", "Agreed. Only when the audience is relaxed will I tell the joke about the pelota club.", "Concordo. Só quando a plateia estiver relaxada vou contar a piada sobre o clube de pelota.", "De acuerdo. Solo cuando el público esté relajado contaré el chiste del club de pelota."],
  ["Amaia", "And under no circumstances should you speak for more than ten minutes!", "E em hipótese alguma você deve falar por mais de dez minutos!", "¡Y bajo ningún concepto debes hablar más de diez minutos!"],
 ],
 cena2=[
  ["Tomás", "I'm worried about my accent. What if the native speakers don't understand me?", "Estou preocupado com o meu sotaque. E se os falantes nativos não me entenderem?", "Me preocupa mi acento. ¿Y si los hablantes nativos no me entienden?"],
  ["Amaia", "Most of the audience aren't native speakers either. English belongs to everyone now.", "A maior parte da plateia também não é nativa. O inglês agora pertence a todos.", "La mayoría del público tampoco es nativo. El inglés ahora es de todos."],
  ["Tomás", "True. Not until I moved here did I realise how many accents English has.", "Verdade. Só quando me mudei para cá percebi quantos sotaques o inglês tem.", "Es verdad. Hasta que no me mudé aquí no me di cuenta de cuántos acentos tiene el inglés."],
  ["Amaia", "Exactly. No sooner had I started working with Indians, Nigerians and Australians than I stopped worrying about mine.", "Exatamente. Assim que comecei a trabalhar com indianos, nigerianos e australianos, parei de me preocupar com o meu.", "Exacto. En cuanto empecé a trabajar con indios, nigerianos y australianos, dejé de preocuparme por el mío."],
 ],
 voc=[
  ["welcome speech", "discurso de boas-vindas", "discurso de bienvenida", "a talk to greet visitors"],
  ["impressive", "impressionante", "impresionante", "causing admiration"],
  ["inversion", "inversão", "inversión", "changing the normal word order"],
  ["gather", "reunir-se", "reunirse", "come together"],
  ["share knowledge", "compartilhar conhecimento", "compartir conocimientos", "give information to others"],
  ["build friendships", "construir amizades", "crear amistades", "develop relationships"],
  ["little did I know", "mal sabia eu", "poco me imaginaba", "I had no idea"],
  ["sentimental", "sentimental", "sentimental", "showing emotional feelings"],
  ["overdo it", "exagerar", "pasarse", "do too much"],
  ["audience", "plateia, público", "público", "people listening to a speech"],
  ["under no circumstances", "em hipótese alguma", "bajo ningún concepto", "never"],
  ["accent", "sotaque", "acento", "the way people pronounce a language"],
  ["native speaker", "falante nativo", "hablante nativo", "a person who learned a language as a child"],
  ["belong to", "pertencer a", "pertenecer a", "be owned by"],
  ["realise", "perceber", "darse cuenta", "become aware of"],
  ["no sooner… than", "assim que", "en cuanto", "immediately after"],
 ],
 gram=dict(
  pt="<b>Inversão: advérbio negativo/restritivo + auxiliar + sujeito</b><br>• <i>Never before have so many engineers gathered here.</i><br>• <i>Rarely / Seldom do I get this sentimental.</i><br>• <i>Little did I know that I would one day stand here.</i><br>• <i>Under no circumstances should you speak for more than ten minutes.</i>" + HR +
     "<b>Not only… but (also)</b><br>• <i>Not only are we sharing knowledge, but we are also building friendships.</i><br>• Sem auxiliar → <i>do / does / did</i>: <i>Not only did he speak, but he also sang.</i>" + HR +
     "<b>Inversão na segunda oração</b><br>• <i>Only when the audience is relaxed will I tell the joke.</i><br>• <i>Not until I moved here did I realise…</i><br>• <i>Only after / Only then / Only by…</i>" + HR +
     "<b>No sooner… than / Hardly… when</b><br>• <i>No sooner had I started… than I stopped worrying.</i><br>• <i>Hardly / Scarcely had I sat down when the phone rang.</i> (past perfect)",
  es="<b>Inversión: adverbio negativo/restrictivo + auxiliar + sujeto</b><br>• <i>Never before have so many engineers gathered here.</i><br>• <i>Rarely / Seldom do I get this sentimental.</i><br>• <i>Little did I know that I would one day stand here.</i><br>• <i>Under no circumstances should you speak for more than ten minutes.</i>" + HR +
     "<b>Not only… but (also)</b><br>• <i>Not only are we sharing knowledge, but we are also building friendships.</i><br>• Sin auxiliar → <i>do / does / did</i>: <i>Not only did he speak, but he also sang.</i>" + HR +
     "<b>Inversión en la segunda oración</b><br>• <i>Only when the audience is relaxed will I tell the joke.</i><br>• <i>Not until I moved here did I realise…</i><br>• <i>Only after / Only then / Only by…</i>" + HR +
     "<b>No sooner… than / Hardly… when</b><br>• <i>No sooner had I started… than I stopped worrying.</i><br>• <i>Hardly / Scarcely had I sat down when the phone rang.</i> (past perfect)",
  en="<i>Never before have… · Rarely do I… · Little did I know… · Under no circumstances should you…</i>" + HR +
     "<i>Not only are we…, but we are also… · Not only did he…</i>" + HR +
     "<i>Only when… will I · Not until… did I realise</i>" + HR +
     "<i>No sooner had I… than… · Hardly had I… when…</i>",
 ),
 leitura=dict(
  tit="Whose English is it anyway?",
  texto="Never before in history has a single language been spoken by so many people in so many different places. Estimates suggest that around 1.5 billion people speak English to some degree, yet fewer than 400 million of them are native speakers. In other words, the vast majority of conversations in English today take place between people for whom it is a second, third or even fourth language.\nThis has profound consequences. Not only has English become the main language of international business, science and technology, but it has also begun to change as a result of its global use. Linguists have identified a variety sometimes called \"English as a lingua franca\", used by non-native speakers to communicate with each other. In this variety, features that native speakers consider essential — certain idioms, subtle grammatical distinctions, particular sounds — often matter far less than clarity.\nResearch suggests that, rather surprisingly, native speakers are not always the most effective communicators in international settings. Only when they slow down, avoid local idioms and adapt to their listeners do they become easy to understand. Non-native speakers, by contrast, tend to be more aware of potential misunderstandings and more willing to check that they have been understood.\nFor learners, this shift brings both freedom and responsibility. Rarely do employers now expect a perfect British or American accent; what they value is the ability to communicate clearly and appropriately with people from many backgrounds. At the same time, learners still need a solid command of grammar and vocabulary to be taken seriously.\nThe question \"Whose English is it?\" no longer has a simple answer. Little did the inhabitants of a small island centuries ago imagine that their language would one day belong to the world.",
  perguntas=[
   ["How many people speak English to some degree?", "around 1.5 billion", ["around 1.5 billion", "around 400 million", "around 100 million"]],
   ["Who has the majority of conversations in English today?", "people for whom it is not a first language", ["people for whom it is not a first language", "native speakers", "British people only"]],
   ["What matters most in English as a lingua franca?", "clarity", ["clarity", "idioms", "a British accent"]],
   ["When do native speakers become easy to understand?", "when they slow down and adapt to listeners", ["when they slow down and adapt to listeners", "when they use more idioms", "when they speak faster"]],
   ["What do employers value now, according to the text?", "the ability to communicate clearly", ["the ability to communicate clearly", "a perfect accent", "knowledge of British history"]],
  ],
  glossario=[["to some degree", "em certa medida", "en cierta medida", "partly"], ["vast majority", "grande maioria", "gran mayoría", "almost all"], ["lingua franca", "língua franca", "lengua franca", "a common language used between speakers of different languages"], ["solid command", "domínio sólido", "dominio sólido", "a very good knowledge"], ["inhabitant", "habitante", "habitante", "a person who lives in a place"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva o início de um discurso (cerca de 120 palavras) para um evento importante (formatura, congresso, casamento, inauguração). Use pelo menos cinco estruturas de inversão diferentes.",
   es="Escribe el comienzo de un discurso (unas 120 palabras) para un acontecimiento importante (graduación, congreso, boda, inauguración). Usa al menos cinco estructuras de inversión diferentes.",
   en="Write the opening of a speech (about 120 words) for an important event (a graduation, a conference, a wedding, an opening). Use at least five different inversion structures."),
  min=110, usar=["Never before", "Not only", "but", "Little did I know", "Rarely", "Only when", "Not until", "Ladies and gentlemen"],
  modelo="Ladies and gentlemen, dear colleagues, welcome to Pamplona!\nNever before has our association welcomed so many engineers from so many countries. Not only are we here to share knowledge, but we are also here to build friendships that will last long after these three days.\nLittle did I know, when I arrived from São Paulo with two suitcases and very little Spanish, that I would one day stand in front of you. Rarely do I speak about my own story, but today it feels appropriate.\nNot until I moved here did I understand how much we can learn from each other's cultures. Only when we listen to one another can we solve the problems our world faces.\nSo please, enjoy the conference — and the pintxos!",
  dicas=dict(pt="Ladies and gentlemen, dear colleagues, welcome to…! · Never before has… · Not only are we here to…, but we are also… · Little did I know, when I…, that I would… · Rarely do I…, but today… · Not until I… did I understand… · Only when we… can we… · So please, enjoy…", es="Ladies and gentlemen, dear colleagues, welcome to…! · Never before has… · Not only are we here to…, but we are also… · Little did I know, when I…, that I would… · Rarely do I…, but today… · Not until I… did I understand… · Only when we… can we… · So please, enjoy…", en="Ladies and gentlemen, dear colleagues, welcome to…! · Never before has… · Not only are we here to…, but we are also… · Little did I know, when I…, that I would… · Rarely do I…, but today… · Not until I… did I understand… · Only when we… can we… · So please, enjoy…"),
 ),
 ex=[
  ["I have to give a welcome ___ at the international conference.", "speech", ["speech", "speed", "spech"]],
  ["Never before ___ so many engineers gathered in Pamplona.", "have", ["have", "had they", "did"]],
  ["Not only ___ we sharing knowledge, but we are also building friendships.", "are", ["are", "do", "we are"]],
  ["Little ___ I know, when I arrived from São Paulo…", "did", ["did", "had", "do"]],
  ["Rarely ___ I get this sentimental!", "do", ["do", "am", "have"]],
  ["Just don't ___ it with the inversions in your speech, Tomás.", "overdo", ["overdo", "overdone", "redo"]],
  ["Only when the audience is relaxed ___ I tell the joke.", "will", ["will", "I will", "do"]],
  ["Under no circumstances ___ you speak for more than ten minutes!", "should", ["should", "you should", "must you not"]],
  ["I'm worried about my ___.", "accent", ["accent", "ascent", "accident"]],
  ["English ___ to everyone now.", "belongs", ["belongs", "belong", "belonging"]],
  ["Not until I moved here ___ I realise how many accents English has.", "did", ["did", "do", "had"]],
  ["No sooner had I started working with them ___ I stopped worrying.", "than", ["than", "when", "then"]],
 ],
 ex2=[
  ["Hardly had Iratxe sat down ___ the phone rang.", "when", ["when", "than", "that"]],
  ["Seldom ___ Patxi take a day off.", "does", ["does", "is", "has"]],
  ["Not only ___ Nekane pass the exam, but she also got the highest mark.", "did", ["did", "had", "was"]],
  ["Only after the meeting ___ I understand the problem.", "did", ["did", "had", "was"]],
  ["Never ___ I seen such a beautiful sunset in Navarra.", "have", ["have", "did", "had been"]],
  ["Scarcely ___ the show begun when the lights went out.", "had", ["had", "did", "has"]],
  ["The ___ applauded for five minutes.", "audience", ["audience", "audition", "auditor"]],
  ["Most of the speakers at the conference weren't ___ speakers.", "native", ["native", "nation", "natural of"]],
 ],
 falar=[
  ["I have to give a welcome speech at the international conference.", "Tenho que fazer um discurso de boas-vindas no congresso internacional.", "Tengo que dar un discurso de bienvenida en el congreso internacional."],
  ["Never before have so many engineers gathered in Pamplona.", "Nunca antes tantos engenheiros se reuniram em Pamplona.", "Nunca antes se habían reunido tantos ingenieros en Pamplona."],
  ["Not only are we sharing knowledge, but we are also building friendships.", "Não só estamos compartilhando conhecimento, como também construindo amizades.", "No solo compartimos conocimientos, sino que también creamos amistades."],
  ["Little did I know that I would one day stand here.", "Mal sabia eu que um dia estaria aqui.", "Poco me imaginaba que algún día estaría aquí."],
  ["Rarely do I get this sentimental!", "Raramente fico tão sentimental!", "¡Pocas veces me pongo tan sentimental!"],
  ["Only when the audience is relaxed will I tell the joke.", "Só quando a plateia estiver relaxada vou contar a piada.", "Solo cuando el público esté relajado contaré el chiste."],
  ["Under no circumstances should you speak for more than ten minutes!", "Em hipótese alguma você deve falar por mais de dez minutos!", "¡Bajo ningún concepto debes hablar más de diez minutos!"],
  ["English belongs to everyone now.", "O inglês agora pertence a todos.", "El inglés ahora es de todos."],
  ["Not until I moved here did I realise how many accents English has.", "Só quando me mudei para cá percebi quantos sotaques o inglês tem.", "Hasta que no me mudé aquí no me di cuenta de cuántos acentos tiene el inglés."],
  ["No sooner had I started working with them than I stopped worrying.", "Assim que comecei a trabalhar com eles, parei de me preocupar.", "En cuanto empecé a trabajar con ellos, dejé de preocuparme."],
 ],
 trans=[
  ["neg", "The audience understood Tomás's accent.", ["The audience didn't understand Tomás's accent.", "The audience did not understand Tomás's accent."]],
  ["perg", "Tomás has to give a welcome speech.", ["Does Tomás have to give a welcome speech?"]],
  ["sujeito", "Tomás is worried about his accent.", ["Many of the speakers are worried about their accents."], "Many of the speakers"],
  ["corrigir", "Never before so many engineers have gathered here.", ["Never before have so many engineers gathered here."]],
  ["corrigir", "Little I knew that I would stand here.", ["Little did I know that I would stand here."]],
  ["corrigir", "Not only we are sharing knowledge, but also building friendships.", ["Not only are we sharing knowledge, but we are also building friendships."]],
  ["corrigir", "No sooner had I started than I stopped worrying. (wrong: when)", ["No sooner had I started than I stopped worrying."]],
  ["completar", "(…o discurso de boas-vindas) …the welcome ___", ["speech"]],
  ["completar", "(…a plateia do congresso) …the conference ___", ["audience"]],
  ["completar", "(…falantes nativos de inglês) …native ___ of English", ["speakers"]],
 ],
))

ES = {
 "…a fábrica no País de Gales": "…la planta de Gales",
 "…o pedido anual do cliente": "…el pedido anual del cliente",
 "…em duas etapas": "…en dos fases",
 "…a sobremesa do jantar": "…el postre de la cena",
 "…os clientes alemães": "…los clientes alemanes",
 "…colocar o pedido por escrito": "…poner la petición por escrito",
 "…o horário do convite": "…la hora de la invitación",
 "…os chinelos do anfitrião": "…las zapatillas del anfitrión",
 "…as rosas vermelhas": "…las rosas rojas",
 "…o clube local de pelota": "…el club de pelota del pueblo",
 "…a fase da lua de mel": "…la fase de luna de miel",
 "…o choque cultural reverso": "…el choque cultural inverso",
 "…o discurso de boas-vindas": "…el discurso de bienvenida",
 "…a plateia do congresso": "…el público del congreso",
 "…falantes nativos de inglês": "…hablantes nativos de inglés",
}

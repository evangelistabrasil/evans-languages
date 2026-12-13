# Evans Languages — inglês v2 · A2 · Unidade 22 "What's new? just, already, yet" · lições 211–215
L = []
HR = '<hr class="gram-sep">'

L.append(dict(
 id=211, tit="I've just finished!", pt="just: algo que acabou de acontecer", es="just: algo que acaba de pasar", en="just: something that has just happened",
 cenas=[dict(pt="O quarto novo", es="La habitación nueva", en="The new room"), dict(pt="Acabei de chegar", es="Acabo de llegar", en="I've just arrived")],
 dlg=[
  ["Ben", "Kate, come and look! I've just finished!", "Kate, vem ver! Acabei de terminar!", "¡Kate, ven a ver! ¡Acabo de terminar!"],
  ["Kate", "Wow! You've painted the whole room in one day?", "Uau! Você pintou o quarto inteiro em um dia?", "¡Hala! ¿Has pintado toda la habitación en un día?"],
  ["Ben", "Yes. Careful, don't touch the wall — I've just painted it.", "Sim. Cuidado, não encosta na parede — acabei de pintar.", "Sí. Cuidado, no toques la pared — la acabo de pintar."],
  ["Kate", "It looks great. Do you want a cup of tea?", "Ficou ótimo. Quer uma xícara de chá?", "Ha quedado genial. ¿Quieres una taza de té?"],
  ["Ben", "No, thanks. I've just had one.", "Não, obrigado. Acabei de tomar uma.", "No, gracias. Acabo de tomarme una."],
  ["Kate", "Oh, and your mum has just called. She wants to visit on Sunday.", "Ah, e a sua mãe acabou de ligar. Ela quer vir no domingo.", "Ah, y tu madre acaba de llamar. Quiere venir el domingo."],
  ["Ben", "Perfect! Now the room is ready for her.", "Perfeito! Agora o quarto está pronto para ela.", "¡Perfecto! Ahora la habitación está lista para ella."],
  ["Kate", "And you need a shower. There's paint on your nose!", "E você precisa de um banho. Tem tinta no seu nariz!", "Y tú necesitas una ducha. ¡Tienes pintura en la nariz!"],
 ],
 cena2=[
  ["Ana", "Hi, Dad! I've just arrived at the hotel.", "Oi, pai! Acabei de chegar ao hotel.", "¡Hola, papá! Acabo de llegar al hotel."],
  ["Dad", "Great! How was the flight?", "Ótimo! Como foi o voo?", "¡Genial! ¿Qué tal el vuelo?"],
  ["Ana", "Long, but fine. I've just checked in and I'm going to sleep.", "Longo, mas tudo bem. Acabei de fazer o check-in e vou dormir.", "Largo, pero bien. Acabo de hacer el check-in y me voy a dormir."],
  ["Dad", "Good idea. Call me tomorrow!", "Boa ideia. Me liga amanhã!", "Buena idea. ¡Llámame mañana!"],
 ],
 voc=[
  ["just", "acabou de, agora mesmo", "acabar de", "a very short time ago"],
  ["I've just finished", "acabei de terminar", "acabo de terminar", "I finished a moment ago"],
  ["paint → painted", "pintar → pintado", "pintar → pintado", "put colour on a wall"],
  ["the whole room", "o quarto inteiro", "toda la habitación", "all the room"],
  ["careful", "cuidado", "cuidado", "pay attention, it's dangerous"],
  ["touch", "tocar, encostar", "tocar", "put your hand on something"],
  ["wall", "parede", "pared", "the side of a room"],
  ["It looks great.", "Ficou ótimo.", "Ha quedado genial.", "It seems very good"],
  ["call → called", "ligar → ligado", "llamar → llamado", "phone somebody"],
  ["ready", "pronto", "listo", "prepared"],
  ["shower", "banho (de chuveiro)", "ducha", "you wash your body under it"],
  ["paint (noun)", "tinta", "pintura", "the coloured liquid for walls"],
  ["arrive → arrived", "chegar → chegado", "llegar → llegado", "get to a place"],
  ["flight", "voo", "vuelo", "a journey by plane"],
  ["check in", "fazer o check-in", "hacer el check-in", "register at a hotel or airport"],
  ["news", "notícia, novidade", "noticia, novedad", "new information"],
 ],
 gram=dict(
  pt="<b>just + present perfect — acabou de acontecer</b><br>• Forma: <b>have / has + just + particípio</b><br>• <i>I<b>'ve just finished</b>. · She<b>'s just called</b>. · We<b>'ve just arrived</b>.</i><br>• Em português: <i>acabei de terminar · ela acabou de ligar · acabamos de chegar</i>" + HR +
     "<b>Onde fica o just?</b><br>• Entre <b>have/has</b> e o <b>particípio</b>: <i>I've <b>just</b> had a cup of tea.</i><br>• Errado: <i>I just've had…</i> · <i>I've had just…</i>" + HR +
     "<b>Para que serve?</b><br>• Dar uma <b>novidade</b> ou dizer algo que aconteceu <b>há pouquíssimo tempo</b>.<br>• O resultado é importante agora: <i>I've just painted the wall. → Não encoste!</i>" + HR +
     "<b>Inglês americano</b><br>• Nos EUA também se diz <i>I just finished.</i> (passado simples). No curso usamos o britânico: <i>I've just finished.</i>",
  es="<b>just + present perfect — acaba de pasar</b><br>• Forma: <b>have / has + just + participio</b><br>• <i>I<b>'ve just finished</b>. · She<b>'s just called</b>. · We<b>'ve just arrived</b>.</i><br>• En español: <i>acabo de terminar · ella acaba de llamar · acabamos de llegar</i>" + HR +
     "<b>¿Dónde va just?</b><br>• Entre <b>have/has</b> y el <b>participio</b>: <i>I've <b>just</b> had a cup of tea.</i><br>• Mal: <i>I just've had…</i> · <i>I've had just…</i>" + HR +
     "<b>¿Para qué sirve?</b><br>• Dar una <b>novedad</b> o decir algo que pasó <b>hace muy poco</b>.<br>• El resultado importa ahora: <i>I've just painted the wall. → ¡No la toques!</i>" + HR +
     "<b>Inglés americano</b><br>• En EE. UU. también se dice <i>I just finished.</i> (pasado simple). En el curso usamos el británico: <i>I've just finished.</i>",
  en="<b>just + present perfect — it happened a moment ago</b><br>• Form: <b>have / has + just + past participle</b><br>• <i>I<b>'ve just finished</b>. · She<b>'s just called</b>. · We<b>'ve just arrived</b>.</i>" + HR +
     "<b>Where does just go?</b><br>• Between <b>have/has</b> and the <b>participle</b>: <i>I've <b>just</b> had a cup of tea.</i>" + HR +
     "<b>Use</b><br>• To give <b>news</b> or talk about something that happened <b>a very short time ago</b>. The result matters now: <i>I've just painted the wall. → Don't touch it!</i>" + HR +
     "<b>American English</b>: <i>I just finished.</i> is also common in the USA.",
 ),
 leitura=dict(
  tit="Breaking news from the zoo",
  texto="Good morning! This is Radio City with the latest news.\nSomething surprising has just happened at the City Zoo. A baby elephant has just been born! The zookeepers say the baby is healthy and very hungry. \"She's just had her first drink of milk,\" says zookeeper Laura Fox. \"Her mother is very calm. Everybody here is so happy.\"\nThe zoo has just opened a website where you can choose a name for the baby. More than five thousand people have already sent ideas this morning.\nAnd we've just heard more good news: the zoo's old lion, Max, has just celebrated his twentieth birthday. He had a special cake made of meat!\nThe zoo is open every day from nine to six. Tickets for children are free this week.\nThat's all for now. Stay with us for the weather.",
  perguntas=[
   ["What has just happened at the zoo?", "A baby elephant has been born.", ["A baby elephant has been born.", "A lion has escaped.", "The zoo has closed."]],
   ["What has the baby just had?", "her first drink of milk", ["her first drink of milk", "a bath", "a special cake"]],
   ["What can people do on the new website?", "choose a name for the baby", ["choose a name for the baby", "buy food for the animals", "watch the lion"]],
   ["How old is Max now?", "twenty", ["twenty", "two", "five"]],
   ["Who doesn't pay this week?", "children", ["children", "old people", "zookeepers"]],
  ],
  glossario=[["latest", "mais recente", "más reciente", "the newest"], ["born", "nascido", "nacido", "came into the world"], ["healthy", "saudável", "sano", "not ill"], ["calm", "calma", "tranquila", "quiet and relaxed"], ["free", "grátis", "gratis", "you don't pay"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Imagine que você está mandando uma mensagem para um amigo com as suas novidades de hoje (cerca de 80 palavras). Conte quatro ou cinco coisas que você acabou de fazer ou que acabaram de acontecer. Use just.",
   es="Imagina que mandas un mensaje a un amigo con tus novedades de hoy (unas 80 palabras). Cuenta cuatro o cinco cosas que acabas de hacer o que acaban de pasar. Usa just.",
   en="Imagine you're sending a message to a friend with your news from today (about 80 words). Tell them four or five things you've just done or that have just happened. Use just."),
  min=70, usar=["I've just", "has just", "We've just"],
  modelo="Hi Leo! I have lots of news today. I've just finished my last exam, and I think it went well! My sister has just called from Canada. She's got a new job there, in a big hotel. We've just bought a new sofa for the living room, so the house looks great now. And guess what? I've just found my old guitar under the bed! I'm going to play it again. Now I'm tired, so I'm going to have a shower. Talk soon!",
  dicas=dict(pt="have/has + just + particípio; just fica entre have e o particípio; dê detalhes no presente ou no futuro (going to).", es="have/has + just + participio; just va entre have y el participio; da detalles en presente o en futuro (going to).", en="have/has + just + participle; just goes between have and the participle; add details in the present or future (going to)."),
 ),
 ex=[
  ["Come and look! I've just ___!", "finished", ["finished", "finish", "finishing"]],
  ["You've painted the ___ room in one day?", "whole", ["whole", "all", "full"]],
  ["Don't touch the wall — I've just ___ it.", "painted", ["painted", "paint", "painting"]],
  ["___, don't touch the wall!", "Careful", ["Careful", "Carefully", "Care"]],
  ["It ___ great.", "looks", ["looks", "sees", "watches"]],
  ["No, thanks. I've ___ had one.", "just", ["just", "yet", "ever"]],
  ["Your mum has just ___.", "called", ["called", "call", "calling"]],
  ["Now the room is ___ for her.", "ready", ["ready", "already", "finished"]],
  ["There's ___ on your nose!", "paint", ["paint", "painted", "painter"]],
  ["I've just ___ at the hotel.", "arrived", ["arrived", "arrive", "arriving"]],
  ["How was the ___?", "flight", ["flight", "fly", "flew"]],
  ["I've just checked ___.", "in", ["in", "on", "at"]],
 ],
 ex2=[
  ["She ___ just called.", "has", ["has", "have", "is"]],
  ["We've ___ arrived.", "just", ["just", "yet", "never"]],
  ["They have just ___ a new car.", "bought", ["bought", "buy", "buyed"]],
  ["Word order: I've ___ eaten.", "just", ["just", "yet", "ago"]],
  ["Acabei de chegar = I've just ___.", "arrived", ["arrived", "arrive", "arriving"]],
  ["He's just ___ his homework.", "done", ["done", "did", "do"]],
  ["The film has just ___. (começou)", "started", ["started", "start", "starts"]],
  ["Dar uma novidade recente: I've ___ heard the news!", "just", ["just", "ever", "already"]],
 ],
 falar=[
  ["Come and look! I've just finished!", "Vem ver! Acabei de terminar!", "¡Ven a ver! ¡Acabo de terminar!"],
  ["Don't touch the wall — I've just painted it.", "Não encosta na parede — acabei de pintar.", "No toques la pared — la acabo de pintar."],
  ["No, thanks. I've just had one.", "Não, obrigado. Acabei de tomar uma.", "No, gracias. Acabo de tomarme una."],
  ["Your mum has just called.", "A sua mãe acabou de ligar.", "Tu madre acaba de llamar."],
  ["Now the room is ready.", "Agora o quarto está pronto.", "Ahora la habitación está lista."],
  ["There's paint on your nose!", "Tem tinta no seu nariz!", "¡Tienes pintura en la nariz!"],
  ["I've just arrived at the hotel.", "Acabei de chegar ao hotel.", "Acabo de llegar al hotel."],
  ["I've just checked in.", "Acabei de fazer o check-in.", "Acabo de hacer el check-in."],
  ["How was the flight?", "Como foi o voo?", "¿Qué tal el vuelo?"],
  ["We've just heard some good news.", "Acabamos de ouvir uma boa notícia.", "Acabamos de oír una buena noticia."],
 ],
 trans=[
  ["sujeito", "She's just called.", ["They've just called.", "They have just called."], "They"],
  ["perg", "They've just arrived.", ["Have they just arrived?"]],
  ["sujeito", "I've just painted the wall.", ["She's just painted the wall.", "She has just painted the wall."], "She"],
  ["sujeito", "We've just had lunch.", ["He's just had lunch.", "He has just had lunch."], "He"],
  ["corrigir", "I just've finished.", ["I've just finished.", "I have just finished."]],
  ["corrigir", "She has just call.", ["She has just called.", "She's just called."]],
  ["corrigir", "We've arrived just.", ["We've just arrived.", "We have just arrived."]],
  ["completar", "(Acabei de tomar um café) ___.", ["I've just had a coffee.", "I have just had a coffee."]],
  ["completar", "(O filme acabou de começar) ___.", ["The film has just started.", "The film's just started.", "The movie has just started."]],
  ["completar", "(Eles acabaram de comprar uma casa) ___.", ["They've just bought a house.", "They have just bought a house."]],
 ],
))

L.append(dict(
 id=212, tit="Have you packed yet?", pt="yet: perguntas e negativas", es="yet: preguntas y negativas", en="yet: questions and negatives",
 cenas=[dict(pt="Antes da viagem", es="Antes del viaje", en="Before the trip"), dict(pt="O relatório", es="El informe", en="The report")],
 dlg=[
  ["Mum", "Our taxi comes at six. Have you packed yet, Tom?", "O nosso táxi vem às seis. Você já fez a mala, Tom?", "Nuestro taxi viene a las seis. ¿Ya has hecho la maleta, Tom?"],
  ["Tom", "Not yet. I haven't found my swimming shorts.", "Ainda não. Não encontrei o meu calção de banho.", "Todavía no. No he encontrado mi bañador."],
  ["Mum", "They're in the dryer. Have you printed the tickets yet?", "Estão na secadora. Você já imprimiu as passagens?", "Están en la secadora. ¿Ya has imprimido los billetes?"],
  ["Tom", "No, I haven't. The printer isn't working.", "Não. A impressora não está funcionando.", "No. La impresora no funciona."],
  ["Mum", "Don't worry, they're on my phone. Has Dad closed the windows?", "Não se preocupe, estão no meu celular. O pai já fechou as janelas?", "No te preocupes, están en mi móvil. ¿Papá ha cerrado ya las ventanas?"],
  ["Tom", "I don't know. He hasn't come downstairs yet.", "Não sei. Ele ainda não desceu.", "No sé. Todavía no ha bajado."],
  ["Mum", "Steve! Are you ready? The taxi is here!", "Steve! Você está pronto? O táxi chegou!", "¡Steve! ¿Estás listo? ¡El taxi ya está aquí!"],
  ["Dad", "Coming! I haven't found my sunglasses yet!", "Já vou! Ainda não encontrei os meus óculos de sol!", "¡Voy! ¡Todavía no he encontrado mis gafas de sol!"],
 ],
 cena2=[
  ["Boss", "Have you finished the report yet, Jenny?", "Você já terminou o relatório, Jenny?", "¿Ya has terminado el informe, Jenny?"],
  ["Jenny", "Not yet, sorry. I haven't had the numbers from sales.", "Ainda não, desculpe. Não recebi os números de vendas.", "Todavía no, lo siento. No me han llegado los números de ventas."],
  ["Boss", "Has anyone called them yet?", "Alguém já ligou para eles?", "¿Alguien los ha llamado ya?"],
  ["Jenny", "Yes, I have. They're sending them this afternoon.", "Sim, eu liguei. Eles vão mandar hoje à tarde.", "Sí, yo. Los envían esta tarde."],
 ],
 voc=[
  ["yet (?)", "já (em perguntas)", "ya (en preguntas)", "until now, in questions"],
  ["not … yet", "ainda não", "todavía no", "until now, in negatives"],
  ["pack", "fazer a mala", "hacer la maleta", "put clothes in a bag for a trip"],
  ["swimming shorts", "calção de banho", "bañador", "what men wear to swim"],
  ["dryer", "secadora", "secadora", "a machine that dries clothes"],
  ["print → printed", "imprimir → impresso", "imprimir → imprimido", "put on paper with a machine"],
  ["ticket", "passagem, ingresso", "billete, entrada", "a paper or code to travel or enter"],
  ["printer", "impressora", "impresora", "a machine that prints"],
  ["Don't worry.", "Não se preocupe.", "No te preocupes.", "It's OK"],
  ["come downstairs", "descer (as escadas)", "bajar (las escaleras)", "go to a lower floor"],
  ["sunglasses", "óculos de sol", "gafas de sol", "dark glasses for the sun"],
  ["report", "relatório", "informe", "a document with information"],
  ["sales", "vendas", "ventas", "the department that sells"],
  ["anyone", "alguém (em perguntas)", "alguien (en preguntas)", "any person"],
  ["find → found", "encontrar → encontrado", "encontrar → encontrado", "past participle of find"],
 ],
 gram=dict(
  pt="<b>yet — perguntas e negativas</b><br>• Pergunta: <i><b>Have</b> you <b>packed yet</b>?</i> = Você já fez a mala? (esperamos que sim)<br>• Negativa: <i>I <b>haven't found</b> them <b>yet</b>.</i> = Ainda não encontrei.<br>• Resposta curta: <i><b>Not yet.</b></i> = Ainda não." + HR +
     "<b>Onde fica o yet?</b><br>• <b>No final</b> da frase: <i>Has Dad closed the windows <b>yet</b>?</i> · <i>He hasn't come downstairs <b>yet</b>.</i>" + HR +
     "<b>Respostas curtas</b><br>• <i>Have you printed the tickets yet? — Yes, I have. / No, I haven't. / Not yet.</i><br>• <i>Has she called yet? — Yes, she has. / No, she hasn't.</i>" + HR +
     "<b>Cuidado</b><br>• <b>yet</b> não é usado em frases afirmativas com esse sentido: diga <i>I've already packed</i> (lição 213), não <i>I've packed yet</i>.",
  es="<b>yet — preguntas y negativas</b><br>• Pregunta: <i><b>Have</b> you <b>packed yet</b>?</i> = ¿Ya has hecho la maleta? (esperamos que sí)<br>• Negativa: <i>I <b>haven't found</b> them <b>yet</b>.</i> = Todavía no los he encontrado.<br>• Respuesta corta: <i><b>Not yet.</b></i> = Todavía no." + HR +
     "<b>¿Dónde va yet?</b><br>• <b>Al final</b> de la frase: <i>Has Dad closed the windows <b>yet</b>?</i> · <i>He hasn't come downstairs <b>yet</b>.</i>" + HR +
     "<b>Respuestas cortas</b><br>• <i>Have you printed the tickets yet? — Yes, I have. / No, I haven't. / Not yet.</i><br>• <i>Has she called yet? — Yes, she has. / No, she hasn't.</i>" + HR +
     "<b>Cuidado</b><br>• <b>yet</b> no se usa en frases afirmativas con este sentido: di <i>I've already packed</i> (lección 213), no <i>I've packed yet</i>.",
  en="<b>yet — questions and negatives</b><br>• Question: <i><b>Have</b> you <b>packed yet</b>?</i> (we expect yes)<br>• Negative: <i>I <b>haven't found</b> them <b>yet</b>.</i><br>• Short answer: <i><b>Not yet.</b></i>" + HR +
     "<b>Position</b>: <b>at the end</b> of the sentence: <i>Has Dad closed the windows <b>yet</b>?</i>" + HR +
     "<b>Short answers</b>: <i>Yes, I have. / No, I haven't. / Not yet.</i>" + HR +
     "<b>Careful</b>: don't use <b>yet</b> in positive sentences: say <i>I've already packed</i>.",
 ),
 leitura=dict(
  tit="Ten days to my wedding",
  texto="My wedding is in ten days and I'm getting nervous! Here's my list.\nThe dress: I've bought it, but the shop hasn't changed the length yet. They say it'll be ready on Friday.\nThe cake: we haven't chosen it yet. We're going to try three cakes on Saturday. That's my favourite job!\nThe music: Paul's cousin is a DJ and he's agreed to play for us. He hasn't sent us his list of songs yet.\nThe guests: one hundred and twenty people have answered the invitation, but thirty people haven't replied yet. Paul's uncle has lost his invitation twice!\nThe honeymoon: Paul has booked the flights to Greece, but he hasn't found a hotel yet. He says it's a surprise. I hope he isn't forgetting!\nHave I slept well this week? No, not yet!",
  perguntas=[
   ["What hasn't the shop done yet?", "changed the length of the dress", ["changed the length of the dress", "sold the dress", "made the cake"]],
   ["When are they going to try the cakes?", "on Saturday", ["on Saturday", "on Friday", "in ten days"]],
   ["Who is going to play the music?", "Paul's cousin", ["Paul's cousin", "Paul's uncle", "the writer"]],
   ["How many guests haven't replied?", "thirty", ["thirty", "one hundred and twenty", "ten"]],
   ["Where are they going on their honeymoon?", "to Greece", ["to Greece", "to Italy", "they don't know"]],
  ],
  glossario=[["nervous", "nervosa", "nerviosa", "a bit worried"], ["length", "comprimento", "largo", "how long something is"], ["agreed", "concordou", "aceptado", "said yes"], ["replied", "respondeu", "respondido", "answered"], ["honeymoon", "lua de mel", "luna de miel", "a holiday after the wedding"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Pense em algo grande que você está preparando (uma viagem, uma festa, uma mudança, uma prova). Escreva uma lista em texto (cerca de 80 palavras): o que você já fez e o que ainda não fez. Use haven't … yet.",
   es="Piensa en algo grande que estás preparando (un viaje, una fiesta, una mudanza, un examen). Escribe una lista en texto (unas 80 palabras): qué has hecho ya y qué todavía no has hecho. Usa haven't … yet.",
   en="Think of something big you're preparing (a trip, a party, a move, an exam). Write a list as a text (about 80 words): what you've done and what you haven't done yet. Use haven't … yet."),
  min=70, usar=["I've", "I haven't", "yet", "hasn't"],
  modelo="I'm moving to a new flat next week, and there's a lot to do. I've packed my books and my clothes. I've also called the internet company. But I haven't packed the kitchen yet, and I haven't cleaned the bathroom yet. My brother is helping me with his van, but he hasn't told me the time yet. The new flat is near my work, so I'm very happy. Have I found a new sofa yet? No, not yet!",
  dicas=dict(pt="have/has + particípio; yet no final da frase; Have you … yet? Not yet.", es="have/has + participio; yet al final de la frase; Have you … yet? Not yet.", en="have/has + participle; yet at the end; Have you … yet? Not yet."),
 ),
 ex=[
  ["Have you packed ___, Tom?", "yet", ["yet", "just", "ever"]],
  ["Not yet. I haven't ___ my swimming shorts.", "found", ["found", "find", "finded"]],
  ["They're in the ___.", "dryer", ["dryer", "dry", "drier"]],
  ["Have you ___ the tickets yet?", "printed", ["printed", "print", "printing"]],
  ["The ___ isn't working.", "printer", ["printer", "print", "printed"]],
  ["Don't ___, they're on my phone.", "worry", ["worry", "worried", "worries"]],
  ["He hasn't come ___ yet.", "downstairs", ["downstairs", "down", "under"]],
  ["I haven't found my ___ yet!", "sunglasses", ["sunglasses", "sunglass", "sun glass"]],
  ["Have you finished the ___ yet?", "report", ["report", "reporter", "repeat"]],
  ["Not yet, sorry. I haven't had the numbers from ___.", "sales", ["sales", "sells", "sale"]],
  ["Has ___ called them yet?", "anyone", ["anyone", "someone", "no one"]],
  ["Yes, I ___. They're sending them this afternoon.", "have", ["have", "did", "am"]],
 ],
 ex2=[
  ["Has she called ___?", "yet", ["yet", "just", "already"]],
  ["I ___ seen it yet.", "haven't", ["haven't", "hasn't", "didn't"]],
  ["Have you eaten yet? — ___ yet.", "Not", ["Not", "No", "Don't"]],
  ["Has he finished yet? — Yes, he ___.", "has", ["has", "have", "did"]],
  ["Ainda não = not … ___", "yet", ["yet", "just", "never"]],
  ["They ___ arrived yet.", "haven't", ["haven't", "hasn't", "don't"]],
  ["___ the film started yet?", "Has", ["Has", "Have", "Did"]],
  ["Where does yet go? At the ___ of the sentence.", "end", ["end", "start", "middle"]],
 ],
 falar=[
  ["Have you packed yet?", "Você já fez a mala?", "¿Ya has hecho la maleta?"],
  ["Not yet. I haven't found my swimming shorts.", "Ainda não. Não encontrei o meu calção de banho.", "Todavía no. No he encontrado mi bañador."],
  ["Have you printed the tickets yet?", "Você já imprimiu as passagens?", "¿Ya has imprimido los billetes?"],
  ["The printer isn't working.", "A impressora não está funcionando.", "La impresora no funciona."],
  ["Don't worry, they're on my phone.", "Não se preocupe, estão no meu celular.", "No te preocupes, están en mi móvil."],
  ["He hasn't come downstairs yet.", "Ele ainda não desceu.", "Todavía no ha bajado."],
  ["I haven't found my sunglasses yet!", "Ainda não encontrei os meus óculos de sol!", "¡Todavía no he encontrado mis gafas de sol!"],
  ["Have you finished the report yet?", "Você já terminou o relatório?", "¿Ya has terminado el informe?"],
  ["Has anyone called them yet?", "Alguém já ligou para eles?", "¿Alguien los ha llamado ya?"],
  ["They're sending them this afternoon.", "Eles vão mandar hoje à tarde.", "Los envían esta tarde."],
 ],
 trans=[
  ["perg", "You've packed.", ["Have you packed yet?", "Have you packed?"]],
  ["perg", "She's finished the report.", ["Has she finished the report yet?", "Has she finished the report?"]],
  ["neg", "I've found my sunglasses.", ["I haven't found my sunglasses yet.", "I haven't found my sunglasses.", "I have not found my sunglasses yet."]],
  ["neg", "He's come downstairs.", ["He hasn't come downstairs yet.", "He hasn't come downstairs.", "He has not come downstairs yet."]],
  ["sim", "Have you printed the tickets yet?", ["Yes, I have."]],
  ["nao", "Has Dad closed the windows yet?", ["No, he hasn't.", "No, he has not.", "Not yet."]],
  ["corrigir", "I haven't yet found my keys.", ["I haven't found my keys yet.", "I have not found my keys yet."]],
  ["corrigir", "Did you pack yet?", ["Have you packed yet?"]],
  ["completar", "(Você já viu o filme novo?) ___?", ["Have you seen the new film yet?", "Have you seen the new movie yet?"]],
  ["completar", "(Ela ainda não respondeu) ___.", ["She hasn't replied yet.", "She hasn't answered yet.", "She has not replied yet."]],
 ],
))

L.append(dict(
 id=213, tit="I've already booked it", pt="already: antes do esperado", es="already: antes de lo esperado", en="already: sooner than expected",
 cenas=[dict(pt="O aniversário surpresa", es="El cumpleaños sorpresa", en="The surprise birthday"), dict(pt="Rápido demais", es="Demasiado rápido", en="Too fast")],
 dlg=[
  ["Mia", "Grandpa's seventieth birthday is on Saturday. We need to book a restaurant.", "O aniversário de setenta anos do vovô é no sábado. Precisamos reservar um restaurante.", "El setenta cumpleaños del abuelo es el sábado. Tenemos que reservar un restaurante."],
  ["Jack", "I've already booked it! Luigi's, at eight o'clock.", "Eu já reservei! No Luigi's, às oito horas.", "¡Ya lo he reservado! En Luigi's, a las ocho."],
  ["Mia", "Great! What about a present? We should buy him something.", "Ótimo! E o presente? A gente devia comprar alguma coisa para ele.", "¡Genial! ¿Y el regalo? Deberíamos comprarle algo."],
  ["Jack", "Mum has already bought one. A new fishing rod.", "A mamãe já comprou um. Uma vara de pesca nova.", "Mamá ya ha comprado uno. Una caña de pescar nueva."],
  ["Mia", "OK. Have you invited Aunt Rose yet?", "Tá. Você já convidou a tia Rose?", "Vale. ¿Has invitado ya a la tía Rose?"],
  ["Jack", "Yes, and she's already told Grandpa about the party!", "Sim, e ela já contou para o vovô sobre a festa!", "¡Sí, y ya le ha contado al abuelo lo de la fiesta!"],
  ["Mia", "Oh no! It isn't a surprise anymore.", "Ah, não! Não é mais surpresa.", "¡Oh, no! Ya no es una sorpresa."],
  ["Jack", "Don't worry. He's already forgotten it. He's seventy!", "Não se preocupe. Ele já esqueceu. Ele tem setenta anos!", "No te preocupes. Ya se le ha olvidado. ¡Tiene setenta años!"],
 ],
 cena2=[
  ["Lucy", "Can you tidy your room, please?", "Você pode arrumar o seu quarto, por favor?", "¿Puedes ordenar tu habitación, por favor?"],
  ["Sam", "I've already tidied it.", "Eu já arrumei.", "Ya la he ordenado."],
  ["Lucy", "Already? You started five minutes ago!", "Já? Você começou há cinco minutos!", "¿Ya? ¡Empezaste hace cinco minutos!"],
  ["Sam", "Yes… everything is under the bed.", "Sim… está tudo embaixo da cama.", "Sí… todo está debajo de la cama."],
 ],
 voc=[
  ["already", "já", "ya", "before now, sooner than expected"],
  ["I've already booked it.", "Eu já reservei.", "Ya lo he reservado.", "it's done, before you expected"],
  ["book → booked", "reservar → reservado", "reservar → reservado", "arrange a table, room or ticket"],
  ["seventieth birthday", "aniversário de setenta anos", "setenta cumpleaños", "when you are seventy"],
  ["What about…?", "E…?, Que tal…?", "¿Y…?, ¿Qué tal…?", "to ask about another thing"],
  ["present", "presente", "regalo", "a thing you give to someone"],
  ["fishing rod", "vara de pesca", "caña de pescar", "a long stick to catch fish"],
  ["invite → invited", "convidar → convidado", "invitar → invitado", "ask someone to come to a party"],
  ["aunt", "tia", "tía", "your mother's or father's sister"],
  ["tell → told", "contar → contado", "contar → contado", "say information to someone"],
  ["surprise", "surpresa", "sorpresa", "something you don't expect"],
  ["not … anymore", "não … mais", "ya no", "not now (but before, yes)"],
  ["forget → forgotten", "esquecer → esquecido", "olvidar → olvidado", "not remember"],
  ["tidy", "arrumar", "ordenar", "put things in the right place"],
  ["under the bed", "embaixo da cama", "debajo de la cama", "below the bed"],
  ["sooner than expected", "antes do esperado", "antes de lo esperado", "earlier than you think"],
 ],
 gram=dict(
  pt="<b>already — já (antes do esperado)</b><br>• Forma: <b>have / has + already + particípio</b><br>• <i>I<b>'ve already booked</b> it. · Mum <b>has already bought</b> one.</i><br>• Mostra que algo aconteceu <b>antes</b> do que a outra pessoa pensava." + HR +
     "<b>Onde fica o already?</b><br>• Entre <b>have/has</b> e o <b>particípio</b>, como o <i>just</i>: <i>She's <b>already</b> told him.</i>" + HR +
     "<b>already × yet</b><br>• Afirmativa: <i>I've <b>already</b> packed.</i> (já fiz)<br>• Pergunta: <i>Have you packed <b>yet</b>?</i> (já fez?)<br>• Negativa: <i>I haven't packed <b>yet</b>.</i> (ainda não)" + HR +
     "<b>Surpresa</b><br>• <i>Already?</i> sozinho mostra surpresa: <i>Já? Tão rápido?</i><br>• <b>not … anymore</b> = não … mais: <i>It isn't a surprise <b>anymore</b>.</i>",
  es="<b>already — ya (antes de lo esperado)</b><br>• Forma: <b>have / has + already + participio</b><br>• <i>I<b>'ve already booked</b> it. · Mum <b>has already bought</b> one.</i><br>• Muestra que algo pasó <b>antes</b> de lo que la otra persona pensaba." + HR +
     "<b>¿Dónde va already?</b><br>• Entre <b>have/has</b> y el <b>participio</b>, como <i>just</i>: <i>She's <b>already</b> told him.</i>" + HR +
     "<b>already × yet</b><br>• Afirmativa: <i>I've <b>already</b> packed.</i> (ya lo he hecho)<br>• Pregunta: <i>Have you packed <b>yet</b>?</i> (¿ya lo has hecho?)<br>• Negativa: <i>I haven't packed <b>yet</b>.</i> (todavía no)" + HR +
     "<b>Sorpresa</b><br>• <i>Already?</i> solo muestra sorpresa: <i>¿Ya? ¿Tan rápido?</i><br>• <b>not … anymore</b> = ya no: <i>It isn't a surprise <b>anymore</b>.</i>",
  en="<b>already — sooner than expected</b><br>• Form: <b>have / has + already + past participle</b>: <i>I<b>'ve already booked</b> it. · Mum <b>has already bought</b> one.</i>" + HR +
     "<b>Position</b>: between <b>have/has</b> and the <b>participle</b>, like <i>just</i>." + HR +
     "<b>already × yet</b><br>• Positive: <i>I've <b>already</b> packed.</i> · Question: <i>Have you packed <b>yet</b>?</i> · Negative: <i>I haven't packed <b>yet</b>.</i>" + HR +
     "<i>Already?</i> on its own shows surprise. <b>not … anymore</b>: <i>It isn't a surprise <b>anymore</b>.</i>",
 ),
 leitura=dict(
  tit="The fastest student in class",
  texto="Our English teacher, Mr Hall, has a new student this year: a girl called Yuki. She is only twelve, but she's already finished the A2 book. We started it in September!\nYuki is from Osaka. She's lived in London for only six months, but she's already made lots of friends. She's already joined the school orchestra, too — she plays the violin.\nLast week Mr Hall gave us a difficult project about our city. On Monday morning Yuki said, \"I've already done it!\" We hadn't even started. Her project had photos, a map and an interview with the mayor!\nIs Yuki perfect? Not really. She hasn't learned to ride a bike yet, and she's already lost two umbrellas this term. \"London is very rainy,\" she laughs. \"I need a third one!\"",
  perguntas=[
   ["What has Yuki already finished?", "the A2 book", ["the A2 book", "the school year", "her violin lessons"]],
   ["How long has she lived in London?", "six months", ["six months", "twelve years", "one year"]],
   ["What instrument does she play?", "the violin", ["the violin", "the piano", "the guitar"]],
   ["Who did she interview for her project?", "the mayor", ["the mayor", "Mr Hall", "a photographer"]],
   ["What hasn't she learned yet?", "to ride a bike", ["to ride a bike", "to play the violin", "to speak English"]],
  ],
  glossario=[["joined", "entrou em", "se ha unido a", "became a member of"], ["orchestra", "orquestra", "orquesta", "a big group of musicians"], ["mayor", "prefeito", "alcalde", "the leader of a city"], ["term", "período escolar", "trimestre", "part of the school year"], ["rainy", "chuvosa", "lluviosa", "with a lot of rain"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva sobre uma pessoa que faz tudo rápido (você, um amigo ou alguém da família) (cerca de 80 palavras). Diga o que essa pessoa já fez (already) e o que ainda não fez (yet).",
   es="Escribe sobre una persona que lo hace todo rápido (tú, un amigo o alguien de tu familia) (unas 80 palabras). Di qué ha hecho ya (already) y qué todavía no ha hecho (yet).",
   en="Write about a person who does everything fast (you, a friend or someone in your family) (about 80 words). Say what they've already done and what they haven't done yet."),
  min=70, usar=["has already", "She's already", "hasn't", "yet"],
  modelo="My cousin Bia is only nineteen, but she has already done so many things. She's already finished her first year at university, and she's already got a part-time job in a bookshop. She has already visited three countries with her friends. She's also learned to drive, and she has already bought a small car! But she hasn't learned to cook yet. Last week she tried to make rice and the kitchen was full of smoke. She hasn't tried again yet!",
  dicas=dict(pt="have/has + already + particípio; haven't/hasn't … yet; detalhes no passado (last week).", es="have/has + already + participio; haven't/hasn't … yet; detalles en pasado (last week).", en="have/has + already + participle; haven't/hasn't … yet; details in the past (last week)."),
 ),
 ex=[
  ["We need to ___ a restaurant.", "book", ["book", "booking", "booked"]],
  ["I've ___ booked it!", "already", ["already", "yet", "ever"]],
  ["What ___ a present?", "about", ["about", "for", "of"]],
  ["Mum has already ___ one.", "bought", ["bought", "buy", "buyed"]],
  ["A new fishing ___.", "rod", ["rod", "road", "rope"]],
  ["Have you ___ Aunt Rose yet?", "invited", ["invited", "invite", "inviting"]],
  ["She's already ___ Grandpa about the party!", "told", ["told", "tell", "telled"]],
  ["It isn't a surprise ___.", "anymore", ["anymore", "already", "yet"]],
  ["He's already ___ it.", "forgotten", ["forgotten", "forget", "forgot"]],
  ["Can you ___ your room, please?", "tidy", ["tidy", "tidied", "tide"]],
  ["___? You started five minutes ago!", "Already", ["Already", "Yet", "Just"]],
  ["Everything is ___ the bed.", "under", ["under", "over", "between"]],
 ],
 ex2=[
  ["I've ___ seen this film. (já)", "already", ["already", "yet", "ever"]],
  ["Have you seen this film ___?", "yet", ["yet", "already", "never"]],
  ["She ___ already left.", "has", ["has", "have", "is"]],
  ["We haven't eaten ___.", "yet", ["yet", "already", "just"]],
  ["They've already ___ the tickets.", "bought", ["bought", "buy", "buying"]],
  ["Already goes ___ have and the participle.", "between", ["between", "after", "before"]],
  ["Já? Tão rápido? = ___?", "Already", ["Already", "Yet", "Ever"]],
  ["Não é mais surpresa = It isn't a surprise ___.", "anymore", ["anymore", "already", "yet"]],
 ],
 falar=[
  ["We need to book a restaurant.", "Precisamos reservar um restaurante.", "Tenemos que reservar un restaurante."],
  ["I've already booked it!", "Eu já reservei!", "¡Ya lo he reservado!"],
  ["What about a present?", "E o presente?", "¿Y el regalo?"],
  ["Mum has already bought one.", "A mamãe já comprou um.", "Mamá ya ha comprado uno."],
  ["Have you invited Aunt Rose yet?", "Você já convidou a tia Rose?", "¿Has invitado ya a la tía Rose?"],
  ["She's already told Grandpa about the party!", "Ela já contou para o vovô sobre a festa!", "¡Ya le ha contado al abuelo lo de la fiesta!"],
  ["It isn't a surprise anymore.", "Não é mais surpresa.", "Ya no es una sorpresa."],
  ["He's already forgotten it.", "Ele já esqueceu.", "Ya se le ha olvidado."],
  ["I've already tidied it.", "Eu já arrumei.", "Ya la he ordenado."],
  ["Already? You started five minutes ago!", "Já? Você começou há cinco minutos!", "¿Ya? ¡Empezaste hace cinco minutos!"],
 ],
 trans=[
  ["sujeito", "I've already booked it.", ["She's already booked it.", "She has already booked it."], "She"],
  ["sujeito", "Mum has already bought one.", ["We've already bought one.", "We have already bought one."], "We"],
  ["neg", "I've already packed.", ["I haven't packed yet.", "I have not packed yet."]],
  ["perg", "She's already told him.", ["Has she told him yet?", "Has she already told him?"]],
  ["corrigir", "I've booked already it.", ["I've already booked it.", "I have already booked it."]],
  ["corrigir", "I've packed yet.", ["I've already packed.", "I have already packed."]],
  ["corrigir", "She has already forget it.", ["She has already forgotten it.", "She's already forgotten it."]],
  ["completar", "(Eu já li esse livro) ___.", ["I've already read this book.", "I have already read this book.", "I've already read that book."]],
  ["completar", "(Eles já foram embora) ___.", ["They've already left.", "They have already left.", "They've already gone."]],
  ["completar", "(Não é mais segredo) ___.", ["It isn't a secret anymore.", "It's not a secret anymore.", "It is not a secret anymore."]],
 ],
))

L.append(dict(
 id=214, tit="Just, already or yet?", pt="just, already e yet juntos", es="just, already y yet juntos", en="just, already and yet together",
 cenas=[dict(pt="A festa de hoje à noite", es="La fiesta de esta noche", en="Tonight's party"), dict(pt="No estacionamento", es="En el aparcamiento", en="In the car park")],
 dlg=[
  ["Nina", "The guests arrive at eight. Let's check the list. Have you made the salad yet?", "Os convidados chegam às oito. Vamos ver a lista. Você já fez a salada?", "Los invitados llegan a las ocho. Revisemos la lista. ¿Ya has hecho la ensalada?"],
  ["Leo", "Yes, I've just made it. It's in the fridge.", "Sim, acabei de fazer. Está na geladeira.", "Sí, la acabo de hacer. Está en la nevera."],
  ["Nina", "And the drinks?", "E as bebidas?", "¿Y las bebidas?"],
  ["Leo", "I've already bought them. I went to the shop this morning.", "Eu já comprei. Fui à loja hoje de manhã.", "Ya las he comprado. Fui a la tienda esta mañana."],
  ["Nina", "Great. I haven't cleaned the bathroom yet.", "Ótimo. Eu ainda não limpei o banheiro.", "Genial. Todavía no he limpiado el baño."],
  ["Leo", "Don't worry, I've already done it.", "Não se preocupe, eu já fiz isso.", "No te preocupes, ya lo he hecho yo."],
  ["Nina", "You're amazing! Has the cake arrived yet?", "Você é incrível! O bolo já chegou?", "¡Eres increíble! ¿Ha llegado ya la tarta?"],
  ["Leo", "Not yet… oh, listen! That's the doorbell. It's just arrived!", "Ainda não… ah, escuta! É a campainha. Acabou de chegar!", "Todavía no… ¡ah, escucha! Es el timbre. ¡Acaba de llegar!"],
 ],
 cena2=[
  ["Driver", "Excuse me, are you leaving? I've been here for ages.", "Com licença, você está saindo? Estou aqui há muito tempo.", "Perdone, ¿se va? Llevo un montón de tiempo aquí."],
  ["Woman", "Yes, but I haven't found my car keys yet.", "Sim, mas ainda não encontrei a chave do carro.", "Sí, pero todavía no he encontrado las llaves del coche."],
  ["Driver", "Oh. Have you checked your coat?", "Ah. Você já olhou no casaco?", "Ah. ¿Ha mirado en el abrigo?"],
  ["Woman", "Yes, I've already checked… oh! Here they are. I've just found them!", "Sim, já olhei… ah! Aqui estão. Acabei de encontrar!", "Sí, ya he mirado… ¡ah! Aquí están. ¡Las acabo de encontrar!"],
 ],
 voc=[
  ["guest", "convidado", "invitado", "a person you invite"],
  ["Let's check the list.", "Vamos ver a lista.", "Revisemos la lista.", "Let's look at the list"],
  ["make → made", "fazer → feito", "hacer → hecho", "past participle of make"],
  ["salad", "salada", "ensalada", "a cold dish of vegetables"],
  ["fridge", "geladeira", "nevera", "it keeps food cold"],
  ["drinks", "bebidas", "bebidas", "things you drink"],
  ["clean → cleaned", "limpar → limpo", "limpiar → limpiado", "make something not dirty"],
  ["do → done", "fazer → feito", "hacer → hecho", "past participle of do"],
  ["amazing", "incrível", "increíble", "fantastic"],
  ["doorbell", "campainha", "timbre", "you ring it at the door"],
  ["Listen!", "Escuta!", "¡Escucha!", "pay attention to the sound"],
  ["leave", "sair, ir embora", "irse, salir", "go away from a place"],
  ["for ages", "há muito tempo", "un montón de tiempo", "for a very long time"],
  ["car keys", "chave do carro", "llaves del coche", "you open and start the car with them"],
  ["coat", "casaco", "abrigo", "a warm jacket"],
  ["Here they are!", "Aqui estão!", "¡Aquí están!", "I've found them"],
 ],
 gram=dict(
  pt="<b>just · already · yet — resumo</b><br>• <b>just</b> = acabou de: <i>I<b>'ve just</b> made it.</i><br>• <b>already</b> = já (antes do esperado): <i>I<b>'ve already</b> bought them.</i><br>• <b>yet</b> = já? / ainda não: <i>Have you made it <b>yet</b>? · I haven't cleaned it <b>yet</b>.</i>" + HR +
     "<b>Posição</b><br>• <b>just</b> e <b>already</b>: entre <b>have/has</b> e o <b>particípio</b><br>• <b>yet</b>: no <b>final</b> da frase" + HR +
     "<b>Que tipo de frase?</b><br>• Afirmativa → <b>just</b> ou <b>already</b><br>• Pergunta → <b>yet</b> (ou <i>already</i>, quando a pessoa está surpresa: <i>Have you already finished?</i>)<br>• Negativa → <b>yet</b>" + HR +
     "<b>Present perfect + passado</b><br>• A novidade no present perfect, o detalhe no passado: <i>I've already bought them. I <b>went</b> to the shop this morning.</i>",
  es="<b>just · already · yet — resumen</b><br>• <b>just</b> = acabar de: <i>I<b>'ve just</b> made it.</i><br>• <b>already</b> = ya (antes de lo esperado): <i>I<b>'ve already</b> bought them.</i><br>• <b>yet</b> = ¿ya? / todavía no: <i>Have you made it <b>yet</b>? · I haven't cleaned it <b>yet</b>.</i>" + HR +
     "<b>Posición</b><br>• <b>just</b> y <b>already</b>: entre <b>have/has</b> y el <b>participio</b><br>• <b>yet</b>: al <b>final</b> de la frase" + HR +
     "<b>¿Qué tipo de frase?</b><br>• Afirmativa → <b>just</b> o <b>already</b><br>• Pregunta → <b>yet</b> (o <i>already</i>, cuando la persona está sorprendida: <i>Have you already finished?</i>)<br>• Negativa → <b>yet</b>" + HR +
     "<b>Present perfect + pasado</b><br>• La novedad en present perfect, el detalle en pasado: <i>I've already bought them. I <b>went</b> to the shop this morning.</i>",
  en="<b>just · already · yet — summary</b><br>• <b>just</b>: <i>I<b>'ve just</b> made it.</i> · <b>already</b>: <i>I<b>'ve already</b> bought them.</i> · <b>yet</b>: <i>Have you made it <b>yet</b>? · I haven't cleaned it <b>yet</b>.</i>" + HR +
     "<b>Position</b>: <b>just</b> and <b>already</b> between <b>have/has</b> and the participle; <b>yet</b> at the end." + HR +
     "<b>Which sentence?</b> Positive → just / already · Question → yet (or already for surprise) · Negative → yet" + HR +
     "<b>News + details</b>: <i>I've already bought them. I <b>went</b> to the shop this morning.</i>",
 ),
 leitura=dict(
  tit="Moving day",
  texto="Hi Grandma,\nToday is moving day! I'm writing from our new flat, sitting on a box. We've just arrived and the house is a complete mess.\nThe men from the moving company have already carried in the beds and the sofa, but they haven't brought the washing machine yet. It's still in the van.\nDad has already connected the internet — of course, that's the most important thing for him! Mum has just found the kettle, so we've had our first cup of tea in the new kitchen.\nI haven't seen my new school yet. It's only ten minutes away, so we're going to walk there tomorrow. I've already met our neighbour, Mrs Patel. She's just brought us a cake. She's very kind!\nHave you booked your train yet? Come soon!\nLove,\nRavi",
  perguntas=[
   ["Where is Ravi writing from?", "a box in the new flat", ["a box in the new flat", "the van", "his new school"]],
   ["What haven't the men brought yet?", "the washing machine", ["the washing machine", "the beds", "the sofa"]],
   ["What has Dad already done?", "connected the internet", ["connected the internet", "found the kettle", "made a cake"]],
   ["How far is the new school?", "ten minutes away", ["ten minutes away", "an hour away", "next to the flat"]],
   ["What has Mrs Patel just done?", "brought them a cake", ["brought them a cake", "booked a train", "carried the sofa"]],
  ],
  glossario=[["mess", "bagunça", "desorden", "when things are not tidy"], ["carried", "carregaram", "han llevado", "took in their arms"], ["washing machine", "máquina de lavar", "lavadora", "a machine that washes clothes"], ["connected", "conectou", "ha conectado", "made it work"], ["kettle", "chaleira", "hervidor", "you boil water in it"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Imagine que é o dia de um evento importante (uma festa, uma mudança, um casamento). Escreva uma mensagem para um amigo (cerca de 90 palavras) contando o que acabou de acontecer, o que já está pronto e o que ainda não está. Use just, already e yet.",
   es="Imagina que es el día de un evento importante (una fiesta, una mudanza, una boda). Escribe un mensaje a un amigo (unas 90 palabras) contando qué acaba de pasar, qué está listo ya y qué todavía no. Usa just, already y yet.",
   en="Imagine it's the day of an important event (a party, a move, a wedding). Write a message to a friend (about 90 words) saying what has just happened, what's already ready and what isn't yet. Use just, already and yet."),
  min=80, usar=["just", "already", "yet", "haven't"],
  modelo="Hi Carla! My brother's wedding is today and I'm so excited. I've just put on my new dress and I've already done my hair. Mum has already left for the church with the flowers. The photographer has just arrived, but the cars haven't come yet. My brother is very nervous. He hasn't eaten anything yet, and he's lost his tie twice this morning! Dad has just found it in the kitchen. Have you left home yet? See you at the church at eleven!",
  dicas=dict(pt="just/already entre have e o particípio; yet no final; detalhes no passado (this morning).", es="just/already entre have y el participio; yet al final; detalles en pasado (this morning).", en="just/already between have and the participle; yet at the end; details in the past (this morning)."),
 ),
 ex=[
  ["The ___ arrive at eight.", "guests", ["guests", "guest", "guesses"]],
  ["Have you made the salad ___?", "yet", ["yet", "just", "already"]],
  ["Yes, I've just ___ it.", "made", ["made", "make", "maked"]],
  ["It's in the ___.", "fridge", ["fridge", "freeze", "fry"]],
  ["I've already ___ them.", "bought", ["bought", "brought", "buy"]],
  ["I haven't ___ the bathroom yet.", "cleaned", ["cleaned", "clean", "cleaning"]],
  ["Don't worry, I've already ___ it.", "done", ["done", "did", "do"]],
  ["You're ___!", "amazing", ["amazing", "amazed", "amaze"]],
  ["That's the ___.", "doorbell", ["doorbell", "door", "bell door"]],
  ["Are you leaving? I've been here for ___.", "ages", ["ages", "age", "aged"]],
  ["I haven't found my car ___ yet.", "keys", ["keys", "key's", "kays"]],
  ["Here they ___!", "are", ["are", "is", "have"]],
 ],
 ex2=[
  ["I've ___ finished. (acabei de)", "just", ["just", "yet", "ever"]],
  ["Have they arrived ___?", "yet", ["yet", "just", "already"]],
  ["She's ___ done it. (já, antes do esperado)", "already", ["already", "yet", "ever"]],
  ["We haven't decided ___.", "yet", ["yet", "already", "just"]],
  ["Has he ___ left? (pergunta surpresa: já?)", "already", ["already", "yet", "ever"]],
  ["The cake has just ___.", "arrived", ["arrived", "arrive", "arriving"]],
  ["I've already bought them. I ___ to the shop this morning.", "went", ["went", "have gone", "go"]],
  ["Yet goes at the ___ of the sentence.", "end", ["end", "beginning", "middle"]],
 ],
 falar=[
  ["Let's check the list.", "Vamos ver a lista.", "Revisemos la lista."],
  ["Have you made the salad yet?", "Você já fez a salada?", "¿Ya has hecho la ensalada?"],
  ["Yes, I've just made it. It's in the fridge.", "Sim, acabei de fazer. Está na geladeira.", "Sí, la acabo de hacer. Está en la nevera."],
  ["I've already bought the drinks.", "Eu já comprei as bebidas.", "Ya he comprado las bebidas."],
  ["I haven't cleaned the bathroom yet.", "Eu ainda não limpei o banheiro.", "Todavía no he limpiado el baño."],
  ["Don't worry, I've already done it.", "Não se preocupe, eu já fiz isso.", "No te preocupes, ya lo he hecho yo."],
  ["Has the cake arrived yet?", "O bolo já chegou?", "¿Ha llegado ya la tarta?"],
  ["That's the doorbell. It's just arrived!", "É a campainha. Acabou de chegar!", "Es el timbre. ¡Acaba de llegar!"],
  ["I haven't found my car keys yet.", "Ainda não encontrei a chave do carro.", "Todavía no he encontrado las llaves del coche."],
  ["Here they are. I've just found them!", "Aqui estão. Acabei de encontrar!", "Aquí están. ¡Las acabo de encontrar!"],
 ],
 trans=[
  ["perg", "You've cleaned the bathroom.", ["Have you cleaned the bathroom yet?", "Have you cleaned the bathroom?"]],
  ["neg", "The cake has arrived.", ["The cake hasn't arrived yet.", "The cake hasn't arrived.", "The cake has not arrived yet."]],
  ["sim", "Have you bought the drinks yet?", ["Yes, I have."]],
  ["nao", "Has she found her keys yet?", ["No, she hasn't.", "No, she has not.", "Not yet."]],
  ["corrigir", "I've made just the salad.", ["I've just made the salad.", "I have just made the salad."]],
  ["corrigir", "Have you already cleaned it yet?", ["Have you cleaned it yet?", "Have you already cleaned it?"]],
  ["corrigir", "I haven't already found them.", ["I haven't found them yet.", "I have not found them yet."]],
  ["completar", "(Eles acabaram de sair) ___.", ["They've just left.", "They have just left.", "They've just gone."]],
  ["completar", "(Eu já liguei para ela) ___.", ["I've already called her.", "I have already called her.", "I've already phoned her."]],
  ["completar", "(Você já terminou?) ___?", ["Have you finished yet?", "Have you already finished?"]],
 ],
))

L.append(dict(
 id=215, tit="Guess what? I've got a new job!", pt="Dar notícias: present perfect + detalhes no passado", es="Dar noticias: present perfect + detalles en pasado", en="Giving news: present perfect + details in the past",
 cenas=[dict(pt="A grande notícia", es="La gran noticia", en="The big news"), dict(pt="Notícia ruim", es="Mala noticia", en="Bad news")],
 dlg=[
  ["Rosa", "Guess what? I've got a new job!", "Adivinha só! Consegui um emprego novo!", "¿Sabes qué? ¡Tengo un trabajo nuevo!"],
  ["Dan", "Really? That's fantastic! Where?", "Sério? Que fantástico! Onde?", "¿De verdad? ¡Qué fantástico! ¿Dónde?"],
  ["Rosa", "At the new aquarium. I had the interview on Monday.", "No aquário novo. Fiz a entrevista na segunda-feira.", "En el acuario nuevo. Tuve la entrevista el lunes."],
  ["Dan", "And when did they tell you?", "E quando eles te avisaram?", "¿Y cuándo te lo dijeron?"],
  ["Rosa", "They called me an hour ago. I start next month!", "Eles me ligaram há uma hora. Começo no mês que vem!", "Me llamaron hace una hora. ¡Empiezo el mes que viene!"],
  ["Dan", "Congratulations! What are you going to do there?", "Parabéns! O que você vai fazer lá?", "¡Enhorabuena! ¿Qué vas a hacer allí?"],
  ["Rosa", "I'm going to look after the sharks!", "Vou cuidar dos tubarões!", "¡Voy a cuidar de los tiburones!"],
  ["Dan", "Wow. Have you told your mum yet?", "Uau. Você já contou para a sua mãe?", "Hala. ¿Se lo has contado ya a tu madre?"],
 ],
 cena2=[
  ["Phil", "I've had some bad news. I've failed my driving test.", "Recebi uma notícia ruim. Fui reprovado no exame de direção.", "He recibido una mala noticia. He suspendido el examen de conducir."],
  ["Eva", "Oh no! What happened?", "Ah, não! O que aconteceu?", "¡Oh, no! ¿Qué pasó?"],
  ["Phil", "I was very nervous and I drove through a red light.", "Eu estava muito nervoso e passei no sinal vermelho.", "Estaba muy nervioso y me salté un semáforo en rojo."],
  ["Eva", "Never mind. You can take it again.", "Não faz mal. Você pode fazer de novo.", "No pasa nada. Puedes repetirlo."],
 ],
 voc=[
  ["Guess what?", "Adivinha só!", "¿Sabes qué?", "I have news for you!"],
  ["I've got a new job.", "Consegui um emprego novo.", "Tengo un trabajo nuevo.", "someone has given me a job"],
  ["aquarium", "aquário", "acuario", "a place with fish and sea animals"],
  ["interview", "entrevista", "entrevista", "a meeting to get a job"],
  ["an hour ago", "há uma hora", "hace una hora", "sixty minutes before now"],
  ["Congratulations!", "Parabéns!", "¡Enhorabuena!", "said for good news"],
  ["look after", "cuidar de", "cuidar de", "take care of"],
  ["shark", "tubarão", "tiburón", "a big dangerous fish"],
  ["bad news", "notícia ruim", "mala noticia", "news that makes you sad"],
  ["fail → failed", "reprovar, ser reprovado", "suspender", "not pass an exam"],
  ["driving test", "exame de direção", "examen de conducir", "an exam to get a licence"],
  ["What happened?", "O que aconteceu?", "¿Qué pasó?", "tell me the details"],
  ["red light", "sinal vermelho", "semáforo en rojo", "the traffic light that says stop"],
  ["Never mind.", "Não faz mal.", "No pasa nada.", "It's not important"],
  ["take it again", "fazer de novo", "repetirlo", "do the exam another time"],
  ["That's fantastic!", "Que fantástico!", "¡Qué fantástico!", "That's very good!"],
 ],
 gram=dict(
  pt="<b>Dar notícias em inglês</b><br>• <b>A notícia</b> → present perfect (não dizemos quando): <i>I<b>'ve got</b> a new job! · I<b>'ve failed</b> my driving test.</i><br>• <b>Os detalhes</b> → past simple (quando, onde, como): <i>I <b>had</b> the interview on Monday. · They <b>called</b> me an hour ago.</i>" + HR +
     "<b>Perguntas</b><br>• Sobre a notícia: <i><b>Have</b> you <b>told</b> your mum yet?</i><br>• Sobre os detalhes: <i>When <b>did</b> they <b>tell</b> you? · What <b>happened</b>?</i>" + HR +
     "<b>Reagir</b><br>• Boa notícia: <i>Really? That's fantastic! Congratulations! Well done!</i><br>• Má notícia: <i>Oh no! I'm sorry. Never mind.</i>" + HR +
     "<b>Cuidado</b><br>• Com <i>ago, yesterday, on Monday, last week</i> → sempre past simple: <i>They <b>called</b> me an hour ago</i> (não <i>have called … ago</i>).",
  es="<b>Dar noticias en inglés</b><br>• <b>La noticia</b> → present perfect (no decimos cuándo): <i>I<b>'ve got</b> a new job! · I<b>'ve failed</b> my driving test.</i><br>• <b>Los detalles</b> → past simple (cuándo, dónde, cómo): <i>I <b>had</b> the interview on Monday. · They <b>called</b> me an hour ago.</i>" + HR +
     "<b>Preguntas</b><br>• Sobre la noticia: <i><b>Have</b> you <b>told</b> your mum yet?</i><br>• Sobre los detalles: <i>When <b>did</b> they <b>tell</b> you? · What <b>happened</b>?</i>" + HR +
     "<b>Reaccionar</b><br>• Buena noticia: <i>Really? That's fantastic! Congratulations! Well done!</i><br>• Mala noticia: <i>Oh no! I'm sorry. Never mind.</i>" + HR +
     "<b>Cuidado</b><br>• Con <i>ago, yesterday, on Monday, last week</i> → siempre past simple: <i>They <b>called</b> me an hour ago</i> (no <i>have called … ago</i>).",
  en="<b>Giving news</b><br>• <b>The news</b> → present perfect (no time): <i>I<b>'ve got</b> a new job! · I<b>'ve failed</b> my driving test.</i><br>• <b>The details</b> → past simple: <i>I <b>had</b> the interview on Monday. · They <b>called</b> me an hour ago.</i>" + HR +
     "<b>Questions</b>: <i>Have you told your mum yet? · When did they tell you? · What happened?</i>" + HR +
     "<b>Reacting</b>: <i>Really? That's fantastic! Congratulations!</i> · <i>Oh no! I'm sorry. Never mind.</i>" + HR +
     "With <i>ago, yesterday, last week</i> → always past simple.",
 ),
 leitura=dict(
  tit="Our town in the news",
  texto="It's been a busy week in Greenford. Here is the local news.\nGood news first: the old cinema on King Street has opened again! A group of neighbours bought it last year and they've spent twelve months repairing it. On Saturday night more than three hundred people watched the first film.\nThe town's football team has won the regional cup for the first time in forty years. They beat Hilltown 2–1 on Sunday, and the captain, Josh Reed, scored both goals.\nNow some bad news: the bakery on Station Road has closed. The owner, Mr Brown, retired last Friday after thirty-five years. \"I've made a lot of bread in my life,\" he said. \"Now I want to sleep until nine!\"\nAnd finally, someone has found a lost parrot in the park. It speaks Spanish. Is it yours?",
  perguntas=[
   ["What has happened to the old cinema?", "It has opened again.", ["It has opened again.", "It has closed.", "It has burned down."]],
   ["Who bought the cinema?", "a group of neighbours", ["a group of neighbours", "the football team", "Mr Brown"]],
   ["How many goals did Josh Reed score?", "two", ["two", "one", "three"]],
   ["Why has the bakery closed?", "The owner has retired.", ["The owner has retired.", "Nobody bought bread.", "It burned down."]],
   ["What is special about the parrot?", "It speaks Spanish.", ["It speaks Spanish.", "It is very old.", "It is blue."]],
  ],
  glossario=[["busy", "agitada, movimentada", "ajetreada", "with a lot happening"], ["repairing", "consertando", "reparando", "fixing"], ["beat", "venceram", "ganaron a", "won against"], ["retired", "se aposentou", "se jubiló", "stopped working because of age"], ["parrot", "papagaio", "loro", "a colourful bird that can talk"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva uma mensagem com uma notícia sua, boa ou ruim (cerca de 90 palavras). Comece com a notícia no present perfect e depois conte os detalhes no passado (quando, onde, como). Termine com o que vai acontecer agora.",
   es="Escribe un mensaje con una noticia tuya, buena o mala (unas 90 palabras). Empieza con la noticia en present perfect y luego cuenta los detalles en pasado (cuándo, dónde, cómo). Termina con lo que va a pasar ahora.",
   en="Write a message with some news of your own, good or bad (about 90 words). Start with the news in the present perfect, then give the details in the past (when, where, how). End with what's going to happen now."),
  min=80, usar=["Guess what?", "I've", "ago", "I'm going to"],
  modelo="Hi Marcos! Guess what? I've passed my driving test! I took it this morning at nine o'clock. I was very nervous at the start, but the examiner was really nice. We drove around the city centre for forty minutes and I parked perfectly behind a bus. She told me the result twenty minutes ago and I almost cried! I've already called my parents. My dad says I can use his car at the weekend. I'm going to drive to the beach on Saturday. Do you want to come?",
  dicas=dict(pt="Notícia: present perfect; detalhes: past simple + ago, this morning, yesterday; planos: going to.", es="Noticia: present perfect; detalles: past simple + ago, this morning, yesterday; planes: going to.", en="News: present perfect; details: past simple + ago, this morning, yesterday; plans: going to."),
 ),
 ex=[
  ["___ what? I've got a new job!", "Guess", ["Guess", "Know", "Think"]],
  ["Really? That's ___!", "fantastic", ["fantastic", "fantasy", "fan"]],
  ["I had the ___ on Monday.", "interview", ["interview", "review", "view"]],
  ["When ___ they tell you?", "did", ["did", "have", "do"]],
  ["They called me an hour ___.", "ago", ["ago", "before", "since"]],
  ["___! What are you going to do there?", "Congratulations", ["Congratulations", "Happy birthday", "Sorry"]],
  ["I'm going to look ___ the sharks!", "after", ["after", "at", "for"]],
  ["Have you told your mum ___?", "yet", ["yet", "already", "ago"]],
  ["I've ___ my driving test.", "failed", ["failed", "fell", "fallen"]],
  ["Oh no! What ___?", "happened", ["happened", "happens", "has happen"]],
  ["I drove through a red ___.", "light", ["light", "line", "lamp"]],
  ["Never ___. You can take it again.", "mind", ["mind", "mine", "minded"]],
 ],
 ex2=[
  ["I've passed my exam! I ___ it yesterday.", "took", ["took", "have taken", "take"]],
  ["She ___ a new flat. (notícia, sem tempo)", "has found", ["has found", "found", "finds"]],
  ["They called me two hours ___.", "ago", ["ago", "since", "before"]],
  ["When ___ you get the job?", "did", ["did", "have", "has"]],
  ["___ you heard the news?", "Have", ["Have", "Did", "Has"]],
  ["Boa notícia! → ___!", "Congratulations", ["Congratulations", "Never mind", "I'm sorry"]],
  ["Má notícia → Oh no! I'm ___.", "sorry", ["sorry", "fine", "glad"]],
  ["We ___ married last Saturday.", "got", ["got", "have got", "get"]],
 ],
 falar=[
  ["Guess what? I've got a new job!", "Adivinha só! Consegui um emprego novo!", "¿Sabes qué? ¡Tengo un trabajo nuevo!"],
  ["Really? That's fantastic!", "Sério? Que fantástico!", "¿De verdad? ¡Qué fantástico!"],
  ["I had the interview on Monday.", "Fiz a entrevista na segunda-feira.", "Tuve la entrevista el lunes."],
  ["They called me an hour ago.", "Eles me ligaram há uma hora.", "Me llamaron hace una hora."],
  ["Congratulations! When do you start?", "Parabéns! Quando você começa?", "¡Enhorabuena! ¿Cuándo empiezas?"],
  ["I'm going to look after the sharks!", "Vou cuidar dos tubarões!", "¡Voy a cuidar de los tiburones!"],
  ["I've had some bad news.", "Recebi uma notícia ruim.", "He recibido una mala noticia."],
  ["I've failed my driving test.", "Fui reprovado no exame de direção.", "He suspendido el examen de conducir."],
  ["Oh no! What happened?", "Ah, não! O que aconteceu?", "¡Oh, no! ¿Qué pasó?"],
  ["Never mind. You can take it again.", "Não faz mal. Você pode fazer de novo.", "No pasa nada. Puedes repetirlo."],
 ],
 trans=[
  ["perg", "You've told your mum.", ["Have you told your mum yet?", "Have you told your mum?"]],
  ["neg", "I've passed my driving test.", ["I haven't passed my driving test.", "I have not passed my driving test.", "I haven't passed my driving test yet."]],
  ["sujeito", "I've got a new job.", ["She's got a new job.", "She has got a new job."], "She"],
  ["corrigir", "They have called me an hour ago.", ["They called me an hour ago."]],
  ["corrigir", "When have you got the job?", ["When did you get the job?"]],
  ["corrigir", "I've failed my test yesterday.", ["I failed my test yesterday."]],
  ["corrigir", "What did happen?", ["What happened?"]],
  ["completar", "(Adivinha só! Eu passei no exame!) ___!", ["Guess what? I've passed my exam!", "Guess what? I have passed my exam!", "Guess what? I've passed the exam!"]],
  ["completar", "(Ela me contou há dez minutos) ___.", ["She told me ten minutes ago."]],
  ["completar", "(Eles se mudaram para Lisboa) ___.", ["They've moved to Lisbon.", "They have moved to Lisbon.", "They moved to Lisbon."]],
 ],
))

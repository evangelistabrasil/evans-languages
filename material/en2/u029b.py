# Evans Languages — inglês v2 · A2 · Unidade 29 "Must and mustn't" · lições 286–290
L = []
HR = '<hr class="gram-sep">'

L.append(dict(
 id=286, tit="You must try the paella!", pt="must para recomendações fortes", es="must para recomendaciones fuertes", en="must for strong recommendations",
 cenas=[dict(pt="Planejando a viagem", es="Planeando el viaje", en="Planning the trip"), dict(pt="A série nova", es="La serie nueva", en="The new series")],
 dlg=[
  ["Olivia", "I'm going to Valencia next month. You lived there, didn't you?", "Vou para Valência no mês que vem. Você morou lá, não foi?", "Me voy a Valencia el mes que viene. Tú viviste allí, ¿verdad?"],
  ["Pablo", "Yes, for three years! Oh, you must try the paella. It comes from Valencia.", "Sim, por três anos! Ah, você tem que provar a paella. Ela é de Valência.", "¡Sí, tres años! Ay, tienes que probar la paella. Es de Valencia."],
  ["Olivia", "Where's the best place to eat it?", "Qual é o melhor lugar para comer?", "¿Dónde es mejor comerla?"],
  ["Pablo", "Go to the beach restaurants at lunchtime. But you mustn't order it in the evening — locals only eat it at lunch.", "Vá aos restaurantes da praia na hora do almoço. Mas não peça à noite — os moradores só comem no almoço.", "Ve a los restaurantes de la playa a mediodía. Pero no la pidas por la noche: la gente de allí solo la come al mediodía."],
  ["Olivia", "Good to know! What else must I see?", "Bom saber! O que mais eu tenho que ver?", "¡Es bueno saberlo! ¿Qué más tengo que ver?"],
  ["Pablo", "You must visit the City of Arts and Sciences. The buildings are amazing.", "Você tem que visitar a Cidade das Artes e das Ciências. Os prédios são incríveis.", "Tienes que visitar la Ciudad de las Artes y las Ciencias. Los edificios son increíbles."],
  ["Olivia", "Do I have to book tickets?", "Tenho que reservar ingressos?", "¿Tengo que reservar entradas?"],
  ["Pablo", "For the aquarium, yes. But you don't have to pay to walk around outside. And you must go to the old market!", "Para o aquário, sim. Mas não precisa pagar para passear do lado de fora. E você tem que ir ao mercado antigo!", "Para el acuario, sí. Pero no hace falta pagar para pasear por fuera. ¡Y tienes que ir al mercado antiguo!"],
 ],
 cena2=[
  ["Jade", "Have you seen the new series on Netflix?", "Você já viu a série nova da Netflix?", "¿Has visto la serie nueva de Netflix?"],
  ["Omar", "Not yet. Is it good?", "Ainda não. É boa?", "Todavía no. ¿Está bien?"],
  ["Jade", "It's brilliant! You must watch it. But you mustn't read anything online first.", "É genial! Você tem que assistir. Mas não leia nada na internet antes.", "¡Es buenísima! Tienes que verla. Pero no leas nada en internet antes."],
  ["Omar", "Why? Are there spoilers?", "Por quê? Tem spoilers?", "¿Por qué? ¿Hay spoilers?"],
 ],
 voc=[
  ["You must try…", "Você tem que provar…", "Tienes que probar…", "I strongly recommend it"],
  ["next month", "mês que vem", "el mes que viene", "the month after this one"],
  ["paella", "paella", "paella", "a Spanish rice dish"],
  ["come from", "ser de, vir de", "ser de, venir de", "have its origin in"],
  ["at lunchtime", "na hora do almoço", "a mediodía", "in the middle of the day"],
  ["order", "pedir (no restaurante)", "pedir", "ask for food in a restaurant"],
  ["locals", "moradores, pessoas do lugar", "la gente de allí", "people who live in a place"],
  ["Good to know!", "Bom saber!", "¡Es bueno saberlo!", "thanks for the useful information"],
  ["What else…?", "O que mais…?", "¿Qué más…?", "what other things?"],
  ["amazing", "incrível", "increíble", "very surprising and good"],
  ["book tickets", "reservar ingressos", "reservar entradas", "buy tickets before you go"],
  ["aquarium", "aquário", "acuario", "a building where you can see fish and sea animals"],
  ["walk around", "passear", "pasear", "walk in different directions to see a place"],
  ["market", "mercado", "mercado", "a place where people sell food and other things"],
  ["brilliant", "genial", "buenísimo, genial", "excellent"],
  ["spoilers", "spoilers", "spoilers", "information that tells you the end of a story"],
 ],
 gram=dict(
  pt="<b>must para recomendar com entusiasmo</b><br>• <i>You <b>must try</b> the paella! · You <b>must visit</b> the old market! · You <b>must watch</b> it!</i><br>• Não é regra: é um conselho muito forte (= você vai adorar, não perca!)." + HR +
     "<b>mustn't para avisar</b><br>• <i>You <b>mustn't order</b> it in the evening. · You <b>mustn't read</b> anything online first.</i> (= não faça, é um erro)" + HR +
     "<b>Recomendações: do mais forte ao mais fraco</b><br>• <i>You <b>must</b> see it!</i> → <i>You <b>should</b> see it.</i> → <i>You <b>could</b> see it.</i>" + HR +
     "<b>Perguntar</b><br>• <i>What else <b>must</b> I see? · What <b>should</b> I visit? · Do I <b>have to</b> book tickets?</i>",
  es="<b>must para recomendar con entusiasmo</b><br>• <i>You <b>must try</b> the paella! · You <b>must visit</b> the old market! · You <b>must watch</b> it!</i><br>• No es una norma: es un consejo muy fuerte (= te va a encantar, ¡no te lo pierdas!)." + HR +
     "<b>mustn't para avisar</b><br>• <i>You <b>mustn't order</b> it in the evening. · You <b>mustn't read</b> anything online first.</i> (= no lo hagas, es un error)" + HR +
     "<b>Recomendaciones: de más fuerte a más suave</b><br>• <i>You <b>must</b> see it!</i> → <i>You <b>should</b> see it.</i> → <i>You <b>could</b> see it.</i>" + HR +
     "<b>Preguntar</b><br>• <i>What else <b>must</b> I see? · What <b>should</b> I visit? · Do I <b>have to</b> book tickets?</i>",
  en="<b>must for strong recommendations</b>: <i>You must try the paella! · You must watch it!</i>" + HR +
     "<b>mustn't for warnings</b>: <i>You mustn't read anything online first.</i>" + HR +
     "Strong → weak: <i>must → should → could</i>",
 ),
 leitura=dict(
  tit="Five things you must do in Lisbon",
  texto="Lisbon is one of Europe's sunniest capitals, and it's full of surprises. Here are our top five tips.\n1. You must ride tram 28. This old yellow tram goes up and down the city's steep hills. Get on early in the morning — it gets too crowded later.\n2. You must eat a pastel de nata. These small custard tarts are delicious warm, with a little cinnamon on top.\n3. You must watch the sunset from a miradouro — a viewpoint. You don't have to pay, and the views are fantastic.\n4. You must wear comfortable shoes. The streets are made of small stones, and they're very slippery when it rains. You mustn't wear high heels!\n5. You must listen to fado, the traditional sad music of Lisbon, in a small restaurant in Alfama. But remember: you mustn't talk while the singer is singing.\nAnd one last tip: you don't have to speak Portuguese, but a simple \"obrigado\" always gets a smile.",
  perguntas=[
   ["Why should you get on tram 28 early?", "It gets too crowded later.", ["It gets too crowded later.", "It's cheaper.", "It stops at noon."]],
   ["What is a pastel de nata?", "a small custard tart", ["a small custard tart", "a kind of fish", "a sad song"]],
   ["How much does it cost to visit a miradouro?", "nothing", ["nothing", "five euros", "ten euros"]],
   ["Why must you wear comfortable shoes?", "The streets are slippery stones.", ["The streets are slippery stones.", "You walk for hours on the beach.", "The trams have no seats."]],
   ["What mustn't you do during fado?", "talk", ["talk", "eat", "clap"]],
  ],
  glossario=[["tram", "bonde", "tranvía", "an electric train that runs in city streets"], ["steep", "íngreme", "empinado", "going up or down very sharply"], ["custard tarts", "tortinhas de creme", "tartaletas de crema", "small pastries with a sweet egg cream inside"], ["viewpoint", "mirante", "mirador", "a high place with a good view"], ["slippery", "escorregadio", "resbaladizo", "difficult to walk on without falling"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um guia curto da sua cidade ou de uma cidade que você conhece (cerca de 90 palavras): \"Five things you must do in…\". Use must para recomendar, mustn't para avisar e pelo menos um don't have to.",
   es="Escribe una guía corta de tu ciudad o de una ciudad que conozcas (unas 90 palabras): \"Five things you must do in…\". Usa must para recomendar, mustn't para avisar y al menos un don't have to.",
   en="Write a short guide to your town or a town you know (about 90 words): \"Five things you must do in…\". Use must to recommend, mustn't to warn and at least one don't have to."),
  min=80, usar=["You must", "mustn't", "don't have to", "try"],
  modelo="Five things you must do in Salvador. 1. You must try acarajé, a spicy street snack. Buy it from the women in white dresses. 2. You must walk around Pelourinho, the old town, with its colourful houses. You don't have to pay, but a guide is a good idea. 3. You must watch capoeira by the sea. 4. You must see the sunset at Farol da Barra. 5. You must take the Lacerda Elevator to the upper city. And a warning: you mustn't leave your phone on the table at the beach!",
  dicas=dict(pt="You must + verbo (recomendação forte); You mustn't… (aviso); You don't have to… (não precisa).", es="You must + verbo (recomendación fuerte); You mustn't… (aviso); You don't have to… (no hace falta).", en="You must + verb (strong recommendation); You mustn't… (warning); You don't have to… (not necessary)."),
 ),
 ex=[
  ["I'm going to Valencia ___ month.", "next", ["next", "last", "the next of"]],
  ["Oh, you must ___ the paella.", "try", ["try", "to try", "tries"]],
  ["It ___ from Valencia.", "comes", ["comes", "come", "came of"]],
  ["Go to the beach restaurants at ___.", "lunchtime", ["lunchtime", "lunch hour of", "midnight"]],
  ["Locals only eat it at ___.", "lunch", ["lunch", "launch", "dinner"]],
  ["Good to ___!", "know", ["know", "knew", "now"]],
  ["What ___ must I see?", "else", ["else", "more", "other"]],
  ["The buildings are ___.", "amazing", ["amazing", "amazed", "amaze"]],
  ["Do I have to ___ tickets?", "book", ["book", "books", "booking"]],
  ["You don't have to pay to walk ___ outside.", "around", ["around", "about of", "round of"]],
  ["It's ___! You must watch it.", "brilliant", ["brilliant", "brightly", "brilliance"]],
  ["Are there ___?", "spoilers", ["spoilers", "spoils", "spoiled"]],
 ],
 ex2=[
  ["Recomendação forte: You ___ see this film! It's fantastic.", "must", ["must", "could", "mustn't"]],
  ["Aviso: You ___ miss the last bus. There are no taxis.", "mustn't", ["mustn't", "don't have to", "must"]],
  ["Mais forte → mais fraco: must → ___ → could", "should", ["should", "can", "would"]],
  ["It's free. You ___ pay.", "don't have to", ["don't have to", "mustn't", "must"]],
  ["What ___ I visit in Rome? (pergunta de conselho)", "should", ["should", "do", "am"]],
  ["You must ___ the local cheese!", "try", ["try", "trying", "tried"]],
  ["Paella ___ from Valencia.", "comes", ["comes", "is coming", "come"]],
  ["You must go there ___ the morning.", "in", ["in", "on", "at"]],
 ],
 falar=[
  ["I'm going to Valencia next month.", "Vou para Valência no mês que vem.", "Me voy a Valencia el mes que viene."],
  ["You must try the paella. It comes from Valencia.", "Você tem que provar a paella. Ela é de Valência.", "Tienes que probar la paella. Es de Valencia."],
  ["Where's the best place to eat it?", "Qual é o melhor lugar para comer?", "¿Dónde es mejor comerla?"],
  ["You mustn't order it in the evening.", "Não peça à noite.", "No la pidas por la noche."],
  ["Good to know! What else must I see?", "Bom saber! O que mais eu tenho que ver?", "¡Es bueno saberlo! ¿Qué más tengo que ver?"],
  ["You must visit the City of Arts and Sciences.", "Você tem que visitar a Cidade das Artes e das Ciências.", "Tienes que visitar la Ciudad de las Artes y las Ciencias."],
  ["Do I have to book tickets?", "Tenho que reservar ingressos?", "¿Tengo que reservar entradas?"],
  ["You don't have to pay to walk around outside.", "Não precisa pagar para passear do lado de fora.", "No hace falta pagar para pasear por fuera."],
  ["It's brilliant! You must watch it.", "É genial! Você tem que assistir.", "¡Es buenísima! Tienes que verla."],
  ["You mustn't read anything online first.", "Não leia nada na internet antes.", "No leas nada en internet antes."],
 ],
 trans=[
  ["perg", "I must see the old market.", ["Must I see the old market?", "Do I have to see the old market?"]],
  ["neg", "You must read the reviews first.", ["You mustn't read the reviews first.", "You must not read the reviews first."]],
  ["corrigir", "You must to try the paella!", ["You must try the paella!"]],
  ["corrigir", "What else I must see?", ["What else must I see?", "What else should I see?"]],
  ["corrigir", "The museum is free, so you mustn't pay.", ["The museum is free, so you don't have to pay."]],
  ["corrigir", "Paella come from Valencia.", ["Paella comes from Valencia."]],
  ["completar", "(Você tem que provar este bolo!) ___!", ["You must try this cake!"]],
  ["completar", "(Bom saber!) ___!", ["Good to know!"]],
  ["completar", "(Você tem que assistir!) ___!", ["You must watch it!", "You've got to watch it!"]],
  ["completar", "(Tenho que reservar?) ___?", ["Do I have to book?", "Must I book?", "Do I need to book?"]],
 ],
))

L.append(dict(
 id=287, tit="Did you have to wait long?", pt="had to / didn't have to: o passado", es="had to / didn't have to: el pasado", en="had to / didn't have to: the past",
 cenas=[dict(pt="Depois da entrevista", es="Después de la entrevista", en="After the interview"), dict(pt="No aeroporto", es="En el aeropuerto", en="At the airport")],
 dlg=[
  ["Mum", "So, how was the job interview?", "E aí, como foi a entrevista de emprego?", "¿Qué tal la entrevista de trabajo?"],
  ["Ella", "Long! I had to wait forty minutes before it started.", "Longa! Eu tive que esperar quarenta minutos antes de começar.", "¡Larga! Tuve que esperar cuarenta minutos antes de que empezara."],
  ["Mum", "Forty minutes! Did you have to do a test?", "Quarenta minutos! Você teve que fazer alguma prova?", "¡Cuarenta minutos! ¿Tuviste que hacer una prueba?"],
  ["Ella", "Yes, I had to write a short report in English in thirty minutes.", "Sim, eu tive que escrever um relatório curto em inglês em trinta minutos.", "Sí, tuve que escribir un informe corto en inglés en treinta minutos."],
  ["Mum", "That's not easy. Did you have to wear a suit?", "Isso não é fácil. Você teve que ir de terno?", "No es fácil. ¿Tuviste que llevar traje?"],
  ["Ella", "No, I didn't have to. They said smart clothes were fine.", "Não, não precisei. Disseram que roupa social estava bom.", "No, no hizo falta. Dijeron que con ropa elegante bastaba."],
  ["Mum", "And did they tell you the result?", "E eles te disseram o resultado?", "¿Y te dijeron el resultado?"],
  ["Ella", "Not yet. I'll have to wait until Friday. I hate waiting!", "Ainda não. Vou ter que esperar até sexta. Eu odeio esperar!", "Todavía no. Tendré que esperar hasta el viernes. ¡Odio esperar!"],
 ],
 cena2=[
  ["Hans", "How was your flight back?", "Como foi o seu voo de volta?", "¿Qué tal el vuelo de vuelta?"],
  ["Ivy", "Stressful. At security, I had to take everything out of my bag.", "Estressante. Na segurança, eu tive que tirar tudo da bolsa.", "Estresante. En el control de seguridad tuve que sacar todo de la bolsa."],
  ["Hans", "Did you have to throw anything away?", "Você teve que jogar alguma coisa fora?", "¿Tuviste que tirar algo?"],
  ["Ivy", "Yes — a big bottle of perfume. It was a present!", "Sim — um vidro grande de perfume. Era um presente!", "Sí, un bote grande de perfume. ¡Era un regalo!"],
 ],
 voc=[
  ["had to", "teve que", "tuvo que", "past of have to and must"],
  ["didn't have to", "não precisou", "no tuvo que, no hizo falta", "it wasn't necessary"],
  ["job interview", "entrevista de emprego", "entrevista de trabajo", "a meeting to get a job"],
  ["wait", "esperar", "esperar", "stay until something happens"],
  ["do a test", "fazer uma prova", "hacer una prueba", "answer questions to show what you know"],
  ["write a report", "escrever um relatório", "escribir un informe", "write a document with information"],
  ["suit", "terno", "traje", "a jacket and trousers of the same material"],
  ["smart clothes", "roupa social, arrumada", "ropa elegante", "nice, formal clothes"],
  ["result", "resultado", "resultado", "the answer at the end"],
  ["I'll have to…", "vou ter que…", "tendré que…", "future of have to"],
  ["hate", "odiar", "odiar", "really not like"],
  ["flight back", "voo de volta", "vuelo de vuelta", "the flight home"],
  ["stressful", "estressante", "estresante", "making you worried"],
  ["security", "segurança (do aeroporto)", "control de seguridad", "where they check bags at the airport"],
  ["take out of", "tirar de", "sacar de", "remove from inside"],
  ["throw away", "jogar fora", "tirar", "put in the rubbish"],
 ],
 gram=dict(
  pt="<b>must não tem passado → use had to</b><br>• <i>Today I <b>must</b> / <b>have to</b> work. → Yesterday I <b>had to</b> work.</i><br>• <i>I <b>had to</b> wait forty minutes. · She <b>had to</b> write a report.</i> (igual para todas as pessoas)" + HR +
     "<b>Negativa: didn't have to = não foi necessário</b><br>• <i>I <b>didn't have to</b> wear a suit.</i><br>• ✘ <i>I hadn't to</i> · ✘ <i>I didn't had to</i>" + HR +
     "<b>Pergunta</b><br>• <i><b>Did</b> you <b>have to</b> do a test? — Yes, I <b>did</b>. / No, I <b>didn't</b>.</i>" + HR +
     "<b>Futuro: will have to</b><br>• <i>I'<b>ll have to</b> wait until Friday.</i> (✘ <i>will must</i>)" + HR +
     "<b>Pronúncia</b>: <i>had to</i> /ˈhættə/ — o d quase vira t.",
  es="<b>must no tiene pasado → usa had to</b><br>• <i>Today I <b>must</b> / <b>have to</b> work. → Yesterday I <b>had to</b> work.</i><br>• <i>I <b>had to</b> wait forty minutes. · She <b>had to</b> write a report.</i> (igual para todas las personas)" + HR +
     "<b>Negativa: didn't have to = no hizo falta</b><br>• <i>I <b>didn't have to</b> wear a suit.</i><br>• ✘ <i>I hadn't to</i> · ✘ <i>I didn't had to</i>" + HR +
     "<b>Pregunta</b><br>• <i><b>Did</b> you <b>have to</b> do a test? — Yes, I <b>did</b>. / No, I <b>didn't</b>.</i>" + HR +
     "<b>Futuro: will have to</b><br>• <i>I'<b>ll have to</b> wait until Friday.</i> (✘ <i>will must</i>)" + HR +
     "<b>Pronunciación</b>: <i>had to</i> /ˈhættə/ — la d casi suena como t.",
  en="<b>Past</b>: <i>must / have to → had to</i>: <i>I had to wait forty minutes.</i>" + HR +
     "<b>Negative</b>: <i>I didn't have to wear a suit.</i> · <b>Question</b>: <i>Did you have to do a test? — Yes, I did.</i>" + HR +
     "<b>Future</b>: <i>I'll have to wait until Friday.</i>",
 ),
 leitura=dict(
  tit="School rules in my grandparents' time",
  texto="We asked readers about school rules when their grandparents were children. Here are some of the answers.\n\"My grandmother went to school in Italy in the 1950s. Pupils had to stand up every time the teacher came into the room. They had to write with a pen and ink, and if they made a mess, they had to stay after school.\" — Giulia\n\"My grandad had to walk five kilometres to school every day, even in the snow. He didn't have to wear a uniform, because his family couldn't pay for one. But he had to bring a piece of wood for the classroom fire in winter!\" — Tom\n\"In my grandfather's school in Brazil, boys and girls had to use different doors. They didn't have to do much homework, but they had to learn long poems by heart.\" — Rafael\nAre today's rules easier? Most readers think so. \"We don't have to bring wood,\" says Tom, \"but we have to remember a hundred passwords!\"",
  perguntas=[
   ["What did pupils in Giulia's grandmother's school have to do when the teacher came in?", "stand up", ["stand up", "sing", "open their books"]],
   ["How far did Tom's grandad walk to school?", "five kilometres", ["five kilometres", "one kilometre", "fifteen kilometres"]],
   ["Why didn't Tom's grandad wear a uniform?", "His family couldn't pay for one.", ["His family couldn't pay for one.", "There was no rule.", "He didn't like it."]],
   ["What did Tom's grandad have to bring in winter?", "a piece of wood", ["a piece of wood", "a blanket", "hot soup"]],
   ["What did pupils in Rafael's grandfather's school have to learn by heart?", "long poems", ["long poems", "maths tables", "songs"]],
  ],
  glossario=[["pupils", "alunos", "alumnos", "children at school"], ["ink", "tinta (de escrever)", "tinta", "coloured liquid for writing"], ["made a mess", "fizeram sujeira", "lo ensuciaban todo", "made things dirty or untidy"], ["wood", "madeira, lenha", "madera, leña", "the material that trees are made of"], ["by heart", "de cor", "de memoria", "from memory"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva sobre uma experiência difícil do passado (cerca de 90 palavras): uma entrevista, uma prova, uma viagem, o primeiro emprego… Conte o que você teve que fazer (had to), o que não precisou fazer (didn't have to) e o que vai ter que fazer no futuro (will have to).",
   es="Escribe sobre una experiencia difícil del pasado (unas 90 palabras): una entrevista, un examen, un viaje, el primer trabajo… Cuenta lo que tuviste que hacer (had to), lo que no hizo falta (didn't have to) y lo que tendrás que hacer en el futuro (will have to).",
   en="Write about a difficult experience in the past (about 90 words): an interview, an exam, a trip, your first job… Say what you had to do, what you didn't have to do, and what you will have to do in the future."),
  min=80, usar=["had to", "didn't have to", "I'll have to", "Did"],
  modelo="My first job was in a big supermarket when I was nineteen. I had to get up at five o'clock because the shop opened at seven. I had to fill the shelves, clean the floors and help customers. I didn't have to work at the checkout in my first month, which was good, because I was too nervous. My boss was strict: we had to wear a uniform. We didn't have to smile, but we always did. Did I like it? Not really, but I learned a lot. Next year I'll have to find a job in engineering — wish me luck!",
  dicas=dict(pt="had to + verbo; didn't have to + verbo; Did you have to…?; I'll have to… (nunca will must).", es="had to + verbo; didn't have to + verbo; Did you have to…?; I'll have to… (nunca will must).", en="had to + verb; didn't have to + verb; Did you have to…?; I'll have to… (never will must)."),
 ),
 ex=[
  ["So, how was the job ___?", "interview", ["interview", "interval", "inventory"]],
  ["I ___ to wait forty minutes.", "had", ["had", "must", "have"]],
  ["Did you have to ___ a test?", "do", ["do", "make of", "did"]],
  ["I had to write a short ___ in English.", "report", ["report", "repair", "record"]],
  ["Did you have to wear a ___?", "suit", ["suit", "suite", "sweet"]],
  ["No, I ___ have to.", "didn't", ["didn't", "hadn't", "mustn't"]],
  ["They said ___ clothes were fine.", "smart", ["smart", "smartly", "start"]],
  ["Did they tell you the ___?", "result", ["result", "resort", "rest"]],
  ["I'll ___ to wait until Friday.", "have", ["have", "must", "had"]],
  ["At ___, I had to take everything out of my bag.", "security", ["security", "secure", "safety of"]],
  ["Did you have to throw anything ___?", "away", ["away", "out of", "off"]],
  ["A big bottle of ___.", "perfume", ["perfume", "perform", "prefer"]],
 ],
 ex2=[
  ["Yesterday we ___ to get up at five.", "had", ["had", "must", "have"]],
  ["___ you have to pay for parking?", "Did", ["Did", "Had", "Must"]],
  ["She didn't ___ to wait.", "have", ["have", "had", "has"]],
  ["Did he have to work late? — Yes, he ___.", "did", ["did", "had", "was"]],
  ["Next week you'll ___ to study more.", "have", ["have", "must", "had"]],
  ["Ordem certa: ___", "I didn't have to wear a suit.", ["I didn't have to wear a suit.", "I hadn't to wear a suit.", "I didn't had to wear a suit."]],
  ["Passado de must: ___", "had to", ["had to", "musted", "must have"]],
  ["Pupils had to learn poems ___ heart.", "by", ["by", "with", "from"]],
 ],
 falar=[
  ["So, how was the job interview?", "E aí, como foi a entrevista de emprego?", "¿Qué tal la entrevista de trabajo?"],
  ["I had to wait forty minutes before it started.", "Eu tive que esperar quarenta minutos antes de começar.", "Tuve que esperar cuarenta minutos antes de que empezara."],
  ["Did you have to do a test?", "Você teve que fazer alguma prova?", "¿Tuviste que hacer una prueba?"],
  ["I had to write a short report in English.", "Eu tive que escrever um relatório curto em inglês.", "Tuve que escribir un informe corto en inglés."],
  ["Did you have to wear a suit?", "Você teve que ir de terno?", "¿Tuviste que llevar traje?"],
  ["No, I didn't have to.", "Não, não precisei.", "No, no hizo falta."],
  ["I'll have to wait until Friday. I hate waiting!", "Vou ter que esperar até sexta. Eu odeio esperar!", "Tendré que esperar hasta el viernes. ¡Odio esperar!"],
  ["How was your flight back?", "Como foi o seu voo de volta?", "¿Qué tal el vuelo de vuelta?"],
  ["At security, I had to take everything out of my bag.", "Na segurança, eu tive que tirar tudo da bolsa.", "En el control de seguridad tuve que sacar todo de la bolsa."],
  ["Did you have to throw anything away?", "Você teve que jogar alguma coisa fora?", "¿Tuviste que tirar algo?"],
 ],
 trans=[
  ["neg", "I had to wear a suit.", ["I didn't have to wear a suit.", "I did not have to wear a suit."]],
  ["perg", "You had to do a test.", ["Did you have to do a test?"]],
  ["sujeito", "I had to wait forty minutes.", ["We had to wait forty minutes."], "We"],
  ["sim", "Did you have to wait long?", ["Yes, I did."]],
  ["corrigir", "Last month we must work every weekend.", ["Last month we had to work every weekend."]],
  ["corrigir", "I didn't had to pay.", ["I didn't have to pay."]],
  ["corrigir", "Did you had to wait?", ["Did you have to wait?"]],
  ["corrigir", "Next year I will must study more.", ["Next year I will have to study more.", "Next year I'll have to study more."]],
  ["completar", "(Eu tive que esperar uma hora) ___.", ["I had to wait an hour.", "I had to wait for an hour.", "I had to wait one hour."]],
  ["completar", "(Vou ter que trabalhar no sábado) ___.", ["I'll have to work on Saturday.", "I will have to work on Saturday."]],
 ],
))

L.append(dict(
 id=288, tit="Rules of the game", pt="Explicar as regras de um jogo", es="Explicar las reglas de un juego", en="Explaining the rules of a game",
 cenas=[dict(pt="Noite de jogos", es="Noche de juegos", en="Games night"), dict(pt="No parque", es="En el parque", en="In the park")],
 dlg=[
  ["Ben", "Have you played this card game before?", "Você já jogou este jogo de cartas antes?", "¿Has jugado antes a este juego de cartas?"],
  ["Mia", "No, never. How do you play?", "Não, nunca. Como se joga?", "No, nunca. ¿Cómo se juega?"],
  ["Ben", "It's easy. Everyone gets seven cards. You have to get rid of all your cards first.", "É fácil. Cada um recebe sete cartas. Você tem que se livrar de todas as suas cartas primeiro.", "Es fácil. Cada uno recibe siete cartas. Tienes que quedarte sin cartas el primero."],
  ["Mia", "OK. And what do I have to do on my turn?", "Tá. E o que eu tenho que fazer na minha vez?", "Vale. ¿Y qué tengo que hacer en mi turno?"],
  ["Ben", "You must put down a card of the same colour or the same number. If you can't, you have to take one from the pile.", "Você tem que baixar uma carta da mesma cor ou do mesmo número. Se não puder, tem que pegar uma do monte.", "Tienes que echar una carta del mismo color o del mismo número. Si no puedes, tienes que robar una del montón."],
  ["Mia", "Can I look at other people's cards?", "Posso olhar as cartas dos outros?", "¿Puedo mirar las cartas de los demás?"],
  ["Ben", "No, you mustn't! That's cheating. And when you have one card left, you must shout \"Last card!\"", "Não, de jeito nenhum! Isso é trapaça. E quando você tiver só uma carta, tem que gritar \"Última carta!\"", "¡No, no debes! Eso es hacer trampa. Y cuando te quede una carta, tienes que gritar \"¡Última carta!\""],
  ["Mia", "What happens if I forget?", "O que acontece se eu esquecer?", "¿Qué pasa si se me olvida?"],
 ],
 cena2=[
  ["Ben", "If you forget, you have to take two more cards.", "Se você esquecer, tem que pegar mais duas cartas.", "Si se te olvida, tienes que robar dos cartas más."],
  ["Mia", "Do we have to play in silence?", "Temos que jogar em silêncio?", "¿Tenemos que jugar en silencio?"],
  ["Ben", "No, you don't have to. You can talk, laugh, complain…", "Não, não precisa. Pode conversar, rir, reclamar…", "No, no hace falta. Puedes hablar, reír, quejarte…"],
  ["Mia", "Great. Then let's play — and I'm going to win!", "Ótimo. Então vamos jogar — e eu vou ganhar!", "Genial. Entonces juguemos, ¡y voy a ganar yo!"],
 ],
 voc=[
  ["card game", "jogo de cartas", "juego de cartas", "a game you play with cards"],
  ["How do you play?", "Como se joga?", "¿Cómo se juega?", "what are the rules?"],
  ["get", "receber", "recibir", "be given"],
  ["get rid of", "se livrar de", "deshacerse de, quedarse sin", "make something go away"],
  ["first", "primeiro", "el primero", "before everyone else"],
  ["turn", "vez (de jogar)", "turno", "your time to play"],
  ["put down", "baixar, colocar na mesa", "echar, poner", "place on the table"],
  ["the same colour", "a mesma cor", "el mismo color", "not a different colour"],
  ["pile", "monte, pilha", "montón", "cards one on top of another"],
  ["cheating", "trapaça", "hacer trampa", "breaking the rules to win"],
  ["one card left", "só uma carta sobrando", "una carta, quedar una carta", "only one card now"],
  ["shout", "gritar", "gritar", "say very loudly"],
  ["forget", "esquecer", "olvidar", "not remember"],
  ["in silence", "em silêncio", "en silencio", "without talking"],
  ["complain", "reclamar", "quejarse", "say you are not happy"],
  ["win", "ganhar, vencer", "ganar", "be the best in a game"],
 ],
 gram=dict(
  pt="<b>Explicar regras</b><br>• Objetivo: <i>You <b>have to</b> get rid of all your cards first.</i><br>• O que é obrigatório: <i>You <b>must</b> / <b>have to</b> put down a card of the same colour.</i><br>• O que é proibido: <i>You <b>mustn't</b> / <b>can't</b> look at other people's cards.</i><br>• O que é opcional: <i>You <b>don't have to</b> play in silence. · You <b>can</b> talk.</i>" + HR +
     "<b>Condições com if</b><br>• <i><b>If</b> you can't, you have to take one from the pile.</i><br>• <i><b>If</b> you forget, you have to take two more cards.</i>" + HR +
     "<b>Perguntas úteis</b><br>• <i>How do you play? · What do I have to do on my turn? · Can I…? · What happens if…?</i>" + HR +
     "<b>Na conversa</b><br>• Para regras de jogos usamos mais <i>have to</i> e <i>can't</i> do que <i>must</i> e <i>mustn't</i>.",
  es="<b>Explicar reglas</b><br>• Objetivo: <i>You <b>have to</b> get rid of all your cards first.</i><br>• Lo obligatorio: <i>You <b>must</b> / <b>have to</b> put down a card of the same colour.</i><br>• Lo prohibido: <i>You <b>mustn't</b> / <b>can't</b> look at other people's cards.</i><br>• Lo opcional: <i>You <b>don't have to</b> play in silence. · You <b>can</b> talk.</i>" + HR +
     "<b>Condiciones con if</b><br>• <i><b>If</b> you can't, you have to take one from the pile.</i><br>• <i><b>If</b> you forget, you have to take two more cards.</i>" + HR +
     "<b>Preguntas útiles</b><br>• <i>How do you play? · What do I have to do on my turn? · Can I…? · What happens if…?</i>" + HR +
     "<b>Al hablar</b><br>• Para las reglas de juegos se usa más <i>have to</i> y <i>can't</i> que <i>must</i> y <i>mustn't</i>.",
  en="<b>Explaining rules</b>: goal (<i>You have to…</i>) · necessary (<i>You must / have to…</i>) · not allowed (<i>You mustn't / can't…</i>) · optional (<i>You don't have to… · You can…</i>)" + HR +
     "<b>if</b>: <i>If you forget, you have to take two more cards.</i>" + HR +
     "<i>How do you play? · What happens if…?</i>",
 ),
 leitura=dict(
  tit="The world's strangest sports",
  texto="Most people know the rules of football and tennis. But have you heard of these sports?\nWife carrying (Finland): A man has to carry his wife — or any woman over seventeen — along a 253-metre track with water and sand. If he drops her, he has to pay a penalty. The winner gets the woman's weight in beer!\nCheese rolling (England): Someone rolls a big round cheese down a very steep hill, and people have to run after it. The first person to reach the bottom wins the cheese. You don't have to catch it — and most people can't, because it rolls at up to 110 kilometres an hour.\nChess boxing (Germany): Players have to play a round of chess, then a round of boxing, then chess again. You can win by checkmate or by knockout. You mustn't take too long to move in the chess rounds, or you lose.\nBog snorkelling (Wales): Swimmers have to cross a muddy channel twice, but they mustn't use normal swimming strokes — only their flippers.",
  perguntas=[
   ["What does the winner of wife carrying get?", "the woman's weight in beer", ["the woman's weight in beer", "a car", "a holiday in Finland"]],
   ["What happens if the man drops the woman?", "He has to pay a penalty.", ["He has to pay a penalty.", "He has to start again.", "Nothing."]],
   ["Do cheese rollers have to catch the cheese?", "No, they don't.", ["No, they don't.", "Yes, they do.", "Only the winner."]],
   ["How can you win chess boxing?", "by checkmate or knockout", ["by checkmate or knockout", "only by chess", "only by boxing"]],
   ["What mustn't bog snorkellers use?", "normal swimming strokes", ["normal swimming strokes", "flippers", "a mask"]],
  ],
  glossario=[["track", "pista", "pista", "a path for a race"], ["penalty", "penalidade, multa", "penalización", "a punishment for breaking a rule"], ["weight", "peso", "peso", "how heavy something is"], ["muddy", "lamacento", "embarrado", "full of wet earth"], ["flippers", "pés de pato", "aletas", "long rubber shoes for swimming"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Explique as regras de um jogo ou esporte que você conhece (cerca de 100 palavras): o objetivo, o que os jogadores têm que fazer, o que é proibido, o que é opcional e o que acontece se alguém quebrar uma regra.",
   es="Explica las reglas de un juego o deporte que conozcas (unas 100 palabras): el objetivo, lo que los jugadores tienen que hacer, lo que está prohibido, lo que es opcional y lo que pasa si alguien rompe una regla.",
   en="Explain the rules of a game or sport you know (about 100 words): the goal, what players have to do, what isn't allowed, what is optional, and what happens if someone breaks a rule."),
  min=90, usar=["have to", "mustn't", "don't have to", "If"],
  modelo="Futevôlei is a Brazilian beach sport. It's like volleyball, but you mustn't use your hands! There are two players in each team, and you have to send the ball over the net with your feet, chest, shoulders or head. Each team can touch the ball three times. You don't have to wear special shoes — everybody plays barefoot on the sand. If the ball touches the sand on your side, the other team gets a point. If a player touches the ball with a hand, the other team gets a point too. The first team to get eighteen points wins. You have to be fit, because the sand makes it very tiring!",
  dicas=dict(pt="have to / must (obrigatório); mustn't / can't (proibido); don't have to (opcional); If…, you have to…", es="have to / must (obligatorio); mustn't / can't (prohibido); don't have to (opcional); If…, you have to…", en="have to / must (necessary); mustn't / can't (not allowed); don't have to (optional); If…, you have to…"),
 ),
 ex=[
  ["Have you played this card ___ before?", "game", ["game", "gaming", "gamer"]],
  ["No, never. How do you ___?", "play", ["play", "playing", "plays"]],
  ["Everyone ___ seven cards.", "gets", ["gets", "get", "got of"]],
  ["You have to get ___ of all your cards first.", "rid", ["rid", "red", "ride"]],
  ["What do I have to do on my ___?", "turn", ["turn", "tour", "time of"]],
  ["You must put ___ a card of the same colour.", "down", ["down", "on", "off"]],
  ["You have to take one from the ___.", "pile", ["pile", "pill", "file"]],
  ["No, you mustn't! That's ___.", "cheating", ["cheating", "cheat", "chatting"]],
  ["You must ___ \"Last card!\"", "shout", ["shout", "shoot", "shut"]],
  ["What happens ___ I forget?", "if", ["if", "when of", "so"]],
  ["Do we have to play in ___?", "silence", ["silence", "silent", "science"]],
  ["Then let's play — and I'm going to ___!", "win", ["win", "won", "wind"]],
 ],
 ex2=[
  ["In football, you ___ touch the ball with your hands.", "can't", ["can't", "don't have to", "must"]],
  ["You ___ wear special shoes. You can play barefoot.", "don't have to", ["don't have to", "mustn't", "must"]],
  ["If you lose, you ___ to start again.", "have", ["have", "must", "has"]],
  ["What ___ if I forget?", "happens", ["happens", "happen", "is happen"]],
  ["Each player ___ to roll the dice.", "has", ["has", "have", "must"]],
  ["Looking at other cards is ___.", "cheating", ["cheating", "cheater", "chatting"]],
  ["When you have one card ___, you must shout.", "left", ["left", "leave", "living"]],
  ["___ do you play this game?", "How", ["How", "What", "Which"]],
 ],
 falar=[
  ["Have you played this card game before?", "Você já jogou este jogo de cartas antes?", "¿Has jugado antes a este juego de cartas?"],
  ["No, never. How do you play?", "Não, nunca. Como se joga?", "No, nunca. ¿Cómo se juega?"],
  ["You have to get rid of all your cards first.", "Você tem que se livrar de todas as suas cartas primeiro.", "Tienes que quedarte sin cartas el primero."],
  ["What do I have to do on my turn?", "O que eu tenho que fazer na minha vez?", "¿Qué tengo que hacer en mi turno?"],
  ["If you can't, you have to take one from the pile.", "Se não puder, tem que pegar uma do monte.", "Si no puedes, tienes que robar una del montón."],
  ["Can I look at other people's cards?", "Posso olhar as cartas dos outros?", "¿Puedo mirar las cartas de los demás?"],
  ["No, you mustn't! That's cheating.", "Não, de jeito nenhum! Isso é trapaça.", "¡No, no debes! Eso es hacer trampa."],
  ["What happens if I forget?", "O que acontece se eu esquecer?", "¿Qué pasa si se me olvida?"],
  ["No, you don't have to. You can talk, laugh, complain…", "Não, não precisa. Pode conversar, rir, reclamar…", "No, no hace falta. Puedes hablar, reír, quejarte…"],
  ["Let's play — and I'm going to win!", "Vamos jogar — e eu vou ganhar!", "Juguemos, ¡y voy a ganar yo!"],
 ],
 trans=[
  ["perg", "I have to take a card.", ["Do I have to take a card?"]],
  ["neg", "We have to play in silence.", ["We don't have to play in silence.", "We do not have to play in silence."]],
  ["sujeito", "You have to shout \"Last card!\"", ["She has to shout \"Last card!\""], "She"],
  ["corrigir", "How do you plays this game?", ["How do you play this game?"]],
  ["corrigir", "What happen if I forget?", ["What happens if I forget?"]],
  ["corrigir", "If you can't, you have take a card.", ["If you can't, you have to take a card."]],
  ["corrigir", "You don't have to look at other cards. It's cheating!", ["You mustn't look at other cards. It's cheating!", "You can't look at other cards. It's cheating!"]],
  ["completar", "(Como se joga?) ___?", ["How do you play?", "How do you play it?"]],
  ["completar", "(Isso é trapaça!) ___!", ["That's cheating!", "That is cheating!"]],
  ["completar", "(É a sua vez) ___.", ["It's your turn.", "It is your turn."]],
 ],
))

L.append(dict(
 id=289, tit="Reading and writing: house rules", pt="Leitura e escrita: as regras da casa", es="Lectura y escritura: las normas de la casa", en="Reading and writing: house rules",
 cenas=[dict(pt="A nova colega de casa", es="La nueva compañera de piso", en="The new flatmate"), dict(pt="O quadro de avisos", es="El tablón de anuncios", en="The noticeboard")],
 dlg=[
  ["Sara", "Welcome to the flat, Ines! Did you read the house rules on the fridge?", "Bem-vinda ao apartamento, Inês! Você leu as regras da casa na geladeira?", "¡Bienvenida al piso, Inés! ¿Has leído las normas de la casa en la nevera?"],
  ["Ines", "Not yet. Are there many?", "Ainda não. São muitas?", "Todavía no. ¿Hay muchas?"],
  ["Sara", "Only eight. We wrote them together after a few… problems.", "Só oito. A gente escreveu juntos depois de alguns… problemas.", "Solo ocho. Las escribimos juntos después de algunos… problemas."],
  ["Ines", "What kind of problems?", "Que tipo de problemas?", "¿Qué tipo de problemas?"],
  ["Sara", "Well, someone never washed their dishes. So now everyone has to wash their own dishes before bed.", "Bom, alguém nunca lavava a louça. Então agora todo mundo tem que lavar a própria louça antes de dormir.", "Bueno, alguien nunca fregaba sus platos. Así que ahora todo el mundo tiene que fregar los suyos antes de acostarse."],
  ["Ines", "That's fair. What else?", "Justo. O que mais?", "Me parece justo. ¿Qué más?"],
  ["Sara", "We mustn't play loud music after eleven, and we have to clean the bathroom once a week — there's a timetable.", "Não podemos pôr música alta depois das onze e temos que limpar o banheiro uma vez por semana — tem uma escala.", "No podemos poner música alta después de las once y tenemos que limpiar el baño una vez a la semana: hay un horario."],
  ["Ines", "OK. And do I have to ask before I invite friends?", "Tá. E eu tenho que perguntar antes de convidar amigos?", "Vale. ¿Y tengo que preguntar antes de invitar a amigos?"],
 ],
 cena2=[
  ["Sara", "No, you don't have to ask for visits during the day.", "Não, você não precisa perguntar para visitas durante o dia.", "No, no hace falta preguntar para visitas durante el día."],
  ["Ines", "And at night?", "E à noite?", "¿Y por la noche?"],
  ["Sara", "If someone stays the night, you must tell the others.", "Se alguém for dormir aqui, você tem que avisar os outros.", "Si alguien se queda a dormir, tienes que avisar a los demás."],
  ["Ines", "Got it. I think I'm going to like living here!", "Entendi. Acho que vou gostar de morar aqui!", "Entendido. ¡Creo que me va a gustar vivir aquí!"],
 ],
 voc=[
  ["house rules", "regras da casa", "normas de la casa", "rules for the people who live in a home"],
  ["fridge", "geladeira", "nevera", "it keeps food cold"],
  ["together", "juntos", "juntos", "with each other"],
  ["What kind of…?", "Que tipo de…?", "¿Qué tipo de…?", "which type of?"],
  ["wash the dishes", "lavar a louça", "fregar los platos", "clean plates, cups and pans"],
  ["their own", "a própria, o próprio", "los suyos", "belonging to them"],
  ["before bed", "antes de dormir", "antes de acostarse", "before you go to sleep"],
  ["That's fair.", "Justo.", "Me parece justo.", "that's reasonable"],
  ["loud music", "música alta", "música alta", "music with a lot of volume"],
  ["clean the bathroom", "limpar o banheiro", "limpiar el baño", "make the bathroom clean"],
  ["once a week", "uma vez por semana", "una vez a la semana", "one time every week"],
  ["timetable", "escala, horário", "horario", "a list of who does what and when"],
  ["invite", "convidar", "invitar", "ask someone to come"],
  ["visit", "visita", "visita", "when someone comes to see you"],
  ["stay the night", "dormir (na casa de alguém)", "quedarse a dormir", "sleep at someone's home"],
  ["tell the others", "avisar os outros", "avisar a los demás", "give information to the other people"],
 ],
 gram=dict(
  pt="<b>Como escrever regras da casa</b><br>• <b>Título</b>: <i>House rules · Kitchen rules · Rules for guests</i><br>• <b>Uma regra por linha</b>, numerada, curta.<br>• <b>Obrigações</b>: <i>Everyone <b>has to</b>… · You <b>must</b>…</i><br>• <b>Proibições</b>: <i>You <b>mustn't</b>… · <b>Don't</b>… · <b>No</b> + -ing</i><br>• <b>Liberdades</b>: <i>You <b>don't have to</b>… · You <b>can</b>…</i><br>• <b>Condições</b>: <i><b>If</b> someone stays the night, you must tell the others.</i>" + HR +
     "<b>everyone / everybody / nobody + verbo no singular</b><br>• <i>Everyone <b>has</b> to wash… · Nobody <b>is</b> allowed to…</i> (✘ <i>Everyone have to</i>)" + HR +
     "<b>Tom</b><br>• Termine com algo positivo: <i>Thanks, and enjoy living here! · Let's keep our home happy!</i>",
  es="<b>Cómo escribir las normas de una casa</b><br>• <b>Título</b>: <i>House rules · Kitchen rules · Rules for guests</i><br>• <b>Una norma por línea</b>, numerada, corta.<br>• <b>Obligaciones</b>: <i>Everyone <b>has to</b>… · You <b>must</b>…</i><br>• <b>Prohibiciones</b>: <i>You <b>mustn't</b>… · <b>Don't</b>… · <b>No</b> + -ing</i><br>• <b>Libertades</b>: <i>You <b>don't have to</b>… · You <b>can</b>…</i><br>• <b>Condiciones</b>: <i><b>If</b> someone stays the night, you must tell the others.</i>" + HR +
     "<b>everyone / everybody / nobody + verbo en singular</b><br>• <i>Everyone <b>has</b> to wash… · Nobody <b>is</b> allowed to…</i> (✘ <i>Everyone have to</i>)" + HR +
     "<b>Tono</b><br>• Termina con algo positivo: <i>Thanks, and enjoy living here! · Let's keep our home happy!</i>",
  en="<b>Writing house rules</b>: a title · one short numbered rule per line · <i>Everyone has to… / You must…</i> · <i>You mustn't… / Don't… / No …ing</i> · <i>You don't have to… / You can…</i> · <i>If…, you must…</i>" + HR +
     "<i>Everyone <b>has</b> to…</i> (singular verb)" + HR +
     "End on a positive note.",
 ),
 leitura=dict(
  tit="House rules — 14 Elm Road",
  texto="Hi everyone! We're five people in one flat, so we need a few rules to stay friends. Please read them!\n1. Everyone has to wash their own dishes before bed. No dirty plates in the sink in the morning!\n2. You mustn't take other people's food from the fridge. Each person has their own shelf. If you finish the milk, you have to buy more.\n3. We have to clean the bathroom and the kitchen once a week. Check the timetable on the door.\n4. You mustn't play loud music or have parties after 11 p.m. on weekdays. At the weekend it's midnight.\n5. You don't have to ask before friends visit during the day. But if someone stays the night, you must tell the others.\n6. The rubbish goes out on Tuesday and Friday mornings. Don't forget!\n7. You don't have to share your things, but please ask before you borrow something.\n8. If there's a problem, talk to the person first. Don't leave angry notes!\nThanks, and enjoy living here! — Sara, Tom, Luca, Mei and Ines",
  perguntas=[
   ["How many people live in the flat?", "five", ["five", "four", "eight"]],
   ["What do you have to do if you finish the milk?", "buy more", ["buy more", "tell Sara", "leave a note"]],
   ["How often do they clean the bathroom?", "once a week", ["once a week", "every day", "once a month"]],
   ["When can you play loud music until midnight?", "at the weekend", ["at the weekend", "on weekdays", "never"]],
   ["What should you do if there's a problem?", "talk to the person first", ["talk to the person first", "leave a note", "call the landlord"]],
  ],
  glossario=[["sink", "pia", "fregadero", "where you wash the dishes"], ["shelf", "prateleira", "estante, balda", "a flat board for putting things on"], ["weekdays", "dias úteis", "días laborables", "Monday to Friday"], ["borrow", "pegar emprestado", "tomar prestado", "use something that belongs to another person, then give it back"], ["notes", "bilhetes", "notas", "short written messages"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva as regras para a sua casa, o seu quarto, a sua sala de aula ou o seu grupo de amigos (cerca de 100 palavras). Use pelo menos seis regras com has to / have to, must, mustn't, don't have to e uma condição com if.",
   es="Escribe las normas para tu casa, tu habitación, tu clase o tu grupo de amigos (unas 100 palabras). Usa al menos seis normas con has to / have to, must, mustn't, don't have to y una condición con if.",
   en="Write the rules for your home, your room, your classroom or your group of friends (about 100 words). Use at least six rules with has to / have to, must, mustn't, don't have to and a condition with if."),
  min=90, usar=["Everyone has to", "mustn't", "don't have to", "If", "must"],
  modelo="Rules for our study group. 1. Everyone has to arrive on time — we start at seven o'clock. 2. You must bring your laptop and your notes. 3. You mustn't use your phone for social media during the session. 4. You don't have to bring food, but if you bring snacks, you must share them! 5. We have to take a ten-minute break every hour. 6. If you can't come, you must send a message to the group before six. 7. You don't have to know all the answers — that's why we study together. Let's help each other and pass the exams!",
  dicas=dict(pt="Título; regras numeradas; Everyone has to…; You must / mustn't…; You don't have to…; If…, you must…", es="Título; normas numeradas; Everyone has to…; You must / mustn't…; You don't have to…; If…, you must…", en="Title; numbered rules; Everyone has to…; You must / mustn't…; You don't have to…; If…, you must…"),
 ),
 ex=[
  ["Did you read the house rules on the ___?", "fridge", ["fridge", "bridge", "fringe"]],
  ["We wrote them ___ after a few problems.", "together", ["together", "altogether", "to get her"]],
  ["What ___ of problems?", "kind", ["kind", "kid", "type of of"]],
  ["Someone never washed their ___.", "dishes", ["dishes", "dishs", "wishes"]],
  ["Everyone has to wash their ___ dishes.", "own", ["own", "owner", "one"]],
  ["That's ___. What else?", "fair", ["fair", "fare", "far"]],
  ["We mustn't play ___ music after eleven.", "loud", ["loud", "loudly", "load"]],
  ["We have to clean the bathroom ___ a week.", "once", ["once", "one", "one time of"]],
  ["There's a ___.", "timetable", ["timetable", "time table of", "tablet"]],
  ["Do I have to ask before I ___ friends?", "invite", ["invite", "invent", "inviting"]],
  ["If someone stays the ___, you must tell the others.", "night", ["night", "knight", "nights"]],
  ["I think I'm going to like ___ here!", "living", ["living", "live", "leaving"]],
 ],
 ex2=[
  ["Everyone ___ to clean the kitchen.", "has", ["has", "have", "must"]],
  ["Nobody ___ allowed to smoke in the flat.", "is", ["is", "are", "be"]],
  ["You don't ___ to share your food.", "have", ["have", "has", "must"]],
  ["Please ask before you ___ something.", "borrow", ["borrow", "lend", "borrowed"]],
  ["___ there's a problem, talk to the person first.", "If", ["If", "When of", "So"]],
  ["Each person has their own ___ in the fridge.", "shelf", ["shelf", "shelve", "shell"]],
  ["Don't leave angry ___!", "notes", ["notes", "nots", "notices of"]],
  ["The rubbish goes ___ on Tuesday.", "out", ["out", "off", "away of"]],
 ],
 falar=[
  ["Did you read the house rules on the fridge?", "Você leu as regras da casa na geladeira?", "¿Has leído las normas de la casa en la nevera?"],
  ["We wrote them together after a few problems.", "A gente escreveu juntos depois de alguns problemas.", "Las escribimos juntos después de algunos problemas."],
  ["What kind of problems?", "Que tipo de problemas?", "¿Qué tipo de problemas?"],
  ["Everyone has to wash their own dishes before bed.", "Todo mundo tem que lavar a própria louça antes de dormir.", "Todo el mundo tiene que fregar sus platos antes de acostarse."],
  ["That's fair. What else?", "Justo. O que mais?", "Me parece justo. ¿Qué más?"],
  ["We mustn't play loud music after eleven.", "Não podemos pôr música alta depois das onze.", "No podemos poner música alta después de las once."],
  ["We have to clean the bathroom once a week.", "Temos que limpar o banheiro uma vez por semana.", "Tenemos que limpiar el baño una vez a la semana."],
  ["Do I have to ask before I invite friends?", "Eu tenho que perguntar antes de convidar amigos?", "¿Tengo que preguntar antes de invitar a amigos?"],
  ["If someone stays the night, you must tell the others.", "Se alguém for dormir aqui, você tem que avisar os outros.", "Si alguien se queda a dormir, tienes que avisar a los demás."],
  ["I think I'm going to like living here!", "Acho que vou gostar de morar aqui!", "¡Creo que me va a gustar vivir aquí!"],
 ],
 trans=[
  ["perg", "I have to ask before I invite friends.", ["Do I have to ask before I invite friends?"]],
  ["neg", "You have to share your things.", ["You don't have to share your things.", "You do not have to share your things."]],
  ["corrigir", "Everyone have to wash their dishes.", ["Everyone has to wash their dishes.", "Everyone has to wash their own dishes."]],
  ["corrigir", "We have to clean the bathroom one time in the week.", ["We have to clean the bathroom once a week."]],
  ["corrigir", "Please ask before you lend something.", ["Please ask before you borrow something."]],
  ["corrigir", "If someone stays the night, you must to tell the others.", ["If someone stays the night, you must tell the others."]],
  ["completar", "(Todo mundo tem que limpar a cozinha) ___.", ["Everyone has to clean the kitchen.", "Everybody has to clean the kitchen."]],
  ["completar", "(Você não precisa perguntar) ___.", ["You don't have to ask.", "You don't need to ask."]],
  ["completar", "(Justo) ___.", ["That's fair.", "That is fair."]],
  ["completar", "(Uma vez por semana) ___.", ["Once a week."]],
 ],
))

L.append(dict(
 id=290, tit="Unit 29 review", pt="Revisão da Unidade 29", es="Repaso de la Unidad 29", en="Unit 29 review",
 cenas=[dict(pt="O primeiro dia no estágio", es="El primer día de prácticas", en="The first day of the internship"), dict(pt="No fim do dia", es="Al final del día", en="At the end of the day")],
 dlg=[
  ["Manager", "Welcome to the lab, Victor. Before you start, I must explain a few things.", "Bem-vindo ao laboratório, Victor. Antes de começar, preciso explicar algumas coisas.", "Bienvenido al laboratorio, Víctor. Antes de empezar, tengo que explicarte algunas cosas."],
  ["Victor", "Of course. Do I have to wear a lab coat?", "Claro. Eu tenho que usar jaleco?", "Claro. ¿Tengo que llevar bata?"],
  ["Manager", "Yes, and you must wear these glasses near the machines. It's the law.", "Sim, e você tem que usar estes óculos perto das máquinas. É lei.", "Sí, y tienes que llevar estas gafas cerca de las máquinas. Es la ley."],
  ["Victor", "Can I bring my coffee in here?", "Posso trazer o meu café aqui para dentro?", "¿Puedo traer mi café aquí dentro?"],
  ["Manager", "No, you mustn't eat or drink in the lab. You can have breaks in the kitchen.", "Não, você não pode comer nem beber no laboratório. Pode fazer pausas na copa.", "No, no puedes comer ni beber en el laboratorio. Puedes hacer descansos en la cocina."],
  ["Victor", "What time do I have to be here in the morning?", "A que horas eu tenho que estar aqui de manhã?", "¿A qué hora tengo que estar aquí por la mañana?"],
  ["Manager", "Between eight and ten. You don't have to start at eight — it's flexible.", "Entre oito e dez. Você não precisa começar às oito — é flexível.", "Entre las ocho y las diez. No hace falta que empieces a las ocho: es flexible."],
  ["Victor", "Great. At my last internship I had to be there at seven!", "Ótimo. No meu último estágio eu tinha que estar lá às sete!", "Genial. ¡En mis últimas prácticas tenía que estar allí a las siete!"],
 ],
 cena2=[
  ["Friend", "So, how was the first day?", "E aí, como foi o primeiro dia?", "¿Qué tal el primer día?"],
  ["Victor", "Great! I didn't have to do anything difficult. I just had to read the safety rules.", "Ótimo! Não precisei fazer nada difícil. Só tive que ler as regras de segurança.", "¡Genial! No tuve que hacer nada difícil. Solo tuve que leer las normas de seguridad."],
  ["Friend", "And tomorrow?", "E amanhã?", "¿Y mañana?"],
  ["Victor", "Tomorrow I'll have to use the machines. You must come and visit the lab one day — it's amazing!", "Amanhã vou ter que usar as máquinas. Você tem que vir visitar o laboratório um dia — é incrível!", "Mañana tendré que usar las máquinas. Tienes que venir a ver el laboratorio algún día, ¡es increíble!"],
 ],
 voc=[
  ["lab (laboratory)", "laboratório", "laboratorio", "a room for science experiments"],
  ["internship", "estágio", "prácticas", "a short job to get experience, often for students"],
  ["explain", "explicar", "explicar", "make something clear"],
  ["lab coat", "jaleco", "bata", "a long white coat for a lab"],
  ["safety glasses", "óculos de proteção", "gafas de protección", "glasses that protect your eyes"],
  ["machines", "máquinas", "máquinas", "equipment that does a job"],
  ["It's the law.", "É lei.", "Es la ley.", "the government's rules say so"],
  ["bring", "trazer", "traer", "carry to this place"],
  ["break", "pausa, intervalo", "descanso", "a short rest from work"],
  ["arrive", "chegar", "llegar", "get to a place"],
  ["between … and …", "entre … e …", "entre … y …", "from one time to another"],
  ["flexible", "flexível", "flexible", "you can change it"],
  ["first day", "primeiro dia", "primer día", "the day you start"],
  ["difficult", "difícil", "difícil", "not easy"],
  ["safety rules", "regras de segurança", "normas de seguridad", "rules to stop accidents"],
  ["one day", "algum dia", "algún día", "at some time in the future"],
 ],
 gram=dict(
  pt="<b>Revisão da Unidade 29</b><br>• <b>must</b> + verbo: regras e obrigações fortes, ou o que eu acho necessário. <i>You <b>must</b> wear glasses.</i><br>• <b>have to / has to</b>: obrigação externa (mais comum na conversa). <i>What time do I <b>have to</b> arrive?</i><br>• <b>mustn't</b> = proibido. <i>You <b>mustn't</b> eat in the lab.</i><br>• <b>don't have to</b> = não é necessário. <i>You <b>don't have to</b> start at eight.</i>" + HR +
     "<b>Passado e futuro</b><br>• <i>I <b>had to</b> be there at seven. · I <b>didn't have to</b> do anything difficult. · Did you <b>have to</b>…?</i><br>• <i>I'<b>ll have to</b> use the machines.</i>" + HR +
     "<b>Recomendação forte</b><br>• <i>You <b>must</b> come and visit!</i>" + HR +
     "<b>Placas</b><br>• <i>No smoking · Keep off the grass · Staff only · Free entry</i>" + HR +
     "<b>Erros que você não comete mais</b><br>• <i>must to go</i> ✘ · <i>he musts</i> ✘ · <i>she have to</i> ✘ · <i>yesterday I must</i> ✘ · <i>It's free, you mustn't pay</i> ✘" + HR +
     "<b>Prévia</b>: <i>the man <b>who</b> lives next door · the book <b>that</b> I read</i> — who, which e that, na Unidade 30!",
  es="<b>Repaso de la Unidad 29</b><br>• <b>must</b> + verbo: normas y obligaciones fuertes, o lo que yo veo necesario. <i>You <b>must</b> wear glasses.</i><br>• <b>have to / has to</b>: obligación externa (más común al hablar). <i>What time do I <b>have to</b> arrive?</i><br>• <b>mustn't</b> = prohibido. <i>You <b>mustn't</b> eat in the lab.</i><br>• <b>don't have to</b> = no hace falta. <i>You <b>don't have to</b> start at eight.</i>" + HR +
     "<b>Pasado y futuro</b><br>• <i>I <b>had to</b> be there at seven. · I <b>didn't have to</b> do anything difficult. · Did you <b>have to</b>…?</i><br>• <i>I'<b>ll have to</b> use the machines.</i>" + HR +
     "<b>Recomendación fuerte</b><br>• <i>You <b>must</b> come and visit!</i>" + HR +
     "<b>Carteles</b><br>• <i>No smoking · Keep off the grass · Staff only · Free entry</i>" + HR +
     "<b>Errores que ya no cometes</b><br>• <i>must to go</i> ✘ · <i>he musts</i> ✘ · <i>she have to</i> ✘ · <i>yesterday I must</i> ✘ · <i>It's free, you mustn't pay</i> ✘" + HR +
     "<b>Avance</b>: <i>the man <b>who</b> lives next door · the book <b>that</b> I read</i> — who, which y that, ¡en la Unidad 30!",
  en="<b>Unit 29 review</b>: <i>must</i> (rules, strong feeling) · <i>have to</i> (outside obligation) · <i>mustn't</i> (not allowed) · <i>don't have to</i> (not necessary)" + HR +
     "<b>Past / future</b>: <i>had to · didn't have to · I'll have to</i>" + HR +
     "<b>Recommendations</b>: <i>You must come and visit!</i> · <b>Signs</b>: <i>No smoking · Staff only</i>" + HR +
     "<b>Coming next</b>: who, which and that — Unit 30!",
 ),
 leitura=dict(
  tit="Rules around the world",
  texto="Every country has its own rules, and some of them surprise visitors.\nIn Singapore, you mustn't chew gum on public transport — in fact, it's very difficult to buy gum at all. You also mustn't eat or drink on the metro, or you have to pay a fine.\nIn Japan, you don't have to give a tip in restaurants. In fact, some waiters think a tip is strange. But you must take off your shoes when you enter a home, and often in temples and some restaurants too.\nIn Germany, you mustn't cross the road when the light is red, even if there are no cars. People will look at you!\nIn some Swiss cities, you mustn't flush the toilet after ten o'clock at night in some apartment buildings, because the noise can wake the neighbours. Not all buildings have this rule — but some do.\nAnd in Venice, you mustn't sit down to eat on the steps of famous places, or you'll have to pay a big fine. Before you travel, it's a good idea to check the local rules. You don't have to learn them all — just the ones that can cost you money!",
  perguntas=[
   ["What mustn't you do on public transport in Singapore?", "chew gum", ["chew gum", "talk", "use your phone"]],
   ["Do you have to give a tip in Japanese restaurants?", "No, you don't.", ["No, you don't.", "Yes, always.", "Only at dinner."]],
   ["What must you do when you enter a Japanese home?", "take off your shoes", ["take off your shoes", "bring a gift", "bow three times"]],
   ["What mustn't you do in Germany when the light is red?", "cross the road", ["cross the road", "drive", "use your phone"]],
   ["Where mustn't you sit down to eat in Venice?", "on the steps of famous places", ["on the steps of famous places", "in restaurants", "on boats"]],
  ],
  glossario=[["chew gum", "mascar chiclete", "mascar chicle", "move gum in your mouth for a long time"], ["public transport", "transporte público", "transporte público", "buses, trains and the metro"], ["tip", "gorjeta", "propina", "extra money for the waiter"], ["temples", "templos", "templos", "religious buildings"], ["flush the toilet", "dar descarga", "tirar de la cadena", "make water clean the toilet"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Um estrangeiro vai começar a estudar ou trabalhar no seu país. Escreva um e-mail para ele (cerca de 110 palavras) explicando regras e costumes: o que ele tem que fazer, o que é proibido, o que não precisa fazer, uma coisa que você teve que aprender e uma recomendação forte.",
   es="Un extranjero va a empezar a estudiar o trabajar en tu país. Escríbele un correo (unas 110 palabras) explicando normas y costumbres: lo que tiene que hacer, lo prohibido, lo que no hace falta, algo que tú tuviste que aprender y una recomendación fuerte.",
   en="A foreign person is going to start studying or working in your country. Write them an email (about 110 words) explaining rules and customs: what they have to do, what isn't allowed, what isn't necessary, something you had to learn, and a strong recommendation."),
  min=100, usar=["have to", "mustn't", "don't have to", "had to", "You must"],
  modelo="Hi Anna, welcome to Brazil! Here are some tips for your first weeks at the university. You have to carry an ID document with you, because the security guards sometimes ask for it. You don't have to wear formal clothes — jeans and a T-shirt are fine. In class, you mustn't call the professors by their first names unless they say you can. On the bus, you have to give your seat to older people. When I started, I had to learn to say \"tudo bem?\" all the time — people say it twenty times a day! And you must try açaí with banana. You'll love it! See you soon, Evangelista",
  dicas=dict(pt="have to (obrigação); mustn't (proibido); don't have to (não precisa); had to (passado); You must try… (recomendação).", es="have to (obligación); mustn't (prohibido); don't have to (no hace falta); had to (pasado); You must try… (recomendación).", en="have to (obligation); mustn't (not allowed); don't have to (not necessary); had to (past); You must try… (recommendation)."),
 ),
 ex=[
  ["Welcome to the ___, Victor.", "lab", ["lab", "lap", "lad"]],
  ["Before you start, I must ___ a few things.", "explain", ["explain", "explains", "to explain"]],
  ["Do I have to wear a lab ___?", "coat", ["coat", "cot", "cat"]],
  ["You must wear these ___ near the machines.", "glasses", ["glasses", "classes", "grasses"]],
  ["It's the ___.", "law", ["law", "low", "row"]],
  ["You ___ eat or drink in the lab.", "mustn't", ["mustn't", "don't have to", "doesn't have to"]],
  ["You can have ___ in the kitchen.", "breaks", ["breaks", "brakes", "breakfasts"]],
  ["What time do I have to be here in the ___?", "morning", ["morning", "mourning", "morn"]],
  ["You ___ start at eight — it's flexible.", "don't have to", ["don't have to", "mustn't", "must"]],
  ["At my last internship I ___ to be there at seven!", "had", ["had", "must", "have"]],
  ["I just had to read the ___ rules.", "safety", ["safety", "safe", "save"]],
  ["Tomorrow I'll ___ to use the machines.", "have", ["have", "must", "had"]],
 ],
 ex2=[
  ["It's free entry, so you ___ pay.", "don't have to", ["don't have to", "mustn't", "must"]],
  ["You ___ use your phone while driving. It's dangerous!", "mustn't", ["mustn't", "don't have to", "must"]],
  ["She ___ to get up early every day.", "has", ["has", "have", "must"]],
  ["Last week we ___ to work on Sunday.", "had", ["had", "must", "have"]],
  ["___ you have to wear a uniform at school?", "Did", ["Did", "Had", "Must"]],
  ["Recomendação: You ___ visit Rio. It's beautiful!", "must", ["must", "mustn't", "don't have to"]],
  ["\"Staff only\" = Only people who work here ___ go in.", "can", ["can", "must", "don't have to"]],
  ["Unit 30: the man ___ lives next door", "who", ["who", "which", "what"]],
 ],
 falar=[
  ["Before you start, I must explain a few things.", "Antes de começar, preciso explicar algumas coisas.", "Antes de empezar, tengo que explicarte algunas cosas."],
  ["Do I have to wear a lab coat?", "Eu tenho que usar jaleco?", "¿Tengo que llevar bata?"],
  ["You must wear these glasses near the machines. It's the law.", "Você tem que usar estes óculos perto das máquinas. É lei.", "Tienes que llevar estas gafas cerca de las máquinas. Es la ley."],
  ["You mustn't eat or drink in the lab.", "Você não pode comer nem beber no laboratório.", "No puedes comer ni beber en el laboratorio."],
  ["What time do I have to be here in the morning?", "A que horas eu tenho que estar aqui de manhã?", "¿A qué hora tengo que estar aquí por la mañana?"],
  ["You don't have to start at eight — it's flexible.", "Você não precisa começar às oito — é flexível.", "No hace falta que empieces a las ocho: es flexible."],
  ["At my last internship I had to be there at seven!", "No meu último estágio eu tinha que estar lá às sete!", "¡En mis últimas prácticas tenía que estar allí a las siete!"],
  ["I didn't have to do anything difficult.", "Não precisei fazer nada difícil.", "No tuve que hacer nada difícil."],
  ["Tomorrow I'll have to use the machines.", "Amanhã vou ter que usar as máquinas.", "Mañana tendré que usar las máquinas."],
  ["You must come and visit the lab one day!", "Você tem que vir visitar o laboratório um dia!", "¡Tienes que venir a ver el laboratorio algún día!"],
 ],
 trans=[
  ["perg", "I have to wear a lab coat.", ["Do I have to wear a lab coat?"]],
  ["neg", "You have to start at eight.", ["You don't have to start at eight.", "You do not have to start at eight."]],
  ["sujeito", "I had to be there at seven.", ["He had to be there at seven."], "He"],
  ["nao", "Did you have to pay?", ["No, I didn't.", "No, I did not."]],
  ["corrigir", "You must to wear glasses.", ["You must wear glasses."]],
  ["corrigir", "He have to arrive at eight.", ["He has to arrive at eight."]],
  ["corrigir", "Last year I must work on Saturdays.", ["Last year I had to work on Saturdays."]],
  ["corrigir", "It's flexible, so you mustn't start at eight.", ["It's flexible, so you don't have to start at eight."]],
  ["completar", "(Você não pode comer no laboratório) ___.", ["You mustn't eat in the lab.", "You can't eat in the lab.", "You must not eat in the lab."]],
  ["completar", "(Amanhã vou ter que trabalhar) ___.", ["Tomorrow I'll have to work.", "Tomorrow I will have to work.", "I'll have to work tomorrow."]],
 ],
))

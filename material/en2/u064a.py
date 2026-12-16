# Evans Languages — inglês v2 · B1 · Unidade 64 "Comida e consumo: artigos e quantidades" · lições 631–635
L = []
HR = '<hr class="gram-sep">'

L.append(dict(
 id=631, tit="I love cheese, but not the cheese in this sandwich", pt="Artigos: geral (sem artigo) × específico (the)", es="Artículos: general (sin artículo) × específico (the)", en="Articles: general (no article) vs specific (the)",
 cenas=[dict(pt="O sanduíche", es="El sándwich", en="The sandwich"), dict(pt="Café da manhã", es="El desayuno", en="Breakfast")],
 dlg=[
  ["Ana", "Do you like cheese?", "Você gosta de queijo?", "¿Te gusta el queso?"],
  ["Rob", "I love cheese! But I don't like the cheese in this sandwich. It's too strong.", "Adoro queijo! Mas não gosto do queijo deste sanduíche. É forte demais.", "¡Me encanta el queso! Pero no me gusta el queso de este sándwich. Es demasiado fuerte."],
  ["Ana", "It's goat's cheese. Some people find it a bit salty.", "É queijo de cabra. Algumas pessoas acham um pouco salgado.", "Es queso de cabra. A algunos les parece un poco salado."],
  ["Rob", "What about the bread? Is it homemade?", "E o pão? É caseiro?", "¿Y el pan? ¿Es casero?"],
  ["Ana", "Yes! I made it this morning. I think bread from the supermarket has too much sugar.", "Sim! Fiz hoje de manhã. Acho que o pão do supermercado tem açúcar demais.", "¡Sí! Lo he hecho esta mañana. Creo que el pan del supermercado tiene demasiado azúcar."],
  ["Rob", "You're right. Sugar is everywhere these days.", "Você tem razão. Tem açúcar em tudo hoje em dia.", "Tienes razón. Hoy en día hay azúcar en todo."],
  ["Ana", "Have an apple instead. The apples from my garden are really sweet.", "Come uma maçã então. As maçãs do meu quintal são bem docinhas.", "Cómete una manzana. Las manzanas de mi jardín son muy dulces."],
  ["Rob", "Thanks. Apples are my favourite fruit!", "Valeu. Maçã é a minha fruta favorita!", "Gracias. ¡Las manzanas son mi fruta favorita!"],
 ],
 cena2=[
  ["Rob", "What do you usually have for breakfast?", "O que você costuma comer no café da manhã?", "¿Qué sueles desayunar?"],
  ["Ana", "Coffee and toast. And you?", "Café e torrada. E você?", "Café y tostadas. ¿Y tú?"],
  ["Rob", "Just tea. I don't eat breakfast during the week.", "Só chá. Não tomo café da manhã durante a semana.", "Solo té. No desayuno entre semana."],
  ["Ana", "Breakfast is the most important meal of the day!", "O café da manhã é a refeição mais importante do dia!", "¡El desayuno es la comida más importante del día!"],
 ],
 voc=[
  ["cheese", "queijo", "queso", "a food made from milk"],
  ["strong (taste)", "forte (sabor)", "fuerte (sabor)", "with a lot of flavour"],
  ["goat's cheese", "queijo de cabra", "queso de cabra", "cheese from goat's milk"],
  ["salty", "salgado", "salado", "with a lot of salt"],
  ["homemade", "caseiro", "casero", "made at home"],
  ["supermarket", "supermercado", "supermercado", "a large food shop"],
  ["sugar", "açúcar", "azúcar", "a sweet substance"],
  ["everywhere", "em todo lugar", "en todas partes", "in all places"],
  ["these days", "hoje em dia", "hoy en día", "now, recently"],
  ["instead", "em vez disso", "en su lugar", "as an alternative"],
  ["sweet", "doce", "dulce", "tasting of sugar"],
  ["fruit", "fruta", "fruta", "apples, bananas, etc."],
  ["toast", "torrada", "tostada", "bread cooked until brown"],
  ["during the week", "durante a semana", "entre semana", "Monday to Friday"],
  ["meal", "refeição", "comida", "breakfast, lunch or dinner"],
  ["have breakfast", "tomar café da manhã", "desayunar", "eat the first meal of the day"],
 ],
 gram=dict(
  pt="<b>Falando em geral → SEM artigo</b> (plurais e incontáveis)<br>• <i>I love <b>cheese</b>. · <b>Sugar</b> is everywhere. · <b>Apples</b> are my favourite fruit.</i><br>• Em português usamos artigo: <i><b>O</b> queijo / <b>A</b> maçã é…</i> → em inglês não!" + HR +
     "<b>Algo específico → THE</b><br>• <i>I don't like <b>the cheese in this sandwich</b>.</i> (este queijo específico)<br>• <i><b>The apples from my garden</b> are sweet.</i> · <i><b>The bread</b> is homemade.</i> (o pão que estamos comendo)" + HR +
     "<b>a / an</b> = um (contável, singular, mencionado pela 1ª vez / qualquer um)<br>• <i>Have <b>an apple</b>. · It's <b>a</b> sandwich.</i><br>• Superlativos sempre com <i>the</i>: <i>the most important meal</i>" + HR +
     "<b>Refeições: sem artigo</b><br>• <i>have <b>breakfast</b> / <b>lunch</b> / <b>dinner</b> · for <b>breakfast</b></i> (✘ <i>the breakfast</i>)<br>• Mas com adjetivo: <i>We had <b>a</b> lovely dinner.</i><br>• ✘ <i>The sugar is bad for you</i> (geral) → ✔ <i><b>Sugar</b> is bad for you</i>",
  es="<b>Hablando en general → SIN artículo</b> (plurales e incontables)<br>• <i>I love <b>cheese</b>. · <b>Sugar</b> is everywhere. · <b>Apples</b> are my favourite fruit.</i><br>• En español usamos artículo: <i><b>El</b> queso / <b>Las</b> manzanas…</i> → ¡en inglés no!" + HR +
     "<b>Algo específico → THE</b><br>• <i>I don't like <b>the cheese in this sandwich</b>.</i> (este queso concreto)<br>• <i><b>The apples from my garden</b> are sweet.</i> · <i><b>The bread</b> is homemade.</i> (el pan que estamos comiendo)" + HR +
     "<b>a / an</b> = un/una (contable, singular, mencionado por 1.ª vez / cualquiera)<br>• <i>Have <b>an apple</b>. · It's <b>a</b> sandwich.</i><br>• Superlativos siempre con <i>the</i>: <i>the most important meal</i>" + HR +
     "<b>Comidas del día: sin artículo</b><br>• <i>have <b>breakfast</b> / <b>lunch</b> / <b>dinner</b> · for <b>breakfast</b></i> (✘ <i>the breakfast</i>)<br>• Pero con adjetivo: <i>We had <b>a</b> lovely dinner.</i><br>• ✘ <i>The sugar is bad for you</i> (general) → ✔ <i><b>Sugar</b> is bad for you</i>",
  en="<b>General → no article</b>: <i>I love cheese. Sugar is everywhere. Apples are my favourite fruit.</i>" + HR +
     "<b>Specific → the</b>: <i>the cheese in this sandwich · the apples from my garden</i>" + HR +
     "<b>a / an</b>: one, first mention · superlatives: <i>the most important</i>" + HR +
     "Meals: <i>have breakfast</i> (✘ <i>the breakfast</i>) · <i>a lovely dinner</i>",
 ),
 leitura=dict(
  tit="Why do we love sugar so much?",
  texto="Humans are born with a love of sweet food. Babies all over the world smile when they taste sugar and make faces when they taste something bitter. Scientists believe this is because, for most of human history, sweet foods like fruit and honey were a safe source of energy, while bitter plants were often poisonous.\nThe problem is that today, sugar is cheap and everywhere. In the past, people ate sweet things only occasionally. Now, the average person in the UK eats about 700 grams of sugar a week — around 35 teaspoons a day. Much of it is hidden. A single bowl of breakfast cereal can contain four teaspoons, and the tomato sauce in a typical pizza can contain even more.\nThe sugar in fruit is different from the sugar added to processed food. Fruit also contains fibre and water, which make you feel full and slow down how quickly the body absorbs the sugar. \"Nobody gets fat from eating apples,\" says nutrition expert Dr Sarah Berry. \"The problem is the sugar in drinks, sweets and ready meals.\"\nSome countries have started to fight back. Mexico and the UK, for example, introduced a tax on sugary drinks, and many companies have reduced the sugar in their products. But experts say the most important change has to happen at home. \"Read the labels,\" says Berry. \"You'll be surprised how much sugar is in the food you buy.\"",
  perguntas=[
   ["Why do babies like sweet food?", "Sweet foods were a safe source of energy in the past.", ["Sweet foods were a safe source of energy in the past.", "Their parents teach them.", "Sugar makes them sleep."]],
   ["How much sugar does the average person in the UK eat a week?", "about 700 grams", ["about 700 grams", "about 35 grams", "about 7 kilos"]],
   ["How many teaspoons can a bowl of cereal contain?", "four", ["four", "thirty-five", "one"]],
   ["Why is the sugar in fruit different?", "Fruit also contains fibre and water.", ["Fruit also contains fibre and water.", "It's sweeter.", "It's added by companies."]],
   ["What does Dr Berry advise?", "read the labels", ["read the labels", "stop eating fruit", "eat more cereal"]],
  ],
  glossario=[["bitter", "amargo", "amargo", "with a strong, unpleasant taste"], ["poisonous", "venenoso", "venenoso", "able to kill or make you ill"], ["teaspoon", "colher de chá", "cucharadita", "a small spoon"], ["processed food", "comida processada", "comida procesada", "food changed by industry"], ["label", "rótulo, etiqueta", "etiqueta", "information printed on a product"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva sobre a sua alimentação (cerca de 100 palavras): o que você gosta e não gosta em geral (sem artigo) e alguns pratos ou produtos específicos (com the). Inclua as refeições (for breakfast / lunch / dinner) sem artigo.",
   es="Escribe sobre tu alimentación (unas 100 palabras): lo que te gusta y no te gusta en general (sin artículo) y algunos platos o productos concretos (con the). Incluye las comidas del día (for breakfast / lunch / dinner) sin artículo.",
   en="Write about your eating habits (about 100 words): what you like and don't like in general (no article) and some specific dishes or products (with the). Include meals (for breakfast / lunch / dinner) without an article."),
  min=90, usar=["for breakfast", "I love", "The", "I don't like"],
  modelo="I'm not a very healthy eater, but I'm trying to improve. For breakfast, I usually have coffee and bread with butter. I love coffee — I drink about four cups a day! For lunch, I eat rice, beans and meat, like most Brazilians. The beans my mother makes are the best in the world. I don't like fish very much, but I love the fried fish they sell at the beach near my grandparents' house. For dinner, I often have soup. I know sugar is bad for me, so I'm trying to eat fewer sweets and more fruit.",
  dicas=dict(pt="I'm not a very healthy eater, but… · For breakfast, I usually have… · I love… — … · For lunch, I eat…, like most… · The… my mother makes are… · I don't like… very much, but I love the… · For dinner, I often have… · I know… is bad for me, so…", es="I'm not a very healthy eater, but… · For breakfast, I usually have… · I love… — … · For lunch, I eat…, like most… · The… my mother makes are… · I don't like… very much, but I love the… · For dinner, I often have… · I know… is bad for me, so…", en="I'm not a very healthy eater, but… · For breakfast, I usually have… · I love… — … · For lunch, I eat…, like most… · The… my mother makes are… · I don't like… very much, but I love the… · For dinner, I often have… · I know… is bad for me, so…"),
 ),
 ex=[
  ["In general, do you like ___?", "cheese", ["cheese", "the cheese", "a cheese"]],
  ["I don't like ___ cheese in this sandwich.", "the", ["the", "a", "some of"]],
  ["Some people find it a bit ___.", "salty", ["salty", "salt", "salted of"]],
  ["What about the bread? Is it ___?", "homemade", ["homemade", "housemade", "made home"]],
  ["I think bread from ___ supermarket has too much sugar.", "the", ["the", "an", "these"]],
  ["___ is everywhere these days.", "Sugar", ["Sugar", "The sugar", "A sugar"]],
  ["Have ___ apple instead.", "an", ["an", "a", "the some"]],
  ["___ apples from my garden are really sweet.", "The", ["The", "An", "Some of"]],
  ["___ are my favourite fruit!", "Apples", ["Apples", "The apples", "An apple"]],
  ["What do you usually have for ___?", "breakfast", ["breakfast", "the breakfast", "a breakfast"]],
  ["Coffee and ___.", "toast", ["toast", "a toast", "toasts of"]],
  ["Breakfast is ___ most important meal of the day!", "the", ["the", "a", "an"]],
 ],
 ex2=[
  ["___ vegetables are good for you.", "Fresh", ["Fresh", "A fresh", "An fresh"]],
  ["Can you pass me ___ salt, please?", "the", ["the", "a", "an"]],
  ["I'm allergic to ___, so I drink soya instead.", "milk", ["milk", "the milk", "a milk"]],
  ["We had ___ lovely dinner at the new Italian restaurant.", "a", ["a", "the", "an"]],
  ["___ coffee here is excellent.", "The", ["The", "A", "An"]],
  ["I usually have ___ at one o'clock.", "lunch", ["lunch", "the lunch", "a lunch"]],
  ["Is there ___ orange in the fridge?", "an", ["an", "a", "the some"]],
  ["___ is my weakness.", "Chocolate", ["Chocolate", "The chocolate", "A chocolate"]],
 ],
 falar=[
  ["Do you like cheese?", "Você gosta de queijo?", "¿Te gusta el queso?"],
  ["I love cheese! But I don't like the cheese in this sandwich.", "Adoro queijo! Mas não gosto do queijo deste sanduíche.", "¡Me encanta el queso! Pero no me gusta el queso de este sándwich."],
  ["It's goat's cheese. Some people find it a bit salty.", "É queijo de cabra. Algumas pessoas acham um pouco salgado.", "Es queso de cabra. A algunos les parece un poco salado."],
  ["What about the bread? Is it homemade?", "E o pão? É caseiro?", "¿Y el pan? ¿Es casero?"],
  ["Bread from the supermarket has too much sugar.", "O pão do supermercado tem açúcar demais.", "El pan del supermercado tiene demasiado azúcar."],
  ["Sugar is everywhere these days.", "Tem açúcar em tudo hoje em dia.", "Hoy en día hay azúcar en todo."],
  ["Have an apple instead.", "Come uma maçã então.", "Cómete una manzana."],
  ["Apples are my favourite fruit!", "Maçã é a minha fruta favorita!", "¡Las manzanas son mi fruta favorita!"],
  ["What do you usually have for breakfast?", "O que você costuma comer no café da manhã?", "¿Qué sueles desayunar?"],
  ["Breakfast is the most important meal of the day!", "O café da manhã é a refeição mais importante do dia!", "¡El desayuno es la comida más importante del día!"],
 ],
 trans=[
  ["neg", "I like cheese.", ["I don't like cheese.", "I do not like cheese."]],
  ["perg", "You like cheese.", ["Do you like cheese?"]],
  ["sujeito", "I love apples.", ["She loves apples."], "She"],
  ["corrigir", "The sugar is bad for you.", ["Sugar is bad for you."]],
  ["corrigir", "I love the cheese. (em geral)", ["I love cheese."]],
  ["corrigir", "What do you have for the breakfast?", ["What do you have for breakfast?"]],
  ["corrigir", "Have a apple.", ["Have an apple."]],
  ["completar", "(Eu adoro queijo — em geral) I love ___.", ["cheese"]],
  ["completar", "(…o queijo deste sanduíche) I don't like ___ in this sandwich.", ["the cheese"]],
  ["completar", "(As maçãs do meu quintal…) ___ from my garden are sweet.", ["The apples"]],
 ],
))

L.append(dict(
 id=632, tit="She's in hospital in the UK", pt="the com lugares e instituições", es="the con lugares e instituciones", en="the with places and institutions",
 cenas=[dict(pt="A tia doente", es="La tía enferma", en="The aunt in hospital"), dict(pt="Planos de viagem", es="Planes de viaje", en="Travel plans")],
 dlg=[
  ["Liv", "Why weren't you at work yesterday?", "Por que você não estava no trabalho ontem?", "¿Por qué no fuiste a trabajar ayer?"],
  ["Ali", "My aunt is in hospital. I went to see her.", "A minha tia está internada. Fui visitar ela.", "Mi tía está en el hospital. Fui a verla."],
  ["Liv", "Oh no. Is it serious?", "Ah, não. É grave?", "Ay, no. ¿Es grave?"],
  ["Ali", "Not too serious. She broke her leg. She'll be home by the weekend.", "Não muito. Ela quebrou a perna. Vai estar em casa até o fim de semana.", "No mucho. Se ha roto la pierna. Estará en casa el fin de semana."],
  ["Liv", "Which hospital is she in?", "Em qual hospital ela está?", "¿En qué hospital está?"],
  ["Ali", "The one near the river. I went to the hospital straight after school.", "No que fica perto do rio. Fui ao hospital direto da escola.", "En el que está cerca del río. Fui al hospital justo después de clase."],
  ["Liv", "After school? Are you still at school?", "Da escola? Você ainda está na escola?", "¿Después de clase? ¿Todavía vas al colegio?"],
  ["Ali", "No, I mean the school where I teach! I'm a teacher, remember?", "Não, quero dizer a escola onde eu dou aula! Sou professor, lembra?", "¡No, me refiero al colegio donde doy clase! Soy profesor, ¿recuerdas?"],
 ],
 cena2=[
  ["Liv", "Where are you going on holiday?", "Para onde você vai nas férias?", "¿Adónde te vas de vacaciones?"],
  ["Ali", "To the USA. We're flying to New York, then driving to the Rocky Mountains.", "Para os Estados Unidos. Vamos voar para Nova York e depois dirigir até as Montanhas Rochosas.", "A Estados Unidos. Volamos a Nueva York y luego vamos en coche a las Montañas Rocosas."],
  ["Liv", "Amazing! Will you see the Pacific?", "Incrível! Você vai ver o Pacífico?", "¡Increíble! ¿Verás el Pacífico?"],
  ["Ali", "Not this time. Maybe next year, when we visit Canada.", "Não desta vez. Talvez ano que vem, quando visitarmos o Canadá.", "Esta vez no. Quizá el año que viene, cuando visitemos Canadá."],
 ],
 voc=[
  ["be in hospital", "estar internado", "estar en el hospital", "be a patient in hospital"],
  ["serious", "grave", "grave", "very bad"],
  ["break your leg", "quebrar a perna", "romperse la pierna", "damage the bone in your leg"],
  ["be home", "estar em casa", "estar en casa", "be at your house"],
  ["by the weekend", "até o fim de semana", "para el fin de semana", "not later than the weekend"],
  ["river", "rio", "río", "a natural flow of water"],
  ["straight after", "direto depois de", "justo después de", "immediately after"],
  ["be at school", "estar na escola (como aluno)", "ir al colegio (como alumno)", "be a student"],
  ["I mean…", "Quero dizer…", "Me refiero a…", "I want to say"],
  ["teach", "dar aula", "dar clase", "work as a teacher"],
  ["go on holiday", "ir de férias", "irse de vacaciones", "travel for pleasure"],
  ["the USA", "os Estados Unidos", "Estados Unidos", "the United States of America"],
  ["fly to", "voar para", "volar a", "travel by plane"],
  ["the Rocky Mountains", "as Montanhas Rochosas", "las Montañas Rocosas", "a mountain range in North America"],
  ["the Pacific", "o Pacífico", "el Pacífico", "the largest ocean"],
  ["go to prison", "ir para a prisão", "ir a la cárcel", "be sent to prison as a punishment"],
 ],
 gram=dict(
  pt="<b>Instituições: sem artigo × com the</b><br>• <b>Sem artigo</b> = para o propósito principal: <i>She's <b>in hospital</b>.</i> (é paciente) · <i>go to <b>school</b></i> (estudar) · <i>go to <b>university</b> · go to <b>prison</b> · go to <b>church</b> · go to <b>bed</b></i><br>• <b>Com the</b> = o prédio / outro motivo: <i>I went to <b>the hospital</b> to see her.</i> (visitante) · <i><b>the school</b> where I teach</i>" + HR +
     "<b>Lugares geográficos</b><br>• <b>Sem artigo</b>: a maioria dos países e cidades (<i>Canada, Brazil, New York, London</i>), continentes (<i>Asia</i>), montanhas únicas (<i>Everest</i>), lagos (<i>Lake Como</i>)" + HR +
     "• <b>Com the</b>: países com <i>States / Kingdom / Republic</i> ou no plural (<i><b>the</b> USA, <b>the</b> UK, <b>the</b> Netherlands</i>), oceanos, mares e rios (<i><b>the</b> Pacific, <b>the</b> Amazon</i>), cadeias de montanhas (<i><b>the</b> Alps, <b>the</b> Rocky Mountains</i>), desertos (<i><b>the</b> Sahara</i>)" + HR +
     "<b>Outros</b><br>• Sem artigo: <i>at home · at work · go home</i> (✘ <i>go to home</i>)<br>• ✘ <i>She's in the hospital</i> (britânico: paciente) → ✔ <i>She's in hospital</i> (no inglês americano usam <i>the</i>)<br>• ✘ <i>the Brazil</i> → ✔ <i>Brazil</i>",
  es="<b>Instituciones: sin artículo × con the</b><br>• <b>Sin artículo</b> = para su función principal: <i>She's <b>in hospital</b>.</i> (es paciente) · <i>go to <b>school</b></i> (estudiar) · <i>go to <b>university</b> · go to <b>prison</b> · go to <b>church</b> · go to <b>bed</b></i><br>• <b>Con the</b> = el edificio / otro motivo: <i>I went to <b>the hospital</b> to see her.</i> (visitante) · <i><b>the school</b> where I teach</i>" + HR +
     "<b>Lugares geográficos</b><br>• <b>Sin artículo</b>: la mayoría de países y ciudades (<i>Canada, Brazil, New York, London</i>), continentes (<i>Asia</i>), montañas sueltas (<i>Everest</i>), lagos (<i>Lake Como</i>)" + HR +
     "• <b>Con the</b>: países con <i>States / Kingdom / Republic</i> o en plural (<i><b>the</b> USA, <b>the</b> UK, <b>the</b> Netherlands</i>), océanos, mares y ríos (<i><b>the</b> Pacific, <b>the</b> Amazon</i>), cordilleras (<i><b>the</b> Alps, <b>the</b> Rocky Mountains</i>), desiertos (<i><b>the</b> Sahara</i>)" + HR +
     "<b>Otros</b><br>• Sin artículo: <i>at home · at work · go home</i> (✘ <i>go to home</i>)<br>• ✘ <i>She's in the hospital</i> (británico: paciente) → ✔ <i>She's in hospital</i> (en inglés americano usan <i>the</i>)<br>• ✘ <i>the Brazil</i> → ✔ <i>Brazil</i>",
  en="<b>Institutions</b>: no article for the main purpose (<i>in hospital, go to school / university / prison / bed</i>) · <i>the</i> for the building (<i>went to the hospital to visit</i>)" + HR +
     "No article: most countries, cities, continents, single mountains, lakes" + HR +
     "<i>the</i>: <i>the USA, the UK, the Netherlands, the Pacific, the Amazon, the Alps, the Sahara</i>" + HR +
     "<i>at home, at work, go home</i> · ✘ <i>the Brazil</i>",
 ),
 leitura=dict(
  tit="From the Amazon to the Alps: the journey of your breakfast",
  texto="Have you ever thought about where your breakfast comes from? For millions of people in the UK, a typical morning starts with coffee, toast, orange juice and perhaps a banana. But these simple foods have travelled thousands of kilometres to reach the table.\nThe coffee was probably grown in Brazil, Colombia or Vietnam. Brazil is the world's largest producer, and most of its coffee comes from the south-east of the country, not from the Amazon, as many people think. The beans are shipped across the Atlantic to ports in the Netherlands and Germany, and then transported to the UK by lorry.\nThe bananas usually come from Central America — Costa Rica, Ecuador or the Dominican Republic. They are picked while still green and travel by refrigerated ship for about two weeks. The orange juice may come from Spain or Florida in the USA, and the wheat for the bread is often grown in Canada.\nEven the butter may not be local. Some of the butter sold in British supermarkets comes from Ireland or New Zealand — on the other side of the world.\nThis long journey has an environmental cost. Food transport produces millions of tonnes of carbon dioxide every year. However, experts say it's not always as simple as \"local is better\". Tomatoes grown in heated greenhouses in the UK can actually produce more pollution than tomatoes grown in the sun in Spain and transported to London.",
  perguntas=[
   ["Which country is the world's largest coffee producer?", "Brazil", ["Brazil", "Colombia", "Vietnam"]],
   ["Where does most of Brazil's coffee come from?", "the south-east of the country", ["the south-east of the country", "the Amazon", "the coast"]],
   ["How do bananas travel?", "by refrigerated ship", ["by refrigerated ship", "by plane", "by lorry only"]],
   ["Where does some butter in British supermarkets come from?", "Ireland or New Zealand", ["Ireland or New Zealand", "Spain", "Canada"]],
   ["Why isn't local food always better?", "Heated greenhouses can produce more pollution.", ["Heated greenhouses can produce more pollution.", "Local food is more expensive.", "Local food tastes worse."]],
  ],
  glossario=[["producer", "produtor", "productor", "a country or company that makes something"], ["ship", "enviar por navio", "enviar por barco", "send by sea"], ["refrigerated", "refrigerado", "refrigerado", "kept cold"], ["wheat", "trigo", "trigo", "a plant used to make flour"], ["greenhouse", "estufa", "invernadero", "a glass building for growing plants"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Descreva uma viagem que você fez ou gostaria de fazer (cerca de 100 palavras). Use nomes de países, cidades, rios, montanhas ou oceanos com e sem the, e pelo menos uma instituição (hospital, school, university, home, work) com e sem artigo.",
   es="Describe un viaje que hiciste o te gustaría hacer (unas 100 palabras). Usa nombres de países, ciudades, ríos, montañas u océanos con y sin the, y al menos una institución (hospital, school, university, home, work) con y sin artículo.",
   en="Describe a trip you took or would like to take (about 100 words). Use names of countries, cities, rivers, mountains or oceans with and without the, and at least one institution (hospital, school, university, home, work) with and without an article."),
  min=90, usar=["the", "the USA", "university", "home"],
  modelo="When I finish university, I'd love to travel round South America. I'd start in Peru, where I want to walk to Machu Picchu in the Andes. Then I'd take a boat on the Amazon and spend a week in the rainforest. After that, I'd fly to Chile and visit the Atacama, the driest desert in the world. One day I'd also like to visit the USA and see the Grand Canyon. My brother went there last year, but he got ill and ended up in hospital for two days! I'd visit my cousin at the hospital where she works, too. Then I'd go home and save for the next trip.",
  dicas=dict(pt="When I finish university, I'd love to travel round… · I'd start in…, where I want to… in the… · Then I'd take a boat on the… · After that, I'd fly to… and visit the… · One day I'd also like to visit the… · … ended up in hospital… · Then I'd go home and…", es="When I finish university, I'd love to travel round… · I'd start in…, where I want to… in the… · Then I'd take a boat on the… · After that, I'd fly to… and visit the… · One day I'd also like to visit the… · … ended up in hospital… · Then I'd go home and…", en="When I finish university, I'd love to travel round… · I'd start in…, where I want to… in the… · Then I'd take a boat on the… · After that, I'd fly to… and visit the… · One day I'd also like to visit the… · … ended up in hospital… · Then I'd go home and…"),
 ),
 ex=[
  ["Why weren't you at ___ yesterday?", "work", ["work", "the work", "a work"]],
  ["My aunt is in ___.", "hospital", ["hospital", "a hospital", "hospitals"]],
  ["She'll be ___ by the weekend.", "home", ["home", "at the home", "to home"]],
  ["Which ___ is she in?", "hospital", ["hospital", "the hospital", "hospitals"]],
  ["I went to ___ hospital to visit her straight after school.", "the", ["the", "an", "these"]],
  ["Are you still at ___?", "school", ["school", "the school", "a school"]],
  ["I mean ___ school where I teach!", "the", ["the", "an", "these"]],
  ["We're going to ___ USA in July.", "the", ["the", "a", "an"]],
  ["We're flying to ___, then driving west.", "New York", ["New York", "the New York", "a New York"]],
  ["… then driving to ___ Rocky Mountains.", "the", ["the", "a", "an"]],
  ["Will you see ___ Pacific?", "the", ["the", "a", "an"]],
  ["Maybe next year, when we visit ___.", "Canada", ["Canada", "the Canada", "a Canada"]],
 ],
 ex2=[
  ["The Nile is ___ longest river in Africa.", "the", ["the", "a", "an"]],
  ["He was sent to ___ for five years.", "prison", ["prison", "the prisons", "a prisons"]],
  ["What time do you usually go to ___?", "bed", ["bed", "the bed", "a bed"]],
  ["They spent their honeymoon in ___ Maldives.", "the", ["the", "a", "an"]],
  ["He lives in ___ Netherlands.", "the", ["the", "a", "an"]],
  ["Have you ever seen ___?", "Mount Everest", ["Mount Everest", "the Mount Everest", "a Mount Everest"]],
  ["Lake Titicaca is in ___ Andes.", "the", ["the", "a", "an"]],
  ["I'm tired. I'm going ___ now.", "home", ["home", "to home", "at home"]],
 ],
 falar=[
  ["Why weren't you at work yesterday?", "Por que você não estava no trabalho ontem?", "¿Por qué no fuiste a trabajar ayer?"],
  ["My aunt is in hospital. I went to see her.", "A minha tia está internada. Fui visitar ela.", "Mi tía está en el hospital. Fui a verla."],
  ["She broke her leg. She'll be home by the weekend.", "Ela quebrou a perna. Vai estar em casa até o fim de semana.", "Se ha roto la pierna. Estará en casa el fin de semana."],
  ["Which hospital is she in?", "Em qual hospital ela está?", "¿En qué hospital está?"],
  ["I went to the hospital straight after school.", "Fui ao hospital direto da escola.", "Fui al hospital justo después de clase."],
  ["I mean the school where I teach!", "Quero dizer a escola onde eu dou aula!", "¡Me refiero al colegio donde doy clase!"],
  ["Where are you going on holiday?", "Para onde você vai nas férias?", "¿Adónde te vas de vacaciones?"],
  ["We're flying to New York, then driving to the Rocky Mountains.", "Vamos voar para Nova York e depois dirigir até as Montanhas Rochosas.", "Volamos a Nueva York y luego vamos en coche a las Montañas Rocosas."],
  ["Amazing! Will you see the Pacific?", "Incrível! Você vai ver o Pacífico?", "¡Increíble! ¿Verás el Pacífico?"],
  ["Maybe next year, when we visit Canada.", "Talvez ano que vem, quando visitarmos o Canadá.", "Quizá el año que viene, cuando visitemos Canadá."],
 ],
 trans=[
  ["neg", "She's in hospital.", ["She isn't in hospital.", "She's not in hospital.", "She is not in hospital."]],
  ["perg", "She's in hospital.", ["Is she in hospital?"]],
  ["sujeito", "My aunt is in hospital.", ["My uncle is in hospital."], "My uncle"],
  ["corrigir", "We're going to the Canada.", ["We're going to Canada."]],
  ["corrigir", "I'm going to home now.", ["I'm going home now."]],
  ["corrigir", "They live in USA.", ["They live in the USA."]],
  ["corrigir", "We sailed across Atlantic.", ["We sailed across the Atlantic."]],
  ["completar", "(Ela está internada) She's ___.", ["in hospital"]],
  ["completar", "(Vamos para os Estados Unidos) We're going to ___.", ["the USA", "the United States"]],
  ["completar", "(Vou para casa) I'm going ___.", ["home"]],
 ],
))

L.append(dict(
 id=633, tit="A loaf of bread and a bar of chocolate", pt="Quantidades e recipientes: a piece of, a slice of, a carton of", es="Cantidades y envases: a piece of, a slice of, a carton of", en="Partitives and containers: a piece of, a slice of, a carton of",
 cenas=[dict(pt="A lista de compras", es="La lista de la compra", en="The shopping list"), dict(pt="No café", es="En la cafetería", en="At the café")],
 dlg=[
  ["Mum", "Can you go to the shop? We need a loaf of bread and a carton of milk.", "Você pode ir à loja? A gente precisa de um pão de forma e uma caixa de leite.", "¿Puedes ir a la tienda? Necesitamos una barra de pan y un cartón de leche."],
  ["Kai", "Sure. Anything else?", "Claro. Mais alguma coisa?", "Claro. ¿Algo más?"],
  ["Mum", "A bag of rice, a tin of tomatoes and a jar of honey.", "Um pacote de arroz, uma lata de tomate e um pote de mel.", "Una bolsa de arroz, una lata de tomate y un tarro de miel."],
  ["Kai", "Can I get a bar of chocolate too?", "Posso comprar uma barra de chocolate também?", "¿Puedo coger también una tableta de chocolate?"],
  ["Mum", "Only one! And a bottle of olive oil — we've run out.", "Só uma! E uma garrafa de azeite — acabou.", "¡Solo una! Y una botella de aceite de oliva, que se nos ha acabado."],
  ["Kai", "How about fruit?", "E fruta?", "¿Y fruta?"],
  ["Mum", "Get a bunch of bananas and a kilo of apples.", "Compra um cacho de bananas e um quilo de maçãs.", "Coge un racimo de plátanos y un kilo de manzanas."],
  ["Kai", "That's a lot to carry! I'll take two bags.", "É muita coisa para carregar! Vou levar duas sacolas.", "¡Es mucho para cargar! Me llevo dos bolsas."],
 ],
 cena2=[
  ["Waiter", "What can I get you?", "O que vai ser?", "¿Qué le pongo?"],
  ["Kai", "A cup of tea and a slice of carrot cake, please.", "Uma xícara de chá e uma fatia de bolo de cenoura, por favor.", "Una taza de té y un trozo de tarta de zanahoria, por favor."],
  ["Waiter", "Would you like a glass of water as well?", "Quer um copo de água também?", "¿Quiere también un vaso de agua?"],
  ["Kai", "Yes, please. And could I have a piece of advice? What's the best cake here?", "Sim, por favor. E posso pedir um conselho? Qual é o melhor bolo daqui?", "Sí, por favor. ¿Y me da un consejo? ¿Cuál es la mejor tarta de aquí?"],
 ],
 voc=[
  ["a loaf of bread", "um pão (inteiro)", "una barra / hogaza de pan", "a whole bread"],
  ["a carton of milk", "uma caixa de leite", "un cartón de leche", "a paper box of milk"],
  ["a bag of rice", "um pacote de arroz", "una bolsa de arroz", "rice in a bag"],
  ["a tin of tomatoes", "uma lata de tomate", "una lata de tomate", "tomatoes in a metal container"],
  ["a jar of honey", "um pote de mel", "un tarro de miel", "honey in a glass container"],
  ["a bar of chocolate", "uma barra de chocolate", "una tableta de chocolate", "a flat block of chocolate"],
  ["a bottle of olive oil", "uma garrafa de azeite", "una botella de aceite de oliva", "oil in a bottle"],
  ["run out", "acabar", "acabarse", "have no more"],
  ["a bunch of bananas", "um cacho de bananas", "un racimo de plátanos", "bananas joined together"],
  ["a kilo of", "um quilo de", "un kilo de", "1,000 grams of"],
  ["carry", "carregar", "cargar, llevar", "hold and take somewhere"],
  ["a cup of tea", "uma xícara de chá", "una taza de té", "tea in a cup"],
  ["a slice of cake", "uma fatia de bolo", "un trozo de tarta", "a thin piece cut from a cake"],
  ["a glass of water", "um copo de água", "un vaso de agua", "water in a glass"],
  ["as well", "também", "también", "too"],
  ["a piece of advice", "um conselho", "un consejo", "one suggestion"],
 ],
 gram=dict(
  pt="<b>Incontáveis não têm plural nem <i>a/an</i></b> — use uma <b>medida ou recipiente + of</b><br>• <i>bread</i> → <i>a <b>loaf</b> of bread · a <b>slice</b> of bread</i><br>• <i>milk</i> → <i>a <b>carton</b> / <b>bottle</b> / <b>glass</b> of milk</i><br>• <i>chocolate</i> → <i>a <b>bar</b> of chocolate · a <b>piece</b> of chocolate</i>" + HR +
     "<b>Recipientes</b>: <i>a bag of rice · a tin / can of tomatoes · a jar of honey · a box of cereal · a packet of biscuits · a bottle of oil · a cup of tea</i><br><b>Partes</b>: <i>a slice of cake / pizza / bread · a piece of cheese / paper / advice · a bunch of bananas / grapes / flowers</i>" + HR +
     "<b>Plural: muda o recipiente, não o alimento</b><br>• <i>two <b>loaves</b> of bread · three <b>cartons</b> of milk · two <b>slices</b> of cake</i><br>• ✘ <i>two breads · three milks</i> (no supermercado)" + HR +
     "<b>Atenção</b><br>• ✘ <i>an advice</i> → ✔ <i>a piece of advice / some advice</i><br>• Num café, é comum <i>Two coffees, please</i> (= duas xícaras de café) — informal",
  es="<b>Los incontables no tienen plural ni <i>a/an</i></b> — usa una <b>medida o envase + of</b><br>• <i>bread</i> → <i>a <b>loaf</b> of bread · a <b>slice</b> of bread</i><br>• <i>milk</i> → <i>a <b>carton</b> / <b>bottle</b> / <b>glass</b> of milk</i><br>• <i>chocolate</i> → <i>a <b>bar</b> of chocolate · a <b>piece</b> of chocolate</i>" + HR +
     "<b>Envases</b>: <i>a bag of rice · a tin / can of tomatoes · a jar of honey · a box of cereal · a packet of biscuits · a bottle of oil · a cup of tea</i><br><b>Partes</b>: <i>a slice of cake / pizza / bread · a piece of cheese / paper / advice · a bunch of bananas / grapes / flowers</i>" + HR +
     "<b>Plural: cambia el envase, no el alimento</b><br>• <i>two <b>loaves</b> of bread · three <b>cartons</b> of milk · two <b>slices</b> of cake</i><br>• ✘ <i>two breads · three milks</i> (en el súper)" + HR +
     "<b>Ojo</b><br>• ✘ <i>an advice</i> → ✔ <i>a piece of advice / some advice</i><br>• En una cafetería, es normal <i>Two coffees, please</i> (= dos tazas de café) — informal",
  en="<b>Uncountables need a container or unit + of</b>: <i>a loaf / slice of bread · a carton / glass of milk · a bar / piece of chocolate</i>" + HR +
     "<i>a bag of rice · a tin of tomatoes · a jar of honey · a packet of biscuits · a bunch of bananas · a piece of advice</i>" + HR +
     "Plural changes the container: <i>two loaves of bread</i> (✘ <i>two breads</i>)" + HR +
     "✘ <i>an advice</i> · informal <i>two coffees</i>",
 ),
 leitura=dict(
  tit="What's in a typical British shopping basket?",
  texto="Every year, the UK's Office for National Statistics publishes a list of the products that people buy most often. It's called the \"shopping basket\", and it helps the government measure how much prices are rising. The basket contains about 700 items, and it changes as people's habits change.\nSome items have been on the list for decades: a loaf of white bread, a pint of milk, a dozen eggs, a jar of instant coffee and a packet of tea bags. But others come and go. In the 1950s, the basket included a rabbit and a tin of corned beef. In the 1980s, video recorders and cassette tapes were added. More recently, items like DVDs, digital cameras and tins of spaghetti have been removed, while new ones have been added: bags of frozen berries, bottles of plant-based milk, packets of meat-free sausages and, after 2020, cans of hand sanitiser.\nThe changes tell an interesting story. The British are eating more fruit and vegetables and fewer tinned foods. They are buying more healthy snacks, like bags of nuts, and fewer bars of chocolate. And as more people work from home, products such as office chairs and coffee machines have appeared on the list.\n\"The basket is like a photo of our daily lives,\" says economist Mike Hardie. \"If you want to understand how a country lives, look at what it buys.\"",
  perguntas=[
   ["Why does the government use the shopping basket?", "to measure how much prices are rising", ["to measure how much prices are rising", "to choose what to sell", "to help supermarkets"]],
   ["How many items does the basket contain?", "about 700", ["about 700", "about 50", "about 7,000"]],
   ["Which item was in the basket in the 1950s?", "a rabbit", ["a rabbit", "a DVD", "plant-based milk"]],
   ["What have the British started buying more of?", "fruit and vegetables", ["fruit and vegetables", "tinned food", "bars of chocolate"]],
   ["Why have office chairs appeared on the list?", "More people work from home.", ["More people work from home.", "Offices are closing.", "They're cheaper now."]],
  ],
  glossario=[["measure", "medir", "medir", "find the size or amount of"], ["pint", "pint (medida, ~0,57 l)", "pinta (~0,57 l)", "a British measure for liquids"], ["a dozen", "uma dúzia", "una docena", "twelve"], ["frozen", "congelado", "congelado", "kept very cold"], ["hand sanitiser", "álcool em gel", "gel desinfectante", "liquid that kills germs on your hands"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva a sua lista de compras da semana em forma de texto (cerca de 100 palavras). Use pelo menos oito expressões com recipientes ou partes (a loaf of, a carton of, a bag of, a jar of, a packet of, a slice of…) e pelo menos dois plurais (two bottles of…).",
   es="Escribe tu lista de la compra de la semana en forma de texto (unas 100 palabras). Usa al menos ocho expresiones con envases o partes (a loaf of, a carton of, a bag of, a jar of, a packet of, a slice of…) y al menos dos plurales (two bottles of…).",
   en="Write your shopping list for the week as a short text (about 100 words). Use at least eight container or unit expressions (a loaf of, a carton of, a bag of, a jar of, a packet of, a slice of…) and at least two plurals (two bottles of…)."),
  min=90, usar=["a loaf of", "cartons of", "a bag of", "two"],
  modelo="This week I need to go shopping because the fridge is almost empty. First, I need a loaf of bread for breakfast and two cartons of milk. I'm going to buy a bag of rice and a kilo of black beans, because I always cook them on Sundays. I also need a jar of coffee — I can't live without it! For snacks, I'll get a bunch of bananas and a packet of biscuits. My flatmate asked me to buy two bottles of water and a bar of chocolate. And if there's any money left, I'll treat myself to a slice of cake at the bakery.",
  dicas=dict(pt="This week I need to go shopping because… · First, I need a loaf of… and two cartons of… · I'm going to buy a bag of… and a kilo of…, because… · I also need a jar of… · For snacks, I'll get a bunch of… and a packet of… · … asked me to buy two bottles of… · I'll treat myself to a slice of…", es="This week I need to go shopping because… · First, I need a loaf of… and two cartons of… · I'm going to buy a bag of… and a kilo of…, because… · I also need a jar of… · For snacks, I'll get a bunch of… and a packet of… · … asked me to buy two bottles of… · I'll treat myself to a slice of…", en="This week I need to go shopping because… · First, I need a loaf of… and two cartons of… · I'm going to buy a bag of… and a kilo of…, because… · I also need a jar of… · For snacks, I'll get a bunch of… and a packet of… · … asked me to buy two bottles of… · I'll treat myself to a slice of…"),
 ),
 ex=[
  ["We need a ___ of bread.", "loaf", ["loaf", "slice of", "bar"]],
  ["… and a ___ of milk.", "carton", ["carton", "loaf", "bunch"]],
  ["A bag ___ rice.", "of", ["of", "with", "for"]],
  ["I opened a ___ of tomatoes for the sauce.", "tin", ["tin", "loaf", "slice"]],
  ["… and a ___ of honey.", "jar", ["jar", "bunch", "loaf"]],
  ["Can I get a ___ of chocolate too?", "bar", ["bar", "loaf", "bunch"]],
  ["And a ___ of olive oil.", "bottle", ["bottle", "bunch", "slice"]],
  ["Get a ___ of bananas.", "bunch", ["bunch", "loaf", "slice"]],
  ["That's a lot to ___!", "carry", ["carry", "bring of", "car"]],
  ["A cup of tea and a ___ of carrot cake, please.", "slice", ["slice", "loaf", "bunch"]],
  ["Would you like a ___ of water as well?", "glass", ["glass", "slice", "loaf"]],
  ["Could I have a piece of ___?", "advice", ["advice", "advise", "advices"]],
 ],
 ex2=[
  ["I bought two ___ of bread.", "loaves", ["loaves", "loafs", "breads"]],
  ["Can I have a ___ of pizza?", "slice", ["slice", "loaf", "bar"]],
  ["She gave me some good ___.", "advice", ["advice", "advices", "an advice"]],
  ["We need three ___ of milk.", "cartons", ["cartons", "milks", "carton"]],
  ["He brought her a ___ of flowers.", "bunch", ["bunch", "bar", "slice"]],
  ["There's a ___ of biscuits in the cupboard.", "packet", ["packet", "loaf", "slice"]],
  ["I'd like a ___ of orange juice, please.", "glass", ["glass", "loaf", "bar"]],
  ["Can you give me a ___ of paper?", "piece", ["piece", "slice of", "bunch"]],
 ],
 falar=[
  ["We need a loaf of bread and a carton of milk.", "A gente precisa de um pão de forma e uma caixa de leite.", "Necesitamos una barra de pan y un cartón de leche."],
  ["A bag of rice, a tin of tomatoes and a jar of honey.", "Um pacote de arroz, uma lata de tomate e um pote de mel.", "Una bolsa de arroz, una lata de tomate y un tarro de miel."],
  ["Can I get a bar of chocolate too?", "Posso comprar uma barra de chocolate também?", "¿Puedo coger también una tableta de chocolate?"],
  ["And a bottle of olive oil — we've run out.", "E uma garrafa de azeite — acabou.", "Y una botella de aceite de oliva, que se nos ha acabado."],
  ["Get a bunch of bananas and a kilo of apples.", "Compra um cacho de bananas e um quilo de maçãs.", "Coge un racimo de plátanos y un kilo de manzanas."],
  ["That's a lot to carry!", "É muita coisa para carregar!", "¡Es mucho para cargar!"],
  ["I'll take two bags. It's a lot to carry.", "Vou levar duas sacolas. É muita coisa para carregar.", "Me llevo dos bolsas. Es mucho para cargar."],
  ["A cup of tea and a slice of carrot cake, please.", "Uma xícara de chá e uma fatia de bolo de cenoura, por favor.", "Una taza de té y un trozo de tarta de zanahoria, por favor."],
  ["Would you like a glass of water as well?", "Quer um copo de água também?", "¿Quiere también un vaso de agua?"],
  ["Could I have a piece of advice?", "Posso pedir um conselho?", "¿Me da un consejo?"],
 ],
 trans=[
  ["neg", "We need a carton of milk.", ["We don't need a carton of milk.", "We do not need a carton of milk."]],
  ["perg", "You'd like a glass of water.", ["Would you like a glass of water?"]],
  ["sujeito", "I need a loaf of bread.", ["She needs a loaf of bread."], "She"],
  ["corrigir", "I bought two breads.", ["I bought two loaves of bread."]],
  ["corrigir", "She gave me an advice.", ["She gave me a piece of advice.", "She gave me some advice."]],
  ["corrigir", "We need three milks.", ["We need three cartons of milk.", "We need three bottles of milk."]],
  ["corrigir", "A slice of cake with tea, please. I'd like two slice.", ["A slice of cake with tea, please. I'd like two slices."]],
  ["completar", "(um pão de forma) a ___ bread", ["loaf of"]],
  ["completar", "(uma fatia de bolo) a ___ cake", ["slice of", "piece of"]],
  ["completar", "(um conselho) a ___ advice", ["piece of"]],
 ],
))

L.append(dict(
 id=634, tit="The news is good, but the luggage is heavy", pt="Incontáveis que confundem: news, advice, luggage, furniture, information", es="Incontables que confunden: news, advice, luggage, furniture, information", en="Tricky uncountables: news, advice, luggage, furniture, information",
 cenas=[dict(pt="A mudança", es="La mudanza", en="The move"), dict(pt="No aeroporto", es="En el aeropuerto", en="At the airport")],
 dlg=[
  ["Mia", "I've got some great news! We've found a new flat!", "Tenho uma ótima notícia! Achamos um apartamento novo!", "¡Tengo una noticia buenísima! ¡Hemos encontrado piso nuevo!"],
  ["Sam", "Congratulations! Is it furnished?", "Parabéns! É mobiliado?", "¡Enhorabuena! ¿Está amueblado?"],
  ["Mia", "No, so we need to buy some furniture. A sofa, a table and a few chairs.", "Não, então precisamos comprar móveis. Um sofá, uma mesa e algumas cadeiras.", "No, así que tenemos que comprar muebles. Un sofá, una mesa y unas cuantas sillas."],
  ["Sam", "Can I give you a piece of advice? Don't buy everything new.", "Posso te dar um conselho? Não compra tudo novo.", "¿Te puedo dar un consejo? No lo compres todo nuevo."],
  ["Mia", "Good idea. Do you know where I can find information about second-hand shops?", "Boa ideia. Você sabe onde eu posso achar informações sobre lojas de segunda mão?", "Buena idea. ¿Sabes dónde puedo encontrar información sobre tiendas de segunda mano?"],
  ["Sam", "There's a website with lots of useful information. I'll send you the link.", "Tem um site com muita informação útil. Vou te mandar o link.", "Hay una web con mucha información útil. Te mando el enlace."],
  ["Mia", "Thanks. Your advice is always so helpful.", "Valeu. Os seus conselhos sempre ajudam muito.", "Gracias. Tus consejos siempre me ayudan mucho."],
  ["Sam", "And I can help you move. I've got a van and plenty of equipment.", "E posso te ajudar na mudança. Tenho uma van e bastante equipamento.", "Y te puedo ayudar con la mudanza. Tengo una furgoneta y mucho equipo."],
 ],
 cena2=[
  ["Staff", "How much luggage do you have?", "Quanta bagagem o senhor tem?", "¿Cuánto equipaje lleva?"],
  ["Sam", "Two suitcases and a backpack.", "Duas malas e uma mochila.", "Dos maletas y una mochila."],
  ["Staff", "I'm afraid this suitcase is too heavy. It's 26 kilos.", "Infelizmente esta mala está pesada demais. Tem 26 quilos.", "Me temo que esta maleta pesa demasiado. Son 26 kilos."],
  ["Sam", "Oh no. That's bad news. Can I move some clothes into the other one?", "Ah, não. Que má notícia. Posso passar algumas roupas para a outra?", "Ay, no. Qué mala noticia. ¿Puedo pasar algo de ropa a la otra?"],
 ],
 voc=[
  ["news", "notícia(s)", "noticia(s)", "new information about events"],
  ["furnished", "mobiliado", "amueblado", "with furniture"],
  ["furniture", "móveis", "muebles", "sofas, tables, beds, etc."],
  ["a piece of advice", "um conselho", "un consejo", "one suggestion"],
  ["information", "informação, informações", "información", "facts about something"],
  ["second-hand", "de segunda mão", "de segunda mano", "used before"],
  ["useful", "útil", "útil", "helpful"],
  ["link", "link", "enlace", "a connection to a web page"],
  ["helpful", "útil, prestativo", "útil", "giving help"],
  ["van", "van, furgão", "furgoneta", "a vehicle for carrying goods"],
  ["equipment", "equipamento", "equipo", "tools and things you need"],
  ["luggage", "bagagem", "equipaje", "bags and suitcases for travelling"],
  ["suitcase", "mala", "maleta", "a large bag for clothes"],
  ["backpack", "mochila", "mochila", "a bag you carry on your back"],
  ["heavy", "pesado", "pesado", "weighing a lot"],
  ["clothes", "roupas", "ropa", "things you wear"],
 ],
 gram=dict(
  pt="<b>Incontáveis em inglês (mas contáveis em português!)</b><br>• <i><b>news</b> · <b>advice</b> · <b>information</b> · <b>furniture</b> · <b>luggage</b> / <b>baggage</b> · <b>equipment</b> · <b>homework</b> · <b>research</b> · <b>accommodation</b> · <b>bread</b> · <b>toast</b> · <b>money</b></i>" + HR +
     "<b>Regras</b><br>• Sem <i>a/an</i> e sem plural: ✘ <i>an advice · informations · furnitures · luggages</i><br>• Verbo no <b>singular</b>: <i>The news <b>is</b> good. · Your advice <b>is</b> helpful. · This information <b>is</b> useful.</i> (✘ <i>The news are</i>)" + HR +
     "<b>Como contar</b><br>• <i>a piece of advice / information / news / furniture / luggage / equipment</i><br>• <i>an item of news · a bit of advice</i> (informal)<br>• <i>some / any / much / a lot of / plenty of + incontável</i>: <i><b>some</b> furniture · <b>lots of</b> information · <b>How much</b> luggage?</i>" + HR +
     "<b>Atenção</b><br>• <i>news</i> termina em -s mas é singular: <i>That's bad news.</i> (✘ <i>a bad news</i>)<br>• <i>clothes</i> é sempre plural: <i>My clothes <b>are</b> dirty.</i><br>• Verbo: <i>advise</i> (aconselhar) × substantivo: <i>advice</i>",
  es="<b>Incontables en inglés (¡pero contables en español!)</b><br>• <i><b>news</b> · <b>advice</b> · <b>information</b> · <b>furniture</b> · <b>luggage</b> / <b>baggage</b> · <b>equipment</b> · <b>homework</b> · <b>research</b> · <b>accommodation</b> · <b>bread</b> · <b>toast</b> · <b>money</b></i>" + HR +
     "<b>Reglas</b><br>• Sin <i>a/an</i> y sin plural: ✘ <i>an advice · informations · furnitures · luggages</i><br>• Verbo en <b>singular</b>: <i>The news <b>is</b> good. · Your advice <b>is</b> helpful. · This information <b>is</b> useful.</i> (✘ <i>The news are</i>)" + HR +
     "<b>Cómo contarlos</b><br>• <i>a piece of advice / information / news / furniture / luggage / equipment</i><br>• <i>an item of news · a bit of advice</i> (informal)<br>• <i>some / any / much / a lot of / plenty of + incontable</i>: <i><b>some</b> furniture · <b>lots of</b> information · <b>How much</b> luggage?</i>" + HR +
     "<b>Ojo</b><br>• <i>news</i> acaba en -s pero es singular: <i>That's bad news.</i> (✘ <i>a bad news</i>)<br>• <i>clothes</i> es siempre plural: <i>My clothes <b>are</b> dirty.</i><br>• Verbo: <i>advise</i> (aconsejar) × sustantivo: <i>advice</i>",
  en="<b>Uncountable</b>: <i>news, advice, information, furniture, luggage, equipment, homework, research, accommodation, bread, toast, money</i>" + HR +
     "No a/an, no plural, singular verb: <i>The news is good.</i>" + HR +
     "<i>a piece of advice / information / furniture · some / much / plenty of · How much luggage?</i>" + HR +
     "✘ <i>a bad news</i> · <i>clothes</i> is plural · <i>advise</i> (verb) × <i>advice</i> (noun)",
 ),
 leitura=dict(
  tit="Too much information?",
  texto="We live in an age of information. Every day, the average person receives more than 100 emails and messages, reads dozens of news headlines and scrolls through hundreds of posts on social media. According to some estimates, we consume more information in a single day than a person in the fifteenth century did in a whole lifetime.\nThis has obvious advantages. If you need advice on almost anything — from fixing a bike to cooking a curry — you can find it in seconds. But psychologists warn that too much information can be bad for us. \"The brain can only process a certain amount,\" explains Professor Daniel Levitin. \"When it receives too much, we find it harder to concentrate and make decisions.\"\nThe news is a particular problem. Studies show that people who check the news many times a day are more anxious than those who check it once. \"Most news is negative,\" says Levitin. \"And it's designed to keep us watching.\"\nSo what can we do? Experts give some simple advice. Turn off notifications on your phone. Choose one or two reliable sources of news instead of ten. And don't read the news just before bed. \"You don't need every piece of information in the world,\" says Levitin. \"You just need the information that's useful to you.\"",
  perguntas=[
   ["How many emails and messages does the average person receive a day?", "more than 100", ["more than 100", "about 10", "about 1,000"]],
   ["What is an advantage of having so much information?", "You can find advice on almost anything quickly.", ["You can find advice on almost anything quickly.", "You sleep better.", "You concentrate better."]],
   ["What happens when the brain receives too much information?", "It's harder to concentrate and make decisions.", ["It's harder to concentrate and make decisions.", "We become more intelligent.", "Nothing changes."]],
   ["Who is more anxious, according to studies?", "people who check the news many times a day", ["people who check the news many times a day", "people who check it once", "people who never read it"]],
   ["Which piece of advice is NOT given?", "read the news before bed", ["read the news before bed", "turn off notifications", "choose reliable sources"]],
  ],
  glossario=[["headline", "manchete", "titular", "the title of a news story"], ["scroll", "rolar (a tela)", "desplazarse", "move up or down on a screen"], ["estimate", "estimativa", "estimación", "a careful guess about a number"], ["process", "processar", "procesar", "deal with information"], ["reliable", "confiável", "fiable", "that you can trust"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um e-mail para um amigo que vai se mudar ou viajar (cerca de 100 palavras), dando conselhos práticos. Use pelo menos cinco incontáveis da lição (advice, information, luggage, furniture, news, equipment…) corretamente, com some, much, a piece of ou a lot of.",
   es="Escribe un correo a un amigo que se va a mudar o a viajar (unas 100 palabras), dándole consejos prácticos. Usa al menos cinco incontables de la lección (advice, information, luggage, furniture, news, equipment…) correctamente, con some, much, a piece of o a lot of.",
   en="Write an email to a friend who is moving or travelling (about 100 words), giving practical advice. Use at least five uncountable nouns from the lesson (advice, information, luggage, furniture, news, equipment…) correctly, with some, much, a piece of or a lot of."),
  min=90, usar=["advice", "information", "luggage", "news"],
  modelo="Hi Lucas,\nWhat great news about your exchange year in Dublin! Here's some advice from someone who did the same thing two years ago. First, don't take too much luggage — one big suitcase is enough, and you can buy things there. Your accommodation is furnished, so you won't need any furniture, but take some kitchen equipment if you like cooking. The university website has a lot of useful information about banks and phone contracts. And here's one last piece of advice: don't spend all your money in the first month!\nGood luck!\nMarina",
  dicas=dict(pt="What great news about…! · Here's some advice from… · First, don't take too much luggage — … · Your accommodation is furnished, so you won't need any furniture, but… · The… website has a lot of useful information about… · And here's one last piece of advice: …", es="What great news about…! · Here's some advice from… · First, don't take too much luggage — … · Your accommodation is furnished, so you won't need any furniture, but… · The… website has a lot of useful information about… · And here's one last piece of advice: …", en="What great news about…! · Here's some advice from… · First, don't take too much luggage — … · Your accommodation is furnished, so you won't need any furniture, but… · The… website has a lot of useful information about… · And here's one last piece of advice: …"),
 ),
 ex=[
  ["I've got some great ___!", "news", ["news", "a news", "new"]],
  ["Is it ___?", "furnished", ["furnished", "furniture", "furnish"]],
  ["We need to buy some ___.", "furniture", ["furniture", "furnitures", "a furniture"]],
  ["Can I give you a piece of ___?", "advice", ["advice", "advise", "advices"]],
  ["Where can I find ___ about second-hand shops?", "information", ["information", "informations", "an information"]],
  ["There's a website with lots of ___ information.", "useful", ["useful", "use", "usefully"]],
  ["Your advice ___ always so helpful.", "is", ["is", "are", "be"]],
  ["I've got a van and plenty of ___.", "equipment", ["equipment", "equipments", "an equipment"]],
  ["How ___ luggage do you have?", "much", ["much", "many", "lot"]],
  ["Two ___ and a backpack.", "suitcases", ["suitcase", "suitcases", "luggages"]],
  ["This suitcase is too ___.", "heavy", ["heavy", "heavily", "weight"]],
  ["That's ___ news.", "bad", ["bad", "a bad", "the bads"]],
 ],
 ex2=[
  ["The news ___ very good today.", "isn't", ["isn't", "aren't", "don't"]],
  ["I need some ___ about trains to Paris.", "information", ["information", "informations", "an information"]],
  ["My teacher gave me some good ___.", "advice", ["advice", "advices", "advise"]],
  ["How much ___ have you got tonight?", "homework", ["homework", "homeworks", "a homework"]],
  ["They bought a lot of new ___ for the living room.", "furniture", ["furniture", "furnitures", "furnishes"]],
  ["My clothes ___ in the washing machine.", "are", ["are", "is", "be"]],
  ["I'd like to ___ you to see a doctor.", "advise", ["advise", "advice", "advices"]],
  ["We don't have ___ money left.", "much", ["much", "many", "a few"]],
 ],
 falar=[
  ["I've got some great news! We've found a new flat!", "Tenho uma ótima notícia! Achamos um apartamento novo!", "¡Tengo una noticia buenísima! ¡Hemos encontrado piso nuevo!"],
  ["Congratulations! Is it furnished?", "Parabéns! É mobiliado?", "¡Enhorabuena! ¿Está amueblado?"],
  ["We need to buy some furniture.", "Precisamos comprar móveis.", "Tenemos que comprar muebles."],
  ["Can I give you a piece of advice? Don't buy everything new.", "Posso te dar um conselho? Não compra tudo novo.", "¿Te puedo dar un consejo? No lo compres todo nuevo."],
  ["Where can I find information about second-hand shops?", "Onde eu posso achar informações sobre lojas de segunda mão?", "¿Dónde puedo encontrar información sobre tiendas de segunda mano?"],
  ["There's a website with lots of useful information.", "Tem um site com muita informação útil.", "Hay una web con mucha información útil."],
  ["Your advice is always so helpful.", "Os seus conselhos sempre ajudam muito.", "Tus consejos siempre me ayudan mucho."],
  ["How much luggage do you have?", "Quanta bagagem o senhor tem?", "¿Cuánto equipaje lleva?"],
  ["I'm afraid this suitcase is too heavy.", "Infelizmente esta mala está pesada demais.", "Me temo que esta maleta pesa demasiado."],
  ["That's bad news. Can I move some clothes into the other one?", "Que má notícia. Posso passar algumas roupas para a outra?", "Qué mala noticia. ¿Puedo pasar algo de ropa a la otra?"],
 ],
 trans=[
  ["neg", "The news is good.", ["The news isn't good.", "The news is not good."]],
  ["perg", "You have a lot of luggage.", ["Do you have a lot of luggage?", "Have you got a lot of luggage?"]],
  ["sujeito", "I need some advice.", ["We need some advice."], "We"],
  ["corrigir", "The news are very good.", ["The news is very good."]],
  ["corrigir", "My dad gave me a very good advice.", ["My dad gave me some very good advice.", "My dad gave me a very good piece of advice."]],
  ["corrigir", "We need some informations.", ["We need some information."]],
  ["corrigir", "How many luggage do you have?", ["How much luggage do you have?"]],
  ["completar", "(uma ótima notícia) some great ___", ["news"]],
  ["completar", "(Precisamos comprar móveis) We need to buy some ___.", ["furniture"]],
  ["completar", "(Quanta bagagem…?) How ___ do you have?", ["much luggage"]],
 ],
))

L.append(dict(
 id=635, tit="There's little time, but a few ideas", pt="few × a few · little × a little · plenty of · hardly any", es="few × a few · little × a little · plenty of · hardly any", en="few vs a few · little vs a little · plenty of · hardly any",
 cenas=[dict(pt="O jantar de última hora", es="La cena de última hora", en="The last-minute dinner"), dict(pt="O restaurante vazio", es="El restaurante vacío", en="The empty restaurant")],
 dlg=[
  ["Ben", "Help! Six friends are coming for dinner, and there's hardly any food in the house.", "Socorro! Seis amigos vêm jantar, e quase não tem comida em casa.", "¡Socorro! Vienen seis amigos a cenar y casi no hay comida en casa."],
  ["Eve", "Don't panic. Let's see. There's a little rice and a few tomatoes.", "Calma. Vamos ver. Tem um pouco de arroz e alguns tomates.", "Que no cunda el pánico. A ver. Hay un poco de arroz y unos cuantos tomates."],
  ["Ben", "And plenty of eggs — I bought two dozen yesterday.", "E muitos ovos — comprei duas dúzias ontem.", "Y huevos de sobra: compré dos docenas ayer."],
  ["Eve", "Great. We can make a big Spanish omelette. Have we got any potatoes?", "Ótimo. A gente pode fazer uma tortilha grande. Tem batata?", "Genial. Podemos hacer una tortilla de patatas grande. ¿Tenemos patatas?"],
  ["Ben", "Very few. Maybe three.", "Pouquíssimas. Umas três, talvez.", "Muy pocas. Unas tres, quizá."],
  ["Eve", "That's not enough. I'll go to the shop. We've still got a little time.", "Não é suficiente. Vou à loja. Ainda temos um pouco de tempo.", "No es suficiente. Voy a la tienda. Todavía tenemos un poco de tiempo."],
  ["Ben", "What about dessert? There's little fruit left.", "E a sobremesa? Quase não sobrou fruta.", "¿Y el postre? Queda poca fruta."],
  ["Eve", "I'll buy a few things. Leave it to me!", "Vou comprar umas coisinhas. Deixa comigo!", "Compraré unas cuantas cosas. ¡Déjamelo a mí!"],
 ],
 cena2=[
  ["Ben", "This restaurant has great reviews, but there are very few customers.", "Este restaurante tem ótimas avaliações, mas tem pouquíssimos clientes.", "Este restaurante tiene muy buenas reseñas, pero hay muy pocos clientes."],
  ["Eve", "It's Monday. Few people eat out on Mondays.", "É segunda-feira. Pouca gente come fora às segundas.", "Es lunes. Poca gente cena fuera los lunes."],
  ["Ben", "Good — we'll have plenty of space.", "Bom — vamos ter bastante espaço.", "Bien, así tendremos sitio de sobra."],
  ["Eve", "And a little peace and quiet for once!", "E um pouco de paz e sossego, para variar!", "¡Y un poco de paz y tranquilidad, para variar!"],
 ],
 voc=[
  ["hardly any", "quase nenhum", "casi nada / ningún", "almost no"],
  ["a little", "um pouco (positivo)", "un poco", "a small amount (enough)"],
  ["a few", "alguns (positivo)", "unos cuantos", "a small number (enough)"],
  ["plenty of", "bastante, de sobra", "de sobra, bastante", "more than enough"],
  ["a dozen", "uma dúzia", "una docena", "twelve"],
  ["Spanish omelette", "tortilha espanhola", "tortilla de patatas", "an omelette with potatoes"],
  ["very few", "pouquíssimos", "muy pocos", "almost none (countable)"],
  ["little (negative)", "pouco (quase nada)", "poco", "not much, not enough"],
  ["few (negative)", "poucos (quase nenhum)", "pocos", "not many, not enough"],
  ["dessert", "sobremesa", "postre", "sweet food after a meal"],
  ["left", "sobrando", "que queda", "remaining"],
  ["Leave it to me!", "Deixa comigo!", "¡Déjamelo a mí!", "I'll do it"],
  ["review", "avaliação", "reseña", "an opinion about a restaurant, film, etc."],
  ["customer", "cliente", "cliente", "a person who buys something"],
  ["eat out", "comer fora", "comer fuera", "eat at a restaurant"],
  ["peace and quiet", "paz e sossego", "paz y tranquilidad", "a calm situation"],
 ],
 gram=dict(
  pt="<b>a few × few</b> (contáveis)<br>• <b>a few</b> = alguns (é pouco, mas <b>dá</b>): <i>There are <b>a few</b> tomatoes.</i> 🙂<br>• <b>few</b> = poucos (quase nenhum, <b>não dá</b>): <i><b>Few</b> people eat out on Mondays.</i> 🙁 · <i>very few</i>" + HR +
     "<b>a little × little</b> (incontáveis)<br>• <b>a little</b> = um pouco (<b>dá</b>): <i>We've got <b>a little</b> time.</i> 🙂<br>• <b>little</b> = pouco (quase nada): <i>There's <b>little</b> fruit left.</i> 🙁" + HR +
     "<b>Outros quantificadores</b><br>• <b>plenty of</b> = mais que suficiente (contáveis e incontáveis): <i>plenty of eggs / space</i><br>• <b>hardly any</b> = quase nenhum: <i>There's <b>hardly any</b> food.</i> · <i>hardly anyone / anything</i><br>• Mais formais: <i>a large number of</i> (contáveis) · <i>a great deal of</i> (incontáveis)" + HR +
     "<b>Atenção</b><br>• ✘ <i>a few rice</i> → ✔ <i>a little rice</i> · ✘ <i>a little tomatoes</i> → ✔ <i>a few tomatoes</i><br>• ✘ <i>There's hardly no food</i> → ✔ <i>There's <b>hardly any</b> food</i> (sem dupla negação)<br>• Na fala, <i>few / little</i> sozinhos são formais; prefira <i>not many / not much</i>.",
  es="<b>a few × few</b> (contables)<br>• <b>a few</b> = unos cuantos (es poco, pero <b>basta</b>): <i>There are <b>a few</b> tomatoes.</i> 🙂<br>• <b>few</b> = pocos (casi ninguno, <b>no basta</b>): <i><b>Few</b> people eat out on Mondays.</i> 🙁 · <i>very few</i>" + HR +
     "<b>a little × little</b> (incontables)<br>• <b>a little</b> = un poco (<b>basta</b>): <i>We've got <b>a little</b> time.</i> 🙂<br>• <b>little</b> = poco (casi nada): <i>There's <b>little</b> fruit left.</i> 🙁" + HR +
     "<b>Otros cuantificadores</b><br>• <b>plenty of</b> = de sobra (contables e incontables): <i>plenty of eggs / space</i><br>• <b>hardly any</b> = casi ningún / nada: <i>There's <b>hardly any</b> food.</i> · <i>hardly anyone / anything</i><br>• Más formales: <i>a large number of</i> (contables) · <i>a great deal of</i> (incontables)" + HR +
     "<b>Ojo</b><br>• ✘ <i>a few rice</i> → ✔ <i>a little rice</i> · ✘ <i>a little tomatoes</i> → ✔ <i>a few tomatoes</i><br>• ✘ <i>There's hardly no food</i> → ✔ <i>There's <b>hardly any</b> food</i> (sin doble negación)<br>• Al hablar, <i>few / little</i> solos son formales; mejor <i>not many / not much</i>.",
  en="<b>a few</b> (some, enough) × <b>few</b> (not many) — countable" + HR +
     "<b>a little</b> (some, enough) × <b>little</b> (not much) — uncountable" + HR +
     "<i>plenty of · hardly any · a large number of · a great deal of</i>" + HR +
     "✘ <i>a few rice</i> · ✘ <i>a little tomatoes</i> · ✘ <i>hardly no</i>",
 ),
 leitura=dict(
  tit="The village with plenty of food and hardly any waste",
  texto="In most European countries, a huge amount of food is thrown away. The average household in the UK wastes about 70 kilos of food a year — enough to fill hundreds of bins. But in the small Italian village of Montefiore, the situation is very different. Few households throw away more than a few kilos a year.\nHow do they do it? The answer is a mixture of old traditions and new ideas. Most families still shop a little every day instead of doing one big shop a week, so they buy only what they need. \"My grandmother taught me to waste nothing,\" says Lucia, 46. \"Stale bread becomes soup or breadcrumbs. A little leftover pasta becomes a frittata.\"\nThe village also has a community fridge in the main square. Anyone who has more than they need can leave food there, and anyone can take it. Few people expected it to work when it opened in 2018, but now dozens of people use it every day. Local restaurants leave plenty of fresh bread and vegetables there at closing time.\nThere's little doubt that the system helps the environment. Food waste is responsible for about 8 per cent of the world's greenhouse gas emissions. But the villagers say it also brings people together. \"I've made a few new friends at the fridge,\" says retired teacher Marco. \"It's not just about food. It's about sharing.\"",
  perguntas=[
   ["How much food does the average UK household waste a year?", "about 70 kilos", ["about 70 kilos", "a few kilos", "700 kilos"]],
   ["How do most families in Montefiore shop?", "a little every day", ["a little every day", "once a month", "online"]],
   ["What does Lucia do with stale bread?", "makes soup or breadcrumbs", ["makes soup or breadcrumbs", "throws it away", "gives it to birds"]],
   ["What is in the main square?", "a community fridge", ["a community fridge", "a big supermarket", "a restaurant"]],
   ["What percentage of greenhouse gas emissions does food waste cause?", "about 8 per cent", ["about 8 per cent", "about 80 per cent", "about 1 per cent"]],
  ],
  glossario=[["household", "domicílio, família", "hogar", "all the people living in a home"], ["bin", "lixeira", "cubo de basura", "a container for rubbish"], ["stale", "velho, dormido (pão)", "duro, del día anterior (pan)", "no longer fresh"], ["leftover", "sobra", "sobra", "food not eaten at a meal"], ["emissions", "emissões", "emisiones", "gases sent into the air"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Descreva o que tem (e o que não tem) na sua cozinha agora e o que você poderia cozinhar (cerca de 100 palavras). Use a few, few, a little, little, plenty of e hardly any corretamente.",
   es="Describe lo que hay (y lo que no hay) en tu cocina ahora y qué podrías cocinar (unas 100 palabras). Usa a few, few, a little, little, plenty of y hardly any correctamente.",
   en="Describe what there is (and isn't) in your kitchen right now and what you could cook (about 100 words). Use a few, few, a little, little, plenty of and hardly any correctly."),
  min=90, usar=["a few", "a little", "plenty of", "hardly any"],
  modelo="It's Thursday evening, and there's hardly any food in my kitchen. I usually go shopping on Saturdays, so by the end of the week the fridge is almost empty. Let me see. There are a few eggs, a little cheese and some old bread. There's plenty of rice, because I always buy big bags, but there are very few vegetables — just one onion and a carrot. There's little milk left, so I can't make pancakes. I think I'll make fried rice with eggs and onion. It's not a gourmet dinner, but it's quick, cheap and I won't waste anything!",
  dicas=dict(pt="It's… and there's hardly any food in… · I usually go shopping on…, so… · Let me see. There are a few…, a little… and… · There's plenty of…, because…, but there are very few… · There's little… left, so I can't… · I think I'll make… · It's not…, but…", es="It's… and there's hardly any food in… · I usually go shopping on…, so… · Let me see. There are a few…, a little… and… · There's plenty of…, because…, but there are very few… · There's little… left, so I can't… · I think I'll make… · It's not…, but…", en="It's… and there's hardly any food in… · I usually go shopping on…, so… · Let me see. There are a few…, a little… and… · There's plenty of…, because…, but there are very few… · There's little… left, so I can't… · I think I'll make… · It's not…, but…"),
 ),
 ex=[
  ["There's hardly ___ food in the house.", "any", ["any", "no", "some"]],
  ["There's ___ rice.", "a little", ["a little", "a few", "many"]],
  ["… and ___ tomatoes.", "a few", ["a few", "a little", "much"]],
  ["And ___ of eggs — I bought two dozen yesterday.", "plenty", ["plenty", "much", "many"]],
  ["Have we got ___ potatoes?", "any", ["any", "a few of", "much"]],
  ["Very ___. Maybe three.", "few", ["few", "little", "a few"]],
  ["We've still got a ___ time.", "little", ["little", "few", "lot"]],
  ["There's ___ fruit left.", "little", ["little", "few", "a few"]],
  ["I'll buy a ___ things.", "few", ["few", "little", "lot"]],
  ["There are very ___ customers.", "few", ["few", "little", "a little"]],
  ["We'll have plenty ___ space.", "of", ["of", "with", "for"]],
  ["And a little peace and ___ for once!", "quiet", ["quiet", "quite", "quit"]],
 ],
 ex2=[
  ["I speak ___ Spanish — enough to order food.", "a little", ["a little", "a few", "few"]],
  ["Only a ___ students passed the exam. Most failed.", "few", ["few", "little", "lot"]],
  ["Don't worry, we have plenty ___ time.", "of", ["of", "for", "with"]],
  ["There was hardly ___ at the party.", "anyone", ["anyone", "no one", "someone"]],
  ["Can I have a ___ more sugar in my coffee?", "little", ["little", "few", "lot"]],
  ["He has ___ friends, so he often feels lonely.", "few", ["few", "a few", "little"]],
  ["She put a ___ drops of lemon on the fish.", "few", ["few", "little", "lot of"]],
  ["We had ___ rain this summer. The garden is very dry.", "little", ["little", "few", "a few"]],
 ],
 falar=[
  ["Six friends are coming for dinner, and there's hardly any food in the house.", "Seis amigos vêm jantar, e quase não tem comida em casa.", "Vienen seis amigos a cenar y casi no hay comida en casa."],
  ["There's a little rice and a few tomatoes.", "Tem um pouco de arroz e alguns tomates.", "Hay un poco de arroz y unos cuantos tomates."],
  ["And plenty of eggs — I bought two dozen yesterday.", "E muitos ovos — comprei duas dúzias ontem.", "Y huevos de sobra: compré dos docenas ayer."],
  ["Have we got any potatoes? — Very few.", "Tem batata? — Pouquíssimas.", "¿Tenemos patatas? — Muy pocas."],
  ["We've still got a little time.", "Ainda temos um pouco de tempo.", "Todavía tenemos un poco de tiempo."],
  ["There's little fruit left.", "Quase não sobrou fruta.", "Queda poca fruta."],
  ["I'll buy a few things. Leave it to me!", "Vou comprar umas coisinhas. Deixa comigo!", "Compraré unas cuantas cosas. ¡Déjamelo a mí!"],
  ["This restaurant has great reviews, but there are very few customers.", "Este restaurante tem ótimas avaliações, mas tem pouquíssimos clientes.", "Este restaurante tiene muy buenas reseñas, pero hay muy pocos clientes."],
  ["Few people eat out on Mondays.", "Pouca gente come fora às segundas.", "Poca gente cena fuera los lunes."],
  ["And a little peace and quiet for once!", "E um pouco de paz e sossego, para variar!", "¡Y un poco de paz y tranquilidad, para variar!"],
 ],
 trans=[
  ["neg", "There's a little rice.", ["There isn't any rice.", "There's no rice.", "There is no rice."]],
  ["perg", "We've got a few potatoes.", ["Have we got any potatoes?", "Do we have any potatoes?"]],
  ["sujeito", "I've got plenty of eggs.", ["She's got plenty of eggs.", "She has plenty of eggs."], "She"],
  ["corrigir", "There's a few rice.", ["There's a little rice."]],
  ["corrigir", "There are a little tomatoes.", ["There are a few tomatoes."]],
  ["corrigir", "There's hardly no food.", ["There's hardly any food."]],
  ["corrigir", "We have plenty time.", ["We have plenty of time."]],
  ["completar", "(Quase não tem comida) There's ___ food.", ["hardly any"]],
  ["completar", "(Ainda temos um pouco de tempo) We've still got ___ time.", ["a little"]],
  ["completar", "(Pouca gente come fora às segundas) ___ people eat out on Mondays.", ["Few", "Very few", "Not many"]],
 ],
))

ES = {
 "Eu adoro queijo — em geral": "Me encanta el queso, en general",
 "…o queijo deste sanduíche": "…el queso de este sándwich",
 "As maçãs do meu quintal…": "Las manzanas de mi jardín…",
 "Ela está internada": "Está en el hospital",
 "Vamos para os Estados Unidos": "Vamos a Estados Unidos",
 "Vou para casa": "Me voy a casa",
 "um pão de forma": "una barra de pan",
 "uma fatia de bolo": "un trozo de tarta",
 "um conselho": "un consejo",
 "uma ótima notícia": "una noticia buenísima",
 "Precisamos comprar móveis": "Tenemos que comprar muebles",
 "Quanta bagagem…?": "¿Cuánto equipaje…?",
 "Quase não tem comida": "Casi no hay comida",
 "Ainda temos um pouco de tempo": "Todavía tenemos un poco de tiempo",
 "Pouca gente come fora às segundas": "Poca gente cena fuera los lunes",
}

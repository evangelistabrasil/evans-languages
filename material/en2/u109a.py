# Evans Languages — inglês v2 · B2 · Unidade 109 "Arquitetura e design" · lições 1081–1085
L = []
HR = '<hr class="gram-sep">'

L.append(dict(
 id=1081, tit="The city centre needs more bike lanes and fewer car parks", pt="Substantivos compostos: substantivo + substantivo (city centre, car park, bike lane, coffee cup), o primeiro substantivo funciona como adjetivo e fica no singular (a shoe shop, a ten-storey building); compostos × possessivo × of (a coffee cup / a cup of coffee / the architect's plan); plural (car parks, passers-by)", es="Sustantivos compuestos: sustantivo + sustantivo (city centre, car park, bike lane, coffee cup), el primer sustantivo funciona como adjetivo y va en singular (a shoe shop, a ten-storey building); compuesto × posesivo × of (a coffee cup / a cup of coffee / the architect's plan); plural (car parks, passers-by)", en="Compound nouns: noun + noun (city centre, car park, bike lane, coffee cup), the first noun acts like an adjective and stays singular (a shoe shop, a ten-storey building); compound vs possessive vs of (a coffee cup / a cup of coffee / the architect's plan); plurals (car parks, passers-by)",
 cenas=[dict(pt="O plano da cidade", es="El plan de la ciudad", en="The city plan"), dict(pt="Na cafeteria", es="En la cafetería", en="At the café")],
 dlg=[
  ["Architect", "Our proposal for the city centre focuses on people, not cars.", "A nossa proposta para o centro da cidade foca nas pessoas, não nos carros.", "Nuestra propuesta para el centro de la ciudad se centra en las personas, no en los coches."],
  ["Councillor", "What exactly would change?", "O que exatamente mudaria?", "¿Qué cambiaría exactamente?"],
  ["Architect", "We'd turn two of the car parks into green spaces and add new bike lanes along the river.", "Transformaríamos dois dos estacionamentos em áreas verdes e acrescentaríamos novas ciclovias ao longo do rio.", "Convertiríamos dos de los aparcamientos en zonas verdes y añadiríamos nuevos carriles bici junto al río."],
  ["Councillor", "Shop owners will worry about parking spaces.", "Os donos das lojas vão se preocupar com as vagas de estacionamento.", "A los dueños de las tiendas les preocuparán las plazas de aparcamiento."],
  ["Architect", "We've thought of that. There'd be a new multi-storey car park next to the train station, with a free shuttle bus.", "Pensamos nisso. Haveria um novo estacionamento de vários andares ao lado da estação de trem, com um ônibus gratuito de traslado.", "Lo hemos pensado. Habría un nuevo aparcamiento de varias plantas junto a la estación de tren, con un autobús lanzadera gratuito."],
  ["Councillor", "And the old shoe factory?", "E a antiga fábrica de sapatos?", "¿Y la antigua fábrica de zapatos?"],
  ["Architect", "It would become a community centre with a library, a concert hall and some low-cost studios for artists.", "Viraria um centro comunitário com uma biblioteca, uma sala de concertos e alguns estúdios baratos para artistas.", "Se convertiría en un centro cívico con biblioteca, sala de conciertos y algunos estudios económicos para artistas."],
  ["Councillor", "It sounds ambitious. I'd like to see the architect's drawings before the council meeting.", "Parece ambicioso. Eu gostaria de ver os desenhos do arquiteto antes da reunião da câmara.", "Suena ambicioso. Me gustaría ver los planos del arquitecto antes del pleno."],
 ],
 cena2=[
  ["Waiter", "Would you like your coffee in a takeaway cup or a china cup?", "Você quer o seu café num copo para viagem ou numa xícara de porcelana?", "¿Quiere el café en vaso para llevar o en taza de porcelana?"],
  ["Architect", "A china cup, please. And could I have a glass of water too?", "Numa xícara, por favor. E poderia me trazer um copo de água também?", "En taza, por favor. ¿Y me trae también un vaso de agua?"],
  ["Waiter", "Of course. Are you working on the new city plan?", "Claro. Você está trabalhando no novo plano da cidade?", "Claro. ¿Está trabajando en el nuevo plan de la ciudad?"],
  ["Architect", "Yes. Lots of passers-by have stopped to look at the model in the town hall window!", "Sim. Muitos transeuntes pararam para olhar a maquete na vitrine da prefeitura!", "¡Sí! Muchos transeúntes se han parado a mirar la maqueta en el escaparate del ayuntamiento."],
 ],
 voc=[
  ["city centre", "centro da cidade", "centro de la ciudad", "the main central area of a city"],
  ["car park", "estacionamento", "aparcamiento", "a place to leave cars"],
  ["green space", "área verde", "zona verde", "an area with grass and trees"],
  ["bike lane", "ciclovia", "carril bici", "part of a road for bicycles"],
  ["parking space", "vaga de estacionamento", "plaza de aparcamiento", "a place for one car"],
  ["multi-storey", "de vários andares", "de varias plantas", "with several floors"],
  ["shuttle bus", "ônibus de traslado", "autobús lanzadera", "a bus going back and forth between two places"],
  ["shoe factory", "fábrica de sapatos", "fábrica de zapatos", "a place where shoes are made"],
  ["community centre", "centro comunitário", "centro cívico", "a building for local activities"],
  ["concert hall", "sala de concertos", "sala de conciertos", "a building for music performances"],
  ["low-cost", "barato, de baixo custo", "económico, de bajo coste", "cheap"],
  ["drawing", "desenho, planta", "plano, dibujo", "a picture made with lines"],
  ["takeaway cup", "copo para viagem", "vaso para llevar", "a disposable cup"],
  ["china cup", "xícara de porcelana", "taza de porcelana", "a cup made of fine ceramic"],
  ["passer-by", "transeunte", "transeúnte", "a person walking past"],
  ["model (architecture)", "maquete", "maqueta", "a small version of a building"],
 ],
 gram=dict(
  pt="<b>Substantivo + substantivo</b><br>• O primeiro funciona como adjetivo: <i>city centre · car park · bike lane · shoe factory · concert hall</i><br>• O primeiro fica no <b>singular</b>: <i>a <b>shoe</b> shop</i> (✘ <i>shoes shop</i>) · <i>a ten-<b>storey</b> building</i> · <i>a two-<b>week</b> holiday</i>" + HR +
     "<b>Composto × of × possessivo</b><br>• Tipo / função: <i>a coffee cup</i> (xícara para café) · <i>a wine glass</i><br>• Conteúdo: <i>a cup <b>of</b> coffee</i> · <i>a glass <b>of</b> water</i><br>• Posse (pessoas): <i>the architect<b>'s</b> drawings</i> · Partes de coisas: <i>the top <b>of</b> the building</i>" + HR +
     "<b>Plural</b><br>• Geralmente no último: <i>car park<b>s</b> · bike lane<b>s</b> · bus stop<b>s</b></i><br>• Exceções: <i>passer<b>s</b>-by · mother<b>s</b>-in-law</i>" + HR +
     "<b>Escrita</b><br>• Separado: <i>car park, bus stop</i> · Hífen: <i>multi-storey, low-cost</i> · Junto: <i>skyscraper, bookshop, bedroom</i>",
  es="<b>Sustantivo + sustantivo</b><br>• El primero funciona como adjetivo: <i>city centre · car park · bike lane · shoe factory · concert hall</i><br>• El primero va en <b>singular</b>: <i>a <b>shoe</b> shop</i> (✘ <i>shoes shop</i>) · <i>a ten-<b>storey</b> building</i> · <i>a two-<b>week</b> holiday</i>" + HR +
     "<b>Compuesto × of × posesivo</b><br>• Tipo / función: <i>a coffee cup</i> (taza de café, para café) · <i>a wine glass</i><br>• Contenido: <i>a cup <b>of</b> coffee</i> · <i>a glass <b>of</b> water</i><br>• Posesión (personas): <i>the architect<b>'s</b> drawings</i> · Partes de cosas: <i>the top <b>of</b> the building</i>" + HR +
     "<b>Plural</b><br>• Normalmente en el último: <i>car park<b>s</b> · bike lane<b>s</b> · bus stop<b>s</b></i><br>• Excepciones: <i>passer<b>s</b>-by · mother<b>s</b>-in-law</i>" + HR +
     "<b>Escritura</b><br>• Separado: <i>car park, bus stop</i> · Con guion: <i>multi-storey, low-cost</i> · Junto: <i>skyscraper, bookshop, bedroom</i>",
  en="<i>city centre · car park · bike lane</i> — first noun singular: <i>a shoe shop · a ten-storey building</i>" + HR +
     "<i>a coffee cup</i> (type) vs <i>a cup of coffee</i> (content) vs <i>the architect's drawings</i>" + HR +
     "Plural on the last word · <i>passers-by</i>" + HR +
     "<i>car park · multi-storey · skyscraper</i>",
 ),
 leitura=dict(
  tit="Pontevedra: a city designed for walking",
  texto="In 1999, Pontevedra, a small city in Galicia in north-west Spain, made a radical decision. The newly elected mayor, Miguel Anxo Fernández Lores, began to remove cars from the historic city centre. At the time, the old town was full of traffic, the streets were noisy and polluted, and many shops were closing as residents moved to the suburbs.\nThe changes were introduced step by step. Most through traffic was banned from the centre, and on-street parking spaces were largely removed. Pavements were widened and kerbs were eliminated, so that streets became flat, shared surfaces where pedestrians had priority. Underground and edge-of-town car parks were built, and the speed limit on many surrounding streets was reduced to 30 km/h. Delivery vans and residents' vehicles were still allowed at certain times and at very low speeds.\nAt first, many shop owners and drivers protested. They feared that customers would stop coming. But over the following years, the city centre gradually came back to life. Families with children returned, local businesses reopened and the population of the urban area grew, in contrast with many other Galician towns. The city became famous for its pedestrian-friendly streets, and traffic accidents fell sharply, with the city going years without a single traffic death in the centre.\nPontevedra's model has received numerous international awards, including recognition from the United Nations, and urban planners from all over the world have visited to study it. Of course, the city's small size — around 80,000 inhabitants — made the transformation easier than it would be in a large capital. Critics also point out that some areas outside the centre still struggle with traffic.\nNevertheless, Pontevedra has become a powerful example of what happens when a city decides to design its streets for people rather than for cars.",
  perguntas=[
   ["What did Pontevedra start doing in 1999?", "removing cars from the historic centre", ["removing cars from the historic centre", "building a motorway", "closing all shops"]],
   ["What happened to pavements?", "They were widened and kerbs were eliminated.", ["They were widened and kerbs were eliminated.", "They were removed.", "They were painted red."]],
   ["How did shop owners react at first?", "Many protested.", ["Many protested.", "They were delighted.", "They moved to Madrid."]],
   ["What happened to traffic accidents?", "They fell sharply.", ["They fell sharply.", "They increased.", "They stayed the same."]],
   ["What made the transformation easier?", "the city's small size", ["the city's small size", "its huge budget", "its flat landscape"]],
  ],
  glossario=[["radical", "radical", "radical", "very different from what is usual"], ["suburbs", "subúrbios, arredores", "afueras", "residential areas outside a city centre"], ["pavement", "calçada", "acera", "a path beside a road for walking"], ["kerb", "meio-fio", "bordillo", "the edge of a pavement"], ["urban planner", "urbanista", "urbanista", "a person who designs cities"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva uma proposta curta (cerca de 120 palavras) para melhorar uma rua, praça ou bairro da sua cidade. Use pelo menos dez substantivos compostos (car park, bike lane, bus stop, city centre…), incluindo um com número (a ten-minute walk) e um contraste composto × of.",
   es="Escribe una breve propuesta (unas 120 palabras) para mejorar una calle, plaza o barrio de tu ciudad. Usa al menos diez sustantivos compuestos (car park, bike lane, bus stop, city centre…), incluido uno con número (a ten-minute walk) y un contraste compuesto × of.",
   en="Write a short proposal (about 120 words) to improve a street, square or neighbourhood in your town. Use at least ten compound nouns (car park, bike lane, bus stop, city centre…), including one with a number (a ten-minute walk) and one compound vs of contrast."),
  min=110, usar=["city centre", "car park", "bike lanes", "bus stop", "flower beds", "ten-minute walk", "street lights", "water fountain", "glass of water", "town hall"],
  modelo="My proposal is to transform Plaza del Castillo in Pamplona's city centre.\nFirst, the underground car park should be made cheaper for residents, so that fewer cars park in the surrounding streets. We could then use that space for new bike lanes connecting the square with the university, which is only a ten-minute walk away.\nSecond, the bus stop on the north side needs a proper shelter and an information screen. I'd also add flower beds, more benches and modern street lights.\nThird, there should be a public water fountain, because in summer it's hard to find a glass of water without going into a bar.\nFinally, the town hall could organise a weekend market for local producers.",
  dicas=dict(pt="My proposal is to transform… in…'s city centre · First, the… car park should be…, so that… · We could then use that space for new bike lanes connecting…, which is only a ten-minute walk away · Second, the bus stop on… needs… · I'd also add flower beds, … and… street lights · Third, there should be a public water fountain, because… a glass of water… · Finally, the town hall could…", es="My proposal is to transform… in…'s city centre · First, the… car park should be…, so that… · We could then use that space for new bike lanes connecting…, which is only a ten-minute walk away · Second, the bus stop on… needs… · I'd also add flower beds, … and… street lights · Third, there should be a public water fountain, because… a glass of water… · Finally, the town hall could…", en="My proposal is to transform… in…'s city centre · First, the… car park should be…, so that… · We could then use that space for new bike lanes connecting…, which is only a ten-minute walk away · Second, the bus stop on… needs… · I'd also add flower beds, … and… street lights · Third, there should be a public water fountain, because… a glass of water… · Finally, the town hall could…"),
 ),
 ex=[
  ["Our proposal for the city ___ focuses on people.", "centre", ["centre", "central", "centred"]],
  ["We'd turn two of the car ___ into green spaces.", "parks", ["parks", "park's", "parkings"]],
  ["…and add new bike ___ along the river.", "lanes", ["lanes", "lines", "loans"]],
  ["Shop owners will worry about parking ___.", "spaces", ["spaces", "places of", "spices"]],
  ["There'd be a new multi-___ car park.", "storey", ["storey", "storeys", "story's"]],
  ["…with a free ___ bus.", "shuttle", ["shuttle", "subtle", "shuffle"]],
  ["And the old ___ factory?", "shoe", ["shoe", "shoes", "shoe's"]],
  ["It would become a community ___.", "centre", ["centre", "central", "center of"]],
  ["…a concert ___ and some studios for artists.", "hall", ["hall", "hole", "hell"]],
  ["I'd like to see the ___ drawings.", "architect's", ["architect's", "architects", "architecture"]],
  ["Would you like your coffee in a ___ cup?", "takeaway", ["takeaway", "take-off", "takeover"]],
  ["Lots of ___ have stopped to look at the model.", "passers-by", ["passers-by", "passer-bys", "pass-byers"]],
 ],
 ex2=[
  ["Could I have a glass ___ water, please?", "of", ["of", "for", "with"]],
  ["We live in a twenty-___ building.", "storey", ["storey", "storeys", "stories"]],
  ["It's a ten-___ walk from here.", "minute", ["minute", "minutes", "minute's of"]],
  ["She works in a ___ shop.", "book", ["book", "books", "book's"]],
  ["The bus ___ is just around the corner.", "stop", ["stop", "stops", "station of"]],
  ["Put the wine in the wine ___, please.", "glasses", ["glasses", "glass of", "glassy"]],
  ["The two ___ met for the first time at the wedding. (plural of mother-in-law)", "mothers-in-law", ["mothers-in-law", "mother-in-laws", "mothers-in-laws"]],
  ["The ___ of the building is made of glass.", "top", ["top", "tops of", "topping"]],
 ],
 falar=[
  ["Our proposal for the city centre focuses on people, not cars.", "A nossa proposta para o centro da cidade foca nas pessoas, não nos carros.", "Nuestra propuesta para el centro de la ciudad se centra en las personas, no en los coches."],
  ["We'd turn two of the car parks into green spaces.", "Transformaríamos dois dos estacionamentos em áreas verdes.", "Convertiríamos dos de los aparcamientos en zonas verdes."],
  ["We'd add new bike lanes along the river.", "Acrescentaríamos novas ciclovias ao longo do rio.", "Añadiríamos nuevos carriles bici junto al río."],
  ["Shop owners will worry about parking spaces.", "Os donos das lojas vão se preocupar com as vagas de estacionamento.", "A los dueños de las tiendas les preocuparán las plazas de aparcamiento."],
  ["There'd be a new multi-storey car park next to the train station.", "Haveria um novo estacionamento de vários andares ao lado da estação de trem.", "Habría un nuevo aparcamiento de varias plantas junto a la estación de tren."],
  ["It would become a community centre with a library and a concert hall.", "Viraria um centro comunitário com uma biblioteca e uma sala de concertos.", "Se convertiría en un centro cívico con biblioteca y sala de conciertos."],
  ["I'd like to see the architect's drawings.", "Eu gostaria de ver os desenhos do arquiteto.", "Me gustaría ver los planos del arquitecto."],
  ["Would you like your coffee in a takeaway cup?", "Você quer o seu café num copo para viagem?", "¿Quiere el café en vaso para llevar?"],
  ["Could I have a glass of water too?", "Poderia me trazer um copo de água também?", "¿Me trae también un vaso de agua?"],
  ["Lots of passers-by have stopped to look at the model.", "Muitos transeuntes pararam para olhar a maquete.", "Muchos transeúntes se han parado a mirar la maqueta."],
 ],
 trans=[
  ["neg", "The proposal focuses on cars.", ["The proposal doesn't focus on cars.", "The proposal does not focus on cars."]],
  ["perg", "There'd be a new car park.", ["Would there be a new car park?"]],
  ["sujeito", "I'd like to see the architect's drawings.", ["The mayor would like to see the architect's drawings."], "The mayor"],
  ["corrigir", "She works in a shoes shop.", ["She works in a shoe shop."]],
  ["corrigir", "It's a ten-storeys building.", ["It's a ten-storey building."]],
  ["corrigir", "Could I have a water glass, please? (= with water in it)", ["Could I have a glass of water, please?"]],
  ["corrigir", "Many passer-bys stopped to look.", ["Many passers-by stopped to look."]],
  ["completar", "(…ônibus de traslado) …a shuttle ___", ["bus"]],
  ["completar", "(…a maquete) …the ___", ["model"]],
  ["completar", "(…ciclovias) …bike ___", ["lanes"]],
 ],
))

L.append(dict(
 id=1082, tit="A stunning tall modern glass office tower", pt="Ordem dos adjetivos antes do substantivo: opinião → tamanho → idade → forma → cor → origem → material → finalidade (substantivo usado como adjetivo); vírgulas e and; evitar mais de três adjetivos", es="Orden de los adjetivos antes del sustantivo: opinión → tamaño → edad → forma → color → origen → material → finalidad (sustantivo usado como adjetivo); comas y and; evitar más de tres adjetivos", en="Order of adjectives before a noun: opinion → size → age → shape → colour → origin → material → purpose (noun used as adjective); commas and and; avoiding more than three adjectives",
 cenas=[dict(pt="Visita a Bilbao", es="Visita a Bilbao", en="Visiting Bilbao"), dict(pt="A loja de móveis", es="La tienda de muebles", en="The furniture shop")],
 dlg=[
  ["Guide", "On your left you can see the Iberdrola Tower — a tall modern glass office building designed by César Pelli.", "À sua esquerda vocês podem ver a Torre Iberdrola — um prédio de escritórios alto, moderno, de vidro, projetado por César Pelli.", "A su izquierda pueden ver la Torre Iberdrola, un edificio de oficinas alto y moderno de cristal diseñado por César Pelli."],
  ["Tourist", "It's impressive. And what's that strange curved metal structure by the river?", "É impressionante. E o que é aquela estrutura de metal estranha e curva perto do rio?", "Impresiona. ¿Y qué es esa extraña estructura curva de metal junto a la ría?"],
  ["Guide", "That's the Guggenheim Museum — a stunning, enormous titanium building by the Canadian-American architect Frank Gehry.", "Esse é o Museu Guggenheim — um edifício de titânio deslumbrante e enorme, do arquiteto canadense-americano Frank Gehry.", "Es el Museo Guggenheim, un edificio de titanio impresionante y enorme del arquitecto canadiense-estadounidense Frank Gehry."],
  ["Tourist", "It looks like a giant silver fish!", "Parece um peixe prateado gigante!", "¡Parece un pez plateado gigante!"],
  ["Guide", "Many people say that. Notice also the old red-brick buildings next to it — they show the city's industrial past.", "Muita gente diz isso. Reparem também nos antigos prédios de tijolo vermelho ao lado — eles mostram o passado industrial da cidade.", "Mucha gente lo dice. Fíjense también en los antiguos edificios de ladrillo rojo de al lado: muestran el pasado industrial de la ciudad."],
  ["Tourist", "And that beautiful little stone bridge?", "E aquela linda ponte pequena de pedra?", "¿Y ese precioso puentecito de piedra?"],
  ["Guide", "That's one of the oldest bridges in Bilbao, from the fourteenth century — although it was rebuilt later.", "É uma das pontes mais antigas de Bilbao, do século XIV — embora tenha sido reconstruída depois.", "Es uno de los puentes más antiguos de Bilbao, del siglo XIV, aunque se reconstruyó más tarde."],
  ["Tourist", "I love the mix of old and new. What a fascinating city!", "Adoro a mistura de antigo e novo. Que cidade fascinante!", "Me encanta la mezcla de lo antiguo y lo nuevo. ¡Qué ciudad tan fascinante!"],
 ],
 cena2=[
  ["Customer", "I'm looking for a dining table for a small flat.", "Estou procurando uma mesa de jantar para um apartamento pequeno.", "Busco una mesa de comedor para un piso pequeño."],
  ["Assistant", "How about this lovely round Scandinavian oak table? It seats four.", "Que tal esta linda mesa redonda escandinava de carvalho? Cabem quatro pessoas.", "¿Qué le parece esta preciosa mesa redonda escandinava de roble? Es para cuatro."],
  ["Customer", "It's nice, but I'd prefer a cheap, light, folding table.", "É bonita, mas eu preferiria uma mesa barata, leve e dobrável.", "Es bonita, pero preferiría una mesa barata, ligera y plegable."],
  ["Assistant", "Then this small white plastic garden table might be perfect — it folds flat!", "Então esta pequena mesa branca de plástico para jardim pode ser perfeita — ela dobra totalmente!", "Entonces esta pequeña mesa blanca de plástico de jardín puede ser perfecta: ¡se pliega del todo!"],
 ],
 voc=[
  ["tower", "torre", "torre", "a tall narrow building"],
  ["office building", "prédio de escritórios", "edificio de oficinas", "a building with offices"],
  ["curved", "curvo", "curvo", "having a bent shape"],
  ["structure", "estrutura", "estructura", "something built"],
  ["stunning", "deslumbrante", "impresionante", "extremely beautiful or impressive"],
  ["titanium", "titânio", "titanio", "a strong light metal"],
  ["giant", "gigante", "gigante", "very big"],
  ["silver", "prateado", "plateado", "the colour of silver metal"],
  ["red-brick", "de tijolo vermelho", "de ladrillo rojo", "made of red bricks"],
  ["industrial past", "passado industrial", "pasado industrial", "history of factories and industry"],
  ["stone bridge", "ponte de pedra", "puente de piedra", "a bridge made of stone"],
  ["rebuild", "reconstruir", "reconstruir", "build again"],
  ["dining table", "mesa de jantar", "mesa de comedor", "a table for eating meals"],
  ["oak", "carvalho", "roble", "a strong wood"],
  ["folding", "dobrável", "plegable", "able to fold"],
  ["plastic", "de plástico", "de plástico", "made of plastic"],
 ],
 gram=dict(
  pt="<b>Ordem dos adjetivos</b><br>• <b>opinião</b> → <b>tamanho</b> → <b>idade</b> → <b>forma</b> → <b>cor</b> → <b>origem</b> → <b>material</b> → <b>finalidade</b> + substantivo<br>• <i>a <b>stunning tall modern glass office</b> tower</i><br>• <i>a <b>lovely round Scandinavian oak dining</b> table</i><br>• <i>a <b>small white plastic garden</b> table</i>" + HR +
     "<b>Finalidade = substantivo como adjetivo</b><br>• <i>office building · dining table · garden table · running shoes</i> (fica colado ao substantivo)" + HR +
     "<b>Vírgulas</b><br>• Adjetivos da <b>mesma</b> categoria (geralmente opinião): <i>a stunning, enormous building · a cheap, light table</i><br>• Depois do verbo: <i>The building is tall, modern <b>and</b> elegant.</i>" + HR +
     "<b>Estilo</b><br>• Na prática, use no máximo 2–3 adjetivos antes do substantivo; o resto pode ir numa oração: <i>a tall glass tower, <b>which was designed by</b>…</i>",
  es="<b>Orden de los adjetivos</b><br>• <b>opinión</b> → <b>tamaño</b> → <b>edad</b> → <b>forma</b> → <b>color</b> → <b>origen</b> → <b>material</b> → <b>finalidad</b> + sustantivo<br>• <i>a <b>stunning tall modern glass office</b> tower</i><br>• <i>a <b>lovely round Scandinavian oak dining</b> table</i><br>• <i>a <b>small white plastic garden</b> table</i>" + HR +
     "<b>Finalidad = sustantivo como adjetivo</b><br>• <i>office building · dining table · garden table · running shoes</i> (va pegado al sustantivo)" + HR +
     "<b>Comas</b><br>• Adjetivos de la <b>misma</b> categoría (normalmente opinión): <i>a stunning, enormous building · a cheap, light table</i><br>• Tras el verbo: <i>The building is tall, modern <b>and</b> elegant.</i>" + HR +
     "<b>Estilo</b><br>• En la práctica, usa como máximo 2–3 adjetivos antes del sustantivo; el resto puede ir en una oración: <i>a tall glass tower, <b>which was designed by</b>…</i>",
  en="opinion → size → age → shape → colour → origin → material → purpose + noun" + HR +
     "Purpose = noun as adjective: <i>office building · dining table</i>" + HR +
     "Commas for same-category adjectives · <i>and</i> after the verb" + HR +
     "Usually 2–3 adjectives maximum",
 ),
 leitura=dict(
  tit="The Bilbao effect: how one building transformed a city",
  texto="In the 1980s, Bilbao was a city in crisis. Its traditional industries — shipbuilding, steel and mining — were in decline, unemployment was high, and the river that runs through the city, the Nervión, was heavily polluted. Many young people were leaving, and the city had a grey, industrial image that attracted few visitors.\nThe Basque government and local authorities decided on an ambitious regeneration plan. A key part of it was an agreement with the Solomon R. Guggenheim Foundation of New York to open a major art museum. The building was designed by the architect Frank Gehry and opened in October 1997. Its curving titanium surfaces, which change colour depending on the light, were unlike anything most people had seen before. The architect Philip Johnson reportedly called it the greatest building of its time.\nThe museum quickly became an international symbol of the city. In its first years, it attracted around a million visitors annually, many of them from abroad. Hotels, restaurants and shops benefited, and the city's image changed dramatically. Economists and journalists began to talk about the \"Bilbao effect\": the idea that a spectacular building by a famous architect could revive an entire city.\nHowever, experts point out that the museum was only one part of a much larger transformation. Bilbao also invested heavily in a new metro system designed by Norman Foster, a new airport terminal by Santiago Calatrava, the cleaning of the river, new bridges, parks and riverside walks. Without these investments, the museum alone would probably not have succeeded.\nMany cities around the world later tried to copy Bilbao by commissioning iconic buildings, often with disappointing results. The lesson, according to urban planners, is that architecture can help to change a city, but only as part of a long-term plan that improves daily life for residents, not just the experience of tourists.",
  perguntas=[
   ["What was Bilbao like in the 1980s?", "a city in crisis with declining industries", ["a city in crisis with declining industries", "a popular tourist destination", "the capital of Spain"]],
   ["Who designed the Guggenheim Museum Bilbao?", "Frank Gehry", ["Frank Gehry", "Norman Foster", "César Pelli"]],
   ["What is special about its titanium surfaces?", "They change colour depending on the light.", ["They change colour depending on the light.", "They are painted red.", "They are made of glass."]],
   ["What is the \"Bilbao effect\"?", "the idea that a spectacular building can revive a city", ["the idea that a spectacular building can revive a city", "a type of pollution", "a famous painting"]],
   ["What else did Bilbao invest in?", "a metro, airport terminal, river cleaning and parks", ["a metro, airport terminal, river cleaning and parks", "only the museum", "a new football stadium only"]],
  ],
  glossario=[["shipbuilding", "construção naval", "construcción naval", "the industry of building ships"], ["regeneration", "regeneração, revitalização", "regeneración", "improving a run-down area"], ["revive", "revitalizar, reviver", "revitalizar", "bring back to life"], ["commission (v)", "encomendar", "encargar", "officially ask someone to create something"], ["iconic", "icônico", "emblemático", "very famous and representative"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Descreva (cerca de 120 palavras) três ou quatro edifícios, objetos ou lugares da sua cidade ou casa, usando adjetivos na ordem correta. Inclua pelo menos quatro sequências com três adjetivos ou mais (opinião, tamanho, idade, forma, cor, origem, material, finalidade).",
   es="Describe (unas 120 palabras) tres o cuatro edificios, objetos o lugares de tu ciudad o casa, usando los adjetivos en el orden correcto. Incluye al menos cuatro secuencias de tres adjetivos o más (opinión, tamaño, edad, forma, color, origen, material, finalidad).",
   en="Describe (about 120 words) three or four buildings, objects or places in your town or home, using adjectives in the correct order. Include at least four sequences of three or more adjectives (opinion, size, age, shape, colour, origin, material, purpose)."),
  min=110, usar=["beautiful", "old", "stone", "modern", "glass", "small", "wooden", "round", "Italian", "red", "brick"],
  modelo="In the centre of Irurtzun, there's a beautiful old stone church with a small square tower. Next to it, the town hall is a modern glass building that some neighbours find rather ugly.\nMy favourite place is a tiny traditional Basque restaurant with long wooden tables and a huge open fireplace.\nAt home, I have a lovely round Italian coffee table that I bought second-hand, and an uncomfortable old leather armchair that belonged to my grandfather — I'll never get rid of it!\nNear the river, there's a long, narrow red-brick building that used to be a flour mill. It's now a pleasant modern cultural centre with a small outdoor cinema in summer.",
  dicas=dict(pt="In the centre of…, there's a beautiful old stone… with a small square… · Next to it, … is a modern glass… that… · My favourite place is a tiny traditional… with long wooden… · At home, I have a lovely round Italian… and an uncomfortable old leather… · Near the river, there's a long, narrow red-brick… · It's now a pleasant modern… with a small outdoor…", es="In the centre of…, there's a beautiful old stone… with a small square… · Next to it, … is a modern glass… that… · My favourite place is a tiny traditional… with long wooden… · At home, I have a lovely round Italian… and an uncomfortable old leather… · Near the river, there's a long, narrow red-brick… · It's now a pleasant modern… with a small outdoor…", en="In the centre of…, there's a beautiful old stone… with a small square… · Next to it, … is a modern glass… that… · My favourite place is a tiny traditional… with long wooden… · At home, I have a lovely round Italian… and an uncomfortable old leather… · Near the river, there's a long, narrow red-brick… · It's now a pleasant modern… with a small outdoor…"),
 ),
 ex=[
  ["A tall ___ glass office building.", "modern", ["modern", "modernity", "modernly"]],
  ["What's that strange ___ metal structure by the river?", "curved", ["curved", "curve", "curving of"]],
  ["A ___, enormous titanium building.", "stunning", ["stunning", "stunned", "stun"]],
  ["…by the ___ architect Frank Gehry.", "Canadian-American", ["Canadian-American", "Canada-America", "Canadian-America"]],
  ["It looks like a giant ___ fish!", "silver", ["silver", "silvery of", "sliver"]],
  ["Notice the old ___ buildings next to it.", "red-brick", ["red-brick", "brick-red", "bricks red"]],
  ["They show the city's ___ past.", "industrial", ["industrial", "industrious", "industry"]],
  ["And that beautiful little ___ bridge?", "stone", ["stone", "stony", "stones"]],
  ["…although it was ___ later.", "rebuilt", ["rebuilt", "rebuild", "rebuilding"]],
  ["I'm looking for a ___ table for a small flat.", "dining", ["dining", "dinner of", "dined"]],
  ["This lovely round Scandinavian ___ table.", "oak", ["oak", "oaken of", "oat"]],
  ["I'd prefer a cheap, light, ___ table.", "folding", ["folding", "folded", "fold"]],
 ],
 ex2=[
  ["She bought a ___ red leather handbag.", "beautiful", ["beautiful", "beauty", "beautifully"]],
  ["They live in a ___ old farmhouse.", "lovely", ["lovely", "love", "loving"]],
  ["He drives a small ___ Japanese car.", "white", ["white", "whiten", "whiteness"]],
  ["We stayed in a charming ___ wooden cabin.", "little", ["little", "less", "littlest"]],
  ["I need some new ___ shoes for the marathon.", "running", ["running", "run", "runner"]],
  ["It's a huge ___ Victorian house.", "old", ["old", "older", "elderly"]],
  ["She has a ___ round silver mirror.", "small", ["small", "smaller of", "smallest of"]],
  ["The building is tall, modern ___ elegant.", "and", ["and", "but", "or"]],
 ],
 falar=[
  ["On your left you can see a tall modern glass office building.", "À sua esquerda vocês podem ver um prédio de escritórios alto, moderno, de vidro.", "A su izquierda pueden ver un edificio de oficinas alto y moderno de cristal."],
  ["What's that strange curved metal structure by the river?", "O que é aquela estrutura de metal estranha e curva perto do rio?", "¿Qué es esa extraña estructura curva de metal junto a la ría?"],
  ["That's a stunning, enormous titanium building.", "Esse é um edifício de titânio deslumbrante e enorme.", "Es un edificio de titanio impresionante y enorme."],
  ["It looks like a giant silver fish!", "Parece um peixe prateado gigante!", "¡Parece un pez plateado gigante!"],
  ["Notice the old red-brick buildings next to it.", "Reparem nos antigos prédios de tijolo vermelho ao lado.", "Fíjense en los antiguos edificios de ladrillo rojo de al lado."],
  ["And that beautiful little stone bridge?", "E aquela linda ponte pequena de pedra?", "¿Y ese precioso puentecito de piedra?"],
  ["I love the mix of old and new.", "Adoro a mistura de antigo e novo.", "Me encanta la mezcla de lo antiguo y lo nuevo."],
  ["I'm looking for a dining table for a small flat.", "Estou procurando uma mesa de jantar para um apartamento pequeno.", "Busco una mesa de comedor para un piso pequeño."],
  ["How about this lovely round Scandinavian oak table?", "Que tal esta linda mesa redonda escandinava de carvalho?", "¿Qué le parece esta preciosa mesa redonda escandinava de roble?"],
  ["This small white plastic garden table might be perfect.", "Esta pequena mesa branca de plástico para jardim pode ser perfeita.", "Esta pequeña mesa blanca de plástico de jardín puede ser perfecta."],
 ],
 trans=[
  ["neg", "The building is modern.", ["The building isn't modern.", "The building is not modern."]],
  ["perg", "The bridge was rebuilt later.", ["Was the bridge rebuilt later?"]],
  ["sujeito", "I love the mix of old and new.", ["Tourists love the mix of old and new."], "Tourists"],
  ["corrigir", "It's a glass modern tall building.", ["It's a tall modern glass building."]],
  ["corrigir", "She has an Italian beautiful old table.", ["She has a beautiful old Italian table."]],
  ["corrigir", "I bought a table dining wooden.", ["I bought a wooden dining table."]],
  ["corrigir", "It's a red small car.", ["It's a small red car."]],
  ["completar", "(…uma ponte de pedra) …a ___ bridge", ["stone"]],
  ["completar", "(…passado industrial) …industrial ___", ["past"]],
  ["completar", "(…uma mesa dobrável) …a ___ table", ["folding"]],
 ],
))

L.append(dict(
 id=1083, tit="The listed building will be restored, not demolished", pt="Vocabulário de arquitetura: skyscraper, façade, dome, arch, column, storey, landmark, listed building, renovate, restore, demolish, extension, sustainable design, natural light; passiva para obras (will be restored, is being renovated, has been demolished)", es="Vocabulario de arquitectura: skyscraper, façade, dome, arch, column, storey, landmark, listed building, renovate, restore, demolish, extension, sustainable design, natural light; pasiva para obras (will be restored, is being renovated, has been demolished)", en="Architecture vocabulary: skyscraper, façade, dome, arch, column, storey, landmark, listed building, renovate, restore, demolish, extension, sustainable design, natural light; passive for building work (will be restored, is being renovated, has been demolished)",
 cenas=[dict(pt="O antigo teatro", es="El antiguo teatro", en="The old theatre"), dict(pt="A casa sustentável", es="La casa sostenible", en="The sustainable house")],
 dlg=[
  ["Journalist", "There were rumours that the old Gayarre Theatre would be demolished. Is that true?", "Havia rumores de que o antigo Teatro Gayarre seria demolido. É verdade?", "Había rumores de que iban a derribar el antiguo Teatro Gayarre. ¿Es cierto?"],
  ["Architect", "Not at all. It's a listed building, so it's protected by law. It will be restored, not demolished.", "De jeito nenhum. É um prédio tombado, então é protegido por lei. Ele vai ser restaurado, não demolido.", "En absoluto. Es un edificio protegido por ley. Se va a restaurar, no a derribar."],
  ["Journalist", "What exactly will be done?", "O que exatamente vai ser feito?", "¿Qué se va a hacer exactamente?"],
  ["Architect", "The façade is being cleaned at the moment, and the original columns and arches will be repaired.", "A fachada está sendo limpa no momento, e as colunas e os arcos originais vão ser reparados.", "Ahora mismo se está limpiando la fachada, y se repararán las columnas y los arcos originales."],
  ["Journalist", "And inside?", "E por dentro?", "¿Y por dentro?"],
  ["Architect", "The interior will be completely renovated. We're adding a glass extension at the back, with a café and a rehearsal space.", "O interior vai ser completamente reformado. Estamos acrescentando uma extensão de vidro nos fundos, com um café e um espaço de ensaio.", "El interior se va a reformar por completo. Vamos a añadir una ampliación de cristal en la parte trasera, con una cafetería y una sala de ensayo."],
  ["Journalist", "Won't a modern extension spoil a historic landmark?", "Uma extensão moderna não vai estragar um marco histórico?", "¿Una ampliación moderna no estropeará un edificio emblemático?"],
  ["Architect", "We've designed it to be light and simple, so it doesn't compete with the original building. And it'll let in lots of natural light.", "Nós a projetamos para ser leve e simples, para não competir com o prédio original. E ela vai deixar entrar muita luz natural.", "La hemos diseñado ligera y sencilla para que no compita con el edificio original. Y dejará entrar mucha luz natural."],
 ],
 cena2=[
  ["Friend", "Your new house is amazing. Is it really sustainable?", "A sua casa nova é incrível. É realmente sustentável?", "Tu casa nueva es increíble. ¿De verdad es sostenible?"],
  ["Owner", "Yes. It was built with local wood, and solar panels have been installed on the roof.", "Sim. Foi construída com madeira local, e foram instalados painéis solares no telhado.", "Sí. Se construyó con madera local y se han instalado placas solares en el tejado."],
  ["Friend", "And it's only two storeys, so it fits in with the village.", "E tem só dois andares, então combina com a vila.", "Y solo tiene dos plantas, así que encaja con el pueblo."],
  ["Owner", "Exactly. We didn't want a skyscraper in the Pyrenees!", "Exatamente. Não queríamos um arranha-céu nos Pirineus!", "Exacto. ¡No queríamos un rascacielos en el Pirineo!"],
 ],
 voc=[
  ["demolish", "demolir", "derribar", "destroy a building"],
  ["listed building", "prédio tombado", "edificio protegido", "a building protected by law"],
  ["restore", "restaurar", "restaurar", "return to the original condition"],
  ["façade", "fachada", "fachada", "the front of a building"],
  ["column", "coluna", "columna", "a tall vertical support"],
  ["arch", "arco", "arco", "a curved structure over an opening"],
  ["interior", "interior", "interior", "the inside"],
  ["renovate", "reformar", "reformar", "improve and modernise"],
  ["extension", "extensão, anexo", "ampliación", "a new part added to a building"],
  ["rehearsal space", "espaço de ensaio", "sala de ensayo", "a room for practising performances"],
  ["landmark", "marco, ponto de referência", "edificio emblemático, hito", "a famous building or place"],
  ["natural light", "luz natural", "luz natural", "light from the sun"],
  ["sustainable", "sustentável", "sostenible", "not harming the environment"],
  ["solar panel", "painel solar", "placa solar", "a device that makes electricity from sunlight"],
  ["storey", "andar, pavimento", "planta, piso", "a level of a building"],
  ["skyscraper", "arranha-céu", "rascacielos", "a very tall building"],
 ],
 gram=dict(
  pt="<b>Obras e reformas: verbos</b><br>• <i>build · demolish / knock down · restore</i> (ao estado original) · <i>renovate</i> (modernizar) · <i>repair · extend · convert (into) · install</i>" + HR +
     "<b>Passiva em vários tempos</b><br>• Futuro: <i>It <b>will be restored</b>, not demolished.</i><br>• Presente contínuo: <i>The façade <b>is being cleaned</b> at the moment.</i><br>• Present perfect: <i>Solar panels <b>have been installed</b>.</i><br>• Passado: <i>It <b>was built</b> with local wood.</i>" + HR +
     "<b>Partes de um edifício</b><br>• <i>façade · roof · dome · arch · column · storey / floor · balcony · staircase · basement · courtyard</i><br>• <i>a ten-storey building</i> (britânico: <i>storey</i>; americano: <i>story</i>)" + HR +
     "<b>Tipos</b><br>• <i>skyscraper · landmark · listed building · tower block · terraced house · detached house · cathedral</i>",
  es="<b>Obras y reformas: verbos</b><br>• <i>build · demolish / knock down · restore</i> (al estado original) · <i>renovate</i> (modernizar) · <i>repair · extend · convert (into) · install</i>" + HR +
     "<b>Pasiva en varios tiempos</b><br>• Futuro: <i>It <b>will be restored</b>, not demolished.</i><br>• Presente continuo: <i>The façade <b>is being cleaned</b> at the moment.</i><br>• Present perfect: <i>Solar panels <b>have been installed</b>.</i><br>• Pasado: <i>It <b>was built</b> with local wood.</i>" + HR +
     "<b>Partes de un edificio</b><br>• <i>façade · roof · dome · arch · column · storey / floor · balcony · staircase · basement · courtyard</i><br>• <i>a ten-storey building</i> (británico: <i>storey</i>; americano: <i>story</i>)" + HR +
     "<b>Tipos</b><br>• <i>skyscraper · landmark · listed building · tower block · terraced house · detached house · cathedral</i>",
  en="<i>demolish · restore · renovate · repair · extend · convert · install</i>" + HR +
     "<i>will be restored · is being cleaned · have been installed · was built</i>" + HR +
     "<i>façade · roof · dome · arch · column · storey · courtyard</i>" + HR +
     "<i>skyscraper · landmark · listed building · tower block</i>",
 ),
 leitura=dict(
  tit="Restore or replace? The debate over Notre-Dame's spire",
  texto="On the evening of 15 April 2019, millions of people around the world watched in shock as fire spread through the roof of Notre-Dame Cathedral in Paris. The flames destroyed most of the medieval oak roof structure, and the cathedral's slender spire collapsed. Fortunately, the two famous bell towers and the stone vaults largely survived, and many works of art and religious objects were saved.\nAlmost immediately, a debate began about how the cathedral should be rebuilt. The spire that fell was not medieval: it had been added in the nineteenth century by the architect Eugène Viollet-le-Duc, who had led a major restoration of the building. Some people argued that this was an opportunity for a contemporary design. The French government briefly announced an international architecture competition, and architects proposed ideas ranging from a glass spire to a rooftop garden.\nOthers insisted that Notre-Dame should be restored exactly as it was before the fire. They argued that the cathedral was a symbol of continuity and that modern additions would spoil its harmony. Eventually, the decision was made to rebuild the spire and roof as faithful copies of Viollet-le-Duc's design, using traditional materials and techniques, including oak beams shaped by hand by specialist carpenters.\nThe restoration was an enormous project involving archaeologists, engineers, stonemasons, carpenters and many other craftspeople. Lead dust from the fire had to be carefully removed, damaged stones were replaced, and the interior was cleaned, revealing colours that had been hidden for centuries. The cathedral reopened to the public in December 2024, a little over five years after the fire.\nThe debate over Notre-Dame reflects a wider question in architecture: when a historic building is damaged, should it be restored to its previous state, or should each generation leave its own mark? There is no single answer, but the discussion shows how deeply people care about the buildings that define their cities.",
  perguntas=[
   ["What was destroyed in the 2019 fire?", "most of the medieval oak roof and the spire", ["most of the medieval oak roof and the spire", "the bell towers", "the whole cathedral"]],
   ["Who added the spire that fell?", "Eugène Viollet-le-Duc in the 19th century", ["Eugène Viollet-le-Duc in the 19th century", "medieval builders", "a modern architect in 2000"]],
   ["What did some people propose?", "a contemporary design such as a glass spire", ["a contemporary design such as a glass spire", "demolishing the cathedral", "moving the cathedral"]],
   ["What was finally decided?", "to rebuild the spire as a faithful copy", ["to rebuild the spire as a faithful copy", "to leave it without a roof", "to build a skyscraper"]],
   ["When did the cathedral reopen?", "in December 2024", ["in December 2024", "in April 2019", "in 2030"]],
  ],
  glossario=[["spire", "flecha, agulha (de igreja)", "aguja", "a tall pointed structure on a church"], ["slender", "esguio", "esbelto", "thin and elegant"], ["vault", "abóbada", "bóveda", "an arched stone ceiling"], ["beam", "viga", "viga", "a long piece of wood supporting a roof"], ["stonemason", "pedreiro, canteiro", "cantero", "a person who works with stone"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva uma notícia curta (cerca de 130 palavras) sobre a reforma ou restauração de um edifício (real ou inventado) da sua cidade. Use pelo menos oito palavras de arquitetura da lição e a passiva em pelo menos três tempos diferentes.",
   es="Escribe una noticia breve (unas 130 palabras) sobre la reforma o restauración de un edificio (real o inventado) de tu ciudad. Usa al menos ocho palabras de arquitectura de la lección y la pasiva en al menos tres tiempos distintos.",
   en="Write a short news article (about 130 words) about the renovation or restoration of a building (real or invented) in your town. Use at least eight architecture words from the lesson and the passive in at least three different tenses."),
  min=120, usar=["listed building", "was built", "will be restored", "façade", "is being", "arches", "columns", "has been", "extension", "natural light", "solar panels", "landmark"],
  modelo="OLD MARKET HALL TO BECOME CULTURAL CENTRE\nPamplona's old market hall, a listed building that was built in 1876, will be restored and converted into a cultural centre, the council announced yesterday.\nThe stone façade is being cleaned this month, and the original iron arches and columns will be repaired. Inside, the building will be completely renovated. A small modern extension has been designed for the back of the building, with large windows to let in natural light.\nSolar panels will be installed on the roof, making the centre one of the most sustainable public buildings in Navarra.\nSome residents had feared that the building would be demolished. \"It's a landmark,\" said one neighbour. \"I'm glad it will be protected for future generations.\"\nThe work is expected to be finished by 2027.",
  dicas=dict(pt="HEADLINE · …'s old…, a listed building that was built in…, will be restored and converted into…, the council announced… · The stone façade is being cleaned…, and the original… arches and columns will be repaired · Inside, … will be completely renovated · A small modern extension has been designed for…, with… to let in natural light · Solar panels will be installed… · Some residents had feared… \"It's a landmark,\" said… · The work is expected to be finished by…", es="HEADLINE · …'s old…, a listed building that was built in…, will be restored and converted into…, the council announced… · The stone façade is being cleaned…, and the original… arches and columns will be repaired · Inside, … will be completely renovated · A small modern extension has been designed for…, with… to let in natural light · Solar panels will be installed… · Some residents had feared… \"It's a landmark,\" said… · The work is expected to be finished by…", en="HEADLINE · …'s old…, a listed building that was built in…, will be restored and converted into…, the council announced… · The stone façade is being cleaned…, and the original… arches and columns will be repaired · Inside, … will be completely renovated · A small modern extension has been designed for…, with… to let in natural light · Solar panels will be installed… · Some residents had feared… \"It's a landmark,\" said… · The work is expected to be finished by…"),
 ),
 ex=[
  ["There were rumours that the theatre would be ___.", "demolished", ["demolished", "demolish", "demolition"]],
  ["It's a ___ building, so it's protected by law.", "listed", ["listed", "lasted", "lifted"]],
  ["It will be ___, not demolished.", "restored", ["restored", "stored", "restoring"]],
  ["The ___ is being cleaned at the moment.", "façade", ["façade", "facet", "facial"]],
  ["The original columns and ___ will be repaired.", "arches", ["arches", "archers", "aches"]],
  ["The interior will be completely ___.", "renovated", ["renovated", "renewal", "removed"]],
  ["We're adding a glass ___ at the back.", "extension", ["extension", "exhibition", "extinction"]],
  ["…with a café and a ___ space.", "rehearsal", ["rehearsal", "rehearse", "reversal"]],
  ["Won't it spoil a historic ___?", "landmark", ["landmark", "landlord", "landscape"]],
  ["It'll let in lots of ___ light.", "natural", ["natural", "nature", "naturally"]],
  ["Solar ___ have been installed on the roof.", "panels", ["panels", "pedals", "pencils"]],
  ["We didn't want a ___ in the Pyrenees!", "skyscraper", ["skyscraper", "sky-scrape", "scarecrow"]],
 ],
 ex2=[
  ["The cathedral has a huge golden ___.", "dome", ["dome", "dime", "doom"]],
  ["The new hospital ___ built in 2015.", "was", ["was", "has", "is being of"]],
  ["The old bridge is ___ repaired right now.", "being", ["being", "been", "be"]],
  ["The house has two ___ and a basement.", "storeys", ["storeys", "stories of", "stores"]],
  ["The museum will be ___ into a hotel.", "converted", ["converted", "conversed", "converting"]],
  ["Many old factories have been ___ down.", "knocked", ["knocked", "knock", "knocking"]],
  ["The building's design is very ___ — it uses little energy.", "sustainable", ["sustainable", "sustain", "suitable"]],
  ["They held a concert in the ___ of the old palace.", "courtyard", ["courtyard", "courtroom", "backyard of"]],
 ],
 falar=[
  ["There were rumours that the old theatre would be demolished.", "Havia rumores de que o antigo teatro seria demolido.", "Había rumores de que iban a derribar el antiguo teatro."],
  ["It's a listed building, so it's protected by law.", "É um prédio tombado, então é protegido por lei.", "Es un edificio protegido por ley."],
  ["It will be restored, not demolished.", "Ele vai ser restaurado, não demolido.", "Se va a restaurar, no a derribar."],
  ["The façade is being cleaned at the moment.", "A fachada está sendo limpa no momento.", "Ahora mismo se está limpiando la fachada."],
  ["The interior will be completely renovated.", "O interior vai ser completamente reformado.", "El interior se va a reformar por completo."],
  ["We're adding a glass extension at the back.", "Estamos acrescentando uma extensão de vidro nos fundos.", "Vamos a añadir una ampliación de cristal en la parte trasera."],
  ["Won't a modern extension spoil a historic landmark?", "Uma extensão moderna não vai estragar um marco histórico?", "¿Una ampliación moderna no estropeará un edificio emblemático?"],
  ["It'll let in lots of natural light.", "Vai deixar entrar muita luz natural.", "Dejará entrar mucha luz natural."],
  ["Solar panels have been installed on the roof.", "Foram instalados painéis solares no telhado.", "Se han instalado placas solares en el tejado."],
  ["We didn't want a skyscraper in the Pyrenees!", "Não queríamos um arranha-céu nos Pirineus!", "¡No queríamos un rascacielos en el Pirineo!"],
 ],
 trans=[
  ["neg", "The theatre will be demolished.", ["The theatre won't be demolished.", "The theatre will not be demolished."]],
  ["perg", "Solar panels have been installed.", ["Have solar panels been installed?"]],
  ["sujeito", "The façade is being cleaned.", ["The columns are being cleaned."], "The columns"],
  ["corrigir", "The façade is cleaning at the moment.", ["The façade is being cleaned at the moment."]],
  ["corrigir", "The house was build with local wood.", ["The house was built with local wood."]],
  ["corrigir", "It's a ten-stories building.", ["It's a ten-storey building."]],
  ["corrigir", "Solar panels have installed on the roof.", ["Solar panels have been installed on the roof."]],
  ["completar", "(…um prédio tombado) …a listed ___", ["building"]],
  ["completar", "(…luz natural) …natural ___", ["light"]],
  ["completar", "(…um arranha-céu) …a ___", ["skyscraper"]],
 ],
))

L.append(dict(
 id=1084, tit="It's a sleek, minimalist space — spacious but a bit cold", pt="Descrever design e interiores: adjetivos (sleek, minimalist, cosy, spacious, cramped, ornate, functional, eye-catching, airy, cluttered) e adjetivos compostos de aparência (L-shaped, egg-shaped, cream-coloured, modern-looking, high-ceilinged, open-plan)", es="Describir diseño e interiores: adjetivos (sleek, minimalist, cosy, spacious, cramped, ornate, functional, eye-catching, airy, cluttered) y adjetivos compuestos de aspecto (L-shaped, egg-shaped, cream-coloured, modern-looking, high-ceilinged, open-plan)", en="Describing design and interiors: adjectives (sleek, minimalist, cosy, spacious, cramped, ornate, functional, eye-catching, airy, cluttered) and compound appearance adjectives (L-shaped, egg-shaped, cream-coloured, modern-looking, high-ceilinged, open-plan)",
 cenas=[dict(pt="O apartamento novo", es="El piso nuevo", en="The new flat"), dict(pt="O café", es="La cafetería", en="The café")],
 dlg=[
  ["Aiora", "Welcome to my new flat! What do you think?", "Bem-vindo ao meu apartamento novo! O que você acha?", "¡Bienvenido a mi piso nuevo! ¿Qué te parece?"],
  ["Unai", "Wow, it's so spacious! And the open-plan kitchen makes it feel even bigger.", "Nossa, é tão espaçoso! E a cozinha americana faz parecer ainda maior.", "¡Vaya, qué amplio! Y la cocina abierta hace que parezca aún más grande."],
  ["Aiora", "That's why I chose it. My old flat was so cramped that I couldn't invite more than two people.", "Foi por isso que escolhi. O meu apartamento antigo era tão apertado que eu não podia convidar mais de duas pessoas.", "Por eso lo elegí. Mi piso anterior era tan pequeño que no podía invitar a más de dos personas."],
  ["Unai", "I love the L-shaped sofa and the cream-coloured walls. Very sleek and minimalist.", "Adoro o sofá em L e as paredes cor creme. Muito elegante e minimalista.", "Me encantan el sofá en L y las paredes color crema. Muy elegante y minimalista."],
  ["Aiora", "Thanks. Some friends say it's a bit cold, though. I'm thinking of adding some plants and cushions to make it cosier.", "Obrigada. Mas alguns amigos dizem que é meio frio. Estou pensando em colocar algumas plantas e almofadas para deixar mais aconchegante.", "Gracias. Aunque algunos amigos dicen que es un poco frío. Estoy pensando en poner plantas y cojines para hacerlo más acogedor."],
  ["Unai", "Good idea. Just don't let it get cluttered — the empty space is what makes it look so airy.", "Boa ideia. Só não deixe ficar entulhado — o espaço vazio é o que o faz parecer tão arejado.", "Buena idea. Pero que no se llene de cosas: el espacio libre es lo que lo hace tan luminoso."],
  ["Aiora", "And look at this lamp — it's egg-shaped. I found it at a flea market.", "E olha esta luminária — tem formato de ovo. Encontrei num mercado de pulgas.", "Y mira esta lámpara: tiene forma de huevo. La encontré en un rastro."],
  ["Unai", "It's really eye-catching. It's the perfect mix of functional and fun!", "Chama muito a atenção. É a mistura perfeita de funcional e divertido!", "Llama mucho la atención. ¡Es la mezcla perfecta entre funcional y divertido!"],
 ],
 cena2=[
  ["Unai", "This café is beautiful — so ornate, with all the gold mirrors.", "Este café é lindo — tão ornamentado, com todos esses espelhos dourados.", "Esta cafetería es preciosa, tan recargada, con todos esos espejos dorados."],
  ["Aiora", "It's from 1888. The high-ceilinged rooms are typical of that period.", "É de 1888. Os salões de pé-direito alto são típicos daquela época.", "Es de 1888. Las salas de techos altos son típicas de esa época."],
  ["Unai", "It's the opposite of your flat!", "É o oposto do seu apartamento!", "¡Es lo contrario de tu piso!"],
  ["Aiora", "True. But I love both styles — modern-looking at home, traditional for coffee!", "É verdade. Mas adoro os dois estilos — moderno em casa, tradicional para o café!", "Cierto. Pero me encantan los dos estilos: moderno en casa, ¡tradicional para el café!"],
 ],
 voc=[
  ["spacious", "espaçoso", "amplio, espacioso", "with a lot of space"],
  ["open-plan", "integrado, sem divisórias", "abierto, diáfano", "without walls between areas"],
  ["cramped", "apertado", "pequeño, estrecho", "too small for the people or things in it"],
  ["L-shaped", "em formato de L", "en forma de L", "shaped like the letter L"],
  ["cream-coloured", "cor creme", "color crema", "having a pale yellow-white colour"],
  ["sleek", "elegante, aerodinâmico", "elegante, estilizado", "smooth, modern and stylish"],
  ["minimalist", "minimalista", "minimalista", "very simple, with few objects"],
  ["cushion", "almofada", "cojín", "a soft pillow for a sofa"],
  ["cosy", "aconchegante", "acogedor", "warm and comfortable"],
  ["cluttered", "entulhado, bagunçado", "abarrotado, desordenado", "full of too many things"],
  ["airy", "arejado", "luminoso, aireado", "spacious and with a lot of fresh air"],
  ["egg-shaped", "em formato de ovo", "con forma de huevo", "shaped like an egg"],
  ["flea market", "mercado de pulgas", "rastro, mercadillo", "a market selling second-hand things"],
  ["eye-catching", "chamativo", "llamativo", "attracting attention"],
  ["functional", "funcional", "funcional", "practical and useful"],
  ["ornate", "ornamentado, rebuscado", "recargado, ornamentado", "with a lot of decoration"],
 ],
 gram=dict(
  pt="<b>Adjetivos de espaço e estilo</b><br>• Espaço: <i>spacious · airy · cramped · cluttered · open-plan · high-ceilinged</i><br>• Estilo: <i>sleek · minimalist · ornate · rustic · traditional · contemporary · eye-catching · functional · cosy</i>" + HR +
     "<b>Compostos de aparência</b><br>• Forma: <i>L-shaped · egg-shaped · heart-shaped · U-shaped</i><br>• Cor: <i>cream-coloured · lemon-coloured · light-coloured</i><br>• Aparência: <i>modern-looking · old-fashioned · strange-looking</i><br>• Característica: <i>high-ceilinged · well-lit · open-plan · sun-filled</i>" + HR +
     "<b>Formar compostos</b><br>• substantivo + <i>-shaped / -coloured</i><br>• adjetivo + <i>-looking</i><br>• adjetivo + substantivo + <i>-ed</i>: <i>high ceiling → high-ceilinged · blue eyes → blue-eyed</i>" + HR +
     "<b>Comparar</b><br>• <i>to make it <b>cosier</b> · <b>even bigger</b> · the <b>opposite of</b>…</i>",
  es="<b>Adjetivos de espacio y estilo</b><br>• Espacio: <i>spacious · airy · cramped · cluttered · open-plan · high-ceilinged</i><br>• Estilo: <i>sleek · minimalist · ornate · rustic · traditional · contemporary · eye-catching · functional · cosy</i>" + HR +
     "<b>Compuestos de aspecto</b><br>• Forma: <i>L-shaped · egg-shaped · heart-shaped · U-shaped</i><br>• Color: <i>cream-coloured · lemon-coloured · light-coloured</i><br>• Aspecto: <i>modern-looking · old-fashioned · strange-looking</i><br>• Característica: <i>high-ceilinged · well-lit · open-plan · sun-filled</i>" + HR +
     "<b>Formar compuestos</b><br>• sustantivo + <i>-shaped / -coloured</i><br>• adjetivo + <i>-looking</i><br>• adjetivo + sustantivo + <i>-ed</i>: <i>high ceiling → high-ceilinged · blue eyes → blue-eyed</i>" + HR +
     "<b>Comparar</b><br>• <i>to make it <b>cosier</b> · <b>even bigger</b> · the <b>opposite of</b>…</i>",
  en="<i>spacious · airy · cramped · cluttered · sleek · minimalist · ornate · cosy · functional</i>" + HR +
     "<i>L-shaped · cream-coloured · modern-looking · high-ceilinged</i>" + HR +
     "noun + <i>-shaped / -coloured</i> · adjective + <i>-looking</i> · adjective + noun + <i>-ed</i>" + HR +
     "<i>cosier · even bigger · the opposite of</i>",
 ),
 leitura=dict(
  tit="Less is more: the story of minimalism in design",
  texto="\"Less is more.\" The phrase is usually associated with the German-American architect Ludwig Mies van der Rohe, one of the most influential designers of the twentieth century. His buildings — such as the Barcelona Pavilion, built for the 1929 International Exposition, and the Seagram Building in New York — are famous for their clean lines, open spaces, glass walls and almost complete absence of decoration.\nMies belonged to a generation of modernist architects who rejected the ornate styles of the nineteenth century. They believed that buildings should express their function and structure honestly, using new materials such as steel, glass and reinforced concrete. The Bauhaus school in Germany, where Mies was the last director, taught students to combine art, craft and industrial production to create functional, beautiful objects for everyday life.\nIn the second half of the century, minimalism spread from architecture to furniture, graphic design and products. Companies such as Braun in Germany, under the designer Dieter Rams, created radios, calculators and coffee machines with simple shapes and a limited number of buttons. Rams famously summarised his approach in ten principles of good design, including \"Good design is as little design as possible\". His work later inspired Apple's chief designer, Jony Ive.\nMinimalism has also become a lifestyle. In recent years, books and television programmes have encouraged people to own fewer possessions and keep only what is useful or meaningful. Many people find that a less cluttered home feels calmer and is easier to clean.\nNot everyone is convinced, however. The American architect Robert Venturi famously responded to Mies with the phrase \"Less is a bore\", arguing that complexity, colour and decoration make buildings more interesting and human. Critics also point out that minimalist spaces can feel cold and impersonal, and that the minimalist look often requires expensive materials and careful hidden storage. As with most design debates, the best answer may depend on the people who will live in the space.",
  perguntas=[
   ["Who is \"Less is more\" usually associated with?", "Ludwig Mies van der Rohe", ["Ludwig Mies van der Rohe", "Robert Venturi", "Frank Gehry"]],
   ["What did modernist architects reject?", "the ornate styles of the nineteenth century", ["the ornate styles of the nineteenth century", "glass and steel", "functional design"]],
   ["What did the Bauhaus teach?", "to combine art, craft and industrial production", ["to combine art, craft and industrial production", "only painting", "how to build castles"]],
   ["Who inspired Apple's chief designer?", "Dieter Rams", ["Dieter Rams", "Mies van der Rohe", "Robert Venturi"]],
   ["What did Robert Venturi say in response?", "\"Less is a bore\"", ["\"Less is a bore\"", "\"Less is more\"", "\"More is less\""]],
  ],
  glossario=[["clean lines", "linhas limpas", "líneas limpias", "simple, uncomplicated shapes"], ["reinforced concrete", "concreto armado", "hormigón armado", "concrete strengthened with steel"], ["possessions", "pertences", "pertenencias", "things you own"], ["bore", "chatice, tédio", "aburrimiento, rollo", "something boring"], ["impersonal", "impessoal", "impersonal", "without warmth or personality"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Descreva (cerca de 130 palavras) um espaço interior que você conhece bem (a sua casa, um café, um escritório, uma biblioteca), dizendo o que você gosta e o que mudaria. Use pelo menos seis adjetivos de design da lição e pelo menos quatro adjetivos compostos (-shaped, -coloured, -looking, -ed).",
   es="Describe (unas 130 palabras) un espacio interior que conozcas bien (tu casa, una cafetería, una oficina, una biblioteca), diciendo qué te gusta y qué cambiarías. Usa al menos seis adjetivos de diseño de la lección y al menos cuatro adjetivos compuestos (-shaped, -coloured, -looking, -ed).",
   en="Describe (about 130 words) an interior space you know well (your home, a café, an office, a library), saying what you like and what you would change. Use at least six design adjectives from the lesson and at least four compound adjectives (-shaped, -coloured, -looking, -ed)."),
  min=120, usar=["open-plan", "spacious", "airy", "high-ceilinged", "L-shaped", "cream-coloured", "cluttered", "cosier", "minimalist", "eye-catching", "modern-looking", "functional"],
  modelo="I work in an open-plan office on the third floor of a converted textile factory. The space is spacious and airy, with huge windows and high-ceilinged rooms that let in plenty of natural light.\nMy favourite part is the kitchen area, where there's an L-shaped wooden table and a bright, lemon-coloured coffee machine. The walls are cream-coloured, which makes the whole office feel calm.\nHowever, some desks are rather cluttered, with piles of paper and old cables everywhere. I'd add more storage and some plants to make the space cosier.\nThe meeting room is a bit too minimalist for my taste — just a glass table and four grey chairs. I'd hang some eye-catching posters to make it less modern-looking and cold.\nOverall, it's a functional and pleasant place to work.",
  dicas=dict(pt="I work in an open-plan… on… of… · The space is spacious and airy, with… and high-ceilinged… · My favourite part is…, where there's an L-shaped… and a…-coloured… · The walls are cream-coloured, which makes… · However, some… are rather cluttered, with… · I'd add… to make the space cosier · The… is a bit too minimalist for my taste — … · I'd hang some eye-catching… to make it less modern-looking… · Overall, it's a functional…", es="I work in an open-plan… on… of… · The space is spacious and airy, with… and high-ceilinged… · My favourite part is…, where there's an L-shaped… and a…-coloured… · The walls are cream-coloured, which makes… · However, some… are rather cluttered, with… · I'd add… to make the space cosier · The… is a bit too minimalist for my taste — … · I'd hang some eye-catching… to make it less modern-looking… · Overall, it's a functional…", en="I work in an open-plan… on… of… · The space is spacious and airy, with… and high-ceilinged… · My favourite part is…, where there's an L-shaped… and a…-coloured… · The walls are cream-coloured, which makes… · However, some… are rather cluttered, with… · I'd add… to make the space cosier · The… is a bit too minimalist for my taste — … · I'd hang some eye-catching… to make it less modern-looking… · Overall, it's a functional…"),
 ),
 ex=[
  ["Wow, it's so ___!", "spacious", ["spacious", "special", "spacey"]],
  ["The ___ kitchen makes it feel even bigger.", "open-plan", ["open-plan", "opened-plan", "open-planning"]],
  ["My old flat was so ___.", "cramped", ["cramped", "camped", "crumpled"]],
  ["I love the ___ sofa.", "L-shaped", ["L-shaped", "L-shape", "shaped-L"]],
  ["…and the cream-___ walls.", "coloured", ["coloured", "colour", "colourful"]],
  ["Very ___ and minimalist.", "sleek", ["sleek", "slick of", "sleep"]],
  ["I'm thinking of adding some plants and ___.", "cushions", ["cushions", "cousins", "kitchens"]],
  ["…to make it ___.", "cosier", ["cosier", "more cosy of", "cosiest"]],
  ["Just don't let it get ___.", "cluttered", ["cluttered", "clustered", "cluttering"]],
  ["…what makes it look so ___.", "airy", ["airy", "hairy", "aired"]],
  ["Look at this lamp — it's egg-___.", "shaped", ["shaped", "shape", "shaping"]],
  ["It's really ___.", "eye-catching", ["eye-catching", "eye-caught", "catching-eye"]],
 ],
 ex2=[
  ["The palace is very ___, with gold decorations everywhere.", "ornate", ["ornate", "orange", "ordinate"]],
  ["The rooms are ___-ceilinged, typical of old buildings.", "high", ["high", "height", "highly"]],
  ["He bought a strange-___ chair.", "looking", ["looking", "looked", "look"]],
  ["The new kitchen is very ___ — everything is easy to reach.", "functional", ["functional", "function", "functioning"]],
  ["I found this old mirror at a flea ___.", "market", ["market", "marked", "mark"]],
  ["They have a beautiful ___-shaped swimming pool.", "heart", ["heart", "hearts", "hearty"]],
  ["Her living room is warm and ___.", "cosy", ["cosy", "cozy of", "cost"]],
  ["The bathroom is a bit ___ — there's no room to move.", "cramped", ["cramped", "camped", "clamped"]],
 ],
 falar=[
  ["Welcome to my new flat! What do you think?", "Bem-vindo ao meu apartamento novo! O que você acha?", "¡Bienvenido a mi piso nuevo! ¿Qué te parece?"],
  ["It's so spacious! The open-plan kitchen makes it feel even bigger.", "É tão espaçoso! A cozinha americana faz parecer ainda maior.", "¡Qué amplio! La cocina abierta hace que parezca aún más grande."],
  ["My old flat was so cramped.", "O meu apartamento antigo era tão apertado.", "Mi piso anterior era tan pequeño."],
  ["I love the L-shaped sofa and the cream-coloured walls.", "Adoro o sofá em L e as paredes cor creme.", "Me encantan el sofá en L y las paredes color crema."],
  ["Very sleek and minimalist.", "Muito elegante e minimalista.", "Muy elegante y minimalista."],
  ["I'm thinking of adding some plants and cushions to make it cosier.", "Estou pensando em colocar algumas plantas e almofadas para deixar mais aconchegante.", "Estoy pensando en poner plantas y cojines para hacerlo más acogedor."],
  ["Just don't let it get cluttered.", "Só não deixe ficar entulhado.", "Pero que no se llene de cosas."],
  ["This lamp is egg-shaped. I found it at a flea market.", "Esta luminária tem formato de ovo. Encontrei num mercado de pulgas.", "Esta lámpara tiene forma de huevo. La encontré en un rastro."],
  ["It's really eye-catching.", "Chama muito a atenção.", "Llama mucho la atención."],
  ["This café is so ornate, with all the gold mirrors.", "Este café é tão ornamentado, com todos esses espelhos dourados.", "Esta cafetería es tan recargada, con todos esos espejos dorados."],
 ],
 trans=[
  ["neg", "The flat is cramped.", ["The flat isn't cramped.", "The flat is not cramped."]],
  ["perg", "You found the lamp at a flea market.", ["Did you find the lamp at a flea market?"]],
  ["sujeito", "I love the L-shaped sofa.", ["My parents love the L-shaped sofa."], "My parents"],
  ["corrigir", "The walls are cream-colour.", ["The walls are cream-coloured."]],
  ["corrigir", "It's an egg-shape lamp.", ["It's an egg-shaped lamp."]],
  ["corrigir", "The rooms are high-ceiling.", ["The rooms are high-ceilinged."]],
  ["corrigir", "It's a very modern-looked building.", ["It's a very modern-looking building."]],
  ["completar", "(…mercado de pulgas) …a flea ___", ["market"]],
  ["completar", "(…almofadas) …___", ["cushions"]],
  ["completar", "(…cozinha americana) …an open-plan ___", ["kitchen"]],
 ],
))

L.append(dict(
 id=1085, tit="The house overlooks the river and is set back from the road", pt="Descrever localização e disposição: overlooking, facing, adjacent to, set back from, on the outskirts of, at the foot of, surrounded by, within walking distance of, tucked away, perched on; There is… / It has… / leads (on)to", es="Describir ubicación y distribución: overlooking, facing, adjacent to, set back from, on the outskirts of, at the foot of, surrounded by, within walking distance of, tucked away, perched on; There is… / It has… / leads (on)to", en="Describing location and layout: overlooking, facing, adjacent to, set back from, on the outskirts of, at the foot of, surrounded by, within walking distance of, tucked away, perched on; There is… / It has… / leads (on)to",
 cenas=[dict(pt="O anúncio da casa", es="El anuncio de la casa", en="The house advert"), dict(pt="A planta", es="El plano", en="The floor plan")],
 dlg=[
  ["Agent", "This property is on the outskirts of Estella, at the foot of Montejurra mountain.", "Este imóvel fica nos arredores de Estella, ao pé da montanha de Montejurra.", "Esta propiedad está a las afueras de Estella, al pie del monte Montejurra."],
  ["Buyer", "Is it isolated?", "É isolada?", "¿Está aislada?"],
  ["Agent", "Not at all. It's within walking distance of the town centre — about fifteen minutes on foot.", "De jeito nenhum. Fica a uma distância que dá para ir a pé do centro — uns quinze minutos caminhando.", "En absoluto. Se puede ir andando al centro: unos quince minutos a pie."],
  ["Buyer", "And is it near the main road? I'm worried about noise.", "E fica perto da estrada principal? Estou preocupado com o barulho.", "¿Y está cerca de la carretera principal? Me preocupa el ruido."],
  ["Agent", "It's set back from the road, behind a row of trees, so it's very quiet. The back of the house overlooks the river.", "Fica afastada da estrada, atrás de uma fileira de árvores, então é muito silenciosa. Os fundos da casa dão vista para o rio.", "Está retirada de la carretera, detrás de una hilera de árboles, así que es muy tranquila. La parte trasera da al río."],
  ["Buyer", "Which way does the garden face?", "Para que lado o jardim está voltado?", "¿Hacia dónde da el jardín?"],
  ["Agent", "It faces south, so it gets sun all day. It's surrounded by a low stone wall.", "Está voltado para o sul, então pega sol o dia todo. É cercado por um muro baixo de pedra.", "Da al sur, así que le da el sol todo el día. Está rodeado por un murete de piedra."],
  ["Buyer", "It sounds lovely. Is there parking?", "Parece ótimo. Tem estacionamento?", "Suena precioso. ¿Hay aparcamiento?"],
 ],
 cena2=[
  ["Agent", "Let me show you the floor plan. The front door leads into a large hall, with the kitchen on the left.", "Deixa eu mostrar a planta. A porta da frente dá para um grande hall, com a cozinha à esquerda.", "Le enseño el plano. La puerta principal da a un recibidor amplio, con la cocina a la izquierda."],
  ["Buyer", "And the living room?", "E a sala de estar?", "¿Y el salón?"],
  ["Agent", "It's adjacent to the kitchen and opens onto a terrace. Upstairs, there are three bedrooms and a little study tucked away under the roof.", "Fica ao lado da cozinha e se abre para um terraço. No andar de cima, há três quartos e um pequeno escritório escondido sob o telhado.", "Está junto a la cocina y da a una terraza. Arriba hay tres dormitorios y un pequeño estudio escondido bajo el tejado."],
  ["Buyer", "Perfect for working from home. When can I see it?", "Perfeito para trabalhar de casa. Quando posso ver?", "Perfecto para teletrabajar. ¿Cuándo puedo verla?"],
 ],
 voc=[
  ["property", "imóvel, propriedade", "propiedad, inmueble", "a building or land"],
  ["on the outskirts of", "nos arredores de", "a las afueras de", "on the edge of a town"],
  ["at the foot of", "ao pé de", "al pie de", "at the bottom of a hill or mountain"],
  ["isolated", "isolado", "aislado", "far from other places"],
  ["within walking distance of", "a uma distância que dá para ir a pé de", "a poca distancia a pie de", "close enough to walk to"],
  ["set back from", "afastado de", "retirado de", "at a distance from (the road)"],
  ["a row of", "uma fileira de", "una hilera de", "a line of"],
  ["overlook", "dar vista para", "dar a, tener vistas a", "have a view of from above"],
  ["face (v)", "estar voltado para", "dar a, estar orientado a", "point towards a direction"],
  ["surrounded by", "cercado por", "rodeado de", "with something all around"],
  ["low wall", "muro baixo", "murete", "a short wall"],
  ["floor plan", "planta (baixa)", "plano", "a drawing showing the layout of rooms"],
  ["lead into", "dar para, levar a", "dar a, conducir a", "go into (a room or space)"],
  ["adjacent to", "ao lado de, adjacente a", "junto a, contiguo a", "next to"],
  ["open onto", "abrir-se para", "dar a", "have a door leading to"],
  ["tucked away", "escondido, recolhido", "escondido, recogido", "in a quiet, hidden place"],
 ],
 gram=dict(
  pt="<b>Localização geral</b><br>• <i><b>on the outskirts of</b> Estella · <b>at the foot of</b> a mountain · <b>within walking distance of</b> the centre · <b>perched on</b> a cliff · <b>tucked away</b> in a valley · <b>surrounded by</b> trees</i>" + HR +
     "<b>Posição e orientação</b><br>• <i>The house <b>overlooks</b> the river.</i> (vista de cima) · <i>The garden <b>faces</b> south.</i><br>• <i>It's <b>set back from</b> the road.</i> · <i>The kitchen is <b>adjacent to</b> the living room.</i>" + HR +
     "<b>Disposição (layout)</b><br>• <i>The front door <b>leads into</b> a hall. · The living room <b>opens onto</b> a terrace. · <b>On the left / right</b> · <b>Upstairs / downstairs</b> · <b>at the back / front</b></i>" + HR +
     "<b>Atenção</b><br>• <i>overlook</i> = dar vista para (também = não perceber: <i>I overlooked a mistake</i>)<br>• ✘ <i>The house overlooks to the river</i> → sem <i>to</i>",
  es="<b>Ubicación general</b><br>• <i><b>on the outskirts of</b> Estella · <b>at the foot of</b> a mountain · <b>within walking distance of</b> the centre · <b>perched on</b> a cliff · <b>tucked away</b> in a valley · <b>surrounded by</b> trees</i>" + HR +
     "<b>Posición y orientación</b><br>• <i>The house <b>overlooks</b> the river.</i> (vistas desde arriba) · <i>The garden <b>faces</b> south.</i><br>• <i>It's <b>set back from</b> the road.</i> · <i>The kitchen is <b>adjacent to</b> the living room.</i>" + HR +
     "<b>Distribución</b><br>• <i>The front door <b>leads into</b> a hall. · The living room <b>opens onto</b> a terrace. · <b>On the left / right</b> · <b>Upstairs / downstairs</b> · <b>at the back / front</b></i>" + HR +
     "<b>Atención</b><br>• <i>overlook</i> = dar a (también = pasar por alto: <i>I overlooked a mistake</i>)<br>• ✘ <i>The house overlooks to the river</i> → sin <i>to</i>",
  en="<i>on the outskirts of · at the foot of · within walking distance of · perched on · tucked away · surrounded by</i>" + HR +
     "<i>overlooks · faces · set back from · adjacent to</i>" + HR +
     "<i>leads into · opens onto · upstairs · at the back</i>" + HR +
     "✘ <i>overlooks to</i>",
 ),
 leitura=dict(
  tit="Fallingwater: a house built over a waterfall",
  texto="In the forests of south-western Pennsylvania, about ninety kilometres from Pittsburgh, stands one of the most famous houses in the world. Fallingwater was designed by the American architect Frank Lloyd Wright in the mid-1930s as a weekend home for the Kaufmann family, who owned a large department store in Pittsburgh.\nThe Kaufmanns loved a particular waterfall on a stream called Bear Run, and they expected Wright to design a house facing it, so that they could admire the view. Instead, Wright surprised them by placing the house directly above the waterfall. \"I want you to live with the waterfall,\" he reportedly told Edgar Kaufmann, \"not just to look at it.\"\nThe house is built into the rocky hillside, and its concrete terraces extend dramatically over the water, apparently floating in the air. Inside, the floors are made of local stone, and a large boulder that was already on the site emerges through the living room floor to form the hearth of the fireplace. A staircase leads down from the living room directly to the stream. Long horizontal windows overlook the surrounding forest, so that the boundary between inside and outside almost disappears. This idea reflected Wright's philosophy of \"organic architecture\", in which buildings should be in harmony with their natural environment.\nThe construction was not without problems. The cantilevered terraces began to sag over the decades, and in the early 2000s major engineering work was needed to strengthen them. The damp environment also caused constant maintenance challenges.\nIn 1963, Edgar Kaufmann Jr. donated the house to the Western Pennsylvania Conservancy, and it is now a museum visited by well over a hundred thousand people each year. In 2019, it was added to UNESCO's World Heritage List, along with several other buildings by Wright.",
  perguntas=[
   ["Who was Fallingwater designed for?", "the Kaufmann family", ["the Kaufmann family", "the President of the United States", "Frank Lloyd Wright himself"]],
   ["What did the Kaufmanns expect?", "a house facing the waterfall", ["a house facing the waterfall", "a house above the waterfall", "a house in the city"]],
   ["What emerges through the living room floor?", "a large boulder that forms the hearth", ["a large boulder that forms the hearth", "a tree", "a stream"]],
   ["What is \"organic architecture\"?", "buildings in harmony with their natural environment", ["buildings in harmony with their natural environment", "buildings made of food", "buildings without windows"]],
   ["What happened in 2019?", "It was added to UNESCO's World Heritage List.", ["It was added to UNESCO's World Heritage List.", "It was demolished.", "It was sold to a hotel."]],
  ],
  glossario=[["waterfall", "cachoeira, cascata", "cascada", "water falling from a height"], ["hillside", "encosta", "ladera", "the side of a hill"], ["boulder", "rocha grande, pedregulho", "roca grande", "a very large stone"], ["hearth", "lareira (base)", "hogar (de la chimenea)", "the floor of a fireplace"], ["cantilevered", "em balanço", "en voladizo", "supported at only one end"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um anúncio imobiliário (cerca de 140 palavras) para uma casa ou apartamento (real ou dos seus sonhos). Descreva a localização e a disposição dos cômodos usando pelo menos oito expressões da lição.",
   es="Escribe un anuncio inmobiliario (unas 140 palabras) para una casa o piso (real o de tus sueños). Describe la ubicación y la distribución de las habitaciones usando al menos ocho expresiones de la lección.",
   en="Write a property advert (about 140 words) for a house or flat (real or your dream home). Describe the location and the layout of the rooms using at least eight expressions from the lesson."),
  min=130, usar=["tucked away", "on the outskirts of", "at the foot of", "within walking distance of", "set back from", "surrounded by", "faces", "overlook", "leads into", "adjacent to", "opens onto"],
  modelo="CHARMING STONE HOUSE WITH MOUNTAIN VIEWS\nThis beautifully restored house is tucked away in a quiet street on the outskirts of Irurtzun, at the foot of the Aralar mountains. It's within walking distance of the train station, shops and a primary school, and Pamplona is only twenty minutes by car.\nThe house is set back from the road and surrounded by a mature garden with fruit trees. The garden faces south-west, so it enjoys sunshine all afternoon.\nThe front door leads into a bright hall. On the right, there's a spacious kitchen, adjacent to a dining room with a traditional fireplace. The living room opens onto a wooden terrace, perfect for summer evenings.\nUpstairs, there are three double bedrooms, two of which overlook the mountains, and a small study tucked under the roof.\nA rare opportunity — call today to arrange a visit!",
  dicas=dict(pt="TITLE · This beautifully… is tucked away in… on the outskirts of…, at the foot of… · It's within walking distance of…, and… is only… by car · The house is set back from the road and surrounded by… · The garden faces…, so… · The front door leads into… · On the right, there's…, adjacent to… · The living room opens onto… · Upstairs, there are…, two of which overlook… · A rare opportunity…", es="TITLE · This beautifully… is tucked away in… on the outskirts of…, at the foot of… · It's within walking distance of…, and… is only… by car · The house is set back from the road and surrounded by… · The garden faces…, so… · The front door leads into… · On the right, there's…, adjacent to… · The living room opens onto… · Upstairs, there are…, two of which overlook… · A rare opportunity…", en="TITLE · This beautifully… is tucked away in… on the outskirts of…, at the foot of… · It's within walking distance of…, and… is only… by car · The house is set back from the road and surrounded by… · The garden faces…, so… · The front door leads into… · On the right, there's…, adjacent to… · The living room opens onto… · Upstairs, there are…, two of which overlook… · A rare opportunity…"),
 ),
 ex=[
  ["This ___ is on the outskirts of Estella.", "property", ["property", "proper", "prosperity"]],
  ["…on the ___ of Estella.", "outskirts", ["outskirts", "outsides", "outlets"]],
  ["…at the ___ of Montejurra mountain.", "foot", ["foot", "feet", "bottom of"]],
  ["Is it ___?", "isolated", ["isolated", "insulated", "isolating"]],
  ["It's within walking ___ of the town centre.", "distance", ["distance", "distant", "difference"]],
  ["It's set ___ from the road.", "back", ["back", "off", "away of"]],
  ["…behind a ___ of trees.", "row", ["row", "raw", "roe"]],
  ["The back of the house ___ the river.", "overlooks", ["overlooks", "overlooks to", "looks over of"]],
  ["Which way does the garden ___?", "face", ["face", "faced", "facing"]],
  ["It's ___ by a low stone wall.", "surrounded", ["surrounded", "surrounding", "sounded"]],
  ["The front door ___ into a large hall.", "leads", ["leads", "led of", "leans"]],
  ["The living room is ___ to the kitchen.", "adjacent", ["adjacent", "adjective", "adequate"]],
 ],
 ex2=[
  ["The living room opens ___ a terrace.", "onto", ["onto", "into of", "upon"]],
  ["There's a little study tucked ___ under the roof.", "away", ["away", "off", "out"]],
  ["The village is ___ on a hill above the sea.", "perched", ["perched", "parched", "punched"]],
  ["Let me show you the floor ___.", "plan", ["plan", "plant", "plane"]],
  ["The hotel ___ the sea — every room has a view.", "overlooks", ["overlooks", "overtakes", "oversees"]],
  ["Our flat is within walking distance ___ the beach.", "of", ["of", "from", "to"]],
  ["The bedroom ___ east, so it gets the morning sun.", "faces", ["faces", "faced of", "facing"]],
  ["The castle is ___ by a deep moat.", "surrounded", ["surrounded", "surround", "rounded"]],
 ],
 falar=[
  ["This property is on the outskirts of Estella.", "Este imóvel fica nos arredores de Estella.", "Esta propiedad está a las afueras de Estella."],
  ["It's at the foot of Montejurra mountain.", "Fica ao pé da montanha de Montejurra.", "Está al pie del monte Montejurra."],
  ["It's within walking distance of the town centre.", "Dá para ir a pé até o centro.", "Se puede ir andando al centro."],
  ["It's set back from the road, behind a row of trees.", "Fica afastada da estrada, atrás de uma fileira de árvores.", "Está retirada de la carretera, detrás de una hilera de árboles."],
  ["The back of the house overlooks the river.", "Os fundos da casa dão vista para o rio.", "La parte trasera da al río."],
  ["The garden faces south, so it gets sun all day.", "O jardim está voltado para o sul, então pega sol o dia todo.", "El jardín da al sur, así que le da el sol todo el día."],
  ["It's surrounded by a low stone wall.", "É cercado por um muro baixo de pedra.", "Está rodeado por un murete de piedra."],
  ["The front door leads into a large hall.", "A porta da frente dá para um grande hall.", "La puerta principal da a un recibidor amplio."],
  ["The living room is adjacent to the kitchen and opens onto a terrace.", "A sala fica ao lado da cozinha e se abre para um terraço.", "El salón está junto a la cocina y da a una terraza."],
  ["There's a little study tucked away under the roof.", "Há um pequeno escritório escondido sob o telhado.", "Hay un pequeño estudio escondido bajo el tejado."],
 ],
 trans=[
  ["neg", "The house is isolated.", ["The house isn't isolated.", "The house is not isolated."]],
  ["perg", "The garden faces south.", ["Does the garden face south?"]],
  ["sujeito", "The back of the house overlooks the river.", ["Our bedroom overlooks the river."], "Our bedroom"],
  ["corrigir", "The house overlooks to the river.", ["The house overlooks the river."]],
  ["corrigir", "It's within walking distance from the centre.", ["It's within walking distance of the centre."]],
  ["corrigir", "The garden is surrounded of a wall.", ["The garden is surrounded by a wall."]],
  ["corrigir", "The living room opens in a terrace.", ["The living room opens onto a terrace."]],
  ["completar", "(…uma fileira de árvores) …a ___ of trees", ["row"]],
  ["completar", "(…a planta) …the floor ___", ["plan"]],
  ["completar", "(…um muro baixo de pedra) …a low stone ___", ["wall"]],
 ],
))

ES = {
 "…ônibus de traslado": "…autobús lanzadera",
 "…a maquete": "…la maqueta",
 "…ciclovias": "…carriles bici",
 "…uma ponte de pedra": "…un puente de piedra",
 "…passado industrial": "…pasado industrial",
 "…uma mesa dobrável": "…una mesa plegable",
 "…um prédio tombado": "…un edificio protegido",
 "…luz natural": "…luz natural",
 "…um arranha-céu": "…un rascacielos",
 "…mercado de pulgas": "…rastro",
 "…almofadas": "…cojines",
 "…cozinha americana": "…cocina abierta",
 "…uma fileira de árvores": "…una hilera de árboles",
 "…a planta": "…el plano",
 "…um muro baixo de pedra": "…un murete de piedra",
}

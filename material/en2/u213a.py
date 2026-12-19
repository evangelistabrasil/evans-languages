# Evans Languages — inglês v2 · C2 · Unidade 213 "Energia" · lições 2121–2125
L = []
HR = '<hr class="gram-sep">'

L.append(dict(
 id=2121, tit="Flick a switch: where our electricity comes from", pt="De onde vem a eletricidade: vocabulário (the grid, the energy mix, generation, capacity, renewables, fossil fuels, a power station, a wind farm, a solar farm, hydroelectric, baseload, peak demand, intermittent, dispatchable, a megawatt, a kilowatt-hour) e como descrever proporções e mudanças num sistema (…accounts for… · …makes up… · …has overtaken… as… · The share of… has grown from… to… · …is responsible for the bulk of…) — o Pau explica a rede elétrica e os moinhos dos montes", es="De dónde viene la electricidad: vocabulario (the grid, the energy mix, generation, capacity, renewables, fossil fuels, a power station, a wind farm, a solar farm, hydroelectric, baseload, peak demand, intermittent, dispatchable, a megawatt, a kilowatt-hour) y cómo describir proporciones y cambios en un sistema (…accounts for… · …makes up… · …has overtaken… as… · The share of… has grown from… to… · …is responsible for the bulk of…): Pau explica la red eléctrica y los molinos de los montes", en="Where electricity comes from: vocabulary (the grid, the energy mix, generation, capacity, renewables, fossil fuels, a power station, a wind farm, a solar farm, hydroelectric, baseload, peak demand, intermittent, dispatchable, a megawatt, a kilowatt-hour) and how to describe proportions and changes in a system (…accounts for… · …makes up… · …has overtaken… as… · The share of… has grown from… to… · …is responsible for the bulk of…) — Pau explains the grid and the turbines on the hills",
 cenas=[dict(pt="Acender a luz", es="Encender la luz", en="Flicking the switch"), dict(pt="Os moinhos do Perdón", es="Los molinos del Perdón", en="The Perdón turbines")],
 dlg=[
  ["Mr Callan", "New unit: energy. Simple question to start. When you flick a switch, where does the electricity come from?", "Nova unidade: energia. Uma pergunta simples para começar. Quando vocês acendem a luz, de onde vem a eletricidade?", "Nueva unidad: la energía. Una pregunta sencilla para empezar. Cuando dais a un interruptor, ¿de dónde viene la electricidad?"],
  ["Gorka", "From the socket. Next question.", "Da tomada. Próxima pergunta.", "Del enchufe. Siguiente pregunta."],
  ["Pau", "From the grid: a network of power lines connecting power stations to homes all over the country. Every second, the operator has to balance supply and demand exactly. Electricity is hard to store, so it's generated at the moment it's used.", "Da rede: uma malha de linhas de transmissão que liga as usinas às casas do país inteiro. A cada segundo, o operador tem de equilibrar exatamente a oferta e a demanda. A eletricidade é difícil de armazenar, então é gerada no momento em que é usada.", "De la red: un entramado de líneas eléctricas que conecta las centrales con las casas de todo el país. Cada segundo, el operador tiene que equilibrar exactamente la oferta y la demanda. La electricidad es difícil de almacenar, así que se genera en el momento en que se usa."],
  ["Raj", "And what's in the mix? Coal, gas, wind?", "E o que entra na combinação? Carvão, gás, vento?", "¿Y qué hay en el mix? ¿Carbón, gas, viento?"],
  ["Pau", "In Spain, renewables now make up around half of electricity generation in a typical year. Wind and solar account for the bulk of that, plus hydroelectric power. Coal has almost disappeared. Gas and nuclear make up most of the rest.", "Na Espanha, as renováveis representam hoje cerca de metade da geração de eletricidade num ano típico. O vento e o sol respondem pela maior parte disso, além da energia hidrelétrica. O carvão quase desapareceu. O gás e a energia nuclear compõem a maior parte do resto.", "En España, las renovables suponen hoy alrededor de la mitad de la generación eléctrica en un año normal. La eólica y la solar representan la mayor parte, junto con la hidráulica. El carbón casi ha desaparecido. El gas y la nuclear componen la mayor parte del resto."],
  ["Teodoro", "And Navarre? I always see those turbines on the Perdón hill when I drive to Pamplona.", "E Navarra? Sempre vejo aqueles aerogeradores no monte do Perdón quando vou de carro para Pamplona.", "¿Y Navarra? Siempre veo esos molinos en la sierra del Perdón cuando voy en coche a Pamplona."],
  ["Pau", "Navarre was one of the pioneers. The Perdón wind farm was one of the first in Spain, in the mid-1990s. Since then, the share of renewables in the region has grown enormously.", "Navarra foi uma das pioneiras. O parque eólico do Perdón foi um dos primeiros da Espanha, em meados dos anos noventa. Desde então, a participação das renováveis na região cresceu enormemente.", "Navarra fue una de las pioneras. El parque eólico del Perdón fue uno de los primeros de España, a mediados de los noventa. Desde entonces, el peso de las renovables en la región ha crecido muchísimo."],
  ["Lucía", "But wind isn't constant. What happens on a calm night?", "Mas o vento não é constante. O que acontece numa noite sem vento?", "Pero el viento no es constante. ¿Qué pasa en una noche sin viento?"],
 ],
 cena2=[
  ["Pau", "That's the big challenge. Wind and solar are intermittent: they depend on the weather. Gas and hydro are dispatchable: you can turn them up or down when you need them. A clean grid needs storage and flexibility, not just more turbines.", "Esse é o grande desafio. O vento e o sol são intermitentes: dependem do tempo. O gás e a hidrelétrica são despacháveis: dá para aumentá-los ou diminuí-los quando precisamos. Uma rede limpa precisa de armazenamento e flexibilidade, não só de mais turbinas.", "Ese es el gran reto. La eólica y la solar son intermitentes: dependen del tiempo. El gas y la hidráulica son gestionables: se pueden subir o bajar cuando hace falta. Una red limpia necesita almacenamiento y flexibilidad, no solo más molinos."],
  ["Iratxe", "Which brings us to the news. A company wants to build twelve new turbines on the hills above Irurtzun. The council has opened a public consultation.", "O que nos leva à notícia. Uma empresa quer construir doze novos aerogeradores nos montes acima de Irurtzun. A câmara abriu uma consulta pública.", "Lo que nos lleva a la noticia. Una empresa quiere instalar doce molinos nuevos en los montes de encima de Irurtzun. El ayuntamiento ha abierto una consulta pública."],
  ["Gorka", "My uncle has already given them a name: \"the giant metal chickens\". He's against.", "O meu tio já deu um nome a eles: \"as galinhas gigantes de metal\". Ele é contra.", "Mi tío ya les ha puesto nombre: \"las gallinas gigantes de metal\". Está en contra."],
  ["Mrs Goñi", "When they put the first ones on the Perdón, everyone complained. Now people take photographs of them at sunset.", "Quando puseram os primeiros no Perdón, todo mundo reclamou. Agora as pessoas tiram fotos deles ao pôr do sol.", "Cuando pusieron los primeros en el Perdón, todo el mundo se quejó. Ahora la gente les hace fotos al atardecer."],
 ],
 voc=[
  ["flick a switch", "acender/apertar um interruptor", "dar a un interruptor", "press a switch quickly"],
  ["socket", "tomada", "enchufe", "a place in the wall to plug things in"],
  ["the grid", "a rede elétrica", "la red eléctrica", "the network that distributes electricity"],
  ["power station", "usina", "central eléctrica", "a place where electricity is generated"],
  ["supply and demand", "oferta e demanda", "oferta y demanda", "how much is available and how much is needed"],
  ["store", "armazenar", "almacenar", "keep for later use"],
  ["energy mix", "matriz energética", "mix energético", "the combination of energy sources used"],
  ["renewables", "renováveis", "renovables", "energy sources that are not used up"],
  ["generation", "geração", "generación", "the production of electricity"],
  ["account for the bulk of", "responder pela maior parte de", "representar la mayor parte de", "form most of"],
  ["wind farm", "parque eólico", "parque eólico", "a group of wind turbines"],
  ["pioneer", "pioneiro", "pionero", "one of the first to do something"],
  ["intermittent", "intermitente", "intermitente", "not continuous"],
  ["dispatchable", "despachável", "gestionable", "able to be turned on or off when needed"],
  ["public consultation", "consulta pública", "consulta pública", "a process asking citizens for their views"],
  ["sunset", "pôr do sol", "atardecer", "the time when the sun goes down"],
 ],
 gram=dict(
  pt="<b>Proporções num sistema</b><br>• <i>Renewables make up around half of generation.</i><br>• <i>Wind and solar account for the bulk of that.</i> · <i>Gas makes up most of the rest.</i><br>• <i>…is responsible for…</i> · <i>…represents about a fifth of…</i>" + HR +
     "<b>Mudanças ao longo do tempo</b><br>• <i>The share of renewables has grown from… to…</i><br>• <i>Wind has overtaken gas as the main source.</i> · <i>Coal has almost disappeared.</i>" + HR +
     "<b>Contrastes técnicos</b><br>• <i>Wind and solar are intermittent; gas and hydro are dispatchable.</i><br>• <i>A clean grid needs storage, not just more turbines.</i>" + HR +
     "<b><i>Which brings us to…</i></b><br>• para passar a um novo tema ligado ao anterior",
  es="<b>Proporciones en un sistema</b><br>• <i>Renewables make up around half of generation.</i><br>• <i>Wind and solar account for the bulk of that.</i> · <i>Gas makes up most of the rest.</i><br>• <i>…is responsible for…</i> · <i>…represents about a fifth of…</i>" + HR +
     "<b>Cambios a lo largo del tiempo</b><br>• <i>The share of renewables has grown from… to…</i><br>• <i>Wind has overtaken gas as the main source.</i> · <i>Coal has almost disappeared.</i>" + HR +
     "<b>Contrastes técnicos</b><br>• <i>Wind and solar are intermittent; gas and hydro are dispatchable.</i><br>• <i>A clean grid needs storage, not just more turbines.</i>" + HR +
     "<b><i>Which brings us to…</i></b><br>• para pasar a un tema nuevo relacionado con el anterior",
  en="<i>make up · account for the bulk of · most of the rest · is responsible for</i>" + HR +
     "<i>has grown from… to… · has overtaken… as… · has almost disappeared</i>" + HR +
     "<i>intermittent vs dispatchable</i>" + HR +
     "<i>Which brings us to…</i>",
 ),
 leitura=dict(
  tit="Keeping the lights on",
  texto="Modern electricity systems are remarkable feats of coordination. Because electricity is difficult and expensive to store in large quantities, supply must match demand almost exactly at every moment. Grid operators continually forecast demand, which varies with the time of day, the season and the weather, and instruct power stations to increase or decrease output accordingly. If supply and demand fall out of balance, the frequency of the grid changes, and severe imbalances can lead to blackouts.\n\nTraditionally, this balancing relied heavily on fossil-fuel power stations, which can be controlled to produce more or less electricity as needed. Large coal and nuclear plants often provided so-called baseload power, running continuously, while gas plants and hydroelectric dams responded to peaks in demand. The rapid growth of wind and solar power has changed this picture. These sources produce electricity without fuel costs or direct emissions, but their output depends on weather conditions and cannot be increased on demand. Engineers describe them as variable or intermittent.\n\nSpain has seen one of the fastest expansions of renewable electricity in Europe. Wind power grew strongly from the late 1990s, and in recent years solar power has expanded rapidly. In several recent years, renewable sources have generated around half of the country's electricity, and on sunny, windy days their share can be much higher. Coal, which once supplied a substantial share of Spanish electricity, has fallen to very low levels. Navarre was among the first regions to develop wind power on a large scale; the wind farm on the Sierra del Perdón, near Pamplona, began operating in the mid-1990s and became a symbol of the region's early commitment to renewables.\n\nIntegrating high shares of variable renewables requires changes to the whole system. These include expanding transmission networks so that electricity can be moved from windy or sunny regions to where it is needed, building storage such as batteries and pumped hydroelectric plants, connecting national grids more closely, and encouraging flexible demand, for example by charging electric vehicles when power is plentiful.\n\nIn April 2025, a large blackout affected mainland Spain and Portugal, leaving millions of people without electricity for several hours. The event prompted extensive investigation and debate about grid stability, and highlighted the importance of system resilience as electricity networks are transformed.",
  perguntas=[
   ["Why must supply match demand almost exactly?", "Electricity is difficult and expensive to store in large quantities.", ["Electricity is difficult and expensive to store in large quantities.", "Power stations cannot be switched off.", "Demand never changes."]],
   ["What can happen if supply and demand fall out of balance?", "The grid frequency changes and blackouts can occur.", ["The grid frequency changes and blackouts can occur.", "Prices fall to zero.", "Nothing at all."]],
   ["Why are wind and solar described as variable?", "Their output depends on weather conditions.", ["Their output depends on weather conditions.", "They are very expensive.", "They use fuel."]],
   ["What became a symbol of Navarre's early commitment to renewables?", "the wind farm on the Sierra del Perdón", ["the wind farm on the Sierra del Perdón", "a coal plant near Pamplona", "a nuclear plant"]],
   ["What happened in April 2025?", "a large blackout affected mainland Spain and Portugal", ["a large blackout affected mainland Spain and Portugal", "Spain closed all wind farms", "electricity became free"]],
  ],
  glossario=[["feat", "façanha", "hazaña", "an impressive achievement"], ["output", "produção", "producción", "the amount produced"], ["blackout", "apagão", "apagón", "a total loss of electricity in an area"], ["transmission", "transmissão", "transporte (eléctrico)", "moving electricity over long distances"], ["plentiful", "abundante", "abundante", "available in large amounts"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva (cerca de 150 palavras) uma descrição da matriz elétrica ou energética do seu país, estado ou cidade (ou de outro sistema que você conhece, como os meios de transporte usados na sua cidade): proporções principais, como mudaram ao longo do tempo, uma fonte que ultrapassou outra e um desafio técnico atual. Use pelo menos oito expressões da lição.",
   es="Escribe (unas 150 palabras) una descripción del mix eléctrico o energético de tu país, región o ciudad (o de otro sistema que conozcas, como los medios de transporte de tu ciudad): proporciones principales, cómo han cambiado con el tiempo, una fuente que ha superado a otra y un reto técnico actual. Usa al menos ocho expresiones de la lección.",
   en="Write (about 150 words) a description of the electricity or energy mix in your country, state or city (or another system you know, such as the transport used in your city): main proportions, how they have changed over time, one source that has overtaken another and a current technical challenge. Use at least eight expressions from the lesson."),
  min=150, usar=["energy mix", "make up", "accounted for the bulk of", "the rest", "The share of", "has grown from", "has overtaken", "intermittent"],
  modelo="Brazil has one of the cleanest electricity systems among large economies, but its energy mix is changing quickly. For decades, hydroelectric dams have accounted for the bulk of the country's electricity, and they still make up more than half of generation in most years. Natural gas, biomass from sugar cane and a small amount of nuclear power provide most of the rest. The biggest change in recent years has been the growth of wind and solar power. The share of wind has grown from almost nothing in the early 2000s to a significant part of the mix, especially in the north-east, where states such as Bahia and Rio Grande do Norte have huge wind farms. Solar has also expanded rapidly and has overtaken several traditional sources. However, both are intermittent, and long droughts can reduce the water in the reservoirs. Balancing the grid has therefore become one of the main challenges for engineers.",
  dicas=dict(pt="… has one of the… but its energy mix is changing quickly · For decades, … have accounted for the bulk of…, and they still make up… · …, … and… provide most of the rest · The biggest change in recent years has been… · The share of… has grown from… to… · … has also expanded rapidly and has overtaken… · However, both are intermittent, and… · … has therefore become one of the main challenges for…", es="… has one of the… but its energy mix is changing quickly · For decades, … have accounted for the bulk of…, and they still make up… · …, … and… provide most of the rest · The biggest change in recent years has been… · The share of… has grown from… to… · … has also expanded rapidly and has overtaken… · However, both are intermittent, and… · … has therefore become one of the main challenges for…", en="… has one of the… but its energy mix is changing quickly · For decades, … have accounted for the bulk of…, and they still make up… · …, … and… provide most of the rest · The biggest change in recent years has been… · The share of… has grown from… to… · … has also expanded rapidly and has overtaken… · However, both are intermittent, and… · … has therefore become one of the main challenges for…"),
 ),
 ex=[
  ["When you ___ a switch, where does the electricity come from?", "flick", ["flick", "flock", "flake"]],
  ["From the ___. Next question.", "socket", ["socket", "pocket", "rocket"]],
  ["From the ___: a network of power lines.", "grid", ["grid", "greed", "grit"]],
  ["The operator has to balance ___ and demand.", "supply", ["supply", "supple", "simply"]],
  ["Electricity is hard to ___.", "store", ["store", "stare", "stir"]],
  ["Renewables now ___ up around half of generation.", "make", ["make", "take", "wake"]],
  ["Wind and solar account for the ___ of that.", "bulk", ["bulk", "bull", "hulk"]],
  ["Navarre was one of the ___.", "pioneers", ["pioneers", "pensioners", "engineers's"]],
  ["Wind and solar are ___.", "intermittent", ["intermittent", "intermediate", "intimidating"]],
  ["Gas and hydro are ___.", "dispatchable", ["dispatchable", "disposable", "dispensable"]],
  ["The council has opened a public ___.", "consultation", ["consultation", "consolation", "constellation"]],
  ["People take photographs of them at ___.", "sunset", ["sunset", "sunrise's", "subset"]],
 ],
 ex2=[
  ["Remarkable ___ of coordination.", "feats", ["feats", "feet", "fates"]],
  ["Power stations increase or decrease ___.", "output", ["output", "outlet", "outset"]],
  ["Severe imbalances can lead to ___.", "blackouts", ["blackouts", "blackboards", "blackbirds"]],
  ["Expanding ___ networks.", "transmission", ["transmission", "transition", "translation"]],
  ["When power is ___.", "plentiful", ["plentiful", "pitiful", "playful"]],
  ["A group of wind turbines: a wind ___.", "farm", ["farm", "form", "firm"]],
  ["Not continuous: ___.", "intermittent", ["intermittent", "interesting", "intimate"]],
  ["Navarre was a wind-energy ___.", "pioneer", ["pioneer", "pinewood", "pontoon"]],
 ],
 falar=[
  ["New unit: energy.", "Nova unidade: energia.", "Nueva unidad: la energía."],
  ["From the socket. Next question.", "Da tomada. Próxima pergunta.", "Del enchufe. Siguiente pregunta."],
  ["Electricity is hard to store.", "A eletricidade é difícil de armazenar.", "La electricidad es difícil de almacenar."],
  ["And what's in the mix?", "E o que entra na combinação?", "¿Y qué hay en el mix?"],
  ["Coal has almost disappeared.", "O carvão quase desapareceu.", "El carbón casi ha desaparecido."],
  ["Navarre was one of the pioneers.", "Navarra foi uma das pioneiras.", "Navarra fue una de las pioneras."],
  ["What happens on a calm night?", "O que acontece numa noite sem vento?", "¿Qué pasa en una noche sin viento?"],
  ["That's the big challenge.", "Esse é o grande desafio.", "Ese es el gran reto."],
  ["Which brings us to the news.", "O que nos leva à notícia.", "Lo que nos lleva a la noticia."],
  ["Now people take photographs of them at sunset.", "Agora as pessoas tiram fotos deles ao pôr do sol.", "Ahora la gente les hace fotos al atardecer."],
 ],
 trans=[
  ["neg", "Wind is constant.", ["Wind isn't constant.", "Wind is not constant."]],
  ["perg", "Renewables make up around half of generation.", ["Do renewables make up around half of generation?"]],
  ["sujeito", "The turbine depends on the weather.", ["The turbines depend on the weather."], "The turbines"],
  ["corrigir", "Wind and solar account for the bulk from that.", ["Wind and solar account for the bulk of that."]],
  ["corrigir", "The share of renewables has grown of almost nothing to half.", ["The share of renewables has grown from almost nothing to half."]],
  ["corrigir", "Solar has overtaken gas like the main source.", ["Solar has overtaken gas as the main source."]],
  ["corrigir", "Renewables make around half of generation up.", ["Renewables make up around half of generation."]],
  ["completar", "(…os aerogeradores do monte do Perdón) …the turbines on the Perdón ___", ["hill"]],
  ["completar", "(…a consulta pública da câmara) …the council's public ___", ["consultation"]],
  ["completar", "(…os doze novos aerogeradores) …the twelve new ___", ["turbines"]],
 ],
))

L.append(dict(
 id=2122, tit="Not in my backyard?: objecting to and supporting a project", pt="Objeções e apoio a um projeto local: vocabulário (a planning application, a consultation, an objection, a submission, visual impact, the landscape, noise, a buffer zone, NIMBY, a stakeholder, a community benefit, to object to, to support, to raise concerns, to be in favour of, mitigation measures) e a linguagem para objetar ou apoiar formalmente (I wish to object to… on the grounds that… · I have serious concerns about… · While I support… in principle, … · I would urge the council to… · Subject to the following conditions, …) — a primeira reunião sobre os aerogeradores", es="Objeciones y apoyo a un proyecto local: vocabulario (a planning application, a consultation, an objection, a submission, visual impact, the landscape, noise, a buffer zone, NIMBY, a stakeholder, a community benefit, to object to, to support, to raise concerns, to be in favour of, mitigation measures) y el lenguaje para oponerse o apoyar formalmente (I wish to object to… on the grounds that… · I have serious concerns about… · While I support… in principle, … · I would urge the council to… · Subject to the following conditions, …): la primera reunión sobre los molinos", en="Objections and support for a local project: vocabulary (a planning application, a consultation, an objection, a submission, visual impact, the landscape, noise, a buffer zone, NIMBY, a stakeholder, a community benefit, to object to, to support, to raise concerns, to be in favour of, mitigation measures) and the language for formally objecting or supporting (I wish to object to… on the grounds that… · I have serious concerns about… · While I support… in principle, … · I would urge the council to… · Subject to the following conditions, …) — the first meeting about the turbines",
 cenas=[dict(pt="A primeira reunião", es="La primera reunión", en="The first meeting"), dict(pt="NIMBY?", es="¿NIMBY?", en="NIMBY?")],
 dlg=[
  ["Iratxe", "The first meeting about the wind farm was tense. Gorka's uncle spoke first.", "A primeira reunião sobre o parque eólico foi tensa. O tio do Gorka falou primeiro.", "La primera reunión sobre el parque eólico fue tensa. Habló primero el tío de Gorka."],
  ["Gorka", "He said: \"I wish to object to this application on the grounds that it will destroy the view I've had from my kitchen window for sixty years.\" Very formal. I helped him write it.", "Ele disse: \"Desejo me opor a este pedido com base em que ele vai destruir a vista que tenho da janela da minha cozinha há sessenta anos.\" Muito formal. Eu o ajudei a escrever.", "Dijo: \"Deseo oponerme a esta solicitud porque destruirá la vista que tengo desde la ventana de mi cocina desde hace sesenta años\". Muy formal. Le ayudé a escribirlo."],
  ["Raj", "Some people called that NIMBY: \"not in my backyard\". In favour of renewable energy, but not near their own house.", "Algumas pessoas chamaram isso de NIMBY: \"no meu quintal, não\". A favor da energia renovável, mas não perto da própria casa.", "Hubo quien lo llamó NIMBY: \"en mi patio trasero, no\". A favor de las renovables, pero no cerca de su casa."],
  ["Amaia", "I'd be careful with that label. It sounds like an insult, and it stops the conversation. Often people have real concerns: noise, the landscape, property values, or simply feeling that a decision is being imposed on them.", "Eu tomaria cuidado com esse rótulo. Soa como insulto, e encerra a conversa. Muitas vezes as pessoas têm preocupações reais: barulho, a paisagem, o valor dos imóveis, ou simplesmente a sensação de que uma decisão está sendo imposta a elas.", "Yo tendría cuidado con esa etiqueta. Suena a insulto y corta la conversación. A menudo la gente tiene preocupaciones reales: el ruido, el paisaje, el valor de las viviendas o, sencillamente, la sensación de que se les impone una decisión."],
  ["Teodoro", "The cooperative's position is more nuanced. While we support wind energy in principle, we have serious concerns about who benefits. The company is from Madrid. The profits leave the valley.", "A posição da cooperativa é mais matizada. Embora apoiemos a energia eólica em princípio, temos sérias preocupações sobre quem se beneficia. A empresa é de Madri. Os lucros saem do vale.", "La postura de la cooperativa es más matizada. Aunque en principio apoyamos la eólica, nos preocupa seriamente quién se beneficia. La empresa es de Madrid. Los beneficios se van del valle."],
  ["Pau", "And I'm cautiously in favour, subject to conditions. A buffer zone of at least one kilometre from homes, a proper study of birds, and a community benefit fund.", "E eu sou cautelosamente a favor, sujeito a condições. Uma zona de amortecimento de pelo menos um quilômetro das casas, um estudo adequado sobre as aves e um fundo de benefício para a comunidade.", "Y yo estoy a favor con cautela, con condiciones. Una zona de amortiguación de al menos un kilómetro respecto a las casas, un estudio serio sobre las aves y un fondo de beneficios para la comunidad."],
  ["Lucía", "I was surprised how many people spoke. The woman from the farm by the river was worried about noise for her animals.", "Fiquei surpresa com quantas pessoas falaram. A mulher da fazenda perto do rio estava preocupada com o barulho para os animais dela.", "Me sorprendió cuánta gente habló. La mujer de la granja junto al río estaba preocupada por el ruido para sus animales."],
  ["Mr Callan", "Notice the different positions: outright objection, support in principle with concerns, and conditional support. In a formal consultation, the most influential submissions are usually the specific ones.", "Reparem nas diferentes posições: objeção total, apoio em princípio com preocupações e apoio condicionado. Numa consulta formal, as contribuições mais influentes geralmente são as específicas.", "Fijaos en las distintas posturas: oposición frontal, apoyo en principio con reservas y apoyo condicionado. En una consulta formal, las alegaciones con más peso suelen ser las concretas."],
 ],
 cena2=[
  ["Gorka", "My uncle also said they look like giant metal chickens. Is that specific enough?", "O meu tio também disse que eles parecem galinhas gigantes de metal. Isso é específico o suficiente?", "Mi tío también dijo que parecen gallinas gigantes de metal. ¿Eso es lo bastante concreto?"],
  ["Mr Callan", "It's vivid, but it won't persuade a planning officer. \"The turbines would be visible from forty per cent of the village and would dominate the ridge\" is harder to ignore.", "É uma imagem viva, mas não vai convencer um técnico de urbanismo. \"Os aerogeradores seriam visíveis de quarenta por cento da aldeia e dominariam a crista do monte\" é mais difícil de ignorar.", "Es muy gráfico, pero no convencerá a un técnico de urbanismo. \"Los molinos serían visibles desde el cuarenta por ciento del pueblo y dominarían la cresta\" es más difícil de ignorar."],
  ["Amaia", "I would urge the council to hold a second meeting with the company present. People need to ask questions directly.", "Eu recomendaria fortemente que a câmara fizesse uma segunda reunião com a empresa presente. As pessoas precisam fazer perguntas diretamente.", "Yo instaría al ayuntamiento a celebrar una segunda reunión con la empresa presente. La gente necesita hacer preguntas directamente."],
  ["Mrs Goñi", "And with chairs. Half the village stood for two hours. That's why everyone was angry.", "E com cadeiras. Metade da aldeia ficou de pé durante duas horas. Por isso todo mundo estava irritado.", "Y con sillas. Medio pueblo estuvo de pie dos horas. Por eso estaba todo el mundo enfadado."],
 ],
 voc=[
  ["tense", "tenso", "tenso", "nervous and difficult"],
  ["object to", "opor-se a", "oponerse a", "formally say you disagree with"],
  ["application", "pedido, solicitação", "solicitud", "a formal request for permission"],
  ["on the grounds that", "com base em que", "porque, alegando que", "for the reason that"],
  ["NIMBY", "\"no meu quintal, não\"", "\"en mi patio trasero, no\"", "opposing a project only because it is near you"],
  ["label", "rótulo", "etiqueta", "a word used to describe someone, often unfairly"],
  ["impose", "impor", "imponer", "force someone to accept something"],
  ["property values", "valor dos imóveis", "valor de las viviendas", "how much houses are worth"],
  ["in principle", "em princípio", "en principio", "in general, as an idea"],
  ["concern", "preocupação", "preocupación", "a worry"],
  ["cautiously", "cautelosamente", "con cautela", "carefully, without certainty"],
  ["subject to", "sujeito a", "con, supeditado a", "depending on"],
  ["buffer zone", "zona de amortecimento", "zona de amortiguación", "an area that separates two things"],
  ["submission", "contribuição formal", "alegación", "a formal written comment"],
  ["planning officer", "técnico de urbanismo", "técnico de urbanismo", "an official who assesses building applications"],
  ["ridge", "crista (de monte)", "cresta", "a long narrow top of a hill"],
 ],
 gram=dict(
  pt="<b>Objetar formalmente</b><br>• <i>I wish to object to this application on the grounds that…</i><br>• <i>I have serious concerns about…</i> · <i>I strongly oppose…</i>" + HR +
     "<b>Apoiar com reservas</b><br>• <i>While I support… in principle, I have concerns about…</i><br>• <i>I am cautiously in favour, subject to the following conditions: …</i>" + HR +
     "<b>Recomendar com força</b><br>• <i>I would urge the council to…</i> · <i>I would ask the council to consider…</i>" + HR +
     "<b>Específico × vago</b><br>• vago: <i>They look like giant metal chickens.</i><br>• específico: <i>The turbines would be visible from forty per cent of the village.</i>",
  es="<b>Oponerse formalmente</b><br>• <i>I wish to object to this application on the grounds that…</i><br>• <i>I have serious concerns about…</i> · <i>I strongly oppose…</i>" + HR +
     "<b>Apoyar con reservas</b><br>• <i>While I support… in principle, I have concerns about…</i><br>• <i>I am cautiously in favour, subject to the following conditions: …</i>" + HR +
     "<b>Recomendar con firmeza</b><br>• <i>I would urge the council to…</i> · <i>I would ask the council to consider…</i>" + HR +
     "<b>Concreto × vago</b><br>• vago: <i>They look like giant metal chickens.</i><br>• concreto: <i>The turbines would be visible from forty per cent of the village.</i>",
  en="<i>I wish to object to… on the grounds that… · I have serious concerns about…</i>" + HR +
     "<i>While I support… in principle, … · subject to the following conditions</i>" + HR +
     "<i>I would urge the council to…</i>" + HR +
     "Specific, not vague",
 ),
 leitura=dict(
  tit="Beyond NIMBY",
  texto="Proposals for wind farms, solar parks, power lines and other energy infrastructure frequently encounter local opposition. Such opposition is often described with the acronym NIMBY, standing for \"not in my backyard\", which implies that opponents support a technology in general but object to it being located near them. Many researchers, however, have criticised the term as an oversimplification. They argue that labelling opponents as NIMBYs can be dismissive, implying that their objections are selfish or irrational and discouraging engagement with the specific concerns they raise.\n\nStudies of public attitudes to wind energy have repeatedly found what has been called a social gap: national surveys often show high general support for wind power, yet individual projects can face strong local resistance. Research suggests that this gap is explained not only by self-interest but by a range of factors. These include attachment to particular landscapes and places, concerns about noise, wildlife and property values, and, importantly, perceptions about the fairness of the decision-making process and the distribution of benefits.\n\nProcedural fairness concerns how decisions are made: whether local people are informed early, whether they are genuinely listened to and whether they have any influence over the outcome. Distributive fairness concerns who gains and who loses: whether profits flow to distant companies while local residents bear the visual and environmental costs. Research in several European countries has found that projects in which communities have a share of ownership, or receive tangible benefits, tend to enjoy higher levels of local acceptance.\n\nSome studies have also suggested that attitudes can change over time. Opposition is often strongest during the planning stage and may decline after turbines have been built, as residents become familiar with them and find that some feared impacts are smaller than expected. This pattern is not universal, however, and poorly designed or poorly managed projects can generate lasting resentment.\n\nPlanning systems typically provide formal channels for public input, such as consultations in which residents can submit objections or comments. Planning authorities generally give more weight to submissions that address relevant planning considerations, such as landscape impact, noise, ecological effects and road safety, and that are supported by specific evidence, than to general expressions of approval or dislike.",
  perguntas=[
   ["Why have researchers criticised the term NIMBY?", "It is an oversimplification and can be dismissive.", ["It is an oversimplification and can be dismissive.", "It is too long.", "It is a legal term."]],
   ["What is the social gap in attitudes to wind energy?", "high general support but strong local resistance to specific projects", ["high general support but strong local resistance to specific projects", "the distance between turbines", "a difference between age groups only"]],
   ["What does procedural fairness concern?", "how decisions are made", ["how decisions are made", "who owns the turbines", "how tall the turbines are"]],
   ["What tends to increase local acceptance?", "community ownership or tangible benefits", ["community ownership or tangible benefits", "building turbines faster", "avoiding consultation"]],
   ["Which submissions do planning authorities generally give more weight to?", "those addressing relevant considerations with specific evidence", ["those addressing relevant considerations with specific evidence", "the longest ones", "general expressions of dislike"]],
  ],
  glossario=[["oversimplification", "simplificação excessiva", "simplificación excesiva", "making something seem simpler than it is"], ["dismissive", "desdenhoso", "despectivo", "showing that something is not worth considering"], ["attachment", "apego", "apego", "a feeling of love or connection"], ["tangible", "tangível", "tangible", "real and able to be seen or felt"], ["resentment", "ressentimento", "resentimiento", "a feeling of anger at unfair treatment"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva uma contribuição formal (cerca de 150 palavras) para uma consulta pública sobre um projeto real ou imaginado perto de você (uma estrada, um prédio, um parque eólico, uma fábrica, uma nova linha de ônibus): diga claramente se você objeta, apoia em princípio ou apoia com condições, dê razões específicas e termine com um pedido à autoridade. Use pelo menos oito expressões da lição.",
   es="Escribe una alegación formal (unas 150 palabras) para una consulta pública sobre un proyecto real o imaginario cerca de ti (una carretera, un edificio, un parque eólico, una fábrica, una nueva línea de autobús): di claramente si te opones, si lo apoyas en principio o si lo apoyas con condiciones, da razones concretas y termina con una petición a la administración. Usa al menos ocho expresiones de la lección.",
   en="Write a formal submission (about 150 words) to a public consultation on a real or imagined project near you (a road, a building, a wind farm, a factory, a new bus line): say clearly whether you object, support in principle or support with conditions, give specific reasons and end with a request to the authority. Use at least eight expressions from the lesson."),
  min=150, usar=["While I support", "in principle", "I have serious concerns about", "on the grounds that", "subject to the following conditions", "buffer zone", "I would urge the council to", "concerns"],
  modelo="Submission regarding the proposed solar farm at Fazenda Boa Esperança, Caruaru. While I support solar energy in principle, and believe that our region should benefit from its excellent sunshine, I have serious concerns about the current proposal. First, the planned site includes twenty hectares of native caatinga vegetation, which provides habitat for several bird species. I object to the clearing of this area on the grounds that alternative sites, such as degraded pastureland nearby, are available. Second, residents of the community of Serra Verde have not been properly consulted, although the access road would pass through their village. I would therefore support the project subject to the following conditions: that the native vegetation be preserved, that a buffer zone of at least five hundred metres be established around homes, and that a community fund be created. I would urge the council to hold a public meeting in Serra Verde before taking a decision, so that residents' concerns can be heard directly.",
  dicas=dict(pt="Submission regarding… · While I support… in principle, and believe that…, I have serious concerns about… · First, … I object to… on the grounds that… · Second, … · I would therefore support the project subject to the following conditions: that… be…, that… and that… · I would urge the council to… before…, so that…", es="Submission regarding… · While I support… in principle, and believe that…, I have serious concerns about… · First, … I object to… on the grounds that… · Second, … · I would therefore support the project subject to the following conditions: that… be…, that… and that… · I would urge the council to… before…, so that…", en="Submission regarding… · While I support… in principle, and believe that…, I have serious concerns about… · First, … I object to… on the grounds that… · Second, … · I would therefore support the project subject to the following conditions: that… be…, that… and that… · I would urge the council to… before…, so that…"),
 ),
 ex=[
  ["The first meeting was ___.", "tense", ["tense", "tens", "tease"]],
  ["I wish to ___ to this application.", "object", ["object", "subject", "abject"]],
  ["On the ___ that it will destroy the view.", "grounds", ["grounds", "rounds", "groans"]],
  ["Not in my ___.", "backyard", ["backyard", "backward", "backboard"]],
  ["I'd be careful with that ___.", "label", ["label", "level", "libel"]],
  ["A decision is being ___ on them.", "imposed", ["imposed", "imported", "impressed"]],
  ["We support wind energy in ___.", "principle", ["principle", "principal", "prince"]],
  ["I'm ___ in favour.", "cautiously", ["cautiously", "curiously", "consciously"]],
  ["A ___ zone of at least one kilometre.", "buffer", ["buffer", "butter", "buffet"]],
  ["The most influential ___ are the specific ones.", "submissions", ["submissions", "admissions", "omissions"]],
  ["It won't persuade a planning ___.", "officer", ["officer", "office", "offer"]],
  ["They would dominate the ___.", "ridge", ["ridge", "bridge", "fridge"]],
 ],
 ex2=[
  ["The term is an ___.", "oversimplification", ["oversimplification", "overestimation", "oversight"]],
  ["Labelling opponents can be ___.", "dismissive", ["dismissive", "submissive", "decisive"]],
  ["___ to particular landscapes.", "Attachment", ["Attachment", "Attainment", "Attendance"]],
  ["Communities receive ___ benefits.", "tangible", ["tangible", "tangled", "tenable"]],
  ["Projects can generate lasting ___.", "resentment", ["resentment", "presentment", "refinement"]],
  ["Force someone to accept: ___.", "impose", ["impose", "impress", "import"]],
  ["A worry: a ___.", "concern", ["concern", "concert", "consent"]],
  ["A long narrow top of a hill: a ___.", "ridge", ["ridge", "range's", "rim"]],
 ],
 falar=[
  ["The first meeting was tense.", "A primeira reunião foi tensa.", "La primera reunión fue tensa."],
  ["I helped him write it.", "Eu o ajudei a escrever.", "Le ayudé a escribirlo."],
  ["I'd be careful with that label.", "Eu tomaria cuidado com esse rótulo.", "Yo tendría cuidado con esa etiqueta."],
  ["It stops the conversation.", "Encerra a conversa.", "Corta la conversación."],
  ["The profits leave the valley.", "Os lucros saem do vale.", "Los beneficios se van del valle."],
  ["I'm cautiously in favour, subject to conditions.", "Sou cautelosamente a favor, sujeito a condições.", "Estoy a favor con cautela, con condiciones."],
  ["I was surprised how many people spoke.", "Fiquei surpresa com quantas pessoas falaram.", "Me sorprendió cuánta gente habló."],
  ["Is that specific enough?", "Isso é específico o suficiente?", "¿Eso es lo bastante concreto?"],
  ["People need to ask questions directly.", "As pessoas precisam fazer perguntas diretamente.", "La gente necesita hacer preguntas directamente."],
  ["Half the village stood for two hours.", "Metade da aldeia ficou de pé durante duas horas.", "Medio pueblo estuvo de pie dos horas."],
 ],
 trans=[
  ["neg", "The company is from the valley.", ["The company isn't from the valley.", "The company is not from the valley."]],
  ["perg", "Gorka's uncle spoke first.", ["Did Gorka's uncle speak first?"]],
  ["sujeito", "The resident has real concerns.", ["The residents have real concerns."], "The residents"],
  ["corrigir", "I wish to object this application.", ["I wish to object to this application."]],
  ["corrigir", "While I support wind energy on principle, I have concerns.", ["While I support wind energy in principle, I have concerns."]],
  ["corrigir", "I would urge the council holding a second meeting.", ["I would urge the council to hold a second meeting."]],
  ["corrigir", "I have serious concerns of who benefits.", ["I have serious concerns about who benefits."]],
  ["completar", "(…a janela da cozinha do tio) …the uncle's kitchen ___", ["window"]],
  ["completar", "(…a fazenda perto do rio) …the farm by the ___", ["river"]],
  ["completar", "(…a segunda reunião com a empresa) …a second meeting with the ___", ["company"]],
 ],
))

L.append(dict(
 id=2123, tit="When the wind drops: storing energy and balancing the grid", pt="Armazenar energia e equilibrar a rede: vocabulário (energy storage, a battery, pumped hydro, a reservoir, green hydrogen, an interconnector, demand response, curtailment, surplus, to store, to release, to smooth out, to shift demand, a heat pump, peak hours, off-peak) e como explicar soluções técnicas com condicionais e alternativas (If…, … could… · Provided that…, … · Instead of…, … · Unless…, … · One option would be to…, another would be…) — o Pau explica o que fazer quando não venta", es="Almacenar energía y equilibrar la red: vocabulario (energy storage, a battery, pumped hydro, a reservoir, green hydrogen, an interconnector, demand response, curtailment, surplus, to store, to release, to smooth out, to shift demand, a heat pump, peak hours, off-peak) y cómo explicar soluciones técnicas con condicionales y alternativas (If…, … could… · Provided that…, … · Instead of…, … · Unless…, … · One option would be to…, another would be…): Pau explica qué hacer cuando no sopla el viento", en="Storing energy and balancing the grid: vocabulary (energy storage, a battery, pumped hydro, a reservoir, green hydrogen, an interconnector, demand response, curtailment, surplus, to store, to release, to smooth out, to shift demand, a heat pump, peak hours, off-peak) and how to explain technical solutions with conditionals and alternatives (If…, … could… · Provided that…, … · Instead of…, … · Unless…, … · One option would be to…, another would be…) — Pau explains what to do when the wind drops",
 cenas=[dict(pt="Baterias gigantes", es="Baterías gigantes", en="Giant batteries"), dict(pt="Mudar a demanda", es="Desplazar la demanda", en="Shifting demand")],
 dlg=[
  ["Lucía", "You said a clean grid needs storage. Storing electricity in what? Giant batteries?", "Você disse que uma rede limpa precisa de armazenamento. Armazenar eletricidade em quê? Baterias gigantes?", "Dijiste que una red limpia necesita almacenamiento. ¿Almacenar la electricidad en qué? ¿Baterías gigantes?"],
  ["Pau", "Partly. Large batteries are getting much cheaper, and they're very good at storing power for a few hours: say, solar energy from midday to use in the evening. But for longer periods, there are other options.", "Em parte. As baterias grandes estão ficando muito mais baratas, e são muito boas para armazenar energia por algumas horas: por exemplo, energia solar do meio-dia para usar à noite. Mas para períodos mais longos, há outras opções.", "En parte. Las baterías grandes son cada vez más baratas y van muy bien para almacenar energía unas horas: por ejemplo, la solar del mediodía para usarla por la noche. Pero para periodos más largos hay otras opciones."],
  ["Pau", "The oldest and biggest is pumped hydro. You have two reservoirs at different heights. When there's surplus electricity, you pump water uphill. When you need power, you release it downhill through turbines. It's a giant water battery.", "A mais antiga e maior é a hidrelétrica reversível. Você tem dois reservatórios em alturas diferentes. Quando há eletricidade de sobra, bombeia água para cima. Quando precisa de energia, libera-a para baixo através de turbinas. É uma bateria gigante de água.", "La más antigua y grande es el bombeo hidráulico. Tienes dos embalses a distintas alturas. Cuando sobra electricidad, bombeas agua hacia arriba. Cuando necesitas energía, la sueltas hacia abajo por unas turbinas. Es una batería gigante de agua."],
  ["Raj", "And hydrogen? I keep reading about green hydrogen.", "E o hidrogênio? Vivo lendo sobre hidrogênio verde.", "¿Y el hidrógeno? No paro de leer sobre el hidrógeno verde."],
  ["Pau", "Green hydrogen is made by splitting water with renewable electricity. Provided that it becomes cheaper, it could store energy for weeks or power heavy industry. But a lot of energy is lost in the process, so most engineers think it should be used where there's no better alternative.", "O hidrogênio verde é produzido separando a água com eletricidade renovável. Desde que fique mais barato, poderia armazenar energia por semanas ou abastecer a indústria pesada. Mas muita energia se perde no processo, então a maioria dos engenheiros acha que deve ser usado onde não há alternativa melhor.", "El hidrógeno verde se produce separando el agua con electricidad renovable. Siempre que se abarate, podría almacenar energía durante semanas o alimentar la industria pesada. Pero en el proceso se pierde mucha energía, así que la mayoría de los ingenieros cree que debe usarse donde no haya una alternativa mejor."],
  ["Amaia", "And if there's too much wind? On very windy nights?", "E se houver vento demais? Nas noites de muito vento?", "¿Y si sopla demasiado viento? ¿En las noches de mucho viento?"],
  ["Pau", "Unless there's somewhere to send the power, some turbines are switched off. That's called curtailment, and it's wasted clean energy. Interconnectors, cables linking countries, help a lot. If it's calm in Spain, it might be windy in France.", "A não ser que haja para onde mandar a energia, alguns aerogeradores são desligados. Isso se chama corte de geração, e é energia limpa desperdiçada. As interconexões, cabos que ligam os países, ajudam muito. Se não venta na Espanha, pode estar ventando na França.", "Salvo que haya adónde enviar la energía, se paran algunos molinos. Eso se llama vertido o recorte, y es energía limpia desperdiciada. Las interconexiones, cables que unen países, ayudan mucho. Si no hace viento en España, puede que haga en Francia."],
  ["Gorka", "So the solution isn't one magic technology.", "Então a solução não é uma tecnologia mágica.", "O sea, que la solución no es una tecnología mágica."],
 ],
 cena2=[
  ["Pau", "Exactly. It's a combination. And the cheapest option is often on the demand side. Instead of producing more when everyone wants power, we shift some demand to when power is plentiful.", "Exatamente. É uma combinação. E a opção mais barata muitas vezes está do lado da demanda. Em vez de produzir mais quando todo mundo quer energia, deslocamos parte da demanda para quando a energia é abundante.", "Exacto. Es una combinación. Y la opción más barata suele estar del lado de la demanda. En lugar de producir más cuando todo el mundo quiere energía, trasladamos parte de la demanda a cuando sobra."],
  ["Teodoro", "Like the cooperative's cold store. We could run the cooling at night or at midday when the panels are producing, and let it coast during the evening peak.", "Como a câmara frigorífica da cooperativa. Poderíamos ligar a refrigeração à noite ou ao meio-dia, quando os painéis estão produzindo, e deixá-la parada durante o pico da noite.", "Como la cámara frigorífica de la cooperativa. Podríamos enfriar por la noche o al mediodía, cuando producen las placas, y dejarla en reposo durante el pico de la tarde."],
  ["Pau", "Exactly. One option would be a smart controller; another would be a cheaper night tariff. Both reduce peak demand.", "Exatamente. Uma opção seria um controlador inteligente; outra seria uma tarifa noturna mais barata. As duas reduzem o pico de demanda.", "Exacto. Una opción sería un controlador inteligente; otra, una tarifa nocturna más barata. Las dos reducen la demanda en las horas punta."],
  ["Mrs Goñi", "I've shifted my demand for sixty years. I do the washing at night because it's cheaper. Nobody called me a grid-balancing pioneer.", "Faço isso com a minha demanda há sessenta anos. Lavo roupa à noite porque é mais barato. Ninguém me chamou de pioneira do equilíbrio da rede.", "Llevo sesenta años desplazando mi demanda. Pongo la lavadora por la noche porque es más barato. Nadie me llamó pionera del equilibrio de la red."],
 ],
 voc=[
  ["storage", "armazenamento", "almacenamiento", "keeping something for later use"],
  ["battery", "bateria", "batería", "a device that stores electricity"],
  ["pumped hydro", "hidrelétrica reversível", "bombeo hidráulico", "storage by pumping water uphill"],
  ["reservoir", "reservatório", "embalse", "an artificial lake for storing water"],
  ["surplus", "excedente, de sobra", "excedente", "more than is needed"],
  ["pump", "bombear", "bombear", "move liquid using a machine"],
  ["release", "liberar", "soltar", "let go"],
  ["green hydrogen", "hidrogênio verde", "hidrógeno verde", "hydrogen made using renewable electricity"],
  ["split", "separar", "separar", "divide into parts"],
  ["provided that", "desde que", "siempre que", "on condition that"],
  ["curtailment", "corte de geração", "vertido, recorte", "switching off generation that cannot be used"],
  ["interconnector", "interconexão", "interconexión", "a cable linking two grids"],
  ["shift demand", "deslocar a demanda", "desplazar la demanda", "move electricity use to another time"],
  ["cold store", "câmara frigorífica", "cámara frigorífica", "a large room for keeping food cold"],
  ["peak", "pico", "pico, hora punta", "the time of highest use"],
  ["tariff", "tarifa", "tarifa", "a list of prices for a service"],
 ],
 gram=dict(
  pt="<b>Condicionais para soluções técnicas</b><br>• <i>When there's surplus electricity, you pump water uphill.</i> (condição geral)<br>• <i>Provided that it becomes cheaper, it could store energy for weeks.</i><br>• <i>Unless there's somewhere to send the power, turbines are switched off.</i><br>• <i>If it's calm in Spain, it might be windy in France.</i>" + HR +
     "<b>Alternativas</b><br>• <i>One option would be…; another would be…</i><br>• <i>Instead of producing more, we shift demand.</i> (<i>instead of + -ing</i>)" + HR +
     "<b>Explicar com analogia</b><br>• <i>It's a giant water battery.</i>" + HR +
     "<b>Passiva em processos técnicos</b><br>• <i>Green hydrogen is made by splitting water.</i> · <i>A lot of energy is lost in the process.</i>",
  es="<b>Condicionales para soluciones técnicas</b><br>• <i>When there's surplus electricity, you pump water uphill.</i> (condición general)<br>• <i>Provided that it becomes cheaper, it could store energy for weeks.</i><br>• <i>Unless there's somewhere to send the power, turbines are switched off.</i><br>• <i>If it's calm in Spain, it might be windy in France.</i>" + HR +
     "<b>Alternativas</b><br>• <i>One option would be…; another would be…</i><br>• <i>Instead of producing more, we shift demand.</i> (<i>instead of + -ing</i>)" + HR +
     "<b>Explicar con analogías</b><br>• <i>It's a giant water battery.</i>" + HR +
     "<b>Pasiva en procesos técnicos</b><br>• <i>Green hydrogen is made by splitting water.</i> · <i>A lot of energy is lost in the process.</i>",
  en="<i>When… · Provided that… · Unless… · If…, it might…</i>" + HR +
     "<i>One option would be…; another would be… · Instead of + -ing</i>" + HR +
     "<i>It's a giant water battery</i>" + HR +
     "<i>is made by · is lost</i>",
 ),
 leitura=dict(
  tit="The flexibility challenge",
  texto="As the share of wind and solar power in electricity systems grows, the challenge of matching supply and demand changes. Rather than adjusting a small number of large power stations, grid operators must manage fluctuations in renewable output over minutes, hours, days and even seasons. Engineers often refer to the solution as flexibility: the ability of the system to respond to changes in supply and demand.\n\nEnergy storage is one important source of flexibility. Pumped hydroelectric storage, in which water is pumped to an upper reservoir when electricity is abundant and released through turbines when it is needed, has been used for decades and still accounts for the large majority of energy storage capacity worldwide. Spain has several pumped storage plants, and more have been proposed. Battery storage, mostly using lithium-ion technology, has expanded rapidly as costs have fallen sharply over the past decade. Batteries are particularly well suited to shifting energy over periods of a few hours and to providing very fast responses that help stabilise the grid.\n\nLonger-term storage remains more challenging. Green hydrogen, produced by electrolysis using renewable electricity, can be stored for long periods and used to generate electricity or as a fuel and raw material in industry. However, converting electricity to hydrogen and back again involves substantial energy losses, and costs remain high. Many analysts therefore expect hydrogen to be used mainly in sectors that are difficult to electrify directly, such as steelmaking, fertiliser production and some forms of heavy transport.\n\nOther forms of flexibility involve the grid itself. Interconnectors allow electricity to flow between regions and countries, so that surpluses in one place can meet shortages in another. The Iberian Peninsula has historically had relatively limited interconnection with the rest of Europe, a situation that the European Union has sought to improve. Demand-side flexibility, sometimes called demand response, involves encouraging consumers to shift electricity use to times when power is plentiful, for example through time-of-use tariffs or smart devices that automatically adjust heating, cooling or electric vehicle charging.\n\nWhen flexibility is insufficient, operators may have to curtail renewable generation, switching off wind or solar plants even though they could produce electricity. Reducing curtailment is one of the economic arguments for investing in storage, networks and flexible demand.",
  perguntas=[
   ["What do engineers mean by flexibility?", "the ability of the system to respond to changes in supply and demand", ["the ability of the system to respond to changes in supply and demand", "the shape of power lines", "the speed of wind turbines"]],
   ["What still accounts for most energy storage capacity worldwide?", "pumped hydroelectric storage", ["pumped hydroelectric storage", "green hydrogen", "car batteries"]],
   ["What are batteries particularly well suited to?", "shifting energy over a few hours and fast responses", ["shifting energy over a few hours and fast responses", "storing energy for whole seasons", "producing hydrogen"]],
   ["Where do many analysts expect hydrogen to be used mainly?", "in sectors difficult to electrify directly", ["in sectors difficult to electrify directly", "in every home", "in mobile phones"]],
   ["What is curtailment?", "switching off renewable plants that could produce electricity", ["switching off renewable plants that could produce electricity", "building new interconnectors", "reducing electricity prices"]],
  ],
  glossario=[["fluctuation", "flutuação", "fluctuación", "a change up and down"], ["abundant", "abundante", "abundante", "existing in large amounts"], ["electrolysis", "eletrólise", "electrólisis", "splitting a substance using electricity"], ["fertiliser", "fertilizante", "fertilizante", "a substance added to soil to help plants grow"], ["shortage", "escassez", "escasez", "a lack of something needed"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva (cerca de 150 palavras) uma explicação de soluções para um problema técnico ou prático que você conhece (falta de água no verão, trânsito no horário de pico, quedas de energia, falta de espaço num laboratório): apresente pelo menos três opções, use condicionais variadas (if, provided that, unless) e diga qual é a opção mais barata ou realista. Use pelo menos oito expressões da lição.",
   es="Escribe (unas 150 palabras) una explicación de soluciones a un problema técnico o práctico que conozcas (falta de agua en verano, tráfico en hora punta, cortes de luz, falta de espacio en un laboratorio): presenta al menos tres opciones, usa condicionales variadas (if, provided that, unless) y di cuál es la opción más barata o realista. Usa al menos ocho expresiones de la lección.",
   en="Write (about 150 words) an explanation of solutions to a technical or practical problem you know (water shortages in summer, rush-hour traffic, power cuts, lack of lab space): present at least three options, use varied conditionals (if, provided that, unless) and say which option is the cheapest or most realistic. Use at least eight expressions from the lesson."),
  min=150, usar=["One option would be", "another would be", "Provided that", "Unless", "If", "could", "Instead of", "peak"],
  modelo="In my neighbourhood in Natal, the water supply often fails in the evening, when everyone gets home and uses water at the same time. Engineers have discussed several solutions. One option would be to build a larger reservoir on the hill above the neighbourhood; another would be to replace the old pipes, which lose a large part of the water through leaks. Provided that the city finds the money, the new reservoir could store water during the night and release it during the evening peak. However, unless the leaks are repaired, much of that water will be wasted anyway. If each building had its own water tank, families could fill it during off-peak hours and use it when pressure drops. Instead of producing more water, this would simply shift demand. In my opinion, repairing the pipes is the most realistic option, because it saves water immediately and is much cheaper than building a new reservoir.",
  dicas=dict(pt="In…, … often fails…, when… · Engineers have discussed several solutions. One option would be to…; another would be to…, which… · Provided that…, the… could… during… and… during the… peak · However, unless…, … will… · If each… had…, families could… · Instead of producing more…, this would simply shift demand · In my opinion, … is the most realistic option, because…", es="In…, … often fails…, when… · Engineers have discussed several solutions. One option would be to…; another would be to…, which… · Provided that…, the… could… during… and… during the… peak · However, unless…, … will… · If each… had…, families could… · Instead of producing more…, this would simply shift demand · In my opinion, … is the most realistic option, because…", en="In…, … often fails…, when… · Engineers have discussed several solutions. One option would be to…; another would be to…, which… · Provided that…, the… could… during… and… during the… peak · However, unless…, … will… · If each… had…, families could… · Instead of producing more…, this would simply shift demand · In my opinion, … is the most realistic option, because…"),
 ),
 ex=[
  ["A clean grid needs ___.", "storage", ["storage", "stoppage", "storey's"]],
  ["Large ___ are getting much cheaper.", "batteries", ["batteries", "batters", "bakeries"]],
  ["Two ___ at different heights.", "reservoirs", ["reservoirs", "reservations", "receivers"]],
  ["When there's ___ electricity, you pump water uphill.", "surplus", ["surplus", "surplice", "supplies"]],
  ["You ___ water uphill.", "pump", ["pump", "dump", "bump"]],
  ["Green hydrogen is made by ___ water.", "splitting", ["splitting", "spitting", "splatting"]],
  ["___ that it becomes cheaper, it could store energy.", "Provided", ["Provided", "Proved", "Provoked"]],
  ["That's called ___, and it's wasted clean energy.", "curtailment", ["curtailment", "curtain's", "entailment"]],
  ["___, cables linking countries, help a lot.", "Interconnectors", ["Interconnectors", "Interceptors", "Interrogators"]],
  ["We ___ some demand to when power is plentiful.", "shift", ["shift", "shaft", "sift"]],
  ["The cooperative's cold ___.", "store", ["store", "storm", "stare"]],
  ["A cheaper night ___.", "tariff", ["tariff", "terrific", "traffic"]],
 ],
 ex2=[
  ["Grid operators must manage ___ in output.", "fluctuations", ["fluctuations", "fluorescents", "flirtations"]],
  ["When electricity is ___.", "abundant", ["abundant", "redundant", "attendant"]],
  ["Hydrogen produced by ___.", "electrolysis", ["electrolysis", "electrocution", "analysis"]],
  ["Steelmaking and ___ production.", "fertiliser", ["fertiliser", "fertility", "filter's"]],
  ["Surpluses can meet ___ elsewhere.", "shortages", ["shortages", "shortcuts", "storages"]],
  ["More than is needed: a ___.", "surplus", ["surplus", "surface", "surprise"]],
  ["The time of highest use: the ___.", "peak", ["peak", "peek", "pique"]],
  ["On condition that: provided ___.", "that", ["that", "what", "which"]],
 ],
 falar=[
  ["Storing electricity in what?", "Armazenar eletricidade em quê?", "¿Almacenar la electricidad en qué?"],
  ["Large batteries are getting much cheaper.", "As baterias grandes estão ficando muito mais baratas.", "Las baterías grandes son cada vez más baratas."],
  ["It's a giant water battery.", "É uma bateria gigante de água.", "Es una batería gigante de agua."],
  ["I keep reading about green hydrogen.", "Vivo lendo sobre hidrogênio verde.", "No paro de leer sobre el hidrógeno verde."],
  ["A lot of energy is lost in the process.", "Muita energia se perde no processo.", "En el proceso se pierde mucha energía."],
  ["It's wasted clean energy.", "É energia limpa desperdiçada.", "Es energía limpia desperdiciada."],
  ["The solution isn't one magic technology.", "A solução não é uma tecnologia mágica.", "La solución no es una tecnología mágica."],
  ["It's a combination.", "É uma combinação.", "Es una combinación."],
  ["Both reduce peak demand.", "As duas reduzem o pico de demanda.", "Las dos reducen la demanda en las horas punta."],
  ["I do the washing at night because it's cheaper.", "Lavo roupa à noite porque é mais barato.", "Pongo la lavadora por la noche porque es más barato."],
 ],
 trans=[
  ["neg", "Green hydrogen is cheap.", ["Green hydrogen isn't cheap.", "Green hydrogen is not cheap."]],
  ["perg", "Interconnectors help a lot.", ["Do interconnectors help a lot?"]],
  ["sujeito", "The battery stores power for a few hours.", ["The batteries store power for a few hours."], "The batteries"],
  ["corrigir", "Provided that it will become cheaper, hydrogen could store energy.", ["Provided that it becomes cheaper, hydrogen could store energy."]],
  ["corrigir", "Unless there isn't somewhere to send the power, turbines are switched off.", ["Unless there's somewhere to send the power, turbines are switched off."]],
  ["corrigir", "Instead of produce more, we shift demand.", ["Instead of producing more, we shift demand."]],
  ["corrigir", "Green hydrogen is made by split water.", ["Green hydrogen is made by splitting water."]],
  ["completar", "(…a câmara frigorífica da cooperativa) …the cooperative's cold ___", ["store"]],
  ["completar", "(…a tarifa noturna mais barata) …a cheaper night ___", ["tariff"]],
  ["completar", "(…a roupa lavada à noite pela Mrs Goñi) …Mrs Goñi's washing at ___", ["night"]],
 ],
))

L.append(dict(
 id=2124, tit="The nuclear question: weighing a divisive option", pt="A questão nuclear: vocabulário (nuclear power, a reactor, fission, radioactive waste, a decommissioning, a phase-out, low-carbon, safety record, an accident, a meltdown, long-lived waste, a geological repository, lifetime extension, small modular reactors, public acceptance) e como apresentar um tema polêmico com equilíbrio, sem tomar partido de forma agressiva (Supporters point out that… · Opponents counter that… · Both sides agree that… · Where they differ is… · It ultimately comes down to…) — o Raj e o Teodoro discordam sobre energia nuclear", es="La cuestión nuclear: vocabulario (nuclear power, a reactor, fission, radioactive waste, a decommissioning, a phase-out, low-carbon, safety record, an accident, a meltdown, long-lived waste, a geological repository, lifetime extension, small modular reactors, public acceptance) y cómo presentar un tema polémico con equilibrio, sin tomar partido de forma agresiva (Supporters point out that… · Opponents counter that… · Both sides agree that… · Where they differ is… · It ultimately comes down to…): Raj y Teodoro discrepan sobre la energía nuclear", en="The nuclear question: vocabulary (nuclear power, a reactor, fission, radioactive waste, a decommissioning, a phase-out, low-carbon, safety record, an accident, a meltdown, long-lived waste, a geological repository, lifetime extension, small modular reactors, public acceptance) and how to present a controversial topic in a balanced way, without taking sides aggressively (Supporters point out that… · Opponents counter that… · Both sides agree that… · Where they differ is… · It ultimately comes down to…) — Raj and Teodoro disagree about nuclear power",
 cenas=[dict(pt="Uma discordância", es="Un desacuerdo", en="A disagreement"), dict(pt="O que os dois lados concordam", es="En qué coinciden ambos lados", en="What both sides agree on")],
 dlg=[
  ["Raj", "If we're serious about cutting emissions, why are we closing nuclear plants? They produce huge amounts of low-carbon electricity, day and night, whatever the weather.", "Se levamos a sério cortar emissões, por que estamos fechando usinas nucleares? Elas produzem enormes quantidades de eletricidade de baixo carbono, dia e noite, faça o tempo que fizer.", "Si nos tomamos en serio recortar emisiones, ¿por qué cerramos las centrales nucleares? Producen enormes cantidades de electricidad baja en carbono, día y noche, haga el tiempo que haga."],
  ["Teodoro", "Because of the waste. It stays dangerous for thousands of years, and nobody wants it buried near them. And after Chernobyl and Fukushima, many people simply don't trust it.", "Por causa dos resíduos. Eles continuam perigosos por milhares de anos, e ninguém quer que sejam enterrados perto de si. E depois de Chernobyl e Fukushima, muitas pessoas simplesmente não confiam.", "Por los residuos. Siguen siendo peligrosos durante miles de años, y nadie quiere que los entierren cerca. Y después de Chernóbil y Fukushima, mucha gente sencillamente no se fía."],
  ["Mr Callan", "This is one of those topics where reasonable people disagree. Let's practise presenting it fairly, before you take a side. Raj, the case for.", "Esse é um daqueles temas em que pessoas razoáveis discordam. Vamos praticar apresentá-lo de forma justa, antes de vocês tomarem partido. Raj, os argumentos a favor.", "Este es uno de esos temas en los que gente razonable no está de acuerdo. Practiquemos presentarlo con justicia antes de tomar partido. Raj, los argumentos a favor."],
  ["Raj", "Supporters point out that nuclear power has very low lifecycle emissions, similar to wind. Its safety record, measured by deaths per unit of electricity, is among the best of any source. And it provides stable power that complements wind and solar.", "Os defensores apontam que a energia nuclear tem emissões muito baixas ao longo do ciclo de vida, semelhantes às do vento. O histórico de segurança, medido em mortes por unidade de eletricidade, está entre os melhores de todas as fontes. E ela fornece energia estável que complementa o vento e o sol.", "Los defensores señalan que la nuclear tiene emisiones muy bajas en todo su ciclo de vida, parecidas a las de la eólica. Su historial de seguridad, medido en muertes por unidad de electricidad, está entre los mejores de todas las fuentes. Y aporta una energía estable que complementa la eólica y la solar."],
  ["Mr Callan", "Teodoro, the case against.", "Teodoro, os argumentos contra.", "Teodoro, los argumentos en contra."],
  ["Teodoro", "Opponents counter that new plants are extremely expensive and often years late and over budget. There's still no permanent solution for high-level waste in most countries. And money spent on new reactors could build more renewables faster.", "Os opositores rebatem que novas usinas são extremamente caras e muitas vezes atrasam anos e estouram o orçamento. Ainda não há solução definitiva para os resíduos de alta atividade na maioria dos países. E o dinheiro gasto em novos reatores poderia construir mais renováveis mais rapidamente.", "Los detractores replican que las centrales nuevas son carísimas y a menudo se retrasan años y se salen del presupuesto. Todavía no hay una solución definitiva para los residuos de alta actividad en la mayoría de los países. Y el dinero que se gasta en reactores nuevos podría construir más renovables más deprisa."],
  ["Amaia", "And what do both sides agree on? That's where mediation starts.", "E em que os dois lados concordam? É aí que a mediação começa.", "¿Y en qué coinciden ambos lados? Ahí empieza la mediación."],
  ["Raj", "Both sides agree that we need to cut emissions quickly and that safety must come first. Where they differ is on cost, speed and how much risk is acceptable.", "Os dois lados concordam que precisamos cortar emissões rapidamente e que a segurança deve vir em primeiro lugar. Onde eles divergem é no custo, na velocidade e em quanto risco é aceitável.", "Ambos lados coinciden en que hay que recortar emisiones deprisa y en que la seguridad es lo primero. En lo que difieren es en el coste, la rapidez y cuánto riesgo es aceptable."],
 ],
 cena2=[
  ["Pau", "And there's a middle position: not building new plants, but keeping existing safe ones running longer while renewables and storage grow. Several countries have debated exactly that.", "E há uma posição intermediária: não construir novas usinas, mas manter as atuais que são seguras funcionando por mais tempo enquanto as renováveis e o armazenamento crescem. Vários países debateram exatamente isso.", "Y hay una postura intermedia: no construir centrales nuevas, pero mantener más tiempo en funcionamiento las existentes que son seguras mientras crecen las renovables y el almacenamiento. Varios países han debatido exactamente eso."],
  ["Teodoro", "I can live with that. It ultimately comes down to timing.", "Consigo aceitar isso. No fim, tudo se resume ao momento certo.", "Eso lo puedo aceptar. Al final, todo se reduce a los plazos."],
  ["Raj", "Agreed. We still disagree about new plants, but at least we disagree about the same facts.", "De acordo. Ainda discordamos sobre novas usinas, mas pelo menos discordamos sobre os mesmos fatos.", "De acuerdo. Seguimos sin estar de acuerdo sobre las centrales nuevas, pero al menos discrepamos sobre los mismos datos."],
  ["Mrs Goñi", "In 1986, after Chernobyl, my sister refused to eat mushrooms for a year. She never ate them again, actually. She said they looked suspicious.", "Em 1986, depois de Chernobyl, a minha irmã se recusou a comer cogumelos por um ano. Na verdade, nunca mais comeu. Dizia que eles tinham cara de suspeitos.", "En 1986, después de Chernóbil, mi hermana se negó a comer setas durante un año. En realidad, no volvió a comerlas nunca. Decía que tenían pinta sospechosa."],
 ],
 voc=[
  ["nuclear plant", "usina nuclear", "central nuclear", "a power station using nuclear reactions"],
  ["low-carbon", "de baixo carbono", "bajo en carbono", "producing few greenhouse gases"],
  ["waste", "resíduos", "residuos", "unwanted material left after a process"],
  ["bury", "enterrar", "enterrar", "put under the ground"],
  ["trust", "confiar", "fiarse", "believe something is safe or reliable"],
  ["take a side", "tomar partido", "tomar partido", "support one position in a disagreement"],
  ["lifecycle emissions", "emissões ao longo do ciclo de vida", "emisiones en el ciclo de vida", "all emissions from building to dismantling"],
  ["safety record", "histórico de segurança", "historial de seguridad", "the past performance in terms of safety"],
  ["complement", "complementar", "complementar", "add to something to make it better"],
  ["counter", "rebater", "replicar", "reply to an argument with another"],
  ["over budget", "acima do orçamento", "por encima del presupuesto", "costing more than planned"],
  ["high-level waste", "resíduos de alta atividade", "residuos de alta actividad", "the most radioactive waste"],
  ["reactor", "reator", "reactor", "the part of a nuclear plant where energy is produced"],
  ["acceptable", "aceitável", "aceptable", "good enough to be allowed"],
  ["come down to", "resumir-se a", "reducirse a", "depend mainly on"],
  ["mushroom", "cogumelo", "seta", "a fungus, some types of which can be eaten"],
 ],
 gram=dict(
  pt="<b>Apresentar os dois lados com equilíbrio</b><br>• <i>Supporters point out that…</i> · <i>Proponents argue that…</i><br>• <i>Opponents counter that…</i> · <i>Critics warn that…</i>" + HR +
     "<b>Encontrar o terreno comum</b><br>• <i>Both sides agree that…</i> · <i>Where they differ is on…</i><br>• <i>There's also a middle position: …</i>" + HR +
     "<b>Concluir sem agressividade</b><br>• <i>It ultimately comes down to…</i> · <i>I can live with that.</i><br>• <i>We still disagree about…, but at least we disagree about the same facts.</i>" + HR +
     "<b>Medir com precisão</b><br>• <i>measured by deaths per unit of electricity</i> · <i>similar to…</i> · <i>among the best of any source</i>",
  es="<b>Presentar los dos lados con equilibrio</b><br>• <i>Supporters point out that…</i> · <i>Proponents argue that…</i><br>• <i>Opponents counter that…</i> · <i>Critics warn that…</i>" + HR +
     "<b>Encontrar terreno común</b><br>• <i>Both sides agree that…</i> · <i>Where they differ is on…</i><br>• <i>There's also a middle position: …</i>" + HR +
     "<b>Concluir sin agresividad</b><br>• <i>It ultimately comes down to…</i> · <i>I can live with that.</i><br>• <i>We still disagree about…, but at least we disagree about the same facts.</i>" + HR +
     "<b>Medir con precisión</b><br>• <i>measured by deaths per unit of electricity</i> · <i>similar to…</i> · <i>among the best of any source</i>",
  en="<i>Supporters point out that… · Opponents counter that…</i>" + HR +
     "<i>Both sides agree that… · Where they differ is on… · a middle position</i>" + HR +
     "<i>It ultimately comes down to… · We disagree about the same facts</i>" + HR +
     "<i>measured by… · among the best of any source</i>",
 ),
 leitura=dict(
  tit="A divisive technology",
  texto="Few energy technologies provoke as much debate as nuclear power. Nuclear plants generate electricity using heat from nuclear fission, the splitting of uranium atoms, and produce very low greenhouse gas emissions during operation. Assessments by the Intergovernmental Panel on Climate Change and other bodies have found that the lifecycle emissions of nuclear electricity, including construction, fuel and decommissioning, are comparable to those of wind power and among the lowest of any source.\n\nSupporters emphasise these low emissions and the ability of nuclear plants to produce large amounts of electricity continuously, regardless of the weather. They also point to studies comparing deaths per unit of electricity produced, which have found that nuclear power, including major accidents, has caused far fewer deaths than coal, oil or gas, largely because of air pollution from fossil fuels. Some countries, including France, generate most of their electricity from nuclear power.\n\nCritics highlight several concerns. Major accidents, such as Chernobyl in 1986 and Fukushima Daiichi in 2011, caused the evacuation of large areas and had lasting social and economic consequences, even though the number of deaths directly attributed to radiation at Fukushima has been very small. High-level radioactive waste remains hazardous for thousands of years, and only a few countries, notably Finland, have made substantial progress towards permanent deep geological repositories. Many recent nuclear construction projects in Europe and North America have experienced major delays and cost overruns, leading critics to argue that renewable energy offers a faster and cheaper way to reduce emissions.\n\nCountries have taken very different approaches. Germany completed a phase-out of nuclear power in 2023. Spain has planned to close its nuclear plants gradually over the following decade or so, although the timetable has been the subject of continuing political debate. Other countries, including France and the United Kingdom, have announced plans to build new reactors, and there is growing interest in small modular reactors, a newer design intended to be cheaper and faster to build, though the technology has yet to be deployed widely.\n\nFor many analysts, the central questions are less about whether nuclear power is good or bad in general than about specific trade-offs: the cost and speed of new construction compared with alternatives, the value of existing plants in providing stable low-carbon power, and how societies weigh rare but severe risks against everyday ones.",
  perguntas=[
   ["How do the lifecycle emissions of nuclear electricity compare with wind?", "They are comparable.", ["They are comparable.", "They are much higher.", "Nuclear produces no emissions at all."]],
   ["Why has nuclear power caused far fewer deaths than fossil fuels per unit of electricity?", "largely because of air pollution from fossil fuels", ["largely because of air pollution from fossil fuels", "because nuclear plants are small", "because there have never been accidents"]],
   ["Which country has made substantial progress towards a permanent geological repository?", "Finland", ["Finland", "Spain", "Germany"]],
   ["What did Germany complete in 2023?", "a phase-out of nuclear power", ["a phase-out of nuclear power", "a new reactor", "a geological repository"]],
   ["What are small modular reactors intended to be?", "cheaper and faster to build", ["cheaper and faster to build", "larger than existing reactors", "powered by wind"]],
  ],
  glossario=[["fission", "fissão", "fisión", "the splitting of an atom"], ["decommissioning", "desativação", "desmantelamiento", "closing and dismantling a plant"], ["evacuation", "evacuação", "evacuación", "moving people away from danger"], ["hazardous", "perigoso", "peligroso", "dangerous"], ["cost overrun", "estouro de orçamento", "sobrecoste", "spending more than planned"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva (cerca de 150 palavras) uma apresentação equilibrada de um tema polêmico ligado à energia, à tecnologia ou ao meio ambiente no seu país (por exemplo, usinas hidrelétricas na Amazônia, exploração de petróleo, carros elétricos, transgênicos): argumentos dos defensores, dos opositores, o que os dois lados concordam, onde divergem, uma posição intermediária e uma conclusão cautelosa. Use pelo menos oito expressões da lição.",
   es="Escribe (unas 150 palabras) una presentación equilibrada de un tema polémico relacionado con la energía, la tecnología o el medio ambiente en tu país (por ejemplo, grandes presas, la explotación de petróleo, los coches eléctricos, los transgénicos): argumentos de los defensores, de los detractores, en qué coinciden ambos lados, en qué difieren, una postura intermedia y una conclusión prudente. Usa al menos ocho expresiones de la lección.",
   en="Write (about 150 words) a balanced presentation of a controversial topic connected with energy, technology or the environment in your country (for example, dams in the Amazon, oil exploration, electric cars, GM crops): supporters' arguments, opponents' arguments, what both sides agree on, where they differ, a middle position and a cautious conclusion. Use at least eight expressions from the lesson."),
  min=150, usar=["Supporters point out that", "Opponents counter that", "Both sides agree that", "Where they differ is", "middle position", "It ultimately comes down to", "low-carbon", "over budget"],
  modelo="Few energy projects in Brazil have been as controversial as large hydroelectric dams in the Amazon, such as Belo Monte on the Xingu River. Supporters point out that hydroelectric power is a low-carbon source that already provides most of the country's electricity, and that Brazil's growing population needs reliable energy. Opponents counter that these dams flood large areas of forest, force indigenous and riverside communities to move and damage fisheries. They also note that some projects have gone far over budget and produce much less electricity in the dry season than promised. Both sides agree that Brazil needs clean energy and that local communities must be respected. Where they differ is on whether these benefits justify the social and environmental costs. There is also a middle position: modernising existing dams and investing more in wind and solar in the north-east, rather than building new dams in the Amazon. It ultimately comes down to which costs a society is willing to accept, and who pays them.",
  dicas=dict(pt="Few… in… have been as controversial as…, such as… · Supporters point out that… is a low-carbon source that…, and that… · Opponents counter that… They also note that… have gone far over budget and… · Both sides agree that… and that… · Where they differ is on whether… · There is also a middle position: …, rather than… · It ultimately comes down to…, and who…", es="Few… in… have been as controversial as…, such as… · Supporters point out that… is a low-carbon source that…, and that… · Opponents counter that… They also note that… have gone far over budget and… · Both sides agree that… and that… · Where they differ is on whether… · There is also a middle position: …, rather than… · It ultimately comes down to…, and who…", en="Few… in… have been as controversial as…, such as… · Supporters point out that… is a low-carbon source that…, and that… · Opponents counter that… They also note that… have gone far over budget and… · Both sides agree that… and that… · Where they differ is on whether… · There is also a middle position: …, rather than… · It ultimately comes down to…, and who…"),
 ),
 ex=[
  ["Why are we closing nuclear ___?", "plants", ["plants", "planets", "plans"]],
  ["Huge amounts of ___ electricity.", "low-carbon", ["low-carbon", "low-calorie", "low-cost's"]],
  ["Teodoro's main objection is radioactive ___.", "waste", ["waste", "waist", "west"]],
  ["Nobody wants it ___ near them.", "buried", ["buried", "burned", "berried"]],
  ["Many people simply don't ___ it.", "trust", ["trust", "thrust", "truss"]],
  ["Let's practise presenting it fairly, before you take a ___.", "side", ["side", "seed", "sigh"]],
  ["Very low ___ emissions.", "lifecycle", ["lifecycle", "lifestyle", "lifetime's"]],
  ["Its safety ___ is among the best.", "record", ["record", "recorder", "regard"]],
  ["Stable power that ___ wind and solar.", "complements", ["complements", "compliments", "completes"]],
  ["Opponents ___ that new plants are expensive.", "counter", ["counter", "encounter", "counsel"]],
  ["Often years late and over ___.", "budget", ["budget", "budgie", "bucket"]],
  ["It ultimately comes ___ to timing.", "down", ["down", "up", "out"]],
 ],
 ex2=[
  ["The splitting of uranium atoms: nuclear ___.", "fission", ["fission", "fusion", "fiction"]],
  ["Construction, fuel and ___.", "decommissioning", ["decommissioning", "decomposing", "recommissioning"]],
  ["The ___ of large areas.", "evacuation", ["evacuation", "evaluation", "excavation"]],
  ["Waste remains ___ for thousands of years.", "hazardous", ["hazardous", "harmonious", "hazy"]],
  ["Major delays and cost ___.", "overruns", ["overruns", "overturns", "overtones"]],
  ["Put under the ground: ___.", "bury", ["bury", "berry", "blurry"]],
  ["Support one position: take a ___.", "side", ["side", "seat", "step"]],
  ["Costing more than planned: over ___.", "budget", ["budget", "board", "bridge"]],
 ],
 falar=[
  ["Why are we closing nuclear plants?", "Por que estamos fechando usinas nucleares?", "¿Por qué cerramos las centrales nucleares?"],
  ["Because of the waste.", "Por causa dos resíduos.", "Por los residuos."],
  ["Reasonable people disagree.", "Pessoas razoáveis discordam.", "Gente razonable no está de acuerdo."],
  ["Raj, the case for.", "Raj, os argumentos a favor.", "Raj, los argumentos a favor."],
  ["Teodoro, the case against.", "Teodoro, os argumentos contra.", "Teodoro, los argumentos en contra."],
  ["That's where mediation starts.", "É aí que a mediação começa.", "Ahí empieza la mediación."],
  ["Safety must come first.", "A segurança deve vir em primeiro lugar.", "La seguridad es lo primero."],
  ["I can live with that.", "Consigo aceitar isso.", "Eso lo puedo aceptar."],
  ["At least we disagree about the same facts.", "Pelo menos discordamos sobre os mesmos fatos.", "Al menos discrepamos sobre los mismos datos."],
  ["She said they looked suspicious.", "Dizia que eles tinham cara de suspeitos.", "Decía que tenían pinta sospechosa."],
 ],
 trans=[
  ["neg", "There is a permanent solution for high-level waste in most countries.", ["There isn't a permanent solution for high-level waste in most countries.", "There is no permanent solution for high-level waste in most countries."]],
  ["perg", "Nuclear power has low lifecycle emissions.", ["Does nuclear power have low lifecycle emissions?"]],
  ["sujeito", "The plant produces low-carbon electricity.", ["The plants produce low-carbon electricity."], "The plants"],
  ["corrigir", "Supporters point out what nuclear power has low emissions.", ["Supporters point out that nuclear power has low emissions."]],
  ["corrigir", "Both sides agree in that safety must come first.", ["Both sides agree that safety must come first."]],
  ["corrigir", "Where they differ is in cost and speed.", ["Where they differ is on cost and speed."]],
  ["corrigir", "It ultimately comes down timing.", ["It ultimately comes down to timing."]],
  ["completar", "(…os cogumelos da irmã da Mrs Goñi) …the mushrooms of Mrs Goñi's ___", ["sister"]],
  ["completar", "(…a posição intermediária do Pau) …Pau's middle ___", ["position"]],
  ["completar", "(…os argumentos a favor do Raj) …Raj's case ___", ["for"]],
 ],
))

L.append(dict(
 id=2125, tit="Too cold to pay: energy poverty and a fair transition", pt="Pobreza energética e transição justa: vocabulário (energy poverty, fuel poverty, an energy bill, to fall behind on payments, a social tariff, to be cut off, insulation, draughty, damp, a just transition, regressive, progressive, a subsidy, to bear the cost, the most vulnerable) e como argumentar sobre justiça social com dados e empatia (It is unacceptable that… · …are disproportionately affected · Those least able to pay… · The burden falls on… · A fair transition would ensure that…) — a vizinha da Mrs Goñi que passa frio", es="Pobreza energética y transición justa: vocabulario (energy poverty, fuel poverty, an energy bill, to fall behind on payments, a social tariff, to be cut off, insulation, draughty, damp, a just transition, regressive, progressive, a subsidy, to bear the cost, the most vulnerable) y cómo argumentar sobre justicia social con datos y empatía (It is unacceptable that… · …are disproportionately affected · Those least able to pay… · The burden falls on… · A fair transition would ensure that…): la vecina de Mrs Goñi que pasa frío", en="Energy poverty and a fair transition: vocabulary (energy poverty, fuel poverty, an energy bill, to fall behind on payments, a social tariff, to be cut off, insulation, draughty, damp, a just transition, regressive, progressive, a subsidy, to bear the cost, the most vulnerable) and how to argue about social fairness with data and empathy (It is unacceptable that… · …are disproportionately affected · Those least able to pay… · The burden falls on… · A fair transition would ensure that…) — Mrs Goñi's neighbour who lives in the cold",
 cenas=[dict(pt="A vizinha", es="La vecina", en="The neighbour"), dict(pt="Quem paga?", es="¿Quién paga?", en="Who pays?")],
 dlg=[
  ["Mrs Goñi", "I want to talk about something. My neighbour, Maritxu, is eighty-one. Last week I found her sitting in her kitchen in her coat. She hadn't put the heating on for three days because she's afraid of the bill.", "Quero falar de uma coisa. A minha vizinha, a Maritxu, tem oitenta e um anos. Na semana passada, encontrei-a sentada na cozinha de casaco. Ela não ligava o aquecimento havia três dias porque tem medo da conta.", "Quiero hablar de algo. Mi vecina, Maritxu, tiene ochenta y un años. La semana pasada me la encontré sentada en la cocina con el abrigo puesto. Llevaba tres días sin poner la calefacción porque le da miedo la factura."],
  ["Amaia", "That's energy poverty. When a household can't afford to keep warm enough, or has to choose between heating and other essentials like food or medicine.", "Isso é pobreza energética. Quando uma casa não tem como se manter aquecida o suficiente, ou tem de escolher entre o aquecimento e outras coisas essenciais, como comida ou remédios.", "Eso es pobreza energética. Cuando un hogar no puede permitirse mantenerse lo bastante caliente, o tiene que elegir entre la calefacción y otras cosas básicas como la comida o las medicinas."],
  ["Pau", "And her house is from the 1950s, with no insulation, single-glazed windows and draughts everywhere. She's paying to heat the street.", "E a casa dela é dos anos cinquenta, sem isolamento, com janelas de vidro simples e correntes de ar por todo lado. Ela está pagando para aquecer a rua.", "Y su casa es de los años cincuenta, sin aislamiento, con ventanas de cristal simple y corrientes por todas partes. Está pagando por calentar la calle."],
  ["Teodoro", "Isn't there a social tariff for people like her?", "Não existe uma tarifa social para pessoas como ela?", "¿No hay un bono social para gente como ella?"],
  ["Gorka", "In Spain, there's the bono social, a discount on electricity bills for vulnerable households. In my office, we see the paperwork, and many people who qualify never apply. The forms are complicated, and some people are too proud to ask.", "Na Espanha, existe o bono social, um desconto na conta de luz para famílias vulneráveis. No meu escritório, vemos a papelada, e muita gente que tem direito nunca pede. Os formulários são complicados, e algumas pessoas têm orgulho demais para pedir.", "En España existe el bono social, un descuento en la factura de la luz para hogares vulnerables. En mi oficina vemos el papeleo, y mucha gente que tiene derecho no lo pide nunca. Los formularios son complicados y algunas personas son demasiado orgullosas para pedirlo."],
  ["Teodoro", "This is my worry about the whole transition. If the costs fall on bills, the burden falls on those least able to pay. Rich people install solar panels and heat pumps; people like Maritxu pay more for the grid.", "Essa é a minha preocupação com toda a transição. Se os custos recaírem sobre as contas, o peso cai sobre quem tem menos condições de pagar. Os ricos instalam painéis solares e bombas de calor; pessoas como a Maritxu pagam mais pela rede.", "Esa es mi preocupación con toda la transición. Si los costes recaen en las facturas, la carga recae en quienes menos pueden pagar. Los ricos se ponen placas y bombas de calor; gente como Maritxu paga más por la red."],
  ["Raj", "That's the idea of a just transition: making sure the move to clean energy doesn't leave the most vulnerable behind. Older people, low-income families and tenants are disproportionately affected.", "Essa é a ideia de uma transição justa: garantir que a passagem para a energia limpa não deixe os mais vulneráveis para trás. Os idosos, as famílias de baixa renda e os inquilinos são desproporcionalmente afetados.", "Esa es la idea de la transición justa: asegurarse de que el paso a la energía limpia no deje atrás a los más vulnerables. Las personas mayores, las familias con pocos ingresos y los inquilinos se ven afectados de forma desproporcionada."],
  ["Lucía", "It's unacceptable that an eighty-one-year-old woman sits in a coat in her own kitchen in one of the richest regions of Spain.", "É inaceitável que uma senhora de oitenta e um anos fique sentada de casaco na própria cozinha numa das regiões mais ricas da Espanha.", "Es inaceptable que una mujer de ochenta y un años esté sentada con abrigo en su propia cocina en una de las regiones más ricas de España."],
 ],
 cena2=[
  ["Iratxe", "So what can we actually do, here, this month?", "Então o que podemos realmente fazer, aqui, este mês?", "Entonces, ¿qué podemos hacer de verdad, aquí, este mes?"],
  ["Gorka", "I'll help Maritxu fill in the bono social form. Tomorrow. And anyone else in the village who needs it. I know the paperwork better than anyone.", "Vou ajudar a Maritxu a preencher o formulário do bono social. Amanhã. E qualquer outra pessoa da aldeia que precise. Conheço a papelada melhor do que ninguém.", "Ayudaré a Maritxu a rellenar el formulario del bono social. Mañana. Y a cualquiera del pueblo que lo necesite. Conozco el papeleo mejor que nadie."],
  ["Pau", "And I'll ask the council whether part of the climate plan can fund insulation for older houses. A fair transition would ensure that the people who need help most get it first.", "E vou perguntar à câmara se parte do plano climático pode financiar o isolamento de casas antigas. Uma transição justa garantiria que quem mais precisa de ajuda a receba primeiro.", "Y yo preguntaré al ayuntamiento si parte del plan climático puede financiar el aislamiento de las casas antiguas. Una transición justa garantizaría que quienes más ayuda necesitan la reciban primero."],
  ["Mrs Goñi", "Thank you. Maritxu will say she doesn't need help. Ignore her. She also said that in 1956, when her house was full of water.", "Obrigada. A Maritxu vai dizer que não precisa de ajuda. Não liguem. Ela também disse isso em 1956, quando a casa dela estava cheia de água.", "Gracias. Maritxu dirá que no necesita ayuda. No le hagáis caso. También lo dijo en 1956, cuando tenía la casa llena de agua."],
 ],
 voc=[
  ["put the heating on", "ligar o aquecimento", "poner la calefacción", "start heating the house"],
  ["energy poverty", "pobreza energética", "pobreza energética", "being unable to afford enough energy"],
  ["afford", "ter condições de pagar", "permitirse", "have enough money for"],
  ["essentials", "coisas essenciais", "cosas básicas", "things you need to live"],
  ["insulation", "isolamento", "aislamiento", "material that keeps heat in"],
  ["single-glazed", "de vidro simples", "de cristal simple", "with only one layer of glass"],
  ["draught", "corrente de ar", "corriente de aire", "cold air coming into a room"],
  ["social tariff", "tarifa social", "bono social", "a cheaper price for vulnerable people"],
  ["paperwork", "papelada", "papeleo", "official forms and documents"],
  ["qualify", "ter direito", "tener derecho", "meet the conditions for something"],
  ["proud", "orgulhoso", "orgulloso", "not wanting to ask others for help"],
  ["burden", "peso, ônus", "carga", "a heavy responsibility or cost"],
  ["heat pump", "bomba de calor", "bomba de calor", "an efficient electric heating system"],
  ["just transition", "transição justa", "transición justa", "a fair move to clean energy"],
  ["disproportionately", "desproporcionalmente", "de forma desproporcionada", "to a greater degree than others"],
  ["tenant", "inquilino", "inquilino", "a person who rents a home"],
 ],
 gram=dict(
  pt="<b>Argumentar sobre justiça social</b><br>• <i>It is unacceptable that…</i> (indignação formal)<br>• <i>…are disproportionately affected.</i> · <i>Those least able to pay…</i><br>• <i>The burden falls on…</i> · <i>…leave the most vulnerable behind</i>" + HR +
     "<b>Propor com o condicional</b><br>• <i>A fair transition would ensure that…</i> · <i>If the costs fall on bills, the burden falls on…</i>" + HR +
     "<b>Passado perfeito contínuo para situações prolongadas</b><br>• <i>She hadn't put the heating on for three days.</i>" + HR +
     "<b>Ação concreta</b><br>• <i>So what can we actually do, here, this month?</i> · <i>I'll help… fill in…</i> · <i>I'll ask the council whether…</i>",
  es="<b>Argumentar sobre justicia social</b><br>• <i>It is unacceptable that…</i> (indignación formal)<br>• <i>…are disproportionately affected.</i> · <i>Those least able to pay…</i><br>• <i>The burden falls on…</i> · <i>…leave the most vulnerable behind</i>" + HR +
     "<b>Proponer con el condicional</b><br>• <i>A fair transition would ensure that…</i> · <i>If the costs fall on bills, the burden falls on…</i>" + HR +
     "<b>Pluscuamperfecto para situaciones prolongadas</b><br>• <i>She hadn't put the heating on for three days.</i>" + HR +
     "<b>Acción concreta</b><br>• <i>So what can we actually do, here, this month?</i> · <i>I'll help… fill in…</i> · <i>I'll ask the council whether…</i>",
  en="<i>It is unacceptable that… · disproportionately affected · Those least able to pay · The burden falls on…</i>" + HR +
     "<i>A fair transition would ensure that…</i>" + HR +
     "<i>She hadn't put the heating on for three days</i>" + HR +
     "<i>What can we actually do? · I'll help… · I'll ask… whether…</i>",
 ),
 leitura=dict(
  tit="Cold homes in a warming world",
  texto="Energy poverty, also called fuel poverty, refers to a situation in which a household is unable to access sufficient energy services, such as heating, cooling and lighting, at an affordable cost. It is generally understood to result from a combination of three factors: low household income, high energy prices and poor energy efficiency in homes. Measuring it is complex, and different countries use different indicators, such as the share of income spent on energy or whether people report being unable to keep their homes adequately warm.\n\nAccording to surveys conducted by the European Union's statistical office, a significant minority of people in the EU report being unable to keep their homes adequately warm, and the proportion rose noticeably during the energy price crisis that followed Russia's invasion of Ukraine in 2022. Southern European countries, despite their milder climates, have often recorded relatively high levels, partly because many homes were not designed for cold weather and lack insulation and efficient heating.\n\nThe health consequences can be serious. Research has linked cold, damp homes to respiratory and cardiovascular problems, particularly among older people, and to poorer mental health. In some countries, excess deaths during winter have been partly attributed to cold housing. Increasingly, researchers also emphasise summer energy poverty: the inability to keep homes cool during heatwaves, which poses risks to vulnerable people as temperatures rise.\n\nPolicy responses include social tariffs, which provide discounts on energy bills for eligible households, protections against disconnection during winter, and programmes to improve the energy efficiency of homes through insulation, better windows and modern heating systems. In Spain, the bono social provides discounts on electricity bills for vulnerable consumers who meet certain criteria. Studies of such schemes in several countries have found that many eligible households do not apply, often because of complex procedures, lack of information or reluctance to ask for help.\n\nThe concept of a just transition, originally developed by trade unions concerned about workers in fossil-fuel industries, has broadened to include fairness for consumers. Analysts warn that if the costs of decarbonisation are recovered mainly through energy bills, they may fall most heavily on low-income households, which spend a larger share of their income on energy. Many therefore argue for targeted support, prioritising energy efficiency improvements for the homes of those most at risk.",
  perguntas=[
   ["What three factors generally cause energy poverty?", "low income, high energy prices and poor energy efficiency", ["low income, high energy prices and poor energy efficiency", "cold weather, large houses and many children", "bad luck, debt and laziness"]],
   ["Why have southern European countries often recorded relatively high levels?", "Many homes lack insulation and efficient heating.", ["Many homes lack insulation and efficient heating.", "Their climates are very cold.", "Energy is free there."]],
   ["What is summer energy poverty?", "the inability to keep homes cool during heatwaves", ["the inability to keep homes cool during heatwaves", "spending too much on holidays", "high prices in July"]],
   ["Why do many eligible households not apply for support?", "complex procedures, lack of information or reluctance to ask", ["complex procedures, lack of information or reluctance to ask", "the support is too generous", "they are not eligible"]],
   ["Who originally developed the concept of a just transition?", "trade unions concerned about fossil-fuel workers", ["trade unions concerned about fossil-fuel workers", "energy companies", "the IPCC"]],
  ],
  glossario=[["affordable", "acessível (preço)", "asequible", "cheap enough to pay for"], ["respiratory", "respiratório", "respiratorio", "relating to breathing"], ["eligible", "elegível, com direito", "con derecho", "meeting the conditions to receive something"], ["disconnection", "corte (de fornecimento)", "corte de suministro", "stopping a supply of energy"], ["decarbonisation", "descarbonização", "descarbonización", "reducing carbon emissions"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva (cerca de 150 palavras) um texto de opinião sobre uma injustiça social ligada a um serviço básico na sua região (energia, água, transporte, internet, moradia): descreva um caso concreto, explique quem é desproporcionalmente afetado, por que o peso recai sobre quem menos pode pagar, e proponha duas ações concretas. Use pelo menos oito expressões da lição.",
   es="Escribe (unas 150 palabras) un texto de opinión sobre una injusticia social relacionada con un servicio básico en tu región (energía, agua, transporte, internet, vivienda): describe un caso concreto, explica quién se ve afectado de forma desproporcionada, por qué la carga recae en quienes menos pueden pagar y propón dos acciones concretas. Usa al menos ocho expresiones de la lección.",
   en="Write (about 150 words) an opinion text on a social injustice connected with a basic service in your region (energy, water, transport, internet, housing): describe a specific case, explain who is disproportionately affected, why the burden falls on those least able to pay, and propose two concrete actions. Use at least eight expressions from the lesson."),
  min=150, usar=["It is unacceptable that", "disproportionately affected", "those least able to pay", "The burden falls on", "social tariff", "qualify", "A fair", "would ensure that"],
  modelo="Last summer, my aunt, who lives in a small flat on the outskirts of Recife, spent several nights sleeping on the floor of her balcony because her bedroom was too hot. She has a fan, but she was afraid to use it all night because of the electricity bill. It is unacceptable that, in one of the sunniest regions of the world, older people cannot afford to keep cool. Retired people, low-income families and tenants in poorly built flats are disproportionately affected, because their homes absorb heat and they have little money to adapt them. When electricity prices rise, the burden falls on those least able to pay. Brazil has a social tariff for electricity, but many families who qualify do not know about it. First, I would ask the city to visit older residents and help them apply. Second, a fair housing policy would ensure that new public housing is designed to stay cool without air conditioning.",
  dicas=dict(pt="Last…, my…, who lives in…, spent… because… · It is unacceptable that, in…, … cannot afford to… · …, … and… are disproportionately affected, because… · When… rise, the burden falls on those least able to pay · … has a social tariff for…, but many families who qualify… · First, I would ask… to… · Second, a fair… policy would ensure that…", es="Last…, my…, who lives in…, spent… because… · It is unacceptable that, in…, … cannot afford to… · …, … and… are disproportionately affected, because… · When… rise, the burden falls on those least able to pay · … has a social tariff for…, but many families who qualify… · First, I would ask… to… · Second, a fair… policy would ensure that…", en="Last…, my…, who lives in…, spent… because… · It is unacceptable that, in…, … cannot afford to… · …, … and… are disproportionately affected, because… · When… rise, the burden falls on those least able to pay · … has a social tariff for…, but many families who qualify… · First, I would ask… to… · Second, a fair… policy would ensure that…"),
 ),
 ex=[
  ["She hadn't put the ___ on for three days.", "heating", ["heating", "heading", "hearing"]],
  ["She's afraid of the ___.", "bill", ["bill", "bell", "ball"]],
  ["A household can't ___ to keep warm enough.", "afford", ["afford", "effort", "affect"]],
  ["Other ___ like food or medicine.", "essentials", ["essentials", "essences", "existentials"]],
  ["With no ___.", "insulation", ["insulation", "installation", "insulin"]],
  ["___ windows.", "Single-glazed", ["Single-glazed", "Single-minded", "Single-handed"]],
  ["___ everywhere.", "Draughts", ["Draughts", "Droughts", "Drafts's"]],
  ["Many people who ___ never apply.", "qualify", ["qualify", "quantify", "quality"]],
  ["Some people are too ___ to ask.", "proud", ["proud", "prowl", "prude"]],
  ["The ___ falls on those least able to pay.", "burden", ["burden", "border", "burrow"]],
  ["___ affected.", "Disproportionately", ["Disproportionately", "Disappointingly", "Dispassionately"]],
  ["Older people and ___ are affected.", "tenants", ["tenants", "tenets", "tentacles"]],
 ],
 ex2=[
  ["Energy services at an ___ cost.", "affordable", ["affordable", "adorable", "avoidable"]],
  ["___ and cardiovascular problems.", "Respiratory", ["Respiratory", "Repertory", "Reparatory"]],
  ["Discounts for ___ households.", "eligible", ["eligible", "illegible", "legible"]],
  ["Protections against ___ during winter.", "disconnection", ["disconnection", "discontent", "disinfection"]],
  ["The costs of ___.", "decarbonisation", ["decarbonisation", "decaffeination", "decentralisation"]],
  ["Official forms and documents: ___.", "paperwork", ["paperwork", "paperback", "framework"]],
  ["Someone who rents a flat from a landlord is a ___.", "tenant", ["tenant", "tenor", "tennant's"]],
  ["Material that keeps heat in: ___.", "insulation", ["insulation", "isolation", "inflation"]],
 ],
 falar=[
  ["I want to talk about something.", "Quero falar de uma coisa.", "Quiero hablar de algo."],
  ["She's afraid of the bill.", "Ela tem medo da conta.", "Le da miedo la factura."],
  ["That's energy poverty.", "Isso é pobreza energética.", "Eso es pobreza energética."],
  ["She's paying to heat the street.", "Ela está pagando para aquecer a rua.", "Está pagando por calentar la calle."],
  ["Isn't there a social tariff for people like her?", "Não existe uma tarifa social para pessoas como ela?", "¿No hay un bono social para gente como ella?"],
  ["The forms are complicated.", "Os formulários são complicados.", "Los formularios son complicados."],
  ["This is my worry about the whole transition.", "Essa é a minha preocupação com toda a transição.", "Esa es mi preocupación con toda la transición."],
  ["So what can we actually do, here, this month?", "Então o que podemos realmente fazer, aqui, este mês?", "Entonces, ¿qué podemos hacer de verdad, aquí, este mes?"],
  ["I know the paperwork better than anyone.", "Conheço a papelada melhor do que ninguém.", "Conozco el papeleo mejor que nadie."],
  ["Ignore her.", "Não liguem.", "No le hagáis caso."],
 ],
 trans=[
  ["neg", "Maritxu put the heating on.", ["Maritxu didn't put the heating on.", "Maritxu did not put the heating on."]],
  ["perg", "Many people who qualify apply for the social tariff.", ["Do many people who qualify apply for the social tariff?"]],
  ["sujeito", "The tenant is disproportionately affected.", ["The tenants are disproportionately affected."], "The tenants"],
  ["corrigir", "It is unacceptable what an old woman sits in a coat in her kitchen.", ["It is unacceptable that an old woman sits in a coat in her kitchen."]],
  ["corrigir", "She hasn't put the heating on for three days when I found her.", ["She hadn't put the heating on for three days when I found her."]],
  ["corrigir", "The burden falls to those least able to pay.", ["The burden falls on those least able to pay."]],
  ["corrigir", "A fair transition would ensure what the vulnerable get help first.", ["A fair transition would ensure that the vulnerable get help first."]],
  ["completar", "(…a vizinha da Mrs Goñi) …Mrs Goñi's ___", ["neighbour"]],
  ["completar", "(…o formulário do bono social) …the bono social ___", ["form"]],
  ["completar", "(…o isolamento das casas antigas) …insulation for older ___", ["houses"]],
 ],
))

ES = {
 "…os aerogeradores do monte do Perdón": "…los molinos de la sierra del Perdón",
 "…a consulta pública da câmara": "…la consulta pública del ayuntamiento",
 "…os doze novos aerogeradores": "…los doce molinos nuevos",
 "…a janela da cozinha do tio": "…la ventana de la cocina del tío",
 "…a fazenda perto do rio": "…la granja junto al río",
 "…a segunda reunião com a empresa": "…una segunda reunión con la empresa",
 "…a câmara frigorífica da cooperativa": "…la cámara frigorífica de la cooperativa",
 "…a tarifa noturna mais barata": "…una tarifa nocturna más barata",
 "…a roupa lavada à noite pela Mrs Goñi": "…la colada nocturna de Mrs Goñi",
 "…os cogumelos da irmã da Mrs Goñi": "…las setas de la hermana de Mrs Goñi",
 "…a posição intermediária do Pau": "…la postura intermedia de Pau",
 "…os argumentos a favor do Raj": "…los argumentos a favor de Raj",
 "…a vizinha da Mrs Goñi": "…la vecina de Mrs Goñi",
 "…o formulário do bono social": "…el formulario del bono social",
 "…o isolamento das casas antigas": "…el aislamiento de las casas antiguas",
}

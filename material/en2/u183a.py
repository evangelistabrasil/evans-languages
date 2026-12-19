# Evans Languages — inglês v2 · C2 · Unidade 183 "Teatro e cinema" · lições 1821–1825
L = []
HR = '<hr class="gram-sep">'

L.append(dict(
 id=1821, tit="Break a leg: an evening at the theatre", pt="Uma noite no teatro: vocabulário (the stage, the stalls, the circle, the box office, the interval, the curtain call, a standing ovation, the cast, an understudy, a matinee, sold out, break a leg) e como falar de uma montagem (It's a revival of… · The production is… · The staging was… · It's on until…) — o grupo de teatro amador de Irurtzun anuncia uma peça", es="Una noche en el teatro: vocabulario (the stage, the stalls, the circle, the box office, the interval, the curtain call, a standing ovation, the cast, an understudy, a matinee, sold out, break a leg) y cómo hablar de un montaje (It's a revival of… · The production is… · The staging was… · It's on until…): el grupo de teatro aficionado de Irurtzun anuncia una obra", en="An evening at the theatre: vocabulary (the stage, the stalls, the circle, the box office, the interval, the curtain call, a standing ovation, the cast, an understudy, a matinee, sold out, break a leg) and how to talk about a production (It's a revival of… · The production is… · The staging was… · It's on until…) — Irurtzun's amateur theatre group announces a play",
 cenas=[dict(pt="Na bilheteria", es="En la taquilla", en="At the box office"), dict(pt="O grupo amador", es="El grupo aficionado", en="The amateur group")],
 dlg=[
  ["Iratxe", "This month the circle is going to the theatre. The Gayarre in Pamplona is putting on a revival of Lorca's The House of Bernarda Alba.", "Este mês o círculo vai ao teatro. O Gayarre, em Pamplona, está montando uma remontagem de A Casa de Bernarda Alba, de Lorca.", "Este mes el círculo va al teatro. El Gayarre de Pamplona repone La casa de Bernarda Alba, de Lorca."],
  ["Begoña", "I called the box office. The Saturday evening performance is sold out, but there are seats for the matinee.", "Liguei para a bilheteria. A sessão de sábado à noite está esgotada, mas há lugares para a matinê.", "He llamado a la taquilla. La función del sábado por la noche está agotada, pero quedan butacas para la sesión de tarde."],
  ["Mr Callan", "Stalls or circle? The stalls are closer to the stage, but from the circle you can see the whole set.", "Plateia ou balcão? A plateia fica mais perto do palco, mas do balcão dá para ver o cenário inteiro.", "¿Patio de butacas o anfiteatro? El patio está más cerca del escenario, pero desde el anfiteatro se ve todo el decorado."],
  ["Gorka", "Whichever is cheaper. And is there an interval? I can't sit still for two hours.", "O que for mais barato. E tem intervalo? Não consigo ficar sentado parado por duas horas.", "Lo que sea más barato. ¿Y hay entreacto? No aguanto dos horas sentado sin moverme."],
  ["Begoña", "One interval of twenty minutes. And the run has been extended: it's on until the end of the month.", "Um intervalo de vinte minutos. E a temporada foi prorrogada: fica em cartaz até o fim do mês.", "Un entreacto de veinte minutos. Y han prorrogado la temporada: está en cartel hasta final de mes."],
  ["Mrs Goñi", "I have news too. The Irurtzun amateur theatre group is putting on a comedy in spring, and they've asked me to play the grandmother.", "Eu também tenho novidades. O grupo de teatro amador de Irurtzun vai montar uma comédia na primavera, e me pediram para fazer a avó.", "Yo también tengo noticias. El grupo de teatro aficionado de Irurtzun va a montar una comedia en primavera y me han pedido que haga de abuela."],
  ["Tomás", "Typecasting! But congratulations. Do they need anyone else? I'd love to be an understudy.", "Escalação previsível! Mas parabéns. Eles precisam de mais alguém? Eu adoraria ser substituto.", "¡Encasillada! Pero enhorabuena. ¿Necesitan a alguien más? Me encantaría ser suplente."],
  ["Mrs Goñi", "They need everyone. Auditions are next Thursday in the cultural centre.", "Precisam de todo mundo. Os testes são quinta que vem no centro cultural.", "Necesitan a todo el mundo. Las audiciones son el jueves que viene en la casa de cultura."],
 ],
 cena2=[
  ["Amaia", "After the matinee, the audience gave the cast a standing ovation. There were four curtain calls.", "Depois da matinê, o público aplaudiu o elenco de pé. Houve quatro agradecimentos no fim.", "Después de la función de tarde, el público ovacionó al reparto en pie. Hubo cuatro saludos finales."],
  ["Mr Callan", "The staging was very bare: white walls, black costumes, almost no furniture. It made the house feel like a prison.", "A encenação era bem despojada: paredes brancas, figurinos pretos, quase nenhum móvel. Fazia a casa parecer uma prisão.", "La puesta en escena era muy desnuda: paredes blancas, vestuario negro, casi sin muebles. Hacía que la casa pareciera una cárcel."],
  ["Gorka", "I didn't even look at my phone during the interval. That's my highest compliment.", "Nem olhei o celular no intervalo. Esse é o meu maior elogio.", "Ni siquiera miré el móvil en el entreacto. Es mi mayor elogio."],
  ["Mrs Goñi", "Good. Then you'll come to our auditions. Break a leg, everyone.", "Ótimo. Então você vai aos nossos testes. Merda para todos.", "Bien. Entonces vendrás a nuestras audiciones. Mucha mierda a todos."],
 ],
 voc=[
  ["put on", "montar, encenar", "montar, poner en escena", "present a play"],
  ["revival", "remontagem", "reposición", "a new production of an old play"],
  ["box office", "bilheteria", "taquilla", "where theatre tickets are sold"],
  ["sold out", "esgotado", "agotado", "with no tickets left"],
  ["matinee", "matinê", "sesión de tarde", "an afternoon performance"],
  ["stalls", "plateia", "patio de butacas", "the seats on the ground floor"],
  ["circle", "balcão", "anfiteatro", "the upper level of seats"],
  ["set", "cenário", "decorado", "the scenery on stage"],
  ["interval", "intervalo", "entreacto", "a break in a performance"],
  ["run", "temporada (de uma peça)", "temporada (de una obra)", "the period a play is performed"],
  ["be on", "estar em cartaz", "estar en cartel", "be showing"],
  ["typecasting", "escalação previsível", "encasillamiento", "always giving an actor the same kind of role"],
  ["understudy", "substituto", "suplente", "an actor who learns a role to replace someone if needed"],
  ["audition", "teste (de elenco)", "audición, casting", "a short performance to get a role"],
  ["curtain call", "agradecimento final", "saludo final", "when actors return to the stage to be applauded"],
  ["break a leg", "merda (boa sorte no teatro)", "mucha mierda (suerte en el teatro)", "good luck, said to performers"],
 ],
 gram=dict(
  pt="<b>Falar de uma montagem</b><br>• <i>The Gayarre is putting on a revival of… · The run has been extended. · It's on until the end of the month.</i><br>• <i>The staging was very bare. · It made the house feel like a prison.</i>" + HR +
     "<b>Vocabulário do teatro</b><br>• <i>the stage · the stalls · the circle · the box office · the set · the interval · the cast · an understudy · an audition · a matinee · sold out</i><br>• <i>a standing ovation · a curtain call · break a leg</i>" + HR +
     "<b>make + objeto + verbo / adjetivo</b><br>• <i>It made the house feel like a prison. · It made me cry.</i>" + HR +
     "<b>whichever / whatever</b><br>• <i>Whichever is cheaper.</i>",
  es="<b>Hablar de un montaje</b><br>• <i>The Gayarre is putting on a revival of… · The run has been extended. · It's on until the end of the month.</i><br>• <i>The staging was very bare. · It made the house feel like a prison.</i>" + HR +
     "<b>Vocabulario del teatro</b><br>• <i>the stage · the stalls · the circle · the box office · the set · the interval · the cast · an understudy · an audition · a matinee · sold out</i><br>• <i>a standing ovation · a curtain call · break a leg</i>" + HR +
     "<b>make + objeto + verbo / adjetivo</b><br>• <i>It made the house feel like a prison. · It made me cry.</i>" + HR +
     "<b>whichever / whatever</b><br>• <i>Whichever is cheaper.</i>",
  en="<i>putting on a revival · The run has been extended · It's on until… · The staging was…</i>" + HR +
     "<i>stage · stalls · circle · box office · set · interval · cast · understudy · audition · matinee · curtain call</i>" + HR +
     "<i>It made the house feel like a prison.</i>" + HR +
     "<i>Whichever is cheaper.</i>",
 ),
 leitura=dict(
  tit="Why live theatre survives",
  texto="Theatre is one of humanity's oldest art forms, and in an age of streaming, video games and social media, it might seem surprising that people still pay to sit in a dark room and watch actors perform live. Yet theatre continues to thrive, from large commercial productions in London's West End and New York's Broadway to subsidised national theatres, small fringe venues and thousands of amateur groups in towns and villages around the world.\n\nPart of theatre's enduring appeal lies in its liveness. Every performance is unique: actors respond to the audience's energy, timing varies from night to night, and mistakes, though rare, are always possible. Audiences share a physical space with performers and with each other, laughing, gasping or falling silent together. Many theatregoers describe this collective experience as fundamentally different from watching a screen at home, where attention is easily distracted.\n\nTheatre also has its own rich vocabulary and rituals. Audiences may sit in the stalls, on the ground floor, or in the circle or balcony above. Performances often include an interval, during which audiences stretch their legs and buy drinks. At the end, the cast returns for the curtain call, and an exceptional performance may earn a standing ovation. Behind the scenes, understudies learn major roles in case an actor is ill, and productions may run for weeks, months or, in rare cases, decades. Superstitions remain common: many actors consider it bad luck to wish someone \"good luck\" before a performance, preferring the ironic \"break a leg\", and some refuse to say the name of Shakespeare's Macbeth inside a theatre, referring to it instead as \"the Scottish play\".\n\nAmateur theatre deserves particular mention. Community groups stage plays in village halls, schools and cultural centres, often with tiny budgets and volunteers handling everything from lighting to costumes. For participants, the benefits go far beyond the performance itself: they build confidence, friendships and a sense of community, and they bring people of different ages and backgrounds together around a shared project. For audiences, local productions offer affordable access to live drama and the particular pleasure of seeing neighbours transformed on stage.\n\nThe pandemic of 2020 and 2021, when theatres around the world closed for long periods, highlighted both the fragility of the sector and the strength of public attachment to it. When doors reopened, many audiences described their return to live performance as deeply emotional.",
  perguntas=[
   ["What is part of theatre's enduring appeal?", "its liveness", ["its liveness", "its low prices", "its short length"]],
   ["What happens during the interval?", "Audiences stretch their legs and buy drinks.", ["Audiences stretch their legs and buy drinks.", "The actors change the play.", "The audience leaves for good."]],
   ["Why do actors say \"break a leg\"?", "Wishing good luck is considered bad luck.", ["Wishing good luck is considered bad luck.", "They want actors to fall.", "It is a line from Macbeth."]],
   ["What do amateur theatre participants gain?", "confidence, friendships and community", ["confidence, friendships and community", "large salaries", "film contracts"]],
   ["What did the pandemic highlight?", "both the sector's fragility and public attachment to it", ["both the sector's fragility and public attachment to it", "that theatre is no longer needed", "that streaming is better"]],
  ],
  glossario=[["thrive", "prosperar", "prosperar", "grow and succeed"], ["subsidised", "subsidiado", "subvencionado", "financially supported by the state"], ["fringe", "alternativo", "alternativo", "outside the mainstream"], ["gasp", "arfar, prender a respiração", "contener la respiración", "breathe in suddenly in surprise"], ["superstition", "superstição", "superstición", "a belief in luck or magic"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um parágrafo (cerca de 150 palavras) contando a última vez que você foi ao teatro (ou a um espetáculo ao vivo): o que viu, onde se sentou, a encenação, a reação do público e se recomendaria. Use pelo menos oito expressões da lição.",
   es="Escribe un párrafo (unas 150 palabras) contando la última vez que fuiste al teatro (o a un espectáculo en directo): qué viste, dónde te sentaste, la puesta en escena, la reacción del público y si lo recomendarías. Usa al menos ocho expresiones de la lección.",
   en="Write a paragraph (about 150 words) about the last time you went to the theatre (or a live show): what you saw, where you sat, the staging, the audience's reaction and whether you would recommend it. Use at least eight expressions from the lesson."),
  min=150, usar=["revival", "box office", "sold out", "stalls", "interval", "The staging was", "standing ovation", "It's on until"],
  modelo="The last play I saw was a revival of Nelson Rodrigues's Vestido de Noiva at a small theatre in São Paulo. When I phoned the box office, the evening performances were sold out, so I went to a Sunday matinee instead. I sat in the stalls, only a few metres from the stage, which made the drama feel uncomfortably close. The staging was clever: the set was divided into three levels representing reality, memory and hallucination, and the lighting moved the audience between them. There was a short interval, and I remember people arguing about the plot in the bar. At the end, the cast received a standing ovation and came back for three curtain calls. I would definitely recommend it, especially to anyone who thinks Brazilian theatre is old-fashioned. If you are in São Paulo, it's on until the end of March, and tickets for weekday performances are much easier to find.",
  dicas=dict(pt="The last play I saw was a revival of… at… · When I phoned the box office, … were sold out, so… · I sat in the stalls…, which made… · The staging was clever: … · There was a short interval, and… · At the end, the cast received a standing ovation… · I would definitely recommend it… · If you are in…, it's on until…", es="The last play I saw was a revival of… at… · When I phoned the box office, … were sold out, so… · I sat in the stalls…, which made… · The staging was clever: … · There was a short interval, and… · At the end, the cast received a standing ovation… · I would definitely recommend it… · If you are in…, it's on until…", en="The last play I saw was a revival of… at… · When I phoned the box office, … were sold out, so… · I sat in the stalls…, which made… · The staging was clever: … · There was a short interval, and… · At the end, the cast received a standing ovation… · I would definitely recommend it… · If you are in…, it's on until…"),
 ),
 ex=[
  ["The Gayarre is putting ___ a revival of Lorca.", "on", ["on", "up", "in"]],
  ["It's a ___ of The House of Bernarda Alba.", "revival", ["revival", "rival", "arrival"]],
  ["Begoña called the box ___.", "office", ["office", "officer", "offer"]],
  ["The evening performance is sold ___.", "out", ["out", "off", "up"]],
  ["There are seats for the ___.", "matinee", ["matinee", "matter", "mating's"]],
  ["The ___ are closer to the stage.", "stalls", ["stalls", "stables", "stools"]],
  ["From the circle you can see the whole ___.", "set", ["set", "seat", "sect"]],
  ["Is there an ___?", "interval", ["interval", "interview", "interior"]],
  ["The ___ has been extended.", "run", ["run", "rerun's", "round"]],
  ["Tomás would love to be an ___.", "understudy", ["understudy", "undergraduate", "understanding"]],
  ["___ are next Thursday.", "Auditions", ["Auditions", "Additions", "Editions"]],
  ["There were four curtain ___.", "calls", ["calls", "cells", "falls"]],
 ],
 ex2=[
  ["Theatre continues to ___.", "thrive", ["thrive", "thieve", "drive"]],
  ["National theatres are often ___.", "subsidised", ["subsidised", "subdivided", "subscribed"]],
  ["Small ___ venues show experimental work.", "fringe", ["fringe", "fridge", "fling"]],
  ["Audiences ___ together at a shock.", "gasp", ["gasp", "grasp", "gap"]],
  ["Many actors keep theatrical ___.", "superstitions", ["superstitions", "suppositions", "substitutions"]],
  ["Always giving an actor the same role: ___.", "typecasting", ["typecasting", "forecasting", "broadcasting"]],
  ["An afternoon performance: a ___.", "matinee", ["matinee", "martini", "mattress"]],
  ["Good luck, said to performers: break a ___.", "leg", ["leg", "lag", "log"]],
 ],
 falar=[
  ["This month the circle is going to the theatre.", "Este mês o círculo vai ao teatro.", "Este mes el círculo va al teatro."],
  ["The Saturday evening performance is sold out.", "A sessão de sábado à noite está esgotada.", "La función del sábado por la noche está agotada."],
  ["Stalls or circle?", "Plateia ou balcão?", "¿Patio de butacas o anfiteatro?"],
  ["Whichever is cheaper.", "O que for mais barato.", "Lo que sea más barato."],
  ["It's on until the end of the month.", "Fica em cartaz até o fim do mês.", "Está en cartel hasta final de mes."],
  ["They've asked me to play the grandmother.", "Me pediram para fazer a avó.", "Me han pedido que haga de abuela."],
  ["I'd love to be an understudy.", "Eu adoraria ser substituto.", "Me encantaría ser suplente."],
  ["The audience gave the cast a standing ovation.", "O público aplaudiu o elenco de pé.", "El público ovacionó al reparto en pie."],
  ["It made the house feel like a prison.", "Fazia a casa parecer uma prisão.", "Hacía que la casa pareciera una cárcel."],
  ["Break a leg, everyone.", "Merda para todos.", "Mucha mierda a todos."],
 ],
 trans=[
  ["neg", "The matinee is sold out.", ["The matinee isn't sold out.", "The matinee is not sold out."]],
  ["perg", "The run has been extended.", ["Has the run been extended?"]],
  ["sujeito", "The actor returns for the curtain call.", ["The actors return for the curtain call."], "The actors"],
  ["corrigir", "It made the house to feel like a prison.", ["It made the house feel like a prison."]],
  ["corrigir", "The play is in until the end of the month.", ["The play is on until the end of the month."]],
  ["corrigir", "They are putting up a revival of Lorca.", ["They are putting on a revival of Lorca."]],
  ["corrigir", "Whatever is cheaper of the two.", ["Whichever is cheaper.", "Whichever of the two is cheaper."]],
  ["completar", "(…o grupo de teatro amador) …the amateur theatre ___", ["group"]],
  ["completar", "(…os testes de quinta) …Thursday's ___", ["auditions"]],
  ["completar", "(…o cenário despojado) …the bare ___", ["set", "staging"]],
 ],
))

L.append(dict(
 id=1822, tit="Tragedy, comedy and everything in between", pt="Tragédia, comédia e gêneros dramáticos: vocabulário (tragedy, comedy, farce, satire, tragicomedy, melodrama, the tragic hero, a fatal flaw, hubris, catharsis, a chorus, comic relief, slapstick) e como classificar e discutir o gênero de uma obra (It's essentially a… · It blurs the line between… · It borders on… · The humour serves to…) — o círculo discute Lorca e as origens gregas do teatro", es="Tragedia, comedia y géneros dramáticos: vocabulario (tragedy, comedy, farce, satire, tragicomedy, melodrama, the tragic hero, a fatal flaw, hubris, catharsis, a chorus, comic relief, slapstick) y cómo clasificar y comentar el género de una obra (It's essentially a… · It blurs the line between… · It borders on… · The humour serves to…): el círculo comenta a Lorca y los orígenes griegos del teatro", en="Tragedy, comedy and dramatic genres: vocabulary (tragedy, comedy, farce, satire, tragicomedy, melodrama, the tragic hero, a fatal flaw, hubris, catharsis, a chorus, comic relief, slapstick) and how to classify and discuss a work's genre (It's essentially a… · It blurs the line between… · It borders on… · The humour serves to…) — the circle discusses Lorca and the Greek origins of theatre",
 cenas=[dict(pt="A falha fatal", es="El defecto fatal", en="The fatal flaw"), dict(pt="Rir para não chorar", es="Reír por no llorar", en="Laughing so as not to cry")],
 dlg=[
  ["Mr Callan", "Bernarda Alba is essentially a tragedy. A domineering mother locks her five daughters in the house for eight years of mourning, and it ends in death.", "Bernarda Alba é essencialmente uma tragédia. Uma mãe dominadora tranca as cinco filhas em casa por oito anos de luto, e termina em morte.", "Bernarda Alba es esencialmente una tragedia. Una madre dominante encierra a sus cinco hijas en casa durante ocho años de luto, y termina en muerte."],
  ["Amaia", "And Bernarda has a fatal flaw: her obsession with appearances. She cares more about what the neighbours think than about her own daughters.", "E Bernarda tem uma falha fatal: a obsessão pelas aparências. Ela se importa mais com o que os vizinhos pensam do que com as próprias filhas.", "Y Bernarda tiene un defecto fatal: su obsesión por las apariencias. Le importa más lo que piensen los vecinos que sus propias hijas."],
  ["Pau", "Like the Greek tragedies. The hero's pride, what the Greeks called hubris, leads to their downfall.", "Como as tragédias gregas. O orgulho do herói, o que os gregos chamavam de hybris, leva à sua queda.", "Como las tragedias griegas. El orgullo del héroe, lo que los griegos llamaban hybris, lo lleva a su caída."],
  ["Mr Callan", "Exactly. Aristotle argued that tragedy produces catharsis: by feeling pity and fear for the characters, the audience is somehow purified or released.", "Exatamente. Aristóteles argumentava que a tragédia produz catarse: ao sentir pena e medo pelos personagens, o público de alguma forma se purifica ou se liberta.", "Exacto. Aristóteles sostenía que la tragedia produce catarsis: al sentir compasión y miedo por los personajes, el público se purifica o se libera de algún modo."],
  ["Gorka", "I don't feel purified. I feel like I need a drink and a comedy.", "Não me sinto purificado. Sinto que preciso de uma bebida e de uma comédia.", "No me siento purificado. Siento que necesito una copa y una comedia."],
  ["Tomás", "But even Bernarda Alba has moments of comic relief. The grandmother, María Josefa, says strange, funny things that break the tension.", "Mas até Bernarda Alba tem momentos de alívio cômico. A avó, María Josefa, diz coisas estranhas e engraçadas que quebram a tensão.", "Pero incluso Bernarda Alba tiene momentos de alivio cómico. La abuela, María Josefa, dice cosas extrañas y graciosas que rompen la tensión."],
  ["Mrs Goñi", "And she's the only one who tells the truth. In Lorca, the humour serves to make the tragedy even sharper.", "E ela é a única que diz a verdade. Em Lorca, o humor serve para tornar a tragédia ainda mais aguda.", "Y es la única que dice la verdad. En Lorca, el humor sirve para que la tragedia sea aún más afilada."],
  ["Iratxe", "And the play the Irurtzun group is doing in spring? Comedy, farce or satire?", "E a peça que o grupo de Irurtzun vai fazer na primavera? Comédia, farsa ou sátira?", "¿Y la obra que va a hacer el grupo de Irurtzun en primavera? ¿Comedia, farsa o sátira?"],
 ],
 cena2=[
  ["Mrs Goñi", "Farce, pure farce. Slamming doors, mistaken identities, a vicar hiding in a wardrobe. It borders on the absurd.", "Farsa, pura farsa. Portas batendo, identidades trocadas, um vigário escondido num guarda-roupa. Beira o absurdo.", "Farsa, pura farsa. Portazos, confusiones de identidad, un cura escondido en un armario. Roza el absurdo."],
  ["Raj", "Some of the best plays blur the line between tragedy and comedy. Chekhov called his plays comedies, and audiences still cry at them.", "Algumas das melhores peças borram a linha entre tragédia e comédia. Tchékhov chamava suas peças de comédias, e o público ainda chora com elas.", "Algunas de las mejores obras difuminan la línea entre tragedia y comedia. Chéjov llamaba comedias a sus obras, y el público sigue llorando con ellas."],
  ["Mr Callan", "That's tragicomedy. Life rarely stays in one genre for long.", "Isso é tragicomédia. A vida raramente fica num único gênero por muito tempo.", "Eso es tragicomedia. La vida rara vez se queda mucho tiempo en un solo género."],
  ["Gorka", "My life is mostly slapstick. Yesterday I fell off a chair in a meeting.", "A minha vida é quase toda pastelão. Ontem caí de uma cadeira numa reunião.", "Mi vida es casi toda comedia de golpes. Ayer me caí de una silla en una reunión."],
 ],
 voc=[
  ["essentially", "essencialmente", "esencialmente", "basically"],
  ["domineering", "dominador", "dominante", "trying to control others"],
  ["mourning", "luto", "luto", "a period of sadness after a death"],
  ["fatal flaw", "falha fatal", "defecto fatal", "a weakness that causes a character's ruin"],
  ["appearances", "aparências", "apariencias", "the way things seem to others"],
  ["hubris", "hybris, arrogância", "hybris, soberbia", "excessive pride"],
  ["downfall", "queda, ruína", "caída, ruina", "loss of power or success"],
  ["catharsis", "catarse", "catarsis", "emotional release through art"],
  ["pity", "pena, compaixão", "compasión", "sadness for someone's suffering"],
  ["comic relief", "alívio cômico", "alivio cómico", "humour that reduces tension"],
  ["sharp", "agudo, afiado", "afilado", "intense and clear"],
  ["farce", "farsa", "farsa", "a comedy with ridiculous situations"],
  ["border on", "beirar", "rozar", "be almost"],
  ["blur the line between", "borrar a linha entre", "difuminar la línea entre", "make a distinction unclear"],
  ["tragicomedy", "tragicomédia", "tragicomedia", "a mixture of tragedy and comedy"],
  ["slapstick", "pastelão", "comedia de golpes", "physical comedy with falls and accidents"],
 ],
 gram=dict(
  pt="<b>Classificar o gênero de uma obra</b><br>• <i>It's essentially a tragedy. · It's pure farce. · It borders on the absurd.</i><br>• <i>It blurs the line between tragedy and comedy. · Life rarely stays in one genre for long.</i><br>• <i>The humour serves to make the tragedy even sharper.</i>" + HR +
     "<b>Vocabulário dos gêneros</b><br>• <i>tragedy · comedy · farce · satire · tragicomedy · melodrama · slapstick</i><br>• <i>the tragic hero · a fatal flaw · hubris · downfall · catharsis · comic relief · a chorus</i>" + HR +
     "<b>care more about X than about Y</b><br>• <i>She cares more about what the neighbours think than about her own daughters.</i>" + HR +
     "<b>serve to + infinitivo</b><br>• <i>The humour serves to… · The chorus serves to comment on the action.</i>",
  es="<b>Clasificar el género de una obra</b><br>• <i>It's essentially a tragedy. · It's pure farce. · It borders on the absurd.</i><br>• <i>It blurs the line between tragedy and comedy. · Life rarely stays in one genre for long.</i><br>• <i>The humour serves to make the tragedy even sharper.</i>" + HR +
     "<b>Vocabulario de los géneros</b><br>• <i>tragedy · comedy · farce · satire · tragicomedy · melodrama · slapstick</i><br>• <i>the tragic hero · a fatal flaw · hubris · downfall · catharsis · comic relief · a chorus</i>" + HR +
     "<b>care more about X than about Y</b><br>• <i>She cares more about what the neighbours think than about her own daughters.</i>" + HR +
     "<b>serve to + infinitivo</b><br>• <i>The humour serves to… · The chorus serves to comment on the action.</i>",
  en="<i>essentially a tragedy · pure farce · borders on the absurd · blurs the line between · The humour serves to…</i>" + HR +
     "<i>tragedy · comedy · farce · satire · tragicomedy · fatal flaw · hubris · catharsis · comic relief</i>" + HR +
     "<i>cares more about X than about Y</i>" + HR +
     "<i>serves to…</i>",
 ),
 leitura=dict(
  tit="From Athens to Andalusia",
  texto="Western drama traces its origins to ancient Athens, where, in the fifth century BC, plays were performed at religious festivals in honour of the god Dionysus. Audiences of thousands gathered in open-air theatres built into hillsides to watch competitions between playwrights. Two major genres developed: tragedy and comedy.\n\nGreek tragedies, such as those of Aeschylus, Sophocles and Euripides, typically dramatised myths about noble figures who suffer terrible fates. A chorus, a group of performers who sang and danced, commented on the action and expressed the community's reactions. In his Poetics, written in the fourth century BC, the philosopher Aristotle analysed tragedy and argued that its central figure, the tragic hero, should be neither wholly good nor wholly evil, and should fall from fortune to misfortune because of an error or flaw, rather than through pure wickedness. Later critics often associated this flaw with hubris, excessive pride that defies the gods or the natural order. Aristotle also proposed that tragedy, by arousing pity and fear, produces catharsis, a term whose exact meaning has been debated for centuries but is often interpreted as a kind of emotional purification or release.\n\nGreek comedy, by contrast, was often satirical and outrageous, mocking politicians, philosophers and social customs. Over the centuries, comedy developed many forms: farce, built on improbable situations, physical humour and rapid action; comedy of manners, which satirises the behaviour of a social class; and satire, which uses humour to criticise individuals or institutions.\n\nThe boundaries between genres have never been rigid. Shakespeare included comic scenes in his tragedies, such as the gravediggers in Hamlet, providing comic relief that often deepens rather than lightens the tragic effect. The Russian playwright Anton Chekhov described plays such as The Cherry Orchard as comedies, although many productions and audiences treat them as melancholy dramas, and the term tragicomedy is often used for works that combine both modes.\n\nFederico García Lorca's The House of Bernarda Alba, completed in 1936 shortly before the playwright was killed at the beginning of the Spanish Civil War, draws on these traditions. Set in a village in Andalusia, it portrays a widow who imposes eight years of mourning on her five daughters, confining them within the house. The play's stark setting, its exploration of repression and desire, and its tragic conclusion have led many critics to compare it to Greek tragedy, while its portrait of a society obsessed with honour and appearances has been read as a critique of rural Spain at the time.",
  perguntas=[
   ["Where did Western drama originate?", "in ancient Athens", ["in ancient Athens", "in Rome", "in London"]],
   ["What did the chorus do?", "commented on the action", ["commented on the action", "sold tickets", "built the theatre"]],
   ["According to Aristotle, why should the tragic hero fall?", "because of an error or flaw", ["because of an error or flaw", "through pure wickedness", "by accident only"]],
   ["How does comic relief in Shakespeare often work?", "It deepens the tragic effect.", ["It deepens the tragic effect.", "It ends the tragedy.", "It replaces the plot."]],
   ["When was The House of Bernarda Alba completed?", "in 1936", ["in 1936", "in 1813", "in 1980"]],
  ],
  glossario=[["playwright", "dramaturgo", "dramaturgo", "a person who writes plays"], ["wickedness", "maldade", "maldad", "evil behaviour"], ["outrageous", "escandaloso", "escandaloso", "shocking and extreme"], ["gravedigger", "coveiro", "sepulturero", "a person who digs graves"], ["stark", "austero, cru", "austero, crudo", "plain and severe"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um parágrafo (cerca de 150 palavras) classificando o gênero de uma peça, filme ou série que você conhece (tragédia, comédia, farsa, sátira, tragicomédia) e explicando por que, com exemplos. Use pelo menos oito expressões da lição.",
   es="Escribe un párrafo (unas 150 palabras) clasificando el género de una obra, película o serie que conozcas (tragedia, comedia, farsa, sátira, tragicomedia) y explicando por qué, con ejemplos. Usa al menos ocho expresiones de la lección.",
   en="Write a paragraph (about 150 words) classifying the genre of a play, film or series you know (tragedy, comedy, farce, satire, tragicomedy) and explaining why, with examples. Use at least eight expressions from the lesson."),
  min=150, usar=["essentially", "tragicomedy", "fatal flaw", "downfall", "comic relief", "serves to", "blurs the line between", "borders on"],
  modelo="Ariano Suassuna's Auto da Compadecida, a Brazilian play later adapted for television and cinema, is essentially a comedy, but I would describe it as a tragicomedy. Its two poor heroes, João Grilo and Chicó, survive in the dry north-east of Brazil by lying, tricking priests and making fun of the rich. Many scenes are pure comedy, and the plot often borders on farce, with absurd stories, disguises and characters hiding from each other. Yet the play also deals with hunger, violence and death: in the second half, several characters are killed and face judgement before God. João Grilo's fatal flaw is perhaps his cleverness, which brings him close to his downfall. The humour serves to make the criticism of injustice easier to accept, but it never hides it. In this sense, the play blurs the line between comedy and religious drama, and its comic relief makes the moments of compassion even more powerful.",
  dicas=dict(pt="…, is essentially a…, but I would describe it as a tragicomedy · Many scenes border on farce, with… · Yet the play also deals with… · …'s fatal flaw is perhaps…, which brings him close to his downfall · The humour serves to… · In this sense, the play blurs the line between… and…, and its comic relief…", es="…, is essentially a…, but I would describe it as a tragicomedy · Many scenes border on farce, with… · Yet the play also deals with… · …'s fatal flaw is perhaps…, which brings him close to his downfall · The humour serves to… · In this sense, the play blurs the line between… and…, and its comic relief…", en="…, is essentially a…, but I would describe it as a tragicomedy · Many scenes border on farce, with… · Yet the play also deals with… · …'s fatal flaw is perhaps…, which brings him close to his downfall · The humour serves to… · In this sense, the play blurs the line between… and…, and its comic relief…"),
 ),
 ex=[
  ["Bernarda Alba is ___ a tragedy.", "essentially", ["essentially", "essential", "eventually"]],
  ["A ___ mother locks her daughters in.", "domineering", ["domineering", "dominating's", "domesticated"]],
  ["Eight years of ___.", "mourning", ["mourning", "morning", "mooring"]],
  ["Bernarda has a fatal ___.", "flaw", ["flaw", "floor", "flow"]],
  ["She's obsessed with ___.", "appearances", ["appearances", "apparitions", "appliances"]],
  ["The Greeks called excessive pride ___.", "hubris", ["hubris", "hybrid", "debris"]],
  ["Pride leads to their ___.", "downfall", ["downfall", "rainfall", "downtown"]],
  ["Tragedy produces ___.", "catharsis", ["catharsis", "cathedral", "catheter"]],
  ["The grandmother provides comic ___.", "relief", ["relief", "belief", "release"]],
  ["The humour ___ to make the tragedy sharper.", "serves", ["serves", "saves", "swerves"]],
  ["The farce ___ on the absurd.", "borders", ["borders", "boarders", "boards"]],
  ["Gorka's life is mostly ___.", "slapstick", ["slapstick", "lipstick", "chopstick"]],
 ],
 ex2=[
  ["Aeschylus was a Greek ___.", "playwright", ["playwright", "playwrite's", "playground"]],
  ["The hero should not fall through pure ___.", "wickedness", ["wickedness", "weakness", "wilderness"]],
  ["Greek comedy was often ___.", "outrageous", ["outrageous", "courageous", "outdoors"]],
  ["The ___ in Hamlet provide comic relief.", "gravediggers", ["gravediggers", "goldiggers", "grasshoppers"]],
  ["Lorca's setting is ___.", "stark", ["stark", "stork", "stack"]],
  ["A comedy with ridiculous situations: a ___.", "farce", ["farce", "force", "fierce"]],
  ["Sadness for someone's suffering: ___.", "pity", ["pity", "petty", "piety"]],
  ["Make a distinction unclear: ___ the line.", "blur", ["blur", "blue", "slur"]],
 ],
 falar=[
  ["It's essentially a tragedy.", "É essencialmente uma tragédia.", "Es esencialmente una tragedia."],
  ["She cares more about what the neighbours think than about her daughters.", "Ela se importa mais com o que os vizinhos pensam do que com as filhas.", "Le importa más lo que piensen los vecinos que sus hijas."],
  ["The hero's pride leads to their downfall.", "O orgulho do herói leva à sua queda.", "El orgullo del héroe lo lleva a su caída."],
  ["I don't feel purified.", "Não me sinto purificado.", "No me siento purificado."],
  ["I need a drink and a comedy.", "Preciso de uma bebida e de uma comédia.", "Necesito una copa y una comedia."],
  ["She's the only one who tells the truth.", "Ela é a única que diz a verdade.", "Es la única que dice la verdad."],
  ["Comedy, farce or satire?", "Comédia, farsa ou sátira?", "¿Comedia, farsa o sátira?"],
  ["It borders on the absurd.", "Beira o absurdo.", "Roza el absurdo."],
  ["Life rarely stays in one genre for long.", "A vida raramente fica num único gênero por muito tempo.", "La vida rara vez se queda mucho tiempo en un solo género."],
  ["Yesterday I fell off a chair in a meeting.", "Ontem caí de uma cadeira numa reunião.", "Ayer me caí de una silla en una reunión."],
 ],
 trans=[
  ["neg", "The play ends happily.", ["The play doesn't end happily.", "The play does not end happily."]],
  ["perg", "Tragedy produces catharsis.", ["Does tragedy produce catharsis?"]],
  ["sujeito", "The daughter is locked in the house.", ["The daughters are locked in the house."], "The daughters"],
  ["corrigir", "She cares more of appearances than of her daughters.", ["She cares more about appearances than about her daughters."]],
  ["corrigir", "The humour serves for making it sharper.", ["The humour serves to make it sharper."]],
  ["corrigir", "It borders to the absurd.", ["It borders on the absurd."]],
  ["corrigir", "It blurs the line among tragedy and comedy.", ["It blurs the line between tragedy and comedy."]],
  ["completar", "(…as cinco filhas de Bernarda) …Bernarda's five ___", ["daughters"]],
  ["completar", "(…a falha fatal do herói) …the hero's fatal ___", ["flaw"]],
  ["completar", "(…o vigário no guarda-roupa) …the vicar in the ___", ["wardrobe"]],
 ],
))

L.append(dict(
 id=1823, tit="Behind the scenes: rehearsing a play", pt="Nos bastidores: ensaiar uma peça — vocabulário (a rehearsal, a read-through, the script, blocking, a cue, props, costumes, the wings, backstage, the director, stage fright, to learn your lines, to dry) e as instruções do diretor (Can we take it from…? · Let's run that scene again · Hold that pause · Cheat out a little · Project!) — a Mrs Goñi ensaia a farsa", es="Entre bastidores: ensayar una obra: vocabulario (a rehearsal, a read-through, the script, blocking, a cue, props, costumes, the wings, backstage, the director, stage fright, to learn your lines, to dry) y las indicaciones del director (Can we take it from…? · Let's run that scene again · Hold that pause · Cheat out a little · Project!): Mrs Goñi ensaya la farsa", en="Behind the scenes: rehearsing a play — vocabulary (a rehearsal, a read-through, the script, blocking, a cue, props, costumes, the wings, backstage, the director, stage fright, to learn your lines, to dry) and the director's instructions (Can we take it from…? · Let's run that scene again · Hold that pause · Cheat out a little · Project!) — Mrs Goñi rehearses the farce",
 cenas=[dict(pt="O ensaio", es="El ensayo", en="The rehearsal"), dict(pt="Medo de palco", es="Miedo escénico", en="Stage fright")],
 dlg=[
  ["Xabier", "I'm directing, God help me. Thank you all for coming. Tonight is just a read-through: sit, read your lines, don't act yet.", "Eu vou dirigir, que Deus me ajude. Obrigado a todos por virem. Hoje é só uma leitura de mesa: sentem, leiam suas falas, não atuem ainda.", "Dirijo yo, que Dios me ayude. Gracias a todos por venir. Esta noche es solo una lectura: sentaos, leed vuestro texto, no actuéis todavía."],
  ["Mrs Goñi", "Too late. I've already learnt my lines. All of them. And some of other people's.", "Tarde demais. Já decorei minhas falas. Todas. E algumas dos outros.", "Demasiado tarde. Ya me he aprendido mi texto. Entero. Y parte del de los demás."],
  ["Xabier", "Of course you have. Right, act two, scene three. Tomás, your cue is when Mrs Goñi says \"Where is the vicar?\". Then you enter from the wings.", "Claro que decorou. Certo, ato dois, cena três. Tomás, sua deixa é quando a Mrs Goñi diz \"Onde está o vigário?\". Aí você entra pela coxia.", "Cómo no. Bien, segundo acto, escena tres. Tomás, tu pie es cuando la señora Goñi dice \"¿Dónde está el cura?\". Entonces entras por el lateral."],
  ["Tomás", "Sorry, I missed my cue. Can we take it from \"Where is the vicar?\"", "Desculpa, perdi minha deixa. Podemos retomar de \"Onde está o vigário?\"", "Perdón, se me ha pasado el pie. ¿Podemos empezar desde \"¿Dónde está el cura?\"?"],
  ["Xabier", "Let's run that scene again. And this time, hold that pause before you open the wardrobe. The audience needs time to guess what's inside.", "Vamos passar essa cena de novo. E desta vez, segure aquela pausa antes de abrir o guarda-roupa. O público precisa de tempo para adivinhar o que tem dentro.", "Vamos a repasar esa escena otra vez. Y esta vez, aguanta la pausa antes de abrir el armario. El público necesita tiempo para adivinar qué hay dentro."],
  ["Gorka", "I'm only doing props and lighting, right? I'm not going on stage.", "Eu só vou cuidar dos objetos de cena e da iluminação, né? Não vou subir no palco.", "Yo solo me encargo del atrezo y la iluminación, ¿no? No voy a salir al escenario."],
  ["Xabier", "Correct. You're backstage. You need to make sure the teapot, the umbrella and the fake moustache are in the right place every night.", "Correto. Você fica nos bastidores. Precisa garantir que o bule, o guarda-chuva e o bigode falso estejam no lugar certo toda noite.", "Correcto. Tú estás entre bastidores. Tienes que asegurarte de que la tetera, el paraguas y el bigote postizo estén en su sitio cada noche."],
  ["Mrs Goñi", "Xabier, may I suggest something? If I cheat out a little, the audience can see my face when I find the vicar.", "Xabier, posso sugerir uma coisa? Se eu me virar um pouco para o público, ele pode ver meu rosto quando eu encontrar o vigário.", "Xabier, ¿puedo sugerir algo? Si me abro un poco al público, podrán verme la cara cuando encuentre al cura."],
 ],
 cena2=[
  ["Tomás", "I'm terrified of drying on opening night. What if I forget everything?", "Estou apavorado de dar branco na estreia. E se eu esquecer tudo?", "Me aterra quedarme en blanco el día del estreno. ¿Y si se me olvida todo?"],
  ["Mrs Goñi", "Stage fright is normal. Even great actors feel sick before going on. If you dry, someone will help you, or you improvise.", "Medo de palco é normal. Até grandes atores passam mal antes de entrar. Se der branco, alguém te ajuda, ou você improvisa.", "El miedo escénico es normal. Hasta los grandes actores se ponen malos antes de salir. Si te quedas en blanco, alguien te ayudará, o improvisas."],
  ["Xabier", "And we'll have a prompter in the wings with the script. Now, from the top, everyone. And project! I want the back row to hear every word.", "E vamos ter um ponto na coxia com o roteiro. Agora, do começo, todo mundo. E projetem a voz! Quero que a última fila ouça cada palavra.", "Y tendremos un apuntador en el lateral con el texto. Ahora, desde el principio, todos. ¡Y proyectad! Quiero que la última fila oiga cada palabra."],
  ["Gorka", "I'll stand at the back and shout \"What?\" if I can't hear you.", "Vou ficar lá no fundo e gritar \"O quê?\" se não ouvir vocês.", "Me pondré al fondo y gritaré \"¿Qué?\" si no os oigo."],
 ],
 voc=[
  ["direct", "dirigir", "dirigir", "be in charge of a play or film"],
  ["read-through", "leitura de mesa", "lectura (de texto)", "a first reading of a script by the cast"],
  ["lines", "falas", "texto, papel", "the words an actor speaks"],
  ["cue", "deixa", "pie", "a signal for an actor to speak or enter"],
  ["the wings", "a coxia", "los laterales, las bambalinas", "the sides of the stage hidden from the audience"],
  ["miss a cue", "perder a deixa", "pasarse el pie", "fail to respond to a signal"],
  ["take it from", "retomar de", "empezar desde", "start again from a point"],
  ["run a scene", "passar uma cena", "repasar una escena", "practise a scene from start to finish"],
  ["hold a pause", "segurar uma pausa", "aguantar una pausa", "keep silent for a moment"],
  ["props", "objetos de cena", "atrezo", "objects used by actors on stage"],
  ["backstage", "nos bastidores", "entre bastidores", "behind the stage"],
  ["cheat out", "virar-se para o público", "abrirse al público", "turn slightly towards the audience"],
  ["dry", "dar branco", "quedarse en blanco", "forget your lines on stage"],
  ["stage fright", "medo de palco", "miedo escénico", "fear before performing"],
  ["prompter", "ponto", "apuntador", "a person who reminds actors of their lines"],
  ["from the top", "do começo", "desde el principio", "from the beginning"],
 ],
 gram=dict(
  pt="<b>Instruções do diretor (imperativo)</b><br>• <i>Let's run that scene again. · Can we take it from \"Where is the vicar?\"</i><br>• <i>Hold that pause. · Cheat out a little. · Project! · From the top, everyone.</i>" + HR +
     "<b>Vocabulário de ensaio</b><br>• <i>a read-through · a rehearsal · a dress rehearsal · the script · blocking · a cue · props · costumes · the wings · backstage · a prompter</i><br>• <i>learn your lines · miss a cue · dry · stage fright · opening night</i>" + HR +
     "<b>make sure + oração</b><br>• <i>You need to make sure the props are in the right place every night.</i>" + HR +
     "<b>What if…?</b><br>• <i>What if I forget everything?</i>",
  es="<b>Indicaciones del director (imperativo)</b><br>• <i>Let's run that scene again. · Can we take it from \"Where is the vicar?\"</i><br>• <i>Hold that pause. · Cheat out a little. · Project! · From the top, everyone.</i>" + HR +
     "<b>Vocabulario de ensayo</b><br>• <i>a read-through · a rehearsal · a dress rehearsal · the script · blocking · a cue · props · costumes · the wings · backstage · a prompter</i><br>• <i>learn your lines · miss a cue · dry · stage fright · opening night</i>" + HR +
     "<b>make sure + oración</b><br>• <i>You need to make sure the props are in the right place every night.</i>" + HR +
     "<b>What if…?</b><br>• <i>What if I forget everything?</i>",
  en="<i>Let's run that scene again · Can we take it from…? · Hold that pause · Cheat out · Project! · From the top</i>" + HR +
     "<i>read-through · rehearsal · script · blocking · cue · props · wings · backstage · prompter · dry · stage fright</i>" + HR +
     "<i>make sure the props are…</i>" + HR +
     "<i>What if I forget everything?</i>",
 ),
 leitura=dict(
  tit="Six weeks to opening night",
  texto="Audiences see only the finished performance, but behind every production lie weeks or months of preparation. Whether in a professional theatre or a village hall, the rehearsal process follows a broadly similar pattern.\n\nIt usually begins with a read-through, in which the cast sits together and reads the entire script aloud. This allows actors to hear the play as a whole, meet one another and begin to understand their characters, while the director shares their vision for the production. Designers may present models of the set and sketches of costumes.\n\nNext comes blocking, the process of working out where actors stand and move on stage at every moment. Directors use specific terms: \"upstage\" refers to the area furthest from the audience and \"downstage\" to the area nearest it, a convention dating from the days when stages were sloped. Actors may be asked to \"cheat out\", turning their bodies slightly towards the audience so that their faces remain visible, even while speaking to another character. They must also learn their cues: the words or actions that signal their next line, entrance or exit.\n\nAs rehearsals progress, actors are expected to work \"off book\", without holding the script. Scenes are run repeatedly, with the director stopping to adjust timing, emphasis and movement. In comedy, timing is particularly crucial: a pause held a second too long or too short can determine whether a joke succeeds. Meanwhile, the technical team prepares lighting, sound, props and costumes. The final stages include technical rehearsals, which focus on lighting and sound cues, and the dress rehearsal, a full performance in costume that is as close as possible to opening night.\n\nNerves are part of the process. Stage fright, the anxiety performers feel before or during a show, affects beginners and experienced professionals alike; some celebrated actors have spoken openly about feeling physically ill before going on stage. Common strategies include thorough preparation, breathing exercises, physical warm-ups and focusing on the character rather than on oneself. Many theatres, particularly in opera and some amateur productions, still use a prompter, who follows the script and helps actors who \"dry\", or forget their lines.\n\nFor amateur companies, the rehearsal period is often the most rewarding part of the experience. Participants learn to collaborate, solve problems creatively and trust one another, and the friendships formed backstage frequently outlast the production itself.",
  perguntas=[
   ["What happens at a read-through?", "The cast reads the script aloud together.", ["The cast reads the script aloud together.", "The audience watches a full performance.", "The set is built."]],
   ["What does downstage mean?", "the area nearest the audience", ["the area nearest the audience", "the area furthest from the audience", "the space under the stage"]],
   ["What does working off book mean?", "acting without holding the script", ["acting without holding the script", "reading only the stage directions", "ignoring the director"]],
   ["What is a dress rehearsal?", "a full performance in costume before opening night", ["a full performance in costume before opening night", "a rehearsal for the costume designer only", "the first read-through"]],
   ["What does a prompter do?", "helps actors who forget their lines", ["helps actors who forget their lines", "sells tickets", "controls the lighting"]],
  ],
  glossario=[["vision", "visão", "visión", "a clear idea of how something should be"], ["sloped", "inclinado", "inclinado", "not flat, at an angle"], ["off book", "sem o roteiro", "sin el texto", "without holding the script"], ["warm-up", "aquecimento", "calentamiento", "exercises before an activity"], ["rewarding", "gratificante", "gratificante", "giving satisfaction"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um texto (cerca de 150 palavras) como diretor(a) de uma peça amadora, enviando notas ao elenco depois de um ensaio: o que funcionou, o que precisa melhorar e lembretes práticos. Use pelo menos oito expressões da lição.",
   es="Escribe un texto (unas 150 palabras) como director(a) de una obra de aficionados, enviando notas al reparto después de un ensayo: qué funcionó, qué hay que mejorar y recordatorios prácticos. Usa al menos ocho expresiones de la lección.",
   en="Write a text (about 150 words) as the director of an amateur play, sending notes to the cast after a rehearsal: what worked, what needs improving and practical reminders. Use at least eight expressions from the lesson."),
  min=150, usar=["rehearsal", "learnt your lines", "cue", "the wings", "hold the pause", "cheat out", "props", "from the top"],
  modelo="Dear all,\n\nThank you for a lively rehearsal last night. Act one is really taking shape, and most of you have now learnt your lines, so from next week we will work completely off book.\n\nA few notes. Tomás, you missed your cue twice in scene three; please enter from the wings as soon as Mrs Goñi asks about the vicar. Everyone in the wardrobe scene: hold the pause before the door opens. The longer we wait, the bigger the laugh. When you speak to each other across the stage, remember to cheat out a little, so the audience can see your faces. And please project: Gorka reports that the back row missed several jokes.\n\nPractical reminders: Gorka will check all props before each run, but if you move the teapot, put it back. Costumes arrive on Monday.\n\nOn Thursday we will start from the top and run the whole play without stopping. Well done, everyone.\n\nXabier",
  dicas=dict(pt="Thank you for a… rehearsal last night · … is really taking shape, and most of you have now learnt your lines · A few notes. …, you missed your cue…; please enter from the wings as soon as… · hold the pause before… · remember to cheat out a little, so… · And please project · Practical reminders: … props… · On Thursday we will start from the top…", es="Thank you for a… rehearsal last night · … is really taking shape, and most of you have now learnt your lines · A few notes. …, you missed your cue…; please enter from the wings as soon as… · hold the pause before… · remember to cheat out a little, so… · And please project · Practical reminders: … props… · On Thursday we will start from the top…", en="Thank you for a… rehearsal last night · … is really taking shape, and most of you have now learnt your lines · A few notes. …, you missed your cue…; please enter from the wings as soon as… · hold the pause before… · remember to cheat out a little, so… · And please project · Practical reminders: … props… · On Thursday we will start from the top…"),
 ),
 ex=[
  ["Xabier is ___ the play.", "directing", ["directing", "detecting", "dictating"]],
  ["Tonight is just a ___.", "read-through", ["read-through", "walk-through", "breakthrough"]],
  ["Mrs Goñi has already learnt her ___.", "lines", ["lines", "lions", "loins"]],
  ["Tomás, your ___ is \"Where is the vicar?\"", "cue", ["cue", "queue's", "clue"]],
  ["You enter from the ___.", "wings", ["wings", "winds", "wigs"]],
  ["Can we take it ___ \"Where is the vicar?\"", "from", ["from", "of", "since"]],
  ["Let's ___ that scene again.", "run", ["run", "ruin", "rent"]],
  ["___ that pause before you open the wardrobe.", "Hold", ["Hold", "Fold", "Hide"]],
  ["Gorka is doing ___ and lighting.", "props", ["props", "prompts", "drops"]],
  ["If I cheat ___ a little, they can see my face.", "out", ["out", "in", "off"]],
  ["Tomás is terrified of ___ on opening night.", "drying", ["drying", "crying", "trying"]],
  ["Now, from the ___, everyone.", "top", ["top", "tip", "start's"]],
 ],
 ex2=[
  ["The director shares their ___.", "vision", ["vision", "version", "revision"]],
  ["Stages used to be ___.", "sloped", ["sloped", "slopped", "stopped"]],
  ["Later, actors work off ___.", "book", ["book", "script's", "look"]],
  ["Actors do a physical ___.", "warm-up", ["warm-up", "workup", "wake-up"]],
  ["Rehearsals are very ___.", "rewarding", ["rewarding", "rewriting", "regarding"]],
  ["A person who reminds actors of their lines: a ___.", "prompter", ["prompter", "promoter", "printer"]],
  ["Fear before performing: stage ___.", "fright", ["fright", "flight", "freight"]],
  ["Behind the stage: ___.", "backstage", ["backstage", "backpack", "backstroke"]],
 ],
 falar=[
  ["I'm directing, God help me.", "Eu vou dirigir, que Deus me ajude.", "Dirijo yo, que Dios me ayude."],
  ["Read your lines, don't act yet.", "Leiam suas falas, não atuem ainda.", "Leed vuestro texto, no actuéis todavía."],
  ["I've already learnt my lines.", "Já decorei minhas falas.", "Ya me he aprendido mi texto."],
  ["Sorry, I missed my cue.", "Desculpa, perdi minha deixa.", "Perdón, se me ha pasado el pie."],
  ["Let's run that scene again.", "Vamos passar essa cena de novo.", "Vamos a repasar esa escena otra vez."],
  ["Hold that pause.", "Segure aquela pausa.", "Aguanta la pausa."],
  ["I'm not going on stage.", "Não vou subir no palco.", "No voy a salir al escenario."],
  ["What if I forget everything?", "E se eu esquecer tudo?", "¿Y si se me olvida todo?"],
  ["Stage fright is normal.", "Medo de palco é normal.", "El miedo escénico es normal."],
  ["I want the back row to hear every word.", "Quero que a última fila ouça cada palavra.", "Quiero que la última fila oiga cada palabra."],
 ],
 trans=[
  ["neg", "Gorka is going on stage.", ["Gorka isn't going on stage.", "Gorka is not going on stage."]],
  ["perg", "Mrs Goñi has learnt her lines.", ["Has Mrs Goñi learnt her lines?"]],
  ["sujeito", "The actor enters from the wings.", ["The actors enter from the wings."], "The actors"],
  ["corrigir", "Sorry, I lost my cue.", ["Sorry, I missed my cue."]],
  ["corrigir", "Can we take it since \"Where is the vicar?\"", ["Can we take it from \"Where is the vicar?\""]],
  ["corrigir", "Make sure that the props is in the right place.", ["Make sure that the props are in the right place.", "Make sure the props are in the right place."]],
  ["corrigir", "I'm terrified to dry on opening night.", ["I'm terrified of drying on opening night."]],
  ["completar", "(…o bigode falso) …the fake ___", ["moustache", "mustache"]],
  ["completar", "(…a deixa do Tomás) …Tomás's ___", ["cue"]],
  ["completar", "(…a última fila do teatro) …the theatre's back ___", ["row"]],
 ],
))

L.append(dict(
 id=1824, tit="Lights, camera, action: the language of film", pt="A linguagem do cinema: vocabulário técnico (a shot, a close-up, a wide shot, a tracking shot, a point-of-view shot, the cut, editing, a montage, the soundtrack, the score, cinematography, lighting, framing, mise-en-scène) e como analisar uma cena (The camera lingers on… · The scene cuts to… · The lighting creates… · We're placed in…'s position) — o Raj analisa uma cena com o círculo", es="El lenguaje del cine: vocabulario técnico (a shot, a close-up, a wide shot, a tracking shot, a point-of-view shot, the cut, editing, a montage, the soundtrack, the score, cinematography, lighting, framing, mise-en-scène) y cómo analizar una escena (The camera lingers on… · The scene cuts to… · The lighting creates… · We're placed in…'s position): Raj analiza una escena con el círculo", en="The language of film: technical vocabulary (a shot, a close-up, a wide shot, a tracking shot, a point-of-view shot, the cut, editing, a montage, the soundtrack, the score, cinematography, lighting, framing, mise-en-scène) and how to analyse a scene (The camera lingers on… · The scene cuts to… · The lighting creates… · We're placed in…'s position) — Raj analyses a scene with the circle",
 cenas=[dict(pt="Plano a plano", es="Plano a plano", en="Shot by shot"), dict(pt="A trilha sonora", es="La banda sonora", en="The soundtrack")],
 dlg=[
  ["Raj", "For film month, I've chosen one scene to analyse shot by shot. Watch it once just for pleasure, then we'll take it apart.", "Para o mês do cinema, escolhi uma cena para analisar plano a plano. Assistam uma vez só por prazer, depois vamos desmontá-la.", "Para el mes del cine he elegido una escena para analizarla plano a plano. Vedla una vez solo por placer y luego la desmontamos."],
  ["Amaia", "It opens with a wide shot of the village at dawn. We see the whole landscape, and the character is tiny in the corner of the frame.", "Começa com um plano geral da aldeia ao amanhecer. Vemos a paisagem inteira, e o personagem é minúsculo no canto do quadro.", "Empieza con un plano general del pueblo al amanecer. Vemos todo el paisaje y el personaje es diminuto en una esquina del encuadre."],
  ["Raj", "Exactly. The framing tells us he's lonely and insignificant before anyone says a word. Then it cuts to a close-up of his hands.", "Exatamente. O enquadramento nos diz que ele é solitário e insignificante antes de alguém dizer uma palavra. Depois corta para um close nas mãos dele.", "Exacto. El encuadre nos dice que está solo y que es insignificante antes de que nadie diga una palabra. Luego corta a un primer plano de sus manos."],
  ["Tomás", "And the camera lingers on his hands for a long time. They're shaking. That's how we know he's frightened.", "E a câmera se demora nas mãos dele por muito tempo. Estão tremendo. É assim que sabemos que ele está com medo.", "Y la cámara se recrea en sus manos mucho rato. Le tiemblan. Así sabemos que tiene miedo."],
  ["Mr Callan", "Then there's a long tracking shot: the camera follows him through the streets without a single cut. It must have taken weeks to rehearse.", "Depois há um longo travelling: a câmera o segue pelas ruas sem um único corte. Deve ter levado semanas para ensaiar.", "Luego hay un largo travelling: la cámara lo sigue por las calles sin un solo corte. Debieron de tardar semanas en ensayarlo."],
  ["Pau", "And at the end, a point-of-view shot. We see the door through his eyes, so we're placed in his position. We feel his fear.", "E no fim, um plano subjetivo. Vemos a porta pelos olhos dele, então somos colocados na posição dele. Sentimos o medo dele.", "Y al final, un plano subjetivo. Vemos la puerta a través de sus ojos, así que nos ponen en su lugar. Sentimos su miedo."],
  ["Iratxe", "The lighting creates a lot of the atmosphere too. Cold blue light outside, warm yellow light inside the house.", "A iluminação cria boa parte da atmosfera também. Luz azul fria lá fora, luz amarela quente dentro da casa.", "La iluminación crea gran parte de la atmósfera también. Luz azul y fría fuera, luz amarilla y cálida dentro de la casa."],
  ["Raj", "That's cinematography: the art of light, colour and camera. And mise-en-scène is everything placed in front of the camera: set, costumes, actors' positions.", "Isso é a direção de fotografia: a arte da luz, da cor e da câmera. E mise-en-scène é tudo o que é colocado diante da câmera: cenário, figurinos, posição dos atores.", "Eso es la fotografía: el arte de la luz, el color y la cámara. Y la puesta en escena es todo lo que se coloca delante de la cámara: decorado, vestuario, posición de los actores."],
 ],
 cena2=[
  ["Gorka", "I only noticed the music. When the violins started, I knew something terrible was about to happen.", "Eu só reparei na música. Quando os violinos começaram, soube que algo terrível estava para acontecer.", "Yo solo me fijé en la música. Cuando empezaron los violines, supe que iba a pasar algo terrible."],
  ["Raj", "That's the score: the music composed for the film. The soundtrack includes everything you hear, including dialogue and sound effects.", "Essa é a trilha original: a música composta para o filme. A trilha sonora inclui tudo o que se ouve, incluindo diálogos e efeitos sonoros.", "Esa es la música original: la compuesta para la película. La banda sonora incluye todo lo que oyes, diálogos y efectos de sonido incluidos."],
  ["Mrs Goñi", "And the silence. The most frightening moment had no music at all.", "E o silêncio. O momento mais assustador não tinha música nenhuma.", "Y el silencio. El momento más aterrador no tenía música."],
  ["Raj", "Excellent point. Editing is about what you leave out as much as what you keep.", "Excelente observação. A edição tem a ver tanto com o que se deixa de fora quanto com o que se mantém.", "Muy buena observación. El montaje tiene que ver tanto con lo que se deja fuera como con lo que se conserva."],
 ],
 voc=[
  ["shot by shot", "plano a plano", "plano a plano", "examining each camera shot in turn"],
  ["take apart", "desmontar", "desmontar", "separate into pieces to examine"],
  ["wide shot", "plano geral", "plano general", "a shot showing a large area"],
  ["frame", "quadro, enquadramento", "encuadre", "the edges of the image on screen"],
  ["framing", "enquadramento", "encuadre", "how people and objects are placed in the image"],
  ["cut to", "cortar para", "cortar a", "change suddenly to another shot"],
  ["close-up", "close, primeiro plano", "primer plano", "a shot taken very near the subject"],
  ["linger on", "demorar-se em", "recrearse en", "stay on something for a long time"],
  ["tracking shot", "travelling", "travelling", "a shot in which the camera moves with the subject"],
  ["point-of-view shot", "plano subjetivo", "plano subjetivo", "a shot showing what a character sees"],
  ["atmosphere", "atmosfera", "atmósfera", "the mood or feeling of a place"],
  ["cinematography", "direção de fotografia", "fotografía (cine)", "the art of filming and lighting"],
  ["mise-en-scène", "mise-en-scène", "puesta en escena", "everything placed in front of the camera"],
  ["score", "trilha original", "música original", "music composed for a film"],
  ["soundtrack", "trilha sonora", "banda sonora", "all the sound in a film"],
  ["editing", "edição, montagem", "montaje", "selecting and joining shots"],
 ],
 gram=dict(
  pt="<b>Analisar uma cena de filme</b><br>• <i>It opens with a wide shot of… · Then it cuts to a close-up of… · The camera lingers on…</i><br>• <i>We see the door through his eyes, so we're placed in his position. · The lighting creates…</i><br>• <i>The framing tells us he's lonely before anyone says a word.</i>" + HR +
     "<b>Vocabulário de cinema</b><br>• planos: <i>wide shot · medium shot · close-up · tracking shot · point-of-view shot · an overhead shot</i><br>• <i>the cut · editing · a montage · cinematography · framing · mise-en-scène · the score · the soundtrack</i>" + HR +
     "<b>Dedução no passado</b><br>• <i>It must have taken weeks to rehearse.</i>" + HR +
     "<b>as much as</b><br>• <i>Editing is about what you leave out as much as what you keep.</i>",
  es="<b>Analizar una escena de película</b><br>• <i>It opens with a wide shot of… · Then it cuts to a close-up of… · The camera lingers on…</i><br>• <i>We see the door through his eyes, so we're placed in his position. · The lighting creates…</i><br>• <i>The framing tells us he's lonely before anyone says a word.</i>" + HR +
     "<b>Vocabulario de cine</b><br>• planos: <i>wide shot · medium shot · close-up · tracking shot · point-of-view shot · an overhead shot</i><br>• <i>the cut · editing · a montage · cinematography · framing · mise-en-scène · the score · the soundtrack</i>" + HR +
     "<b>Deducción en pasado</b><br>• <i>It must have taken weeks to rehearse.</i>" + HR +
     "<b>as much as</b><br>• <i>Editing is about what you leave out as much as what you keep.</i>",
  en="<i>It opens with a wide shot · cuts to a close-up · The camera lingers on · We're placed in his position · The lighting creates…</i>" + HR +
     "<i>wide shot · close-up · tracking shot · POV shot · cut · editing · cinematography · framing · mise-en-scène · score · soundtrack</i>" + HR +
     "<i>must have taken weeks</i>" + HR +
     "<i>what you leave out as much as what you keep</i>",
 ),
 leitura=dict(
  tit="How films speak",
  texto="Film is often described as a visual language. Just as writers choose words and sentence structures, filmmakers choose shots, angles, movements, lighting and editing, and these choices shape how audiences understand and feel about what they see. Learning the basic vocabulary of film analysis allows viewers to notice techniques that usually work below the level of conscious awareness.\n\nThe fundamental unit of film is the shot: a continuous piece of footage between two cuts. Shots are often classified by distance. A wide or long shot shows a large area, establishing setting and showing characters in relation to their surroundings; an opening wide shot is often called an establishing shot. A medium shot typically shows a character from the waist up, suitable for conversation. A close-up isolates a face or object, directing attention and intensifying emotion. Camera angles also carry meaning: a low-angle shot, looking up at a character, can make them appear powerful or threatening, while a high-angle shot can make them seem small or vulnerable.\n\nCamera movement adds further possibilities. In a tracking shot, the camera moves alongside or behind a subject, often immersing viewers in a space; extended tracking shots without cuts have become admired displays of technical skill. A point-of-view shot shows what a character sees, encouraging identification with their perspective.\n\nEditing, the selection and arrangement of shots, is sometimes described as the most distinctive feature of cinema. In the 1920s, Soviet filmmakers such as Sergei Eisenstein theorised montage, arguing that meaning arises from the collision of images. A well-known demonstration associated with the director Lev Kuleshov suggested that audiences interpret the same neutral face differently depending on the shot that precedes or follows it. Most mainstream films use continuity editing, designed to make cuts nearly invisible so that viewers follow the story without noticing technique.\n\nThe term mise-en-scène, borrowed from theatre, refers to everything placed within the frame: setting, props, costumes, lighting and the positioning and performance of actors. Cinematography covers the photographic aspects: camera, lens, colour and light. Finally, sound plays a vital role. The soundtrack includes dialogue, sound effects and music; the score, composed specifically for the film, can create suspense, signal danger or intensify emotion. Silence, used strategically, can be equally powerful.\n\nNone of these techniques has a fixed meaning. A close-up can express love or terror; a long take can feel peaceful or unbearably tense. As with literature, interpretation depends on context.",
  perguntas=[
   ["What is a shot?", "a continuous piece of footage between two cuts", ["a continuous piece of footage between two cuts", "a type of camera", "the whole film"]],
   ["What can a low-angle shot suggest?", "that a character is powerful or threatening", ["that a character is powerful or threatening", "that a character is small", "that it is night"]],
   ["What did Eisenstein argue about montage?", "Meaning arises from the collision of images.", ["Meaning arises from the collision of images.", "Editing should be invisible.", "Films need no cuts."]],
   ["What is continuity editing designed to do?", "make cuts nearly invisible", ["make cuts nearly invisible", "shock the audience", "remove the soundtrack"]],
   ["What does the text say about techniques' meanings?", "They depend on context.", ["They depend on context.", "Each has one fixed meaning.", "They have no meaning."]],
  ],
  glossario=[["footage", "filmagem, imagens", "metraje, imágenes", "recorded film material"], ["establishing shot", "plano de ambientação", "plano de situación", "a shot that shows where a scene takes place"], ["immerse", "imergir", "sumergir", "involve completely"], ["collision", "colisão", "choque, colisión", "a violent meeting of two things"], ["long take", "plano longo", "plano secuencia", "a shot that lasts a long time without cuts"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um parágrafo (cerca de 150 palavras) analisando uma cena de um filme ou série que você conhece bem: os planos, os movimentos de câmera, a iluminação e o som, e o efeito que criam. Use pelo menos oito expressões da lição.",
   es="Escribe un párrafo (unas 150 palabras) analizando una escena de una película o serie que conozcas bien: los planos, los movimientos de cámara, la iluminación y el sonido, y el efecto que crean. Usa al menos ocho expresiones de la lección.",
   en="Write a paragraph (about 150 words) analysing a scene from a film or series you know well: the shots, camera movements, lighting and sound, and the effect they create. Use at least eight expressions from the lesson."),
  min=150, usar=["opens with a wide shot", "cuts to", "close-up", "lingers on", "tracking shot", "point-of-view shot", "The lighting creates", "score"],
  modelo="One scene I find unforgettable comes from Walter Salles's Central do Brasil. It opens with a wide shot of a crowded railway station in Rio, where the main character, Dora, is almost lost among hundreds of travellers. The scene then cuts to a series of close-ups of people dictating letters to her, each face filling the frame for a few seconds. The camera lingers on their expressions, so that we feel the hope and loneliness behind each message. Later, a long tracking shot follows Dora as she walks home through the noisy streets, and we sense how tired and cynical she has become. At one point, there is a point-of-view shot from a young boy watching her, which places us in his position and prepares us for the relationship at the heart of the film. The lighting creates a harsh, dusty atmosphere, while the gentle piano score suggests the tenderness that the characters themselves cannot yet express.",
  dicas=dict(pt="One scene I find unforgettable comes from… · It opens with a wide shot of…, where… · The scene then cuts to a series of close-ups of… · The camera lingers on their expressions, so that… · Later, a long tracking shot follows… · At one point, there is a point-of-view shot from…, which places us in his position · The lighting creates…, while the… score suggests…", es="One scene I find unforgettable comes from… · It opens with a wide shot of…, where… · The scene then cuts to a series of close-ups of… · The camera lingers on their expressions, so that… · Later, a long tracking shot follows… · At one point, there is a point-of-view shot from…, which places us in his position · The lighting creates…, while the… score suggests…", en="One scene I find unforgettable comes from… · It opens with a wide shot of…, where… · The scene then cuts to a series of close-ups of… · The camera lingers on their expressions, so that… · Later, a long tracking shot follows… · At one point, there is a point-of-view shot from…, which places us in his position · The lighting creates…, while the… score suggests…"),
 ),
 ex=[
  ["Raj will analyse the scene shot by ___.", "shot", ["shot", "shut", "shoot"]],
  ["Watch it once, then we'll take it ___.", "apart", ["apart", "aside", "away"]],
  ["It opens with a ___ shot of the village.", "wide", ["wide", "wild", "wise"]],
  ["The character is tiny in the corner of the ___.", "frame", ["frame", "flame", "fame"]],
  ["Then it ___ to a close-up of his hands.", "cuts", ["cuts", "cures", "cubs"]],
  ["The camera ___ on his hands.", "lingers", ["lingers", "fingers", "lingerie's"]],
  ["The camera follows him in a long ___ shot.", "tracking", ["tracking", "trucking", "tricking"]],
  ["It must have ___ weeks to rehearse.", "taken", ["taken", "took", "takes"]],
  ["We see the door through his eyes: a point-of-___ shot.", "view", ["view", "viewer", "vision"]],
  ["The lighting creates the ___.", "atmosphere", ["atmosphere", "hemisphere", "stratosphere"]],
  ["Music composed for the film is the ___.", "score", ["score", "scorn", "store"]],
  ["___ is about what you leave out.", "Editing", ["Editing", "Editor", "Edition"]],
 ],
 ex2=[
  ["Recorded film material: ___.", "footage", ["footage", "foliage", "footing"]],
  ["An opening wide shot is an ___ shot.", "establishing", ["establishing", "estimating", "astonishing"]],
  ["Tracking shots ___ viewers in a space.", "immerse", ["immerse", "emerge", "immense"]],
  ["Montage is the ___ of images.", "collision", ["collision", "collusion", "collection"]],
  ["A shot without cuts that lasts a long time: a long ___.", "take", ["take", "talk", "tale"]],
  ["Everything placed in the frame: mise-en-___.", "scène", ["scène", "scenery's", "seine"]],
  ["The art of filming and lighting: ___.", "cinematography", ["cinematography", "choreography", "cartography"]],
  ["All the sound in a film: the ___.", "soundtrack", ["soundtrack", "racetrack", "soundcheck"]],
 ],
 falar=[
  ["Watch it once just for pleasure.", "Assistam uma vez só por prazer.", "Vedla una vez solo por placer."],
  ["It opens with a wide shot of the village at dawn.", "Começa com um plano geral da aldeia ao amanhecer.", "Empieza con un plano general del pueblo al amanecer."],
  ["Then it cuts to a close-up of his hands.", "Depois corta para um close nas mãos dele.", "Luego corta a un primer plano de sus manos."],
  ["The camera lingers on his hands.", "A câmera se demora nas mãos dele.", "La cámara se recrea en sus manos."],
  ["It must have taken weeks to rehearse.", "Deve ter levado semanas para ensaiar.", "Debieron de tardar semanas en ensayarlo."],
  ["We're placed in his position.", "Somos colocados na posição dele.", "Nos ponen en su lugar."],
  ["The lighting creates a lot of the atmosphere.", "A iluminação cria boa parte da atmosfera.", "La iluminación crea gran parte de la atmósfera."],
  ["I only noticed the music.", "Eu só reparei na música.", "Yo solo me fijé en la música."],
  ["The most frightening moment had no music at all.", "O momento mais assustador não tinha música nenhuma.", "El momento más aterrador no tenía música."],
  ["Editing is about what you leave out.", "A edição tem a ver com o que se deixa de fora.", "El montaje tiene que ver con lo que se deja fuera."],
 ],
 trans=[
  ["neg", "The tracking shot has a cut.", ["The tracking shot doesn't have a cut.", "The tracking shot does not have a cut.", "The tracking shot has no cut."]],
  ["perg", "The camera lingers on his hands.", ["Does the camera linger on his hands?"]],
  ["sujeito", "The close-up shows his fear.", ["The close-ups show his fear."], "The close-ups"],
  ["corrigir", "It must take weeks to rehearse last year.", ["It must have taken weeks to rehearse."]],
  ["corrigir", "The camera lingers in his hands.", ["The camera lingers on his hands."]],
  ["corrigir", "Then it cuts at a close-up.", ["Then it cuts to a close-up."]],
  ["corrigir", "Editing is about what you leave out as much like what you keep.", ["Editing is about what you leave out as much as what you keep."]],
  ["completar", "(…as mãos trêmulas do personagem) …the character's shaking ___", ["hands"]],
  ["completar", "(…a luz azul fria) …the cold blue ___", ["light"]],
  ["completar", "(…os violinos da trilha) …the violins in the ___", ["score"]],
 ],
))

L.append(dict(
 id=1825, tit="From silent films to the Spanish new wave: cinema history and auteurs", pt="História do cinema e cinema de autor: vocabulário (silent film, the talkies, the studio system, Hollywood, neorealism, the French New Wave, an auteur, a signature style, a trademark, a filmography, an homage, ahead of its time) e como descrever o estilo de um diretor (His films are instantly recognisable · She's known for… · A recurring theme in her work is… · It pays homage to…) — o círculo conversa sobre cinema espanhol e brasileiro", es="Historia del cine y cine de autor: vocabulario (silent film, the talkies, the studio system, Hollywood, neorealism, the French New Wave, an auteur, a signature style, a trademark, a filmography, an homage, ahead of its time) y cómo describir el estilo de un director (His films are instantly recognisable · She's known for… · A recurring theme in her work is… · It pays homage to…): el círculo habla de cine español y brasileño", en="Film history and auteur cinema: vocabulary (silent film, the talkies, the studio system, Hollywood, neorealism, the French New Wave, an auteur, a signature style, a trademark, a filmography, an homage, ahead of its time) and how to describe a director's style (His films are instantly recognisable · She's known for… · A recurring theme in her work is… · It pays homage to…) — the circle talks about Spanish and Brazilian cinema",
 cenas=[dict(pt="Do mudo ao falado", es="Del mudo al sonoro", en="From silent to sound"), dict(pt="Autores", es="Autores", en="Auteurs")],
 dlg=[
  ["Mr Callan", "Cinema is only about 130 years old. The first films were silent, with live piano music in the cinema. The talkies arrived in the late 1920s and changed everything.", "O cinema tem só uns 130 anos. Os primeiros filmes eram mudos, com piano ao vivo no cinema. O cinema falado chegou no fim dos anos 1920 e mudou tudo.", "El cine tiene apenas unos 130 años. Las primeras películas eran mudas, con piano en directo en la sala. El cine sonoro llegó a finales de los años veinte y lo cambió todo."],
  ["Raj", "And then Hollywood's studio system controlled everything: the actors, the directors, even the cinemas. Films were made almost like products in a factory.", "E depois o sistema de estúdios de Hollywood controlava tudo: os atores, os diretores, até os cinemas. Os filmes eram feitos quase como produtos numa fábrica.", "Y luego el sistema de estudios de Hollywood lo controlaba todo: los actores, los directores, hasta las salas. Las películas se hacían casi como productos en una fábrica."],
  ["Amaia", "In reaction, after the Second World War, Italian neorealism took cameras into the streets, with real locations and non-professional actors.", "Em reação, depois da Segunda Guerra Mundial, o neorrealismo italiano levou as câmeras para as ruas, com locações reais e atores não profissionais.", "Como reacción, tras la Segunda Guerra Mundial, el neorrealismo italiano sacó las cámaras a la calle, con escenarios reales y actores no profesionales."],
  ["Iratxe", "And then the French New Wave, with directors who saw themselves as auteurs: the true authors of their films, with a personal vision.", "E depois a Nouvelle Vague francesa, com diretores que se viam como autores: os verdadeiros autores dos seus filmes, com uma visão pessoal.", "Y luego la Nouvelle Vague francesa, con directores que se consideraban autores: los verdaderos autores de sus películas, con una visión personal."],
  ["Lucía", "Almodóvar is an auteur. His films are instantly recognisable: bright reds, strong women, melodrama, humour.", "Almodóvar é um autor. Os filmes dele são reconhecíveis na hora: vermelhos vivos, mulheres fortes, melodrama, humor.", "Almodóvar es un autor. Sus películas se reconocen al instante: rojos intensos, mujeres fuertes, melodrama, humor."],
  ["Tomás", "In Brazil, Glauber Rocha led Cinema Novo in the 1960s. His motto was \"a camera in the hand and an idea in the head\".", "No Brasil, Glauber Rocha liderou o Cinema Novo nos anos 1960. O lema dele era \"uma câmera na mão e uma ideia na cabeça\".", "En Brasil, Glauber Rocha encabezó el Cinema Novo en los años sesenta. Su lema era \"una cámara en la mano y una idea en la cabeza\"."],
  ["Mrs Goñi", "And the Basque director Montxo Armendáriz made Tasio, about a charcoal maker in the Navarrese mountains. A recurring theme in his work is rural life disappearing.", "E o diretor basco Montxo Armendáriz fez Tasio, sobre um carvoeiro nas montanhas de Navarra. Um tema recorrente na obra dele é a vida rural desaparecendo.", "Y el director navarro Montxo Armendáriz hizo Tasio, sobre un carbonero de las sierras navarras. Un tema recurrente en su obra es la vida rural que desaparece."],
  ["Gorka", "Tasio! My grandfather knew men like that. That film was ahead of its time.", "Tasio! Meu avô conhecia homens assim. Esse filme estava à frente do seu tempo.", "¡Tasio! Mi abuelo conocía a hombres así. Esa película se adelantó a su tiempo."],
 ],
 cena2=[
  ["Raj", "Many modern directors pay homage to older films: a shot, a line, a whole scene copied with affection.", "Muitos diretores modernos prestam homenagem a filmes antigos: um plano, uma fala, uma cena inteira copiada com carinho.", "Muchos directores actuales rinden homenaje a películas antiguas: un plano, una frase, una escena entera copiada con cariño."],
  ["Mr Callan", "The difference between homage and theft is usually whether you admit it.", "A diferença entre homenagem e roubo geralmente é se você admite.", "La diferencia entre homenaje y robo suele ser si lo reconoces."],
  ["Pau", "So for next week: each of us presents one director, their signature style and one film from their filmography.", "Então para a semana que vem: cada um de nós apresenta um diretor, seu estilo característico e um filme da sua filmografia.", "Entonces, para la semana que viene: cada uno presenta a un director, su estilo propio y una película de su filmografía."],
  ["Gorka", "I'm presenting Armendáriz. And I'm bringing my grandfather's photos of the charcoal kilns.", "Eu vou apresentar o Armendáriz. E vou levar as fotos dos fornos de carvão do meu avô.", "Yo presento a Armendáriz. Y traeré las fotos de las carboneras de mi abuelo."],
 ],
 voc=[
  ["silent film", "filme mudo", "cine mudo", "a film without recorded sound"],
  ["the talkies", "o cinema falado", "el cine sonoro", "early films with recorded speech"],
  ["studio system", "sistema de estúdios", "sistema de estudios", "Hollywood's control of all aspects of filmmaking"],
  ["neorealism", "neorrealismo", "neorrealismo", "Italian films showing ordinary life realistically"],
  ["location", "locação", "escenario real, exteriores", "a real place used for filming"],
  ["non-professional actor", "ator não profissional", "actor no profesional", "an actor without training"],
  ["New Wave", "Nouvelle Vague", "Nouvelle Vague", "a French film movement of the late 1950s and 1960s"],
  ["auteur", "autor (cinema)", "autor (cine)", "a director with a strong personal style"],
  ["instantly recognisable", "reconhecível na hora", "reconocible al instante", "easy to identify immediately"],
  ["motto", "lema", "lema", "a short phrase expressing a belief"],
  ["charcoal maker", "carvoeiro", "carbonero", "a person who makes charcoal from wood"],
  ["recurring theme", "tema recorrente", "tema recurrente", "an idea that appears repeatedly"],
  ["ahead of its time", "à frente do seu tempo", "adelantado a su tiempo", "too modern for the period"],
  ["pay homage to", "prestar homenagem a", "rendir homenaje a", "show respect for by imitation"],
  ["signature style", "estilo característico", "estilo propio", "a style typical of one artist"],
  ["filmography", "filmografia", "filmografía", "the list of a director's or actor's films"],
 ],
 gram=dict(
  pt="<b>Descrever o estilo de um diretor</b><br>• <i>His films are instantly recognisable: bright reds, strong women… · She's known for… · A recurring theme in his work is…</i><br>• <i>It pays homage to… · It was ahead of its time. · his signature style · a trademark shot</i>" + HR +
     "<b>História do cinema</b><br>• <i>silent film → the talkies (late 1920s) → the studio system → Italian neorealism → the French New Wave → Cinema Novo</i>" + HR +
     "<b>see oneself as</b><br>• <i>directors who saw themselves as auteurs</i>" + HR +
     "<b>Reação e consequência</b><br>• <i>In reaction, … · This changed everything.</i>",
  es="<b>Describir el estilo de un director</b><br>• <i>His films are instantly recognisable: bright reds, strong women… · She's known for… · A recurring theme in his work is…</i><br>• <i>It pays homage to… · It was ahead of its time. · his signature style · a trademark shot</i>" + HR +
     "<b>Historia del cine</b><br>• <i>silent film → the talkies (late 1920s) → the studio system → Italian neorealism → the French New Wave → Cinema Novo</i>" + HR +
     "<b>see oneself as</b><br>• <i>directors who saw themselves as auteurs</i>" + HR +
     "<b>Reacción y consecuencia</b><br>• <i>In reaction, … · This changed everything.</i>",
  en="<i>instantly recognisable · known for · A recurring theme in his work is… · pays homage to · ahead of its time · signature style</i>" + HR +
     "<i>silent film · talkies · studio system · neorealism · New Wave · Cinema Novo</i>" + HR +
     "<i>saw themselves as auteurs</i>" + HR +
     "<i>In reaction, …</i>",
 ),
 leitura=dict(
  tit="A short history of cinema",
  texto="Cinema is a young art. In December 1895, the Lumière brothers held one of the first public screenings of projected films in Paris, showing short scenes of everyday life such as workers leaving a factory. Within a few years, filmmakers were experimenting with editing, special effects and storytelling. For roughly three decades, films were silent: dialogue appeared on intertitles, and screenings were accompanied by live music, from a single pianist to a full orchestra.\n\nThe arrival of synchronised sound in the late 1920s, popularly dated to The Jazz Singer of 1927, transformed the industry. Some silent stars, whose voices did not suit the new medium, saw their careers collapse. In the decades that followed, Hollywood's studio system dominated world cinema. Major studios controlled production, distribution and exhibition, kept actors and directors under long-term contracts, and produced films efficiently in established genres such as the western, the musical, the gangster film and the romantic comedy.\n\nAfter the Second World War, new movements challenged the Hollywood model. Italian neorealism, represented by films such as Vittorio De Sica's Bicycle Thieves (1948), used real locations and often non-professional actors to depict the hardships of ordinary people in a devastated country. In France, a group of young critics turned filmmakers, including François Truffaut and Jean-Luc Godard, launched the New Wave at the end of the 1950s. They championed the idea of the director as auteur, the true author of a film, whose personal vision and recurring themes could be traced across their body of work, and they experimented with handheld cameras, jump cuts and improvisation.\n\nThese ideas spread worldwide. In Brazil, Cinema Novo directors such as Glauber Rocha and Nelson Pereira dos Santos made politically engaged films about poverty and inequality, often with very limited budgets. In Spain, filmmaking under the Franco dictatorship faced censorship, yet directors such as Luis García Berlanga and Carlos Saura found ways to criticise society through satire and metaphor. After the transition to democracy, Spanish cinema flourished, with Pedro Almodóvar becoming internationally known for his vivid colours, melodrama and complex female characters, and regional filmmakers, including the Navarrese director Montxo Armendáriz, exploring local landscapes and ways of life.\n\nThe auteur theory has been criticised for downplaying the collaborative nature of filmmaking, in which cinematographers, editors, writers and actors all make decisive contributions. Nevertheless, the idea that a film can express an individual artistic vision remains central to how cinema is discussed and celebrated.",
  perguntas=[
   ["What did the Lumière brothers show in 1895?", "short scenes of everyday life", ["short scenes of everyday life", "a feature-length drama", "a talking film"]],
   ["What did The Jazz Singer represent?", "the arrival of synchronised sound", ["the arrival of synchronised sound", "the first colour film", "the end of Hollywood"]],
   ["What did Italian neorealism use?", "real locations and non-professional actors", ["real locations and non-professional actors", "huge studio sets", "animated characters"]],
   ["What idea did the French New Wave champion?", "the director as auteur", ["the director as auteur", "the studio as author", "the actor as director"]],
   ["How has the auteur theory been criticised?", "for downplaying the collaborative nature of filmmaking", ["for downplaying the collaborative nature of filmmaking", "for ignoring directors", "for being too short"]],
  ],
  glossario=[["screening", "exibição", "proyección", "a showing of a film"], ["intertitle", "intertítulo", "intertítulo", "text shown between scenes in silent films"], ["synchronised", "sincronizado", "sincronizado", "happening at the same time"], ["jump cut", "corte seco, jump cut", "salto de montaje", "an abrupt cut within a scene"], ["downplay", "minimizar", "restar importancia a", "make something seem less important"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um parágrafo (cerca de 150 palavras) apresentando um diretor ou diretora de cinema que você admira: seu estilo característico, temas recorrentes e um filme da sua filmografia que recomendaria. Use pelo menos oito expressões da lição.",
   es="Escribe un párrafo (unas 150 palabras) presentando a un director o directora de cine que admires: su estilo propio, temas recurrentes y una película de su filmografía que recomendarías. Usa al menos ocho expresiones de la lección.",
   en="Write a paragraph (about 150 words) introducing a film director you admire: their signature style, recurring themes and one film from their filmography you would recommend. Use at least eight expressions from the lesson."),
  min=150, usar=["auteur", "instantly recognisable", "signature style", "known for", "A recurring theme in", "filmography", "pays homage to", "ahead of its time"],
  modelo="One director I admire is Kleber Mendonça Filho, a Brazilian filmmaker who began as a film critic in Recife. For me, he is a true auteur, and his films are instantly recognisable even though they belong to different genres. His signature style combines slow, carefully framed shots of city streets and buildings with sudden moments of tension or violence. He is known for his use of sound: the noise of construction, traffic and neighbours often tells us as much as the dialogue. A recurring theme in his work is the relationship between people, property and power in Brazilian cities. From his filmography, I would recommend Aquarius, about a retired music critic who refuses to sell her flat to a construction company. In several scenes, the film pays homage to older Brazilian cinema, yet it feels completely contemporary. Some critics found it slow when it came out, but I think it was ahead of its time.",
  dicas=dict(pt="One director I admire is… · For me, he is a true auteur, and his films are instantly recognisable… · His signature style combines… with… · He is known for… · A recurring theme in his work is… · From his filmography, I would recommend… · In several scenes, the film pays homage to… · Some critics found it…, but I think it was ahead of its time", es="One director I admire is… · For me, he is a true auteur, and his films are instantly recognisable… · His signature style combines… with… · He is known for… · A recurring theme in his work is… · From his filmography, I would recommend… · In several scenes, the film pays homage to… · Some critics found it…, but I think it was ahead of its time", en="One director I admire is… · For me, he is a true auteur, and his films are instantly recognisable… · His signature style combines… with… · He is known for… · A recurring theme in his work is… · From his filmography, I would recommend… · In several scenes, the film pays homage to… · Some critics found it…, but I think it was ahead of its time"),
 ),
 ex=[
  ["The first films were ___.", "silent", ["silent", "salient", "slient's"]],
  ["The ___ arrived in the late 1920s.", "talkies", ["talkies", "walkies", "talks's"]],
  ["Hollywood's studio ___ controlled everything.", "system", ["system", "symptom", "sister"]],
  ["Neorealism used real ___.", "locations", ["locations", "vocations", "lotions"]],
  ["They used non-___ actors.", "professional", ["professional", "provisional", "proportional"]],
  ["Directors saw themselves as ___.", "auteurs", ["auteurs", "amateurs", "authors's"]],
  ["Almodóvar's films are instantly ___.", "recognisable", ["recognisable", "reasonable", "recyclable"]],
  ["Glauber Rocha's ___ was \"a camera in the hand\".", "motto", ["motto", "mottle", "moth"]],
  ["Tasio is about a charcoal ___.", "maker", ["maker", "marker", "baker"]],
  ["A ___ theme in his work is rural life.", "recurring", ["recurring", "occurring", "recruiting"]],
  ["That film was ahead of its ___.", "time", ["time", "team", "tide"]],
  ["Directors pay ___ to older films.", "homage", ["homage", "hostage", "home"]],
 ],
 ex2=[
  ["The Lumière brothers held early public ___.", "screenings", ["screenings", "screams", "scrolling"]],
  ["Silent dialogue appeared on ___.", "intertitles", ["intertitles", "subtitles's", "interludes"]],
  ["Sound became ___ with the image.", "synchronised", ["synchronised", "symbolised", "sympathised"]],
  ["The New Wave used ___ cuts.", "jump", ["jump", "jumper", "lump"]],
  ["The theory ___ the work of editors.", "downplays", ["downplays", "downloads", "displays"]],
  ["The list of a director's films: their ___.", "filmography", ["filmography", "photography", "filmmaking"]],
  ["A style typical of one artist: a ___ style.", "signature", ["signature", "signal", "significant"]],
  ["Too modern for the period: ahead of its ___.", "time", ["time", "tune", "turn"]],
 ],
 falar=[
  ["Cinema is only about 130 years old.", "O cinema tem só uns 130 anos.", "El cine tiene apenas unos 130 años."],
  ["The talkies changed everything.", "O cinema falado mudou tudo.", "El cine sonoro lo cambió todo."],
  ["Films were made almost like products in a factory.", "Os filmes eram feitos quase como produtos numa fábrica.", "Las películas se hacían casi como productos en una fábrica."],
  ["Neorealism took cameras into the streets.", "O neorrealismo levou as câmeras para as ruas.", "El neorrealismo sacó las cámaras a la calle."],
  ["His films are instantly recognisable.", "Os filmes dele são reconhecíveis na hora.", "Sus películas se reconocen al instante."],
  ["A camera in the hand and an idea in the head.", "Uma câmera na mão e uma ideia na cabeça.", "Una cámara en la mano y una idea en la cabeza."],
  ["A recurring theme in his work is rural life disappearing.", "Um tema recorrente na obra dele é a vida rural desaparecendo.", "Un tema recurrente en su obra es la vida rural que desaparece."],
  ["That film was ahead of its time.", "Esse filme estava à frente do seu tempo.", "Esa película se adelantó a su tiempo."],
  ["The difference between homage and theft is whether you admit it.", "A diferença entre homenagem e roubo é se você admite.", "La diferencia entre homenaje y robo es si lo reconoces."],
  ["I'm presenting Armendáriz.", "Eu vou apresentar o Armendáriz.", "Yo presento a Armendáriz."],
 ],
 trans=[
  ["neg", "The first films had recorded sound.", ["The first films didn't have recorded sound.", "The first films did not have recorded sound.", "The first films had no recorded sound."]],
  ["perg", "Almodóvar's films are instantly recognisable.", ["Are Almodóvar's films instantly recognisable?"]],
  ["sujeito", "The director saw himself as an auteur.", ["The directors saw themselves as auteurs."], "The directors"],
  ["corrigir", "That film was in front of its time.", ["That film was ahead of its time."]],
  ["corrigir", "Many directors pay homage for older films.", ["Many directors pay homage to older films."]],
  ["corrigir", "A recurrent theme of his work are rural life.", ["A recurring theme in his work is rural life."]],
  ["corrigir", "Directors who saw themselves like auteurs.", ["Directors who saw themselves as auteurs."]],
  ["completar", "(…as fotos do avô do Gorka) …Gorka's grandfather's ___", ["photos", "photographs"]],
  ["completar", "(…o lema de Glauber Rocha) …Glauber Rocha's ___", ["motto"]],
  ["completar", "(…os fornos de carvão) …the charcoal ___", ["kilns"]],
 ],
))

ES = {
 "…o grupo de teatro amador": "…el grupo de teatro aficionado",
 "…os testes de quinta": "…las audiciones del jueves",
 "…o cenário despojado": "…el decorado desnudo",
 "…as cinco filhas de Bernarda": "…las cinco hijas de Bernarda",
 "…a falha fatal do herói": "…el defecto fatal del héroe",
 "…o vigário no guarda-roupa": "…el cura en el armario",
 "…o bigode falso": "…el bigote postizo",
 "…a deixa do Tomás": "…el pie de Tomás",
 "…a última fila do teatro": "…la última fila del teatro",
 "…as mãos trêmulas do personagem": "…las manos temblorosas del personaje",
 "…a luz azul fria": "…la luz azul y fría",
 "…os violinos da trilha": "…los violines de la música original",
 "…as fotos do avô do Gorka": "…las fotos del abuelo de Gorka",
 "…o lema de Glauber Rocha": "…el lema de Glauber Rocha",
 "…os fornos de carvão": "…las carboneras",
}

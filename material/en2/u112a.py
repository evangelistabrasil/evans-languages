# Evans Languages — inglês v2 · B2 · Unidade 112 "Turismo e seu impacto" · lições 1111–1115
L = []
HR = '<hr class="gram-sep">'

L.append(dict(
 id=1111, tit="We were going to fly to Venice, but we took the train instead", pt="Futuro no passado (1): was/were going to (planos que mudaram ou não aconteceram), would (futuro visto do passado, em narrativas e discurso indireto) e was/were + -ing (planos combinados no passado)", es="Futuro en el pasado (1): was/were going to (planes que cambiaron o no ocurrieron), would (futuro visto desde el pasado, en narraciones y estilo indirecto) y was/were + -ing (planes acordados en el pasado)", en="Future in the past (1): was/were going to (plans that changed or didn't happen), would (future seen from the past, in narratives and reported speech) and was/were + -ing (arranged plans in the past)",
 cenas=[dict(pt="As férias que mudaram", es="Las vacaciones que cambiaron", en="The holiday that changed"), dict(pt="Previsões erradas", es="Predicciones fallidas", en="Wrong predictions")],
 dlg=[
  ["Ane", "How was Italy? You were going to fly to Venice, weren't you?", "Como foi a Itália? Vocês iam voar para Veneza, não iam?", "¿Qué tal Italia? Ibais a volar a Venecia, ¿no?"],
  ["Peio", "That was the plan, but we decided to take the train instead. We wanted to reduce our carbon footprint.", "Era o plano, mas decidimos ir de trem. Queríamos reduzir a nossa pegada de carbono.", "Ese era el plan, pero al final decidimos ir en tren. Queríamos reducir nuestra huella de carbono."],
  ["Ane", "All the way from Pamplona? That must have taken ages.", "De Pamplona até lá? Deve ter demorado uma eternidade.", "¿Desde Pamplona? Habrá tardado una eternidad."],
  ["Peio", "Two days, with a night in Marseille. I thought I would get bored, but it was the best part of the trip.", "Dois dias, com uma noite em Marselha. Eu achei que fosse ficar entediado, mas foi a melhor parte da viagem.", "Dos días, con una noche en Marsella. Pensaba que me aburriría, pero fue lo mejor del viaje."],
  ["Ane", "And Venice itself?", "E a própria Veneza?", "¿Y Venecia en sí?"],
  ["Peio", "Incredibly crowded. We were going to visit St Mark's Basilica, but the queue was two hours long.", "Incrivelmente lotada. Íamos visitar a Basílica de São Marcos, mas a fila tinha duas horas.", "Increíblemente abarrotada. Íbamos a ver la basílica de San Marcos, pero la cola era de dos horas."],
  ["Ane", "Did you have to pay the entry fee for day-trippers?", "Vocês tiveram que pagar a taxa de entrada para visitantes de um dia?", "¿Tuvisteis que pagar la tasa de entrada para excursionistas de un día?"],
  ["Peio", "No, because we were staying in a hotel. We were meeting some friends there on the last night, so we booked three nights.", "Não, porque estávamos hospedados num hotel. Íamos encontrar uns amigos lá na última noite, então reservamos três noites.", "No, porque nos alojábamos en un hotel. Habíamos quedado con unos amigos allí la última noche, así que reservamos tres noches."],
 ],
 cena2=[
  ["Ane", "My grandmother always said Venice would sink before I could see it.", "A minha avó sempre dizia que Veneza ia afundar antes que eu pudesse conhecê-la.", "Mi abuela siempre decía que Venecia se hundiría antes de que yo pudiera verla."],
  ["Peio", "Well, it hasn't — they built a flood barrier called MOSE.", "Bom, não afundou — construíram uma barreira contra enchentes chamada MOSE.", "Pues no se ha hundido: construyeron una barrera contra inundaciones llamada MOSE."],
  ["Ane", "I was going to visit it last summer, but I couldn't get time off work.", "Eu ia visitar no verão passado, mas não consegui folga no trabalho.", "Iba a ir el verano pasado, pero no conseguí días libres en el trabajo."],
  ["Peio", "Go in winter. It's much quieter, and you'll see the real city.", "Vá no inverno. É muito mais tranquilo, e você vai ver a cidade de verdade.", "Ve en invierno. Hay mucha menos gente y verás la ciudad de verdad."],
 ],
 voc=[
  ["was going to", "ia (fazer)", "iba a", "planned to (in the past)"],
  ["instead", "em vez disso", "en su lugar", "as an alternative"],
  ["carbon footprint", "pegada de carbono", "huella de carbono", "the CO2 your activities produce"],
  ["take ages", "demorar uma eternidade", "tardar una eternidad", "take a very long time"],
  ["get bored", "ficar entediado", "aburrirse", "become bored"],
  ["crowded", "lotado", "abarrotado", "full of people"],
  ["queue", "fila", "cola", "a line of people waiting"],
  ["entry fee", "taxa de entrada", "tasa de entrada", "money paid to enter"],
  ["day-tripper", "visitante de um dia", "excursionista de un día", "a tourist who doesn't stay overnight"],
  ["stay (in a hotel)", "hospedar-se", "alojarse", "live somewhere temporarily"],
  ["book", "reservar", "reservar", "arrange in advance"],
  ["sink", "afundar", "hundirse", "go below the surface of water"],
  ["flood barrier", "barreira contra enchentes", "barrera contra inundaciones", "a structure that stops flooding"],
  ["time off", "folga", "días libres", "time when you don't work"],
  ["quiet", "tranquilo", "tranquilo", "with few people or little noise"],
  ["trip", "viagem", "viaje", "a journey to a place and back"],
 ],
 gram=dict(
  pt="<b>Was/were going to</b> (plano ou intenção no passado — muitas vezes não aconteceu)<br>• <i>We <b>were going to</b> fly to Venice, but we took the train instead.</i><br>• <i>I <b>was going to</b> call you, but I forgot.</i>" + HR +
     "<b>Would</b> (futuro visto do passado)<br>• Narrativa: <i>I thought I <b>would</b> get bored.</i> · <i>She knew it <b>would</b> be difficult.</i><br>• Discurso indireto: <i>\"Venice will sink.\" → She said Venice <b>would</b> sink.</i>" + HR +
     "<b>Was/were + -ing</b> (combinação fixa no passado)<br>• <i>We <b>were meeting</b> friends on the last night, so we booked three nights.</i>" + HR +
     "<b>Comparando</b><br>• <i>I'm going to visit Venice.</i> (plano atual) → <i>I was going to visit Venice.</i> (plano antigo)<br>• <i>It will be crowded.</i> → <i>I knew it would be crowded.</i>",
  es="<b>Was/were going to</b> (plan o intención en el pasado — a menudo no se cumplió)<br>• <i>We <b>were going to</b> fly to Venice, but we took the train instead.</i><br>• <i>I <b>was going to</b> call you, but I forgot.</i>" + HR +
     "<b>Would</b> (futuro visto desde el pasado)<br>• Narración: <i>I thought I <b>would</b> get bored.</i> · <i>She knew it <b>would</b> be difficult.</i><br>• Estilo indirecto: <i>\"Venice will sink.\" → She said Venice <b>would</b> sink.</i>" + HR +
     "<b>Was/were + -ing</b> (plan acordado en el pasado)<br>• <i>We <b>were meeting</b> friends on the last night, so we booked three nights.</i>" + HR +
     "<b>Comparación</b><br>• <i>I'm going to visit Venice.</i> (plan actual) → <i>I was going to visit Venice.</i> (plan anterior)<br>• <i>It will be crowded.</i> → <i>I knew it would be crowded.</i>",
  en="<i>was/were going to</i> — past plans, often unfulfilled" + HR +
     "<i>would</i> — future from a past viewpoint; reported speech" + HR +
     "<i>was/were + -ing</i> — past arrangements" + HR +
     "<i>going to → was going to · will → would</i>",
 ),
 leitura=dict(
  tit="Venice: the city that was going to disappear",
  texto="For decades, newspapers predicted that Venice would not survive the twenty-first century. The city, built on more than a hundred small islands in a lagoon, was sinking slowly, while sea levels were rising. Floods known as acqua alta became more frequent, and in November 2019 the water reached its second-highest level ever recorded, causing serious damage to homes, shops and historic buildings, including St Mark's Basilica.\nA solution had been planned for a long time. Construction of a system of mobile barriers called MOSE began in 2003, and it was supposed to be finished by 2011. However, the project was delayed by technical problems, rising costs and a corruption scandal. It was finally used for the first time in October 2020, when the barriers rose from the seabed and successfully protected the city from a high tide.\nBut flooding is not the only threat. Venice receives millions of visitors a year, while its historic centre has lost more than half of its residents since the 1950s, with fewer than 50,000 people now living there. Many Venetians say that their city is turning into a theme park, as homes are converted into holiday rentals and local shops are replaced by souvenir stores.\nIn response, the authorities have tried several measures. Large cruise ships, which used to sail through the Giudecca Canal right past St Mark's Square, were banned from the city centre in 2021. In 2024, Venice became the first city in the world to charge day-trippers an entry fee on certain busy days, and limits were placed on the size of tour groups.\nWhether these measures will be enough remains to be seen. What is clear is that the city that was going to disappear under the sea now faces an equally serious challenge: remaining a living city rather than becoming a museum.",
  perguntas=[
   ["What did newspapers predict for decades?", "Venice would not survive the 21st century.", ["Venice would not survive the 21st century.", "Venice would become bigger.", "Tourism would stop."]],
   ["When was MOSE supposed to be finished?", "by 2011", ["by 2011", "by 2003", "by 2030"]],
   ["When was MOSE first used successfully?", "October 2020", ["October 2020", "November 2019", "2003"]],
   ["How has the population of the historic centre changed?", "It has lost more than half of its residents.", ["It has lost more than half of its residents.", "It has doubled.", "It has stayed the same."]],
   ["What did Venice introduce in 2024?", "an entry fee for day-trippers on busy days", ["an entry fee for day-trippers on busy days", "a ban on all tourists", "free public transport"]],
  ],
  glossario=[["lagoon", "laguna", "laguna", "an area of sea water separated by land"], ["seabed", "fundo do mar", "fondo marino", "the floor of the sea"], ["high tide", "maré alta", "marea alta", "when the sea is at its highest level"], ["holiday rental", "aluguel por temporada", "alquiler vacacional", "a home rented to tourists"], ["cruise ship", "navio de cruzeiro", "crucero", "a large ship for holidays"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Conte (cerca de 110 palavras) uma viagem ou um plano que não saiu como você esperava. Use was/were going to, would (I thought it would…) e was/were + -ing para planos combinados.",
   es="Cuenta (unas 110 palabras) un viaje o un plan que no salió como esperabas. Usa was/were going to, would (I thought it would…) y was/were + -ing para planes acordados.",
   en="Describe (about 110 words) a trip or plan that didn't go as you expected. Use was/were going to, would (I thought it would…) and was/were + -ing for arrangements."),
  min=100, usar=["were going to", "I thought it would", "we were meeting", "was going to", "would be", "instead"],
  modelo="Last summer, my friends and I were going to spend a week camping in the Pyrenees. I thought it would be the perfect escape from the heat of the city. We had planned everything carefully: on the second day, we were meeting a mountain guide in Ansó, who was going to take us to a lake above the village. Unfortunately, a heatwave brought violent storms, and the guide cancelled. We knew the paths would be dangerous, so we stayed in a small guesthouse instead. In the end, it wasn't the adventure we had imagined, but we discovered amazing local food and I would happily go back.",
  dicas=dict(pt="Last…, my friends and I were going to… · I thought it would be… · On the second day, we were meeting…, who was going to… · Unfortunately, … · We knew… would be…, so we… instead · In the end, … but…", es="Last…, my friends and I were going to… · I thought it would be… · On the second day, we were meeting…, who was going to… · Unfortunately, … · We knew… would be…, so we… instead · In the end, … but…", en="Last…, my friends and I were going to… · I thought it would be… · On the second day, we were meeting…, who was going to… · Unfortunately, … · We knew… would be…, so we… instead · In the end, … but…"),
 ),
 ex=[
  ["You were ___ to fly to Venice, weren't you?", "going", ["going", "gone", "go"]],
  ["We decided to take the train ___.", "instead", ["instead", "instead of", "inside"]],
  ["We wanted to reduce our carbon ___.", "footprint", ["footprint", "fingerprint", "footstep"]],
  ["That must have taken ___.", "ages", ["ages", "aged", "ageing"]],
  ["I thought I ___ get bored.", "would", ["would", "will", "am"]],
  ["Venice was incredibly ___.", "crowded", ["crowded", "crowd", "crowding"]],
  ["The ___ was two hours long.", "queue", ["queue", "queen", "cue"]],
  ["Did you have to pay the entry ___ for day-trippers?", "fee", ["fee", "free", "feet"]],
  ["We were ___ in a hotel.", "staying", ["staying", "stay", "stayed of"]],
  ["We were ___ some friends there on the last night.", "meeting", ["meeting", "meet", "met of"]],
  ["My grandmother said Venice would ___ before I could see it.", "sink", ["sink", "sank", "sinking"]],
  ["I couldn't get time ___ work.", "off", ["off", "out", "away"]],
 ],
 ex2=[
  ["I ___ going to ring the hotel from Bayonne, but my battery ran out.", "was", ["was", "am", "will"]],
  ["She promised she ___ send me the photos.", "would", ["would", "will", "shall"]],
  ["They were going to ___ married in June, but they postponed it.", "get", ["get", "got", "getting"]],
  ["We knew the museum ___ be closed on Monday.", "would", ["would", "will", "is"]],
  ["\"It will rain.\" → He said it ___ rain.", "would", ["would", "will", "had"]],
  ["We were ___ the ferry at six, so we got up early.", "catching", ["catching", "catch", "caught of"]],
  ["I was going to book a hotel, but I stayed with friends ___.", "instead", ["instead", "instead of", "rather of"]],
  ["Venice was ___ to finish MOSE by 2011.", "supposed", ["supposed", "suppose", "supposing"]],
 ],
 falar=[
  ["You were going to fly to Venice, weren't you?", "Vocês iam voar para Veneza, não iam?", "Ibais a volar a Venecia, ¿no?"],
  ["We decided to take the train instead.", "Decidimos ir de trem.", "Al final decidimos ir en tren."],
  ["That must have taken ages.", "Deve ter demorado uma eternidade.", "Habrá tardado una eternidad."],
  ["I thought I would get bored, but it was the best part of the trip.", "Eu achei que fosse ficar entediado, mas foi a melhor parte da viagem.", "Pensaba que me aburriría, pero fue lo mejor del viaje."],
  ["We were going to visit St Mark's Basilica, but the queue was two hours long.", "Íamos visitar a Basílica de São Marcos, mas a fila tinha duas horas.", "Íbamos a ver la basílica de San Marcos, pero la cola era de dos horas."],
  ["We were meeting some friends there on the last night.", "Íamos encontrar uns amigos lá na última noite.", "Habíamos quedado con unos amigos allí la última noche."],
  ["My grandmother always said Venice would sink.", "A minha avó sempre dizia que Veneza ia afundar.", "Mi abuela siempre decía que Venecia se hundiría."],
  ["I was going to visit it last summer.", "Eu ia visitar no verão passado.", "Iba a ir el verano pasado."],
  ["I couldn't get time off work.", "Não consegui folga no trabalho.", "No conseguí días libres en el trabajo."],
  ["Go in winter. It's much quieter.", "Vá no inverno. É muito mais tranquilo.", "Ve en invierno. Hay mucha menos gente."],
 ],
 trans=[
  ["neg", "We were going to take the train.", ["We weren't going to take the train.", "We were not going to take the train."]],
  ["perg", "They were going to fly to Venice.", ["Were they going to fly to Venice?"]],
  ["sujeito", "I thought I would get bored.", ["My brother thought he would get bored."], "My brother"],
  ["corrigir", "I was going to visiting Venice last year.", ["I was going to visit Venice last year."]],
  ["corrigir", "She said the trip will be expensive, and it was.", ["She said the trip would be expensive, and it was."]],
  ["corrigir", "We took the bus instead of.", ["We took the bus instead."]],
  ["corrigir", "I thought it will be easy, but it wasn't.", ["I thought it would be easy, but it wasn't."]],
  ["completar", "(…taxa de entrada) …an entry ___", ["fee"]],
  ["completar", "(…reduzir a nossa pegada) …reduce our carbon ___", ["footprint"]],
  ["completar", "(…folga) …time ___", ["off"]],
 ],
))

L.append(dict(
 id=1112, tit="We were about to leave when the volcano erupted", pt="Futuro no passado (2): was/were about to (prestes a), was on the point of + -ing, was due to (programado para), was/were to (destino, planos formais) e was to have + particípio (plano que não se cumpriu)", es="Futuro en el pasado (2): was/were about to (a punto de), was on the point of + -ing, was due to (previsto para), was/were to (destino, planes formales) y was to have + participio (plan que no se cumplió)", en="Future in the past (2): was/were about to, was on the point of + -ing, was due to (scheduled), was/were to (destiny, formal plans) and was to have + past participle (unfulfilled plan)",
 cenas=[dict(pt="O voo cancelado", es="El vuelo cancelado", en="The cancelled flight"), dict(pt="Destinos", es="Destinos", en="Destiny")],
 dlg=[
  ["Maialen", "Remember when the Icelandic volcano erupted in 2010? I was stuck in Dublin for six days.", "Lembra quando o vulcão islandês entrou em erupção em 2010? Fiquei presa em Dublin por seis dias.", "¿Te acuerdas de cuando entró en erupción el volcán islandés en 2010? Me quedé atrapada en Dublín seis días."],
  ["Iker", "Really? What happened?", "Sério? O que aconteceu?", "¿En serio? ¿Qué pasó?"],
  ["Maialen", "I was about to board my flight when they announced that all flights were cancelled because of the ash cloud.", "Eu estava prestes a embarcar no meu voo quando anunciaram que todos os voos estavam cancelados por causa da nuvem de cinzas.", "Estaba a punto de embarcar cuando anunciaron que todos los vuelos se cancelaban por la nube de ceniza."],
  ["Iker", "And you couldn't get another one?", "E você não conseguiu outro?", "¿Y no pudiste coger otro?"],
  ["Maialen", "No. European airspace was closed. I was due to start a new job the following Monday!", "Não. O espaço aéreo europeu estava fechado. Eu tinha que começar um emprego novo na segunda-feira seguinte!", "No. El espacio aéreo europeo estaba cerrado. ¡Tenía previsto empezar un trabajo nuevo el lunes siguiente!"],
  ["Iker", "Wow. Did you lose the job?", "Nossa. Você perdeu o emprego?", "Vaya. ¿Perdiste el trabajo?"],
  ["Maialen", "No, luckily my new boss was very understanding. I was on the point of giving up and taking a ferry, but the flights restarted.", "Não, por sorte o meu novo chefe foi muito compreensivo. Eu estava a ponto de desistir e pegar uma balsa, mas os voos voltaram.", "No, por suerte mi nuevo jefe fue muy comprensivo. Estuve a punto de rendirme y coger un ferri, pero se reanudaron los vuelos."],
  ["Iker", "And that's how you came to work in Pamplona.", "E foi assim que você veio trabalhar em Pamplona.", "Y así fue como acabaste trabajando en Pamplona."],
 ],
 cena2=[
  ["Maialen", "That job was to change my life. It's where I met my partner.", "Aquele emprego ia mudar a minha vida. Foi lá que conheci o meu companheiro.", "Aquel trabajo iba a cambiarme la vida. Allí conocí a mi pareja."],
  ["Iker", "So the volcano almost ruined your love story!", "Então o vulcão quase arruinou a sua história de amor!", "¡O sea que el volcán casi arruina tu historia de amor!"],
  ["Maialen", "Exactly. And the conference I was to have attended in Dublin was cancelled too.", "Exatamente. E a conferência a que eu deveria ter ido em Dublin também foi cancelada.", "Exacto. Y el congreso al que iba a haber asistido en Dublín también se canceló."],
  ["Iker", "Six days in Dublin with nothing to do? There are worse places to be stuck!", "Seis dias em Dublin sem nada para fazer? Há lugares piores para ficar preso!", "¿Seis días en Dublín sin nada que hacer? ¡Hay sitios peores donde quedarse atrapado!"],
 ],
 voc=[
  ["volcano", "vulcão", "volcán", "a mountain that can erupt"],
  ["erupt", "entrar em erupção", "entrar en erupción", "throw out lava and ash"],
  ["stuck", "preso, encalhado", "atrapado", "unable to move or leave"],
  ["be about to", "estar prestes a", "estar a punto de", "be going to do very soon"],
  ["board", "embarcar", "embarcar", "get on a plane, ship or train"],
  ["announce", "anunciar", "anunciar", "say publicly"],
  ["ash cloud", "nuvem de cinzas", "nube de ceniza", "a cloud of volcanic dust"],
  ["airspace", "espaço aéreo", "espacio aéreo", "the sky above a country"],
  ["be due to", "estar programado para", "estar previsto que", "be scheduled to"],
  ["understanding", "compreensivo", "comprensivo", "sympathetic"],
  ["on the point of", "a ponto de", "a punto de", "very close to doing"],
  ["give up", "desistir", "rendirse", "stop trying"],
  ["ferry", "balsa, ferry", "ferri", "a boat carrying people and vehicles"],
  ["restart", "recomeçar", "reanudarse", "start again"],
  ["ruin", "arruinar", "arruinar", "destroy"],
  ["attend", "comparecer, assistir", "asistir", "be present at"],
 ],
 gram=dict(
  pt="<b>Was/were about to + infinitivo</b> (prestes a — algo interrompe)<br>• <i>I <b>was about to</b> board when they announced the cancellation.</i><br>• <i>was on the point of + -ing</i> (mais enfático): <i>I was on the point of giving up.</i>" + HR +
     "<b>Was/were due to</b> (programado, horário oficial)<br>• <i>I <b>was due to</b> start a new job on Monday.</i> · <i>The train was due at 6.</i>" + HR +
     "<b>Was/were to + infinitivo</b> (formal)<br>• Plano oficial: <i>The president <b>was to</b> visit Bilbao in May.</i><br>• Destino (narrativa): <i>That job <b>was to</b> change my life.</i> (o que aconteceu depois)" + HR +
     "<b>Was to have + particípio</b> (plano que não se cumpriu)<br>• <i>The conference I <b>was to have attended</b> was cancelled.</i><br>• Também: <i>was supposed to · was meant to</i>",
  es="<b>Was/were about to + infinitivo</b> (a punto de — algo lo interrumpe)<br>• <i>I <b>was about to</b> board when they announced the cancellation.</i><br>• <i>was on the point of + -ing</i> (más enfático): <i>I was on the point of giving up.</i>" + HR +
     "<b>Was/were due to</b> (previsto, horario oficial)<br>• <i>I <b>was due to</b> start a new job on Monday.</i> · <i>The train was due at 6.</i>" + HR +
     "<b>Was/were to + infinitivo</b> (formal)<br>• Plan oficial: <i>The president <b>was to</b> visit Bilbao in May.</i><br>• Destino (narración): <i>That job <b>was to</b> change my life.</i> (lo que pasó después)" + HR +
     "<b>Was to have + participio</b> (plan que no se cumplió)<br>• <i>The conference I <b>was to have attended</b> was cancelled.</i><br>• También: <i>was supposed to · was meant to</i>",
  en="<i>was about to · was on the point of -ing</i>" + HR +
     "<i>was due to</i> — scheduled" + HR +
     "<i>was to</i> — formal plan / destiny" + HR +
     "<i>was to have + pp</i> — unfulfilled plan",
 ),
 leitura=dict(
  tit="The volcano that grounded Europe",
  texto="In April 2010, an Icelandic volcano with a name few foreigners could pronounce — Eyjafjallajökull — erupted beneath a glacier. The combination of hot lava and melting ice produced a huge cloud of fine volcanic ash, which strong winds carried south-east towards mainland Europe.\nVolcanic ash is extremely dangerous for aircraft. It can melt inside jet engines and cause them to fail. As a precaution, authorities closed large parts of European airspace for several days. Around 100,000 flights were cancelled, and an estimated ten million passengers were affected. It was the biggest disruption to air travel in Europe since the Second World War.\nThe consequences were felt far beyond the airports. Travellers who were about to return home found themselves stuck for days, sleeping on airport floors or paying high prices for hotels. People who were due to attend weddings, funerals or job interviews missed them. Exporters of fresh flowers and fruit in Kenya lost millions as their goods rotted. Football teams travelled across the continent by coach to play their matches; one famous team made a journey of more than twenty hours by road.\nThe crisis also inspired creativity. Ferries and trains were suddenly full, taxi drivers made long international trips and some travellers hitchhiked or cycled home. Several people later described the experience as an unexpected adventure.\nAfterwards, the response was strongly debated. Airlines complained that the closure had been too cautious and had cost them over a billion euros. As a result, the rules were changed to allow flights in areas with low concentrations of ash. Scientists, meanwhile, warned that larger eruptions were to be expected in the future. The eruption was to change the way Europe thinks about the risks of a connected world — showing how a single natural event can disrupt the plans of millions.",
  perguntas=[
   ["Why was the ash cloud so large?", "Hot lava met melting ice beneath a glacier.", ["Hot lava met melting ice beneath a glacier.", "The volcano was the biggest in the world.", "There was no wind."]],
   ["Why is volcanic ash dangerous for planes?", "It can melt inside engines and make them fail.", ["It can melt inside engines and make them fail.", "It makes the windows dirty.", "It blocks the radio."]],
   ["How many passengers were affected?", "about ten million", ["about ten million", "about 100,000", "about one thousand"]],
   ["Who lost millions as their goods rotted?", "exporters of flowers and fruit in Kenya", ["exporters of flowers and fruit in Kenya", "Icelandic farmers", "football teams"]],
   ["What changed after the crisis?", "Rules allowed flights in areas with low ash concentrations.", ["Rules allowed flights in areas with low ash concentrations.", "All flights over Iceland were banned forever.", "Airlines stopped flying in Europe."]],
  ],
  glossario=[["glacier", "geleira", "glaciar", "a large mass of ice"], ["precaution", "precaução", "precaución", "an action to avoid danger"], ["disruption", "interrupção, transtorno", "alteración, trastorno", "a problem that stops normal activity"], ["coach", "ônibus de viagem", "autocar", "a comfortable bus for long journeys"], ["hitchhike", "pegar carona", "hacer autostop", "travel by getting free rides"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva uma pequena história (cerca de 110 palavras) sobre uma viagem interrompida por algo inesperado (greve, tempestade, documento perdido). Use was about to, was due to, was on the point of, was to (destino) e was to have + particípio.",
   es="Escribe una breve historia (unas 110 palabras) sobre un viaje interrumpido por algo inesperado (huelga, tormenta, documento perdido). Usa was about to, was due to, was on the point of, was to (destino) y was to have + participio.",
   en="Write a short story (about 110 words) about a trip interrupted by something unexpected (a strike, a storm, a lost document). Use was about to, was due to, was on the point of, was to (destiny) and was to have + past participle."),
  min=100, usar=["was due to", "were about to", "was on the point of", "was to have", "was to"],
  modelo="Three years ago, I was due to fly from Bilbao to Lisbon for my sister's graduation. We were about to leave for the airport when my phone beeped: air traffic controllers had gone on strike, and my flight was cancelled. I was on the point of giving up, but my neighbour suggested driving. The ceremony I was to have reached by plane in one hour took us nine hours by car, but we made it just in time. On the way, we stopped in a tiny village in Portugal, where we found a wonderful restaurant. That unplanned stop was to become our favourite family tradition: we go back every summer.",
  dicas=dict(pt="Three years ago, I was due to… · We were about to… when… · I was on the point of… -ing, but… · The… I was to have reached… took… · On the way, … · That unplanned stop was to become…", es="Three years ago, I was due to… · We were about to… when… · I was on the point of… -ing, but… · The… I was to have reached… took… · On the way, … · That unplanned stop was to become…", en="Three years ago, I was due to… · We were about to… when… · I was on the point of… -ing, but… · The… I was to have reached… took… · On the way, … · That unplanned stop was to become…"),
 ),
 ex=[
  ["Remember when the Icelandic volcano ___ in 2010?", "erupted", ["erupted", "interrupted", "corrupted"]],
  ["I was ___ in Dublin for six days.", "stuck", ["stuck", "stick", "sticky"]],
  ["I was about to ___ my flight.", "board", ["board", "bored", "border"]],
  ["…all flights were cancelled because of the ash ___.", "cloud", ["cloud", "crowd", "clown"]],
  ["European ___ was closed.", "airspace", ["airspace", "airport", "aircraft"]],
  ["I was ___ to start a new job the following Monday!", "due", ["due", "do", "dew"]],
  ["My new boss was very ___.", "understanding", ["understanding", "understood", "understandable"]],
  ["I was on the point of ___ up.", "giving", ["giving", "give", "to give"]],
  ["…and taking a ___.", "ferry", ["ferry", "fairy", "fury"]],
  ["That job was ___ change my life.", "to", ["to", "for", "going"]],
  ["So the volcano almost ___ your love story!", "ruined", ["ruined", "rained", "ruins"]],
  ["The conference I was to have ___ was cancelled.", "attended", ["attended", "attend", "attending"]],
 ],
 ex2=[
  ["We were ___ to leave when the phone rang.", "about", ["about", "around", "almost"]],
  ["The train was due ___ arrive at 6.15.", "to", ["to", "for", "at"]],
  ["She was on the point ___ resigning.", "of", ["of", "to", "for"]],
  ["The minister was ___ open the bridge, but she fell ill.", "to have", ["to have", "having", "to had"]],
  ["Nobody knew that the young painter was ___ become famous.", "to", ["to", "for", "about"]],
  ["The plane was about to take ___ when the engine failed.", "off", ["off", "up", "out"]],
  ["The meeting was ___ to start at nine but started at ten.", "supposed", ["supposed", "suppose", "supposing"]],
  ["Thousands of passengers were ___ at the airport.", "stranded", ["stranded", "stretched", "standing of"]],
 ],
 falar=[
  ["Remember when the Icelandic volcano erupted?", "Lembra quando o vulcão islandês entrou em erupção?", "¿Te acuerdas de cuando entró en erupción el volcán islandés?"],
  ["I was stuck in Dublin for six days.", "Fiquei presa em Dublin por seis dias.", "Me quedé atrapada en Dublín seis días."],
  ["I was about to board my flight when they announced the cancellation.", "Eu estava prestes a embarcar quando anunciaram o cancelamento.", "Estaba a punto de embarcar cuando anunciaron la cancelación."],
  ["European airspace was closed.", "O espaço aéreo europeu estava fechado.", "El espacio aéreo europeo estaba cerrado."],
  ["I was due to start a new job the following Monday!", "Eu tinha que começar um emprego novo na segunda-feira seguinte!", "¡Tenía previsto empezar un trabajo nuevo el lunes siguiente!"],
  ["My new boss was very understanding.", "O meu novo chefe foi muito compreensivo.", "Mi nuevo jefe fue muy comprensivo."],
  ["I was on the point of giving up.", "Eu estava a ponto de desistir.", "Estuve a punto de rendirme."],
  ["That job was to change my life.", "Aquele emprego ia mudar a minha vida.", "Aquel trabajo iba a cambiarme la vida."],
  ["The conference I was to have attended was cancelled too.", "A conferência a que eu deveria ter ido também foi cancelada.", "El congreso al que iba a haber asistido también se canceló."],
  ["There are worse places to be stuck!", "Há lugares piores para ficar preso!", "¡Hay sitios peores donde quedarse atrapado!"],
 ],
 trans=[
  ["neg", "I was due to start work on Monday.", ["I wasn't due to start work on Monday.", "I was not due to start work on Monday."]],
  ["perg", "She was about to board the plane.", ["Was she about to board the plane?"]],
  ["sujeito", "I was stuck in Dublin.", ["Thousands of travellers were stuck in Dublin."], "Thousands of travellers"],
  ["corrigir", "I was about to leaving when it started to rain.", ["I was about to leave when it started to rain."]],
  ["corrigir", "He was on the point to give up.", ["He was on the point of giving up."]],
  ["corrigir", "The train was due arrive at six.", ["The train was due to arrive at six."]],
  ["corrigir", "The festival was to have open in May, but it was cancelled.", ["The festival was to have opened in May, but it was cancelled."]],
  ["completar", "(…nuvem de cinzas) …the ash ___", ["cloud"]],
  ["completar", "(…espaço aéreo) …European ___", ["airspace"]],
  ["completar", "(…estava prestes a) I was ___ to", ["about"]],
 ],
))

L.append(dict(
 id=1113, tit="Off the beaten track: avoiding tourist traps in peak season", pt="Vocabulário de turismo: mass tourism, overtourism, sustainable tourism, ecotourism, tourist trap, off the beaten track, peak/low season, package holiday, budget airline, staycation, all-inclusive, sightseeing, itinerary", es="Vocabulario de turismo: mass tourism, overtourism, sustainable tourism, ecotourism, tourist trap, off the beaten track, peak/low season, package holiday, budget airline, staycation, all-inclusive, sightseeing, itinerary", en="Tourism vocabulary: mass tourism, overtourism, sustainable tourism, ecotourism, tourist trap, off the beaten track, peak/low season, package holiday, budget airline, staycation, all-inclusive, sightseeing, itinerary",
 cenas=[dict(pt="Planejando a viagem", es="Planeando el viaje", en="Planning the trip"), dict(pt="A agência de viagens", es="La agencia de viajes", en="The travel agency")],
 dlg=[
  ["Leire", "We're planning a trip to Portugal in August. Any tips?", "Estamos planejando uma viagem a Portugal em agosto. Alguma dica?", "Estamos planeando un viaje a Portugal en agosto. ¿Algún consejo?"],
  ["Asier", "August is peak season. Lisbon will be packed and everything will cost twice as much.", "Agosto é alta temporada. Lisboa vai estar lotada e tudo vai custar o dobro.", "Agosto es temporada alta. Lisboa estará a reventar y todo costará el doble."],
  ["Leire", "We can't change the dates — it's when we both have time off.", "Não podemos mudar as datas — é quando nós dois temos folga.", "No podemos cambiar las fechas; es cuando los dos tenemos vacaciones."],
  ["Asier", "Then get off the beaten track. The Alentejo region is beautiful and much less touristy.", "Então saia do roteiro batido. A região do Alentejo é linda e muito menos turística.", "Entonces sal de las rutas típicas. El Alentejo es precioso y mucho menos turístico."],
  ["Leire", "Good idea. We want to avoid tourist traps — overpriced restaurants with menus in eight languages.", "Boa ideia. Queremos evitar armadilhas para turistas — restaurantes caros demais com cardápio em oito línguas.", "Buena idea. Queremos evitar las trampas para turistas: restaurantes carísimos con cartas en ocho idiomas."],
  ["Asier", "Exactly. Eat where the locals eat. And stay in small family-run guesthouses rather than big chain hotels.", "Exatamente. Coma onde os moradores comem. E fique em pousadas pequenas e familiares em vez de grandes hotéis de rede.", "Exacto. Come donde comen los de allí. Y alójate en pensiones familiares en vez de en grandes hoteles de cadena."],
  ["Leire", "That's more sustainable too — the money stays in the local community.", "Isso também é mais sustentável — o dinheiro fica na comunidade local.", "Eso también es más sostenible: el dinero se queda en la comunidad local."],
  ["Asier", "And don't try to see everything. A relaxed itinerary is better than a rushed one.", "E não tente ver tudo. Um roteiro tranquilo é melhor do que um corrido.", "Y no intentes verlo todo. Un itinerario tranquilo es mejor que uno con prisas."],
 ],
 cena2=[
  ["Agent", "We have a great package holiday: flights, hotel and all meals included.", "Temos um ótimo pacote de férias: voos, hotel e todas as refeições incluídas.", "Tenemos un paquete vacacional estupendo: vuelos, hotel y todas las comidas incluidas."],
  ["Leire", "All-inclusive? I'd rather explore and eat in local places.", "Tudo incluído? Eu prefiro explorar e comer em lugares locais.", "¿Todo incluido? Prefiero explorar y comer en sitios locales."],
  ["Agent", "Then maybe a budget airline and a self-guided walking tour.", "Então talvez uma companhia aérea de baixo custo e um passeio a pé autoguiado.", "Entonces quizá una aerolínea de bajo coste y una ruta a pie por libre."],
  ["Leire", "Actually, we're thinking about a staycation next year. There's so much to see in Navarra!", "Na verdade, estamos pensando em férias em casa no ano que vem. Tem tanta coisa para ver em Navarra!", "En realidad, estamos pensando en hacer turismo de cercanía el año que viene. ¡Hay tanto que ver en Navarra!"],
 ],
 voc=[
  ["peak season", "alta temporada", "temporada alta", "the busiest time of year"],
  ["packed", "lotado", "abarrotado, a reventar", "very crowded"],
  ["off the beaten track", "fora do roteiro batido", "fuera de las rutas típicas", "away from popular places"],
  ["touristy", "turístico (pejorativo)", "turístico, muy turístico", "full of tourists and things for them"],
  ["tourist trap", "armadilha para turistas", "trampa para turistas", "an overpriced place for tourists"],
  ["overpriced", "caro demais", "carísimo, sobrevalorado", "too expensive"],
  ["locals", "moradores locais", "los de allí, lugareños", "people who live in a place"],
  ["family-run", "familiar, administrado pela família", "familiar", "managed by a family"],
  ["guesthouse", "pousada", "pensión, casa de huéspedes", "a small, simple hotel"],
  ["sustainable", "sustentável", "sostenible", "not harming the environment long-term"],
  ["itinerary", "roteiro, itinerário", "itinerario", "a plan of a journey"],
  ["package holiday", "pacote de férias", "paquete vacacional", "a holiday with travel and hotel included"],
  ["all-inclusive", "tudo incluído", "todo incluido", "with all meals and drinks included"],
  ["budget airline", "companhia aérea de baixo custo", "aerolínea de bajo coste", "a cheap airline"],
  ["staycation", "férias em casa / perto de casa", "turismo de cercanía, vacaciones en casa", "a holiday at or near home"],
  ["sightseeing", "turismo, passeio", "turismo, visitas", "visiting famous places"],
 ],
 gram=dict(
  pt="<b>Tipos de turismo</b><br>• <i>mass tourism · overtourism · sustainable / responsible tourism · ecotourism · cultural tourism · adventure tourism · rural tourism · city break · staycation</i>" + HR +
     "<b>Viagens e hospedagem</b><br>• <i>package holiday · all-inclusive · self-catering · budget airline · guesthouse · B&B · hostel · holiday rental · campsite</i>" + HR +
     "<b>Expressões úteis</b><br>• <i>off the beaten track · a tourist trap · peak / low / shoulder season · get away from it all · soak up the atmosphere · sightseeing</i><br>• <i>touristy</i> (pejorativo) ≠ <i>tourist</i> (substantivo/adjetivo neutro: <i>tourist information</i>)" + HR +
     "<b>Colocações</b><br>• <i>go sightseeing · plan an itinerary · book a trip · travel on a budget · go on a city break · explore the area</i>",
  es="<b>Tipos de turismo</b><br>• <i>mass tourism · overtourism · sustainable / responsible tourism · ecotourism · cultural tourism · adventure tourism · rural tourism · city break · staycation</i>" + HR +
     "<b>Viajes y alojamiento</b><br>• <i>package holiday · all-inclusive · self-catering · budget airline · guesthouse · B&B · hostel · holiday rental · campsite</i>" + HR +
     "<b>Expresiones útiles</b><br>• <i>off the beaten track · a tourist trap · peak / low / shoulder season · get away from it all · soak up the atmosphere · sightseeing</i><br>• <i>touristy</i> (peyorativo) ≠ <i>tourist</i> (sustantivo/adjetivo neutro: <i>tourist information</i>)" + HR +
     "<b>Colocaciones</b><br>• <i>go sightseeing · plan an itinerary · book a trip · travel on a budget · go on a city break · explore the area</i>",
  en="<i>mass tourism · overtourism · sustainable tourism · ecotourism · staycation</i>" + HR +
     "<i>package holiday · all-inclusive · self-catering · budget airline · guesthouse</i>" + HR +
     "<i>off the beaten track · tourist trap · peak / low / shoulder season</i>" + HR +
     "<i>go sightseeing · plan an itinerary · travel on a budget</i>",
 ),
 leitura=dict(
  tit="Shoulder season: the secret of smart travellers",
  texto="For many Europeans, the summer holiday is almost sacred. Schools close, factories slow down and millions of people head for the same beaches, cities and islands at exactly the same time. The result is predictable: packed trains, long queues at museums, overpriced hotels and, increasingly, frustrated residents.\nTravel experts have a simple suggestion: travel in the shoulder season. This is the period between peak season and low season — typically April to early June and mid-September to October in southern Europe. The weather is usually still pleasant, but crowds are smaller and prices can be significantly lower. Flights and accommodation may cost a third less than in August, and you are far more likely to get a table at a good local restaurant without booking weeks in advance.\nThere are other benefits too. Travelling outside the busiest months spreads the economic benefits of tourism more evenly throughout the year, helping local businesses that might otherwise struggle in winter. It also reduces pressure on infrastructure such as water supplies, public transport and rubbish collection, which can be overwhelmed in July and August. Some regions now actively promote off-season travel with festivals, food events and discounts.\nOf course, not everyone can choose when to travel. Families with school-age children often have no choice but to go in summer. For them, experts recommend another strategy: going off the beaten track. Instead of the most famous destinations, they suggest exploring less-visited regions, staying in small family-run guesthouses and avoiding tourist traps near major monuments.\nAnother growing trend is the staycation — a holiday spent at home or in your own region. During the pandemic, many people discovered beautiful places only a few hours from where they lived. For a growing number of travellers, the best trip is not necessarily the one that goes furthest.",
  perguntas=[
   ["What is the shoulder season?", "the period between peak and low season", ["the period between peak and low season", "the hottest month of summer", "the Christmas holidays"]],
   ["How much cheaper can flights and accommodation be?", "up to about a third less", ["up to about a third less", "ten times cheaper", "exactly the same"]],
   ["How does off-season travel help local businesses?", "It spreads income throughout the year.", ["It spreads income throughout the year.", "It closes them in winter.", "It reduces their customers."]],
   ["What do experts recommend for families who must travel in summer?", "going off the beaten track", ["going off the beaten track", "staying at all-inclusive resorts", "not travelling at all"]],
   ["What is a staycation?", "a holiday spent at home or in your own region", ["a holiday spent at home or in your own region", "a very long holiday", "a business trip"]],
  ],
  glossario=[["sacred", "sagrado", "sagrado", "extremely important, not to be changed"], ["head for", "dirigir-se a", "dirigirse a", "go towards"], ["accommodation", "hospedagem", "alojamiento", "a place to stay"], ["evenly", "de forma equilibrada", "de forma equilibrada", "in equal amounts"], ["infrastructure", "infraestrutura", "infraestructura", "basic systems like roads and water"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva conselhos (cerca de 110 palavras) para um amigo estrangeiro que quer visitar a sua região. Use pelo menos oito palavras e expressões de turismo da lição.",
   es="Escribe consejos (unas 110 palabras) para un amigo extranjero que quiere visitar tu región. Usa al menos ocho palabras y expresiones de turismo de la lección.",
   en="Write advice (about 110 words) for a foreign friend who wants to visit your region. Use at least eight tourism words and expressions from the lesson."),
  min=100, usar=["peak season", "packed", "shoulder season", "off the beaten track", "tourist traps", "locals", "family-run", "guesthouse", "itinerary", "sightseeing"],
  modelo="If you're coming to Navarra, my first tip is to avoid peak season, especially the San Fermín festival in July, when Pamplona is packed and hotel prices triple. The shoulder season — May or late September — is perfect: the weather is mild and the countryside is green. Get off the beaten track and visit the Bardenas Reales desert or the villages of the Baztan valley. Avoid the tourist traps around the main square and eat where the locals do, in small bars serving pintxos. I'd recommend staying in a family-run guesthouse or a rural house. Keep your itinerary relaxed: some sightseeing in the morning and long lunches in the afternoon!",
  dicas=dict(pt="If you're coming to…, my first tip is to avoid peak season, especially… · The shoulder season — … — is perfect · Get off the beaten track and visit… · Avoid the tourist traps around… and eat where the locals do · I'd recommend staying in a family-run… · Keep your itinerary relaxed: …", es="If you're coming to…, my first tip is to avoid peak season, especially… · The shoulder season — … — is perfect · Get off the beaten track and visit… · Avoid the tourist traps around… and eat where the locals do · I'd recommend staying in a family-run… · Keep your itinerary relaxed: …", en="If you're coming to…, my first tip is to avoid peak season, especially… · The shoulder season — … — is perfect · Get off the beaten track and visit… · Avoid the tourist traps around… and eat where the locals do · I'd recommend staying in a family-run… · Keep your itinerary relaxed: …"),
 ),
 ex=[
  ["August is ___ season.", "peak", ["peak", "peek", "pick"]],
  ["Lisbon will be ___ and everything will cost twice as much.", "packed", ["packed", "packing", "package"]],
  ["Then get off the ___ track.", "beaten", ["beaten", "better", "beating"]],
  ["The Alentejo region is beautiful and much less ___.", "touristy", ["touristy", "tourism", "tourist of"]],
  ["We want to avoid tourist ___.", "traps", ["traps", "trips", "tramps"]],
  ["…___ restaurants with menus in eight languages.", "overpriced", ["overpriced", "overprized", "priceless"]],
  ["Eat where the ___ eat.", "locals", ["locals", "locations", "locally"]],
  ["Stay in small family-___ guesthouses.", "run", ["run", "ran", "running"]],
  ["That's more ___ too — the money stays in the local community.", "sustainable", ["sustainable", "sustained", "suitable"]],
  ["A relaxed ___ is better than a rushed one.", "itinerary", ["itinerary", "inventory", "interior"]],
  ["We have a great ___ holiday: flights, hotel and all meals included.", "package", ["package", "packet", "packing"]],
  ["Maybe a ___ airline and a self-guided walking tour.", "budget", ["budget", "budge", "bucket"]],
 ],
 ex2=[
  ["We spent the morning ___ in the old town.", "sightseeing", ["sightseeing", "seeing sights of", "sight"]],
  ["The hotel was ___: food, drinks and activities were included.", "all-inclusive", ["all-inclusive", "all-included", "inclusive-all"]],
  ["Instead of going abroad, we had a ___ this year.", "staycation", ["staycation", "stay-holiday", "vacationing"]],
  ["In low ___, many hotels on the coast close.", "season", ["season", "reason", "seaside"]],
  ["Our apartment was ___, so we cooked our own meals.", "self-catering", ["self-catering", "self-cooking", "self-service of"]],
  ["___ tourism is causing problems in cities like Barcelona.", "Mass", ["Mass", "Massive of", "Mess"]],
  ["They went ___ a city break to Prague.", "on", ["on", "in", "to"]],
  ["We travelled ___ a budget and stayed in hostels.", "on", ["on", "in", "with"]],
 ],
 falar=[
  ["We're planning a trip to Portugal in August.", "Estamos planejando uma viagem a Portugal em agosto.", "Estamos planeando un viaje a Portugal en agosto."],
  ["August is peak season.", "Agosto é alta temporada.", "Agosto es temporada alta."],
  ["Get off the beaten track.", "Saia do roteiro batido.", "Sal de las rutas típicas."],
  ["We want to avoid tourist traps.", "Queremos evitar armadilhas para turistas.", "Queremos evitar las trampas para turistas."],
  ["Eat where the locals eat.", "Coma onde os moradores comem.", "Come donde comen los de allí."],
  ["Stay in small family-run guesthouses.", "Fique em pousadas pequenas e familiares.", "Alójate en pensiones familiares."],
  ["The money stays in the local community.", "O dinheiro fica na comunidade local.", "El dinero se queda en la comunidad local."],
  ["A relaxed itinerary is better than a rushed one.", "Um roteiro tranquilo é melhor do que um corrido.", "Un itinerario tranquilo es mejor que uno con prisas."],
  ["All-inclusive? I'd rather explore and eat in local places.", "Tudo incluído? Eu prefiro explorar e comer em lugares locais.", "¿Todo incluido? Prefiero explorar y comer en sitios locales."],
  ["There's so much to see in Navarra!", "Tem tanta coisa para ver em Navarra!", "¡Hay tanto que ver en Navarra!"],
 ],
 trans=[
  ["neg", "August is a good time to visit Lisbon.", ["August isn't a good time to visit Lisbon.", "August is not a good time to visit Lisbon."]],
  ["perg", "The region is touristy.", ["Is the region touristy?"]],
  ["sujeito", "Leire wants to avoid tourist traps.", ["My parents want to avoid tourist traps."], "My parents"],
  ["corrigir", "We went to sightseeing in Lisbon.", ["We went sightseeing in Lisbon."]],
  ["corrigir", "The restaurant was overprized.", ["The restaurant was overpriced."]],
  ["corrigir", "We travelled in a budget.", ["We travelled on a budget."]],
  ["corrigir", "We stayed in a family-running guesthouse.", ["We stayed in a family-run guesthouse."]],
  ["completar", "(…alta temporada) …peak ___", ["season"]],
  ["completar", "(…armadilha para turistas) …a tourist ___", ["trap"]],
  ["completar", "(…companhia aérea de baixo custo) …a budget ___", ["airline"]],
 ],
))

L.append(dict(
 id=1114, tit="We set off at dawn and checked in just before the storm", pt="Phrasal verbs de viagem: set off / set out, check in / check out, get away, stop over, pick up / drop off, see sb off, look round, take off, put sb up, hold up, get around, get back; uso em narrativas de viagem", es="Phrasal verbs de viaje: set off / set out, check in / check out, get away, stop over, pick up / drop off, see sb off, look round, take off, put sb up, hold up, get around, get back; uso en relatos de viaje", en="Travel phrasal verbs: set off / set out, check in / check out, get away, stop over, pick up / drop off, see sb off, look round, take off, put sb up, hold up, get around, get back; use in travel narratives",
 cenas=[dict(pt="A viagem a Lisboa", es="El viaje a Lisboa", en="The trip to Lisbon"), dict(pt="Na volta", es="A la vuelta", en="On the way back")],
 dlg=[
  ["Jone", "So how did the trip go? Tell me everything!", "E aí, como foi a viagem? Me conta tudo!", "¿Qué tal el viaje? ¡Cuéntamelo todo!"],
  ["Xabi", "We set off at five in the morning to avoid the traffic. My dad saw us off at the door, half asleep.", "Saímos às cinco da manhã para evitar o trânsito. O meu pai se despediu de nós na porta, meio dormindo.", "Salimos a las cinco de la mañana para evitar el tráfico. Mi padre nos despidió en la puerta, medio dormido."],
  ["Jone", "Did you drive all the way?", "Vocês foram dirigindo o caminho todo?", "¿Fuisteis en coche todo el camino?"],
  ["Xabi", "No, we stopped over in Salamanca for a night and looked round the old town. It's stunning.", "Não, fizemos uma parada de uma noite em Salamanca e demos uma volta pelo centro histórico. É lindo demais.", "No, hicimos noche en Salamanca y vimos el casco antiguo. Es precioso."],
  ["Jone", "And in Lisbon?", "E em Lisboa?", "¿Y en Lisboa?"],
  ["Xabi", "A friend of my sister's put us up for three nights, so we didn't have to pay for a hotel.", "Uma amiga da minha irmã nos hospedou por três noites, então não precisamos pagar hotel.", "Una amiga de mi hermana nos alojó tres noches, así que no tuvimos que pagar hotel."],
  ["Jone", "Lucky you! How did you get around the city?", "Que sorte! Como vocês se locomoveram pela cidade?", "¡Qué suerte! ¿Cómo os movíais por la ciudad?"],
  ["Xabi", "By tram and on foot. Lisbon's hills are hard work, but the views make up for it.", "De bonde e a pé. As ladeiras de Lisboa dão trabalho, mas as vistas compensam.", "En tranvía y a pie. Las cuestas de Lisboa cansan, pero las vistas lo compensan."],
 ],
 cena2=[
  ["Jone", "And the journey back?", "E a viagem de volta?", "¿Y la vuelta?"],
  ["Xabi", "A nightmare. We were held up by roadworks for two hours near the border.", "Um pesadelo. Ficamos presos em obras na estrada por duas horas perto da fronteira.", "Una pesadilla. Nos retuvieron dos horas unas obras cerca de la frontera."],
  ["Jone", "What time did you get back?", "A que horas vocês chegaram?", "¿A qué hora volvisteis?"],
  ["Xabi", "After midnight. I dropped my sister off at her flat and went straight to bed. But I'd love to get away again soon!", "Depois da meia-noite. Deixei a minha irmã no apartamento dela e fui direto para a cama. Mas eu adoraria viajar de novo logo!", "Pasada la medianoche. Dejé a mi hermana en su piso y me fui directo a la cama. ¡Pero me encantaría escaparme otra vez pronto!"],
 ],
 voc=[
  ["set off", "partir, sair", "salir, ponerse en camino", "start a journey"],
  ["see sb off", "se despedir de alguém (na partida)", "despedir a alguien", "go to say goodbye to sb who is leaving"],
  ["half asleep", "meio dormindo", "medio dormido", "not fully awake"],
  ["all the way", "o caminho todo", "todo el camino", "for the whole distance"],
  ["stop over", "fazer uma parada", "hacer escala, hacer noche", "stay somewhere briefly during a journey"],
  ["look round", "dar uma volta, conhecer", "ver, recorrer", "visit and look at a place"],
  ["stunning", "deslumbrante", "precioso, impresionante", "extremely beautiful"],
  ["put sb up", "hospedar alguém", "alojar a alguien", "let sb stay in your home"],
  ["get around", "se locomover", "moverse, desplazarse", "travel from place to place"],
  ["tram", "bonde", "tranvía", "an electric vehicle on rails in streets"],
  ["on foot", "a pé", "a pie", "walking"],
  ["hold up", "atrasar, reter", "retrasar, retener", "delay"],
  ["roadworks", "obras na estrada", "obras en la carretera", "repairs to a road"],
  ["get back", "voltar, chegar", "volver", "return"],
  ["drop sb off", "deixar alguém (de carro)", "dejar a alguien", "take sb somewhere by car and leave them"],
  ["get away", "viajar, escapar", "escaparse", "go on holiday"],
 ],
 gram=dict(
  pt="<b>Partir e chegar</b><br>• <i>set off / set out</i> (partir) · <i>get back</i> (voltar) · <i>take off</i> (decolar)<br>• <i>see sb off</i> (despedir-se na partida) · <i>get away</i> (sair de férias): <i>We need to get away for a few days.</i>" + HR +
     "<b>Hotéis e hospedagem</b><br>• <i>check in / check out (of a hotel)</i> · <i>put sb up</i> (hospedar) · <i>stop over</i> (parada no caminho; substantivo: <i>a stopover</i>)" + HR +
     "<b>Transporte e problemas</b><br>• <i>pick sb up</i> (buscar) · <i>drop sb off</i> (deixar) · <i>get around</i> (locomover-se)<br>• <i>hold sb up</i> (atrasar): <i>We were held up by roadworks.</i> · substantivo: <i>a hold-up</i>" + HR +
     "<b>Passear</b><br>• <i>look round / look around (a place)</i> · <i>wander around</i> · <i>head for</i> (ir em direção a)<br>• Separáveis com pronome no meio: <i>see us off · put us up · drop her off · pick me up</i>",
  es="<b>Salir y llegar</b><br>• <i>set off / set out</i> (salir) · <i>get back</i> (volver) · <i>take off</i> (despegar)<br>• <i>see sb off</i> (despedir a quien se va) · <i>get away</i> (irse de vacaciones): <i>We need to get away for a few days.</i>" + HR +
     "<b>Hoteles y alojamiento</b><br>• <i>check in / check out (of a hotel)</i> · <i>put sb up</i> (alojar) · <i>stop over</i> (parada en el camino; sustantivo: <i>a stopover</i>)" + HR +
     "<b>Transporte y problemas</b><br>• <i>pick sb up</i> (recoger) · <i>drop sb off</i> (dejar) · <i>get around</i> (moverse)<br>• <i>hold sb up</i> (retrasar): <i>We were held up by roadworks.</i> · sustantivo: <i>a hold-up</i>" + HR +
     "<b>Pasear</b><br>• <i>look round / look around (a place)</i> · <i>wander around</i> · <i>head for</i> (dirigirse a)<br>• Separables con pronombre en medio: <i>see us off · put us up · drop her off · pick me up</i>",
  en="<i>set off · get back · take off · see sb off · get away</i>" + HR +
     "<i>check in / out · put sb up · stop over</i>" + HR +
     "<i>pick up · drop off · get around · hold up</i>" + HR +
     "<i>look round · wander around · head for</i>",
 ),
 leitura=dict(
  tit="Slow travel: why the journey matters more than the destination",
  texto="For decades, the dominant model of tourism has been to get somewhere as quickly and cheaply as possible, see as much as you can, and get back home. Budget airlines made it possible to fly from Bilbao to Berlin for the price of a dinner, and weekend city breaks became a normal part of life for millions of Europeans.\nThe slow travel movement challenges this approach. Inspired by the \"slow food\" movement that began in Italy in the 1980s, slow travellers prefer to spend longer in fewer places, use trains, buses, bicycles or their own feet to get around, and take time to understand local culture rather than rushing from one famous sight to the next.\nPart of the appeal is environmental. Trains generally produce far fewer emissions per passenger than planes, especially on medium-distance routes. As concern about climate change has grown, night trains have returned in several European countries, allowing passengers to set off in the evening and wake up in another capital.\nBut slow travellers also emphasise the experience itself. When you stop over in a small town that you would normally fly over, you may discover a market, a festival or a conversation that becomes the highlight of your trip. Delays and unexpected changes of plan are seen not as disasters but as part of the adventure.\nCritics point out that slow travel requires something many people lack: time. Workers with only a few weeks of holiday a year may not be able to spend two days getting to their destination. Train tickets can also be more expensive than budget flights, although this varies greatly by country and route.\nStill, the movement reflects a broader change in attitudes. A growing number of travellers say they want deeper, more meaningful experiences rather than a list of places they have ticked off. As the old saying goes, it is not the destination but the journey that matters.",
  perguntas=[
   ["What has been the dominant model of tourism?", "getting somewhere quickly and cheaply and seeing as much as possible", ["getting somewhere quickly and cheaply and seeing as much as possible", "staying at home", "travelling only by train"]],
   ["Which movement inspired slow travel?", "the slow food movement", ["the slow food movement", "the hippie movement", "the fitness movement"]],
   ["Why have night trains returned?", "growing concern about climate change", ["growing concern about climate change", "planes have been banned", "they are always cheaper"]],
   ["How do slow travellers see delays?", "as part of the adventure", ["as part of the adventure", "as disasters", "as a reason to complain"]],
   ["What is one criticism of slow travel?", "It requires time many people don't have.", ["It requires time many people don't have.", "It is too fast.", "It produces more emissions."]],
  ],
  glossario=[["dominant", "dominante", "dominante", "most common or powerful"], ["appeal", "atrativo", "atractivo", "the quality of being attractive"], ["medium-distance", "de média distância", "de media distancia", "neither short nor long"], ["highlight", "ponto alto", "lo mejor, punto culminante", "the best part"], ["tick off", "riscar da lista", "tachar de la lista", "mark as done"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Conte uma viagem (cerca de 110 palavras), real ou imaginária, do começo ao fim. Use pelo menos sete phrasal verbs de viagem da lição.",
   es="Cuenta un viaje (unas 110 palabras), real o imaginario, de principio a fin. Usa al menos siete phrasal verbs de viaje de la lección.",
   en="Tell the story of a trip (about 110 words), real or imaginary, from beginning to end. Use at least seven travel phrasal verbs from the lesson."),
  min=100, usar=["set off", "saw us off", "stopped over", "checked in", "looked round", "got around", "were held up", "got back", "get away"],
  modelo="Last spring, my partner and I decided to get away for a long weekend in Bordeaux. We set off early on Friday, and my neighbour saw us off with a bag of homemade biscuits for the journey. We stopped over in Biarritz for lunch and a walk along the beach before driving on. When we arrived, we checked in to a small hotel near the river. On Saturday we looked round the old town and visited a vineyard. We got around by tram and bike, which was easy and cheap. On Sunday we were held up by heavy traffic, so we got back much later than expected, but we were already planning the next trip.",
  dicas=dict(pt="Last…, … decided to get away for… · We set off…, and… saw us off with… · We stopped over in… · When we arrived, we checked in to… · On Saturday we looked round… · We got around by… · On Sunday we were held up by…, so we got back…", es="Last…, … decided to get away for… · We set off…, and… saw us off with… · We stopped over in… · When we arrived, we checked in to… · On Saturday we looked round… · We got around by… · On Sunday we were held up by…, so we got back…", en="Last…, … decided to get away for… · We set off…, and… saw us off with… · We stopped over in… · When we arrived, we checked in to… · On Saturday we looked round… · We got around by… · On Sunday we were held up by…, so we got back…"),
 ),
 ex=[
  ["We set ___ at five in the morning to avoid the traffic.", "off", ["off", "up", "on"]],
  ["My dad saw us ___ at the door, half asleep.", "off", ["off", "out", "away"]],
  ["Did you drive all the ___?", "way", ["way", "road", "time"]],
  ["We stopped ___ in Salamanca for a night.", "over", ["over", "off", "by"]],
  ["…and looked ___ the old town.", "round", ["round", "up", "after"]],
  ["A friend of my sister's put us ___ for three nights.", "up", ["up", "off", "on"]],
  ["How did you get ___ the city?", "around", ["around", "along", "away"]],
  ["By tram and on ___.", "foot", ["foot", "feet", "walk"]],
  ["Lisbon's hills are hard work, but the views make ___ for it.", "up", ["up", "out", "off"]],
  ["We were held ___ by roadworks for two hours.", "up", ["up", "on", "back"]],
  ["What time did you get ___?", "back", ["back", "home of", "return"]],
  ["I dropped my sister ___ at her flat.", "off", ["off", "out", "down"]],
 ],
 ex2=[
  ["We need to check ___ of the hotel by eleven.", "out", ["out", "off", "up"]],
  ["Can you pick me ___ from the station at seven?", "up", ["up", "on", "off"]],
  ["The plane took ___ thirty minutes late.", "off", ["off", "up", "out"]],
  ["We have a two-hour ___ in Frankfurt.", "stopover", ["stopover", "stop-off of", "overstop"]],
  ["I'd love to get ___ from it all for a week.", "away", ["away", "out", "off"]],
  ["We spent the afternoon wandering ___ the market.", "around", ["around", "along of", "about of"]],
  ["Sorry I'm late — I got held ___ at work.", "up", ["up", "back", "on"]],
  ["They headed ___ the beach as soon as they arrived.", "for", ["for", "to of", "at"]],
 ],
 falar=[
  ["So how did the trip go? Tell me everything!", "E aí, como foi a viagem? Me conta tudo!", "¿Qué tal el viaje? ¡Cuéntamelo todo!"],
  ["We set off at five in the morning to avoid the traffic.", "Saímos às cinco da manhã para evitar o trânsito.", "Salimos a las cinco de la mañana para evitar el tráfico."],
  ["My dad saw us off at the door.", "O meu pai se despediu de nós na porta.", "Mi padre nos despidió en la puerta."],
  ["We stopped over in Salamanca for a night.", "Fizemos uma parada de uma noite em Salamanca.", "Hicimos noche en Salamanca."],
  ["A friend of my sister's put us up for three nights.", "Uma amiga da minha irmã nos hospedou por três noites.", "Una amiga de mi hermana nos alojó tres noches."],
  ["How did you get around the city?", "Como vocês se locomoveram pela cidade?", "¿Cómo os movíais por la ciudad?"],
  ["Lisbon's hills are hard work, but the views make up for it.", "As ladeiras de Lisboa dão trabalho, mas as vistas compensam.", "Las cuestas de Lisboa cansan, pero las vistas lo compensan."],
  ["We were held up by roadworks for two hours.", "Ficamos presos em obras na estrada por duas horas.", "Nos retuvieron dos horas unas obras."],
  ["I dropped my sister off at her flat.", "Deixei a minha irmã no apartamento dela.", "Dejé a mi hermana en su piso."],
  ["I'd love to get away again soon!", "Eu adoraria viajar de novo logo!", "¡Me encantaría escaparme otra vez pronto!"],
 ],
 trans=[
  ["neg", "We stopped over in Salamanca.", ["We didn't stop over in Salamanca.", "We did not stop over in Salamanca."]],
  ["perg", "Your friend put you up.", ["Did your friend put you up?"]],
  ["sujeito", "My dad saw us off.", ["Our grandparents saw us off."], "Our grandparents"],
  ["corrigir", "My friend put up us for a week.", ["My friend put us up for a week."]],
  ["corrigir", "We were held on by the traffic.", ["We were held up by the traffic."]],
  ["corrigir", "We checked out from the hotel at ten.", ["We checked out of the hotel at ten."]],
  ["corrigir", "Can you drop off me at the station?", ["Can you drop me off at the station?"]],
  ["completar", "(…a pé) …on ___", ["foot"]],
  ["completar", "(…obras na estrada) …by ___", ["roadworks"]],
  ["completar", "(…meio dormindo) …half ___", ["asleep"]],
 ],
))

L.append(dict(
 id=1115, tit="Overtourism has led to rising rents and resulted in protests", pt="Causa e efeito: lead to, result in, result from, cause, give rise to, contribute to, bring about, be due to, owing to, as a result of, consequently; impactos positivos e negativos do turismo", es="Causa y efecto: lead to, result in, result from, cause, give rise to, contribute to, bring about, be due to, owing to, as a result of, consequently; impactos positivos y negativos del turismo", en="Cause and effect: lead to, result in, result from, cause, give rise to, contribute to, bring about, be due to, owing to, as a result of, consequently; positive and negative impacts of tourism",
 cenas=[dict(pt="A reunião de moradores", es="La reunión vecinal", en="The residents' meeting"), dict(pt="O outro lado", es="La otra cara", en="The other side")],
 dlg=[
  ["Garazi", "Thank you all for coming. As you know, the number of holiday flats in our neighbourhood has tripled in five years.", "Obrigada a todos por virem. Como vocês sabem, o número de apartamentos para temporada no nosso bairro triplicou em cinco anos.", "Gracias a todos por venir. Como sabéis, el número de pisos turísticos en nuestro barrio se ha triplicado en cinco años."],
  ["Oier", "And it has led to a huge rise in rents. My daughter can't afford to live here any more.", "E isso levou a um enorme aumento dos aluguéis. A minha filha não tem mais condições de morar aqui.", "Y eso ha provocado una subida enorme de los alquileres. Mi hija ya no puede permitirse vivir aquí."],
  ["Garazi", "Exactly. Many long-term residents have been forced to move out, which has resulted in the closure of local shops.", "Exatamente. Muitos moradores antigos foram obrigados a se mudar, o que resultou no fechamento de lojas locais.", "Exacto. Muchos vecinos de toda la vida se han visto obligados a irse, lo que ha provocado el cierre de comercios de barrio."],
  ["Oier", "The bakery closed last month owing to the lack of customers. Now it's a souvenir shop.", "A padaria fechou no mês passado por falta de clientes. Agora é uma loja de lembrancinhas.", "La panadería cerró el mes pasado por falta de clientes. Ahora es una tienda de recuerdos."],
  ["Garazi", "Noise at night is another problem. It has given rise to dozens of complaints.", "O barulho à noite é outro problema. Isso deu origem a dezenas de reclamações.", "El ruido nocturno es otro problema. Ha dado lugar a decenas de quejas."],
  ["Oier", "Is the increase due to tourism alone, or are there other factors?", "O aumento se deve só ao turismo, ou há outros fatores?", "¿El aumento se debe solo al turismo o hay otros factores?"],
  ["Garazi", "Tourism isn't the only cause, but it has certainly contributed to the problem.", "O turismo não é a única causa, mas certamente contribuiu para o problema.", "El turismo no es la única causa, pero sin duda ha contribuido al problema."],
  ["Oier", "So what are we going to propose to the city council?", "Então o que vamos propor à prefeitura?", "¿Y qué vamos a proponer al ayuntamiento?"],
 ],
 cena2=[
  ["Ainhoa", "To be fair, tourism has brought about some positive changes too.", "Para ser justa, o turismo também trouxe algumas mudanças positivas.", "Para ser justos, el turismo también ha traído algunos cambios positivos."],
  ["Garazi", "Such as?", "Tipo o quê?", "¿Como cuáles?"],
  ["Ainhoa", "My restaurant only survived the crisis as a result of foreign visitors. And the old market was restored thanks to tourist taxes.", "O meu restaurante só sobreviveu à crise por causa dos visitantes estrangeiros. E o mercado antigo foi restaurado graças às taxas turísticas.", "Mi restaurante solo sobrevivió a la crisis gracias a los visitantes extranjeros. Y el antiguo mercado se restauró gracias a la tasa turística."],
  ["Garazi", "That's true. Consequently, we shouldn't ask for fewer tourists, but for better management.", "É verdade. Consequentemente, não devemos pedir menos turistas, mas uma gestão melhor.", "Es verdad. Por consiguiente, no deberíamos pedir menos turistas, sino una mejor gestión."],
 ],
 voc=[
  ["holiday flat", "apartamento para temporada", "piso turístico", "a flat rented to tourists"],
  ["neighbourhood", "bairro", "barrio", "an area of a town"],
  ["triple", "triplicar", "triplicarse", "become three times bigger"],
  ["lead to", "levar a, provocar", "provocar, llevar a", "cause as a result"],
  ["rent", "aluguel", "alquiler", "money paid to live in a property"],
  ["long-term resident", "morador antigo", "vecino de toda la vida", "a person who has lived somewhere a long time"],
  ["move out", "mudar-se (sair)", "mudarse, irse", "leave your home"],
  ["result in", "resultar em", "dar como resultado, provocar", "cause"],
  ["owing to", "devido a", "debido a", "because of"],
  ["souvenir shop", "loja de lembrancinhas", "tienda de recuerdos", "a shop selling gifts for tourists"],
  ["give rise to", "dar origem a", "dar lugar a", "cause"],
  ["complaint", "reclamação", "queja", "a statement that something is wrong"],
  ["contribute to", "contribuir para", "contribuir a", "help to cause"],
  ["city council", "prefeitura, câmara municipal", "ayuntamiento", "the local government of a city"],
  ["bring about", "provocar, trazer", "traer, provocar", "cause to happen"],
  ["management", "gestão", "gestión", "the control and organisation of something"],
 ],
 gram=dict(
  pt="<b>Causa → efeito (verbos)</b><br>• <i>X leads to Y · X results in Y · X causes Y · X gives rise to Y · X brings about Y</i><br>• <i>X contributes to Y</i> (é uma das causas)<br>• <i>Holiday flats have <b>led to</b> higher rents.</i> · <i>It has <b>resulted in</b> the closure of shops.</i>" + HR +
     "<b>Efeito ← causa</b><br>• <i>Y results from X · Y is due to X · Y is caused by X</i><br>• <i>The increase <b>is due to</b> tourism.</i> · <i>Higher rents <b>result from</b> the shortage of flats.</i>" + HR +
     "<b>Preposições e conectores</b><br>• <i>owing to / due to / because of / as a result of + substantivo</i>: <i>closed owing to the lack of customers</i><br>• <i>As a result, … · Consequently, … · Therefore, …</i> (início de frase)" + HR +
     "<b>Cuidado</b><br>• ✘ <i>lead to increase</i> → ✔ <i>lead to an increase / lead to rents increasing</i><br>• ✘ <i>result on</i> → ✔ <i>result in</i>",
  es="<b>Causa → efecto (verbos)</b><br>• <i>X leads to Y · X results in Y · X causes Y · X gives rise to Y · X brings about Y</i><br>• <i>X contributes to Y</i> (es una de las causas)<br>• <i>Holiday flats have <b>led to</b> higher rents.</i> · <i>It has <b>resulted in</b> the closure of shops.</i>" + HR +
     "<b>Efecto ← causa</b><br>• <i>Y results from X · Y is due to X · Y is caused by X</i><br>• <i>The increase <b>is due to</b> tourism.</i> · <i>Higher rents <b>result from</b> the shortage of flats.</i>" + HR +
     "<b>Preposiciones y conectores</b><br>• <i>owing to / due to / because of / as a result of + sustantivo</i>: <i>closed owing to the lack of customers</i><br>• <i>As a result, … · Consequently, … · Therefore, …</i> (inicio de frase)" + HR +
     "<b>Cuidado</b><br>• ✘ <i>lead to increase</i> → ✔ <i>lead to an increase / lead to rents increasing</i><br>• ✘ <i>result on</i> → ✔ <i>result in</i>",
  en="<i>lead to · result in · cause · give rise to · bring about · contribute to</i>" + HR +
     "<i>result from · be due to · be caused by</i>" + HR +
     "<i>owing to · due to · as a result of + noun · As a result, · Consequently,</i>" + HR +
     "✘ <i>result on</i> · ✘ <i>lead to increase</i>",
 ),
 leitura=dict(
  tit="When tourists outnumber residents: the debate over overtourism",
  texto="Tourism is one of the world's largest industries. In Spain, it accounts for around 12% of GDP and supports millions of jobs, and the country received a record of more than 90 million international visitors in 2024. Yet in the summer of that year, thousands of residents marched through the streets of Barcelona, Málaga and the Canary Islands with banners reading \"Tourists go home\" and \"Our homes are not hotels\". How did a source of prosperity give rise to such anger?\nThe term \"overtourism\" describes situations in which the number of visitors to a place leads to a decline in the quality of life of residents or the quality of the visitor experience. One of the main concerns is housing. The rapid growth of holiday rentals through online platforms has contributed to rising rents in many city centres, as owners can earn more from short-term visitors than from long-term tenants. As a result, many residents — particularly young people — have been priced out of their own neighbourhoods.\nOther problems result from the concentration of visitors in small areas: crowded streets and public transport, noise, litter and pressure on water supplies, which is especially serious in regions affected by drought. Traditional shops may be replaced by businesses aimed at tourists, which can bring about a loss of local identity.\nIn response, cities have adopted a range of measures. Barcelona announced that it would stop renewing licences for tourist flats by 2028. Amsterdam has banned new hotels in the city centre and launched campaigns discouraging certain types of visitors. Several destinations have increased tourist taxes and used the money to improve public services.\nMost experts agree that the solution is not to stop tourism, which brings undeniable economic benefits, but to manage it better — spreading visitors over more places and seasons, protecting housing for residents and ensuring that local communities share in the profits.",
  perguntas=[
   ["What percentage of Spain's GDP does tourism account for?", "around 12%", ["around 12%", "around 50%", "around 2%"]],
   ["What does \"overtourism\" describe?", "too many visitors reducing quality of life or experience", ["too many visitors reducing quality of life or experience", "a lack of tourists", "very expensive holidays"]],
   ["Why have rents risen in many city centres?", "Holiday rentals earn owners more than long-term tenants.", ["Holiday rentals earn owners more than long-term tenants.", "Residents earn more money.", "New flats are built every day."]],
   ["What did Barcelona announce?", "It would stop renewing licences for tourist flats by 2028.", ["It would stop renewing licences for tourist flats by 2028.", "It would ban all tourists.", "It would build more hotels."]],
   ["What do most experts recommend?", "managing tourism better rather than stopping it", ["managing tourism better rather than stopping it", "closing all borders", "encouraging more cruise ships"]],
  ],
  glossario=[["GDP", "PIB", "PIB", "the total value of a country's economy"], ["banner", "faixa", "pancarta", "a long sign carried at a protest"], ["tenant", "inquilino", "inquilino", "a person who pays rent"], ["priced out", "expulso pelos preços", "expulsado por los precios", "unable to afford to live somewhere"], ["drought", "seca", "sequía", "a long period without rain"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um parágrafo (cerca de 110 palavras) sobre os efeitos positivos e negativos do turismo numa cidade que você conhece. Use pelo menos oito expressões de causa e efeito da lição.",
   es="Escribe un párrafo (unas 110 palabras) sobre los efectos positivos y negativos del turismo en una ciudad que conozcas. Usa al menos ocho expresiones de causa y efecto de la lección.",
   en="Write a paragraph (about 110 words) about the positive and negative effects of tourism in a city you know. Use at least eight cause-and-effect expressions from the lesson."),
  min=100, usar=["has led to", "resulted in", "owing to", "has given rise to", "is due to", "has contributed to", "As a result", "brought about", "Consequently"],
  modelo="In San Sebastián, the growth of tourism has led to both benefits and problems. On the positive side, the city's international reputation for food has resulted in thousands of new jobs, and many restaurants survived difficult years owing to foreign visitors. Tourism has also brought about the restoration of several historic buildings. However, the boom in holiday flats has given rise to serious concerns. The sharp increase in rents is due to many factors, but tourism has contributed to it significantly. As a result, many young people have moved to nearby towns. Consequently, the city council has limited new tourist licences in the old town.",
  dicas=dict(pt="In…, the growth of tourism has led to… · On the positive side, … has resulted in… · …survived… owing to… · Tourism has also brought about… · However, … has given rise to… · The… is due to many factors, but tourism has clearly contributed to it · As a result, … · Consequently, …", es="In…, the growth of tourism has led to… · On the positive side, … has resulted in… · …survived… owing to… · Tourism has also brought about… · However, … has given rise to… · The… is due to many factors, but tourism has clearly contributed to it · As a result, … · Consequently, …", en="In…, the growth of tourism has led to… · On the positive side, … has resulted in… · …survived… owing to… · Tourism has also brought about… · However, … has given rise to… · The… is due to many factors, but tourism has clearly contributed to it · As a result, … · Consequently, …"),
 ),
 ex=[
  ["The number of holiday flats in our ___ has tripled.", "neighbourhood", ["neighbourhood", "neighbour", "neighbouring"]],
  ["It has led ___ a huge rise in rents.", "to", ["to", "in", "on"]],
  ["Many long-term residents have been forced to move ___.", "out", ["out", "off", "away of"]],
  ["…which has resulted ___ the closure of local shops.", "in", ["in", "on", "to"]],
  ["The bakery closed ___ to the lack of customers.", "owing", ["owing", "owning", "owed"]],
  ["Now it's a ___ shop.", "souvenir", ["souvenir", "supervisor", "souvenirs of"]],
  ["It has given ___ to dozens of complaints.", "rise", ["rise", "raise", "risen"]],
  ["Is the increase ___ to tourism alone?", "due", ["due", "owing", "thanks"]],
  ["…but it has certainly contributed ___ the problem.", "to", ["to", "for", "in"]],
  ["What are we going to propose to the city ___?", "council", ["council", "counsel", "councillor"]],
  ["Tourism has brought ___ some positive changes too.", "about", ["about", "up", "on"]],
  ["___, we shouldn't ask for fewer tourists, but for better management.", "Consequently", ["Consequently", "Consequence", "Consequent"]],
 ],
 ex2=[
  ["The flooding resulted ___ heavy rain.", "from", ["from", "in", "of"]],
  ["The heavy rain resulted ___ flooding.", "in", ["in", "from", "on"]],
  ["The flight was cancelled ___ to bad weather.", "due", ["due", "because", "result"]],
  ["Lack of sleep can lead to ___ problems.", "health", ["health", "healthy", "healthily"]],
  ["The new law brought ___ major changes.", "about", ["about", "up", "in"]],
  ["Many factors contributed ___ the crisis.", "to", ["to", "for", "at"]],
  ["Prices rose sharply. As a ___, sales fell.", "result", ["result", "consequent", "cause"]],
  ["The decision gave rise ___ protests.", "to", ["to", "of", "at"]],
 ],
 falar=[
  ["The number of holiday flats has tripled in five years.", "O número de apartamentos para temporada triplicou em cinco anos.", "El número de pisos turísticos se ha triplicado en cinco años."],
  ["It has led to a huge rise in rents.", "Isso levou a um enorme aumento dos aluguéis.", "Eso ha provocado una subida enorme de los alquileres."],
  ["Many long-term residents have been forced to move out.", "Muitos moradores antigos foram obrigados a se mudar.", "Muchos vecinos de toda la vida se han visto obligados a irse."],
  ["The bakery closed owing to the lack of customers.", "A padaria fechou por falta de clientes.", "La panadería cerró por falta de clientes."],
  ["It has given rise to dozens of complaints.", "Isso deu origem a dezenas de reclamações.", "Ha dado lugar a decenas de quejas."],
  ["Is the increase due to tourism alone?", "O aumento se deve só ao turismo?", "¿El aumento se debe solo al turismo?"],
  ["Tourism has certainly contributed to the problem.", "O turismo certamente contribuiu para o problema.", "El turismo sin duda ha contribuido al problema."],
  ["Tourism has brought about some positive changes too.", "O turismo também trouxe algumas mudanças positivas.", "El turismo también ha traído algunos cambios positivos."],
  ["The old market was restored thanks to tourist taxes.", "O mercado antigo foi restaurado graças às taxas turísticas.", "El antiguo mercado se restauró gracias a la tasa turística."],
  ["We shouldn't ask for fewer tourists, but for better management.", "Não devemos pedir menos turistas, mas uma gestão melhor.", "No deberíamos pedir menos turistas, sino una mejor gestión."],
 ],
 trans=[
  ["neg", "Tourism has contributed to the problem.", ["Tourism hasn't contributed to the problem.", "Tourism has not contributed to the problem."]],
  ["perg", "The increase is due to tourism.", ["Is the increase due to tourism?"]],
  ["sujeito", "Holiday flats have led to higher rents.", ["Cruise ships have led to higher rents."], "Cruise ships"],
  ["corrigir", "The holiday flats resulted on higher rents.", ["The holiday flats resulted in higher rents."]],
  ["corrigir", "The museum closed owing to it was too expensive.", ["The museum closed owing to the high costs.", "The museum closed because it was too expensive."]],
  ["corrigir", "The festival has lead to more noise in the old town.", ["The festival has led to more noise in the old town."]],
  ["corrigir", "The new airport gave raise to protests.", ["The new airport gave rise to protests."]],
  ["completar", "(…apartamentos para temporada) …holiday ___", ["flats"]],
  ["completar", "(…loja de lembrancinhas) …a souvenir ___", ["shop"]],
  ["completar", "(…prefeitura) …the city ___", ["council"]],
 ],
))

ES = {
 "…taxa de entrada": "…tasa de entrada",
 "…reduzir a nossa pegada": "…reducir nuestra huella",
 "…folga": "…días libres",
 "…nuvem de cinzas": "…nube de ceniza",
 "…espaço aéreo": "…espacio aéreo",
 "…estava prestes a": "…estaba a punto de",
 "…alta temporada": "…temporada alta",
 "…armadilha para turistas": "…trampa para turistas",
 "…companhia aérea de baixo custo": "…aerolínea de bajo coste",
 "…a pé": "…a pie",
 "…obras na estrada": "…obras en la carretera",
 "…meio dormindo": "…medio dormido",
 "…apartamentos para temporada": "…pisos turísticos",
 "…loja de lembrancinhas": "…tienda de recuerdos",
 "…prefeitura": "…ayuntamiento",
}

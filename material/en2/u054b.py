# Evans Languages — inglês v2 · B1 · Unidade 54 "She asked me where I lived: reported questions" · lições 536–540
L = []
HR = '<hr class="gram-sep">'

L.append(dict(
 id=536, tit="The officer asked me what I had seen", pt="Depoimento de testemunha: misturando perguntas e respostas", es="Declaración de testigo: mezclando preguntas y respuestas", en="A witness statement: mixing questions and answers",
 cenas=[dict(pt="O acidente", es="El accidente", en="The accident"), dict(pt="Contando para a família", es="Contándolo en casa", en="Telling the family")],
 dlg=[
  ["Officer", "You saw the accident, didn't you? Can you tell me what happened?", "Você viu o acidente, não viu? Pode me contar o que aconteceu?", "Usted vio el accidente, ¿verdad? ¿Puede contarme qué pasó?"],
  ["Omar", "Yes. A white van went through a red light and hit a cyclist.", "Sim. Uma van branca furou o sinal vermelho e bateu num ciclista.", "Sí. Una furgoneta blanca se saltó el semáforo en rojo y atropelló a un ciclista."],
  ["Officer", "Where were you standing?", "Onde você estava?", "¿Dónde estaba usted?"],
  ["Omar", "At the bus stop, on the corner. I had a very clear view.", "No ponto de ônibus, na esquina. Eu tinha uma visão bem clara.", "En la parada del autobús, en la esquina. Lo vi perfectamente."],
  ["Officer", "Did you see the driver's face?", "Você viu o rosto do motorista?", "¿Vio la cara del conductor?"],
  ["Omar", "Only for a second. He had a beard and was wearing a red cap.", "Só por um segundo. Ele tinha barba e estava de boné vermelho.", "Solo un segundo. Tenía barba y llevaba una gorra roja."],
  ["Officer", "Did the van stop?", "A van parou?", "¿Paró la furgoneta?"],
  ["Omar", "No, it drove away very fast. But I remember part of the number plate.", "Não, saiu bem rápido. Mas eu lembro de parte da placa.", "No, se fue muy deprisa. Pero recuerdo parte de la matrícula."],
 ],
 cena2=[
  ["Wife", "You're late! Where have you been?", "Você está atrasado! Onde você estava?", "¡Llegas tarde! ¿Dónde estabas?"],
  ["Omar", "At the police station. I saw an accident. The officer asked me what I had seen and where I had been standing.", "Na delegacia. Vi um acidente. O policial me perguntou o que eu tinha visto e onde eu estava.", "En la comisaría. Vi un accidente. El agente me preguntó qué había visto y dónde estaba."],
  ["Wife", "Is the cyclist OK?", "O ciclista está bem?", "¿Está bien el ciclista?"],
  ["Omar", "The officer said he had a broken arm, but he would be fine. He asked me if I could come back tomorrow to sign a statement.", "O policial disse que ele quebrou o braço, mas que ia ficar bem. Ele me perguntou se eu podia voltar amanhã para assinar um depoimento.", "El agente dijo que tenía el brazo roto, pero que se pondría bien. Me preguntó si podía volver mañana a firmar una declaración."],
 ],
 voc=[
  ["officer (police officer)", "policial", "agente (de policía)", "a member of the police"],
  ["witness", "testemunha", "testigo", "a person who sees a crime or accident"],
  ["van", "van, furgão", "furgoneta", "a vehicle for carrying goods"],
  ["go through a red light", "furar o sinal vermelho", "saltarse un semáforo en rojo", "not stop at a red traffic light"],
  ["hit", "bater em, atropelar", "atropellar, chocar con", "crash into"],
  ["cyclist", "ciclista", "ciclista", "a person riding a bicycle"],
  ["bus stop", "ponto de ônibus", "parada de autobús", "where buses stop"],
  ["clear view", "visão clara", "buena vista", "able to see well"],
  ["beard", "barba", "barba", "hair on a man's chin"],
  ["cap", "boné", "gorra", "a soft hat"],
  ["drive away", "ir embora (de carro)", "marcharse (en coche)", "leave in a vehicle"],
  ["number plate", "placa (do carro)", "matrícula", "the numbers and letters on a car"],
  ["police station", "delegacia", "comisaría", "the office of the police"],
  ["broken arm", "braço quebrado", "brazo roto", "an arm with a broken bone"],
  ["sign", "assinar", "firmar", "write your name on"],
  ["statement", "depoimento", "declaración", "a formal written account"],
 ],
 gram=dict(
  pt="<b>Contar um interrogatório: perguntas + respostas</b><br>• <i>\"What happened?\"</i> → <i>He asked me <b>what had happened</b>.</i><br>• <i>\"Where were you standing?\"</i> → <i>He asked me <b>where I had been standing</b>.</i> (passado contínuo → past perfect contínuo, ou fica igual)<br>• <i>\"Did the van stop?\"</i> → <i>He asked <b>if the van had stopped</b>.</i>" + HR +
     "<b>As respostas com said / told / explained</b><br>• <i>I told him that a white van <b>had gone</b> through a red light.</i><br>• <i>I said I <b>had had</b> a very clear view.</i> · <i>I explained that it <b>had driven</b> away.</i>" + HR +
     "<b>Perguntas com \"didn't you?\"</b><br>• <i>\"You saw the accident, didn't you?\"</i> → <i>He asked me <b>if I had seen</b> the accident.</i>" + HR +
     "<b>Notícias recentes</b> (mesmo dia): pode ficar sem mudar<br>• <i>The officer said he <b>has</b> a broken arm, but he<b>'ll</b> be fine.</i>",
  es="<b>Contar un interrogatorio: preguntas + respuestas</b><br>• <i>\"What happened?\"</i> → <i>He asked me <b>what had happened</b>.</i><br>• <i>\"Where were you standing?\"</i> → <i>He asked me <b>where I had been standing</b>.</i> (pasado continuo → past perfect continuo, o se queda igual)<br>• <i>\"Did the van stop?\"</i> → <i>He asked <b>if the van had stopped</b>.</i>" + HR +
     "<b>Las respuestas con said / told / explained</b><br>• <i>I told him that a white van <b>had gone</b> through a red light.</i><br>• <i>I said I <b>had had</b> a very clear view.</i> · <i>I explained that it <b>had driven</b> away.</i>" + HR +
     "<b>Preguntas con \"didn't you?\"</b><br>• <i>\"You saw the accident, didn't you?\"</i> → <i>He asked me <b>if I had seen</b> the accident.</i>" + HR +
     "<b>Noticias recientes</b> (mismo día): puede no cambiar<br>• <i>The officer said he <b>has</b> a broken arm, but he<b>'ll</b> be fine.</i>",
  en="<i>\"What happened?\" → He asked me what had happened. \"Where were you standing?\" → where I had been standing. \"Did the van stop?\" → if the van had stopped.</i>" + HR +
     "Answers: <i>I told him that a van had gone through a red light. I explained that it had driven away.</i>" + HR +
     "<i>\"You saw it, didn't you?\" → He asked me if I had seen it.</i>" + HR +
     "Same-day news: backshift optional",
 ),
 leitura=dict(
  tit="Can we trust eyewitnesses?",
  texto="In 1984, a university student in North Carolina, Jennifer Thompson, was attacked in her flat. Afterwards, the police asked her if she could describe the man. She had looked carefully at his face during the attack, so she was sure she would recognise him. When officers showed her photos, she chose Ronald Cotton. Later, at the police station, she picked him again from a line of men. Cotton was sent to prison for life.\nEleven years later, DNA tests proved that Cotton was innocent. The real criminal was another man, Bobby Poole, who looked a little similar.\nJennifer was horrified. She asked herself how she could have been so wrong. The answer, according to psychologists, is that human memory isn't like a video camera. Every time we remember something, our brain rebuilds the memory, and it can change. When the police asked her whether she was sure, and seemed pleased with her answer, her confidence grew even stronger.\nToday, police in many countries have changed the way they interview witnesses. Officers are told not to show any reaction when a witness chooses a photo. They ask witnesses how sure they are immediately, before anything can influence them.\nAmazingly, Jennifer and Ronald Cotton later became friends. Together they wrote a book and now travel around the world, teaching police officers about the dangers of trusting memory too much.",
  perguntas=[
   ["What did the police ask Jennifer?", "if she could describe the man", ["if she could describe the man", "where she lived", "if she knew Ronald Cotton"]],
   ["How long was Cotton in prison before DNA proved he was innocent?", "eleven years", ["eleven years", "one year", "for life"]],
   ["According to psychologists, what is human memory like?", "It rebuilds and can change.", ["It rebuilds and can change.", "It's like a video camera.", "It never forgets faces."]],
   ["What are police officers told now?", "not to show any reaction", ["not to show any reaction", "to show many photos", "to ask the same question many times"]],
   ["What do Jennifer and Cotton do now?", "teach police about the dangers of memory", ["teach police about the dangers of memory", "work as police officers", "never speak to each other"]],
  ],
  glossario=[["attack", "atacar, ataque", "atacar, ataque", "use violence against someone"], ["recognise", "reconhecer", "reconocer", "know someone when you see them"], ["innocent", "inocente", "inocente", "not guilty"], ["horrified", "horrorizado", "horrorizado", "very shocked"], ["confidence", "confiança", "seguridad, confianza", "feeling sure"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Imagine que você viu um pequeno incidente (um roubo, um acidente, um animal perdido) e um policial ou segurança fez perguntas. Escreva o que ele perguntou e o que você respondeu (cerca de 100 palavras), com as mudanças de tempo.",
   es="Imagina que viste un pequeño incidente (un robo, un accidente, un animal perdido) y un policía o vigilante te hizo preguntas. Escribe lo que te preguntó y lo que respondiste (unas 100 palabras), con los cambios de tiempo.",
   en="Imagine you saw a small incident (a theft, an accident, a lost animal) and a police officer or security guard asked you questions. Write what they asked and what you answered (about 100 words), with tense changes."),
  min=90, usar=["asked me what", "had happened", "asked if", "I told"],
  modelo="Last Saturday I saw a man steal a woman's bag in the shopping centre. A security guard came over and asked me what had happened. I told him that a young man had grabbed the bag and run towards the exit. He asked me what the man looked like, so I described his clothes and his hair. Then he asked if I had seen which way he went. I said he had turned left outside. He wanted to know whether the woman was hurt, and I explained that she was fine but very upset. He thanked me and asked me to wait for the police.",
  dicas=dict(pt="Last… I saw… · … came over and asked me what had happened · I told him that… had… · He asked me what the man looked like · Then he asked if I had seen… · I said he had… · He wanted to know whether… · He asked me to wait…", es="Last… I saw… · … came over and asked me what had happened · I told him that… had… · He asked me what the man looked like · Then he asked if I had seen… · I said he had… · He wanted to know whether… · He asked me to wait…", en="Last… I saw… · … came over and asked me what had happened · I told him that… had… · He asked me what the man looked like · Then he asked if I had seen… · I said he had… · He wanted to know whether… · He asked me to wait…"),
 ),
 ex=[
  ["You saw the ___, didn't you?", "accident", ["accident", "incident of", "accidental"]],
  ["A white van went through a red ___.", "light", ["light", "lamp", "line"]],
  ["… and hit a ___.", "cyclist", ["cyclist", "cycle", "cycling"]],
  ["Where exactly were you ___ when it happened?", "standing", ["standing", "stand", "stood"]],
  ["At the bus ___, on the corner.", "stop", ["stop", "station", "step"]],
  ["I had a very clear ___.", "view", ["view", "vision of", "look of"]],
  ["He had a ___ and was wearing a red cap.", "beard", ["beard", "bear", "bread"]],
  ["It drove ___ very fast.", "away", ["away", "out of", "off of"]],
  ["I remember part of the number ___.", "plate", ["plate", "plane", "plat"]],
  ["The officer asked me what I ___ seen.", "had", ["had", "did", "was"]],
  ["The officer said he had a ___ arm.", "broken", ["broken", "broke", "break"]],
  ["He asked me if I could come back to sign a ___.", "statement", ["statement", "state", "station"]],
 ],
 ex2=[
  ["\"What did you see?\" → She asked me what I ___ seen.", "had", ["had", "did", "was"]],
  ["\"Where were you?\" → He asked where I ___ been.", "had", ["had", "was", "did"]],
  ["\"Did the car stop?\" → She asked if the car ___ stopped.", "had", ["had", "did", "was"]],
  ["\"What time was it?\" → He asked what time it ___ been.", "had", ["had", "was", "did"]],
  ["\"Can you describe him?\" → She asked if I ___ describe him.", "could", ["could", "did", "was"]],
  ["I ___ the officer that the van was white.", "told", ["told", "said", "asked"]],
  ["She explained ___ the driver had run away.", "that", ["that", "if", "what"]],
  ["\"Who was driving?\" → He asked who ___ been driving.", "had", ["had", "did", "was"]],
 ],
 falar=[
  ["You saw the accident, didn't you?", "Você viu o acidente, não viu?", "Usted vio el accidente, ¿verdad?"],
  ["A white van went through a red light and hit a cyclist.", "Uma van branca furou o sinal vermelho e bateu num ciclista.", "Una furgoneta blanca se saltó el semáforo en rojo y atropelló a un ciclista."],
  ["At the bus stop, on the corner. I had a very clear view.", "No ponto de ônibus, na esquina. Eu tinha uma visão bem clara.", "En la parada del autobús, en la esquina. Lo vi perfectamente."],
  ["He had a beard and was wearing a red cap.", "Ele tinha barba e estava de boné vermelho.", "Tenía barba y llevaba una gorra roja."],
  ["It drove away very fast.", "Saiu bem rápido.", "Se fue muy deprisa."],
  ["I remember part of the number plate.", "Eu lembro de parte da placa.", "Recuerdo parte de la matrícula."],
  ["The officer asked me what I had seen.", "O policial me perguntou o que eu tinha visto.", "El agente me preguntó qué había visto."],
  ["He asked me where I had been standing.", "Ele me perguntou onde eu estava.", "Me preguntó dónde estaba."],
  ["The officer said he had a broken arm, but he would be fine.", "O policial disse que ele quebrou o braço, mas que ia ficar bem.", "El agente dijo que tenía el brazo roto, pero que se pondría bien."],
  ["He asked me if I could come back tomorrow to sign a statement.", "Ele me perguntou se eu podia voltar amanhã para assinar um depoimento.", "Me preguntó si podía volver mañana a firmar una declaración."],
 ],
 trans=[
  ["neg", "The van stopped.", ["The van didn't stop.", "The van did not stop."]],
  ["perg", "He asked you what you had seen.", ["Did he ask you what you had seen?"]],
  ["sujeito", "He asked me what I had seen.", ["She asked me what I had seen."], "She"],
  ["corrigir", "The officer asked me what had I seen.", ["The officer asked me what I had seen."]],
  ["corrigir", "He asked if the van did stop.", ["He asked if the van had stopped.", "He asked if the van stopped."]],
  ["corrigir", "I said him that the van was white.", ["I told him that the van was white.", "I said that the van was white."]],
  ["corrigir", "She asked where was I standing.", ["She asked where I was standing.", "She asked where I had been standing."]],
  ["completar", "(O policial me perguntou o que eu tinha visto) The officer ___.", ["asked me what I had seen", "asked me what I'd seen"]],
  ["completar", "(Ele perguntou se a van tinha parado) He ___.", ["asked if the van had stopped", "asked whether the van had stopped"]],
  ["completar", "(Eu disse a ele que a van era branca) I ___.", ["told him that the van was white", "told him the van was white"]],
 ],
))

L.append(dict(
 id=537, tit="We asked 100 people whether they were happy", pt="Relatar resultados de uma pesquisa", es="Contar los resultados de una encuesta", en="Reporting survey results",
 cenas=[dict(pt="A pesquisa da turma", es="La encuesta de la clase", en="The class survey"), dict(pt="Apresentando os números", es="Presentando los números", en="Presenting the numbers")],
 dlg=[
  ["Teacher", "OK, group B. What was your survey about?", "Tá, grupo B. Sobre o que era a pesquisa de vocês?", "Bien, grupo B. ¿De qué trataba vuestra encuesta?"],
  ["Zara", "We asked 100 students how they got to school and how long it took.", "A gente perguntou a 100 alunos como eles vinham para a escola e quanto tempo levava.", "Preguntamos a 100 alumnos cómo venían al colegio y cuánto tardaban."],
  ["Teacher", "Interesting. And what did you find?", "Interessante. E o que vocês descobriram?", "Interesante. ¿Y qué descubristeis?"],
  ["Zara", "Most of them said they came by bus. About a quarter said they walked.", "A maioria disse que vinha de ônibus. Cerca de um quarto disse que vinha a pé.", "La mayoría dijo que venía en autobús. Más o menos una cuarta parte dijo que venía andando."],
  ["Kai", "Only five people told us they cycled. We asked them why there weren't more cyclists.", "Só cinco pessoas disseram que vinham de bicicleta. Perguntamos a elas por que não tinha mais ciclistas.", "Solo cinco personas nos dijeron que venían en bici. Les preguntamos por qué no había más ciclistas."],
  ["Teacher", "And what did they say?", "E o que eles disseram?", "¿Y qué dijeron?"],
  ["Kai", "Nearly all of them said the roads were too dangerous and there were no bike lanes.", "Quase todos disseram que as ruas eram perigosas demais e que não tinha ciclovia.", "Casi todos dijeron que las calles eran demasiado peligrosas y que no había carriles bici."],
  ["Zara", "We also asked whether they would cycle if it was safer. Sixty per cent said yes!", "A gente também perguntou se eles iriam de bicicleta se fosse mais seguro. Sessenta por cento disseram que sim!", "También preguntamos si irían en bici si fuera más seguro. ¡El sesenta por ciento dijo que sí!"],
 ],
 cena2=[
  ["Teacher", "Great results. What do you conclude?", "Ótimos resultados. O que vocês concluem?", "Muy buenos resultados. ¿Qué concluís?"],
  ["Zara", "That the town needs more bike lanes. We're going to send our results to the council.", "Que a cidade precisa de mais ciclovias. Vamos mandar os nossos resultados para a prefeitura.", "Que la ciudad necesita más carriles bici. Vamos a enviar nuestros resultados al ayuntamiento."],
  ["Teacher", "Excellent idea. Did anyone say anything surprising?", "Ótima ideia. Alguém disse algo surpreendente?", "Excelente idea. ¿Alguien dijo algo sorprendente?"],
  ["Kai", "One boy told us he came to school by horse! He lives on a farm.", "Um menino disse que vinha para a escola a cavalo! Ele mora numa fazenda.", "¡Un chico nos dijo que venía al colegio a caballo! Vive en una granja."],
 ],
 voc=[
  ["survey", "pesquisa, enquete", "encuesta", "a set of questions asked to many people"],
  ["get to (school)", "chegar a, ir para", "llegar a, ir a", "travel to"],
  ["find (found)", "descobrir", "descubrir", "discover a result"],
  ["most of them", "a maioria deles", "la mayoría", "the biggest part of a group"],
  ["a quarter", "um quarto", "una cuarta parte", "25 per cent"],
  ["cycle", "andar de bicicleta", "ir en bici", "ride a bicycle"],
  ["nearly all", "quase todos", "casi todos", "almost everyone"],
  ["dangerous", "perigoso", "peligroso", "not safe"],
  ["bike lane", "ciclovia", "carril bici", "a part of the road for bicycles"],
  ["safer", "mais seguro", "más seguro", "less dangerous"],
  ["per cent", "por cento", "por ciento", "out of 100"],
  ["result", "resultado", "resultado", "what you find at the end"],
  ["conclude", "concluir", "concluir", "decide after thinking about the facts"],
  ["council", "prefeitura, câmara", "ayuntamiento", "the local government"],
  ["surprising", "surpreendente", "sorprendente", "unexpected"],
  ["by horse", "a cavalo", "a caballo", "riding a horse"],
 ],
 gram=dict(
  pt="<b>Relatar as perguntas da pesquisa</b><br>• <i>We asked 100 students <b>how they got</b> to school.</i><br>• <i>We asked <b>whether they would</b> cycle if it was safer.</i><br>• <i>We asked them <b>why there weren't</b> more cyclists.</i>" + HR +
     "<b>Relatar as respostas com quantidades</b><br>• <i><b>Most of them</b> said… · <b>About a quarter</b> said… · <b>Nearly all of them</b> said… · <b>Only five people</b> told us… · <b>Sixty per cent</b> said yes · <b>Nobody</b> said…</i>" + HR +
     "<b>Verbo no singular ou plural?</b><br>• <i>Most <b>of the students</b> <b>were</b>… · <b>Sixty per cent</b> of the students <b>were</b>… · <b>Nobody was</b>… · <b>One boy was</b>…</i>" + HR +
     "<b>Frases úteis</b><br>• <i>The survey was about… · We found that… · According to our survey, … · We conclude that…</i>",
  es="<b>Contar las preguntas de la encuesta</b><br>• <i>We asked 100 students <b>how they got</b> to school.</i><br>• <i>We asked <b>whether they would</b> cycle if it was safer.</i><br>• <i>We asked them <b>why there weren't</b> more cyclists.</i>" + HR +
     "<b>Contar las respuestas con cantidades</b><br>• <i><b>Most of them</b> said… · <b>About a quarter</b> said… · <b>Nearly all of them</b> said… · <b>Only five people</b> told us… · <b>Sixty per cent</b> said yes · <b>Nobody</b> said…</i>" + HR +
     "<b>¿Verbo en singular o plural?</b><br>• <i>Most <b>of the students</b> <b>were</b>… · <b>Sixty per cent</b> of the students <b>were</b>… · <b>Nobody was</b>… · <b>One boy was</b>…</i>" + HR +
     "<b>Frases útiles</b><br>• <i>The survey was about… · We found that… · According to our survey, … · We conclude that…</i>",
  en="Questions: <i>We asked 100 students how they got to school / whether they would cycle / why there weren't more cyclists.</i>" + HR +
     "Answers: <i>Most of them said… About a quarter said… Nearly all of them… Only five people told us… Sixty per cent said yes. Nobody said…</i>" + HR +
     "<i>Most of the students were… Nobody was…</i>" + HR +
     "<i>We found that… According to our survey… We conclude that…</i>",
 ),
 leitura=dict(
  tit="What makes a job good? Survey results",
  texto="Last year, an international recruitment company asked 20,000 workers in 15 countries what they wanted most from their jobs. The results were surprising.\nWhen the researchers asked people whether salary was the most important thing, only 32 per cent said yes. Most people said that a good relationship with their manager and colleagues mattered more. \"I'd rather earn a bit less and work with nice people,\" one Spanish worker told the researchers.\nThe second most popular answer was flexibility. Nearly two thirds of the people under 35 said they wanted to choose when and where they worked. When researchers asked them if they would accept a lower salary for the chance to work from home, almost half said they would.\nThere were also some differences between countries. In Japan and South Korea, most workers said job security was their top priority. In the Netherlands and Denmark, people talked more about having enough free time. Brazilian workers were the most likely to say that they wanted their job to be fun.\nFinally, the researchers asked everyone whether they were happy in their current job. Only 41 per cent said they were. More than a quarter told researchers they were planning to look for a new job in the next twelve months.\n\"Companies need to listen,\" says the report's author, Diane Ross. \"Money isn't enough any more.\"",
  perguntas=[
   ["How many workers were asked?", "20,000", ["20,000", "15", "2,000"]],
   ["What percentage said salary was the most important thing?", "32 per cent", ["32 per cent", "41 per cent", "60 per cent"]],
   ["What did most people say mattered more?", "a good relationship with managers and colleagues", ["a good relationship with managers and colleagues", "a big office", "long holidays"]],
   ["What did most workers in Japan and South Korea say?", "Job security was their top priority.", ["Job security was their top priority.", "They wanted fun.", "They wanted more free time."]],
   ["How many people said they were happy in their current job?", "41 per cent", ["41 per cent", "most of them", "a quarter"]],
  ],
  glossario=[["recruitment", "recrutamento", "contratación", "finding people for jobs"], ["matter", "importar", "importar", "be important"], ["flexibility", "flexibilidade", "flexibilidad", "being able to change easily"], ["security", "estabilidade, segurança", "estabilidad, seguridad", "not being in danger of losing something"], ["priority", "prioridade", "prioridad", "the most important thing"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Faça (de verdade ou na imaginação) uma pequena pesquisa com amigos, família ou colegas sobre um tema (celular, esporte, comida, férias). Relate as perguntas e os resultados (cerca de 100 palavras), usando asked, said e expressões de quantidade.",
   es="Haz (de verdad o en tu imaginación) una pequeña encuesta a amigos, familia o compañeros sobre un tema (móvil, deporte, comida, vacaciones). Cuenta las preguntas y los resultados (unas 100 palabras), usando asked, said y expresiones de cantidad.",
   en="Do (really or in your imagination) a small survey of friends, family or colleagues about a topic (phones, sport, food, holidays). Report the questions and results (about 100 words), using asked, said and quantity expressions."),
  min=90, usar=["We asked", "Most of them said", "whether", "per cent"],
  modelo="Last month we did a survey about mobile phones in our English class. We asked 30 students how many hours a day they used their phones. Most of them said they used them for more than four hours! About a third said they checked their phones in the middle of the night. We also asked whether they could live without a phone for a week. Only three people said yes. Then we asked what they used their phones for most. Nearly everyone said social media and messages. Only 10 per cent said they used them to study. We were quite shocked by the results.",
  dicas=dict(pt="Last month we did a survey about… · We asked 30… how many / how often… · Most of them said… · About a third said… · We also asked whether… · Only three people said… · Nearly everyone said… · Only 10 per cent said…", es="Last month we did a survey about… · We asked 30… how many / how often… · Most of them said… · About a third said… · We also asked whether… · Only three people said… · Nearly everyone said… · Only 10 per cent said…", en="Last month we did a survey about… · We asked 30… how many / how often… · Most of them said… · About a third said… · We also asked whether… · Only three people said… · Nearly everyone said… · Only 10 per cent said…"),
 ),
 ex=[
  ["What was your ___ about?", "survey", ["survey", "service", "surface"]],
  ["We asked 100 students how they ___ to school.", "got", ["got", "did get", "get they"]],
  ["And what did you ___?", "find", ["find", "found", "finding"]],
  ["___ of them said they came by bus.", "Most", ["Most", "Almost", "Mostly"]],
  ["About a ___ said they walked.", "quarter", ["quarter", "quart", "four"]],
  ["Only five people told us they ___.", "cycled", ["cycled", "did cycle", "cycles"]],
  ["We asked them why there ___ more cyclists.", "weren't", ["weren't", "aren't they", "didn't"]],
  ["___ all of them said the roads were too dangerous.", "Nearly", ["Nearly", "Near", "Nearby"]],
  ["… and there were no bike ___.", "lanes", ["lanes", "lines", "lands"]],
  ["Sixty per ___ said yes!", "cent", ["cent", "cents", "century"]],
  ["What do you ___?", "conclude", ["conclude", "include", "conclusion"]],
  ["One boy told us he came to school by ___!", "horse", ["horse", "house", "hose"]],
 ],
 ex2=[
  ["We asked people ___ often they exercised.", "how", ["how", "what", "if"]],
  ["Most of the people we asked ___ happy.", "were", ["were", "was", "is"]],
  ["Nobody ___ that they liked the new design.", "said", ["said", "told", "asked"]],
  ["We asked them ___ they had ever been abroad.", "whether", ["whether", "that", "what"]],
  ["About half ___ them said they read every day.", "of", ["of", "for", "from"]],
  ["Seventy per cent of the students ___ a smartphone.", "had", ["had", "has", "having"]],
  ["___ to our survey, most people prefer summer.", "According", ["According", "Agreeing", "Accordingly"]],
  ["We found ___ young people sleep less than adults.", "that", ["that", "what", "if"]],
 ],
 falar=[
  ["What was your survey about?", "Sobre o que era a pesquisa de vocês?", "¿De qué trataba vuestra encuesta?"],
  ["We asked 100 students how they got to school.", "A gente perguntou a 100 alunos como eles vinham para a escola.", "Preguntamos a 100 alumnos cómo venían al colegio."],
  ["Most of them said they came by bus.", "A maioria disse que vinha de ônibus.", "La mayoría dijo que venía en autobús."],
  ["About a quarter said they walked.", "Cerca de um quarto disse que vinha a pé.", "Más o menos una cuarta parte dijo que venía andando."],
  ["We asked them why there weren't more cyclists.", "Perguntamos a eles por que não tinha mais ciclistas.", "Les preguntamos por qué no había más ciclistas."],
  ["Nearly all of them said the roads were too dangerous.", "Quase todos disseram que as ruas eram perigosas demais.", "Casi todos dijeron que las calles eran demasiado peligrosas."],
  ["We also asked whether they would cycle if it was safer.", "A gente também perguntou se eles iriam de bicicleta se fosse mais seguro.", "También preguntamos si irían en bici si fuera más seguro."],
  ["Sixty per cent said yes!", "Sessenta por cento disseram que sim!", "¡El sesenta por ciento dijo que sí!"],
  ["We're going to send our results to the council.", "Vamos mandar os nossos resultados para a prefeitura.", "Vamos a enviar nuestros resultados al ayuntamiento."],
  ["One boy told us he came to school by horse!", "Um menino disse que vinha para a escola a cavalo!", "¡Un chico nos dijo que venía al colegio a caballo!"],
 ],
 trans=[
  ["neg", "Most of them said they came by bus.", ["Most of them said they didn't come by bus.", "Most of them said they did not come by bus."]],
  ["perg", "You asked them why they didn't cycle.", ["Did you ask them why they didn't cycle?"]],
  ["sujeito", "One boy told us he came by horse.", ["One girl told us she came by horse."], "One girl"],
  ["corrigir", "We asked them how did they get to school.", ["We asked them how they got to school."]],
  ["corrigir", "Most of them was happy.", ["Most of them were happy."]],
  ["corrigir", "We asked if would they cycle.", ["We asked if they would cycle."]],
  ["corrigir", "Nearly all of them told that the roads were dangerous.", ["Nearly all of them said that the roads were dangerous.", "Nearly all of them told us that the roads were dangerous."]],
  ["completar", "(A maioria disse que vinha de ônibus) ___.", ["Most of them said they came by bus.", "Most said they came by bus.", "Most of them said that they came by bus."]],
  ["completar", "(Perguntamos se eles iriam de bicicleta) We ___.", ["asked if they would cycle", "asked whether they would cycle", "asked them if they would cycle"]],
  ["completar", "(Quase todos disseram que sim) ___.", ["Nearly all of them said yes.", "Nearly everyone said yes.", "Almost all of them said yes."]],
 ],
))

L.append(dict(
 id=538, tit="I asked them when it would arrive", pt="Contar uma ligação para o atendimento ao cliente", es="Contar una llamada al servicio de atención al cliente", en="Reporting a customer service call",
 cenas=[dict(pt="A geladeira que não chegou", es="La nevera que no llegó", en="The fridge that didn't arrive"), dict(pt="Segunda ligação", es="Segunda llamada", en="Second call")],
 dlg=[
  ["Tim", "Did you call the shop about the fridge?", "Você ligou para a loja sobre a geladeira?", "¿Llamaste a la tienda por lo de la nevera?"],
  ["Eve", "Yes, I was on the phone for forty minutes!", "Sim, fiquei quarenta minutos no telefone!", "¡Sí, estuve cuarenta minutos al teléfono!"],
  ["Tim", "What did they say?", "O que eles disseram?", "¿Qué te dijeron?"],
  ["Eve", "First, a machine asked me if I wanted to speak to a person. Then I waited for twenty minutes.", "Primeiro, uma máquina me perguntou se eu queria falar com uma pessoa. Depois esperei vinte minutos.", "Primero una máquina me preguntó si quería hablar con una persona. Luego esperé veinte minutos."],
  ["Tim", "Typical. And when you finally spoke to someone?", "Típico. E quando você finalmente falou com alguém?", "Típico. ¿Y cuando por fin hablaste con alguien?"],
  ["Eve", "The man asked me what my order number was. I asked him when the fridge would arrive.", "O rapaz me perguntou qual era o número do meu pedido. Eu perguntei quando a geladeira ia chegar.", "El chico me preguntó cuál era mi número de pedido. Yo le pregunté cuándo llegaría la nevera."],
  ["Tim", "And?", "E aí?", "¿Y?"],
  ["Eve", "He said he didn't know where it was! He promised to call me back within an hour.", "Ele disse que não sabia onde ela estava! Prometeu me ligar de volta em uma hora.", "¡Dijo que no sabía dónde estaba! Prometió llamarme en menos de una hora."],
 ],
 cena2=[
  ["Tim", "Did he call back?", "Ele ligou de volta?", "¿Te devolvió la llamada?"],
  ["Eve", "No! So I called again and asked to speak to a manager.", "Não! Aí eu liguei de novo e pedi para falar com um gerente.", "¡No! Así que volví a llamar y pedí hablar con un encargado."],
  ["Tim", "Good for you. What did she say?", "Muito bem. O que ela disse?", "Bien hecho. ¿Qué te dijo?"],
  ["Eve", "She apologised and told me it would arrive tomorrow. She also asked if I'd like a discount!", "Ela pediu desculpas e disse que chegaria amanhã. Também perguntou se eu queria um desconto!", "Se disculpó y me dijo que llegaría mañana. ¡También me preguntó si quería un descuento!"],
 ],
 voc=[
  ["fridge", "geladeira", "nevera", "a machine that keeps food cold"],
  ["be on the phone", "estar no telefone", "estar al teléfono", "be talking on the phone"],
  ["machine", "máquina, gravação", "máquina, contestador", "an automatic system"],
  ["speak to a person", "falar com uma pessoa", "hablar con una persona", "talk to a human"],
  ["finally", "finalmente", "por fin", "at last"],
  ["order number", "número do pedido", "número de pedido", "the reference for what you bought"],
  ["arrive", "chegar", "llegar", "reach a place"],
  ["call back", "ligar de volta", "devolver la llamada", "phone again later"],
  ["within an hour", "em até uma hora", "en menos de una hora", "before one hour has passed"],
  ["ask to speak to", "pedir para falar com", "pedir hablar con", "request to talk to"],
  ["Good for you.", "Muito bem.", "Bien hecho.", "well done"],
  ["apologise", "pedir desculpas", "disculparse", "say sorry"],
  ["discount", "desconto", "descuento", "a lower price"],
  ["customer service", "atendimento ao cliente", "atención al cliente", "the department that helps customers"],
  ["hold (on the phone)", "aguardar na linha", "esperar en línea", "wait on the phone"],
  ["put through", "transferir (a ligação)", "pasar (la llamada)", "connect a phone call"],
 ],
 gram=dict(
  pt="<b>Contar uma ligação: as suas perguntas e as deles</b><br>• <i>A machine asked me <b>if I wanted</b> to speak to a person.</i><br>• <i>He asked me <b>what my order number was</b>.</i><br>• <i>I asked him <b>when the fridge would arrive</b>.</i>" + HR +
     "<b>As respostas e promessas</b><br>• <i>He said he <b>didn't know where it was</b>.</i> (pergunta indireta dentro do <i>said</i>)<br>• <i>He <b>promised to call</b> me back. · She <b>apologised</b> and <b>told me</b> it <b>would</b> arrive tomorrow.</i>" + HR +
     "<b>ask to + verbo</b> = pedir para (você mesmo) fazer algo<br>• <i>I <b>asked to speak</b> to a manager.</i> (eu queria falar)<br>• Compare: <i>I <b>asked him to call</b> me.</i> (ele devia ligar)" + HR +
     "<b>Frases de atendimento</b><br>• <i>Could you hold, please? · I'll put you through. · Can I have your order number? · I'm afraid I don't know. · I'll call you back.</i>",
  es="<b>Contar una llamada: tus preguntas y las suyas</b><br>• <i>A machine asked me <b>if I wanted</b> to speak to a person.</i><br>• <i>He asked me <b>what my order number was</b>.</i><br>• <i>I asked him <b>when the fridge would arrive</b>.</i>" + HR +
     "<b>Las respuestas y promesas</b><br>• <i>He said he <b>didn't know where it was</b>.</i> (pregunta indirecta dentro de <i>said</i>)<br>• <i>He <b>promised to call</b> me back. · She <b>apologised</b> and <b>told me</b> it <b>would</b> arrive tomorrow.</i>" + HR +
     "<b>ask to + verbo</b> = pedir (tú mismo) hacer algo<br>• <i>I <b>asked to speak</b> to a manager.</i> (yo quería hablar)<br>• Compara: <i>I <b>asked him to call</b> me.</i> (él debía llamar)" + HR +
     "<b>Frases de atención al cliente</b><br>• <i>Could you hold, please? · I'll put you through. · Can I have your order number? · I'm afraid I don't know. · I'll call you back.</i>",
  en="<i>A machine asked me if I wanted to speak to a person. He asked me what my order number was. I asked him when the fridge would arrive.</i>" + HR +
     "<i>He said he didn't know where it was. He promised to call me back. She told me it would arrive tomorrow.</i>" + HR +
     "<b>ask to</b> (you do it): <i>I asked to speak to a manager.</i> × <i>I asked him to call me.</i>" + HR +
     "<i>Could you hold? I'll put you through. I'll call you back.</i>",
 ),
 leitura=dict(
  tit="Why do customer service calls take so long?",
  texto="Most of us have had the experience: you call a company with a simple question, and an hour later you're still listening to music on hold. A recent study in the UK found that customers spend an average of 32 minutes on each call to customer service — and many hang up before speaking to anyone.\nResearchers asked 2,000 people what annoyed them most about these calls. The top answer was being asked the same questions again and again. \"The machine asked me for my account number, then the first person asked me what it was, and then the second person asked me again,\" said one woman. Many people also complained that they were transferred to the wrong department.\nThe second biggest complaint was automated menus. When researchers asked people whether they preferred pressing buttons or speaking to a person, 87 per cent chose a person.\nSo why don't companies employ more staff? Experts say it's about money. A human call costs a company around £5, while an automated system costs about 50p.\nHowever, some companies are changing. A bank in Scotland recently promised its customers that they would always speak to a person within two minutes. When journalists asked the bank's director why, she said that happy customers were worth more than cheap systems. Since then, the number of new customers has increased by 20 per cent.",
  perguntas=[
   ["How long do UK customers spend on each customer service call, on average?", "32 minutes", ["32 minutes", "2 minutes", "an hour"]],
   ["What annoyed people most?", "being asked the same questions again and again", ["being asked the same questions again and again", "the music", "rude staff"]],
   ["What percentage preferred speaking to a person?", "87 per cent", ["87 per cent", "50 per cent", "20 per cent"]],
   ["Why don't companies employ more staff?", "It's more expensive.", ["It's more expensive.", "People don't want those jobs.", "Machines are friendlier."]],
   ["What happened after the Scottish bank's promise?", "New customers increased by 20 per cent.", ["New customers increased by 20 per cent.", "The bank closed.", "Calls got longer."]],
  ],
  glossario=[["on hold", "em espera", "en espera", "waiting on the phone"], ["hang up", "desligar (o telefone)", "colgar", "end a phone call"], ["annoy", "irritar", "molestar, fastidiar", "make a little angry"], ["transfer", "transferir", "transferir, pasar", "move a call to another person"], ["automated", "automático", "automatizado", "done by machines"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Conte uma ligação (ou chat) para um atendimento ao cliente (banco, internet, loja, companhia aérea) em cerca de 100 palavras. Relate as perguntas deles, as suas perguntas e as respostas. Use asked me if / what, I asked when / why, told me e promised to.",
   es="Cuenta una llamada (o chat) a un servicio de atención al cliente (banco, internet, tienda, aerolínea) en unas 100 palabras. Relata sus preguntas, tus preguntas y las respuestas. Usa asked me if / what, I asked when / why, told me y promised to.",
   en="Write about a call (or chat) to customer service (a bank, internet provider, shop, airline) in about 100 words. Report their questions, your questions and the answers. Use asked me if / what, I asked when / why, told me and promised to."),
  min=90, usar=["asked me what", "I asked", "told me", "promised to"],
  modelo="Last week my internet stopped working, so I called my provider. First, a machine asked me if I had tried turning the router off and on again. I had! After fifteen minutes, a woman answered. She asked me what my customer number was and where I lived. I asked her why the internet wasn't working. She told me there was a problem in my area. I asked when it would be fixed, and she said she didn't know. I asked to speak to a manager. He apologised, promised to send a technician the next day and gave me a month free.",
  dicas=dict(pt="Last week my… stopped working, so I called… · First, a machine asked me if I had… · After… minutes, … answered · She asked me what my… was · I asked her why… · She told me there was… · I asked when it would… · I asked to speak to… · He promised to…", es="Last week my… stopped working, so I called… · First, a machine asked me if I had… · After… minutes, … answered · She asked me what my… was · I asked her why… · She told me there was… · I asked when it would… · I asked to speak to… · He promised to…", en="Last week my… stopped working, so I called… · First, a machine asked me if I had… · After… minutes, … answered · She asked me what my… was · I asked her why… · She told me there was… · I asked when it would… · I asked to speak to… · He promised to…"),
 ),
 ex=[
  ["Did you call the shop about the ___?", "fridge", ["fridge", "bridge", "fringe"]],
  ["I was ___ the phone for forty minutes!", "on", ["on", "in", "at"]],
  ["A machine asked me if I ___ to speak to a person.", "wanted", ["wanted", "did want", "want I"]],
  ["Then I waited ___ twenty minutes.", "for", ["for", "during", "since"]],
  ["And when you ___ spoke to someone?", "finally", ["finally", "final", "finish"]],
  ["The man asked me what my order number ___.", "was", ["was", "is it", "did"]],
  ["I asked him when the fridge ___ arrive.", "would", ["would", "will it", "did"]],
  ["He said he didn't know where it ___!", "was", ["was", "is it", "did"]],
  ["He promised to call me back ___ an hour.", "within", ["within", "inside of", "during"]],
  ["I called again and asked ___ to a manager.", "to speak", ["to speak", "speaking", "for speak"]],
  ["Good ___ you.", "for", ["for", "to", "with"]],
  ["She also asked if I'd like a ___!", "discount", ["discount", "count", "discharge"]],
 ],
 ex2=[
  ["She asked me what my name ___.", "was", ["was", "were", "did"]],
  ["I asked him why the order ___ late.", "was", ["was", "did", "were"]],
  ["He said he ___ know when it would arrive.", "didn't", ["didn't", "wasn't", "doesn't of"]],
  ["Could you ___, please? I'll check.", "hold", ["hold", "keep", "wait of"]],
  ["I'll put you ___ to the manager.", "through", ["through", "across", "into"]],
  ["I asked ___ speak to someone in English.", "to", ["to", "for", "that"]],
  ["She asked if I ___ my receipt.", "had", ["had", "did have", "having"]],
  ["They promised ___ me a new one.", "to send", ["to send", "sending", "send"]],
 ],
 falar=[
  ["Did you call the shop about the fridge?", "Você ligou para a loja sobre a geladeira?", "¿Llamaste a la tienda por lo de la nevera?"],
  ["I was on the phone for forty minutes!", "Fiquei quarenta minutos no telefone!", "¡Estuve cuarenta minutos al teléfono!"],
  ["A machine asked me if I wanted to speak to a person.", "Uma máquina me perguntou se eu queria falar com uma pessoa.", "Una máquina me preguntó si quería hablar con una persona."],
  ["The man asked me what my order number was.", "O rapaz me perguntou qual era o número do meu pedido.", "El chico me preguntó cuál era mi número de pedido."],
  ["I asked him when the fridge would arrive.", "Eu perguntei quando a geladeira ia chegar.", "Le pregunté cuándo llegaría la nevera."],
  ["He said he didn't know where it was!", "Ele disse que não sabia onde ela estava!", "¡Dijo que no sabía dónde estaba!"],
  ["He promised to call me back within an hour.", "Prometeu me ligar de volta em uma hora.", "Prometió llamarme en menos de una hora."],
  ["I called again and asked to speak to a manager.", "Liguei de novo e pedi para falar com um gerente.", "Volví a llamar y pedí hablar con un encargado."],
  ["She apologised and told me it would arrive tomorrow.", "Ela pediu desculpas e disse que chegaria amanhã.", "Se disculpó y me dijo que llegaría mañana."],
  ["She also asked if I'd like a discount!", "Também perguntou se eu queria um desconto!", "¡También me preguntó si quería un descuento!"],
 ],
 trans=[
  ["neg", "He called me back.", ["He didn't call me back.", "He did not call me back."]],
  ["perg", "She asked to speak to a manager.", ["Did she ask to speak to a manager?"]],
  ["sujeito", "He promised to call me back.", ["She promised to call me back."], "She"],
  ["corrigir", "He asked me what was my order number.", ["He asked me what my order number was."]],
  ["corrigir", "I asked him when would the fridge arrive.", ["I asked him when the fridge would arrive."]],
  ["corrigir", "He said he didn't know where was it.", ["He said he didn't know where it was."]],
  ["corrigir", "I asked for speak to a manager.", ["I asked to speak to a manager."]],
  ["completar", "(Perguntei quando a geladeira ia chegar) I ___.", ["asked when the fridge would arrive", "asked him when the fridge would arrive"]],
  ["completar", "(Ele disse que não sabia onde estava) He said ___.", ["he didn't know where it was", "that he didn't know where it was"]],
  ["completar", "(Pedi para falar com um gerente) I ___.", ["asked to speak to a manager", "asked to talk to a manager"]],
 ],
))

L.append(dict(
 id=539, tit="Reading and writing: a survey report", pt="Leitura e escrita: relatório de pesquisa", es="Lectura y escritura: informe de una encuesta", en="Reading and writing: a survey report",
 cenas=[dict(pt="O relatório para a direção", es="El informe para la dirección", en="The report for the manager"), dict(pt="A apresentação", es="La presentación", en="The presentation")],
 dlg=[
  ["Manager", "Have you finished the report on the staff survey?", "Você terminou o relatório da pesquisa com os funcionários?", "¿Has terminado el informe de la encuesta al personal?"],
  ["Nora", "Almost. I've written the introduction, which explains what we asked and why.", "Quase. Escrevi a introdução, que explica o que perguntamos e por quê.", "Casi. He escrito la introducción, que explica qué preguntamos y por qué."],
  ["Manager", "Good. How many people answered?", "Ótimo. Quantas pessoas responderam?", "Bien. ¿Cuánta gente contestó?"],
  ["Nora", "Eighty-five out of a hundred. I've divided the results into three sections, with headings.", "Oitenta e cinco de cem. Dividi os resultados em três seções, com títulos.", "Ochenta y cinco de cien. He dividido los resultados en tres secciones, con títulos."],
  ["Manager", "What were the main findings?", "Quais foram as principais conclusões?", "¿Cuáles fueron los resultados principales?"],
  ["Nora", "Most staff said they enjoyed their work, but many complained about the canteen.", "A maioria dos funcionários disse que gostava do trabalho, mas muitos reclamaram da cantina.", "La mayoría del personal dijo que le gustaba su trabajo, pero muchos se quejaron del comedor."],
  ["Manager", "Ha! I'm not surprised. And your recommendations?", "Rá! Não me surpreende. E as suas recomendações?", "¡Ja! No me sorprende. ¿Y tus recomendaciones?"],
  ["Nora", "I'll suggest improving the food and offering more flexible hours. That's the final section.", "Vou sugerir melhorar a comida e oferecer horários mais flexíveis. Essa é a última seção.", "Propondré mejorar la comida y ofrecer horarios más flexibles. Esa es la última sección."],
 ],
 cena2=[
  ["Manager", "Should the report be formal?", "O relatório deve ser formal?", "¿El informe debe ser formal?"],
  ["Nora", "Yes. No contractions, no jokes, and clear headings.", "Sim. Sem contrações, sem piadas e com títulos claros.", "Sí. Sin contracciones, sin bromas y con títulos claros."],
  ["Manager", "And use numbers. People like percentages.", "E use números. As pessoas gostam de porcentagens.", "Y usa números. A la gente le gustan los porcentajes."],
  ["Nora", "Don't worry. There are plenty of them!", "Não se preocupe. Tem um monte!", "No te preocupes. ¡Hay un montón!"],
 ],
 voc=[
  ["report", "relatório", "informe", "a formal document with information"],
  ["staff", "funcionários", "personal", "the people who work for a company"],
  ["introduction", "introdução", "introducción", "the first part"],
  ["out of", "de (num total)", "de (un total de)", "from a total of"],
  ["divide", "dividir", "dividir", "separate into parts"],
  ["section", "seção", "sección", "a part of a document"],
  ["heading", "título (de seção)", "título, encabezado", "a title for a section"],
  ["findings", "conclusões, resultados", "resultados, conclusiones", "what a study discovers"],
  ["complain about", "reclamar de", "quejarse de", "say you're not happy with"],
  ["canteen", "cantina, refeitório", "comedor", "a place where staff eat"],
  ["recommendation", "recomendação", "recomendación", "a suggestion for what to do"],
  ["flexible hours", "horário flexível", "horario flexible", "choosing when you work"],
  ["formal", "formal", "formal", "serious and official"],
  ["contraction", "contração (don't, it's)", "contracción (don't, it's)", "a short form of words"],
  ["percentage", "porcentagem", "porcentaje", "a number out of 100"],
  ["plenty of", "muitos, bastante", "un montón de", "a lot of"],
 ],
 gram=dict(
  pt="<b>Estrutura de um relatório de pesquisa</b><br>• <b>Título</b>: <i>Staff Satisfaction Survey: Results</i><br>• <b>Introdução</b>: objetivo e método: <i>The aim of this report is to… · 85 out of 100 staff were asked whether… / how…</i>" + HR +
     "• <b>Resultados</b> (seções com títulos): <i>Most staff said that… · Over half (52%) stated that… · Only a few respondents mentioned… · A large number complained about…</i><br>• <b>Recomendações</b>: <i>It is recommended that… · I would suggest + -ing · The company should consider…</i>" + HR +
     "<b>Estilo formal</b><br>• Sem contrações: <i>did not, it is</i> · Verbos formais: <i>state, mention, report, indicate</i> · Sem opiniões pessoais demais" + HR +
     "<b>Checklist</b>: título? introdução com objetivo? perguntas relatadas? números e porcentagens? títulos de seção? recomendações? ~120 palavras?",
  es="<b>Estructura de un informe de encuesta</b><br>• <b>Título</b>: <i>Staff Satisfaction Survey: Results</i><br>• <b>Introducción</b>: objetivo y método: <i>The aim of this report is to… · 85 out of 100 staff were asked whether… / how…</i>" + HR +
     "• <b>Resultados</b> (secciones con títulos): <i>Most staff said that… · Over half (52%) stated that… · Only a few respondents mentioned… · A large number complained about…</i><br>• <b>Recomendaciones</b>: <i>It is recommended that… · I would suggest + -ing · The company should consider…</i>" + HR +
     "<b>Estilo formal</b><br>• Sin contracciones: <i>did not, it is</i> · Verbos formales: <i>state, mention, report, indicate</i> · Sin demasiadas opiniones personales" + HR +
     "<b>Lista</b>: ¿título? ¿introducción con objetivo? ¿preguntas relatadas? ¿números y porcentajes? ¿títulos de sección? ¿recomendaciones? ¿~120 palabras?",
  en="<b>Survey report</b>: title · introduction (aim and method: <i>85 out of 100 staff were asked whether…</i>) · findings with headings · recommendations" + HR +
     "<i>Most staff said that… Over half (52%) stated that… Only a few respondents mentioned… It is recommended that… I would suggest + -ing</i>" + HR +
     "Formal: no contractions, verbs like <i>state, mention, report, indicate</i>" + HR +
     "Checklist: aim, reported questions, percentages, headings, recommendations",
 ),
 leitura=dict(
  tit="Report: Students' use of the school library",
  texto="Introduction\nThe aim of this report is to find out how students use the school library and how it could be improved. In March, 120 students from Years 9 to 12 were asked how often they visited the library, what they used it for, and whether they were satisfied with it.\nHow often students visit\nOnly 15% of students said that they visited the library every week. Nearly half (48%) stated that they went there less than once a month. Several students mentioned that the opening hours were a problem, because the library closes at 4 p.m.\nWhat students use it for\nThe majority of students who use the library said they went there to study quietly or to use the computers. Surprisingly, only a small number reported borrowing books. When asked why, many students said that the books were old and that they preferred reading online.\nSatisfaction\nAround 60% of students described the library as \"comfortable\" and \"peaceful\". However, a large number complained that there were not enough computers and that the Wi-Fi was slow.\nRecommendations\nBased on these findings, it is recommended that the library should stay open until 6 p.m. I would also suggest buying more modern books and replacing the old computers. Finally, the school should consider asking students to help choose new books, as this may encourage more of them to read.",
  perguntas=[
   ["How many students were asked?", "120", ["120", "15", "48"]],
   ["What percentage visit the library every week?", "15%", ["15%", "48%", "60%"]],
   ["Why is the opening time a problem?", "The library closes at 4 p.m.", ["The library closes at 4 p.m.", "It opens too early.", "It's closed on Mondays."]],
   ["Why don't many students borrow books?", "The books are old and they prefer reading online.", ["The books are old and they prefer reading online.", "Borrowing is too expensive.", "They don't like reading."]],
   ["What is one recommendation?", "staying open until 6 p.m.", ["staying open until 6 p.m.", "closing the library", "removing the computers"]],
  ],
  glossario=[["aim", "objetivo", "objetivo", "purpose"], ["satisfied", "satisfeito", "satisfecho", "happy with something"], ["state", "declarar, afirmar", "declarar, afirmar", "say formally"], ["the majority", "a maioria", "la mayoría", "most people"], ["based on", "com base em", "basándose en", "using as a starting point"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um relatório formal (cerca de 120 palavras) sobre uma pesquisa real ou imaginária na sua escola, trabalho, prédio ou bairro. Use título, introdução (objetivo e perguntas), resultados com porcentagens e recomendações. Sem contrações!",
   es="Escribe un informe formal (unas 120 palabras) sobre una encuesta real o imaginaria en tu colegio, trabajo, edificio o barrio. Usa título, introducción (objetivo y preguntas), resultados con porcentajes y recomendaciones. ¡Sin contracciones!",
   en="Write a formal report (about 120 words) on a real or imaginary survey at your school, workplace, building or neighbourhood. Use a title, an introduction (aim and questions), results with percentages, and recommendations. No contractions!"),
  min=110, usar=["The aim of this report", "were asked", "stated that", "it is recommended"],
  modelo="Report: Residents' opinions about the park\nIntroduction\nThe aim of this report is to find out what residents think about Central Park. Fifty people were asked how often they used the park, what they liked about it, and whether anything needed to change.\nFindings\nAround 70% of residents stated that they visited the park every week. Most people said that they liked the trees and the children's playground. However, nearly half complained that the park was dirty at weekends. Several older residents mentioned that there were not enough benches.\nRecommendations\nBased on these findings, it is recommended that more rubbish bins should be installed. I would also suggest adding new benches near the lake. Finally, the council should consider organising a monthly cleaning day with local volunteers.",
  dicas=dict(pt="Report: … · Introduction: The aim of this report is to… · … people were asked how often / what / whether… · Findings: Around 70% stated that… · Most people said that… · However, nearly half complained that… · Recommendations: it is recommended that… · I would also suggest…", es="Report: … · Introduction: The aim of this report is to… · … people were asked how often / what / whether… · Findings: Around 70% stated that… · Most people said that… · However, nearly half complained that… · Recommendations: it is recommended that… · I would also suggest…", en="Report: … · Introduction: The aim of this report is to… · … people were asked how often / what / whether… · Findings: Around 70% stated that… · Most people said that… · However, nearly half complained that… · Recommendations: it is recommended that… · I would also suggest…"),
 ),
 ex=[
  ["Have you finished the ___ on the staff survey?", "report", ["report", "record", "result"]],
  ["I've written the ___.", "introduction", ["introduction", "introduce", "introducing"]],
  ["… which explains what we ___ and why.", "asked", ["asked", "ask", "asking"]],
  ["Eighty-five ___ of a hundred.", "out", ["out", "from", "in"]],
  ["I've divided the results into three ___.", "sections", ["sections", "selections", "seconds"]],
  ["… with ___.", "headings", ["headings", "heads", "headlines"]],
  ["What were the main ___?", "findings", ["findings", "finds of", "founds"]],
  ["Many complained ___ the canteen.", "about", ["about", "of", "with"]],
  ["And your ___?", "recommendations", ["recommendations", "recommend", "commendations"]],
  ["I'll suggest ___ the food.", "improving", ["improving", "to improve", "improve"]],
  ["No ___, no jokes.", "contractions", ["contractions", "contracts", "constructions"]],
  ["There are ___ of them!", "plenty", ["plenty", "plenty of", "many of"]],
 ],
 ex2=[
  ["The ___ of this report is to describe the results.", "aim", ["aim", "aims of", "objective of"]],
  ["Students were asked ___ they were satisfied.", "whether", ["whether", "that", "what"]],
  ["Over half of the staff ___ that they were happy.", "stated", ["stated", "told", "asked"]],
  ["A large number ___ students complained about the Wi-Fi.", "of", ["of", "from", "for"]],
  ["It is recommended ___ the library opens later.", "that", ["that", "to", "for"]],
  ["I would suggest ___ more computers.", "buying", ["buying", "to buy", "buy"]],
  ["The ___ of people said yes.", "majority", ["majority", "major", "mayor"]],
  ["___ on these findings, we recommend changes.", "Based", ["Based", "Basing of", "Base"]],
 ],
 falar=[
  ["Have you finished the report on the staff survey?", "Você terminou o relatório da pesquisa com os funcionários?", "¿Has terminado el informe de la encuesta al personal?"],
  ["I've written the introduction, which explains what we asked and why.", "Escrevi a introdução, que explica o que perguntamos e por quê.", "He escrito la introducción, que explica qué preguntamos y por qué."],
  ["Eighty-five out of a hundred.", "Oitenta e cinco de cem.", "Ochenta y cinco de cien."],
  ["I've divided the results into three sections, with headings.", "Dividi os resultados em três seções, com títulos.", "He dividido los resultados en tres secciones, con títulos."],
  ["What were the main findings?", "Quais foram as principais conclusões?", "¿Cuáles fueron los resultados principales?"],
  ["Most staff said they enjoyed their work, but many complained about the canteen.", "A maioria dos funcionários disse que gostava do trabalho, mas muitos reclamaram da cantina.", "La mayoría del personal dijo que le gustaba su trabajo, pero muchos se quejaron del comedor."],
  ["I'll suggest improving the food and offering more flexible hours.", "Vou sugerir melhorar a comida e oferecer horários mais flexíveis.", "Propondré mejorar la comida y ofrecer horarios más flexibles."],
  ["Should the report be formal?", "O relatório deve ser formal?", "¿El informe debe ser formal?"],
  ["No contractions, no jokes, and clear headings.", "Sem contrações, sem piadas e com títulos claros.", "Sin contracciones, sin bromas y con títulos claros."],
  ["And use numbers. People like percentages.", "E use números. As pessoas gostam de porcentagens.", "Y usa números. A la gente le gustan los porcentajes."],
 ],
 trans=[
  ["neg", "Most staff said they enjoyed their work.", ["Most staff said they didn't enjoy their work.", "Most staff said they did not enjoy their work."]],
  ["perg", "Many people complained about the canteen.", ["Did many people complain about the canteen?"]],
  ["sujeito", "Most students said the library was quiet.", ["Most teachers said the library was quiet."], "Most teachers"],
  ["corrigir", "Students were asked how often did they visit the library.", ["Students were asked how often they visited the library."]],
  ["corrigir", "It's recommended that the library opens later. (formal)", ["It is recommended that the library opens later.", "It is recommended that the library should open later."]],
  ["corrigir", "I would suggest to buy new books.", ["I would suggest buying new books."]],
  ["corrigir", "Over half of the students told that they were satisfied.", ["Over half of the students said that they were satisfied.", "Over half of the students stated that they were satisfied."]],
  ["completar", "(O objetivo deste relatório é…) ___ to describe the results.", ["The aim of this report is"]],
  ["completar", "(Perguntamos aos alunos se estavam satisfeitos) Students ___.", ["were asked whether they were satisfied", "were asked if they were satisfied"]],
  ["completar", "(Recomenda-se que…) ___ that the library opens later.", ["It is recommended"]],
 ],
))

L.append(dict(
 id=540, tit="Unit 54 review", pt="Revisão da Unidade 54", es="Repaso de la Unidad 54", en="Unit 54 review",
 cenas=[dict(pt="O primeiro encontro", es="La primera cita", en="The first date"), dict(pt="As perguntas da mãe", es="Las preguntas de mamá", en="Mum's questions")],
 dlg=[
  ["Kim", "So, how was your first date with Daniel?", "E aí, como foi o seu primeiro encontro com o Daniel?", "¿Y qué tal tu primera cita con Daniel?"],
  ["Lou", "Strange. He asked me so many questions, it felt like a job interview!", "Estranho. Ele me fez tanta pergunta que parecia uma entrevista de emprego!", "Rara. Me hizo tantas preguntas que parecía una entrevista de trabajo."],
  ["Kim", "Like what?", "Tipo o quê?", "¿Como qué?"],
  ["Lou", "He asked me where I had studied, what my salary was and whether I wanted children.", "Ele me perguntou onde eu tinha estudado, qual era o meu salário e se eu queria ter filhos.", "Me preguntó dónde había estudiado, cuánto ganaba y si quería tener hijos."],
  ["Kim", "On a first date? Did he ask if you could cook, too?", "No primeiro encontro? Ele perguntou se você sabia cozinhar também?", "¿En la primera cita? ¿También te preguntó si sabías cocinar?"],
  ["Lou", "Actually, yes! And he wanted to know how many people I had dated before.", "Na verdade, sim! E quis saber com quantas pessoas eu já tinha namorado.", "¡Pues sí! Y quiso saber con cuántas personas había salido antes."],
  ["Kim", "What did you tell him?", "E o que você disse?", "¿Y qué le dijiste?"],
  ["Lou", "I asked him if he was writing a report! He laughed and asked me to forgive him. He said he was nervous.", "Perguntei se ele estava escrevendo um relatório! Ele riu e me pediu desculpas. Disse que estava nervoso.", "¡Le pregunté si estaba escribiendo un informe! Se rió y me pidió que le perdonara. Dijo que estaba nervioso."],
 ],
 cena2=[
  ["Lou", "Then Mum called and asked me how the date had gone.", "Aí a minha mãe ligou e perguntou como tinha sido o encontro.", "Luego llamó mamá y me preguntó qué tal había ido la cita."],
  ["Kim", "Of course she did!", "Claro que ligou!", "¡Cómo no!"],
  ["Lou", "She wanted to know what he did, where his family was from and when she could meet him.", "Ela queria saber o que ele fazia, de onde era a família dele e quando ela podia conhecê-lo.", "Quería saber a qué se dedicaba, de dónde era su familia y cuándo podía conocerle."],
  ["Kim", "Ha! Maybe Daniel and your mum should go on a date!", "Rá! Talvez o Daniel e a sua mãe devessem sair juntos!", "¡Ja! ¡Quizá Daniel y tu madre deberían tener una cita!"],
 ],
 voc=[
  ["first date", "primeiro encontro", "primera cita", "the first romantic meeting"],
  ["it felt like", "parecia", "parecía", "it seemed like"],
  ["job interview", "entrevista de emprego", "entrevista de trabajo", "a meeting to get a job"],
  ["salary", "salário", "sueldo", "money you earn"],
  ["want children", "querer filhos", "querer hijos", "wish to become a parent"],
  ["cook", "cozinhar", "cocinar", "make food"],
  ["actually", "na verdade", "pues, en realidad", "in fact"],
  ["date (someone)", "namorar, sair com", "salir con", "have a romantic relationship with"],
  ["forgive", "perdoar", "perdonar", "stop being angry with"],
  ["nervous", "nervoso", "nervioso", "worried"],
  ["How did it go?", "Como foi?", "¿Qué tal fue?", "asking about the result"],
  ["Of course she did!", "Claro que sim!", "¡Cómo no!", "that was expected"],
  ["What does he do?", "O que ele faz (profissão)?", "¿A qué se dedica?", "what is his job?"],
  ["be from", "ser de", "ser de", "come from a place"],
  ["meet (someone)", "conhecer (alguém)", "conocer (a alguien)", "see someone for the first time"],
  ["go on a date", "sair num encontro", "tener una cita", "go out romantically"],
 ],
 gram=dict(
  pt="<b>Revisão da Unidade 54: perguntas indiretas</b><br>• <b>Sim/não</b>: <i>He asked <b>whether I wanted</b> children. · Did he ask <b>if you could</b> cook?</i><br>• <b>Wh-</b>: <i>He asked me <b>where I had studied</b> and <b>what my salary was</b>.</i><br>• Ordem de afirmação, sem do/did, sem ponto de interrogação." + HR +
     "• <b>Mudanças de tempo</b>: <i>\"How did it go?\"</i> → <i>She asked how the date <b>had gone</b>.</i><br>• <b>wanted to know / wondered / didn't know</b>: <i>She <b>wanted to know when</b> she <b>could</b> meet him.</i>" + HR +
     "• <b>ask × ask to × ask for × ask + pessoa + to</b>:<br><i>He asked me if… · I asked to speak to… · He asked for the bill · He asked me to forgive him</i><br>• <b>Pesquisas</b>: <i>We asked 100 people whether… · Most of them said… · 60% stated that…</i>" + HR +
     "<b>Erros que você não comete mais</b>: ✘ <i>asked where did I study</i> · ✘ <i>asked what was my salary</i> · ✘ <i>asked if could I</i> · ✘ <i>asked the bill</i> · ✘ <i>I wonder where is she?</i>",
  es="<b>Repaso de la Unidad 54: preguntas indirectas</b><br>• <b>Sí/no</b>: <i>He asked <b>whether I wanted</b> children. · Did he ask <b>if you could</b> cook?</i><br>• <b>Wh-</b>: <i>He asked me <b>where I had studied</b> and <b>what my salary was</b>.</i><br>• Orden de afirmación, sin do/did, sin signo de interrogación." + HR +
     "• <b>Cambios de tiempo</b>: <i>\"How did it go?\"</i> → <i>She asked how the date <b>had gone</b>.</i><br>• <b>wanted to know / wondered / didn't know</b>: <i>She <b>wanted to know when</b> she <b>could</b> meet him.</i>" + HR +
     "• <b>ask × ask to × ask for × ask + persona + to</b>:<br><i>He asked me if… · I asked to speak to… · He asked for the bill · He asked me to forgive him</i><br>• <b>Encuestas</b>: <i>We asked 100 people whether… · Most of them said… · 60% stated that…</i>" + HR +
     "<b>Errores que ya no cometes</b>: ✘ <i>asked where did I study</i> · ✘ <i>asked what was my salary</i> · ✘ <i>asked if could I</i> · ✘ <i>asked the bill</i> · ✘ <i>I wonder where is she?</i>",
  en="<b>Unit 54 review</b>: <i>asked whether I wanted… asked if you could… asked where I had studied / what my salary was</i> — statement order, no do/did" + HR +
     "<i>She asked how the date had gone. She wanted to know when she could meet him.</i>" + HR +
     "<i>asked me if · asked to speak · asked for the bill · asked me to forgive him · Most of them said · 60% stated that</i>" + HR +
     "✘ <i>where did I study</i> · ✘ <i>what was my salary</i> · ✘ <i>asked the bill</i>",
 ),
 leitura=dict(
  tit="Thirty-six questions to fall in love",
  texto="In 1997, psychologist Arthur Aron wanted to know whether two strangers could become close friends — or even fall in love — in just 45 minutes. He put pairs of students in a room and asked them to take turns answering 36 questions.\nThe questions started simply. The students asked each other who they would invite to dinner if they could choose anyone in the world, and whether they would like to be famous. Gradually the questions became more personal. Later, partners asked each other what their most treasured memory was, and when they had last cried in front of another person.\nAt the end, Aron asked the students to look into each other's eyes for four minutes without speaking. Then he asked them how close they felt to their partner. Many said they felt closer than to some of their oldest friends. Six months later, one of the couples got married.\nIn 2015, writer Mandy Len Catron decided to try the experiment with a man she knew only a little. She later wrote in the New York Times that she had been very nervous. When her partner asked her what she was most grateful for, she didn't know what to say. But by the end of the evening, they were in love — and they're still together.\nAron says the secret isn't magic. \"When people answer personal questions honestly and listen carefully, they start to trust each other,\" he explains. \"Trust is the beginning of every close relationship.\"",
  perguntas=[
   ["What did Arthur Aron want to know?", "whether two strangers could become close in 45 minutes", ["whether two strangers could become close in 45 minutes", "how many friends students had", "why people fall in love"]],
   ["How did the questions change?", "They became more personal.", ["They became more personal.", "They became easier.", "They became shorter."]],
   ["What did Aron ask the students to do at the end?", "look into each other's eyes for four minutes", ["look into each other's eyes for four minutes", "write a letter", "go to dinner"]],
   ["What happened to one of the couples?", "They got married.", ["They got married.", "They never spoke again.", "They wrote a book."]],
   ["According to Aron, what is the beginning of every close relationship?", "trust", ["trust", "magic", "money"]],
  ],
  glossario=[["stranger", "desconhecido", "desconocido", "a person you don't know"], ["take turns", "revezar-se", "turnarse", "do something one after the other"], ["gradually", "gradualmente", "poco a poco", "slowly, step by step"], ["treasured", "precioso, querido", "preciado", "very valuable to you"], ["grateful", "grato", "agradecido", "thankful"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Conte uma conversa em que alguém te fez muitas perguntas (um parente curioso, um colega novo, alguém num encontro) em cerca de 110 palavras. Use perguntas de sim/não e wh-, wanted to know, asked me to e as suas respostas, com a ordem e os tempos corretos.",
   es="Cuenta una conversación en la que alguien te hizo muchas preguntas (un familiar curioso, un compañero nuevo, alguien en una cita) en unas 110 palabras. Usa preguntas de sí/no y wh-, wanted to know, asked me to y tus respuestas, con el orden y los tiempos correctos.",
   en="Write about a conversation where someone asked you lots of questions (a curious relative, a new colleague, someone on a date) in about 110 words. Use yes/no and wh- questions, wanted to know, asked me to and your answers, with correct word order and tenses."),
  min=100, usar=["asked me whether", "asked me what", "wanted to know", "asked me to"],
  modelo="At my cousin's wedding last month, I sat next to my great-aunt Lúcia, who I hadn't seen for ten years. She asked me whether I was still studying, and I told her I was in my last year of engineering. Then she asked me what I was going to do after university. She wanted to know where I was living and if I had a girlfriend. When I said no, she asked me why not! She also asked how much my rent was and whether I could cook. Finally, she asked me to visit her more often. I promised I would. She's curious, but very sweet.",
  dicas=dict(pt="At… I sat next to…, who I hadn't seen for… · She asked me whether I was still… · I told her I was… · Then she asked me what I was going to… · She wanted to know where… and if… · She asked me why not! · Finally, she asked me to…", es="At… I sat next to…, who I hadn't seen for… · She asked me whether I was still… · I told her I was… · Then she asked me what I was going to… · She wanted to know where… and if… · She asked me why not! · Finally, she asked me to…", en="At… I sat next to…, who I hadn't seen for… · She asked me whether I was still… · I told her I was… · Then she asked me what I was going to… · She wanted to know where… and if… · She asked me why not! · Finally, she asked me to…"),
 ),
 ex=[
  ["So, how was your first ___ with Daniel?", "date", ["date", "data", "day"]],
  ["It felt ___ a job interview!", "like", ["like", "as", "how"]],
  ["He asked me where I ___ studied.", "had", ["had", "did", "was"]],
  ["… what my salary ___.", "was", ["was", "is it", "did"]],
  ["… and whether I ___ children.", "wanted", ["wanted", "did want", "want I"]],
  ["Did he ask if you ___ cook, too?", "could", ["could", "can you", "did"]],
  ["He wanted to know how many people I ___ dated before.", "had", ["had", "did", "was"]],
  ["What did you ___ him?", "tell", ["tell", "say", "speak"]],
  ["I asked him if he ___ writing a report!", "was", ["was", "did", "were"]],
  ["He asked me ___ him.", "to forgive", ["to forgive", "forgive", "forgiving"]],
  ["Mum asked me how the date had ___.", "gone", ["gone", "went", "go"]],
  ["She wanted to know when she ___ meet him.", "could", ["could", "can she", "did"]],
 ],
 ex2=[
  ["\"Are you OK?\" → She asked if I ___ OK.", "was", ["was", "am I", "did"]],
  ["\"Where did you buy it?\" → He asked where I ___ bought it.", "had", ["had", "did", "was"]],
  ["\"Can I have the menu?\" → She asked ___ the menu.", "for", ["for", "to", "if"]],
  ["\"Please call me.\" → He asked me ___ him.", "to call", ["to call", "call", "calling"]],
  ["I wonder what time it ___.", "is", ["is", "does", "be"]],
  ["Most of the people we asked ___ that they were happy.", "said", ["said", "told", "asked"]],
  ["She wanted to know ___ I was coming to the party.", "whether", ["whether", "that", "what"]],
  ["\"What happened?\" → He asked what ___.", "had happened", ["had happened", "did happen", "happened did"]],
 ],
 falar=[
  ["How was your first date with Daniel?", "Como foi o seu primeiro encontro com o Daniel?", "¿Qué tal tu primera cita con Daniel?"],
  ["He asked me so many questions, it felt like a job interview!", "Ele me fez tanta pergunta que parecia uma entrevista de emprego!", "Me hizo tantas preguntas que parecía una entrevista de trabajo."],
  ["He asked me where I had studied and what my salary was.", "Ele me perguntou onde eu tinha estudado e qual era o meu salário.", "Me preguntó dónde había estudiado y cuánto ganaba."],
  ["He asked whether I wanted children.", "Ele perguntou se eu queria ter filhos.", "Me preguntó si quería tener hijos."],
  ["Did he ask if you could cook, too?", "Ele perguntou se você sabia cozinhar também?", "¿También te preguntó si sabías cocinar?"],
  ["He wanted to know how many people I had dated before.", "Ele quis saber com quantas pessoas eu já tinha namorado.", "Quiso saber con cuántas personas había salido antes."],
  ["I asked him if he was writing a report!", "Perguntei se ele estava escrevendo um relatório!", "¡Le pregunté si estaba escribiendo un informe!"],
  ["He laughed and asked me to forgive him.", "Ele riu e me pediu desculpas.", "Se rió y me pidió que le perdonara."],
  ["Mum called and asked me how the date had gone.", "A minha mãe ligou e perguntou como tinha sido o encontro.", "Llamó mamá y me preguntó qué tal había ido la cita."],
  ["She wanted to know when she could meet him.", "Ela queria saber quando podia conhecê-lo.", "Quería saber cuándo podía conocerle."],
 ],
 trans=[
  ["neg", "He asked me what my salary was.", ["He didn't ask me what my salary was.", "He did not ask me what my salary was."]],
  ["perg", "He asked if you could cook.", ["Did he ask if you could cook?"]],
  ["sujeito", "He asked me to forgive him.", ["She asked me to forgive her."], "She"],
  ["corrigir", "He asked me where did I study.", ["He asked me where I had studied.", "He asked me where I studied."]],
  ["corrigir", "He asked what was my salary.", ["He asked what my salary was."]],
  ["corrigir", "She asked if could she meet him.", ["She asked if she could meet him."]],
  ["corrigir", "He asked me forgive him.", ["He asked me to forgive him."]],
  ["completar", "(Ele perguntou onde eu tinha estudado) He ___.", ["asked me where I had studied", "asked where I had studied", "asked me where I'd studied"]],
  ["completar", "(Ela quis saber quando podia conhecê-lo) She wanted to know ___.", ["when she could meet him"]],
  ["completar", "(Ele me pediu para perdoá-lo) He ___.", ["asked me to forgive him"]],
 ],
))

ES = {
 "O policial me perguntou o que eu tinha visto": "El agente me preguntó qué había visto",
 "Ele perguntou se a van tinha parado": "Preguntó si la furgoneta había parado",
 "Eu disse a ele que a van era branca": "Le dije que la furgoneta era blanca",
 "A maioria disse que vinha de ônibus": "La mayoría dijo que venía en autobús",
 "Perguntamos se eles iriam de bicicleta": "Preguntamos si irían en bici",
 "Quase todos disseram que sim": "Casi todos dijeron que sí",
 "Perguntei quando a geladeira ia chegar": "Pregunté cuándo llegaría la nevera",
 "Ele disse que não sabia onde estava": "Dijo que no sabía dónde estaba",
 "Pedi para falar com um gerente": "Pedí hablar con un encargado",
 "O objetivo deste relatório é…": "El objetivo de este informe es…",
 "Perguntamos aos alunos se estavam satisfeitos": "Preguntamos a los alumnos si estaban satisfechos",
 "Recomenda-se que…": "Se recomienda que…",
 "Ele perguntou onde eu tinha estudado": "Me preguntó dónde había estudiado",
 "Ela quis saber quando podia conhecê-lo": "Quiso saber cuándo podía conocerle",
 "Ele me pediu para perdoá-lo": "Me pidió que le perdonara",
}

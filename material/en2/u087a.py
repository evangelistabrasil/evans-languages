# Evans Languages — inglês v2 · B2 · Unidade 87 "Comunicação no trabalho" · lições 861–865
L = []
HR = '<hr class="gram-sep">'

L.append(dict(
 id=861, tit="She said the deadline had been moved to the following week", pt="Discurso indireto: mudança dos tempos verbais, de pronomes e de expressões de tempo e lugar (the next day, the following week, there)", es="Estilo indirecto: cambio de tiempos verbales, pronombres y expresiones de tiempo y lugar (the next day, the following week, there)", en="Reported speech: tense backshift and changes to pronouns and time and place expressions (the next day, the following week, there)",
 cenas=[dict(pt="Você perdeu a reunião", es="Te perdiste la reunión", en="You missed the meeting"), dict(pt="A mensagem do cliente", es="El mensaje del cliente", en="The client's message")],
 dlg=[
  ["Dan", "I missed the team meeting this morning. What did Helen say?", "Eu perdi a reunião de equipe hoje de manhã. O que a Helen disse?", "Me perdí la reunión de equipo esta mañana. ¿Qué dijo Helen?"],
  ["Amy", "She said the deadline had been moved to the following week.", "Ela disse que o prazo tinha sido adiado para a semana seguinte.", "Dijo que habían pasado la fecha límite a la semana siguiente."],
  ["Dan", "Great news! Did she mention the budget?", "Ótima notícia! Ela mencionou o orçamento?", "¡Muy buena noticia! ¿Mencionó el presupuesto?"],
  ["Amy", "Yes. She told us that the client was going to increase it by ten per cent.", "Sim. Ela nos disse que o cliente ia aumentar em dez por cento.", "Sí. Nos dijo que el cliente iba a aumentarlo un diez por ciento."],
  ["Dan", "And what about the new designer?", "E o novo designer?", "¿Y el nuevo diseñador?"],
  ["Amy", "She said he would be starting the next day, so he's arriving tomorrow.", "Ela disse que ele começaria no dia seguinte, então ele chega amanhã.", "Dijo que empezaría al día siguiente, así que llega mañana."],
  ["Dan", "Did she say anything about me?", "Ela disse alguma coisa sobre mim?", "¿Dijo algo de mí?"],
  ["Amy", "Only that you'd done an excellent job on the presentation and that she wanted to see you later.", "Só que você tinha feito um trabalho excelente na apresentação e que queria falar com você mais tarde.", "Solo que habías hecho un trabajo excelente con la presentación y que quería verte luego."],
 ],
 cena2=[
  ["Amy", "The client called while you were out.", "O cliente ligou enquanto você estava fora.", "El cliente llamó mientras estabas fuera."],
  ["Dan", "What did he say?", "O que ele disse?", "¿Qué dijo?"],
  ["Amy", "He said he couldn't come here on Thursday, but he could meet us at his office that afternoon.", "Ele disse que não podia vir aqui na quinta, mas podia se encontrar com a gente no escritório dele naquela tarde.", "Dijo que no podía venir aquí el jueves, pero que podía vernos en su oficina esa tarde."],
  ["Dan", "Did he say why?", "Ele disse por quê?", "¿Dijo por qué?"],
 ],
 voc=[
  ["team meeting", "reunião de equipe", "reunión de equipo", "a meeting with your colleagues"],
  ["deadline", "prazo", "fecha límite", "the time by which work must be finished"],
  ["the following week", "a semana seguinte", "la semana siguiente", "the week after"],
  ["mention", "mencionar", "mencionar", "talk about briefly"],
  ["budget", "orçamento", "presupuesto", "the money available for something"],
  ["increase", "aumentar", "aumentar", "make bigger"],
  ["per cent", "por cento", "por ciento", "out of a hundred"],
  ["designer", "designer", "diseñador", "a person who designs things"],
  ["the next day", "o dia seguinte", "al día siguiente", "the day after"],
  ["do an excellent job", "fazer um trabalho excelente", "hacer un trabajo excelente", "work very well"],
  ["later", "mais tarde", "luego, más tarde", "at a time after now"],
  ["be out", "estar fora", "estar fuera", "not be in the office"],
  ["that afternoon", "naquela tarde", "esa tarde", "the afternoon of the day mentioned"],
  ["reported speech", "discurso indireto", "estilo indirecto", "telling what someone said without quoting"],
  ["previous", "anterior", "anterior", "before"],
  ["update", "atualização", "actualización", "the latest information"],
 ],
 gram=dict(
  pt="<b>Mudança de tempos (backshift)</b><br>• presente → passado: <i>\"I want…\" → she said she <b>wanted</b>…</i><br>• presente contínuo → passado contínuo: <i>\"He's starting\" → he <b>was starting</b></i><br>• passado / present perfect → past perfect: <i>\"You've done…\" → I<b>'d done</b> · \"It was moved\" → it <b>had been moved</b></i><br>• <i>will → would · can → could · is going to → was going to</i>" + HR +
     "<b>Expressões de tempo e lugar</b><br>• <i>today → that day · tomorrow → the next day / the following day · next week → the following week · yesterday → the day before / the previous day · here → there · this → that · now → then</i>" + HR +
     "<b>say × tell</b><br>• <i>She <b>said</b> (that)… · She <b>said to</b> us…</i><br>• <i>She <b>told us</b> (that)…</i> (✘ <i>told that</i> sem objeto)" + HR +
     "<b>Quando não mudar</b><br>• Se ainda é verdade ou foi dito agora: <i>He said he's arriving tomorrow.</i> (amanhã ainda é amanhã)",
  es="<b>Cambio de tiempos (backshift)</b><br>• presente → pasado: <i>\"I want…\" → she said she <b>wanted</b>…</i><br>• presente continuo → pasado continuo: <i>\"He's starting\" → he <b>was starting</b></i><br>• pasado / present perfect → past perfect: <i>\"You've done…\" → I<b>'d done</b> · \"It was moved\" → it <b>had been moved</b></i><br>• <i>will → would · can → could · is going to → was going to</i>" + HR +
     "<b>Expresiones de tiempo y lugar</b><br>• <i>today → that day · tomorrow → the next day / the following day · next week → the following week · yesterday → the day before / the previous day · here → there · this → that · now → then</i>" + HR +
     "<b>say × tell</b><br>• <i>She <b>said</b> (that)… · She <b>said to</b> us…</i><br>• <i>She <b>told us</b> (that)…</i> (✘ <i>told that</i> sin objeto)" + HR +
     "<b>Cuándo no cambiar</b><br>• Si sigue siendo verdad o se dijo hace poco: <i>He said he's arriving tomorrow.</i> (mañana sigue siendo mañana)",
  en="Backshift: present → past · present perfect/past → past perfect · will → would · can → could" + HR +
     "<i>tomorrow → the next day · next week → the following week · here → there</i>" + HR +
     "<i>say (to sb) · tell sb</i>" + HR +
     "No backshift if still true",
 ),
 leitura=dict(
  tit="Lost in translation: famous business communication mistakes",
  texto="When companies expand into new countries, they often discover that communication is far more complicated than translating words. Business history is full of slogans, product names and messages that were understood very differently from what their creators intended.\nOne of the most frequently told stories involves the car manufacturer Chevrolet, which was said to have struggled to sell its Nova model in Latin America because \"no va\" means \"it doesn't go\" in Spanish. In fact, researchers who looked into the story later reported that the car had sold reasonably well, and that Spanish speakers didn't really connect the name with the phrase. It is a good reminder that some \"famous\" mistakes are more myth than fact.\nOther examples are better documented. In 2009, the bank HSBC spent around ten million dollars on a rebranding campaign after its slogan \"Assume nothing\" had been translated in several countries as \"Do nothing\". When Kentucky Fried Chicken opened in China in the 1980s, its slogan \"finger-lickin' good\" was reportedly translated as something closer to \"eat your fingers off\".\nMisunderstandings don't only happen between languages. In international teams, people from different cultures may interpret the same sentence in different ways. When a British manager says, \"That's an interesting idea,\" colleagues from other countries may think the manager likes it, when in fact the phrase can be a polite way of saying \"I disagree.\" Similarly, a Dutch or German colleague's directness may sound rude to someone from a culture where criticism is usually expressed more indirectly.\nThe lesson for global businesses is clear. Successful communication requires more than a dictionary: it needs local knowledge, cultural awareness and, ideally, someone who can tell you what people really understood — not just what you said.",
  perguntas=[
   ["What was said about the Chevrolet Nova in Latin America?", "Its name meant \"it doesn't go\" in Spanish.", ["Its name meant \"it doesn't go\" in Spanish.", "It was too expensive.", "It was only sold in red."]],
   ["What did researchers find about the Nova story?", "The car had sold reasonably well; the story is partly a myth.", ["The car had sold reasonably well; the story is partly a myth.", "The car was never sold there.", "Chevrolet changed the name to \"Va\"."]],
   ["How was HSBC's slogan \"Assume nothing\" translated in some countries?", "as \"Do nothing\"", ["as \"Do nothing\"", "as \"Believe everything\"", "as \"Pay nothing\""]],
   ["What can \"That's an interesting idea\" mean when a British manager says it?", "a polite way of saying \"I disagree\"", ["a polite way of saying \"I disagree\"", "\"I love your idea\"", "\"Please repeat that\""]],
   ["What does successful global communication need, according to the writer?", "local knowledge and cultural awareness", ["local knowledge and cultural awareness", "only a good dictionary", "shorter slogans"]],
  ],
  glossario=[["expand", "expandir-se", "expandirse", "grow bigger"], ["slogan", "slogan", "eslogan", "a short memorable phrase used in advertising"], ["rebranding", "reformulação de marca", "cambio de imagen de marca", "changing a company's image"], ["directness", "franqueza", "franqueza", "saying things clearly and directly"], ["awareness", "consciência", "conciencia, sensibilidad", "knowledge and understanding"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Um colega perdeu uma reunião. Escreva uma mensagem (cerca de 130 palavras) contando o que foi dito, usando discurso indireto com mudança de tempos e de expressões de tempo (said that, told us that, the following week, the next day). Inclua pelo menos seis frases em discurso indireto.",
   es="Un compañero se perdió una reunión. Escríbele un mensaje (unas 130 palabras) contándole lo que se dijo, usando estilo indirecto con cambio de tiempos y de expresiones temporales (said that, told us that, the following week, the next day). Incluye al menos seis frases en estilo indirecto.",
   en="A colleague missed a meeting. Write a message (about 130 words) telling them what was said, using reported speech with tense changes and time expression changes (said that, told us that, the following week, the next day). Include at least six sentences in reported speech."),
  min=120, usar=["said that", "told us that", "the following week", "the next day", "had", "would"],
  modelo="Hi Pablo,\nYou missed an interesting meeting this morning! Mr Silva said that the company had won the contract with the Portuguese hospital. He told us that the project would start the following week and that we were going to work in two teams.\nHe also said that he had chosen Laura as project manager, because she had led a similar project the year before. Laura told us that she would send everyone a detailed plan the next day.\nAs for the budget, Mr Silva said it was bigger than we had expected, but he reminded us that the deadline couldn't be changed. Finally, he said that he was very proud of the team and that there would be a celebration dinner at the end of the month.\nSee you tomorrow,\nCarla",
  dicas=dict(pt="Hi…, · You missed an interesting meeting! · … said that the company had… · He told us that the project would… the following week and that we were going to… · He also said that he had…, because she had… the year before · … told us that she would… the next day · As for the budget, … said it was… than we had expected · Finally, he said that…", es="Hi…, · You missed an interesting meeting! · … said that the company had… · He told us that the project would… the following week and that we were going to… · He also said that he had…, because she had… the year before · … told us that she would… the next day · As for the budget, … said it was… than we had expected · Finally, he said that…", en="Hi…, · You missed an interesting meeting! · … said that the company had… · He told us that the project would… the following week and that we were going to… · He also said that he had…, because she had… the year before · … told us that she would… the next day · As for the budget, … said it was… than we had expected · Finally, he said that…"),
 ),
 ex=[
  ["I missed the team ___ this morning.", "meeting", ["meeting", "meet", "met"]],
  ["She said the deadline ___ been moved.", "had", ["had", "has", "have"]],
  ["The deadline had been moved to the ___ week.", "following", ["following", "next of", "after"]],
  ["Did she ___ the budget?", "mention", ["mention", "mentioned of", "tell"]],
  ["She ___ us that the client was going to increase it.", "told", ["told", "said", "spoke"]],
  ["The client ___ going to increase it.", "was", ["was", "is", "will be"]],
  ["She said he ___ be starting the next day.", "would", ["would", "will", "is going"]],
  ["He would be starting the ___ day.", "next", ["next", "tomorrow", "after"]],
  ["She said you'd ___ an excellent job on the presentation.", "done", ["done", "did", "do"]],
  ["The client called while you were ___.", "out", ["out", "off", "away of"]],
  ["He said he ___ come here on Thursday.", "couldn't", ["couldn't", "can't", "won't"]],
  ["He could meet us at his office ___ afternoon.", "that", ["that", "this", "these"]],
 ],
 ex2=[
  ["\"I'm on holiday.\" → Our manager said she ___ on holiday.", "was", ["was", "is", "has been"]],
  ["\"We'll email the contract.\" → They said they ___ email the contract.", "would", ["would", "will", "can"]],
  ["\"I've finished.\" → He said he ___ finished.", "had", ["had", "has", "was"]],
  ["\"I saw her yesterday.\" → He said he had seen her the ___ day.", "previous", ["previous", "last", "yesterday"]],
  ["\"I can help.\" → She said she ___ help.", "could", ["could", "can", "will"]],
  ["\"We're moving here.\" → They said they were moving ___.", "there", ["there", "here", "where"]],
  ["Our accountant ___ me that she was retiring.", "told", ["told", "said", "explained"]],
  ["He ___ that he would be late.", "said", ["said", "told", "spoke"]],
 ],
 falar=[
  ["I missed the team meeting this morning. What did Helen say?", "Eu perdi a reunião de equipe hoje de manhã. O que a Helen disse?", "Me perdí la reunión de equipo esta mañana. ¿Qué dijo Helen?"],
  ["She said the deadline had been moved to the following week.", "Ela disse que o prazo tinha sido adiado para a semana seguinte.", "Dijo que habían pasado la fecha límite a la semana siguiente."],
  ["She told us that the client was going to increase it by ten per cent.", "Ela nos disse que o cliente ia aumentar em dez por cento.", "Nos dijo que el cliente iba a aumentarlo un diez por ciento."],
  ["She said he would be starting the next day.", "Ela disse que ele começaria no dia seguinte.", "Dijo que empezaría al día siguiente."],
  ["Did she say anything about me?", "Ela disse alguma coisa sobre mim?", "¿Dijo algo de mí?"],
  ["Only that you'd done an excellent job on the presentation.", "Só que você tinha feito um trabalho excelente na apresentação.", "Solo que habías hecho un trabajo excelente con la presentación."],
  ["The client called while you were out.", "O cliente ligou enquanto você estava fora.", "El cliente llamó mientras estabas fuera."],
  ["He said he couldn't come here on Thursday.", "Ele disse que não podia vir aqui na quinta.", "Dijo que no podía venir aquí el jueves."],
  ["He could meet us at his office that afternoon.", "Ele podia se encontrar com a gente no escritório dele naquela tarde.", "Podía vernos en su oficina esa tarde."],
  ["Did he say why?", "Ele disse por quê?", "¿Dijo por qué?"],
 ],
 trans=[
  ["neg", "She said the deadline had been moved.", ["She didn't say the deadline had been moved.", "She did not say the deadline had been moved."]],
  ["perg", "She mentioned the budget.", ["Did she mention the budget?"]],
  ["sujeito", "She told us the client was happy.", ["He told us the client was happy."], "He"],
  ["corrigir", "She told that the deadline had changed.", ["She said that the deadline had changed.", "She told us that the deadline had changed."]],
  ["corrigir", "He said me he was busy.", ["He told me he was busy.", "He said he was busy."]],
  ["corrigir", "She said he will start tomorrow. (reported a week later)", ["She said he would start the next day.", "She said he would start the following day."]],
  ["corrigir", "He said he can't come here.", ["He said he couldn't come there."]],
  ["completar", "(…a semana seguinte) …the ___ week", ["following"]],
  ["completar", "(…no dia seguinte) …the ___ day", ["next", "following"]],
  ["completar", "(…enquanto você estava fora) …while you were ___", ["out"]],
 ],
))

L.append(dict(
 id=862, tit="She asked whether I could start on Monday", pt="Perguntas e pedidos no discurso indireto: asked if / whether, wanted to know, asked sb to / not to, sem inversão nem do/does", es="Preguntas y peticiones en estilo indirecto: asked if / whether, wanted to know, asked sb to / not to, sin inversión ni do/does", en="Reported questions and requests: asked if / whether, wanted to know, asked sb to / not to, with no inversion or do/does",
 cenas=[dict(pt="Contando a entrevista", es="Contando la entrevista", en="Reporting the interview"), dict(pt="Os pedidos da chefe", es="Las peticiones de la jefa", en="The boss's requests")],
 dlg=[
  ["Lou", "So, how did the interview go? What did they ask you?", "E aí, como foi a entrevista? O que eles te perguntaram?", "¿Y bien? ¿Qué tal la entrevista? ¿Qué te preguntaron?"],
  ["Ben", "First they asked me why I wanted to leave my current job.", "Primeiro eles me perguntaram por que eu queria sair do meu emprego atual.", "Primero me preguntaron por qué quería dejar mi trabajo actual."],
  ["Lou", "That's a classic. What else?", "Essa é clássica. O que mais?", "Un clásico. ¿Qué más?"],
  ["Ben", "The manager wanted to know how many people I had managed before.", "O gerente quis saber quantas pessoas eu já tinha gerenciado.", "El jefe quería saber a cuántas personas había dirigido antes."],
  ["Lou", "Did they ask about salary?", "Eles perguntaram sobre salário?", "¿Te preguntaron por el sueldo?"],
  ["Ben", "Yes. The HR director asked what my salary expectations were.", "Sim. A diretora de RH perguntou qual era a minha pretensão salarial.", "Sí. La directora de RR. HH. me preguntó cuáles eran mis expectativas salariales."],
  ["Lou", "And at the end?", "E no final?", "¿Y al final?"],
  ["Ben", "She asked whether I could start on Monday. I think that's a good sign!", "Ela perguntou se eu poderia começar na segunda. Acho que é um bom sinal!", "Me preguntó si podía empezar el lunes. ¡Creo que es buena señal!"],
 ],
 cena2=[
  ["Lou", "What did your boss want this morning?", "O que a sua chefe queria hoje de manhã?", "¿Qué quería tu jefa esta mañana?"],
  ["Ben", "She asked me to prepare the sales figures by Wednesday.", "Ela me pediu para preparar os números de vendas até quarta.", "Me pidió que preparara las cifras de ventas para el miércoles."],
  ["Lou", "Anything else?", "Mais alguma coisa?", "¿Algo más?"],
  ["Ben", "She asked me not to tell anyone about the new project yet.", "Ela me pediu para não contar a ninguém sobre o novo projeto ainda.", "Me pidió que no le contara a nadie lo del nuevo proyecto todavía."],
 ],
 voc=[
  ["How did it go?", "Como foi?", "¿Qué tal fue?", "was it successful?"],
  ["current job", "emprego atual", "trabajo actual", "the job you have now"],
  ["a classic", "um clássico", "un clásico", "a very typical example"],
  ["want to know", "querer saber", "querer saber", "ask (in reported speech)"],
  ["manage people", "gerenciar pessoas", "dirigir personas", "be in charge of staff"],
  ["salary", "salário", "sueldo", "money paid for a job, usually yearly"],
  ["HR (human resources)", "RH (recursos humanos)", "RR. HH. (recursos humanos)", "the department that deals with staff"],
  ["director", "diretor", "director", "a senior manager"],
  ["salary expectations", "pretensão salarial", "expectativas salariales", "the pay you hope to get"],
  ["whether", "se", "si", "if (used for choices)"],
  ["a good sign", "um bom sinal", "buena señal", "something that suggests a good result"],
  ["ask sb to", "pedir a alguém para", "pedir a alguien que", "request someone to do something"],
  ["sales figures", "números de vendas", "cifras de ventas", "data showing how much was sold"],
  ["ask sb not to", "pedir a alguém para não", "pedir a alguien que no", "request someone not to do something"],
  ["yet", "ainda", "todavía", "until now / at this time"],
  ["enquire", "perguntar, informar-se", "preguntar, informarse", "ask for information (formal)"],
 ],
 gram=dict(
  pt="<b>Perguntas sim/não → if / whether</b><br>• <i>\"Can you start on Monday?\" → She asked <b>whether / if</b> I <b>could</b> start on Monday.</i><br>• Ordem de afirmação: ✘ <i>asked if could I start</i>" + HR +
     "<b>Perguntas com wh- → mantém a palavra interrogativa</b><br>• <i>\"Why do you want to leave?\" → They asked me why I <b>wanted</b> to leave.</i><br>• <i>\"How many people have you managed?\" → He wanted to know how many people I <b>had managed</b>.</i><br>• Sem <i>do / does / did</i> e sem ponto de interrogação" + HR +
     "<b>Pedidos e ordens → ask / tell + objeto + (not) to</b><br>• <i>\"Please prepare the figures.\" → She asked me <b>to prepare</b> the figures.</i><br>• <i>\"Don't tell anyone.\" → She asked me <b>not to tell</b> anyone.</i>" + HR +
     "<b>Verbos para perguntas</b><br>• <i>ask · want to know · wonder · enquire (formal)</i>: <i>She wondered whether…</i>",
  es="<b>Preguntas de sí/no → if / whether</b><br>• <i>\"Can you start on Monday?\" → She asked <b>whether / if</b> I <b>could</b> start on Monday.</i><br>• Orden de afirmativa: ✘ <i>asked if could I start</i>" + HR +
     "<b>Preguntas con wh- → se mantiene la palabra interrogativa</b><br>• <i>\"Why do you want to leave?\" → They asked me why I <b>wanted</b> to leave.</i><br>• <i>\"How many people have you managed?\" → He wanted to know how many people I <b>had managed</b>.</i><br>• Sin <i>do / does / did</i> y sin signo de interrogación" + HR +
     "<b>Peticiones y órdenes → ask / tell + objeto + (not) to</b><br>• <i>\"Please prepare the figures.\" → She asked me <b>to prepare</b> the figures.</i><br>• <i>\"Don't tell anyone.\" → She asked me <b>not to tell</b> anyone.</i>" + HR +
     "<b>Verbos para preguntas</b><br>• <i>ask · want to know · wonder · enquire (formal)</i>: <i>She wondered whether…</i>",
  en="Yes/no → <i>if / whether</i> + statement order" + HR +
     "Wh- → question word + statement order (no <i>do/did</i>)" + HR +
     "Requests: <i>ask / tell sb (not) to do</i>" + HR +
     "<i>ask · want to know · wonder · enquire</i>",
 ),
 leitura=dict(
  tit="The strangest interview questions",
  texto="Most job interviews follow a predictable pattern. Candidates are asked why they want the job, what their strengths and weaknesses are and where they see themselves in five years. But some companies have become famous for asking questions that seem to have nothing to do with the job at all.\nFor years, technology companies in Silicon Valley were known for their \"brain-teaser\" questions. Candidates at Google were reportedly asked how many golf balls could fit inside a school bus, or how much they would charge to wash every window in Seattle. Others were asked why manhole covers are round. The idea was that these questions would reveal how candidates think under pressure, rather than whether they knew the right answer.\nOther questions were designed to test personality. Some interviewers have asked candidates which animal they would like to be, what superpower they would choose, or how they would describe the colour yellow to someone who was blind. One airline was said to ask applicants what they would do if a passenger asked them to dance.\nHowever, research eventually led to a change of approach. In 2013, Laszlo Bock, then head of people operations at Google, told the New York Times that brain-teasers were \"a complete waste of time\". The company had studied tens of thousands of interviews and found that performance on these puzzles did not predict how well people did in the job. Instead, Google moved towards structured interviews, in which every candidate is asked the same job-related questions and answers are scored consistently.\nUnusual questions haven't disappeared completely, though. Some interviewers still use them to see how candidates react to the unexpected. So if you are ever asked how many piano tuners there are in your city, don't panic. Explain how you would work it out — and smile.",
  perguntas=[
   ["What were Google candidates reportedly asked?", "how many golf balls could fit inside a school bus", ["how many golf balls could fit inside a school bus", "how many languages they spoke", "why they wanted to live in Seattle"]],
   ["What was the purpose of brain-teaser questions?", "to see how candidates think under pressure", ["to see how candidates think under pressure", "to find people who liked golf", "to make interviews shorter"]],
   ["What did one airline reportedly ask applicants?", "what they would do if a passenger asked them to dance", ["what they would do if a passenger asked them to dance", "which animal they were afraid of", "how to fly a plane"]],
   ["What did Laszlo Bock say about brain-teasers?", "They were a complete waste of time.", ["They were a complete waste of time.", "They were the best way to find talent.", "They should be longer."]],
   ["What are structured interviews?", "interviews where every candidate gets the same job-related questions", ["interviews where every candidate gets the same job-related questions", "interviews with only puzzles", "interviews without any questions"]],
  ],
  glossario=[["predictable", "previsível", "predecible", "easy to know in advance"], ["brain-teaser", "quebra-cabeça, charada", "acertijo", "a difficult puzzle"], ["manhole cover", "tampa de bueiro", "tapa de alcantarilla", "a round metal lid in the street"], ["score", "pontuar", "puntuar", "give points to"], ["piano tuner", "afinador de piano", "afinador de pianos", "someone who adjusts pianos to the right sound"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Conte a um amigo uma entrevista (de emprego, para a universidade ou para um visto) que você fez ou imagina ter feito (cerca de 130 palavras). Relate pelo menos seis perguntas e pedidos usando asked if / whether, asked + wh-, wanted to know e asked me (not) to.",
   es="Cuéntale a un amigo una entrevista (de trabajo, para la universidad o para un visado) que hiciste o que te imaginas (unas 130 palabras). Relata al menos seis preguntas y peticiones usando asked if / whether, asked + wh-, wanted to know y asked me (not) to.",
   en="Tell a friend about an interview (for a job, university or a visa) that you had or imagine having had (about 130 words). Report at least six questions and requests using asked if / whether, asked + wh-, wanted to know and asked me (not) to."),
  min=120, usar=["asked me why", "wanted to know", "asked if", "asked whether", "asked me to", "not to"],
  modelo="Hi Lu,\nI had my interview for the master's programme in Lisbon yesterday, and it went well, I think! There were three professors on the panel. The first one asked me why I had chosen their university, and then she wanted to know which of my projects I was most proud of.\nThe second professor asked if I had ever worked in a team with people from other countries. I told him about my internship in Spain. Then he asked whether I would be able to move to Portugal by September.\nAt the end, the director asked me to send them a copy of my final project. She also asked me not to share the interview questions with other candidates, because they're interviewing more people this week. They said they would let me know by Friday. Fingers crossed!\nBeijos,\nRita",
  dicas=dict(pt="Hi…, · I had my interview for… yesterday · The first one asked me why I had…, and then she wanted to know which… · The second… asked if I had ever… · Then he asked whether I would… · At the end, … asked me to… · She also asked me not to…, because… · They said they would let me know by… · Fingers crossed!", es="Hi…, · I had my interview for… yesterday · The first one asked me why I had…, and then she wanted to know which… · The second… asked if I had ever… · Then he asked whether I would… · At the end, … asked me to… · She also asked me not to…, because… · They said they would let me know by… · Fingers crossed!", en="Hi…, · I had my interview for… yesterday · The first one asked me why I had…, and then she wanted to know which… · The second… asked if I had ever… · Then he asked whether I would… · At the end, … asked me to… · She also asked me not to…, because… · They said they would let me know by… · Fingers crossed!"),
 ),
 ex=[
  ["They asked me why I ___ to leave my current job.", "wanted", ["wanted", "did want", "want"]],
  ["The manager wanted to ___ how many people I had managed.", "know", ["know", "ask", "say"]],
  ["He wanted to know how many people I ___ managed before.", "had", ["had", "did", "have"]],
  ["She asked what my salary expectations ___.", "were", ["were", "are they", "were they"]],
  ["She asked ___ I could start on Monday.", "whether", ["whether", "that", "what"]],
  ["She asked whether I ___ start on Monday.", "could", ["could", "can", "could I"]],
  ["I think that's a good ___!", "sign", ["sign", "sing", "signal of"]],
  ["She asked me ___ the sales figures.", "to prepare", ["to prepare", "prepare", "preparing"]],
  ["She asked me to prepare the sales ___ by Wednesday.", "figures", ["figures", "numbers of", "fingers"]],
  ["She asked me ___ to tell anyone.", "not", ["not", "don't", "no"]],
  ["Don't tell anyone about the new project ___.", "yet", ["yet", "already", "still"]],
  ["Ben, how did your interview at the software company ___?", "go", ["go", "went", "going"]],
 ],
 ex2=[
  ["\"Where do you live?\" → He asked me where I ___.", "lived", ["lived", "did live", "do I live"]],
  ["\"Are you married?\" → She asked ___ I was married.", "if", ["if", "that", "what"]],
  ["\"What time does it start?\" → He asked what time it ___.", "started", ["started", "did start", "does it start"]],
  ["\"Please sit down.\" → She asked us ___.", "to sit down", ["to sit down", "sit down", "sitting down"]],
  ["\"Don't be late.\" → He told me ___ late.", "not to be", ["not to be", "don't be", "to not being"]],
  ["\"Have you been to Rome?\" → She asked if I ___ to Rome.", "had been", ["had been", "have been", "was been"]],
  ["I wonder ___ she'll accept the offer.", "whether", ["whether", "that", "weather"]],
  ["They asked me which department I ___ to work in.", "wanted", ["wanted", "did I want", "want I"]],
 ],
 falar=[
  ["So, Ben, how did the interview go? What did they ask you?", "E aí, Ben, como foi a entrevista? O que eles te perguntaram?", "¿Y bien, Ben? ¿Qué tal la entrevista? ¿Qué te preguntaron?"],
  ["First they asked me why I wanted to leave my current job.", "Primeiro eles me perguntaram por que eu queria sair do meu emprego atual.", "Primero me preguntaron por qué quería dejar mi trabajo actual."],
  ["The manager wanted to know how many people I had managed before.", "O gerente quis saber quantas pessoas eu já tinha gerenciado.", "El jefe quería saber a cuántas personas había dirigido antes."],
  ["The HR director asked what my salary expectations were.", "A diretora de RH perguntou qual era a minha pretensão salarial.", "La directora de RR. HH. me preguntó cuáles eran mis expectativas salariales."],
  ["She asked whether I could start on Monday.", "Ela perguntou se eu poderia começar na segunda.", "Me preguntó si podía empezar el lunes."],
  ["I think that's a good sign!", "Acho que é um bom sinal!", "¡Creo que es buena señal!"],
  ["What did your boss want this morning?", "O que a sua chefe queria hoje de manhã?", "¿Qué quería tu jefa esta mañana?"],
  ["She asked me to prepare the sales figures by Wednesday.", "Ela me pediu para preparar os números de vendas até quarta.", "Me pidió que preparara las cifras de ventas para el miércoles."],
  ["She asked me not to tell anyone about the new project yet.", "Ela me pediu para não contar a ninguém sobre o novo projeto ainda.", "Me pidió que no le contara a nadie lo del nuevo proyecto todavía."],
  ["That's a classic. What else?", "Essa é clássica. O que mais?", "Un clásico. ¿Qué más?"],
 ],
 trans=[
  ["neg", "She asked me to tell everyone.", ["She asked me not to tell anyone.", "She didn't ask me to tell everyone."]],
  ["perg", "They asked you about your salary.", ["Did they ask you about your salary?"]],
  ["sujeito", "She asked me to prepare the figures.", ["She asked us to prepare the figures."], "us"],
  ["corrigir", "She asked me if could I start on Monday.", ["She asked me if I could start on Monday."]],
  ["corrigir", "He asked me why did I want to leave.", ["He asked me why I wanted to leave."]],
  ["corrigir", "She asked me don't tell anyone.", ["She asked me not to tell anyone."]],
  ["corrigir", "They wanted to know where do I live.", ["They wanted to know where I lived.", "They wanted to know where I live."]],
  ["completar", "(…perguntou se eu poderia…) …asked ___ I could…", ["whether", "if"]],
  ["completar", "(…quis saber…) …wanted to ___…", ["know"]],
  ["completar", "(…me pediu para não contar…) …asked me ___ to tell…", ["not"]],
 ],
))

L.append(dict(
 id=863, tit="He offered to help, but she refused to accept", pt="Verbos de relato + infinitivo: agree, offer, promise, refuse, threaten, decide; e + objeto + infinitivo: advise, warn, remind, urge, invite, encourage, persuade", es="Verbos de relato + infinitivo: agree, offer, promise, refuse, threaten, decide; y + objeto + infinitivo: advise, warn, remind, urge, invite, encourage, persuade", en="Reporting verbs + infinitive: agree, offer, promise, refuse, threaten, decide; and + object + infinitive: advise, warn, remind, urge, invite, encourage, persuade",
 cenas=[dict(pt="A negociação com o fornecedor", es="La negociación con el proveedor", en="Negotiating with the supplier"), dict(pt="O resumo para a equipe", es="El resumen para el equipo", en="The summary for the team")],
 dlg=[
  ["Kim", "How did the meeting with the supplier go?", "Como foi a reunião com o fornecedor?", "¿Qué tal fue la reunión con el proveedor?"],
  ["Raj", "Tense at first. They threatened to cancel the contract if we didn't pay on time.", "Tensa no começo. Eles ameaçaram cancelar o contrato se a gente não pagasse em dia.", "Tensa al principio. Amenazaron con cancelar el contrato si no pagábamos a tiempo."],
  ["Kim", "Oh no. What did you say?", "Ah, não. O que você disse?", "¡Ay, no! ¿Y qué dijiste?"],
  ["Raj", "I apologised and promised to pay the last invoice by Friday.", "Eu pedi desculpas e prometi pagar a última fatura até sexta.", "Me disculpé y prometí pagar la última factura antes del viernes."],
  ["Kim", "Did they agree to keep working with us?", "Eles concordaram em continuar trabalhando com a gente?", "¿Aceptaron seguir trabajando con nosotros?"],
  ["Raj", "Yes, in the end. Their manager even offered to give us a small discount.", "Sim, no fim. O gerente deles até se ofereceu para dar um pequeno desconto.", "Sí, al final. Su jefe incluso se ofreció a hacernos un pequeño descuento."],
  ["Kim", "That's generous. And our boss?", "Que generoso. E o nosso chefe?", "Qué generoso. ¿Y nuestro jefe?"],
  ["Raj", "He refused to accept it at first! I had to persuade him to say yes.", "Ele se recusou a aceitar no começo! Eu tive que convencê-lo a dizer sim.", "¡Al principio se negó a aceptarlo! Tuve que convencerlo de que dijera que sí."],
 ],
 cena2=[
  ["Raj", "I've sent the team a summary. I reminded everyone to update the payment calendar.", "Mandei um resumo para a equipe. Lembrei todo mundo de atualizar o calendário de pagamentos.", "He mandado un resumen al equipo. Le he recordado a todo el mundo que actualice el calendario de pagos."],
  ["Kim", "Good idea. Did you warn them not to accept new orders until it's sorted?", "Boa ideia. Você avisou para eles não aceitarem novos pedidos até isso se resolver?", "Buena idea. ¿Les advertiste que no aceptaran pedidos nuevos hasta que esté solucionado?"],
  ["Raj", "Yes. And the supplier invited us to visit their factory next month.", "Sim. E o fornecedor nos convidou para visitar a fábrica deles no mês que vem.", "Sí. Y el proveedor nos ha invitado a visitar su fábrica el mes que viene."],
  ["Kim", "I'd advise you to go. It's a great chance to build the relationship.", "Eu aconselharia você a ir. É uma ótima chance de fortalecer a relação.", "Te aconsejaría que fueras. Es una gran oportunidad para afianzar la relación."],
 ],
 voc=[
  ["supplier", "fornecedor", "proveedor", "a company that provides goods"],
  ["tense", "tenso", "tenso", "nervous and unfriendly"],
  ["threaten to", "ameaçar", "amenazar con", "say you will do something bad"],
  ["on time", "em dia, no prazo", "a tiempo", "not late"],
  ["promise to", "prometer", "prometer", "say you will definitely do something"],
  ["invoice", "fatura", "factura", "a document asking for payment"],
  ["agree to", "concordar em", "aceptar, acceder a", "say yes to doing something"],
  ["offer to", "oferecer-se para", "ofrecerse a", "say you are willing to do something"],
  ["discount", "desconto", "descuento", "a reduction in price"],
  ["refuse to", "recusar-se a", "negarse a", "say you won't do something"],
  ["persuade sb to", "convencer alguém a", "convencer a alguien de", "make someone agree to do something"],
  ["remind sb to", "lembrar alguém de", "recordar a alguien que", "help someone remember to do something"],
  ["warn sb (not) to", "avisar alguém para (não)", "advertir a alguien que (no)", "tell someone about a danger"],
  ["sorted", "resolvido", "solucionado, arreglado", "dealt with successfully (informal)"],
  ["invite sb to", "convidar alguém para", "invitar a alguien a", "ask someone to come"],
  ["advise sb to", "aconselhar alguém a", "aconsejar a alguien que", "recommend that someone does something"],
 ],
 gram=dict(
  pt="<b>Verbo + to-infinitivo</b><br>• <i>agree · offer · promise · refuse · threaten · decide · plan · claim</i><br>• <i>\"We'll cancel the contract!\" → They <b>threatened to cancel</b> the contract.</i><br>• <i>\"I'll pay by Friday.\" → I <b>promised to pay</b> by Friday.</i>" + HR +
     "<b>Verbo + objeto + to-infinitivo</b><br>• <i>advise · warn · remind · urge · invite · encourage · persuade · ask · tell · order · beg</i><br>• <i>\"Don't forget to update the calendar.\" → I <b>reminded everyone to update</b> it.</i><br>• <i>\"Don't accept new orders.\" → He <b>warned them not to accept</b> new orders.</i>" + HR +
     "<b>Por que usar verbos de relato?</b><br>• Resumem a intenção, não só as palavras: <i>\"I'll give you a discount if you like.\" → He <b>offered</b> to give us a discount.</i><br>• Evitam repetir <i>said… said… said…</i>" + HR +
     "<b>Atenção</b><br>• ✘ <i>He refused accepting</i> → ✔ <i>refused to accept</i><br>• ✘ <i>She suggested me to go</i> (ver lição 864)",
  es="<b>Verbo + to-infinitivo</b><br>• <i>agree · offer · promise · refuse · threaten · decide · plan · claim</i><br>• <i>\"We'll cancel the contract!\" → They <b>threatened to cancel</b> the contract.</i><br>• <i>\"I'll pay by Friday.\" → I <b>promised to pay</b> by Friday.</i>" + HR +
     "<b>Verbo + objeto + to-infinitivo</b><br>• <i>advise · warn · remind · urge · invite · encourage · persuade · ask · tell · order · beg</i><br>• <i>\"Don't forget to update the calendar.\" → I <b>reminded everyone to update</b> it.</i><br>• <i>\"Don't accept new orders.\" → He <b>warned them not to accept</b> new orders.</i>" + HR +
     "<b>¿Por qué usar verbos de relato?</b><br>• Resumen la intención, no solo las palabras: <i>\"I'll give you a discount if you like.\" → He <b>offered</b> to give us a discount.</i><br>• Evitan repetir <i>said… said… said…</i>" + HR +
     "<b>Atención</b><br>• ✘ <i>He refused accepting</i> → ✔ <i>refused to accept</i><br>• ✘ <i>She suggested me to go</i> (ver lección 864)",
  en="verb + to: <i>agree · offer · promise · refuse · threaten · decide</i>" + HR +
     "verb + object + to: <i>advise · warn · remind · urge · invite · encourage · persuade</i>" + HR +
     "Reporting verbs summarise intention" + HR +
     "✘ <i>refused accepting · suggested me to</i>",
 ),
 leitura=dict(
  tit="The power of a promise",
  texto="In business, as in life, keeping promises is one of the most important ways to build trust. Yet research suggests that people often underestimate just how much others value a kept promise — and overestimate how impressed they will be if we go beyond what we promised.\nIn a series of experiments published in 2014, the psychologists Ayelet Gneezy and Nicholas Epley at the University of Chicago studied how people react to promises that are broken, kept or exceeded. In one study, participants were promised a certain reward for completing a task. Some received exactly what they had been promised, some received less, and some received more. Unsurprisingly, people whose promises were broken felt much less positive. But those who received more than they had been promised were not significantly happier than those who simply got what they had been told. In other words, keeping a promise mattered a great deal; exceeding it mattered much less than the promise-makers expected.\nThe implications for workplaces are interesting. Many managers and companies try to \"underpromise and overdeliver\" — telling clients that a project will take four weeks, for example, and then finishing it in three. Gneezy and Epley's findings suggest that the extra effort may not be worth as much as people think. What clients and colleagues really value is reliability: doing what you said you would do, when you said you would do it.\nOther studies show that broken promises can damage relationships for a long time. When a supplier fails to deliver on time or a colleague forgets an agreed task, trust is lost quickly and rebuilt slowly. Apologising helps, but people tend to remember the broken promise.\nThe practical lesson is simple: be careful what you promise, and then make sure you keep your word.",
  perguntas=[
   ["What do people often underestimate, according to the research?", "how much others value a kept promise", ["how much others value a kept promise", "how often promises are broken", "how long tasks take"]],
   ["How did people react when they received more than promised?", "They weren't significantly happier than when promises were simply kept.", ["They weren't significantly happier than when promises were simply kept.", "They were much happier.", "They felt angry."]],
   ["What does \"underpromise and overdeliver\" mean?", "promising less and then giving more", ["promising less and then giving more", "never making promises", "promising more than you can do"]],
   ["What do clients and colleagues value most, according to the text?", "reliability", ["reliability", "surprises", "low prices"]],
   ["What is the practical lesson?", "Be careful what you promise and keep your word.", ["Be careful what you promise and keep your word.", "Always promise as much as possible.", "Apologise instead of keeping promises."]],
  ],
  glossario=[["underestimate", "subestimar", "subestimar", "think something is smaller than it is"], ["exceed", "exceder, superar", "superar", "go beyond"], ["reward", "recompensa", "recompensa", "something given for doing something"], ["deliver", "entregar, cumprir", "entregar, cumplir", "provide what was promised"], ["keep your word", "cumprir a palavra", "cumplir tu palabra", "do what you promised"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um e-mail para a sua equipe (cerca de 130 palavras) resumindo uma conversa difícil com um cliente ou fornecedor. Em vez de repetir said, use pelo menos sete verbos de relato: agree, offer, promise, refuse, threaten + to; e advise, warn, remind, invite, persuade + objeto + to.",
   es="Escribe un correo a tu equipo (unas 130 palabras) resumiendo una conversación difícil con un cliente o proveedor. En lugar de repetir said, usa al menos siete verbos de relato: agree, offer, promise, refuse, threaten + to; y advise, warn, remind, invite, persuade + objeto + to.",
   en="Write an email to your team (about 130 words) summarising a difficult conversation with a client or supplier. Instead of repeating said, use at least seven reporting verbs: agree, offer, promise, refuse, threaten + to; and advise, warn, remind, invite, persuade + object + to."),
  min=120, usar=["threatened to", "refused to", "promised to", "agreed to", "offered to", "persuaded", "remind"],
  modelo="Hi team,\nJust a quick summary of my call with Mr Vargas from Solar Tech this morning. As you know, they were unhappy about the delay with their app, and at first Mr Vargas threatened to look for another developer. He also refused to pay the second invoice until the app was finished.\nI apologised and promised to deliver the final version by 15 May. After some discussion, he agreed to wait, and I persuaded him to pay half of the invoice now. I also offered to add two extra features at no cost, which he was very pleased about.\nFinally, he invited us to present the app at their offices in Bilbao.\nI'd like to remind everyone to update their tasks in the project calendar today, and I'd advise you not to promise any new dates without checking with me first.\nThanks,\nAna",
  dicas=dict(pt="Hi team, · Just a quick summary of my call with… · At first… threatened to… · He also refused to… until… · I apologised and promised to… · After some discussion, he agreed to…, and I persuaded him to… · I also offered to… · Finally, he invited us to… · I'd like to remind everyone to… · I'd advise you not to…", es="Hi team, · Just a quick summary of my call with… · At first… threatened to… · He also refused to… until… · I apologised and promised to… · After some discussion, he agreed to…, and I persuaded him to… · I also offered to… · Finally, he invited us to… · I'd like to remind everyone to… · I'd advise you not to…", en="Hi team, · Just a quick summary of my call with… · At first… threatened to… · He also refused to… until… · I apologised and promised to… · After some discussion, he agreed to…, and I persuaded him to… · I also offered to… · Finally, he invited us to… · I'd like to remind everyone to… · I'd advise you not to…"),
 ),
 ex=[
  ["How did the meeting with the ___ go?", "supplier", ["supplier", "supply", "supplied"]],
  ["They threatened ___ the contract.", "to cancel", ["to cancel", "cancelling", "cancel"]],
  ["They'd cancel it if we didn't pay on ___.", "time", ["time", "date", "day"]],
  ["I promised ___ the last invoice by Friday.", "to pay", ["to pay", "paying", "pay"]],
  ["I promised to pay the last ___ by Friday.", "invoice", ["invoice", "invoke", "voice"]],
  ["Did they agree ___ working with us?", "to keep", ["to keep", "keeping", "keep"]],
  ["Their manager offered ___ us a small discount.", "to give", ["to give", "giving", "give"]],
  ["He refused ___ it at first!", "to accept", ["to accept", "accepting", "accept"]],
  ["I had to persuade him ___ yes.", "to say", ["to say", "saying", "say"]],
  ["I reminded everyone ___ the payment calendar.", "to update", ["to update", "updating", "update"]],
  ["Did you warn them ___ new orders?", "not to accept", ["not to accept", "don't accept", "to not accepting"]],
  ["I'd advise you ___.", "to go", ["to go", "going", "go"]],
 ],
 ex2=[
  ["\"I'll carry your bag.\" → He offered ___ my bag.", "to carry", ["to carry", "carrying", "carry"]],
  ["\"I won't sign it!\" → She refused ___ it.", "to sign", ["to sign", "signing", "sign"]],
  ["\"Please, please stay!\" → They begged me ___.", "to stay", ["to stay", "staying", "stay"]],
  ["\"You should see a lawyer.\" → She advised ___ a lawyer.", "me to see", ["me to see", "me seeing", "to me see"]],
  ["\"Would you like to come to dinner?\" → He invited ___ to dinner.", "us to come", ["us to come", "us coming", "to us come"]],
  ["\"OK, I'll do it.\" → She agreed ___ it.", "to do", ["to do", "doing", "do"]],
  ["\"Don't touch the wire!\" → He warned the children ___ the wire.", "not to touch", ["not to touch", "don't touch", "to not touching"]],
  ["The union urged its members ___ the offer.", "to reject", ["to reject", "rejecting", "reject"]],
 ],
 falar=[
  ["How did the meeting with the supplier go?", "Como foi a reunião com o fornecedor?", "¿Qué tal fue la reunión con el proveedor?"],
  ["They threatened to cancel the contract if we didn't pay on time.", "Eles ameaçaram cancelar o contrato se a gente não pagasse em dia.", "Amenazaron con cancelar el contrato si no pagábamos a tiempo."],
  ["I apologised and promised to pay the last invoice by Friday.", "Eu pedi desculpas e prometi pagar a última fatura até sexta.", "Me disculpé y prometí pagar la última factura antes del viernes."],
  ["Did they agree to keep working with us?", "Eles concordaram em continuar trabalhando com a gente?", "¿Aceptaron seguir trabajando con nosotros?"],
  ["Their manager even offered to give us a small discount.", "O gerente deles até se ofereceu para dar um pequeno desconto.", "Su jefe incluso se ofreció a hacernos un pequeño descuento."],
  ["He refused to accept it at first! I had to persuade him to say yes.", "Ele se recusou a aceitar no começo! Eu tive que convencê-lo a dizer sim.", "¡Al principio se negó a aceptarlo! Tuve que convencerlo de que dijera que sí."],
  ["I reminded everyone to update the payment calendar.", "Lembrei todo mundo de atualizar o calendário de pagamentos.", "Le he recordado a todo el mundo que actualice el calendario de pagos."],
  ["Did you warn them not to accept new orders until it's sorted?", "Você avisou para eles não aceitarem novos pedidos até isso se resolver?", "¿Les advertiste que no aceptaran pedidos nuevos hasta que esté solucionado?"],
  ["The supplier invited us to visit their factory next month.", "O fornecedor nos convidou para visitar a fábrica deles no mês que vem.", "El proveedor nos ha invitado a visitar su fábrica el mes que viene."],
  ["I'd advise you to go. It's a great chance to build the relationship.", "Eu aconselharia você a ir. É uma ótima chance de fortalecer a relação.", "Te aconsejaría que fueras. Es una gran oportunidad para afianzar la relación."],
 ],
 trans=[
  ["neg", "They agreed to keep working with us.", ["They didn't agree to keep working with us.", "They did not agree to keep working with us.", "They refused to keep working with us."]],
  ["perg", "He offered to give you a discount.", ["Did he offer to give you a discount?"]],
  ["sujeito", "I promised to pay by Friday.", ["We promised to pay by Friday."], "We"],
  ["corrigir", "He refused accepting the offer.", ["He refused to accept the offer."]],
  ["corrigir", "She reminded to me to call the client.", ["She reminded me to call the client."]],
  ["corrigir", "They threatened cancelling the contract.", ["They threatened to cancel the contract."]],
  ["corrigir", "He warned us to not be late.", ["He warned us not to be late."]],
  ["completar", "(…ameaçaram cancelar…) …threatened ___ cancel…", ["to"]],
  ["completar", "(…a última fatura) …the last ___", ["invoice"]],
  ["completar", "(…até isso se resolver) …until it's ___", ["sorted"]],
 ],
))

L.append(dict(
 id=864, tit="She suggested postponing the launch", pt="Verbos de relato + -ing ou preposição: suggest (+ -ing / that), recommend, admit, deny, apologise for, accuse sb of, blame sb for, insist on, congratulate sb on", es="Verbos de relato + -ing o preposición: suggest (+ -ing / that), recommend, admit, deny, apologise for, accuse sb of, blame sb for, insist on, congratulate sb on", en="Reporting verbs + -ing or preposition: suggest (+ -ing / that), recommend, admit, deny, apologise for, accuse sb of, blame sb for, insist on, congratulate sb on",
 cenas=[dict(pt="O lançamento atrasado", es="El lanzamiento retrasado", en="The delayed launch"), dict(pt="A boa notícia", es="La buena noticia", en="The good news")],
 dlg=[
  ["Max", "What happened in the crisis meeting?", "O que aconteceu na reunião de crise?", "¿Qué pasó en la reunión de crisis?"],
  ["Eva", "Well, the app still has serious bugs, so Sara suggested postponing the launch.", "Bom, o app ainda tem erros sérios, então a Sara sugeriu adiar o lançamento.", "Bueno, la app todavía tiene errores graves, así que Sara sugirió aplazar el lanzamiento."],
  ["Max", "And did the developers admit making mistakes?", "E os desenvolvedores admitiram ter cometido erros?", "¿Y los desarrolladores admitieron haber cometido errores?"],
  ["Eva", "Tom admitted rushing the last update, but Leo denied breaking the payment system.", "O Tom admitiu ter feito a última atualização às pressas, mas o Leo negou ter quebrado o sistema de pagamento.", "Tom admitió haber hecho la última actualización con prisas, pero Leo negó haber estropeado el sistema de pago."],
  ["Max", "Did anyone blame Leo for the problem?", "Alguém culpou o Leo pelo problema?", "¿Alguien culpó a Leo del problema?"],
  ["Eva", "The marketing manager accused him of ignoring the testers' warnings. It got quite heated.", "A gerente de marketing o acusou de ignorar os avisos dos testadores. A coisa esquentou.", "La jefa de marketing lo acusó de ignorar los avisos de los probadores. La cosa se puso tensa."],
  ["Max", "How did it end?", "Como terminou?", "¿Cómo acabó?"],
  ["Eva", "Our director insisted on finding a solution, not someone to blame. She recommended testing everything again.", "A nossa diretora insistiu em encontrar uma solução, e não um culpado. Ela recomendou testar tudo de novo.", "Nuestra directora insistió en buscar una solución, no un culpable. Recomendó volver a probarlo todo."],
 ],
 cena2=[
  ["Max", "Any good news from the meeting?", "Alguma notícia boa da reunião?", "¿Alguna buena noticia de la reunión?"],
  ["Eva", "Yes! The director congratulated the design team on winning an award.", "Sim! A diretora parabenizou a equipe de design por ganhar um prêmio.", "¡Sí! La directora felicitó al equipo de diseño por ganar un premio."],
  ["Max", "Brilliant. And did Leo apologise in the end?", "Que ótimo. E o Leo pediu desculpas no fim?", "Genial. ¿Y Leo se disculpó al final?"],
  ["Eva", "He apologised for losing his temper, and suggested that we all go for lunch on Friday.", "Ele pediu desculpas por ter perdido a paciência e sugeriu que todos almoçássemos juntos na sexta.", "Se disculpó por haber perdido los nervios y sugirió que fuéramos todos a comer el viernes."],
 ],
 voc=[
  ["crisis meeting", "reunião de crise", "reunión de crisis", "an urgent meeting about a serious problem"],
  ["bug", "erro, falha (de software)", "error, fallo (de software)", "a fault in a computer program"],
  ["suggest + -ing", "sugerir", "sugerir", "propose an idea"],
  ["postpone", "adiar", "aplazar", "move to a later time"],
  ["admit + -ing", "admitir", "admitir", "agree that something bad is true"],
  ["rush", "fazer às pressas", "hacer con prisas", "do too quickly"],
  ["deny + -ing", "negar", "negar", "say something is not true"],
  ["blame sb for", "culpar alguém por", "culpar a alguien de", "say someone is responsible for something bad"],
  ["accuse sb of", "acusar alguém de", "acusar a alguien de", "say someone did something wrong"],
  ["tester", "testador", "probador", "a person who checks if something works"],
  ["heated", "acalorado", "acalorado, tenso", "angry and excited"],
  ["insist on", "insistir em", "insistir en", "demand firmly"],
  ["recommend + -ing", "recomendar", "recomendar", "suggest as a good idea"],
  ["congratulate sb on", "parabenizar alguém por", "felicitar a alguien por", "praise someone for an achievement"],
  ["award", "prêmio", "premio", "a prize"],
  ["lose your temper", "perder a paciência", "perder los nervios", "become very angry"],
 ],
 gram=dict(
  pt="<b>Verbo + -ing</b><br>• <i>suggest · recommend · admit · deny · mention</i><br>• <i>\"Let's postpone the launch.\" → She <b>suggested postponing</b> the launch.</i><br>• <i>\"I rushed it.\" → Tom <b>admitted rushing</b> it.</i> (ou <i>admitted having rushed</i>)" + HR +
     "<b>suggest / recommend + that</b><br>• <i>He <b>suggested that we (should) go</b> for lunch.</i> · <i>She <b>recommended that</b> we <b>test</b> everything again.</i><br>• ✘ <i>He suggested us to go</i> · ✘ <i>She suggested me to rest</i>" + HR +
     "<b>Verbo + preposição + -ing</b><br>• <i>apologise <b>for</b> · insist <b>on</b> · object <b>to</b></i><br>• <i>accuse sb <b>of</b> · blame sb <b>for</b> · congratulate sb <b>on</b> · thank sb <b>for</b> · criticise sb <b>for</b></i><br>• <i>\"You ignored the warnings!\" → She <b>accused him of ignoring</b> the warnings.</i>" + HR +
     "<b>Negativo</b><br>• <i>He <b>denied breaking</b> it.</i> (já é negativo) · <i>She apologised for <b>not calling</b>.</i>",
  es="<b>Verbo + -ing</b><br>• <i>suggest · recommend · admit · deny · mention</i><br>• <i>\"Let's postpone the launch.\" → She <b>suggested postponing</b> the launch.</i><br>• <i>\"I rushed it.\" → Tom <b>admitted rushing</b> it.</i> (o <i>admitted having rushed</i>)" + HR +
     "<b>suggest / recommend + that</b><br>• <i>He <b>suggested that we (should) go</b> for lunch.</i> · <i>She <b>recommended that</b> we <b>test</b> everything again.</i><br>• ✘ <i>He suggested us to go</i> · ✘ <i>She suggested me to rest</i>" + HR +
     "<b>Verbo + preposición + -ing</b><br>• <i>apologise <b>for</b> · insist <b>on</b> · object <b>to</b></i><br>• <i>accuse sb <b>of</b> · blame sb <b>for</b> · congratulate sb <b>on</b> · thank sb <b>for</b> · criticise sb <b>for</b></i><br>• <i>\"You ignored the warnings!\" → She <b>accused him of ignoring</b> the warnings.</i>" + HR +
     "<b>Negativo</b><br>• <i>He <b>denied breaking</b> it.</i> (ya es negativo) · <i>She apologised for <b>not calling</b>.</i>",
  en="+ -ing: <i>suggest · recommend · admit · deny</i>" + HR +
     "<i>suggest / recommend that sb (should) do</i> · ✘ <i>suggest sb to</i>" + HR +
     "<i>apologise for · insist on · accuse of · blame for · congratulate on</i>" + HR +
     "<i>denied breaking · apologised for not calling</i>",
 ),
 leitura=dict(
  tit="Blame culture vs learning culture",
  texto="When something goes wrong at work, the first question many people ask is: \"Whose fault is it?\" In organisations with a strong \"blame culture\", mistakes are followed by finger-pointing, punishment and embarrassment. As a result, employees learn to hide errors, deny responsibility and avoid taking risks. Problems that could have been fixed early are discovered only when it is too late.\nThe aviation industry offers a famous alternative. For decades, airlines and regulators have encouraged pilots, mechanics and air traffic controllers to report mistakes and near misses without fear of being punished. Reports are analysed to understand what went wrong in the system — poor communication, confusing equipment, tiredness — rather than simply to accuse an individual of making an error. Many experts believe that this \"just culture\" is one of the main reasons why commercial flying has become so remarkably safe.\nThe idea has spread to other sectors. Some hospitals now hold regular reviews in which doctors and nurses discuss mistakes openly. Technology companies run \"blameless post-mortems\" after a website crashes or an app fails: the team writes down exactly what happened and suggests improvements, without blaming anyone personally.\nResearch supports the approach. Amy Edmondson, a professor at Harvard Business School, found in a well-known study of hospital teams that the best teams actually reported more errors than worse ones. At first this seemed strange, but she discovered that the better teams weren't making more mistakes — they simply felt safe enough to admit them. Edmondson calls this \"psychological safety\".\nOf course, a learning culture does not mean that nobody is ever responsible. Deliberately careless or dangerous behaviour still has consequences. But in most cases, organisations that focus on learning rather than blaming end up with fewer serious problems — and happier people.",
  perguntas=[
   ["What happens in organisations with a blame culture?", "Employees hide errors and avoid risks.", ["Employees hide errors and avoid risks.", "Mistakes are fixed early.", "People feel free to experiment."]],
   ["What does the aviation industry encourage?", "reporting mistakes without fear of punishment", ["reporting mistakes without fear of punishment", "punishing every error", "hiding near misses"]],
   ["What is a \"blameless post-mortem\"?", "a review of a failure without blaming anyone personally", ["a review of a failure without blaming anyone personally", "a medical examination", "a meeting to find someone to fire"]],
   ["What did Amy Edmondson find in hospital teams?", "The best teams reported more errors.", ["The best teams reported more errors.", "The best teams never made errors.", "All teams reported the same number of errors."]],
   ["Does a learning culture mean nobody is ever responsible?", "No, deliberately dangerous behaviour still has consequences.", ["No, deliberately dangerous behaviour still has consequences.", "Yes, nobody is ever responsible.", "Yes, but only in hospitals."]],
  ],
  glossario=[["finger-pointing", "busca de culpados", "señalar culpables", "blaming others"], ["near miss", "quase acidente", "cuasi accidente", "an accident that almost happened"], ["regulator", "órgão regulador", "organismo regulador", "an official body that controls an industry"], ["post-mortem", "análise pós-incidente", "análisis posterior", "a review of what went wrong"], ["careless", "descuidado", "descuidado", "not paying attention"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um relato (cerca de 140 palavras) de uma reunião em que algo deu errado num projeto (real ou inventado). Relate o que cada pessoa disse usando pelo menos sete destes verbos: suggest, recommend, admit, deny, apologise for, accuse sb of, blame sb for, insist on, congratulate sb on.",
   es="Escribe un relato (unas 140 palabras) de una reunión en la que algo salió mal en un proyecto (real o inventado). Cuenta lo que dijo cada persona usando al menos siete de estos verbos: suggest, recommend, admit, deny, apologise for, accuse sb of, blame sb for, insist on, congratulate sb on.",
   en="Write a report (about 140 words) of a meeting where something went wrong in a project (real or invented). Report what each person said using at least seven of these verbs: suggest, recommend, admit, deny, apologise for, accuse sb of, blame sb for, insist on, congratulate sb on."),
  min=130, usar=["admitted", "denied", "accused", "of", "apologised for", "suggested", "insisted on", "congratulated"],
  modelo="Yesterday's project meeting was not an easy one. The website we had built for a local museum crashed on its opening day, and the client was furious.\nFirst, Marcos admitted forgetting to test the booking page on mobile phones. Julia, the designer, denied changing any of the code, but the manager accused her of uploading new images without telling anyone. For a few minutes, everyone was blaming each other for the problem.\nThen our director stepped in. She insisted on focusing on solutions rather than on finding someone to blame. Marcos apologised for not checking the site properly, and Julia suggested creating a simple checklist for every launch. The director also recommended that we test every project on at least three devices.\nAt the end, she congratulated the whole team on fixing the problem in less than two hours. We left the room feeling much better than when we had arrived.",
  dicas=dict(pt="Yesterday's… meeting was not an easy one · … crashed…, and the client was… · First, … admitted + -ing… · …, denied + -ing…, but the manager accused her of + -ing… · For a few minutes, everyone was blaming each other for… · Then… stepped in. She insisted on + -ing… · … apologised for not + -ing…, and … suggested + -ing… · The director also recommended that we… · At the end, she congratulated… on + -ing…", es="Yesterday's… meeting was not an easy one · … crashed…, and the client was… · First, … admitted + -ing… · …, denied + -ing…, but the manager accused her of + -ing… · For a few minutes, everyone was blaming each other for… · Then… stepped in. She insisted on + -ing… · … apologised for not + -ing…, and … suggested + -ing… · The director also recommended that we… · At the end, she congratulated… on + -ing…", en="Yesterday's… meeting was not an easy one · … crashed…, and the client was… · First, … admitted + -ing… · …, denied + -ing…, but the manager accused her of + -ing… · For a few minutes, everyone was blaming each other for… · Then… stepped in. She insisted on + -ing… · … apologised for not + -ing…, and … suggested + -ing… · The director also recommended that we… · At the end, she congratulated… on + -ing…"),
 ),
 ex=[
  ["What happened in the ___ meeting?", "crisis", ["crisis", "crises", "critic"]],
  ["The app still has serious ___.", "bugs", ["bugs", "bags", "bogs"]],
  ["Sara suggested ___ the launch.", "postponing", ["postponing", "to postpone", "postpone"]],
  ["Did the developers admit ___ mistakes?", "making", ["making", "to make", "make"]],
  ["Leo denied ___ the payment system.", "breaking", ["breaking", "to break", "break"]],
  ["Did anyone blame Leo ___ the problem?", "for", ["for", "of", "on"]],
  ["She accused him ___ ignoring the testers' warnings.", "of", ["of", "for", "about"]],
  ["It got quite ___.", "heated", ["heated", "heating", "heat"]],
  ["Our director insisted ___ finding a solution.", "on", ["on", "in", "to"]],
  ["She recommended ___ everything again.", "testing", ["testing", "to test", "test"]],
  ["The director congratulated the design team ___ winning an award.", "on", ["on", "for of", "about"]],
  ["He apologised for losing his ___.", "temper", ["temper", "temperature", "tamper"]],
 ],
 ex2=[
  ["She suggested ___ we take a short break.", "that", ["that", "to", "for"]],
  ["The doctor recommended ___ more vegetables.", "eating", ["eating", "to eat", "eat"]],
  ["He admitted ___ the money.", "taking", ["taking", "to take", "take"]],
  ["They blamed the weather ___ the delay.", "for", ["for", "of", "about"]],
  ["She insisted ___ speaking to the manager.", "on", ["on", "in", "to"]],
  ["I apologised ___ not replying sooner.", "for", ["for", "of", "about"]],
  ["They accused the company ___ lying to customers.", "of", ["of", "for", "on"]],
  ["We congratulated her ___ her promotion.", "on", ["on", "for of", "about"]],
 ],
 falar=[
  ["What happened in the crisis meeting?", "O que aconteceu na reunião de crise?", "¿Qué pasó en la reunión de crisis?"],
  ["The app still has serious bugs, so Sara suggested postponing the launch.", "O app ainda tem erros sérios, então a Sara sugeriu adiar o lançamento.", "La app todavía tiene errores graves, así que Sara sugirió aplazar el lanzamiento."],
  ["And did the developers admit making mistakes?", "E os desenvolvedores admitiram ter cometido erros?", "¿Y los desarrolladores admitieron haber cometido errores?"],
  ["Tom admitted rushing the last update, but Leo denied breaking the payment system.", "O Tom admitiu ter feito a última atualização às pressas, mas o Leo negou ter quebrado o sistema de pagamento.", "Tom admitió haber hecho la última actualización con prisas, pero Leo negó haber estropeado el sistema de pago."],
  ["The marketing manager accused him of ignoring the testers' warnings.", "A gerente de marketing o acusou de ignorar os avisos dos testadores.", "La jefa de marketing lo acusó de ignorar los avisos de los probadores."],
  ["Our director insisted on finding a solution, not someone to blame.", "A nossa diretora insistiu em encontrar uma solução, e não um culpado.", "Nuestra directora insistió en buscar una solución, no un culpable."],
  ["She recommended testing everything again.", "Ela recomendou testar tudo de novo.", "Recomendó volver a probarlo todo."],
  ["The director congratulated the design team on winning an award.", "A diretora parabenizou a equipe de design por ganhar um prêmio.", "La directora felicitó al equipo de diseño por ganar un premio."],
  ["He apologised for losing his temper.", "Ele pediu desculpas por ter perdido a paciência.", "Se disculpó por haber perdido los nervios."],
  ["He suggested that we all go for lunch on Friday.", "Ele sugeriu que todos almoçássemos juntos na sexta.", "Sugirió que fuéramos todos a comer el viernes."],
 ],
 trans=[
  ["neg", "He admitted breaking the system.", ["He denied breaking the system.", "He didn't admit breaking the system."]],
  ["perg", "She suggested postponing the launch.", ["Did she suggest postponing the launch?"]],
  ["sujeito", "He apologised for losing his temper.", ["She apologised for losing her temper."], "She"],
  ["corrigir", "She suggested us to postpone the launch.", ["She suggested postponing the launch.", "She suggested that we postpone the launch.", "She suggested that we should postpone the launch."]],
  ["corrigir", "He denied to break the system.", ["He denied breaking the system."]],
  ["corrigir", "They accused him for ignoring the warnings.", ["They accused him of ignoring the warnings."]],
  ["corrigir", "She congratulated us for winning the award.", ["She congratulated us on winning the award."]],
  ["completar", "(…sugeriu adiar…) …suggested ___…", ["postponing"]],
  ["completar", "(…perdido a paciência) …lost his ___", ["temper"]],
  ["completar", "(…insistiu em encontrar…) …insisted ___ finding…", ["on"]],
 ],
))

L.append(dict(
 id=865, tit="He pointed out that the figures were wrong", pt="Verbos de relato + that: explain, point out, claim, complain, announce, confirm, mention, reply, add; e quando não mudar o tempo verbal", es="Verbos de relato + that: explain, point out, claim, complain, announce, confirm, mention, reply, add; y cuándo no cambiar el tiempo verbal", en="Reporting verbs + that: explain, point out, claim, complain, announce, confirm, mention, reply, add; and when not to backshift",
 cenas=[dict(pt="O anúncio da diretora", es="El anuncio de la directora", en="The director's announcement"), dict(pt="A reclamação do cliente", es="La queja del cliente", en="The customer complaint")],
 dlg=[
  ["Ana", "Were you at the all-staff meeting? What did the director announce?", "Você estava na reunião geral? O que a diretora anunciou?", "¿Estuviste en la reunión general? ¿Qué anunció la directora?"],
  ["Rui", "She announced that the company is opening an office in Lisbon next year.", "Ela anunciou que a empresa vai abrir um escritório em Lisboa no ano que vem.", "Anunció que la empresa abrirá una oficina en Lisboa el año que viene."],
  ["Ana", "Exciting! Did she explain why?", "Que empolgante! Ela explicou por quê?", "¡Qué emocionante! ¿Explicó por qué?"],
  ["Rui", "She explained that most of our new clients are in Portugal and Brazil.", "Ela explicou que a maioria dos nossos novos clientes está em Portugal e no Brasil.", "Explicó que la mayoría de nuestros nuevos clientes están en Portugal y Brasil."],
  ["Ana", "Did anyone have doubts?", "Alguém teve dúvidas?", "¿Alguien tuvo dudas?"],
  ["Rui", "Paulo pointed out that the sales figures in the presentation were wrong.", "O Paulo observou que os números de vendas da apresentação estavam errados.", "Paulo señaló que las cifras de ventas de la presentación estaban mal."],
  ["Ana", "Oops. How did she react?", "Opa. Como ela reagiu?", "Uy. ¿Cómo reaccionó?"],
  ["Rui", "She confirmed that there had been a mistake and added that the correct figures were even better!", "Ela confirmou que tinha havido um erro e acrescentou que os números corretos eram ainda melhores!", "Confirmó que había habido un error y añadió que las cifras correctas eran aún mejores."],
 ],
 cena2=[
  ["Ana", "We've had a complaint from a customer in Madrid.", "Recebemos uma reclamação de um cliente de Madri.", "Hemos recibido una queja de un cliente de Madrid."],
  ["Rui", "What's the problem?", "Qual é o problema?", "¿Cuál es el problema?"],
  ["Ana", "He complained that the app kept crashing, and claimed that he had lost all his data.", "Ele reclamou que o app vivia travando e afirmou que tinha perdido todos os dados dele.", "Se quejó de que la app se colgaba constantemente y afirmó que había perdido todos sus datos."],
  ["Rui", "I'll reply that we're investigating, and mention that his data should be backed up automatically.", "Vou responder que estamos investigando e mencionar que os dados dele devem ter sido salvos automaticamente.", "Le responderé que lo estamos investigando y le mencionaré que sus datos deberían tener copia de seguridad automática."],
 ],
 voc=[
  ["all-staff meeting", "reunião geral", "reunión general", "a meeting for everyone in a company"],
  ["announce", "anunciar", "anunciar", "tell people officially"],
  ["explain", "explicar", "explicar", "make something clear"],
  ["doubt", "dúvida", "duda", "a feeling of not being sure"],
  ["point out", "observar, chamar a atenção para", "señalar", "mention a fact someone hasn't noticed"],
  ["figures", "números, dados", "cifras", "numbers, data"],
  ["Oops.", "Opa.", "Uy.", "said after a small mistake"],
  ["react", "reagir", "reaccionar", "respond"],
  ["confirm", "confirmar", "confirmar", "say something is true"],
  ["add", "acrescentar", "añadir", "say something more"],
  ["complaint", "reclamação", "queja", "a statement that something is wrong"],
  ["complain", "reclamar", "quejarse", "say you are unhappy"],
  ["claim", "afirmar, alegar", "afirmar", "say something is true (maybe without proof)"],
  ["reply", "responder", "responder", "answer"],
  ["investigate", "investigar", "investigar", "try to find out the facts"],
  ["back up", "fazer backup, salvar", "hacer copia de seguridad", "make a copy of data"],
 ],
 gram=dict(
  pt="<b>Verbos + (that) + frase</b><br>• <i>explain · point out · claim · complain · announce · confirm · mention · reply · add · admit · insist · warn · promise · agree</i><br>• <i>He <b>pointed out that</b> the figures were wrong.</i> · <i>She <b>added that</b>…</i><br>• <i>explain</i>: ✘ <i>explained me</i> → ✔ <i>explained <b>to</b> me that…</i>" + HR +
     "<b>Quando não mudar o tempo</b><br>• Ainda é verdade: <i>She announced that the company <b>is</b> opening an office next year.</i><br>• Fatos gerais: <i>He explained that water <b>boils</b> at 100 °C.</i><br>• Relato logo depois: <i>She says she<b>'s</b> busy.</i> (verbo de relato no presente)" + HR +
     "<b>Diferenças de sentido</b><br>• <i>claim</i> = afirmar (talvez sem provas) · <i>point out</i> = mostrar um fato importante · <i>mention</i> = falar de passagem · <i>confirm</i> = dizer que é verdade" + HR +
     "<b>Na escrita</b><br>• Varie os verbos: <i>said → explained / pointed out / added / confirmed</i>",
  es="<b>Verbos + (that) + oración</b><br>• <i>explain · point out · claim · complain · announce · confirm · mention · reply · add · admit · insist · warn · promise · agree</i><br>• <i>He <b>pointed out that</b> the figures were wrong.</i> · <i>She <b>added that</b>…</i><br>• <i>explain</i>: ✘ <i>explained me</i> → ✔ <i>explained <b>to</b> me that…</i>" + HR +
     "<b>Cuándo no cambiar el tiempo</b><br>• Sigue siendo verdad: <i>She announced that the company <b>is</b> opening an office next year.</i><br>• Hechos generales: <i>He explained that water <b>boils</b> at 100 °C.</i><br>• Relato inmediato: <i>She says she<b>'s</b> busy.</i> (verbo de relato en presente)" + HR +
     "<b>Diferencias de significado</b><br>• <i>claim</i> = afirmar (quizá sin pruebas) · <i>point out</i> = señalar un hecho importante · <i>mention</i> = comentar de pasada · <i>confirm</i> = decir que es verdad" + HR +
     "<b>Por escrito</b><br>• Varía los verbos: <i>said → explained / pointed out / added / confirmed</i>",
  en="verb + <i>that</i>: <i>explain · point out · claim · complain · announce · confirm · mention · reply · add</i>" + HR +
     "No backshift: still true, general facts, reporting verb in present" + HR +
     "<i>claim · point out · mention · confirm</i>" + HR +
     "<i>explained to me that</i> (✘ <i>explained me</i>)",
 ),
 leitura=dict(
  tit="Email overload: are we drowning in messages?",
  texto="The average office worker receives more than a hundred emails a day, according to estimates by the technology research firm Radicati Group. Add instant messages, video calls and notifications from project management apps, and it is easy to see why many employees complain that they spend more time communicating about work than actually doing it.\nResearch by the University of California, Irvine, led by Gloria Mark, found that office workers are interrupted, or interrupt themselves, roughly every three minutes. After an interruption, it can take more than twenty minutes to return fully to the original task. Other studies have pointed out that people who check their email constantly report higher levels of stress than those who check it only a few times a day.\nSome companies have tried radical solutions. In 2011, the French IT company Atos announced that it was aiming to eliminate internal email entirely, claiming that only a small percentage of the messages its employees received were actually useful. The company moved much of its communication to collaborative online platforms. Other organisations have introduced \"email-free Fridays\" or rules that prevent messages from being sent outside working hours. In France, a law introduced in 2017 gives employees of larger companies the \"right to disconnect\" — to ignore work emails in the evenings and at weekends.\nThe results of these experiments have been mixed. Critics point out that moving conversations from email to chat apps can simply create a different kind of overload, with constant pings throughout the day.\nExperts generally agree on a few simple habits: turn off notifications while doing focused work, check messages at set times, write short emails with clear subject lines, and think twice before clicking \"Reply all\". As one productivity consultant put it, \"Email is a great servant but a terrible master.\"",
  perguntas=[
   ["How many emails does the average office worker receive a day, according to estimates?", "more than a hundred", ["more than a hundred", "about ten", "about a thousand"]],
   ["How often are office workers interrupted, according to Gloria Mark's research?", "roughly every three minutes", ["roughly every three minutes", "once an hour", "twice a day"]],
   ["What did Atos announce in 2011?", "It aimed to eliminate internal email.", ["It aimed to eliminate internal email.", "It would send more emails.", "It would close on Fridays."]],
   ["What does the French \"right to disconnect\" law allow?", "ignoring work emails in the evenings and at weekends", ["ignoring work emails in the evenings and at weekends", "working fewer hours", "deleting all emails"]],
   ["What do critics point out about chat apps?", "They can create a different kind of overload.", ["They can create a different kind of overload.", "They solve all problems.", "They are illegal in France."]],
  ],
  glossario=[["overload", "sobrecarga", "sobrecarga", "too much of something"], ["drown", "afogar-se", "ahogarse", "die under water; be overwhelmed"], ["interrupt", "interromper", "interrumpir", "stop someone while they are doing something"], ["disconnect", "desconectar-se", "desconectarse", "stop being connected"], ["ping", "notificação (som)", "aviso, notificación", "a short sound from a device"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva uma notícia curta para a newsletter interna da empresa (cerca de 130 palavras) sobre um anúncio importante (uma nova política, um novo escritório, uma mudança). Relate o que diferentes pessoas disseram usando pelo menos seis destes verbos + that: announce, explain, point out, claim, complain, confirm, mention, add.",
   es="Escribe una noticia breve para el boletín interno de la empresa (unas 130 palabras) sobre un anuncio importante (una nueva política, una nueva oficina, un cambio). Cuenta lo que dijeron distintas personas usando al menos seis de estos verbos + that: announce, explain, point out, claim, complain, confirm, mention, add.",
   en="Write a short news item for the company's internal newsletter (about 130 words) about an important announcement (a new policy, a new office, a change). Report what different people said using at least six of these verbs + that: announce, explain, point out, claim, complain, confirm, mention, add."),
  min=120, usar=["announced that", "explained that", "she pointed out", "complained that", "confirmed that", "added that"],
  modelo="New \"focus mornings\" policy\nAt Monday's all-staff meeting, our CEO, Laura Martins, announced that from next month there will be no internal meetings before 11 a.m. on Tuesdays and Thursdays.\nShe explained that many employees had said they found it difficult to concentrate because of constant interruptions. Research, she pointed out, shows that it can take more than twenty minutes to refocus after being interrupted.\nNot everyone was convinced. Some sales staff complained that they would have less time to prepare for client calls, and one manager claimed that the new rule would slow down urgent decisions.\nHowever, Laura confirmed that the policy would be reviewed after three months. She added that urgent issues could always be discussed by phone. The HR team mentioned that they would send a short survey to collect everyone's opinions.",
  dicas=dict(pt="[Título] · At…, our CEO… announced that… · She explained that… · Research, she pointed out, shows that… · Not everyone was convinced. Some… complained that…, and one manager claimed that… · However, … confirmed that… · She added that… · The HR team mentioned that…", es="[Título] · At…, our CEO… announced that… · She explained that… · Research, she pointed out, shows that… · Not everyone was convinced. Some… complained that…, and one manager claimed that… · However, … confirmed that… · She added that… · The HR team mentioned that…", en="[Headline] · At…, our CEO… announced that… · She explained that… · Research, she pointed out, shows that… · Not everyone was convinced. Some… complained that…, and one manager claimed that… · However, … confirmed that… · She added that… · The HR team mentioned that…"),
 ),
 ex=[
  ["Were you at the all-___ meeting?", "staff", ["staff", "stuff", "staffs"]],
  ["What did the director ___?", "announce", ["announce", "announcement", "announced of"]],
  ["Did she ___ why?", "explain", ["explain", "explain us", "explanation"]],
  ["She explained ___ most of our new clients are in Portugal.", "that", ["that", "to", "what"]],
  ["Did anyone have ___?", "doubts", ["doubts", "debts", "dots"]],
  ["Paulo pointed ___ that the sales figures were wrong.", "out", ["out", "at", "up"]],
  ["The sales ___ in the presentation were wrong.", "figures", ["figures", "fingers", "figs"]],
  ["How did she ___?", "react", ["react", "reaction", "reactive"]],
  ["She ___ that there had been a mistake.", "confirmed", ["confirmed", "conformed", "confined"]],
  ["She ___ that the correct figures were even better!", "added", ["added", "adding", "addition"]],
  ["He ___ that the app kept crashing.", "complained", ["complained", "complaint", "complained of that"]],
  ["He ___ that he had lost all his data.", "claimed", ["claimed", "clamped", "climbed"]],
 ],
 ex2=[
  ["She explained ___ me that the system was down.", "to", ["to", "for", "at"]],
  ["The teacher explained that the Earth ___ round the Sun.", "goes", ["goes", "went", "had gone"]],
  ["He ___ that he'd never seen the document before.", "claimed", ["claimed", "accused", "suggested"]],
  ["She ___ out that we didn't have enough time.", "pointed", ["pointed", "showed", "told"]],
  ["The airline ___ that the flight had been cancelled.", "announced", ["announced", "told", "spoke"]],
  ["\"And we'll need two more chairs,\" she ___.", "added", ["added", "said to", "told"]],
  ["Customers have ___ about the slow service.", "complained", ["complained", "claimed", "explained"]],
  ["Could you ___ the meeting time by email?", "confirm", ["confirm", "confirmation", "conform"]],
 ],
 falar=[
  ["Were you at the all-staff meeting? What did the director announce?", "Você estava na reunião geral? O que a diretora anunciou?", "¿Estuviste en la reunión general? ¿Qué anunció la directora?"],
  ["She announced that the company is opening an office in Lisbon next year.", "Ela anunciou que a empresa vai abrir um escritório em Lisboa no ano que vem.", "Anunció que la empresa abrirá una oficina en Lisboa el año que viene."],
  ["She explained that most of our new clients are in Portugal and Brazil.", "Ela explicou que a maioria dos nossos novos clientes está em Portugal e no Brasil.", "Explicó que la mayoría de nuestros nuevos clientes están en Portugal y Brasil."],
  ["Paulo pointed out that the sales figures in the presentation were wrong.", "O Paulo observou que os números de vendas da apresentação estavam errados.", "Paulo señaló que las cifras de ventas de la presentación estaban mal."],
  ["Oops. How did she react?", "Opa. Como ela reagiu?", "Uy. ¿Cómo reaccionó?"],
  ["She confirmed that there had been a mistake.", "Ela confirmou que tinha havido um erro.", "Confirmó que había habido un error."],
  ["She added that the correct figures were even better!", "Ela acrescentou que os números corretos eram ainda melhores!", "Añadió que las cifras correctas eran aún mejores."],
  ["We've had a complaint from a customer in Madrid.", "Recebemos uma reclamação de um cliente de Madri.", "Hemos recibido una queja de un cliente de Madrid."],
  ["He complained that the app kept crashing, and claimed that he had lost all his data.", "Ele reclamou que o app vivia travando e afirmou que tinha perdido todos os dados dele.", "Se quejó de que la app se colgaba constantemente y afirmó que había perdido todos sus datos."],
  ["I'll reply that we're investigating.", "Vou responder que estamos investigando.", "Le responderé que lo estamos investigando."],
 ],
 trans=[
  ["neg", "She explained why.", ["She didn't explain why.", "She did not explain why."]],
  ["perg", "He complained about the app.", ["Did he complain about the app?"]],
  ["sujeito", "He pointed out that the figures were wrong.", ["They pointed out that the figures were wrong."], "They"],
  ["corrigir", "She explained me that the system was down.", ["She explained to me that the system was down.", "She explained that the system was down."]],
  ["corrigir", "He pointed that the figures were wrong.", ["He pointed out that the figures were wrong."]],
  ["corrigir", "He complained that the app keeps crash.", ["He complained that the app kept crashing.", "He complained that the app keeps crashing."]],
  ["corrigir", "She told that the company was moving.", ["She said that the company was moving.", "She announced that the company was moving."]],
  ["completar", "(…observou que…) …pointed ___ that…", ["out"]],
  ["completar", "(…acrescentou que…) …___ that…", ["added"]],
  ["completar", "(…uma reclamação…) …a ___…", ["complaint"]],
 ],
))

ES = {
 "…a semana seguinte": "…la semana siguiente",
 "…no dia seguinte": "…al día siguiente",
 "…enquanto você estava fora": "…mientras estabas fuera",
 "…perguntou se eu poderia…": "…preguntó si podía…",
 "…quis saber…": "…quería saber…",
 "…me pediu para não contar…": "…me pidió que no contara…",
 "…ameaçaram cancelar…": "…amenazaron con cancelar…",
 "…a última fatura": "…la última factura",
 "…até isso se resolver": "…hasta que esté solucionado",
 "…sugeriu adiar…": "…sugirió aplazar…",
 "…perdido a paciência": "…perdido los nervios",
 "…insistiu em encontrar…": "…insistió en buscar…",
 "…observou que…": "…señaló que…",
 "…acrescentou que…": "…añadió que…",
 "…uma reclamação…": "…una queja…",
}

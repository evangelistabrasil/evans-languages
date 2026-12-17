# Evans Languages — inglês v2 · C1 · Unidade 160 "Revisão e prova do C1" · lições 1591–1595
L = []
HR = '<hr class="gram-sep">'

L.append(dict(
 id=1591, tit="Had I started earlier, I'd be more confident now: conditionals and inversion revisited", pt="Revisão de gramática do C1 (1): condicionais (zero, primeira, segunda, terceira e mistas), alternativas a if (unless, provided that, as long as, but for, otherwise, supposing), inversão condicional (Had I known…, Should you need…, Were I to…) e inversão negativa para ênfase (Never have I…, Not only… but also, Only after…, No sooner… than) — no contexto do resultado do simulado", es="Repaso de gramática del C1 (1): condicionales (cero, primera, segunda, tercera y mixtas), alternativas a if (unless, provided that, as long as, but for, otherwise, supposing), inversión condicional (Had I known…, Should you need…, Were I to…) e inversión negativa para dar énfasis (Never have I…, Not only… but also, Only after…, No sooner… than), en el contexto del resultado del simulacro", en="C1 grammar review (1): conditionals (zero, first, second, third and mixed), alternatives to if (unless, provided that, as long as, but for, otherwise, supposing), conditional inversion (Had I known…, Should you need…, Were I to…) and negative inversion for emphasis (Never have I…, Not only… but also, Only after…, No sooner… than) — in the context of a mock exam result",
 cenas=[dict(pt="O resultado do simulado", es="El resultado del simulacro", en="The mock result"), dict(pt="O plano das últimas semanas", es="El plan de las últimas semanas", en="The plan for the final weeks")],
 dlg=[
  ["Ms Okafor", "Here are your mock results, Tomás. Seventy-two per cent overall. If you got that in the real exam, you'd pass comfortably.", "Aqui estão os resultados do seu simulado, Tomás. Setenta e dois por cento no geral. Se você tirasse isso na prova real, passaria com folga.", "Aquí tienes los resultados del simulacro, Tomás. Setenta y dos por ciento en total. Si sacaras eso en el examen real, aprobarías holgadamente."],
  ["Tomás", "Really? But my Use of English score was terrible — only fifty-five.", "Sério? Mas a minha nota de Use of English foi péssima — só cinquenta e cinco.", "¿En serio? Pero mi nota de Use of English fue malísima: solo cincuenta y cinco."],
  ["Ms Okafor", "Had you read the instructions more carefully, you'd have scored much higher. You changed the key word in three transformations.", "Se você tivesse lido as instruções com mais atenção, teria tirado uma nota muito maior. Você mudou a palavra-chave em três transformações.", "Si hubieras leído las instrucciones con más atención, habrías sacado mucha más nota. Cambiaste la palabra clave en tres transformaciones."],
  ["Tomás", "I can't believe it. If I'd started practising earlier, I'd be more confident now.", "Não acredito. Se eu tivesse começado a praticar antes, estaria mais confiante agora.", "No me lo puedo creer. Si hubiera empezado a practicar antes, ahora tendría más confianza."],
  ["Ms Okafor", "But for that mistake, you'd have got over seventy in that paper too. Not only is your reading excellent, but your writing has improved enormously.", "Não fosse esse erro, você teria tirado mais de setenta nessa parte também. Não só a sua leitura está excelente, como a sua escrita melhorou muito.", "De no ser por ese error, también habrías sacado más de setenta en esa parte. No solo tu lectura es excelente, sino que tu escritura ha mejorado muchísimo."],
  ["Tomás", "So what should I focus on in the last three weeks?", "Então em que devo focar nas últimas três semanas?", "¿Y en qué debería centrarme en las últimas tres semanas?"],
  ["Ms Okafor", "Transformations and the open cloze. Do one practice test every two days, provided that you also rest at weekends.", "Transformações e open cloze. Faça um teste de prática a cada dois dias, desde que você também descanse nos fins de semana.", "Transformaciones y open cloze. Haz un test de práctica cada dos días, siempre que también descanses los fines de semana."],
  ["Tomás", "And should I find another difficult area?", "E se eu encontrar outra área difícil?", "¿Y si encuentro otra parte difícil?"],
 ],
 cena2=[
  ["Ms Okafor", "Should you have any questions, email me — unless it's after ten at night!", "Caso você tenha alguma dúvida, me mande um e-mail — a não ser que seja depois das dez da noite!", "Si tienes alguna duda, escríbeme, ¡a no ser que sea después de las diez de la noche!"],
  ["Tomás", "Never have I worked so hard for an exam. Only now do I realise how much I've learned.", "Nunca trabalhei tanto para uma prova. Só agora percebo o quanto aprendi.", "Nunca he trabajado tanto para un examen. Solo ahora me doy cuenta de lo mucho que he aprendido."],
  ["Ms Okafor", "Were I to give you one more piece of advice, it would be this: trust yourself.", "Se eu fosse te dar mais um conselho, seria este: confie em você.", "Si tuviera que darte un consejo más, sería este: confía en ti mismo."],
  ["Tomás", "No sooner had she said that than I felt much calmer.", "Mal ela disse isso e eu já me senti muito mais calmo.", "Nada más decirlo ella, me sentí mucho más tranquilo."],
 ],
 voc=[
  ["mock results", "resultados do simulado", "resultados del simulacro", "the marks from a practice exam"],
  ["overall", "no geral", "en total, en general", "in total"],
  ["comfortably", "com folga", "holgadamente", "easily, with a good margin"],
  ["score", "nota, pontuação; tirar (nota)", "nota; sacar (nota)", "the number of marks; get a mark"],
  ["had you read", "se você tivesse lido", "si hubieras leído", "if you had read (inversion)"],
  ["confident", "confiante", "seguro, con confianza", "sure of your abilities"],
  ["but for", "não fosse, se não fosse", "de no ser por", "without; if it were not for"],
  ["not only… but", "não só… como também", "no solo… sino", "used to add emphasis to two facts"],
  ["enormously", "enormemente", "enormemente", "very much"],
  ["focus on", "focar em", "centrarse en", "give attention to"],
  ["provided that", "desde que", "siempre que", "only if"],
  ["should you have", "caso você tenha", "si tienes", "if you have (formal)"],
  ["unless", "a não ser que", "a no ser que", "except if"],
  ["never have I", "nunca eu", "nunca he", "I have never (emphatic inversion)"],
  ["were I to", "se eu fosse", "si yo fuera a", "if I were to (formal)"],
  ["no sooner… than", "mal… e já", "nada más… cuando", "immediately after"],
 ],
 gram=dict(
  pt="<b>Condicionais</b><br>• 2ª: <i>If you got that in the exam, you'd pass.</i> · 3ª: <i>If you'd read…, you'd have scored…</i><br>• mista: <i>If I'd started earlier, I'd be more confident now.</i> (passado → presente)" + HR +
     "<b>Alternativas a if</b><br>• <i>unless · provided / providing that · as long as · supposing · otherwise · but for + substantivo</i><br>• <i>But for that mistake, you'd have got over seventy.</i>" + HR +
     "<b>Inversão condicional (formal)</b><br>• <i>Had you read…</i> (= If you had read) · <i>Should you have any questions…</i> (= If you have) · <i>Were I to give…</i> (= If I were to)" + HR +
     "<b>Inversão negativa (ênfase)</b><br>• <i>Never have I worked so hard. · Only now do I realise… · Not only is your reading excellent, but… · No sooner had she said that than…</i>",
  es="<b>Condicionales</b><br>• 2ª: <i>If you got that in the exam, you'd pass.</i> · 3ª: <i>If you'd read…, you'd have scored…</i><br>• mixta: <i>If I'd started earlier, I'd be more confident now.</i> (pasado → presente)" + HR +
     "<b>Alternativas a if</b><br>• <i>unless · provided / providing that · as long as · supposing · otherwise · but for + sustantivo</i><br>• <i>But for that mistake, you'd have got over seventy.</i>" + HR +
     "<b>Inversión condicional (formal)</b><br>• <i>Had you read…</i> (= If you had read) · <i>Should you have any questions…</i> (= If you have) · <i>Were I to give…</i> (= If I were to)" + HR +
     "<b>Inversión negativa (énfasis)</b><br>• <i>Never have I worked so hard. · Only now do I realise… · Not only is your reading excellent, but… · No sooner had she said that than…</i>",
  en="2nd, 3rd and mixed conditionals: <i>If I'd started earlier, I'd be more confident now.</i>" + HR +
     "<i>unless · provided that · as long as · supposing · otherwise · but for</i>" + HR +
     "<i>Had you read… · Should you have… · Were I to…</i>" + HR +
     "<i>Never have I… · Only now do I… · Not only is… but… · No sooner had… than…</i>",
 ),
 leitura=dict(
  tit="What mock exams are really for",
  texto="Many students dread mock exams. They take place under realistic conditions, often only weeks before the real test, and a disappointing result can feel like a prediction of failure. Experienced teachers, however, see mocks quite differently: not as a judgement, but as one of the most valuable learning opportunities of the whole course.\nThe first benefit is diagnostic. A full mock reveals strengths and weaknesses that are difficult to see in individual exercises. A candidate may perform well in reading practice at home but discover, under timed conditions, that they spend too long on the first text and rush the last one. Another may find that their writing is accurate but does not fully answer the task. Had these problems emerged in the real exam, they would have been costly; discovered in a mock, they can still be corrected.\nThe second benefit is familiarity. Candidates who have experienced the format, the timing and even the instructions of the exam feel more in control on the day. Small details, such as how long it takes to transfer answers to an answer sheet, can make a significant difference.\nThe third benefit concerns attitude. Students who interpret a poor mock result as evidence that they are not good enough are more likely to lose motivation. Those who treat it as information, asking what exactly went wrong and how it can be fixed, tend to improve rapidly. Research on learning consistently shows that mistakes made during practice, followed by feedback, are among the most powerful drivers of progress.\nFinally, teachers advise against doing too many mocks in the final weeks. Without time to analyse the results and work on specific areas, repeated full tests may increase anxiety without improving performance. One carefully reviewed mock is often worth more than five completed in a hurry.",
  perguntas=[
   ["How do experienced teachers see mock exams?", "as valuable learning opportunities", ["as valuable learning opportunities", "as predictions of failure", "as unnecessary"]],
   ["What is the diagnostic benefit of a mock?", "It reveals strengths and weaknesses.", ["It reveals strengths and weaknesses.", "It gives the real exam questions.", "It replaces the real exam."]],
   ["What small detail can make a difference?", "transferring answers to an answer sheet", ["transferring answers to an answer sheet", "the colour of the paper", "the room temperature"]],
   ["Which students tend to improve rapidly?", "those who treat a poor result as information", ["those who treat a poor result as information", "those who stop studying", "those who ignore feedback"]],
   ["What do teachers advise against in the final weeks?", "doing too many mocks", ["doing too many mocks", "resting", "reviewing results"]],
  ],
  glossario=[["diagnostic", "diagnóstico", "diagnóstico", "helping to identify problems"], ["emerge", "surgir, aparecer", "surgir", "become known"], ["costly", "custoso", "costoso", "causing a big loss"], ["driver", "motor, impulsionador", "motor, impulsor", "something that causes progress"], ["in a hurry", "com pressa", "con prisa", "too quickly"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um parágrafo (cerca de 130 palavras) refletindo sobre o resultado de um teste ou projeto e o que você faria diferente. Use pelo menos oito estruturas: condicionais mistas, alternativas a if e inversões.",
   es="Escribe un párrafo (unas 130 palabras) reflexionando sobre el resultado de una prueba o proyecto y qué harías de otra manera. Usa al menos ocho estructuras: condicionales mixtas, alternativas a if e inversiones.",
   en="Write a paragraph (about 130 words) reflecting on the result of a test or project and what you would do differently. Use at least eight structures: mixed conditionals, alternatives to if and inversions."),
  min=120, usar=["If I'd", "I'd be", "Had I", "But for", "Not only", "Never have I", "provided that", "Should"],
  modelo="My mock exam result was better than I expected, but it taught me a lot.\nIf I'd started practising key word transformations earlier, I'd be much more relaxed now. Had I read the instructions more carefully, I would not have changed the key word three times.\nBut for those silly mistakes, my Use of English score would have been almost twenty points higher.\nNot only did the mock show me my weaknesses, but it also showed me how much my writing has improved.\nNever have I received such detailed feedback on my work, and I am very grateful to my teacher.\nFor the next three weeks, I plan to do a practice test every two days, provided that I also rest at weekends.\nShould I still feel nervous on the day, I will simply remember how far I have come.",
  dicas=dict(pt="If I'd started… earlier, I'd be… now · Had I read…, I would not have… · But for those… mistakes, … would have been… · Not only did the mock show…, but it also… · Never have I received… · …provided that I also… · Should I still feel…, I will…", es="If I'd started… earlier, I'd be… now · Had I read…, I would not have… · But for those… mistakes, … would have been… · Not only did the mock show…, but it also… · Never have I received… · …provided that I also… · Should I still feel…, I will…", en="If I'd started… earlier, I'd be… now · Had I read…, I would not have… · But for those… mistakes, … would have been… · Not only did the mock show…, but it also… · Never have I received… · …provided that I also… · Should I still feel…, I will…"),
 ),
 ex=[
  ["Tomás got seventy-two per cent ___.", "overall", ["overall", "overalls", "all over"]],
  ["If you got that in the real exam, you'd pass ___.", "comfortably", ["comfortably", "comfortable", "comfort"]],
  ["Tomás's Use of English ___ was only fifty-five.", "score", ["score", "scare", "store"]],
  ["___ you read the instructions, you'd have scored higher.", "Had", ["Had", "Have", "If had"]],
  ["If I'd started earlier, I'd ___ more confident now.", "be", ["be", "have been", "being"]],
  ["___ for that mistake, you'd have got over seventy.", "But", ["But", "Except", "Without's"]],
  ["Not only ___ your reading excellent, but your writing has improved.", "is", ["is", "does", "has"]],
  ["Tomás's writing has improved ___.", "enormously", ["enormously", "enormous", "enormity"]],
  ["What should Tomás focus ___ in the last three weeks?", "on", ["on", "in", "at"]],
  ["Do one test every two days, ___ that you also rest at weekends.", "provided", ["provided", "provide", "providing's"]],
  ["___ you have any questions, email me.", "Should", ["Should", "Would", "Shall"]],
  ["Email me — ___ it's after ten at night!", "unless", ["unless", "if", "provided"]],
 ],
 ex2=[
  ["Never ___ I worked so hard for an exam.", "have", ["have", "had's", "did"]],
  ["Only now ___ I realise how much I've learned.", "do", ["do", "am", "have"]],
  ["___ I to give you one more piece of advice, it would be this.", "Were", ["Were", "Was", "Would"]],
  ["No sooner had she said that ___ I felt calmer.", "than", ["than", "then", "when"]],
  ["You'll pass as ___ as you practise the transformations.", "long", ["long", "soon", "far"]],
  ["Study hard; ___, you might fail the Use of English paper.", "otherwise", ["otherwise", "unless", "provided"]],
  ["___ you failed one paper, could you still get the certificate?", "Supposing", ["Supposing", "Suppose of", "Supposedly"]],
  ["If Tomás hadn't moved to Spain, he wouldn't ___ taking the exam now.", "be", ["be", "have", "been"]],
 ],
 falar=[
  ["Seventy-two per cent overall. If you got that in the real exam, you'd pass comfortably.", "Setenta e dois por cento no geral. Se você tirasse isso na prova real, passaria com folga.", "Setenta y dos por ciento en total. Si sacaras eso en el examen real, aprobarías holgadamente."],
  ["Had you read the instructions more carefully, you'd have scored much higher.", "Se você tivesse lido as instruções com mais atenção, teria tirado uma nota muito maior.", "Si hubieras leído las instrucciones con más atención, habrías sacado mucha más nota."],
  ["If I'd started practising earlier, I'd be more confident now.", "Se eu tivesse começado a praticar antes, estaria mais confiante agora.", "Si hubiera empezado a practicar antes, ahora tendría más confianza."],
  ["But for that mistake, you'd have got over seventy.", "Não fosse esse erro, você teria tirado mais de setenta.", "De no ser por ese error, habrías sacado más de setenta."],
  ["Not only is your reading excellent, but your writing has improved enormously.", "Não só a sua leitura está excelente, como a sua escrita melhorou muito.", "No solo tu lectura es excelente, sino que tu escritura ha mejorado muchísimo."],
  ["Do one practice test every two days, provided that you also rest at weekends.", "Faça um teste de prática a cada dois dias, desde que você também descanse nos fins de semana.", "Haz un test de práctica cada dos días, siempre que también descanses los fines de semana."],
  ["Should you have any questions, email me.", "Caso você tenha alguma dúvida, me mande um e-mail.", "Si tienes alguna duda, escríbeme."],
  ["Never have I worked so hard for an exam.", "Nunca trabalhei tanto para uma prova.", "Nunca he trabajado tanto para un examen."],
  ["Were I to give you one more piece of advice, it would be this: trust yourself.", "Se eu fosse te dar mais um conselho, seria este: confie em você.", "Si tuviera que darte un consejo más, sería este: confía en ti mismo."],
  ["No sooner had she said that than I felt much calmer.", "Mal ela disse isso e eu já me senti muito mais calmo.", "Nada más decirlo ella, me sentí mucho más tranquilo."],
 ],
 trans=[
  ["neg", "Tomás read the instructions carefully.", ["Tomás didn't read the instructions carefully.", "Tomás did not read the instructions carefully."]],
  ["perg", "Tomás's writing has improved.", ["Has Tomás's writing improved?"]],
  ["sujeito", "The student did well in the mock.", ["Most students did well in the mock."], "Most students"],
  ["corrigir", "Had Tomás read the instructions, he would scored higher.", ["Had Tomás read the instructions, he would have scored higher."]],
  ["corrigir", "If Tomás had started earlier, he would be have more confidence now.", ["If Tomás had started earlier, he would have more confidence now.", "If Tomás had started earlier, he would be more confident now."]],
  ["corrigir", "Never I have worked so hard for an exam as for the C1.", ["Never have I worked so hard for an exam as for the C1."]],
  ["corrigir", "But for the mistake, Tomás would get over seventy in the paper last month.", ["But for the mistake, Tomás would have got over seventy in the paper last month."]],
  ["completar", "(…os resultados do simulado) …the mock ___", ["results"]],
  ["completar", "(…as últimas três semanas) …the last three ___", ["weeks"]],
  ["completar", "(…a prova de Use of English) …the Use of English ___", ["paper"]],
 ],
))

L.append(dict(
 id=1592, tit="Quiz night: collocations, idioms and phrasal verbs revisited", pt="Revisão de vocabulário do C1: collocations (make a difference, take into account, bring about change, meet a deadline, raise awareness), expressões idiomáticas (a piece of cake, break the ice, on the same page, the last straw, cut corners, go the extra mile), phrasal verbs (come up with, put off, carry out, run out of, look into, stand out) e como guardar vocabulário em blocos — numa noite de quiz na biblioteca", es="Repaso de vocabulario del C1: colocaciones (make a difference, take into account, bring about change, meet a deadline, raise awareness), expresiones idiomáticas (a piece of cake, break the ice, on the same page, the last straw, cut corners, go the extra mile), phrasal verbs (come up with, put off, carry out, run out of, look into, stand out) y cómo aprender vocabulario en bloques, en una noche de concurso en la biblioteca", en="C1 vocabulary review: collocations (make a difference, take into account, bring about change, meet a deadline, raise awareness), idioms (a piece of cake, break the ice, on the same page, the last straw, cut corners, go the extra mile), phrasal verbs (come up with, put off, carry out, run out of, look into, stand out) and learning vocabulary in chunks — at a quiz night in the library",
 cenas=[dict(pt="A noite de quiz", es="La noche de concurso", en="The quiz night"), dict(pt="A rodada final", es="La ronda final", en="The final round")],
 dlg=[
  ["Mrs Larraona", "Welcome to the library's English quiz night! Two teams: Tomás and Leire against Iratxe and Xabier. Round one: collocations. Complete the phrase: \"make a…\"", "Bem-vindos à noite de quiz de inglês da biblioteca! Dois times: Tomás e Leire contra Iratxe e Xabier. Primeira rodada: collocations. Complete a expressão: \"make a…\"", "¡Bienvenidos a la noche de concurso de inglés de la biblioteca! Dos equipos: Tomás y Leire contra Iratxe y Xabier. Primera ronda: colocaciones. Completad la expresión: \"make a…\""],
  ["Leire", "\"Make a difference\"! Like Nekane's campaign did.", "\"Make a difference\"! Como a campanha da Nekane fez.", "¡\"Make a difference\"! Como hizo la campaña de Nekane."],
  ["Mrs Larraona", "Correct. Iratxe and Xabier: \"meet a…\"", "Correto. Iratxe e Xabier: \"meet a…\"", "Correcto. Iratxe y Xabier: \"meet a…\""],
  ["Xabier", "\"Meet a deadline\". We know that one too well!", "\"Meet a deadline\". Conhecemos essa bem demais!", "\"Meet a deadline\". ¡Esa la conocemos demasiado bien!"],
  ["Mrs Larraona", "Round two: idioms. What does it mean to \"break the ice\"?", "Segunda rodada: expressões idiomáticas. O que significa \"break the ice\"?", "Segunda ronda: expresiones idiomáticas. ¿Qué significa \"break the ice\"?"],
  ["Tomás", "To make people feel relaxed when they first meet — like the coffee and cakes at the language café.", "Fazer as pessoas se sentirem à vontade quando se conhecem — como o café e os bolos no café de idiomas.", "Hacer que la gente se relaje cuando se conoce: como el café y los pasteles del café de idiomas."],
  ["Iratxe", "And if a task is \"a piece of cake\", it's very easy. Unlike these questions!", "E se uma tarefa é \"a piece of cake\", ela é muito fácil. Ao contrário destas perguntas!", "Y si una tarea es \"a piece of cake\", es facilísima. ¡No como estas preguntas!"],
  ["Mrs Larraona", "Round three: phrasal verbs. Which phrasal verb means \"invent or think of an idea\"?", "Terceira rodada: phrasal verbs. Qual phrasal verb significa \"inventar ou ter uma ideia\"?", "Tercera ronda: phrasal verbs. ¿Qué phrasal verb significa \"inventar o idear algo\"?"],
 ],
 cena2=[
  ["Xabier", "\"Come up with\" — as in \"We came up with the idea for our app in a bar.\"", "\"Come up with\" — como em \"We came up with the idea for our app in a bar.\"", "\"Come up with\", como en \"We came up with the idea for our app in a bar.\""],
  ["Mrs Larraona", "Correct! It's a tie. Final question: what's \"the last straw\"?", "Correto! Empate. Pergunta final: o que é \"the last straw\"?", "¡Correcto! Empate. Pregunta final: ¿qué es \"the last straw\"?"],
  ["Tomás", "The final problem in a series that makes you lose your patience — like Leire's neighbour playing the drums at midnight!", "O último problema de uma série que faz você perder a paciência — como o vizinho da Leire tocando bateria à meia-noite!", "El último problema de una serie que te hace perder la paciencia, ¡como el vecino de Leire tocando la batería a medianoche!"],
  ["Mrs Larraona", "Tomás and Leire win! Your prize is a dictionary — though I suspect you won't need it much any more.", "Tomás e Leire vencem! O prêmio é um dicionário — embora eu desconfie que vocês não vão precisar muito dele mais.", "¡Ganan Tomás y Leire! El premio es un diccionario, aunque sospecho que ya no os hará mucha falta."],
 ],
 voc=[
  ["quiz night", "noite de quiz", "noche de concurso", "an evening event with a competition of questions"],
  ["round", "rodada", "ronda", "one part of a competition"],
  ["collocation", "colocação (combinação de palavras)", "colocación", "words that naturally go together"],
  ["make a difference", "fazer diferença", "marcar la diferencia", "have an important effect"],
  ["meet a deadline", "cumprir um prazo", "cumplir un plazo", "finish on time"],
  ["idiom", "expressão idiomática", "expresión idiomática", "a phrase whose meaning is not literal"],
  ["break the ice", "quebrar o gelo", "romper el hielo", "make people feel relaxed at first"],
  ["a piece of cake", "moleza", "pan comido", "something very easy"],
  ["come up with", "ter (uma ideia), inventar", "idear, ocurrirse", "think of an idea"],
  ["tie", "empate", "empate", "an equal result"],
  ["the last straw", "a gota d'água", "la gota que colma el vaso", "the final problem that makes you lose patience"],
  ["lose your patience", "perder a paciência", "perder la paciencia", "become annoyed"],
  ["prize", "prêmio", "premio", "something given to a winner"],
  ["suspect", "desconfiar, suspeitar", "sospechar", "think something is probably true"],
  ["chunk", "bloco (de palavras)", "bloque (de palabras)", "a group of words learned together"],
  ["go the extra mile", "fazer mais do que o necessário", "esforzarse al máximo", "make more effort than expected"],
 ],
 gram=dict(
  pt="<b>Collocations</b><br>• <i>make a difference · take into account · bring about change · meet / miss a deadline · raise awareness · draw conclusions · reach a decision · pay attention</i>" + HR +
     "<b>Expressões idiomáticas</b><br>• <i>a piece of cake · break the ice · be on the same page · the last straw · cut corners · go the extra mile · the tip of the iceberg</i>" + HR +
     "<b>Phrasal verbs</b><br>• <i>come up with · put off · carry out · run out of · look into · stand out · set up · turn down · bring about</i>" + HR +
     "<b>Aprender em blocos</b><br>• guarde a combinação inteira, não a palavra isolada: <i>meet a deadline</i>, não só <i>deadline</i><br>• anote um exemplo real: <i>We came up with the idea in a bar.</i>",
  es="<b>Colocaciones</b><br>• <i>make a difference · take into account · bring about change · meet / miss a deadline · raise awareness · draw conclusions · reach a decision · pay attention</i>" + HR +
     "<b>Expresiones idiomáticas</b><br>• <i>a piece of cake · break the ice · be on the same page · the last straw · cut corners · go the extra mile · the tip of the iceberg</i>" + HR +
     "<b>Phrasal verbs</b><br>• <i>come up with · put off · carry out · run out of · look into · stand out · set up · turn down · bring about</i>" + HR +
     "<b>Aprender en bloques</b><br>• guarda la combinación entera, no la palabra suelta: <i>meet a deadline</i>, no solo <i>deadline</i><br>• anota un ejemplo real: <i>We came up with the idea in a bar.</i>",
  en="<i>make a difference · take into account · meet a deadline · raise awareness · reach a decision</i>" + HR +
     "<i>a piece of cake · break the ice · on the same page · the last straw · go the extra mile</i>" + HR +
     "<i>come up with · put off · carry out · run out of · look into · stand out</i>" + HR +
     "Learn chunks with real examples",
 ),
 leitura=dict(
  tit="Why words come in packs",
  texto="For a long time, vocabulary was taught as a list of individual words, each with its own translation. Learners memorised \"deadline\", \"awareness\" and \"difference\" and then tried to combine them into sentences using grammar rules. The results were often grammatically correct but strangely unnatural: \"do a difference\", \"arrive at a deadline\", \"lift awareness\".\nResearch in corpus linguistics, the study of very large collections of real texts, has shown why this approach is limited. Native speakers do not build most of their sentences word by word. Instead, they rely heavily on ready-made combinations: collocations such as \"make a difference\" and \"meet a deadline\", phrasal verbs such as \"come up with\", fixed phrases such as \"as far as I'm concerned\" and idioms such as \"break the ice\". Some estimates suggest that such multi-word units make up a large proportion of everyday language.\nThis has important implications for advanced learners. Knowing many words is not enough; what distinguishes fluent, natural English is knowing how words typically combine. A learner who says \"I took a decision\" will be understood, but one who says \"I made a decision\" or \"I reached a decision\" sounds more natural. These differences are rarely explained by grammar rules and must be learned through exposure.\nTeachers therefore recommend learning vocabulary in chunks. Instead of recording a single word, learners can note the whole combination in which they found it, together with an example sentence. Reading and listening widely, and paying attention to which words appear together, gradually builds an intuitive sense of what sounds right.\nIdioms deserve special care. While they make speech colourful, they can sound odd if used too frequently or in the wrong register. A well-placed idiom shows confidence; a sentence crowded with them may sound like a textbook rather than a real person.",
  perguntas=[
   ["What was the problem with learning words in isolation?", "Combinations were often unnatural.", ["Combinations were often unnatural.", "Grammar was always wrong.", "Words were too long."]],
   ["What has corpus linguistics shown?", "Native speakers rely on ready-made combinations.", ["Native speakers rely on ready-made combinations.", "Native speakers build sentences word by word.", "Idioms are rare."]],
   ["Which sounds more natural?", "I made a decision", ["I made a decision", "I took a decision", "I did a decision"]],
   ["How do teachers recommend learning vocabulary?", "in chunks with example sentences", ["in chunks with example sentences", "as single words with translations", "only through grammar rules"]],
   ["What can happen if idioms are used too often?", "Speech may sound like a textbook.", ["Speech may sound like a textbook.", "Speech becomes more natural.", "Nobody notices."]],
  ],
  glossario=[["corpus", "corpus", "corpus", "a large collection of texts used for research"], ["ready-made", "pronto", "prefabricado, hecho", "already prepared"], ["multi-word unit", "unidade de várias palavras", "unidad pluriverbal", "a group of words used together"], ["intuitive", "intuitivo", "intuitivo", "based on feeling rather than rules"], ["crowded", "cheio, abarrotado", "abarrotado", "containing too many things"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um parágrafo (cerca de 130 palavras) sobre um projeto ou desafio de que você participou. Use pelo menos oito collocations, expressões idiomáticas e phrasal verbs revisados na lição, sem exagerar nas expressões idiomáticas.",
   es="Escribe un párrafo (unas 130 palabras) sobre un proyecto o reto en el que hayas participado. Usa al menos ocho colocaciones, expresiones idiomáticas y phrasal verbs repasados en la lección, sin abusar de las expresiones idiomáticas.",
   en="Write a paragraph (about 130 words) about a project or challenge you took part in. Use at least eight collocations, idioms and phrasal verbs reviewed in the lesson, without overusing idioms."),
  min=120, usar=["came up with", "make a difference", "carried out", "meet the deadline", "break the ice", "went the extra mile", "ran out of", "the last straw"],
  modelo="Last year, a group of students and I came up with the idea of a weekly conversation group for newcomers at the library. We wanted to make a difference in a small town where many new residents felt isolated.\nFirst, we carried out a short survey to find out what people needed. We had only a month before the summer, so we worked hard to meet the deadline.\nAt the first session, we used simple games to break the ice, and soon everyone was laughing.\nSeveral volunteers went the extra mile, bringing cakes and even offering lifts to people from nearby villages.\nThere were difficulties too. Twice we ran out of chairs, and when the heating broke in November, it was almost the last straw.\nBut the group survived, and it now meets every Thursday.",
  dicas=dict(pt="…came up with the idea of… · We wanted to make a difference… · First, we carried out… · …to meet the deadline · …to break the ice… · Several volunteers went the extra mile… · Twice we ran out of… · …it was almost the last straw", es="…came up with the idea of… · We wanted to make a difference… · First, we carried out… · …to meet the deadline · …to break the ice… · Several volunteers went the extra mile… · Twice we ran out of… · …it was almost the last straw", en="…came up with the idea of… · We wanted to make a difference… · First, we carried out… · …to meet the deadline · …to break the ice… · Several volunteers went the extra mile… · Twice we ran out of… · …it was almost the last straw"),
 ),
 ex=[
  ["Welcome to the library's English quiz ___!", "night", ["night", "knight", "nightly"]],
  ["___ one: collocations.", "Round", ["Round", "Around", "Rounds"]],
  ["Nekane's campaign made a ___.", "difference", ["difference", "different", "deference"]],
  ["Iratxe and Xabier know \"meet a ___\" too well.", "deadline", ["deadline", "headline", "dateline"]],
  ["What does it mean to \"break the ___\"?", "ice", ["ice", "eyes", "ace"]],
  ["If a task is a piece of ___, it's very easy.", "cake", ["cake", "pie's", "cook"]],
  ["Which phrasal verb means \"think of an idea\"? Come up ___.", "with", ["with", "for", "to"]],
  ["Xabier and Iratxe came ___ with the idea for their app in a bar.", "up", ["up", "out", "on"]],
  ["It's a ___.", "tie", ["tie", "tide", "tea"]],
  ["What's \"the last ___\"?", "straw", ["straw", "straw's", "stray"]],
  ["The last straw makes you lose your ___.", "patience", ["patience", "patients", "patient"]],
  ["The ___ is a dictionary.", "prize", ["prize", "price", "praise"]],
 ],
 ex2=[
  ["Mrs Larraona ___ they won't need it much any more.", "suspects", ["suspects", "expects", "respects"]],
  ["Learn vocabulary in ___, not single words.", "chunks", ["chunks", "chunk's", "chinks"]],
  ["Several volunteers went the extra ___.", "mile", ["mile", "mill", "mild"]],
  ["The students carried ___ a short survey.", "out", ["out", "on", "off"]],
  ["The language café ran out ___ chairs twice.", "of", ["of", "off", "from"]],
  ["Never cut ___ when you write a proposal.", "corners", ["corners", "coroners", "corns"]],
  ["Before we start, let's make sure we're all on the same ___.", "page", ["page", "pace", "paige"]],
  ["Tomás's cover letter really stood ___.", "out", ["out", "up", "off"]],
 ],
 falar=[
  ["Welcome to the library's English quiz night!", "Bem-vindos à noite de quiz de inglês da biblioteca!", "¡Bienvenidos a la noche de concurso de inglés de la biblioteca!"],
  ["Round one: collocations.", "Primeira rodada: collocations.", "Primera ronda: colocaciones."],
  ["\"Make a difference\" — like Nekane's campaign did.", "\"Make a difference\" — como a campanha da Nekane fez.", "\"Make a difference\", como hizo la campaña de Nekane."],
  ["\"Meet a deadline\". We know that one too well!", "\"Meet a deadline\". Conhecemos essa bem demais!", "\"Meet a deadline\". ¡Esa la conocemos demasiado bien!"],
  ["To break the ice is to make people feel relaxed when they first meet.", "Quebrar o gelo é fazer as pessoas se sentirem à vontade quando se conhecem.", "Romper el hielo es hacer que la gente se relaje cuando se conoce."],
  ["If a task is a piece of cake, it's very easy.", "Se uma tarefa é moleza, ela é muito fácil.", "Si una tarea es pan comido, es facilísima."],
  ["We came up with the idea for our app in a bar.", "Tivemos a ideia do nosso aplicativo num bar.", "Se nos ocurrió la idea de nuestra app en un bar."],
  ["It's a tie. Final question.", "Empate. Pergunta final.", "Empate. Pregunta final."],
  ["The last straw is the final problem that makes you lose your patience.", "A gota d'água é o último problema que faz você perder a paciência.", "La gota que colma el vaso es el último problema que te hace perder la paciencia."],
  ["Your prize is a dictionary.", "O prêmio de vocês é um dicionário.", "Vuestro premio es un diccionario."],
 ],
 trans=[
  ["neg", "Iratxe and Xabier won the quiz.", ["Iratxe and Xabier didn't win the quiz.", "Iratxe and Xabier did not win the quiz."]],
  ["perg", "Xabier came up with the idea in a bar.", ["Did Xabier come up with the idea in a bar?"]],
  ["sujeito", "The team answered every question.", ["Both teams answered every question."], "Both teams"],
  ["corrigir", "Nekane's campaign did a big difference in Irurtzun.", ["Nekane's campaign made a big difference in Irurtzun."]],
  ["corrigir", "Iratxe and Xabier always arrive their deadlines.", ["Iratxe and Xabier always meet their deadlines."]],
  ["corrigir", "Xabier came up the idea for the app in a bar.", ["Xabier came up with the idea for the app in a bar."]],
  ["corrigir", "The coffee helps to broke the ice at the language café.", ["The coffee helps to break the ice at the language café."]],
  ["completar", "(…a noite de quiz da biblioteca) …the library's quiz ___", ["night"]],
  ["completar", "(…a rodada final) …the final ___", ["round"]],
  ["completar", "(…o prêmio dos vencedores) …the winners' ___", ["prize"]],
 ],
))

L.append(dict(
 id=1593, tit="Founded in 2024, the café is said to have helped hundreds: passives, reporting and participle clauses revisited", pt="Revisão de gramática do C1 (2): a voz passiva em vários tempos (has been attended, is being expanded, will be opened), passiva impessoal de relato (It is said that… / The café is said to have…), causativo (have something done), orações participiais (Founded in 2024, … · Having moved here, … · Run by volunteers, …) e verbos de relato com seus padrões — numa notícia sobre o café de idiomas", es="Repaso de gramática del C1 (2): la voz pasiva en varios tiempos (has been attended, is being expanded, will be opened), pasiva impersonal de estilo indirecto (It is said that… / The café is said to have…), causativa (have something done), oraciones de participio (Founded in 2024, … · Having moved here, … · Run by volunteers, …) y verbos de estilo indirecto con sus patrones, en una noticia sobre el café de idiomas", en="C1 grammar review (2): the passive in various tenses (has been attended, is being expanded, will be opened), impersonal reporting passives (It is said that… / The café is said to have…), the causative (have something done), participle clauses (Founded in 2024, … · Having moved here, … · Run by volunteers, …) and reporting verbs with their patterns — in a news article about the language café",
 cenas=[dict(pt="A notícia para o jornal", es="La noticia para el periódico", en="The newspaper article"), dict(pt="A foto", es="La foto", en="The photo")],
 dlg=[
  ["Nekane", "Tomás, the Diario de Navarra wants a short article about the language café for its English supplement. Could you write it?", "Tomás, o Diario de Navarra quer um artigo curto sobre o café de idiomas para o suplemento em inglês. Você poderia escrever?", "Tomás, el Diario de Navarra quiere un artículo breve sobre el café de idiomas para su suplemento en inglés. ¿Podrías escribirlo?"],
  ["Tomás", "Of course. I'll start with a participle clause: \"Founded in 2024 by a group of volunteers, Irurtzun's language café has become a meeting point for newcomers.\"", "Claro. Vou começar com uma oração participial: \"Founded in 2024 by a group of volunteers, Irurtzun's language café has become a meeting point for newcomers.\"", "Claro. Empezaré con una oración de participio: \"Founded in 2024 by a group of volunteers, Irurtzun's language café has become a meeting point for newcomers.\""],
  ["Nekane", "Very journalistic! What next?", "Bem jornalístico! E depois?", "¡Muy periodístico! ¿Y luego?"],
  ["Tomás", "Some numbers in the passive: \"Since then, the sessions have been attended by more than four hundred people from thirty countries.\"", "Alguns números na passiva: \"Since then, the sessions have been attended by more than four hundred people from thirty countries.\"", "Algunas cifras en pasiva: \"Since then, the sessions have been attended by more than four hundred people from thirty countries.\""],
  ["Nekane", "Is that number exact? I'm not sure we counted everyone.", "Esse número é exato? Não tenho certeza de que contamos todo mundo.", "¿Esa cifra es exacta? No estoy segura de que contáramos a todos."],
  ["Tomás", "Then I'll use a reporting passive: \"The café is believed to have helped hundreds of residents improve their Spanish, Basque and English.\"", "Então vou usar uma passiva de relato: \"The café is believed to have helped hundreds of residents improve their Spanish, Basque and English.\"", "Entonces usaré una pasiva de estilo indirecto: \"The café is believed to have helped hundreds of residents improve their Spanish, Basque and English.\""],
  ["Nekane", "Clever. And the plans for next year?", "Esperto. E os planos para o ano que vem?", "Muy hábil. ¿Y los planes para el año que viene?"],
  ["Tomás", "\"The project is currently being expanded to three nearby villages, and a second weekly session will be launched in September.\"", "\"The project is currently being expanded to three nearby villages, and a second weekly session will be launched in September.\"", "\"The project is currently being expanded to three nearby villages, and a second weekly session will be launched in September.\""],
 ],
 cena2=[
  ["Nekane", "They want a photo too. Should we have one taken by a professional?", "Eles querem uma foto também. Devemos mandar tirar uma com um profissional?", "También quieren una foto. ¿Deberíamos encargarle una a un profesional?"],
  ["Tomás", "Patxi's daughter Ane is studying photography. Having seen her work, I'm sure she'd do a great job.", "A filha do Patxi, a Ane, estuda fotografia. Tendo visto o trabalho dela, tenho certeza de que ela faria um ótimo trabalho.", "Ane, la hija de Patxi, estudia fotografía. Después de ver su trabajo, estoy seguro de que lo haría genial."],
  ["Nekane", "Perfect. And quote me, please. I'd like to thank all the volunteers.", "Perfeito. E me cite, por favor. Gostaria de agradecer a todos os voluntários.", "Perfecto. Y cítame, por favor. Me gustaría dar las gracias a todos los voluntarios."],
  ["Tomás", "\"Speaking at Thursday's session, organiser Nekane Aranburu thanked the volunteers for giving up their evenings, and urged new residents to come along.\"", "\"Speaking at Thursday's session, organiser Nekane Aranburu thanked the volunteers for giving up their evenings, and urged new residents to come along.\"", "\"Speaking at Thursday's session, organiser Nekane Aranburu thanked the volunteers for giving up their evenings, and urged new residents to come along.\""],
 ],
 voc=[
  ["supplement", "suplemento", "suplemento", "an extra section of a newspaper"],
  ["participle clause", "oração participial", "oración de participio", "a clause starting with a participle"],
  ["founded", "fundado", "fundado", "started (an organisation)"],
  ["meeting point", "ponto de encontro", "punto de encuentro", "a place where people meet"],
  ["journalistic", "jornalístico", "periodístico", "in the style of newspapers"],
  ["session", "sessão, encontro", "sesión", "a period of time for an activity"],
  ["attended by", "frequentado por", "con la asistencia de", "with these people present"],
  ["reporting passive", "passiva de relato", "pasiva de estilo indirecto", "a structure like it is said that"],
  ["is believed to have", "acredita-se que tenha", "se cree que ha", "people believe that it has"],
  ["currently", "atualmente", "actualmente", "now"],
  ["be expanded", "ser ampliado", "ampliarse", "be made bigger"],
  ["be launched", "ser lançado", "ponerse en marcha", "be started"],
  ["have something taken", "mandar fazer algo (foto)", "encargar algo (foto)", "arrange for someone to do it"],
  ["having seen", "tendo visto", "después de ver", "after seeing"],
  ["quote", "citar", "citar", "repeat someone's words"],
  ["urge", "incentivar, instar", "animar, instar", "strongly encourage"],
 ],
 gram=dict(
  pt="<b>Passiva em vários tempos</b><br>• <i>have been attended · is being expanded · will be launched · was founded · had been planned</i>" + HR +
     "<b>Passiva de relato</b><br>• <i>It is said / believed that the café has helped…</i><br>• <i>The café is believed to have helped…</i> (passado) · <i>The café is said to be growing.</i> (presente contínuo)" + HR +
     "<b>Orações participiais e causativo</b><br>• <i>Founded in 2024, … · Run by volunteers, … · Having seen her work, … · Speaking at Thursday's session, …</i><br>• causativo: <i>have / get a photo taken · have the leaflet printed</i>" + HR +
     "<b>Verbos de relato</b><br>• <i>thanked the volunteers for giving up… · urged residents to come · insisted that… · admitted that… · promised to…</i>",
  es="<b>Pasiva en varios tiempos</b><br>• <i>have been attended · is being expanded · will be launched · was founded · had been planned</i>" + HR +
     "<b>Pasiva de estilo indirecto</b><br>• <i>It is said / believed that the café has helped…</i><br>• <i>The café is believed to have helped…</i> (pasado) · <i>The café is said to be growing.</i> (presente continuo)" + HR +
     "<b>Oraciones de participio y causativa</b><br>• <i>Founded in 2024, … · Run by volunteers, … · Having seen her work, … · Speaking at Thursday's session, …</i><br>• causativa: <i>have / get a photo taken · have the leaflet printed</i>" + HR +
     "<b>Verbos de estilo indirecto</b><br>• <i>thanked the volunteers for giving up… · urged residents to come · insisted that… · admitted that… · promised to…</i>",
  en="<i>have been attended · is being expanded · will be launched</i>" + HR +
     "<i>It is believed that… · The café is believed to have helped…</i>" + HR +
     "<i>Founded in 2024, … · Having seen her work, … · Speaking at…, …</i> · <i>have a photo taken</i>" + HR +
     "<i>thanked… for -ing · urged… to · insisted that…</i>",
 ),
 leitura=dict(
  tit="The grammar of the news",
  texto="Newspaper articles have a recognisable style, and much of it comes from a small set of grammatical structures used with remarkable frequency. Understanding these structures helps readers process news more efficiently and helps writers produce texts that sound professional.\nThe passive voice is one of the most characteristic features. News reports often focus on events and their consequences rather than on the people who caused them, either because those people are unknown, unimportant or obvious. \"The bridge was closed on Monday\" or \"Three people have been arrested\" place the event at the centre of the sentence. The passive also allows writers to begin with the most newsworthy information.\nReporting structures are equally common. Journalists frequently need to present information that has not been fully confirmed. Phrases such as \"it is believed that\", \"the minister is said to have\" or \"the company is thought to be\" allow them to report claims while signalling that the newspaper itself is not guaranteeing their accuracy. Careful readers learn to notice these signals and to distinguish between established facts and reported claims.\nParticiple clauses help journalists pack a great deal of information into a single sentence. An opening such as \"Founded in 1998, the charity…\" or \"Speaking at a press conference, the mayor…\" provides background efficiently, leaving the main clause free for the central news. Such clauses are less common in conversation but almost unavoidable in written reports.\nFinally, reporting verbs add precision. Journalists rarely write simply that someone \"said\" something; they report that people \"claimed\", \"admitted\", \"insisted\", \"urged\" or \"warned\". Each verb carries a slightly different meaning and may reveal the writer's interpretation of events. Readers who notice these choices are better equipped to read the news critically.",
  perguntas=[
   ["Why do news reports often use the passive?", "to focus on events rather than people", ["to focus on events rather than people", "to make sentences longer", "to hide all information"]],
   ["What do phrases like \"it is believed that\" signal?", "The newspaper is not guaranteeing accuracy.", ["The newspaper is not guaranteeing accuracy.", "The information is certain.", "The journalist is giving an opinion."]],
   ["What do participle clauses do in news writing?", "pack background information into one sentence", ["pack background information into one sentence", "replace the main clause", "make texts informal"]],
   ["Where are participle clauses less common?", "in conversation", ["in conversation", "in written reports", "in headlines only"]],
   ["What can reporting verbs reveal?", "the writer's interpretation of events", ["the writer's interpretation of events", "the reader's opinion", "the length of the article"]],
  ],
  glossario=[["characteristic", "característico", "característico", "typical"], ["newsworthy", "digno de notícia", "de interés periodístico", "interesting enough to be reported"], ["established fact", "fato comprovado", "hecho comprobado", "something proved to be true"], ["press conference", "coletiva de imprensa", "rueda de prensa", "a meeting where journalists ask questions"], ["equipped", "preparado", "preparado", "having the necessary skills"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva uma notícia curta (cerca de 130 palavras) sobre um projeto local (real ou inventado). Use pelo menos oito estruturas da lição: passiva em vários tempos, passiva de relato, orações participiais, causativo e verbos de relato.",
   es="Escribe una noticia breve (unas 130 palabras) sobre un proyecto local (real o inventado). Usa al menos ocho estructuras de la lección: pasiva en varios tiempos, pasiva de estilo indirecto, oraciones de participio, causativa y verbos de estilo indirecto.",
   en="Write a short news article (about 130 words) about a local project (real or invented). Use at least eight structures from the lesson: passives in various tenses, reporting passives, participle clauses, the causative and reporting verbs."),
  min=120, usar=["Founded in", "have been attended", "is believed to have", "is currently being", "will be launched", "had", "Speaking at", "urged"],
  modelo="Language café celebrates second anniversary\n\nFounded in 2024 by a group of volunteers, Irurtzun's language café has become one of the town's most popular meeting points.\nSince then, the weekly sessions have been attended by more than four hundred people from thirty countries. The café is believed to have helped hundreds of newcomers improve their Spanish, Basque and English.\nThe project is currently being expanded to three nearby villages, and a second weekly session will be launched in September.\nTo mark the anniversary, the organisers had a new information leaflet printed in five languages.\nSpeaking at Thursday's celebration, organiser Nekane Aranburu thanked the volunteers for giving up their evenings. She also urged new residents to come along, insisting that \"nobody needs to speak perfectly to join us\".",
  dicas=dict(pt="[Título] · Founded in… by…, … has become… · Since then, the… sessions have been attended by… · The café is believed to have helped… · The project is currently being expanded… · …will be launched in… · …had a new… leaflet printed… · Speaking at…, … thanked… for -ing… · She also urged… to…, insisting that…", es="[Título] · Founded in… by…, … has become… · Since then, the… sessions have been attended by… · The café is believed to have helped… · The project is currently being expanded… · …will be launched in… · …had a new… leaflet printed… · Speaking at…, … thanked… for -ing… · She also urged… to…, insisting that…", en="[Headline] · Founded in… by…, … has become… · Since then, the… sessions have been attended by… · The café is believed to have helped… · The project is currently being expanded… · …will be launched in… · …had a new… leaflet printed… · Speaking at…, … thanked… for -ing… · She also urged… to…, insisting that…"),
 ),
 ex=[
  ["The article is for the newspaper's English ___.", "supplement", ["supplement", "supply", "complement"]],
  ["___ in 2024, the café has become a meeting point.", "Founded", ["Founded", "Finding", "Found"]],
  ["…a meeting ___ for newcomers.", "point", ["point", "pint", "place's"]],
  ["Very ___!", "journalistic", ["journalistic", "journalist", "journal"]],
  ["The sessions have ___ attended by more than four hundred people.", "been", ["been", "being", "be"]],
  ["The café is believed to ___ helped hundreds of residents.", "have", ["have", "has", "having"]],
  ["The project is currently ___ expanded to three villages.", "being", ["being", "been", "be"]],
  ["A second weekly session ___ be launched in September.", "will", ["will", "is", "has"]],
  ["Should we have a photo ___ by a professional?", "taken", ["taken", "take", "took"]],
  ["___ seen her work, Tomás is sure she'd do a great job.", "Having", ["Having", "Have", "Had"]],
  ["Please ___ me in the article.", "quote", ["quote", "quota", "quiet"]],
  ["___ at Thursday's session, Nekane thanked the volunteers.", "Speaking", ["Speaking", "Spoken", "Speak"]],
 ],
 ex2=[
  ["Nekane thanked the volunteers ___ giving up their evenings.", "for", ["for", "of", "to"]],
  ["Nekane urged new residents ___ come along.", "to", ["to", "for", "that"]],
  ["It is ___ that the café has helped hundreds.", "believed", ["believed", "believing", "belief"]],
  ["___ by volunteers, the café costs almost nothing.", "Run", ["Run", "Running", "Ran"]],
  ["The organisers had the leaflet ___ in five languages.", "printed", ["printed", "print", "printing"]],
  ["The café ___ in 2024.", "was founded", ["was founded", "founded", "has founded"]],
  ["The café is ___ to be growing every month.", "said", ["said", "told", "saying"]],
  ["The project is ___ being expanded to three villages.", "currently", ["currently", "current", "actually's"]],
 ],
 falar=[
  ["Could you write a short article about the language café?", "Você poderia escrever um artigo curto sobre o café de idiomas?", "¿Podrías escribir un artículo breve sobre el café de idiomas?"],
  ["Founded in 2024, the café has become a meeting point for newcomers.", "Fundado em 2024, o café se tornou um ponto de encontro para recém-chegados.", "Fundado en 2024, el café se ha convertido en un punto de encuentro para los recién llegados."],
  ["The sessions have been attended by more than four hundred people.", "As sessões já foram frequentadas por mais de quatrocentas pessoas.", "A las sesiones han asistido más de cuatrocientas personas."],
  ["Is that number exact?", "Esse número é exato?", "¿Esa cifra es exacta?"],
  ["The café is believed to have helped hundreds of residents.", "Acredita-se que o café tenha ajudado centenas de moradores.", "Se cree que el café ha ayudado a cientos de vecinos."],
  ["The project is currently being expanded to three nearby villages.", "O projeto está sendo ampliado para três aldeias próximas.", "El proyecto se está ampliando a tres pueblos cercanos."],
  ["A second weekly session will be launched in September.", "Uma segunda sessão semanal será lançada em setembro.", "En septiembre se pondrá en marcha una segunda sesión semanal."],
  ["Should we have a photo taken by a professional?", "Devemos mandar tirar uma foto com um profissional?", "¿Deberíamos encargarle una foto a un profesional?"],
  ["Having seen her work, I'm sure she'd do a great job.", "Tendo visto o trabalho dela, tenho certeza de que ela faria um ótimo trabalho.", "Después de ver su trabajo, estoy seguro de que lo haría genial."],
  ["Nekane thanked the volunteers for giving up their evenings.", "A Nekane agradeceu aos voluntários por abrirem mão das suas noites.", "Nekane dio las gracias a los voluntarios por dedicar sus tardes."],
 ],
 trans=[
  ["neg", "The café was founded by the council.", ["The café wasn't founded by the council.", "The café was not founded by the council."]],
  ["perg", "The project is being expanded.", ["Is the project being expanded?"]],
  ["sujeito", "The session has been attended by many people.", ["The sessions have been attended by many people."], "The sessions"],
  ["corrigir", "Founding in 2024, the language café has become very popular.", ["Founded in 2024, the language café has become very popular."]],
  ["corrigir", "The café is believed to has helped hundreds of residents.", ["The café is believed to have helped hundreds of residents."]],
  ["corrigir", "Nekane thanked the volunteers for give up their evenings.", ["Nekane thanked the volunteers for giving up their evenings."]],
  ["corrigir", "The organisers had the leaflet print by a professional company.", ["The organisers had the leaflet printed by a professional company."]],
  ["completar", "(…o suplemento em inglês do jornal) …the newspaper's English ___", ["supplement"]],
  ["completar", "(…a segunda sessão semanal) …the second weekly ___", ["session"]],
  ["completar", "(…a filha do Patxi) …Patxi's ___", ["daughter"]],
 ],
))

L.append(dict(
 id=1594, tit="The aim of this report is to evaluate: writing a C1 report", pt="Revisão do relatório C1: título e objetivo (The aim of this report is to…), subtítulos claros, linguagem impessoal (It was found that…, The majority of participants…, According to the survey…), apresentação de dados (just over half, a significant minority, a third), avaliação equilibrada (While…, …, the main drawback was…) e recomendações (It is recommended that…, I would suggest that… be…) — um relatório para a Fundação sobre o projeto de integração rural", es="Repaso del informe C1: título y objetivo (The aim of this report is to…), subtítulos claros, lenguaje impersonal (It was found that…, The majority of participants…, According to the survey…), presentación de datos (just over half, a significant minority, a third), valoración equilibrada (While…, …, the main drawback was…) y recomendaciones (It is recommended that…, I would suggest that… be…), en un informe para la Fundación sobre el proyecto de integración rural", en="Reviewing the C1 report: title and aim (The aim of this report is to…), clear headings, impersonal language (It was found that…, The majority of participants…, According to the survey…), presenting data (just over half, a significant minority, a third), balanced evaluation (While…, …, the main drawback was…) and recommendations (It is recommended that…, I would suggest that… be…) — a report for the Foundation on the rural integration project",
 cenas=[dict(pt="O primeiro relatório na Fundação", es="El primer informe en la Fundación", en="The first report at the Foundation"), dict(pt="As recomendações", es="Las recomendaciones", en="The recommendations")],
 dlg=[
  ["Ms Iriarte", "Tomás, I'd like you to write a report on the pilot of our rural integration project for the board. Can you have it ready by Friday?", "Tomás, eu gostaria que você escrevesse um relatório sobre o piloto do nosso projeto de integração rural para a diretoria. Consegue ter pronto até sexta?", "Tomás, me gustaría que escribieras un informe sobre el piloto de nuestro proyecto de integración rural para el patronato. ¿Lo puedes tener listo el viernes?"],
  ["Tomás", "Certainly. How long should it be?", "Claro. Qual deve ser o tamanho?", "Por supuesto. ¿Qué extensión debe tener?"],
  ["Ms Iriarte", "Two pages at most. The board members are busy, so make it easy to scan.", "Duas páginas no máximo. Os membros da diretoria são ocupados, então faça algo fácil de passar os olhos.", "Dos páginas como máximo. Los miembros del patronato están muy ocupados, así que hazlo fácil de leer por encima."],
  ["Tomás", "Then I'll use clear headings: Introduction, Participation, Strengths, Weaknesses and Recommendations.", "Então vou usar subtítulos claros: Introdução, Participação, Pontos fortes, Pontos fracos e Recomendações.", "Entonces usaré subtítulos claros: Introducción, Participación, Puntos fuertes, Puntos débiles y Recomendaciones."],
  ["Ms Iriarte", "Good. And the survey results?", "Ótimo. E os resultados da pesquisa?", "Bien. ¿Y los resultados de la encuesta?"],
  ["Tomás", "Just over half of the families said they felt more integrated after six months, and a significant minority had found jobs through the mentors.", "Pouco mais da metade das famílias disse que se sentia mais integrada depois de seis meses, e uma minoria significativa tinha encontrado emprego por meio dos mentores.", "Algo más de la mitad de las familias dijo sentirse más integrada al cabo de seis meses, y una minoría significativa había encontrado trabajo a través de los mentores."],
  ["Ms Iriarte", "Excellent. Was there anything negative?", "Excelente. Houve algo negativo?", "Excelente. ¿Hubo algo negativo?"],
  ["Tomás", "Yes. While most participants valued the mentors, the main drawback was transport — about a third couldn't attend the group activities in Pamplona.", "Sim. Embora a maioria dos participantes tenha valorizado os mentores, o principal ponto negativo foi o transporte — cerca de um terço não conseguiu participar das atividades em grupo em Pamplona.", "Sí. Aunque la mayoría de los participantes valoró a los mentores, el principal inconveniente fue el transporte: alrededor de un tercio no pudo asistir a las actividades de grupo en Pamplona."],
 ],
 cena2=[
  ["Ms Iriarte", "What will you recommend?", "O que você vai recomendar?", "¿Qué vas a recomendar?"],
  ["Tomás", "\"It is recommended that group activities be held in the villages themselves, and that the mentor scheme be extended to all twelve participating municipalities.\"", "\"It is recommended that group activities be held in the villages themselves, and that the mentor scheme be extended to all twelve participating municipalities.\"", "\"It is recommended that group activities be held in the villages themselves, and that the mentor scheme be extended to all twelve participating municipalities.\""],
  ["Ms Iriarte", "The subjunctive! Very formal. The board will be impressed.", "O subjuntivo! Muito formal. A diretoria vai ficar impressionada.", "¡El subjuntivo! Muy formal. Al patronato le va a impresionar."],
  ["Tomás", "I learned it at a tenants' meeting, believe it or not!", "Aprendi numa reunião de inquilinos, acredite se quiser!", "¡Lo aprendí en una reunión de inquilinos, aunque no te lo creas!"],
 ],
 voc=[
  ["pilot", "piloto, projeto-piloto", "piloto, prueba piloto", "a small trial of a project"],
  ["board", "diretoria, conselho", "patronato, consejo", "the group that controls an organisation"],
  ["at most", "no máximo", "como máximo", "not more than"],
  ["scan", "passar os olhos", "leer por encima", "read quickly for information"],
  ["heading", "subtítulo", "subtítulo", "a title for a section"],
  ["strengths", "pontos fortes", "puntos fuertes", "positive aspects"],
  ["weaknesses", "pontos fracos", "puntos débiles", "negative aspects"],
  ["survey results", "resultados da pesquisa", "resultados de la encuesta", "the answers from a questionnaire"],
  ["just over half", "pouco mais da metade", "algo más de la mitad", "slightly more than 50%"],
  ["significant minority", "minoria significativa", "minoría significativa", "a small but important group"],
  ["drawback", "desvantagem, ponto negativo", "inconveniente", "a disadvantage"],
  ["a third", "um terço", "un tercio", "33%"],
  ["it is recommended that", "recomenda-se que", "se recomienda que", "a formal way to give advice"],
  ["scheme", "programa, esquema", "programa", "an organised plan"],
  ["municipality", "município", "municipio", "a town or district with its own government"],
  ["believe it or not", "acredite se quiser", "aunque no te lo creas", "this is surprising but true"],
 ],
 gram=dict(
  pt="<b>Estrutura</b><br>• título · <i>Introduction</i> (The aim of this report is to evaluate…) · subtítulos por tema · <i>Recommendations</i><br>• curto, fácil de passar os olhos" + HR +
     "<b>Linguagem impessoal</b><br>• <i>It was found that… · According to the survey, … · The majority of participants stated that… · Participants reported…</i>" + HR +
     "<b>Dados</b><br>• <i>just over / under half · a significant minority · roughly a third · the vast majority · only a handful</i>" + HR +
     "<b>Avaliar e recomendar</b><br>• <i>While most participants valued…, the main drawback was… · On the whole, …</i><br>• <i>It is recommended that group activities be held… · I would suggest that the scheme be extended…</i> (subjuntivo)",
  es="<b>Estructura</b><br>• título · <i>Introduction</i> (The aim of this report is to evaluate…) · subtítulos por tema · <i>Recommendations</i><br>• breve, fácil de leer por encima" + HR +
     "<b>Lenguaje impersonal</b><br>• <i>It was found that… · According to the survey, … · The majority of participants stated that… · Participants reported…</i>" + HR +
     "<b>Datos</b><br>• <i>just over / under half · a significant minority · roughly a third · the vast majority · only a handful</i>" + HR +
     "<b>Valorar y recomendar</b><br>• <i>While most participants valued…, the main drawback was… · On the whole, …</i><br>• <i>It is recommended that group activities be held… · I would suggest that the scheme be extended…</i> (subjuntivo)",
  en="Title · Introduction (aim) · headings · Recommendations" + HR +
     "<i>It was found that… · According to the survey… · The majority of participants stated…</i>" + HR +
     "<i>just over half · a significant minority · roughly a third</i>" + HR +
     "<i>While…, the main drawback was… · It is recommended that… be…</i>",
 ),
 leitura=dict(
  tit="Reports that get read",
  texto="Organisations produce reports constantly: evaluations of projects, summaries of surveys, analyses of problems and progress updates for funders. Many of these documents are long, carefully researched and almost entirely unread. The reason is rarely the quality of the research; it is usually the way the report is written and presented.\nThe readers of most professional reports are busy decision-makers. They need to understand quickly what was examined, what was found and what should happen next. A report that hides its main conclusions on page nine, or that presents data without explaining its significance, forces them to do work that the writer should have done.\nEffective reports therefore begin with a clear statement of purpose and, often, a short summary of the main findings. Headings divide the content into logical sections, allowing readers to go directly to the information they need. Within each section, the most important point usually comes first, followed by supporting details.\nData should be presented selectively and interpreted. Rather than listing every percentage from a survey, a good report highlights the figures that matter and explains what they mean: \"Just over half of participants reported feeling more integrated, suggesting that the programme had a positive but limited effect.\" Approximate expressions such as \"a significant minority\" or \"roughly a third\" can make figures easier to absorb.\nA balanced evaluation is also essential. Reports that present only successes may be viewed with suspicion, while honest acknowledgement of weaknesses increases credibility and helps organisations improve. Finally, recommendations should be specific, realistic and clearly linked to the findings. Vague suggestions such as \"improvements should be made\" offer little guidance; concrete proposals, such as holding activities in villages rather than in the city, give decision-makers something they can act on.",
  perguntas=[
   ["Why are many reports unread?", "because of the way they are written and presented", ["because of the way they are written and presented", "because the research is poor", "because they are too short"]],
   ["Who are the readers of most professional reports?", "busy decision-makers", ["busy decision-makers", "students", "journalists"]],
   ["What do headings allow readers to do?", "go directly to the information they need", ["go directly to the information they need", "read more slowly", "skip the conclusions"]],
   ["How should data be presented?", "selectively and with interpretation", ["selectively and with interpretation", "every percentage listed", "without explanation"]],
   ["What makes recommendations useful?", "being specific, realistic and linked to findings", ["being specific, realistic and linked to findings", "being vague", "being very long"]],
  ],
  glossario=[["funder", "financiador", "financiador", "an organisation that gives money for a project"], ["significance", "importância, significado", "importancia", "the meaning or importance"], ["absorb", "assimilar", "asimilar", "take in and understand"], ["suspicion", "desconfiança", "desconfianza", "a feeling of not trusting"], ["act on", "agir com base em", "actuar en consecuencia", "do something because of"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um relatório curto (cerca de 130 palavras) avaliando um projeto, curso ou serviço (real ou inventado). Use título, subtítulos, linguagem impessoal, dados aproximados, uma avaliação equilibrada e recomendações com o subjuntivo formal.",
   es="Escribe un informe breve (unas 130 palabras) que valore un proyecto, curso o servicio (real o inventado). Usa título, subtítulos, lenguaje impersonal, datos aproximados, una valoración equilibrada y recomendaciones con el subjuntivo formal.",
   en="Write a short report (about 130 words) evaluating a project, course or service (real or invented). Use a title, headings, impersonal language, approximate data, a balanced evaluation and recommendations with the formal subjunctive."),
  min=120, usar=["The aim of this report is to", "According to the survey", "just over half", "a significant minority", "While", "the main drawback", "It is recommended that", "be extended"],
  modelo="Rural Integration Project: Pilot Evaluation\n\nIntroduction\nThe aim of this report is to evaluate the six-month pilot of the rural integration project and to make recommendations for its future.\n\nFindings\nAccording to the survey completed by forty-two families, just over half felt more integrated after six months. In addition, a significant minority had found work through their mentors.\nWhile most participants valued the mentor scheme highly, the main drawback was transport: roughly a third were unable to attend group activities in Pamplona.\n\nRecommendations\nIt is recommended that group activities be held in the villages themselves. It is also recommended that the mentor scheme be extended to all twelve participating municipalities, and that a volunteer transport service be considered for families without cars.",
  dicas=dict(pt="[Título] · Introduction · The aim of this report is to evaluate… · Findings · According to the survey completed by…, just over half… · …a significant minority… · While most participants valued…, the main drawback was… · Recommendations · It is recommended that… be held… · …be extended to…", es="[Título] · Introduction · The aim of this report is to evaluate… · Findings · According to the survey completed by…, just over half… · …a significant minority… · While most participants valued…, the main drawback was… · Recommendations · It is recommended that… be held… · …be extended to…", en="[Title] · Introduction · The aim of this report is to evaluate… · Findings · According to the survey completed by…, just over half… · …a significant minority… · While most participants valued…, the main drawback was… · Recommendations · It is recommended that… be held… · …be extended to…"),
 ),
 ex=[
  ["Tomás will write a report on the ___ of the project.", "pilot", ["pilot", "plot", "pillow"]],
  ["The report is for the ___.", "board", ["board", "bored", "broad"]],
  ["Two pages at ___.", "most", ["most", "more", "least"]],
  ["Make it easy to ___.", "scan", ["scan", "scam", "skin"]],
  ["Tomás will use clear ___.", "headings", ["headings", "headlines'", "heads"]],
  ["Strengths and ___.", "weaknesses", ["weaknesses", "weekends", "witnesses"]],
  ["And the survey ___?", "results", ["results", "resorts", "insults"]],
  ["Just ___ half of the families felt more integrated.", "over", ["over", "above's", "upper"]],
  ["A significant ___ had found jobs.", "minority", ["minority", "majority", "minor"]],
  ["The main ___ was transport.", "drawback", ["drawback", "backdraw", "drawer"]],
  ["About a ___ couldn't attend the activities.", "third", ["third", "three", "thirst"]],
  ["It is recommended that group activities ___ held in the villages.", "be", ["be", "are", "will be"]],
 ],
 ex2=[
  ["The mentor ___ should be extended.", "scheme", ["scheme", "schema", "scream"]],
  ["…to all twelve participating ___.", "municipalities", ["municipalities", "municipal", "multiplicities"]],
  ["Tomás learned it at a tenants' meeting, believe it or ___!", "not", ["not", "no", "never"]],
  ["The ___ of this report is to evaluate the pilot.", "aim", ["aim", "am", "arm"]],
  ["___ to the survey, most families valued the mentors.", "According", ["According", "Accordingly", "Accord"]],
  ["It ___ found that transport was the main problem.", "was", ["was", "were", "has"]],
  ["___ most participants valued the mentors, transport was a problem.", "While", ["While", "Whereby", "During"]],
  ["Tomás would suggest that the scheme ___ extended.", "be", ["be", "is", "was"]],
 ],
 falar=[
  ["I'd like you to write a report on the pilot for the board.", "Eu gostaria que você escrevesse um relatório sobre o piloto para a diretoria.", "Me gustaría que escribieras un informe sobre el piloto para el patronato."],
  ["Two pages at most.", "Duas páginas no máximo.", "Dos páginas como máximo."],
  ["The board members are busy, so make it easy to scan.", "Os membros da diretoria são ocupados, então faça algo fácil de passar os olhos.", "Los miembros del patronato están muy ocupados, así que hazlo fácil de leer por encima."],
  ["I'll use clear headings.", "Vou usar subtítulos claros.", "Usaré subtítulos claros."],
  ["Just over half of the families said they felt more integrated.", "Pouco mais da metade das famílias disse que se sentia mais integrada.", "Algo más de la mitad de las familias dijo sentirse más integrada."],
  ["A significant minority had found jobs through the mentors.", "Uma minoria significativa tinha encontrado emprego por meio dos mentores.", "Una minoría significativa había encontrado trabajo a través de los mentores."],
  ["The main drawback was transport.", "O principal ponto negativo foi o transporte.", "El principal inconveniente fue el transporte."],
  ["About a third couldn't attend the group activities.", "Cerca de um terço não conseguiu participar das atividades em grupo.", "Alrededor de un tercio no pudo asistir a las actividades de grupo."],
  ["It is recommended that group activities be held in the villages themselves.", "Recomenda-se que as atividades em grupo sejam realizadas nas próprias aldeias.", "Se recomienda que las actividades de grupo se celebren en los propios pueblos."],
  ["I learned it at a tenants' meeting, believe it or not!", "Aprendi numa reunião de inquilinos, acredite se quiser!", "¡Lo aprendí en una reunión de inquilinos, aunque no te lo creas!"],
 ],
 trans=[
  ["neg", "Transport was easy for all the families.", ["Transport wasn't easy for all the families.", "Transport was not easy for all the families."]],
  ["perg", "The report will be ready by Friday.", ["Will the report be ready by Friday?"]],
  ["sujeito", "The family felt more integrated.", ["Just over half of the families felt more integrated."], "Just over half of the families"],
  ["corrigir", "It is recommended that the activities are held in the villages.", ["It is recommended that the activities be held in the villages.", "It is recommended that the activities should be held in the villages."]],
  ["corrigir", "Just over the half of the families felt more integrated.", ["Just over half of the families felt more integrated."]],
  ["corrigir", "The main backdraw of the pilot was transport.", ["The main drawback of the pilot was transport."]],
  ["corrigir", "The report should be two pages at least, not more.", ["The report should be two pages at most, not more."]],
  ["completar", "(…o piloto do projeto rural) …the ___ of the rural project", ["pilot"]],
  ["completar", "(…os membros da diretoria) …the board ___", ["members"]],
  ["completar", "(…o programa de mentores) …the mentor ___", ["scheme"]],
 ],
))

L.append(dict(
 id=1595, tit="Arguably, to a large extent, the former and the latter: cohesion and hedging revisited", pt="Revisão de coesão e de linguagem cautelosa no C1: conectores de contraste, causa, adição e conclusão (nevertheless, notwithstanding, consequently, hence, furthermore, on balance), referência (the former / the latter, this approach, such measures, these findings), substituição para evitar repetição, e hedging (arguably, to a large extent, tend to, it would appear that, there is some evidence that, may well) — editando o ensaio da Leire", es="Repaso de la cohesión y del lenguaje prudente en el C1: conectores de contraste, causa, adición y conclusión (nevertheless, notwithstanding, consequently, hence, furthermore, on balance), referencia (the former / the latter, this approach, such measures, these findings), sustitución para evitar repeticiones, y hedging (arguably, to a large extent, tend to, it would appear that, there is some evidence that, may well), editando el ensayo de Leire", en="Reviewing cohesion and hedging at C1: linkers of contrast, cause, addition and conclusion (nevertheless, notwithstanding, consequently, hence, furthermore, on balance), reference (the former / the latter, this approach, such measures, these findings), substitution to avoid repetition, and hedging (arguably, to a large extent, tend to, it would appear that, there is some evidence that, may well) — editing Leire's essay",
 cenas=[dict(pt="O ensaio da Leire", es="El ensayo de Leire", en="Leire's essay"), dict(pt="Suavizando as certezas", es="Matizando las certezas", en="Softening the claims")],
 dlg=[
  ["Leire", "Tomás, could you read my practice essay? Ms Okafor said it's repetitive and \"too certain\". I don't know what she means.", "Tomás, você poderia ler o meu ensaio de prática? A Ms Okafor disse que está repetitivo e \"certo demais\". Não sei o que ela quis dizer.", "Tomás, ¿podrías leer mi ensayo de práctica? Ms Okafor dice que es repetitivo y \"demasiado seguro\". No sé qué quiere decir."],
  ["Tomás", "Let's see. \"Working from home saves time. Working from home is good for families. Working from home is the future.\" I see — you repeat \"working from home\" three times.", "Vamos ver. \"Working from home saves time. Working from home is good for families. Working from home is the future.\" Entendi — você repete \"working from home\" três vezes.", "A ver. \"Working from home saves time. Working from home is good for families. Working from home is the future.\" Ya veo: repites \"working from home\" tres veces."],
  ["Leire", "How can I avoid that?", "Como posso evitar isso?", "¿Cómo puedo evitarlo?"],
  ["Tomás", "Use reference words: \"Working from home saves time. Furthermore, this arrangement benefits families. Such flexibility may well shape the future of work.\"", "Use palavras de referência: \"Working from home saves time. Furthermore, this arrangement benefits families. Such flexibility may well shape the future of work.\"", "Usa palabras de referencia: \"Working from home saves time. Furthermore, this arrangement benefits families. Such flexibility may well shape the future of work.\""],
  ["Leire", "Much better! And here I compare offices and homes in two paragraphs. How do I refer back to them?", "Muito melhor! E aqui eu comparo escritórios e casas em dois parágrafos. Como faço para me referir a eles de novo?", "¡Mucho mejor! Y aquí comparo oficinas y casas en dos párrafos. ¿Cómo hago para referirme a ellos otra vez?"],
  ["Tomás", "\"The former encourages teamwork, whereas the latter offers greater flexibility.\" \"The former\" is the first, \"the latter\" is the second.", "\"The former encourages teamwork, whereas the latter offers greater flexibility.\" \"The former\" é o primeiro, \"the latter\" é o segundo.", "\"The former encourages teamwork, whereas the latter offers greater flexibility.\" \"The former\" es el primero y \"the latter\", el segundo."],
  ["Leire", "And what about \"too certain\"?", "E o \"certo demais\"?", "¿Y lo de \"demasiado seguro\"?"],
  ["Tomás", "You wrote: \"Remote workers are always more productive.\" That's a very strong claim. Can you prove \"always\"?", "Você escreveu: \"Remote workers are always more productive.\" Essa é uma afirmação muito forte. Você consegue provar o \"sempre\"?", "Has escrito: \"Remote workers are always more productive.\" Es una afirmación muy rotunda. ¿Puedes demostrar ese \"siempre\"?"],
 ],
 cena2=[
  ["Leire", "Not really. So how should I write it?", "Na verdade não. Então como devo escrever?", "La verdad es que no. ¿Entonces cómo lo escribo?"],
  ["Tomás", "Hedge it: \"There is some evidence that remote workers tend to be more productive, although this may depend on the type of job.\"", "Suavize: \"There is some evidence that remote workers tend to be more productive, although this may depend on the type of job.\"", "Matízalo: \"There is some evidence that remote workers tend to be more productive, although this may depend on the type of job.\""],
  ["Leire", "And my conclusion: \"So working from home is better.\"", "E a minha conclusão: \"So working from home is better.\"", "¿Y mi conclusión: \"So working from home is better\"?"],
  ["Tomás", "Try: \"On balance, it would appear that a combination of the two is, arguably, the most effective approach.\" Consequently, Ms Okafor will be much happier!", "Tente: \"On balance, it would appear that a combination of the two is, arguably, the most effective approach.\" Consequentemente, a Ms Okafor vai ficar muito mais satisfeita!", "Prueba: \"On balance, it would appear that a combination of the two is, arguably, the most effective approach.\" ¡En consecuencia, Ms Okafor estará mucho más contenta!"],
 ],
 voc=[
  ["practice essay", "ensaio de prática", "ensayo de práctica", "an essay written to practise"],
  ["repetitive", "repetitivo", "repetitivo", "saying the same thing many times"],
  ["avoid", "evitar", "evitar", "not do something"],
  ["reference word", "palavra de referência", "palabra de referencia", "a word like this or such that refers back"],
  ["furthermore", "além disso", "además", "in addition (formal)"],
  ["arrangement", "arranjo, modalidade", "modalidad, sistema", "a plan or way of organising something"],
  ["such", "tal, esse", "tal", "of this kind"],
  ["refer back to", "remeter a", "referirse a", "mention again something said before"],
  ["the former", "o primeiro (de dois)", "el primero (de dos)", "the first of two things mentioned"],
  ["the latter", "o segundo (de dois)", "el segundo (de dos)", "the second of two things mentioned"],
  ["claim", "afirmação", "afirmación", "a statement that may not be proved"],
  ["hedge", "suavizar, ser cauteloso", "matizar", "make a statement less certain"],
  ["tend to", "tender a", "tender a", "usually do"],
  ["on balance", "pesando tudo", "en conjunto, a fin de cuentas", "after considering everything"],
  ["it would appear that", "ao que parece", "al parecer", "it seems that (cautious)"],
  ["consequently", "consequentemente", "en consecuencia", "as a result"],
 ],
 gram=dict(
  pt="<b>Conectores</b><br>• contraste: <i>nevertheless · nonetheless · notwithstanding · whereas</i> · causa / resultado: <i>consequently · hence · thus · owing to</i><br>• adição: <i>furthermore · moreover · in addition</i> · conclusão: <i>on balance · all things considered · in conclusion</i>" + HR +
     "<b>Referência e substituição</b><br>• <i>this arrangement · such flexibility · these findings · the former… the latter…</i><br>• evite repetir o mesmo substantivo: use sinônimos e pronomes" + HR +
     "<b>Hedging (cautela)</b><br>• <i>arguably · to a large extent · tend to · may well · it would appear that · there is some evidence that · in many cases</i><br>• evite absolutos sem prova: <i>always, never, everyone, all</i>" + HR +
     "<b>Exemplo</b><br>• <i>Remote workers are always more productive.</i> → <i>There is some evidence that remote workers tend to be more productive.</i>",
  es="<b>Conectores</b><br>• contraste: <i>nevertheless · nonetheless · notwithstanding · whereas</i> · causa / resultado: <i>consequently · hence · thus · owing to</i><br>• adición: <i>furthermore · moreover · in addition</i> · conclusión: <i>on balance · all things considered · in conclusion</i>" + HR +
     "<b>Referencia y sustitución</b><br>• <i>this arrangement · such flexibility · these findings · the former… the latter…</i><br>• evita repetir el mismo sustantivo: usa sinónimos y pronombres" + HR +
     "<b>Hedging (cautela)</b><br>• <i>arguably · to a large extent · tend to · may well · it would appear that · there is some evidence that · in many cases</i><br>• evita los absolutos sin pruebas: <i>always, never, everyone, all</i>" + HR +
     "<b>Ejemplo</b><br>• <i>Remote workers are always more productive.</i> → <i>There is some evidence that remote workers tend to be more productive.</i>",
  en="<i>nevertheless · notwithstanding · consequently · hence · furthermore · on balance</i>" + HR +
     "<i>this arrangement · such flexibility · the former… the latter…</i>" + HR +
     "<i>arguably · to a large extent · tend to · may well · it would appear that · there is some evidence that</i>" + HR +
     "Avoid unsupported absolutes: <i>always, never, everyone</i>",
 ),
 leitura=dict(
  tit="Confident but careful: the voice of good academic writing",
  texto="Advanced writers face an apparent contradiction. On the one hand, they are expected to express clear opinions and argue persuasively. On the other, they are expected to be cautious, acknowledging uncertainty and avoiding claims they cannot support. The most effective writers manage to be both confident and careful, and they achieve this largely through two sets of linguistic tools: cohesive devices and hedging.\nCohesive devices are the words and phrases that connect ideas across sentences and paragraphs. Linkers such as \"consequently\", \"nevertheless\" and \"furthermore\" signal the logical relationship between ideas, while reference words such as \"this approach\", \"such measures\" or \"the latter\" link new sentences to what has gone before without repeating the same nouns. A text with strong cohesion reads smoothly; one without it feels like a list of disconnected statements.\nHowever, cohesive devices can be overused. Beginning every sentence with a formal linker makes writing heavy and mechanical, and using \"moreover\" or \"hence\" where the connection is not logically appropriate confuses readers. The aim is not to include as many linkers as possible but to choose the right one when the relationship between ideas needs to be made explicit.\nHedging serves a different purpose. Expressions such as \"arguably\", \"tend to\", \"it would appear that\" and \"there is some evidence that\" allow writers to present claims at the appropriate level of certainty. This is not a sign of weakness. In academic and professional contexts, overconfident claims damage credibility, because careful readers immediately ask what evidence supports them.\nAgain, balance is essential. A text in which every sentence is hedged may seem evasive or uncertain. Skilled writers hedge where the evidence is genuinely limited and state facts directly where it is strong. The result is a voice that readers trust: confident about what is known, honest about what is not.",
  perguntas=[
   ["What apparent contradiction do advanced writers face?", "being persuasive yet cautious", ["being persuasive yet cautious", "writing quickly yet slowly", "being formal yet informal"]],
   ["What do reference words do?", "link sentences without repeating nouns", ["link sentences without repeating nouns", "add new topics", "replace linkers completely"]],
   ["What happens when linkers are overused?", "Writing becomes heavy and mechanical.", ["Writing becomes heavy and mechanical.", "Writing becomes clearer.", "Nothing changes."]],
   ["Why do overconfident claims damage credibility?", "Readers ask what evidence supports them.", ["Readers ask what evidence supports them.", "They are too short.", "They are too polite."]],
   ["What can happen if every sentence is hedged?", "The text may seem evasive or uncertain.", ["The text may seem evasive or uncertain.", "The text becomes more convincing.", "The text becomes shorter."]],
  ],
  glossario=[["contradiction", "contradição", "contradicción", "two things that seem opposite"], ["cohesive device", "elemento coesivo", "mecanismo de cohesión", "a word that connects parts of a text"], ["explicit", "explícito", "explícito", "clearly stated"], ["overconfident", "confiante demais", "demasiado seguro", "too sure"], ["evasive", "evasivo", "evasivo", "avoiding giving a clear answer"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Reescreva e amplie (cerca de 130 palavras) um parágrafo de ensaio sobre trabalho remoto ou estudo online, evitando repetições com palavras de referência, usando conectores adequados e suavizando afirmações fortes.",
   es="Reescribe y amplía (unas 130 palabras) un párrafo de ensayo sobre el teletrabajo o el estudio en línea, evitando repeticiones con palabras de referencia, usando conectores adecuados y matizando las afirmaciones rotundas.",
   en="Rewrite and expand (about 130 words) an essay paragraph about remote work or online study, avoiding repetition with reference words, using appropriate linkers and hedging strong claims."),
  min=120, usar=["Furthermore", "this arrangement", "Such", "the former", "the latter", "There is some evidence that", "tend to", "On balance"],
  modelo="Working from home can save employees a considerable amount of time, since there is no need to commute. Furthermore, this arrangement allows many parents to spend more time with their children. Such flexibility has arguably become one of the most valued benefits of modern employment.\nOffices and homes, however, offer different advantages. The former encourages teamwork and spontaneous conversation, whereas the latter provides greater concentration and fewer interruptions.\nThere is some evidence that remote workers tend to be more productive, although this may well depend on the type of job and the individual. Nevertheless, a significant number of employees report feeling isolated after long periods at home.\nOn balance, it would appear that a combination of the two is the most effective approach for both employers and staff.",
  dicas=dict(pt="…can save… · Furthermore, this arrangement allows… · Such flexibility has arguably become… · …however, offer different advantages · The former…, whereas the latter… · There is some evidence that… tend to… · …may well depend on… · Nevertheless, … · On balance, it would appear that…", es="…can save… · Furthermore, this arrangement allows… · Such flexibility has arguably become… · …however, offer different advantages · The former…, whereas the latter… · There is some evidence that… tend to… · …may well depend on… · Nevertheless, … · On balance, it would appear that…", en="…can save… · Furthermore, this arrangement allows… · Such flexibility has arguably become… · …however, offer different advantages · The former…, whereas the latter… · There is some evidence that… tend to… · …may well depend on… · Nevertheless, … · On balance, it would appear that…"),
 ),
 ex=[
  ["Leire's ___ essay is about working from home.", "practice", ["practice", "practise's", "practical"]],
  ["Ms Okafor said it's ___.", "repetitive", ["repetitive", "repetition", "repeated's"]],
  ["How can Leire ___ that?", "avoid", ["avoid", "avoidance", "void"]],
  ["Use ___ words to avoid repetition.", "reference", ["reference", "referee", "preference"]],
  ["___, this arrangement benefits families.", "Furthermore", ["Furthermore", "Whereas", "Unless"]],
  ["Furthermore, this ___ benefits families.", "arrangement", ["arrangement", "argument", "arraignment"]],
  ["___ flexibility may well shape the future of work.", "Such", ["Such", "So", "Same"]],
  ["The ___ encourages teamwork, whereas the latter offers flexibility.", "former", ["former", "farmer", "formal"]],
  ["The former encourages teamwork, whereas the ___ offers flexibility.", "latter", ["latter", "later", "letter"]],
  ["\"Always more productive\" is a very strong ___.", "claim", ["claim", "clam", "climb"]],
  ["___ it: \"There is some evidence that…\"", "Hedge", ["Hedge", "Edge", "Hedgehog's"]],
  ["Remote workers ___ to be more productive.", "tend", ["tend", "tent", "intend"]],
 ],
 ex2=[
  ["On ___, a combination of the two is best.", "balance", ["balance", "balanced", "ballad"]],
  ["It would ___ that a combination is the most effective approach.", "appear", ["appear", "appeal", "apparent"]],
  ["___, Ms Okafor will be much happier!", "Consequently", ["Consequently", "Consequent", "Subsequently's"]],
  ["Working from home is, ___, the future of work.", "arguably", ["arguably", "arguable", "argument"]],
  ["Remote work saves time; ___, some workers feel isolated.", "nevertheless", ["nevertheless", "furthermore", "consequently"]],
  ["Commuting takes two hours; ___, many prefer to work from home.", "hence", ["hence", "whereas", "notwithstanding"]],
  ["This may ___ depend on the type of job.", "well", ["well", "good", "much"]],
  ["___ the benefits, remote work has drawbacks too.", "Notwithstanding", ["Notwithstanding", "Nevertheless", "Whereas"]],
 ],
 falar=[
  ["Ms Okafor said my essay is repetitive and too certain.", "A Ms Okafor disse que o meu ensaio está repetitivo e certo demais.", "Ms Okafor dice que mi ensayo es repetitivo y demasiado seguro."],
  ["You repeat \"working from home\" three times.", "Você repete \"working from home\" três vezes.", "Repites \"working from home\" tres veces."],
  ["Furthermore, this arrangement benefits families.", "Além disso, essa modalidade beneficia as famílias.", "Además, esta modalidad beneficia a las familias."],
  ["Such flexibility may well shape the future of work.", "Tal flexibilidade pode muito bem moldar o futuro do trabalho.", "Tal flexibilidad bien podría definir el futuro del trabajo."],
  ["The former encourages teamwork, whereas the latter offers greater flexibility.", "O primeiro incentiva o trabalho em equipe, enquanto o segundo oferece mais flexibilidade.", "La primera fomenta el trabajo en equipo, mientras que la segunda ofrece más flexibilidad."],
  ["That's a very strong claim. Can you prove \"always\"?", "Essa é uma afirmação muito forte. Você consegue provar o \"sempre\"?", "Es una afirmación muy rotunda. ¿Puedes demostrar ese \"siempre\"?"],
  ["There is some evidence that remote workers tend to be more productive.", "Há algumas evidências de que quem trabalha remotamente tende a ser mais produtivo.", "Hay indicios de que los teletrabajadores tienden a ser más productivos."],
  ["This may depend on the type of job.", "Isso pode depender do tipo de trabalho.", "Esto puede depender del tipo de trabajo."],
  ["On balance, it would appear that a combination of the two is the most effective approach.", "Pesando tudo, ao que parece uma combinação dos dois é a abordagem mais eficaz.", "En conjunto, al parecer una combinación de ambos es el enfoque más eficaz."],
  ["Consequently, Ms Okafor will be much happier!", "Consequentemente, a Ms Okafor vai ficar muito mais satisfeita!", "¡En consecuencia, Ms Okafor estará mucho más contenta!"],
 ],
 trans=[
  ["neg", "Leire's essay avoids repetition.", ["Leire's essay doesn't avoid repetition.", "Leire's essay does not avoid repetition."]],
  ["perg", "Remote workers tend to be more productive.", ["Do remote workers tend to be more productive?"]],
  ["sujeito", "The remote worker feels isolated.", ["Some remote workers feel isolated."], "Some remote workers"],
  ["corrigir", "Offices and homes differ: the first encourages teamwork, the latest offers flexibility.", ["Offices and homes differ: the former encourages teamwork, the latter offers flexibility."]],
  ["corrigir", "There is some evidence that remote workers tends to be more productive.", ["There is some evidence that remote workers tend to be more productive."]],
  ["corrigir", "In balance, a combination of the two is the most effective approach.", ["On balance, a combination of the two is the most effective approach."]],
  ["corrigir", "It would appear what a combination of the two is the best approach.", ["It would appear that a combination of the two is the best approach."]],
  ["completar", "(…o ensaio de prática da Leire) …Leire's practice ___", ["essay"]],
  ["completar", "(…o futuro do trabalho) …the future of ___", ["work"]],
  ["completar", "(…o tipo de emprego) …the type of ___", ["job"]],
 ],
))

ES = {
 "…os resultados do simulado": "…los resultados del simulacro",
 "…as últimas três semanas": "…las últimas tres semanas",
 "…a prova de Use of English": "…la prueba de Use of English",
 "…a noite de quiz da biblioteca": "…la noche de concurso de la biblioteca",
 "…a rodada final": "…la ronda final",
 "…o prêmio dos vencedores": "…el premio de los ganadores",
 "…o suplemento em inglês do jornal": "…el suplemento en inglés del periódico",
 "…a segunda sessão semanal": "…la segunda sesión semanal",
 "…a filha do Patxi": "…la hija de Patxi",
 "…o piloto do projeto rural": "…el piloto del proyecto rural",
 "…os membros da diretoria": "…los miembros del patronato",
 "…o programa de mentores": "…el programa de mentores",
 "…o ensaio de prática da Leire": "…el ensayo de práctica de Leire",
 "…o futuro do trabalho": "…el futuro del trabajo",
 "…o tipo de emprego": "…el tipo de empleo",
}

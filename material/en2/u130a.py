# Evans Languages — inglês v2 · C1 · Unidade 130 "Leitura e escrita: o ensaio C1" · lições 1291–1295
L = []
HR = '<hr class="gram-sep">'

L.append(dict(
 id=1291, tit="Read the task twice: understanding a C1 essay question", pt="Entender a tarefa do ensaio C1: palavras de instrução (discuss, evaluate, assess, justify, compare, to what extent), escolher dois de três pontos, usar as opiniões dadas sem copiá-las, registro formal, contagem de palavras (220–260), e vocabulário de exames (task, prompt, word limit, register, paraphrase)", es="Entender la tarea del ensayo C1: palabras de instrucción (discuss, evaluate, assess, justify, compare, to what extent), elegir dos de tres puntos, usar las opiniones dadas sin copiarlas, registro formal, número de palabras (220–260), y vocabulario de exámenes (task, prompt, word limit, register, paraphrase)", en="Understanding the C1 essay task: instruction words (discuss, evaluate, assess, justify, compare, to what extent), choosing two of three points, using the given opinions without copying them, formal register, word count (220–260), and exam vocabulary (task, prompt, word limit, register, paraphrase)",
 cenas=[dict(pt="A preparação para o exame", es="La preparación del examen", en="Exam preparation"), dict(pt="O erro clássico", es="El error clásico", en="The classic mistake")],
 dlg=[
  ["Leire", "Amaia, I'm taking the C1 Advanced exam in June. The essay is what worries me most.", "Amaia, vou fazer o exame C1 Advanced em junho. O ensaio é o que mais me preocupa.", "Amaia, me presento al examen C1 Advanced en junio. Lo que más me preocupa es el ensayo."],
  ["Amaia", "Then let's start at the beginning. Before you write a single word, read the task at least twice.", "Então vamos começar do início. Antes de escrever uma única palavra, leia a tarefa pelo menos duas vezes.", "Entonces empecemos por el principio. Antes de escribir una sola palabra, lee la tarea al menos dos veces."],
  ["Leire", "Here's a sample: \"Your class has attended a panel discussion on ways to reduce traffic in cities.\"", "Aqui está um exemplo: \"Your class has attended a panel discussion on ways to reduce traffic in cities.\"", "Aquí tengo un ejemplo: \"Your class has attended a panel discussion on ways to reduce traffic in cities.\""],
  ["Amaia", "Good. What are you asked to do?", "Bom. O que pedem que você faça?", "Bien. ¿Qué te piden que hagas?"],
  ["Leire", "Discuss two of the three methods and decide which is more effective, giving reasons.", "Discutir dois dos três métodos e decidir qual é mais eficaz, dando razões.", "Comentar dos de los tres métodos y decidir cuál es más eficaz, razonando la respuesta."],
  ["Amaia", "Exactly. Many candidates lose marks because they discuss all three, or forget to say which is more effective.", "Exatamente. Muitos candidatos perdem pontos porque discutem os três, ou esquecem de dizer qual é mais eficaz.", "Exacto. Muchos candidatos pierden puntos porque comentan los tres, o se olvidan de decir cuál es más eficaz."],
  ["Leire", "And the opinions from the discussion? Can I copy them?", "E as opiniões da discussão? Posso copiá-las?", "¿Y las opiniones del debate? ¿Puedo copiarlas?"],
  ["Amaia", "You can use them, but you must paraphrase them in your own words. Copying shows the examiner nothing.", "Você pode usá-las, mas precisa parafraseá-las com as suas próprias palavras. Copiar não mostra nada ao examinador.", "Puedes usarlas, pero tienes que parafrasearlas con tus propias palabras. Copiar no le demuestra nada al examinador."],
 ],
 cena2=[
  ["Leire", "My last practice essay was four hundred words. Is that a problem?", "O meu último ensaio de treino tinha quatrocentas palavras. Isso é um problema?", "Mi último ensayo de práctica tenía cuatrocientas palabras. ¿Es un problema?"],
  ["Amaia", "Yes! The word limit is two hundred and twenty to two hundred and sixty. Longer essays usually contain more mistakes.", "Sim! O limite é de duzentas e vinte a duzentas e sessenta palavras. Ensaios mais longos costumam ter mais erros.", "¡Sí! El límite es de doscientas veinte a doscientas sesenta palabras. Los ensayos más largos suelen tener más errores."],
  ["Leire", "And the register? Can I use contractions like \"don't\" and \"it's\"?", "E o registro? Posso usar contrações como \"don't\" e \"it's\"?", "¿Y el registro? ¿Puedo usar contracciones como \"don't\" e \"it's\"?"],
  ["Amaia", "Avoid them. An essay is formal. Write \"do not\" and \"it is\" — and no slang whatsoever.", "Evite. Um ensaio é formal. Escreva \"do not\" e \"it is\" — e nada de gíria.", "Evítalas. Un ensayo es formal. Escribe \"do not\" e \"it is\", y nada de jerga."],
 ],
 voc=[
  ["essay", "ensaio, redação", "ensayo, redacción", "a piece of formal writing on a topic"],
  ["task", "tarefa", "tarea", "what you are asked to do"],
  ["sample", "exemplo, amostra", "ejemplo, muestra", "an example"],
  ["panel discussion", "mesa-redonda", "mesa redonda", "a discussion between several experts"],
  ["effective", "eficaz", "eficaz", "producing the desired result"],
  ["candidate", "candidato", "candidato", "a person taking an exam"],
  ["lose marks", "perder pontos", "perder puntos", "get a lower score"],
  ["paraphrase", "parafrasear", "parafrasear", "express the same idea in different words"],
  ["examiner", "examinador", "examinador", "a person who marks an exam"],
  ["practice essay", "ensaio de treino", "ensayo de práctica", "an essay written to prepare"],
  ["word limit", "limite de palavras", "límite de palabras", "the number of words allowed"],
  ["register", "registro", "registro", "the level of formality"],
  ["contraction", "contração", "contracción", "a short form like don't"],
  ["slang", "gíria", "jerga", "very informal language"],
  ["evaluate", "avaliar", "evaluar", "judge the value of"],
  ["justify", "justificar", "justificar", "give reasons for"],
 ],
 gram=dict(
  pt="<b>Palavras de instrução</b><br>• <i>discuss</i> (examinar vários aspectos) · <i>evaluate / assess</i> (julgar o valor) · <i>compare</i> (semelhanças e diferenças)<br>• <i>to what extent…?</i> (até que ponto — resposta graduada) · <i>justify / give reasons</i> (explicar o porquê)" + HR +
     "<b>A tarefa C1 Advanced</b><br>• Texto de entrada: uma situação + <b>três</b> pontos + opiniões curtas<br>• Você escolhe <b>dois</b> pontos e diz qual é mais importante / eficaz, <b>com razões</b><br>• 220–260 palavras · registro formal" + HR +
     "<b>Usar as opiniões dadas</b><br>• Não copie: <i>\"Cars should be banned!\"</i> → <i>Some argue that private vehicles should be prohibited altogether.</i><br>• Parafrasear mostra vocabulário e gramática" + HR +
     "<b>Registro formal</b><br>• Sem contrações: <i>do not, it is, cannot</i><br>• Sem gírias nem expressões muito informais: ✘ <i>loads of, kids, stuff</i> → <i>a great deal of, children, things / issues</i>",
  es="<b>Palabras de instrucción</b><br>• <i>discuss</i> (examinar varios aspectos) · <i>evaluate / assess</i> (valorar) · <i>compare</i> (semejanzas y diferencias)<br>• <i>to what extent…?</i> (hasta qué punto — respuesta matizada) · <i>justify / give reasons</i> (explicar por qué)" + HR +
     "<b>La tarea del C1 Advanced</b><br>• Texto de entrada: una situación + <b>tres</b> puntos + opiniones breves<br>• Eliges <b>dos</b> puntos y dices cuál es más importante / eficaz, <b>razonando</b><br>• 220–260 palabras · registro formal" + HR +
     "<b>Usar las opiniones dadas</b><br>• No copies: <i>\"Cars should be banned!\"</i> → <i>Some argue that private vehicles should be prohibited altogether.</i><br>• Parafrasear demuestra vocabulario y gramática" + HR +
     "<b>Registro formal</b><br>• Sin contracciones: <i>do not, it is, cannot</i><br>• Sin jerga ni expresiones muy informales: ✘ <i>loads of, kids, stuff</i> → <i>a great deal of, children, things / issues</i>",
  en="<i>discuss · evaluate · assess · compare · to what extent · justify</i>" + HR +
     "Three points → choose <b>two</b> → say which is more important, with reasons · 220–260 words" + HR +
     "Paraphrase the given opinions; never copy them" + HR +
     "No contractions · no slang: <i>a great deal of, children, issues</i>",
 ),
 leitura=dict(
  tit="Why good writers fail the essay",
  texto="Every year, examiners mark thousands of essays written by candidates who are clearly capable of producing excellent English. Yet many of these candidates receive disappointing scores. The reason, examiners say, is rarely a lack of language. Far more often, it is a failure to answer the question that was actually asked.\nThe most common problem is incomplete task achievement. In the C1 Advanced essay, candidates are typically given three possible points and asked to discuss two of them, explaining which is more important or more effective. A surprising number discuss all three, which leaves too little space for depth, or discuss two without ever stating which they consider more important. Both errors are penalised, however impressive the vocabulary may be.\nA second problem is the misuse of the opinions provided in the task. These short quotations are intended to help candidates generate ideas, not to be copied word for word. Examiners give no credit for language that has been lifted directly from the question paper; what they want to see is evidence that candidates can express similar ideas in their own words.\nThird, many candidates write far too much. Under time pressure, longer essays tend to contain more errors, weaker organisation and a greater risk of repetition. A well-structured essay of 240 words will almost always score higher than a rambling one of 400.\nFinally, register matters. An essay is a formal piece of writing. Contractions, slang and excessively emotional language create a poor impression, even when the argument itself is strong.\nThe advice from examiners is therefore simple: before you start writing, read the task carefully, underline exactly what you must do, and plan your answer. Five minutes of planning can be worth more than fifty additional words.",
  perguntas=[
   ["What is the main reason good writers get disappointing scores?", "They fail to answer the question asked.", ["They fail to answer the question asked.", "Their grammar is weak.", "They write too slowly."]],
   ["What happens if candidates discuss all three points?", "There is too little space for depth.", ["There is too little space for depth.", "They get extra marks.", "Nothing changes."]],
   ["How should candidates use the opinions in the task?", "to generate ideas, expressed in their own words", ["to generate ideas, expressed in their own words", "by copying them exactly", "by ignoring them completely"]],
   ["Why do longer essays often score lower?", "They contain more errors and weaker organisation.", ["They contain more errors and weaker organisation.", "Examiners stop reading.", "They are always off topic."]],
   ["What do examiners recommend before writing?", "reading the task carefully and planning", ["reading the task carefully and planning", "writing as fast as possible", "learning a model essay by heart"]],
  ],
  glossario=[["task achievement", "cumprimento da tarefa", "cumplimiento de la tarea", "how fully you do what was asked"], ["penalise", "penalizar", "penalizar", "punish by reducing marks"], ["lift", "copiar, tirar de", "copiar literalmente", "copy directly from a source"], ["rambling", "prolixo, divagante", "farragoso, divagante", "long and badly organised"], ["underline", "sublinhar", "subrayar", "draw a line under"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Leia esta tarefa e escreva uma análise (cerca de 120 palavras) explicando o que ela pede, quais dois pontos você escolheria e por quê, e como parafrasearia uma das opiniões: \"Your class has watched a documentary about how to encourage young people to read more. Methods: libraries in schools, reading apps, book clubs. Opinions: 'Phones have killed reading.' 'Teenagers read more than ever — just not books.'\"",
   es="Lee esta tarea y escribe un análisis (unas 120 palabras) explicando qué pide, qué dos puntos elegirías y por qué, y cómo parafrasearías una de las opiniones: \"Your class has watched a documentary about how to encourage young people to read more. Methods: libraries in schools, reading apps, book clubs. Opinions: 'Phones have killed reading.' 'Teenagers read more than ever — just not books.'\"",
   en="Read this task and write an analysis (about 120 words) explaining what it asks for, which two points you would choose and why, and how you would paraphrase one of the opinions: \"Your class has watched a documentary about how to encourage young people to read more. Methods: libraries in schools, reading apps, book clubs. Opinions: 'Phones have killed reading.' 'Teenagers read more than ever — just not books.'\""),
  min=110, usar=["The task asks me to", "two of the three", "more effective", "I would choose", "because", "paraphrase", "in my own words", "formal register"],
  modelo="The task asks me to discuss two of the three methods for encouraging young people to read, and to decide which one is more effective, giving reasons for my choice.\nI would choose reading apps and book clubs, because I have personal experience of both and can give concrete examples. I think book clubs are more effective, because they turn reading into a social activity rather than a lonely one.\nI would not copy the opinions, but I would paraphrase one of them in my own words. For example, \"Phones have killed reading\" could become \"Some people believe that smartphones have seriously reduced the time young people spend reading.\"\nFinally, I would keep a formal register, avoid contractions and stay within the word limit.",
  dicas=dict(pt="The task asks me to discuss two of the three… and to decide which one is more effective… · I would choose… and…, because… · I think… are more effective, because… · I would not copy the opinions, but I would paraphrase one of them in my own words · For example, \"…\" could become \"…\" · Finally, I would keep a formal register…", es="The task asks me to discuss two of the three… and to decide which one is more effective… · I would choose… and…, because… · I think… are more effective, because… · I would not copy the opinions, but I would paraphrase one of them in my own words · For example, \"…\" could become \"…\" · Finally, I would keep a formal register…", en="The task asks me to discuss two of the three… and to decide which one is more effective… · I would choose… and…, because… · I think… are more effective, because… · I would not copy the opinions, but I would paraphrase one of them in my own words · For example, \"…\" could become \"…\" · Finally, I would keep a formal register…"),
 ),
 ex=[
  ["I'm taking the C1 Advanced exam in June. The ___ is what worries me most.", "essay", ["essay", "easy", "assay"]],
  ["Before you write a single word, read the ___ at least twice.", "task", ["task", "test", "talk"]],
  ["Here's a ___.", "sample", ["sample", "simple", "symbol"]],
  ["Your class has attended a ___ discussion.", "panel", ["panel", "panic", "pencil"]],
  ["…and decide which is more ___, giving reasons.", "effective", ["effective", "affective", "efficient of"]],
  ["Many ___ lose marks because they discuss all three.", "candidates", ["candidates", "candles", "candidacies"]],
  ["Many candidates lose ___ because they discuss all three.", "marks", ["marks", "notes", "points of"]],
  ["You must ___ them in your own words.", "paraphrase", ["paraphrase", "paragraph", "parachute"]],
  ["Copying shows the ___ nothing.", "examiner", ["examiner", "examinee", "example"]],
  ["The word ___ is two hundred and twenty to two hundred and sixty.", "limit", ["limit", "limits of", "length"]],
  ["And the ___? Can I use contractions?", "register", ["register", "registry", "resister"]],
  ["Write \"do not\" and \"it is\" — and no ___ whatsoever.", "slang", ["slang", "slant", "sling"]],
 ],
 ex2=[
  ["\"To what ___ do you agree?\" asks for a graded answer.", "extent", ["extent", "extend", "intent"]],
  ["You must ___ your choice with clear reasons.", "justify", ["justify", "justice", "just"]],
  ["The essay asks you to ___ the advantages of each method.", "evaluate", ["evaluate", "evacuate", "evolution"]],
  ["\"Don't\" is a ___ of \"do not\".", "contraction", ["contraction", "contradiction", "construction"]],
  ["Amaia wrote a ___ essay every Sunday before her exam.", "practice", ["practice", "practise of", "practical"]],
  ["Examiners give no credit for language ___ from the question.", "lifted", ["lifted", "lift", "lifting"]],
  ["A ___ essay of 400 words usually scores lower.", "rambling", ["rambling", "rumbling", "rambled"]],
  ["___ exactly what you must do in the task.", "Underline", ["Underline", "Underlie", "Undermine"]],
 ],
 falar=[
  ["The essay is what worries me most.", "O ensaio é o que mais me preocupa.", "Lo que más me preocupa es el ensayo."],
  ["Before you write a single word, read the task at least twice.", "Antes de escrever uma única palavra, leia a tarefa pelo menos duas vezes.", "Antes de escribir una sola palabra, lee la tarea al menos dos veces."],
  ["What are you asked to do?", "O que pedem que você faça?", "¿Qué te piden que hagas?"],
  ["Discuss two of the three methods and decide which is more effective.", "Discutir dois dos três métodos e decidir qual é mais eficaz.", "Comentar dos de los tres métodos y decidir cuál es más eficaz."],
  ["Many candidates lose marks because they discuss all three.", "Muitos candidatos perdem pontos porque discutem os três.", "Muchos candidatos pierden puntos porque comentan los tres."],
  ["You must paraphrase them in your own words.", "Você precisa parafraseá-las com as suas próprias palavras.", "Tienes que parafrasearlas con tus propias palabras."],
  ["Copying shows the examiner nothing.", "Copiar não mostra nada ao examinador.", "Copiar no le demuestra nada al examinador."],
  ["Longer essays usually contain more mistakes.", "Ensaios mais longos costumam ter mais erros.", "Los ensayos más largos suelen tener más errores."],
  ["An essay is formal.", "Um ensaio é formal.", "Un ensayo es formal."],
  ["No slang whatsoever.", "Nada de gíria.", "Nada de jerga."],
 ],
 trans=[
  ["neg", "Leire discussed all three methods.", ["Leire didn't discuss all three methods.", "Leire did not discuss all three methods."]],
  ["perg", "The essay has a word limit.", ["Does the essay have a word limit?"]],
  ["sujeito", "Leire is taking the C1 Advanced exam.", ["Leire and three of her classmates are taking the C1 Advanced exam."], "Leire and three of her classmates"],
  ["corrigir", "It's important that young people don't stop reading. (formal essay)", ["It is important that young people do not stop reading."]],
  ["corrigir", "Loads of kids don't read books. (formal essay)", ["A great many children do not read books.", "Many children do not read books."]],
  ["corrigir", "Discuss the three methods and decide which is better. (the task: two of three)", ["Discuss two of the three methods and decide which is more effective."]],
  ["corrigir", "You must paraphrase them in your proper words.", ["You must paraphrase them in your own words."]],
  ["completar", "(…o limite de palavras do ensaio) …the essay's word ___", ["limit"]],
  ["completar", "(…um ensaio de treino) …a practice ___", ["essay"]],
  ["completar", "(…o registro formal) …the formal ___", ["register"]],
 ],
))

L.append(dict(
 id=1292, tit="One paragraph, one idea: planning, thesis and topic sentences", pt="Planejar o ensaio C1: estrutura em quatro ou cinco parágrafos, a tese (thesis statement), tópicos frasais (topic sentences), desenvolvimento com explicação e exemplo, e linguagem para anunciar a estrutura (This essay will examine…, The first / second consideration is…, Turning to…)", es="Planificar el ensayo C1: estructura en cuatro o cinco párrafos, la tesis (thesis statement), frases temáticas (topic sentences), desarrollo con explicación y ejemplo, y lenguaje para anunciar la estructura (This essay will examine…, The first / second consideration is…, Turning to…)", en="Planning the C1 essay: a four- or five-paragraph structure, the thesis statement, topic sentences, development with explanation and example, and language for signposting structure (This essay will examine…, The first / second consideration is…, Turning to…)",
 cenas=[dict(pt="O plano em cinco minutos", es="El plan en cinco minutos", en="The five-minute plan"), dict(pt="O parágrafo confuso", es="El párrafo confuso", en="The confusing paragraph")],
 dlg=[
  ["Amaia", "You have forty-five minutes for the essay. Spend the first five planning.", "Você tem quarenta e cinco minutos para o ensaio. Use os primeiros cinco planejando.", "Tienes cuarenta y cinco minutos para el ensayo. Dedica los cinco primeros a planificar."],
  ["Leire", "Only five? I usually start writing immediately.", "Só cinco? Eu normalmente começo a escrever na hora.", "¿Solo cinco? Yo suelo ponerme a escribir enseguida."],
  ["Amaia", "That's why your essays wander. A plan keeps every paragraph focused on one idea.", "É por isso que os seus ensaios se perdem. Um plano mantém cada parágrafo focado em uma ideia.", "Por eso tus ensayos se van por las ramas. Un plan mantiene cada párrafo centrado en una idea."],
  ["Leire", "So what should the structure look like?", "Então como deve ser a estrutura?", "¿Y cómo debería ser la estructura?"],
  ["Amaia", "Introduction, one paragraph for each point, and a conclusion. Four paragraphs, sometimes five.", "Introdução, um parágrafo para cada ponto e uma conclusão. Quatro parágrafos, às vezes cinco.", "Introducción, un párrafo para cada punto y una conclusión. Cuatro párrafos, a veces cinco."],
  ["Leire", "And where does my opinion go?", "E onde vai a minha opinião?", "¿Y dónde va mi opinión?"],
  ["Amaia", "Hint at it in the thesis statement at the end of the introduction, and state it clearly in the conclusion.", "Insinue-a na tese, no fim da introdução, e declare-a claramente na conclusão.", "Apúntala en la tesis al final de la introducción y exprésala con claridad en la conclusión."],
  ["Leire", "What about each body paragraph?", "E cada parágrafo do desenvolvimento?", "¿Y cada párrafo del cuerpo?"],
 ],
 cena2=[
  ["Amaia", "Each one starts with a topic sentence that tells the reader exactly what the paragraph is about.", "Cada um começa com um tópico frasal que diz ao leitor exatamente do que o parágrafo trata.", "Cada uno empieza con una frase temática que le dice al lector exactamente de qué trata el párrafo."],
  ["Leire", "Look at my second paragraph. It talks about buses, then cycling, then pollution...", "Olha o meu segundo parágrafo. Fala de ônibus, depois de bicicleta, depois de poluição...", "Mira mi segundo párrafo. Habla de autobuses, luego de bicis, luego de contaminación…"],
  ["Amaia", "Three ideas in one paragraph. Choose one, then develop it: explanation, example, consequence.", "Três ideias num parágrafo só. Escolha uma e depois desenvolva: explicação, exemplo, consequência.", "Tres ideas en un solo párrafo. Elige una y desarróllala: explicación, ejemplo, consecuencia."],
  ["Leire", "One paragraph, one idea. I'll write that on my hand before the exam!", "Um parágrafo, uma ideia. Vou escrever isso na mão antes do exame!", "Un párrafo, una idea. ¡Me lo escribiré en la mano antes del examen!"],
 ],
 voc=[
  ["plan", "planejar", "planificar", "decide what to write before writing"],
  ["wander", "perder-se, divagar", "irse por las ramas", "move away from the main topic"],
  ["focused", "focado", "centrado", "concentrating on one thing"],
  ["structure", "estrutura", "estructura", "the way something is organised"],
  ["introduction", "introdução", "introducción", "the first part of an essay"],
  ["body paragraph", "parágrafo do desenvolvimento", "párrafo del cuerpo", "a middle paragraph"],
  ["conclusion", "conclusão", "conclusión", "the final part of an essay"],
  ["hint at", "insinuar", "apuntar, insinuar", "suggest indirectly"],
  ["thesis statement", "tese", "tesis", "the sentence that states your main argument"],
  ["state", "declarar, afirmar", "expresar, afirmar", "say clearly"],
  ["topic sentence", "tópico frasal", "frase temática", "the first sentence of a paragraph, stating its idea"],
  ["develop", "desenvolver", "desarrollar", "explain in more detail"],
  ["consequence", "consequência", "consecuencia", "a result"],
  ["signpost", "sinalizar", "señalizar", "show the reader the structure"],
  ["outline", "esboço", "esquema", "a short plan"],
  ["coherent", "coerente", "coherente", "clear and logical"],
 ],
 gram=dict(
  pt="<b>Estrutura (220–260 palavras)</b><br>• <b>Introdução</b> (40–50): contexto + tese<br>• <b>Parágrafo 2</b> (70–80): ponto 1 · <b>Parágrafo 3</b> (70–80): ponto 2<br>• <b>Conclusão</b> (40–50): qual é mais importante / eficaz e por quê" + HR +
     "<b>A tese</b><br>• Última frase da introdução: <i>This essay will examine two of these measures and argue that…</i><br>• <i>…and assess which is likely to prove more effective.</i>" + HR +
     "<b>Tópicos frasais</b><br>• <i>The first measure worth considering is… · One of the most frequently proposed solutions is… · Turning to…, … · A second, arguably more effective, approach is…</i>" + HR +
     "<b>Desenvolver um parágrafo</b><br>• Tópico frasal → explicação → exemplo → consequência / ligação com a tese<br>• <b>Um parágrafo = uma ideia</b>",
  es="<b>Estructura (220–260 palabras)</b><br>• <b>Introducción</b> (40–50): contexto + tesis<br>• <b>Párrafo 2</b> (70–80): punto 1 · <b>Párrafo 3</b> (70–80): punto 2<br>• <b>Conclusión</b> (40–50): cuál es más importante / eficaz y por qué" + HR +
     "<b>La tesis</b><br>• Última frase de la introducción: <i>This essay will examine two of these measures and argue that…</i><br>• <i>…and assess which is likely to prove more effective.</i>" + HR +
     "<b>Frases temáticas</b><br>• <i>The first measure worth considering is… · One of the most frequently proposed solutions is… · Turning to…, … · A second, arguably more effective, approach is…</i>" + HR +
     "<b>Desarrollar un párrafo</b><br>• Frase temática → explicación → ejemplo → consecuencia / relación con la tesis<br>• <b>Un párrafo = una idea</b>",
  en="Introduction (context + thesis) · point 1 · point 2 · conclusion (which is more effective and why)" + HR +
     "<i>This essay will examine two of these measures and argue that…</i>" + HR +
     "<i>The first measure worth considering is… · Turning to… · A second, arguably more effective, approach is…</i>" + HR +
     "Topic sentence → explanation → example → consequence · one paragraph, one idea",
 ),
 leitura=dict(
  tit="The architecture of an essay",
  texto="Experienced writers often compare an essay to a building. Before construction begins, an architect draws a plan; without one, even the finest materials may produce a structure that is confusing, unstable or impossible to use. The same is true of writing. A candidate with excellent vocabulary but no plan is likely to produce an essay that wanders from point to point, repeats itself and never quite reaches a conclusion.\nA strong C1 essay usually rests on a simple framework. The introduction sets out the context in a sentence or two and ends with a thesis statement — a clear indication of what the essay will argue. Rather than revealing every detail, the thesis acts as a promise to the reader: this is the question I will answer, and this is roughly where I will arrive.\nEach body paragraph then develops a single idea. It begins with a topic sentence, which works like a signpost, telling the reader what the paragraph will discuss. The sentences that follow explain the idea, support it with an example or evidence, and show why it matters. A paragraph that tries to cover three different issues rarely does justice to any of them.\nThe conclusion fulfils the promise made in the introduction. In the C1 Advanced essay, this means stating clearly which of the two points discussed is more important or effective, and briefly explaining why. It should not introduce new arguments.\nPlanning this framework takes only a few minutes: a thesis, two topic sentences, one example for each, and a final judgement. Yet those few minutes often make the difference between an essay that merely contains good English and one that genuinely communicates an argument.",
  perguntas=[
   ["Why do writers compare an essay to a building?", "Both need a plan before construction.", ["Both need a plan before construction.", "Both are expensive.", "Both take years to finish."]],
   ["What does the thesis statement act as?", "a promise to the reader", ["a promise to the reader", "a summary of every detail", "a list of examples"]],
   ["What does a topic sentence work like?", "a signpost", ["a signpost", "a conclusion", "a question"]],
   ["What should the conclusion not do?", "introduce new arguments", ["introduce new arguments", "state an opinion", "answer the question"]],
   ["What does planning include, according to the text?", "a thesis, two topic sentences, examples and a judgement", ["a thesis, two topic sentences, examples and a judgement", "a complete first draft", "a list of difficult words"]],
  ],
  glossario=[["framework", "estrutura, esqueleto", "marco, esqueleto", "a basic structure"], ["set out", "expor, apresentar", "exponer", "explain clearly"], ["do justice to", "fazer jus a", "hacer justicia a", "treat properly"], ["fulfil", "cumprir", "cumplir", "do what was promised"], ["merely", "meramente, apenas", "simplemente, meramente", "only"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Faça o plano completo (cerca de 120 palavras) de um ensaio sobre esta tarefa: \"Discuss two of the following ways to reduce traffic in cities: better public transport, congestion charges, more cycle lanes. Decide which is more effective.\" Escreva a tese, os dois tópicos frasais, um exemplo para cada e a decisão final.",
   es="Haz el plan completo (unas 120 palabras) de un ensayo sobre esta tarea: \"Discuss two of the following ways to reduce traffic in cities: better public transport, congestion charges, more cycle lanes. Decide which is more effective.\" Escribe la tesis, las dos frases temáticas, un ejemplo para cada una y la decisión final.",
   en="Write a complete plan (about 120 words) for an essay on this task: \"Discuss two of the following ways to reduce traffic in cities: better public transport, congestion charges, more cycle lanes. Decide which is more effective.\" Write the thesis, the two topic sentences, one example for each and the final decision."),
  min=110, usar=["Thesis", "This essay will examine", "Topic sentence 1", "The first measure worth considering is", "Example", "Topic sentence 2", "Turning to", "Conclusion"],
  modelo="Thesis: This essay will examine two measures for reducing urban traffic, better public transport and congestion charges, and argue that the former is more effective in the long term.\nTopic sentence 1: The first measure worth considering is improving public transport, as it offers drivers a genuine alternative.\nExample: When Pamplona introduced more frequent buses on key routes, car journeys into the centre fell noticeably.\nTopic sentence 2: Turning to congestion charges, these discourage driving by making it more expensive.\nExample: London's charge reduced traffic in the centre, although many people complained that it was unfair to those on low incomes.\nConclusion: Public transport is more effective, because it changes behaviour without punishing people, and it benefits everyone, including those who cannot afford a car.",
  dicas=dict(pt="Thesis: This essay will examine… and argue that… · Topic sentence 1: The first measure worth considering is…, as… · Example: When… · Topic sentence 2: Turning to…, these… · Example: … · Conclusion: … is more effective, because…", es="Thesis: This essay will examine… and argue that… · Topic sentence 1: The first measure worth considering is…, as… · Example: When… · Topic sentence 2: Turning to…, these… · Example: … · Conclusion: … is more effective, because…", en="Thesis: This essay will examine… and argue that… · Topic sentence 1: The first measure worth considering is…, as… · Example: When… · Topic sentence 2: Turning to…, these… · Example: … · Conclusion: … is more effective, because…"),
 ),
 ex=[
  ["Spend the first five minutes ___.", "planning", ["planning", "planting", "planned"]],
  ["That's why your essays ___.", "wander", ["wander", "wonder", "wound"]],
  ["A plan keeps every paragraph ___ on one idea.", "focused", ["focused", "focusing", "focus"]],
  ["So what should the ___ look like?", "structure", ["structure", "stricture", "construction of"]],
  ["___, one paragraph for each point, and a conclusion.", "Introduction", ["Introduction", "Introducing", "Induction"]],
  ["___ at it in the thesis statement.", "Hint", ["Hint", "Hunt", "Hit"]],
  ["…in the thesis ___ at the end of the introduction.", "statement", ["statement", "state", "station"]],
  ["What about each ___ paragraph?", "body", ["body", "bodily", "middle of"]],
  ["Each one starts with a topic ___.", "sentence", ["sentence", "sense", "section"]],
  ["Choose one, then ___ it.", "develop", ["develop", "envelop", "developed"]],
  ["…explanation, example, ___.", "consequence", ["consequence", "sequence", "consequent"]],
  ["One paragraph, one ___.", "idea", ["idea", "ideal", "ideas"]],
 ],
 ex2=[
  ["Topic sentences act as ___ for the reader.", "signposts", ["signposts", "signatures", "postcards"]],
  ["___ to congestion charges, these discourage driving.", "Turning", ["Turning", "Turned", "Turn"]],
  ["The first measure ___ considering is better public transport.", "worth", ["worth", "worthy", "value"]],
  ["A paragraph about three issues rarely does ___ to any of them.", "justice", ["justice", "justify", "just"]],
  ["The conclusion ___ the promise made in the introduction.", "fulfils", ["fulfils", "fills", "fulfilment"]],
  ["Nekane always writes a short ___ before she starts.", "outline", ["outline", "online", "outlet"]],
  ["Your argument must be clear and ___.", "coherent", ["coherent", "coherence", "adherent"]],
  ["The conclusion should not ___ new arguments.", "introduce", ["introduce", "induce", "produce"]],
 ],
 falar=[
  ["Spend the first five minutes planning.", "Use os primeiros cinco minutos planejando.", "Dedica los cinco primeros minutos a planificar."],
  ["That's why your essays wander.", "É por isso que os seus ensaios se perdem.", "Por eso tus ensayos se van por las ramas."],
  ["A plan keeps every paragraph focused on one idea.", "Um plano mantém cada parágrafo focado em uma ideia.", "Un plan mantiene cada párrafo centrado en una idea."],
  ["Introduction, one paragraph for each point, and a conclusion.", "Introdução, um parágrafo para cada ponto e uma conclusão.", "Introducción, un párrafo para cada punto y una conclusión."],
  ["Hint at it in the thesis statement.", "Insinue-a na tese.", "Apúntala en la tesis."],
  ["State it clearly in the conclusion.", "Declare-a claramente na conclusão.", "Exprésala con claridad en la conclusión."],
  ["Each one starts with a topic sentence.", "Cada um começa com um tópico frasal.", "Cada uno empieza con una frase temática."],
  ["Three ideas in one paragraph.", "Três ideias num parágrafo só.", "Tres ideas en un solo párrafo."],
  ["Choose one, then develop it.", "Escolha uma e depois desenvolva.", "Elige una y desarróllala."],
  ["One paragraph, one idea.", "Um parágrafo, uma ideia.", "Un párrafo, una idea."],
 ],
 trans=[
  ["neg", "Leire plans her essays.", ["Leire doesn't plan her essays.", "Leire does not plan her essays."]],
  ["perg", "Each paragraph starts with a topic sentence.", ["Does each paragraph start with a topic sentence?"]],
  ["sujeito", "Leire starts writing immediately.", ["Most of the candidates start writing immediately."], "Most of the candidates"],
  ["corrigir", "Each paragraph should talk about buses, cycling and pollution.", ["Each paragraph should focus on one idea."]],
  ["corrigir", "The thesis statement goes at the end of the conclusion.", ["The thesis statement goes at the end of the introduction."]],
  ["corrigir", "The first measure worth to consider is public transport.", ["The first measure worth considering is public transport."]],
  ["corrigir", "Turning on congestion charges, these discourage driving.", ["Turning to congestion charges, these discourage driving."]],
  ["completar", "(…o tópico frasal do segundo parágrafo) …the second paragraph's topic ___", ["sentence"]],
  ["completar", "(…a tese do ensaio) …the essay's thesis ___", ["statement"]],
  ["completar", "(…um parágrafo do desenvolvimento) …a ___ paragraph", ["body"]],
 ],
))

L.append(dict(
 id=1293, tit="The former, the latter and such measures: cohesion and reference", pt="Coesão no ensaio C1: referência (this, these, such + substantivo, the former / the latter, the above, the aforementioned), substituição (one / ones, do so, so / not), sinônimos para evitar repetição, e conectores avançados (furthermore, moreover, in addition, by contrast, conversely, similarly, by the same token, nonetheless)", es="Cohesión en el ensayo C1: referencia (this, these, such + sustantivo, the former / the latter, the above, the aforementioned), sustitución (one / ones, do so, so / not), sinónimos para evitar la repetición, y conectores avanzados (furthermore, moreover, in addition, by contrast, conversely, similarly, by the same token, nonetheless)", en="Cohesion in the C1 essay: reference (this, these, such + noun, the former / the latter, the above, the aforementioned), substitution (one / ones, do so, so / not), synonyms to avoid repetition, and advanced linkers (furthermore, moreover, in addition, by contrast, conversely, similarly, by the same token, nonetheless)",
 cenas=[dict(pt="As repetições", es="Las repeticiones", en="The repetitions"), dict(pt="Os conectores", es="Los conectores", en="The linkers")],
 dlg=[
  ["Amaia", "Leire, count how many times you've written \"public transport\" in this paragraph.", "Leire, conte quantas vezes você escreveu \"public transport\" neste parágrafo.", "Leire, cuenta cuántas veces has escrito \"public transport\" en este párrafo."],
  ["Leire", "Six! It sounds terribly repetitive, doesn't it?", "Seis! Soa terrivelmente repetitivo, não é?", "¡Seis! Suena repetitivo a más no poder, ¿verdad?"],
  ["Amaia", "Use reference words. The second time, write \"this option\" or \"such a system\".", "Use palavras de referência. Na segunda vez, escreva \"this option\" ou \"such a system\".", "Usa palabras de referencia. La segunda vez, escribe \"this option\" o \"such a system\"."],
  ["Leire", "And when I compare buses and cycle lanes in the same sentence?", "E quando comparo ônibus e ciclovias na mesma frase?", "¿Y cuando comparo autobuses y carriles bici en la misma frase?"],
  ["Amaia", "\"The former\" for the first one mentioned, \"the latter\" for the second. Very elegant in formal writing.", "\"The former\" para o primeiro mencionado, \"the latter\" para o segundo. Muito elegante na escrita formal.", "\"The former\" para el primero que se menciona y \"the latter\" para el segundo. Muy elegante en la escritura formal."],
  ["Leire", "Like this: \"While buses serve the whole city, cycle lanes mainly benefit the centre. The latter are also cheaper.\"", "Assim: \"While buses serve the whole city, cycle lanes mainly benefit the centre. The latter are also cheaper.\"", "Así: \"While buses serve the whole city, cycle lanes mainly benefit the centre. The latter are also cheaper.\""],
  ["Amaia", "Perfect. You can also use synonyms: \"public transport\", \"buses and trains\", \"the transport network\".", "Perfeito. Você também pode usar sinônimos: \"public transport\", \"buses and trains\", \"the transport network\".", "Perfecto. También puedes usar sinónimos: \"public transport\", \"buses and trains\", \"the transport network\"."],
  ["Leire", "And if the council wants to improve it but can't afford to?", "E se a prefeitura quiser melhorá-lo mas não puder pagar?", "¿Y si el ayuntamiento quiere mejorarlo pero no puede permitírselo?"],
 ],
 cena2=[
  ["Amaia", "Then write: \"Many councils would like to improve their bus services but cannot afford to do so.\"", "Então escreva: \"Many councils would like to improve their bus services but cannot afford to do so.\"", "Entonces escribe: \"Many councils would like to improve their bus services but cannot afford to do so.\""],
  ["Leire", "\"Do so\" replaces the whole verb phrase. Clever. What about linkers? I always use \"also\" and \"but\".", "\"Do so\" substitui a frase verbal inteira. Esperto. E os conectores? Eu sempre uso \"also\" e \"but\".", "\"Do so\" sustituye a todo el sintagma verbal. Muy hábil. ¿Y los conectores? Yo siempre uso \"also\" y \"but\"."],
  ["Amaia", "Vary them. To add: furthermore, moreover. To contrast: by contrast, conversely, nonetheless.", "Varie. Para acrescentar: furthermore, moreover. Para contrastar: by contrast, conversely, nonetheless.", "Varíalos. Para añadir: furthermore, moreover. Para contrastar: by contrast, conversely, nonetheless."],
  ["Leire", "But not in every sentence, I suppose. Otherwise it sounds mechanical.", "Mas não em todas as frases, imagino. Senão soa mecânico.", "Pero no en cada frase, supongo. Si no, suena mecánico."],
 ],
 voc=[
  ["repetitive", "repetitivo", "repetitivo", "saying the same thing too often"],
  ["reference word", "palavra de referência", "palabra de referencia", "a word that refers back to something"],
  ["option", "opção", "opción", "a choice"],
  ["the former", "o primeiro (de dois)", "el primero (de dos)", "the first of two things mentioned"],
  ["the latter", "o segundo (de dois)", "el segundo (de dos)", "the second of two things mentioned"],
  ["elegant", "elegante", "elegante", "stylish and well expressed"],
  ["serve", "atender", "dar servicio a", "provide a service to"],
  ["synonym", "sinônimo", "sinónimo", "a word with the same meaning"],
  ["afford", "ter condições de pagar", "permitirse", "have enough money for"],
  ["do so", "fazê-lo", "hacerlo", "replaces a verb phrase"],
  ["linker", "conector", "conector", "a word that connects ideas"],
  ["vary", "variar", "variar", "change, use different ones"],
  ["furthermore", "além disso", "además", "in addition"],
  ["conversely", "inversamente", "a la inversa", "in the opposite way"],
  ["mechanical", "mecânico", "mecánico", "done without thought"],
  ["cohesion", "coesão", "cohesión", "the connection between parts of a text"],
 ],
 gram=dict(
  pt="<b>Referência</b><br>• <i>this / these + substantivo</i>: <i>this option, these measures</i><br>• <i>such + substantivo</i>: <i>such a system, such measures</i> (desse tipo)<br>• <i>the former / the latter</i>: o primeiro / o último de dois<br>• Formal: <i>the above, the aforementioned</i>" + HR +
     "<b>Substituição</b><br>• <i>one / ones</i>: <i>a cheaper option than the current one</i><br>• <i>do so</i>: <i>…but cannot afford to do so.</i><br>• <i>so / not</i>: <i>If so, … · If not, … · I believe so.</i>" + HR +
     "<b>Conectores avançados</b><br>• Adicionar: <i>Furthermore, · Moreover, · In addition, · What is more,</i><br>• Contrastar: <i>By contrast, · Conversely, · On the other hand, · Nonetheless,</i><br>• Semelhança: <i>Similarly, · Likewise, · By the same token,</i>" + HR +
     "<b>Atenção</b><br>• Não use conectores em toda frase — soa mecânico<br>• <i>the latter</i> ≠ <i>the later</i>",
  es="<b>Referencia</b><br>• <i>this / these + sustantivo</i>: <i>this option, these measures</i><br>• <i>such + sustantivo</i>: <i>such a system, such measures</i> (de ese tipo)<br>• <i>the former / the latter</i>: el primero / el último de dos<br>• Formal: <i>the above, the aforementioned</i>" + HR +
     "<b>Sustitución</b><br>• <i>one / ones</i>: <i>a cheaper option than the current one</i><br>• <i>do so</i>: <i>…but cannot afford to do so.</i><br>• <i>so / not</i>: <i>If so, … · If not, … · I believe so.</i>" + HR +
     "<b>Conectores avanzados</b><br>• Añadir: <i>Furthermore, · Moreover, · In addition, · What is more,</i><br>• Contrastar: <i>By contrast, · Conversely, · On the other hand, · Nonetheless,</i><br>• Semejanza: <i>Similarly, · Likewise, · By the same token,</i>" + HR +
     "<b>Atención</b><br>• No pongas conectores en cada frase: suena mecánico<br>• <i>the latter</i> ≠ <i>the later</i>",
  en="<i>this option · these measures · such a system · the former / the latter · the aforementioned</i>" + HR +
     "<i>one / ones · do so · If so · If not · I believe so</i>" + HR +
     "<i>Furthermore · Moreover · By contrast · Conversely · Nonetheless · Similarly · By the same token</i>" + HR +
     "Don't overuse linkers · <i>latter ≠ later</i>",
 ),
 leitura=dict(
  tit="Holding a text together",
  texto="A text is more than a sequence of sentences. Readers expect each sentence to connect to the one before it, and each paragraph to build on the previous one. Linguists call this quality cohesion, and it is one of the features examiners look for most closely in C1 writing.\nThe simplest cohesive devices are reference words. Instead of repeating a noun, a skilled writer refers back to it: \"Several cities have introduced congestion charges. This measure has proved controversial.\" Words such as this, these and such create invisible threads between sentences. When two items have been mentioned, the former and the latter allow the writer to distinguish between them elegantly, although they should be used only when the reference is completely clear.\nSubstitution works in a similar way. Rather than repeating a verb phrase, writers can use do so: \"Many young people would like to buy a home, but few are able to do so.\" Likewise, so and not can replace an entire clause, as in \"If so\" or \"If not\".\nSynonyms and related expressions also contribute to cohesion. An essay about public transport might refer to \"buses and trains\", \"the transport network\" and \"such services\", each time reminding the reader of the topic without tiring them with repetition.\nFinally, linking expressions — furthermore, by contrast, nonetheless — signal the logical relationship between ideas. Yet these must be used with care. Some candidates, having learned long lists of connectors, insert one at the beginning of almost every sentence. The result is not sophistication but a mechanical, unnatural style. The best writers use linkers sparingly, relying equally on reference and on the logical order of their ideas.\nCohesion, in short, is largely invisible when it works well. Readers only notice it when it is missing.",
  perguntas=[
   ["What is cohesion?", "the way sentences and paragraphs connect", ["the way sentences and paragraphs connect", "the length of a text", "the number of difficult words"]],
   ["When should \"the former\" and \"the latter\" be used?", "only when the reference is completely clear", ["only when the reference is completely clear", "in every paragraph", "only in conclusions"]],
   ["What can \"do so\" replace?", "a verb phrase", ["a verb phrase", "a noun", "a whole paragraph"]],
   ["What happens when candidates use linkers in almost every sentence?", "The style becomes mechanical.", ["The style becomes mechanical.", "They get higher marks.", "The text becomes shorter."]],
   ["When do readers notice cohesion?", "only when it is missing", ["only when it is missing", "in every sentence", "never"]],
  ],
  glossario=[["device", "recurso", "recurso, mecanismo", "a technique used for a purpose"], ["thread", "fio", "hilo", "a thin line that connects"], ["clause", "oração", "oración", "a group of words with a verb"], ["sparingly", "com moderação", "con moderación", "not often"], ["sophistication", "sofisticação", "sofisticación", "a high level of skill"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Reescreva este parágrafo repetitivo (cerca de 120 palavras) usando referência, substituição, sinônimos e conectores variados: \"Public transport is important. Public transport reduces traffic. Public transport is cheaper than cars. Cycle lanes are also important. Cycle lanes are good for health. Cycle lanes are cheap. Many cities want to build cycle lanes but they can't build cycle lanes because they have no money. Public transport is better than cycle lanes.\"",
   es="Reescribe este párrafo repetitivo (unas 120 palabras) usando referencia, sustitución, sinónimos y conectores variados: \"Public transport is important. Public transport reduces traffic. Public transport is cheaper than cars. Cycle lanes are also important. Cycle lanes are good for health. Cycle lanes are cheap. Many cities want to build cycle lanes but they can't build cycle lanes because they have no money. Public transport is better than cycle lanes.\"",
   en="Rewrite this repetitive paragraph (about 120 words) using reference, substitution, synonyms and varied linkers: \"Public transport is important. Public transport reduces traffic. Public transport is cheaper than cars. Cycle lanes are also important. Cycle lanes are good for health. Cycle lanes are cheap. Many cities want to build cycle lanes but they can't build cycle lanes because they have no money. Public transport is better than cycle lanes.\""),
  min=110, usar=["This", "Furthermore", "such", "Similarly", "do so", "the former", "the latter", "Nonetheless"],
  modelo="Public transport plays a vital role in modern cities. This is mainly because a good network of buses and trains significantly reduces traffic. Furthermore, such services are considerably cheaper for users than running a private car.\nCycle lanes are similarly valuable. Not only do they encourage healthier habits, but they are also relatively inexpensive to build. Many councils would like to expand their cycling network, but they often lack the funds to do so.\nWhen comparing the two options, it seems clear that the former has a wider impact than the latter. Buses and trains serve the whole population, including elderly and disabled people, whereas cycle lanes mainly benefit the young and fit.\nNonetheless, the most effective cities invest in both.",
  dicas=dict(pt="Public transport plays a vital role… · This is mainly because… · Furthermore, such services… · Cycle lanes are similarly valuable · Not only do they…, but they are also… · Many councils would like to…, but they often lack the funds to do so · When comparing the two options, … the former… the latter · …, whereas… · Nonetheless, …", es="Public transport plays a vital role… · This is mainly because… · Furthermore, such services… · Cycle lanes are similarly valuable · Not only do they…, but they are also… · Many councils would like to…, but they often lack the funds to do so · When comparing the two options, … the former… the latter · …, whereas… · Nonetheless, …", en="Public transport plays a vital role… · This is mainly because… · Furthermore, such services… · Cycle lanes are similarly valuable · Not only do they…, but they are also… · Many councils would like to…, but they often lack the funds to do so · When comparing the two options, … the former… the latter · …, whereas… · Nonetheless, …"),
 ),
 ex=[
  ["Count how many times you've written \"public transport\". It sounds terribly ___.", "repetitive", ["repetitive", "repetition", "repeated"]],
  ["Use ___ words.", "reference", ["reference", "referee", "referral"]],
  ["The second time, write \"this option\" or \"___ a system\".", "such", ["such", "so", "this"]],
  ["\"The ___\" for the first one mentioned.", "former", ["former", "first of", "formal"]],
  ["\"The ___\" for the second.", "latter", ["latter", "later", "letter"]],
  ["Very ___ in formal writing.", "elegant", ["elegant", "eloquent", "elephant"]],
  ["While buses ___ the whole city, cycle lanes mainly benefit the centre.", "serve", ["serve", "save", "service"]],
  ["You can also use ___.", "synonyms", ["synonyms", "antonyms", "symptoms"]],
  ["…but cannot afford to do ___.", "so", ["so", "it of", "that"]],
  ["What about ___? I always use \"also\" and \"but\".", "linkers", ["linkers", "links of", "linking"]],
  ["To contrast: by contrast, ___, nonetheless.", "conversely", ["conversely", "conversation", "converse of"]],
  ["Otherwise it sounds ___.", "mechanical", ["mechanical", "mechanic", "mechanism"]],
 ],
 ex2=[
  ["Several cities have introduced congestion charges. This ___ has proved controversial.", "measure", ["measure", "measures", "measured"]],
  ["Iker would like to move to Bilbao, but he cannot afford to ___ so.", "do", ["do", "make", "be"]],
  ["Is the museum open on Mondays? If ___, we could go then.", "so", ["so", "yes of", "it"]],
  ["The new library is much bigger than the old ___.", "one", ["one", "it", "ones"]],
  ["___, children benefit from green spaces as much as adults.", "Similarly", ["Similarly", "Similar", "Same"]],
  ["The plan is expensive. ___, it is the best option available.", "Nonetheless", ["Nonetheless", "Moreover", "Similarly"]],
  ["Good ___ makes a text easy to follow.", "cohesion", ["cohesion", "collision", "coercion"]],
  ["Use linking expressions ___, not in every sentence.", "sparingly", ["sparingly", "sparing", "sparkly"]],
 ],
 falar=[
  ["Count how many times you've written \"public transport\".", "Conte quantas vezes você escreveu \"public transport\".", "Cuenta cuántas veces has escrito \"public transport\"."],
  ["It sounds terribly repetitive.", "Soa terrivelmente repetitivo.", "Suena repetitivo a más no poder."],
  ["Use reference words.", "Use palavras de referência.", "Usa palabras de referencia."],
  ["\"The former\" for the first one mentioned, \"the latter\" for the second.", "\"The former\" para o primeiro mencionado, \"the latter\" para o segundo.", "\"The former\" para el primero que se menciona y \"the latter\" para el segundo."],
  ["Very elegant in formal writing.", "Muito elegante na escrita formal.", "Muy elegante en la escritura formal."],
  ["You can also use synonyms.", "Você também pode usar sinônimos.", "También puedes usar sinónimos."],
  ["Many councils cannot afford to do so.", "Muitas prefeituras não têm condições de fazê-lo.", "Muchos ayuntamientos no pueden permitirse hacerlo."],
  ["\"Do so\" replaces the whole verb phrase.", "\"Do so\" substitui a frase verbal inteira.", "\"Do so\" sustituye a todo el sintagma verbal."],
  ["Vary your linkers.", "Varie os seus conectores.", "Varía tus conectores."],
  ["Otherwise it sounds mechanical.", "Senão soa mecânico.", "Si no, suena mecánico."],
 ],
 trans=[
  ["neg", "Leire's paragraph sounds natural.", ["Leire's paragraph doesn't sound natural.", "Leire's paragraph does not sound natural."]],
  ["perg", "\"Do so\" replaces the verb phrase.", ["Does \"do so\" replace the verb phrase?"]],
  ["sujeito", "Leire always uses \"also\" and \"but\".", ["Leire and her classmates always use \"also\" and \"but\"."], "Leire and her classmates"],
  ["corrigir", "Buses and bikes are useful. The later are cheaper.", ["Buses and bikes are useful. The latter are cheaper."]],
  ["corrigir", "Many councils want to build cycle lanes but cannot afford to build cycle lanes.", ["Many councils want to build cycle lanes but cannot afford to do so."]],
  ["corrigir", "Such a measures are controversial.", ["Such measures are controversial."]],
  ["corrigir", "The new station is bigger than the old ones. (one station)", ["The new station is bigger than the old one."]],
  ["completar", "(…as palavras de referência) …reference ___", ["words"]],
  ["completar", "(…os conectores avançados) …advanced ___", ["linkers"]],
  ["completar", "(…a rede de transporte) …the transport ___", ["network"]],
 ],
))

L.append(dict(
 id=1294, tit="In recent years, it has become increasingly common: introductions and conclusions", pt="Introduções e conclusões no ensaio C1: começar com contexto geral sem clichês (In recent years…, It is widely acknowledged that…), parafrasear a pergunta, tese; concluir sem novas ideias (To conclude, On balance, All things considered, In the final analysis), retomar os pontos e dar um julgamento final claro", es="Introducciones y conclusiones en el ensayo C1: empezar con un contexto general sin tópicos (In recent years…, It is widely acknowledged that…), parafrasear la pregunta, tesis; concluir sin ideas nuevas (To conclude, On balance, All things considered, In the final analysis), retomar los puntos y dar un juicio final claro", en="Introductions and conclusions in the C1 essay: opening with general context without clichés (In recent years…, It is widely acknowledged that…), paraphrasing the question, thesis; concluding without new ideas (To conclude, On balance, All things considered, In the final analysis), revisiting the points and giving a clear final judgement",
 cenas=[dict(pt="A introdução clichê", es="La introducción tópica", en="The cliché introduction"), dict(pt="A conclusão fraca", es="La conclusión floja", en="The weak conclusion")],
 dlg=[
  ["Leire", "Here's my introduction: \"Nowadays, in today's modern world, traffic is a big problem in all cities.\"", "Aqui está a minha introdução: \"Nowadays, in today's modern world, traffic is a big problem in all cities.\"", "Esta es mi introducción: \"Nowadays, in today's modern world, traffic is a big problem in all cities.\""],
  ["Amaia", "Three clichés in one sentence! \"Nowadays\", \"in today's modern world\" and \"all cities\".", "Três clichês numa frase! \"Nowadays\", \"in today's modern world\" e \"all cities\".", "¡Tres tópicos en una frase! \"Nowadays\", \"in today's modern world\" y \"all cities\"."],
  ["Leire", "What's wrong with \"all cities\"?", "O que há de errado com \"all cities\"?", "¿Qué tiene de malo \"all cities\"?"],
  ["Amaia", "It's an overgeneralisation. Try: \"In recent years, traffic congestion has become a growing concern in many urban areas.\"", "É uma generalização excessiva. Tente: \"In recent years, traffic congestion has become a growing concern in many urban areas.\"", "Es una generalización excesiva. Prueba con: \"In recent years, traffic congestion has become a growing concern in many urban areas.\""],
  ["Leire", "Much more sophisticated. Then I paraphrase the question?", "Muito mais sofisticado. Depois eu parafraseio a pergunta?", "Mucho más elaborado. ¿Luego parafraseo la pregunta?"],
  ["Amaia", "Yes: \"Various measures have been proposed to tackle this issue.\" And end with your thesis.", "Sim: \"Various measures have been proposed to tackle this issue.\" E termine com a sua tese.", "Sí: \"Various measures have been proposed to tackle this issue.\" Y termina con tu tesis."],
  ["Leire", "\"This essay will consider two of them and assess which is likely to prove more effective.\"", "\"This essay will consider two of them and assess which is likely to prove more effective.\"", "\"This essay will consider two of them and assess which is likely to prove more effective.\""],
  ["Amaia", "Excellent. Three sentences: context, problem, thesis. That's all an introduction needs.", "Excelente. Três frases: contexto, problema, tese. É tudo de que uma introdução precisa.", "Excelente. Tres frases: contexto, problema, tesis. Es todo lo que necesita una introducción."],
 ],
 cena2=[
  ["Leire", "And my conclusion: \"In conclusion, both are good. Also, we should plant more trees.\"", "E a minha conclusão: \"In conclusion, both are good. Also, we should plant more trees.\"", "Y mi conclusión: \"In conclusion, both are good. Also, we should plant more trees.\""],
  ["Amaia", "Two problems. You don't decide which is more effective, and you introduce a new idea — the trees.", "Dois problemas. Você não decide qual é mais eficaz e introduz uma ideia nova — as árvores.", "Dos problemas. No decides cuál es más eficaz e introduces una idea nueva: los árboles."],
  ["Leire", "So: \"On balance, while both measures have merit, improved public transport is likely to have a greater long-term impact.\"", "Então: \"On balance, while both measures have merit, improved public transport is likely to have a greater long-term impact.\"", "O sea: \"On balance, while both measures have merit, improved public transport is likely to have a greater long-term impact.\""],
  ["Amaia", "Now that's a conclusion an examiner would love. Clear, balanced and decisive.", "Agora sim, essa é uma conclusão que um examinador adoraria. Clara, equilibrada e decidida.", "Esa sí es una conclusión que le encantaría a un examinador. Clara, equilibrada y decidida."],
 ],
 voc=[
  ["nowadays", "hoje em dia", "hoy en día", "at the present time"],
  ["cliché", "clichê", "tópico, cliché", "an overused phrase"],
  ["overgeneralisation", "generalização excessiva", "generalización excesiva", "a statement that is too general"],
  ["in recent years", "nos últimos anos", "en los últimos años", "recently"],
  ["growing concern", "preocupação crescente", "preocupación creciente", "a worry that is increasing"],
  ["urban area", "área urbana", "zona urbana", "a city or town"],
  ["sophisticated", "sofisticado", "elaborado, sofisticado", "advanced and complex"],
  ["tackle an issue", "enfrentar uma questão", "abordar un problema", "deal with a problem"],
  ["consider", "considerar", "analizar", "think about carefully"],
  ["prove", "mostrar-se, revelar-se", "resultar", "turn out to be"],
  ["on balance", "pesando tudo", "en general, sopesándolo todo", "after considering everything"],
  ["merit", "mérito", "mérito", "a good quality"],
  ["long-term impact", "impacto a longo prazo", "impacto a largo plazo", "an effect over a long time"],
  ["decisive", "decidido", "decidido, tajante", "showing a clear decision"],
  ["all things considered", "tudo considerado", "teniéndolo todo en cuenta", "after thinking about everything"],
  ["widely acknowledged", "amplamente reconhecido", "ampliamente reconocido", "accepted by many people"],
 ],
 gram=dict(
  pt="<b>Introdução: 3 movimentos</b><br>• <b>Contexto</b>: <i>In recent years, … has become a growing concern. · It is widely acknowledged that… · There has been increasing debate about…</i><br>• <b>Problema / pergunta parafraseada</b>: <i>Various measures have been proposed to tackle this issue.</i><br>• <b>Tese</b>: <i>This essay will consider two of them and assess which is likely to prove more effective.</i>" + HR +
     "<b>Evite clichês e generalizações</b><br>• ✘ <i>Nowadays, in today's modern world… · Since the beginning of time… · Everybody knows that… · all cities / always / never</i><br>• ✔ <i>many, most, often, in many cases, a growing number of</i>" + HR +
     "<b>Conclusão</b><br>• <i>To conclude, · In conclusion, · On balance, · All things considered, · In the final analysis,</i><br>• Retome os dois pontos + julgamento claro: <i>while both measures have merit, X is likely to have a greater impact because…</i>" + HR +
     "<b>Na conclusão, não</b><br>• introduza ideias novas · repita frases da introdução palavra por palavra · fique em cima do muro",
  es="<b>Introducción: 3 movimientos</b><br>• <b>Contexto</b>: <i>In recent years, … has become a growing concern. · It is widely acknowledged that… · There has been increasing debate about…</i><br>• <b>Problema / pregunta parafraseada</b>: <i>Various measures have been proposed to tackle this issue.</i><br>• <b>Tesis</b>: <i>This essay will consider two of them and assess which is likely to prove more effective.</i>" + HR +
     "<b>Evita tópicos y generalizaciones</b><br>• ✘ <i>Nowadays, in today's modern world… · Since the beginning of time… · Everybody knows that… · all cities / always / never</i><br>• ✔ <i>many, most, often, in many cases, a growing number of</i>" + HR +
     "<b>Conclusión</b><br>• <i>To conclude, · In conclusion, · On balance, · All things considered, · In the final analysis,</i><br>• Retoma los dos puntos + juicio claro: <i>while both measures have merit, X is likely to have a greater impact because…</i>" + HR +
     "<b>En la conclusión, no</b><br>• introduzcas ideas nuevas · repitas frases de la introducción palabra por palabra · te quedes sin decidir",
  en="Context · problem (paraphrased question) · thesis" + HR +
     "✘ <i>Nowadays, in today's modern world · Everybody knows · all / always / never</i> → <i>many, often, a growing number of</i>" + HR +
     "<i>To conclude · On balance · All things considered · In the final analysis · while both have merit, X…</i>" + HR +
     "No new ideas · no copied sentences · take a clear position",
 ),
 leitura=dict(
  tit="First and last impressions",
  texto="Examiners, like all readers, form an impression of an essay within the first few lines. A clear, confident introduction signals that the writer understands the task and knows where the argument is going. A vague or clichéd opening, by contrast, can colour the examiner's reading of everything that follows.\nThe most common weakness in introductions is the use of empty phrases. Openings such as \"Nowadays, in today's modern world\" or \"Since the beginning of time, people have argued about…\" add nothing to the argument and immediately suggest a memorised formula. Equally problematic are sweeping generalisations — \"Everyone agrees that…\", \"All young people…\" — which an alert reader will immediately question.\nA more effective approach is to begin with a specific, relevant observation about the topic, followed by a sentence that restates the question in the writer's own words. The introduction then ends with a thesis that indicates the direction of the essay. Three or four well-constructed sentences are usually sufficient; a long introduction wastes words that would be better spent on developing the main arguments.\nConclusions present different challenges. Under time pressure, many candidates either repeat their introduction almost word for word or add a completely new idea in the final lines. Neither is effective. A good conclusion briefly draws together the arguments of the essay and, crucially, provides the judgement the task requires — in the C1 Advanced essay, a clear statement of which point is more important or effective, and why.\nCandidates who sit on the fence, concluding only that \"both measures have advantages and disadvantages\", rarely achieve the highest marks. Examiners are not looking for a particular opinion, but they are looking for one.",
  perguntas=[
   ["When do examiners form an impression of an essay?", "within the first few lines", ["within the first few lines", "only at the end", "after reading it twice"]],
   ["What do empty phrases suggest?", "a memorised formula", ["a memorised formula", "an excellent vocabulary", "a creative mind"]],
   ["How long should an introduction usually be?", "three or four well-constructed sentences", ["three or four well-constructed sentences", "half the essay", "one word"]],
   ["What are two common mistakes in conclusions?", "repeating the introduction or adding a new idea", ["repeating the introduction or adding a new idea", "using formal language", "giving an opinion"]],
   ["What are examiners looking for in a conclusion?", "a clear opinion, whatever it is", ["a clear opinion, whatever it is", "a particular opinion", "no opinion at all"]],
  ],
  glossario=[["colour", "influenciar", "influir en", "influence"], ["empty phrase", "frase vazia", "frase hueca", "words with no real meaning"], ["sweeping", "abrangente demais", "excesivamente general", "too general"], ["restate", "reformular", "reformular", "say again in a different way"], ["sit on the fence", "ficar em cima do muro", "no mojarse", "avoid taking a side"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva uma introdução (cerca de 50 palavras) e uma conclusão (cerca de 60 palavras) para esta tarefa: \"Discuss two of the following ways to help young people find jobs: work experience at school, free online courses, government grants for start-ups. Decide which is more effective.\" Evite clichês, inclua a tese e um julgamento claro.",
   es="Escribe una introducción (unas 50 palabras) y una conclusión (unas 60 palabras) para esta tarea: \"Discuss two of the following ways to help young people find jobs: work experience at school, free online courses, government grants for start-ups. Decide which is more effective.\" Evita los tópicos, incluye la tesis y un juicio claro.",
   en="Write an introduction (about 50 words) and a conclusion (about 60 words) for this task: \"Discuss two of the following ways to help young people find jobs: work experience at school, free online courses, government grants for start-ups. Decide which is more effective.\" Avoid clichés, include a thesis and a clear judgement."),
  min=110, usar=["Introduction", "In recent years", "a growing concern", "This essay will consider", "Conclusion", "On balance", "while both", "have merit", "is likely to"],
  modelo="Introduction\nIn recent years, youth unemployment has become a growing concern across much of southern Europe. Governments and schools have proposed a range of measures to help young people enter the labour market. This essay will consider two of these, work experience at school and free online courses, and assess which is likely to prove more effective.\nConclusion\nOn balance, while both approaches have merit, work experience at school appears to be the more effective option. Online courses can certainly provide useful skills, but they rarely give young people the confidence, contacts and practical understanding of a workplace that employers value. Work experience, by contrast, is likely to make the transition from education to employment considerably smoother.",
  dicas=dict(pt="Introduction: In recent years, … has become a growing concern… · … have proposed a range of measures to… · This essay will consider two of these, … and …, and assess which is likely to prove more effective · Conclusion: On balance, while both approaches have merit, … appears to be the more effective option · … can certainly…, but… · …, by contrast, is likely to…", es="Introduction: In recent years, … has become a growing concern… · … have proposed a range of measures to… · This essay will consider two of these, … and …, and assess which is likely to prove more effective · Conclusion: On balance, while both approaches have merit, … appears to be the more effective option · … can certainly…, but… · …, by contrast, is likely to…", en="Introduction: In recent years, … has become a growing concern… · … have proposed a range of measures to… · This essay will consider two of these, … and …, and assess which is likely to prove more effective · Conclusion: On balance, while both approaches have merit, … appears to be the more effective option · … can certainly…, but… · …, by contrast, is likely to…"),
 ),
 ex=[
  ["Three ___ in one sentence!", "clichés", ["clichés", "clicks", "cliques"]],
  ["\"All cities\" is an ___.", "overgeneralisation", ["overgeneralisation", "overestimation", "generalist"]],
  ["In ___ years, traffic congestion has become a growing concern.", "recent", ["recent", "resent", "recently"]],
  ["…has become a ___ concern in many urban areas.", "growing", ["growing", "grown", "grow"]],
  ["…in many ___ areas.", "urban", ["urban", "urbane", "urbanised of"]],
  ["Much more ___.", "sophisticated", ["sophisticated", "sophisticate", "sophistication"]],
  ["Various measures have been proposed to ___ this issue.", "tackle", ["tackle", "tickle", "tackled"]],
  ["…and assess which is likely to ___ more effective.", "prove", ["prove", "proof", "probe"]],
  ["You introduce a ___ idea — the trees.", "new", ["new", "news", "novel of"]],
  ["On ___, while both measures have merit…", "balance", ["balance", "balanced", "the balance"]],
  ["…while both measures have ___…", "merit", ["merit", "merits of", "mercy"]],
  ["Clear, balanced and ___.", "decisive", ["decisive", "decision", "divisive"]],
 ],
 ex2=[
  ["It is widely ___ that education reduces poverty.", "acknowledged", ["acknowledged", "knowledgeable", "acknowledge"]],
  ["All things ___, the second option is more realistic.", "considered", ["considered", "considering", "consider"]],
  ["In the final ___, the decision depends on funding.", "analysis", ["analysis", "analyst", "analyse"]],
  ["Candidates who sit on the ___ rarely get top marks.", "fence", ["fence", "wall", "chair"]],
  ["A good introduction ___ the question in your own words.", "restates", ["restates", "rests", "reinstates"]],
  ["___ phrases add nothing to the argument.", "Empty", ["Empty", "Emptied", "Emptiness"]],
  ["There has been increasing ___ about the four-day week.", "debate", ["debate", "debit", "debut"]],
  ["Avoid ___ generalisations such as \"everyone agrees\".", "sweeping", ["sweeping", "sweeter", "swept"]],
 ],
 falar=[
  ["Three clichés in one sentence!", "Três clichês numa frase!", "¡Tres tópicos en una frase!"],
  ["It's an overgeneralisation.", "É uma generalização excessiva.", "Es una generalización excesiva."],
  ["In recent years, traffic congestion has become a growing concern.", "Nos últimos anos, o congestionamento se tornou uma preocupação crescente.", "En los últimos años, los atascos se han convertido en una preocupación creciente."],
  ["Various measures have been proposed to tackle this issue.", "Várias medidas foram propostas para enfrentar essa questão.", "Se han propuesto diversas medidas para abordar este problema."],
  ["This essay will assess which is likely to prove more effective.", "Este ensaio vai avaliar qual deve se mostrar mais eficaz.", "Este ensayo valorará cuál es probable que resulte más eficaz."],
  ["Context, problem, thesis.", "Contexto, problema, tese.", "Contexto, problema, tesis."],
  ["You introduce a new idea in the conclusion.", "Você introduz uma ideia nova na conclusão.", "Introduces una idea nueva en la conclusión."],
  ["On balance, while both measures have merit, public transport is more effective.", "Pesando tudo, embora as duas medidas tenham mérito, o transporte público é mais eficaz.", "Sopesándolo todo, aunque ambas medidas tienen mérito, el transporte público es más eficaz."],
  ["Clear, balanced and decisive.", "Clara, equilibrada e decidida.", "Clara, equilibrada y decidida."],
  ["Examiners are looking for an opinion.", "Os examinadores procuram uma opinião.", "Los examinadores buscan una opinión."],
 ],
 trans=[
  ["neg", "Leire's conclusion introduces a new idea.", ["Leire's conclusion doesn't introduce a new idea.", "Leire's conclusion does not introduce a new idea."]],
  ["perg", "The introduction ends with a thesis.", ["Does the introduction end with a thesis?"]],
  ["sujeito", "Leire uses clichés.", ["Many nervous candidates use clichés."], "Many nervous candidates"],
  ["corrigir", "Nowadays, in today's modern world, traffic is a problem in all cities.", ["In recent years, traffic congestion has become a growing concern in many urban areas."]],
  ["corrigir", "In conclusion, both are good.", ["On balance, while both measures have merit, one is more effective."]],
  ["corrigir", "Everybody knows that cars cause pollution.", ["It is widely acknowledged that cars cause pollution."]],
  ["corrigir", "On the balance, public transport is more effective.", ["On balance, public transport is more effective."]],
  ["completar", "(…uma preocupação crescente) …a growing ___", ["concern"]],
  ["completar", "(…o impacto a longo prazo) …the long-term ___", ["impact"]],
  ["completar", "(…as áreas urbanas) …urban ___", ["areas"]],
 ],
))

L.append(dict(
 id=1295, tit="Arguably, to a large extent: stance and hedging in academic essays", pt="Posicionamento e cautela no ensaio C1: advérbios de posição (arguably, undeniably, admittedly, evidently, clearly), expressões de grau (to a large / certain / limited extent, in many respects, up to a point), verbos de cautela (appear, seem, tend to, suggest, indicate), modais (may, might, could), e expressões fortes (there is little doubt that, it is undeniable that)", es="Postura y matización en el ensayo C1: adverbios de postura (arguably, undeniably, admittedly, evidently, clearly), expresiones de grado (to a large / certain / limited extent, in many respects, up to a point), verbos de cautela (appear, seem, tend to, suggest, indicate), modales (may, might, could), y expresiones rotundas (there is little doubt that, it is undeniable that)", en="Stance and hedging in the C1 essay: stance adverbs (arguably, undeniably, admittedly, evidently, clearly), expressions of degree (to a large / certain / limited extent, in many respects, up to a point), cautious verbs (appear, seem, tend to, suggest, indicate), modals (may, might, could), and strong expressions (there is little doubt that, it is undeniable that)",
 cenas=[dict(pt="Afirmações fortes demais", es="Afirmaciones demasiado rotundas", en="Claims that are too strong"), dict(pt="Cauteloso demais", es="Demasiado cauteloso", en="Too cautious")],
 dlg=[
  ["Amaia", "Leire, you've written: \"Social media destroys young people's mental health.\" Can you prove that?", "Leire, você escreveu: \"Social media destroys young people's mental health.\" Você consegue provar isso?", "Leire, has escrito: \"Social media destroys young people's mental health.\" ¿Puedes demostrarlo?"],
  ["Leire", "Well, not completely. Some studies say it does, others don't.", "Bem, não completamente. Alguns estudos dizem que sim, outros não.", "Bueno, no del todo. Algunos estudios dicen que sí y otros que no."],
  ["Amaia", "Then hedge it: \"Excessive use of social media may have a negative effect on some young people's mental health.\"", "Então atenue: \"Excessive use of social media may have a negative effect on some young people's mental health.\"", "Entonces matízalo: \"Excessive use of social media may have a negative effect on some young people's mental health.\""],
  ["Leire", "That sounds much more academic. What other words can I use?", "Soa muito mais acadêmico. Que outras palavras posso usar?", "Suena mucho más académico. ¿Qué otras palabras puedo usar?"],
  ["Amaia", "\"Research suggests\", \"there appears to be a link\", \"young people tend to\"... and \"arguably\" is very useful.", "\"Research suggests\", \"there appears to be a link\", \"young people tend to\"... e \"arguably\" é muito útil.", "\"Research suggests\", \"there appears to be a link\", \"young people tend to\"… y \"arguably\" es muy útil."],
  ["Leire", "What does \"arguably\" mean exactly?", "O que \"arguably\" significa exatamente?", "¿Qué significa exactamente \"arguably\"?"],
  ["Amaia", "That you can make a good case for something, even if not everyone agrees: \"It is arguably the most important invention of the century.\"", "Que dá para defender bem uma ideia, mesmo que nem todos concordem: \"It is arguably the most important invention of the century.\"", "Que se puede defender bien algo, aunque no todo el mundo esté de acuerdo: \"It is arguably the most important invention of the century.\""],
  ["Leire", "Got it. And to show partial agreement?", "Entendi. E para mostrar concordância parcial?", "Entendido. ¿Y para mostrar acuerdo parcial?"],
 ],
 cena2=[
  ["Amaia", "\"To a certain extent\", \"up to a point\", \"in many respects\". But don't hedge everything!", "\"To a certain extent\", \"up to a point\", \"in many respects\". Mas não atenue tudo!", "\"To a certain extent\", \"up to a point\", \"in many respects\". ¡Pero no lo matices todo!"],
  ["Leire", "Look at this sentence: \"It might perhaps possibly be suggested that pollution may be somewhat harmful.\"", "Olha esta frase: \"It might perhaps possibly be suggested that pollution may be somewhat harmful.\"", "Mira esta frase: \"It might perhaps possibly be suggested that pollution may be somewhat harmful.\""],
  ["Amaia", "Ha! That's far too cautious. Some things are certain: \"There is little doubt that air pollution damages health.\"", "Ha! Isso é cauteloso demais. Algumas coisas são certas: \"There is little doubt that air pollution damages health.\"", "¡Ja! Eso es demasiado cauteloso. Algunas cosas son seguras: \"There is little doubt that air pollution damages health.\""],
  ["Leire", "So hedge what is uncertain, and be confident about what is well established.", "Então atenuo o que é incerto e sou confiante sobre o que está bem estabelecido.", "O sea, matizar lo que es incierto y ser rotunda con lo que está bien demostrado."],
 ],
 voc=[
  ["destroy", "destruir", "destruir", "damage completely"],
  ["mental health", "saúde mental", "salud mental", "emotional and psychological wellbeing"],
  ["prove", "provar", "demostrar", "show that something is true"],
  ["hedge", "atenuar", "matizar", "make a claim less absolute"],
  ["excessive", "excessivo", "excesivo", "too much"],
  ["academic", "acadêmico", "académico", "related to universities and study"],
  ["research suggests", "as pesquisas sugerem", "los estudios indican", "studies show, but not with certainty"],
  ["link", "relação, ligação", "relación, vínculo", "a connection"],
  ["tend to", "tender a", "tender a", "usually do"],
  ["arguably", "possivelmente, pode-se dizer que", "posiblemente, cabría decir que", "it can be argued that"],
  ["make a case for", "defender", "defender", "give good arguments for"],
  ["partial agreement", "concordância parcial", "acuerdo parcial", "agreeing only in part"],
  ["to a certain extent", "até certo ponto", "hasta cierto punto", "partly"],
  ["cautious", "cauteloso", "cauteloso", "careful to avoid risk"],
  ["there is little doubt that", "há pouca dúvida de que", "no cabe duda de que", "it is almost certain that"],
  ["well established", "bem estabelecido", "bien demostrado", "accepted as true for a long time"],
 ],
 gram=dict(
  pt="<b>Atenuar (hedging)</b><br>• Modais: <i>may, might, could</i> · Verbos: <i>appear, seem, tend to, suggest, indicate</i><br>• <i>Excessive use may have a negative effect on some young people. · There appears to be a link. · Research suggests that…</i><br>• Quantificadores: <i>some, many, often, in many cases</i> (não <i>all, always</i>)" + HR +
     "<b>Grau</b><br>• <i>to a large / great extent · to a certain / some extent · to a limited extent · up to a point · in many respects · largely · partly</i>" + HR +
     "<b>Advérbios de posição</b><br>• <i>arguably</i> (pode-se argumentar) · <i>admittedly</i> (é verdade que) · <i>undeniably / evidently / clearly</i> (sem dúvida)" + HR +
     "<b>Afirmar com confiança</b><br>• <i>There is little doubt that… · It is undeniable that… · Clearly, … · It is well established that…</i><br>• Regra: atenue o incerto, afirme o comprovado",
  es="<b>Matizar (hedging)</b><br>• Modales: <i>may, might, could</i> · Verbos: <i>appear, seem, tend to, suggest, indicate</i><br>• <i>Excessive use may have a negative effect on some young people. · There appears to be a link. · Research suggests that…</i><br>• Cuantificadores: <i>some, many, often, in many cases</i> (no <i>all, always</i>)" + HR +
     "<b>Grado</b><br>• <i>to a large / great extent · to a certain / some extent · to a limited extent · up to a point · in many respects · largely · partly</i>" + HR +
     "<b>Adverbios de postura</b><br>• <i>arguably</i> (cabría argumentar) · <i>admittedly</i> (hay que reconocer) · <i>undeniably / evidently / clearly</i> (sin duda)" + HR +
     "<b>Afirmar con seguridad</b><br>• <i>There is little doubt that… · It is undeniable that… · Clearly, … · It is well established that…</i><br>• Regla: matiza lo incierto, afirma lo demostrado",
  en="<i>may · might · appear · seem · tend to · suggest · some · often · in many cases</i>" + HR +
     "<i>to a large extent · to a certain extent · up to a point · in many respects · largely</i>" + HR +
     "<i>arguably · admittedly · undeniably · evidently · clearly</i>" + HR +
     "<i>There is little doubt that · It is well established that</i> · hedge the uncertain, assert the proven",
 ),
 leitura=dict(
  tit="Saying exactly what you mean",
  texto="One of the clearest differences between B2 and C1 writing lies in the precision with which writers express their certainty. At B2 level, candidates tend to make claims in absolute terms: \"Technology makes people lonely\" or \"Exercise is the best way to reduce stress.\" At C1 level, examiners expect writers to calibrate their claims more carefully, distinguishing between what is certain, what is probable and what is merely possible.\nThis skill, known as hedging, is central to academic writing. Researchers rarely claim that their findings prove something beyond doubt; instead, they write that results suggest, indicate or appear to show a particular conclusion. Such caution is not a sign of weakness. On the contrary, it reflects an honest recognition of the limits of evidence and makes the writer's argument more credible.\nHedging can be achieved through several means. Modal verbs such as may, might and could soften a claim. Verbs such as seem, appear and tend to indicate that something is generally but not always true. Quantifiers such as many, most and some avoid the trap of overgeneralisation, while expressions of degree — to a large extent, up to a point — allow writers to agree or disagree partially.\nHowever, hedging can be overdone. An essay in which every sentence is qualified with \"perhaps\" and \"possibly\" leaves the reader unsure of what the writer actually believes. Where the evidence is overwhelming — that smoking damages health, for example — writers should state it with confidence: \"There is little doubt that…\".\nThe aim, then, is not to sound uncertain but to sound precise. A skilled writer says exactly as much as the evidence allows: no more, and no less.",
  perguntas=[
   ["How do B2 candidates tend to make claims?", "in absolute terms", ["in absolute terms", "with too much hedging", "without any opinion"]],
   ["Why do researchers use hedging?", "It reflects the limits of evidence.", ["It reflects the limits of evidence.", "They are not sure of anything.", "It makes texts longer."]],
   ["What do verbs like \"seem\" and \"tend to\" indicate?", "that something is generally but not always true", ["that something is generally but not always true", "that something is certain", "that something is false"]],
   ["What is the problem with too much hedging?", "The reader is unsure of what the writer believes.", ["The reader is unsure of what the writer believes.", "It is grammatically wrong.", "It is too short."]],
   ["What is the aim of hedging, according to the text?", "to sound precise", ["to sound precise", "to sound uncertain", "to avoid giving opinions"]],
  ],
  glossario=[["calibrate", "calibrar", "calibrar", "adjust exactly"], ["credible", "crível", "creíble", "believable"], ["soften", "suavizar", "suavizar", "make less strong"], ["qualify", "matizar, ressalvar", "matizar", "add limits to a statement"], ["overwhelming", "esmagador", "abrumador", "very strong or great"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Reescreva estas cinco afirmações absolutas (cerca de 120 palavras no total), atenuando as incertas e afirmando com confiança as comprovadas, e acrescente uma frase de explicação para cada: \"Video games make children violent.\" \"Smoking causes cancer.\" \"Online learning is better than classroom learning.\" \"All teenagers are addicted to their phones.\" \"Exercise improves mental health.\"",
   es="Reescribe estas cinco afirmaciones absolutas (unas 120 palabras en total), matizando las inciertas y afirmando con seguridad las demostradas, y añade una frase de explicación para cada una: \"Video games make children violent.\" \"Smoking causes cancer.\" \"Online learning is better than classroom learning.\" \"All teenagers are addicted to their phones.\" \"Exercise improves mental health.\"",
   en="Rewrite these five absolute claims (about 120 words in total), hedging the uncertain ones and asserting the proven ones confidently, and add one sentence of explanation for each: \"Video games make children violent.\" \"Smoking causes cancer.\" \"Online learning is better than classroom learning.\" \"All teenagers are addicted to their phones.\" \"Exercise improves mental health.\""),
  min=110, usar=["may", "There is little doubt that", "Research suggests", "to a certain extent", "tend to", "Arguably", "appear", "It is well established that"],
  modelo="1. Some violent video games may increase aggressive behaviour in certain children, although research findings are mixed and the effect appears to be small.\n2. There is little doubt that smoking causes cancer. The evidence from decades of medical research is overwhelming.\n3. Online learning is, to a certain extent, more flexible than classroom learning. However, many students tend to find it harder to stay motivated without face-to-face contact.\n4. Many teenagers spend several hours a day on their phones. Arguably, some show signs of dependence, but describing all of them as addicted is an overgeneralisation.\n5. It is well established that regular exercise improves mental health. Research suggests it can reduce symptoms of anxiety and depression.",
  dicas=dict(pt="1. Some… may…, although research findings are mixed and the effect appears to be… · 2. There is little doubt that… The evidence… is overwhelming · 3. … is, to a certain extent, … However, many… tend to… · 4. Many… Arguably, some…, but… is an overgeneralisation · 5. It is well established that… Research suggests…", es="1. Some… may…, although research findings are mixed and the effect appears to be… · 2. There is little doubt that… The evidence… is overwhelming · 3. … is, to a certain extent, … However, many… tend to… · 4. Many… Arguably, some…, but… is an overgeneralisation · 5. It is well established that… Research suggests…", en="1. Some… may…, although research findings are mixed and the effect appears to be… · 2. There is little doubt that… The evidence… is overwhelming · 3. … is, to a certain extent, … However, many… tend to… · 4. Many… Arguably, some…, but… is an overgeneralisation · 5. It is well established that… Research suggests…"),
 ),
 ex=[
  ["\"Social media ___ young people's mental health.\" Can you prove that?", "destroys", ["destroys", "destroy", "destruction"]],
  ["Then ___ it.", "hedge", ["hedge", "edge", "hedged"]],
  ["___ use of social media may have a negative effect.", "Excessive", ["Excessive", "Excess", "Exceed"]],
  ["With \"may\" and \"some\", Leire's sentence sounds much more ___.", "academic", ["academic", "academy", "academically"]],
  ["\"Research ___\", \"there appears to be a link\"…", "suggests", ["suggests", "suggest", "suggestion"]],
  ["…\"there ___ to be a link\"…", "appears", ["appears", "appear", "appearance"]],
  ["…\"young people ___ to\"…", "tend", ["tend", "tent", "attend"]],
  ["It is ___ the most important invention of the century.", "arguably", ["arguably", "argument", "arguing"]],
  ["To a certain ___.", "extent", ["extent", "extend", "extant"]],
  ["Up to a ___.", "point", ["point", "pint", "place"]],
  ["That's far too ___.", "cautious", ["cautious", "conscious", "caution"]],
  ["There is little ___ that air pollution damages health.", "doubt", ["doubt", "debt", "doubtful"]],
 ],
 ex2=[
  ["Be confident about what is well ___.", "established", ["established", "establishment", "establish"]],
  ["In many ___, the new system is an improvement.", "respects", ["respects", "respect", "aspects of"]],
  ["___, the plan has some weaknesses, but it is still the best option.", "Admittedly", ["Admittedly", "Admitted", "Admission"]],
  ["The results ___ that the treatment is effective, but more research is needed.", "indicate", ["indicate", "indicates", "indication"]],
  ["It is ___ that the climate is changing.", "undeniable", ["undeniable", "undeniably", "deniable"]],
  ["Smartphones are ___ responsible for the decline in reading.", "partly", ["partly", "partial", "party"]],
  ["Writers should not ___ every single claim.", "qualify", ["qualify", "quality", "quantify"]],
  ["A hedged claim is often more ___ than an absolute one.", "credible", ["credible", "incredible", "credit"]],
 ],
 falar=[
  ["Can you prove that?", "Você consegue provar isso?", "¿Puedes demostrarlo?"],
  ["Some studies say it does, others don't.", "Alguns estudos dizem que sim, outros não.", "Algunos estudios dicen que sí y otros que no."],
  ["Then hedge it.", "Então atenue.", "Entonces matízalo."],
  ["Excessive use of social media may have a negative effect.", "O uso excessivo das redes sociais pode ter um efeito negativo.", "El uso excesivo de las redes sociales puede tener un efecto negativo."],
  ["That sounds much more academic.", "Soa muito mais acadêmico.", "Suena mucho más académico."],
  ["There appears to be a link.", "Parece haver uma relação.", "Parece haber un vínculo."],
  ["It is arguably the most important invention of the century.", "É possivelmente a invenção mais importante do século.", "Es posiblemente el invento más importante del siglo."],
  ["Don't hedge everything!", "Não atenue tudo!", "¡No lo matices todo!"],
  ["There is little doubt that air pollution damages health.", "Há pouca dúvida de que a poluição do ar prejudica a saúde.", "No cabe duda de que la contaminación del aire daña la salud."],
  ["Hedge what is uncertain, and be confident about what is well established.", "Atenue o que é incerto e seja confiante sobre o que está bem estabelecido.", "Matiza lo que es incierto y sé rotundo con lo que está bien demostrado."],
 ],
 trans=[
  ["neg", "Leire can prove her claim.", ["Leire can't prove her claim.", "Leire cannot prove her claim."]],
  ["perg", "Research suggests a link.", ["Does research suggest a link?"]],
  ["sujeito", "Leire hedges her claims.", ["The best candidates hedge their claims."], "The best candidates"],
  ["corrigir", "All teenagers are addicted to their phones. (hedge)", ["Many teenagers appear to be dependent on their phones.", "Some teenagers may be addicted to their phones."]],
  ["corrigir", "It might perhaps possibly be that smoking is somewhat harmful. (state confidently)", ["There is little doubt that smoking is harmful.", "It is well established that smoking is harmful."]],
  ["corrigir", "To a certain extend, I agree.", ["To a certain extent, I agree."]],
  ["corrigir", "There is a little doubt that pollution damages health.", ["There is little doubt that pollution damages health."]],
  ["completar", "(…a saúde mental dos jovens) …young people's mental ___", ["health"]],
  ["completar", "(…até certo ponto) …to a certain ___", ["extent"]],
  ["completar", "(…as pesquisas sugerem) …research ___", ["suggests"]],
 ],
))

ES = {
 "…o limite de palavras do ensaio": "…el límite de palabras del ensayo",
 "…um ensaio de treino": "…un ensayo de práctica",
 "…o registro formal": "…el registro formal",
 "…o tópico frasal do segundo parágrafo": "…la frase temática del segundo párrafo",
 "…a tese do ensaio": "…la tesis del ensayo",
 "…um parágrafo do desenvolvimento": "…un párrafo del cuerpo",
 "…as palavras de referência": "…las palabras de referencia",
 "…os conectores avançados": "…los conectores avanzados",
 "…a rede de transporte": "…la red de transporte",
 "…uma preocupação crescente": "…una preocupación creciente",
 "…o impacto a longo prazo": "…el impacto a largo plazo",
 "…as áreas urbanas": "…las zonas urbanas",
 "…a saúde mental dos jovens": "…la salud mental de los jóvenes",
 "…até certo ponto": "…hasta cierto punto",
 "…as pesquisas sugerem": "…los estudios indican",
}

# Evans Languages — inglês v2 · C2 · Unidade 204 "Dados em palavras" · lições 2031–2035
L = []
HR = '<hr class="gram-sep">'

L.append(dict(
 id=2031, tit="The vast majority, roughly a third: proportions in words", pt="Proporções em palavras: vocabulário (a proportion, a share, a fraction, a third, a quarter, three in five, one in four, the vast majority, a large minority, a small minority, roughly half, a handful, almost all, hardly any, a response rate, a respondent) e como transformar porcentagens em frases claras (Almost nine in ten respondents… · Just over half of… · Only a third said… · A small but significant minority… · The proportion of… who… was…) — a câmara pede ao clube que apresente os resultados do inquérito aos moradores", es="Proporciones en palabras: vocabulario (a proportion, a share, a fraction, a third, a quarter, three in five, one in four, the vast majority, a large minority, a small minority, roughly half, a handful, almost all, hardly any, a response rate, a respondent) y cómo convertir porcentajes en frases claras (Almost nine in ten respondents… · Just over half of… · Only a third said… · A small but significant minority… · The proportion of… who… was…): el ayuntamiento pide al club que presente los resultados de la encuesta vecinal", en="Proportions in words: vocabulary (a proportion, a share, a fraction, a third, a quarter, three in five, one in four, the vast majority, a large minority, a small minority, roughly half, a handful, almost all, hardly any, a response rate, a respondent) and how to turn percentages into clear sentences (Almost nine in ten respondents… · Just over half of… · Only a third said… · A small but significant minority… · The proportion of… who… was…) — the council asks the club to present the residents' survey results",
 cenas=[dict(pt="Uma pilha de números", es="Un montón de números", en="A pile of numbers"), dict(pt="Nove em cada dez", es="Nueve de cada diez", en="Nine in ten")],
 dlg=[
  ["Iratxe", "The town council has asked the club a favour. They ran a residents' survey this autumn and want us to present the results at the open meeting in January, in plain language.", "A câmara municipal pediu um favor ao clube. Fizeram um inquérito aos moradores neste outono e querem que apresentemos os resultados na reunião aberta de janeiro, numa linguagem simples.", "El ayuntamiento le ha pedido un favor al club. Hizo una encuesta vecinal este otoño y quiere que presentemos los resultados en la reunión abierta de enero, en un lenguaje sencillo."],
  ["Gorka", "I've got the spreadsheet. Six hundred and twelve questionnaires sent, three hundred and forty-one returned. That's a response rate of fifty-six per cent.", "Estou com a planilha. Seiscentos e doze questionários enviados, trezentos e quarenta e um devolvidos. Isso dá uma taxa de resposta de cinquenta e seis por cento.", "Tengo la hoja de cálculo. Seiscientos doce cuestionarios enviados, trescientos cuarenta y uno devueltos. Eso es una tasa de respuesta del cincuenta y seis por ciento."],
  ["Raj", "That's very good for a postal survey. In words: \"just over half of households replied\".", "Isso é muito bom para um inquérito por correio. Em palavras: \"pouco mais da metade das famílias respondeu\".", "Es muy bueno para una encuesta por correo. En palabras: \"algo más de la mitad de los hogares respondió\"."],
  ["Pau", "Next: eighty-nine per cent are satisfied with the library.", "Próximo: oitenta e nove por cento estão satisfeitos com a biblioteca.", "Siguiente: el ochenta y nueve por ciento está satisfecho con la biblioteca."],
  ["Iratxe", "\"Almost nine in ten respondents are satisfied with the library.\" I may frame that and hang it on the wall.", "\"Quase nove em cada dez participantes estão satisfeitos com a biblioteca.\" Talvez eu emoldure isso e pendure na parede.", "\"Casi nueve de cada diez encuestados están satisfechos con la biblioteca\". A lo mejor lo enmarco y lo cuelgo en la pared."],
  ["Lucía", "And the bus service: thirty-four per cent satisfied. \"Only about a third of residents are satisfied with the bus service.\" The word \"only\" tells people how to read it.", "E o serviço de ônibus: trinta e quatro por cento satisfeitos. \"Apenas cerca de um terço dos moradores está satisfeito com o serviço de ônibus.\" A palavra \"apenas\" diz às pessoas como interpretar.", "Y el servicio de autobús: un treinta y cuatro por ciento satisfecho. \"Solo alrededor de un tercio de los vecinos está satisfecho con el servicio de autobús\". La palabra \"solo\" le dice a la gente cómo leerlo."],
  ["Mr Callan", "Be careful with that. \"Only\" is a judgement. It's fair here, but don't use it to make a number sound worse than it is.", "Cuidado com isso. \"Apenas\" é um julgamento. Aqui é justo, mas não use para fazer um número parecer pior do que é.", "Ojo con eso. \"Solo\" es un juicio. Aquí es justo, pero no lo uses para que una cifra parezca peor de lo que es."],
  ["Amaia", "And what about the eight per cent who said they'd consider leaving the village in the next five years?", "E os oito por cento que disseram que pensariam em sair da aldeia nos próximos cinco anos?", "¿Y el ocho por ciento que dijo que se plantearía dejar el pueblo en los próximos cinco años?"],
 ],
 cena2=[
  ["Raj", "\"A small but significant minority, around one in twelve households, would consider leaving.\" Small, but in a village it's dozens of families.", "\"Uma minoria pequena mas significativa, cerca de uma em cada doze famílias, pensaria em sair.\" Pequena, mas numa aldeia são dezenas de famílias.", "\"Una minoría pequeña pero significativa, alrededor de uno de cada doce hogares, se plantearía irse\". Pequeña, pero en un pueblo son decenas de familias."],
  ["Gorka", "Twenty-seven, to be exact. I'd write the real number too. People remember \"twenty-seven families\" better than \"eight per cent\".", "Vinte e sete, para ser exato. Eu escreveria o número real também. As pessoas lembram mais de \"vinte e sete famílias\" do que de \"oito por cento\".", "Veintisiete, para ser exactos. Yo escribiría también la cifra real. La gente recuerda mejor \"veintisiete familias\" que \"un ocho por ciento\"."],
  ["Teodoro", "And the cooperative shop? What does the survey say about us?", "E a loja da cooperativa? O que o inquérito diz sobre nós?", "¿Y la tienda de la cooperativa? ¿Qué dice la encuesta de nosotros?"],
  ["Mrs Goñi", "Hardly anyone complained, Teodoro. A handful mentioned the price of organic eggs. I was one of the handful.", "Quase ninguém reclamou, Teodoro. Um punhado mencionou o preço dos ovos orgânicos. Eu fui uma do punhado.", "Casi nadie se quejó, Teodoro. Un puñado mencionó el precio de los huevos ecológicos. Yo era una del puñado."],
 ],
 voc=[
  ["residents' survey", "inquérito aos moradores", "encuesta vecinal", "a survey of the people living in a place"],
  ["plain language", "linguagem simples", "lenguaje sencillo", "clear, simple words"],
  ["spreadsheet", "planilha", "hoja de cálculo", "a computer table of numbers"],
  ["questionnaire", "questionário", "cuestionario", "a set of written questions"],
  ["response rate", "taxa de resposta", "tasa de respuesta", "the percentage of people who reply"],
  ["postal", "por correio", "por correo", "sent by post"],
  ["just over", "pouco mais de", "algo más de", "slightly more than"],
  ["respondent", "participante (que responde)", "encuestado", "a person who answers a survey"],
  ["frame", "emoldurar", "enmarcar", "put in a frame"],
  ["a third", "um terço", "un tercio", "one of three equal parts"],
  ["judgement", "julgamento", "juicio", "an opinion or evaluation"],
  ["consider", "pensar em", "plantearse", "think about doing"],
  ["minority", "minoria", "minoría", "the smaller part of a group"],
  ["dozens", "dezenas", "decenas", "many, in groups of twelve"],
  ["hardly anyone", "quase ninguém", "casi nadie", "almost nobody"],
  ["handful", "punhado", "puñado", "a small number"],
 ],
 gram=dict(
  pt="<b>De porcentagem a palavras</b><br>• 89% → <i>almost nine in ten</i> · 56% → <i>just over half</i> · 34% → <i>about a third</i> · 25% → <i>a quarter / one in four</i> · 8% → <i>around one in twelve</i><br>• 95%+ → <i>almost all / the vast majority</i> · 40–45% → <i>a large minority</i> · 2–3% → <i>a handful / hardly any</i>" + HR +
     "<b>Estruturas</b><br>• <i>Almost nine in ten respondents are satisfied with…</i><br>• <i>The proportion of households that replied was 56%.</i><br>• <i>A small but significant minority would consider…</i><br>• <i>Only about a third of residents…</i>" + HR +
     "<b>Concordância</b><br>• <i>A third of residents <b>are</b>…</i> (plural com substantivo contável) · <i>Half of the money <b>is</b>…</i> (singular com incontável)" + HR +
     "<b>Cuidado com o julgamento</b><br>• <i>only, as many as, a mere, no fewer than</i> orientam o leitor · use com justiça · combine porcentagem com número real: <i>27 families</i>",
  es="<b>Del porcentaje a las palabras</b><br>• 89% → <i>almost nine in ten</i> · 56% → <i>just over half</i> · 34% → <i>about a third</i> · 25% → <i>a quarter / one in four</i> · 8% → <i>around one in twelve</i><br>• 95%+ → <i>almost all / the vast majority</i> · 40–45% → <i>a large minority</i> · 2–3% → <i>a handful / hardly any</i>" + HR +
     "<b>Estructuras</b><br>• <i>Almost nine in ten respondents are satisfied with…</i><br>• <i>The proportion of households that replied was 56%.</i><br>• <i>A small but significant minority would consider…</i><br>• <i>Only about a third of residents…</i>" + HR +
     "<b>Concordancia</b><br>• <i>A third of residents <b>are</b>…</i> (plural con sustantivo contable) · <i>Half of the money <b>is</b>…</i> (singular con incontable)" + HR +
     "<b>Ojo con el juicio</b><br>• <i>only, as many as, a mere, no fewer than</i> orientan al lector · úsalos con justicia · combina porcentaje y cifra real: <i>27 families</i>",
  en="89% → almost nine in ten · 56% → just over half · 34% → about a third · 8% → around one in twelve" + HR +
     "<i>Almost nine in ten respondents… · The proportion of… was… · A small but significant minority… · Only about a third…</i>" + HR +
     "<i>A third of residents are… · Half of the money is…</i>" + HR +
     "<i>only · as many as · a mere</i> = judgement · add real numbers",
 ),
 leitura=dict(
  tit="Why words for numbers matter",
  texto="Numbers are often described as objective, but the words used to present them can strongly influence how they are understood. Researchers in psychology and risk communication have shown that the same statistical information can lead to different judgements depending on how it is framed. In a classic set of experiments published in 1981, Amos Tversky and Daniel Kahneman found that people's choices between options changed when identical outcomes were described in terms of lives saved rather than lives lost. Such framing effects have since been documented in many areas, including health, finance and public policy.\n\nExpressing proportions in natural language is a common way to make data more accessible. Phrases such as \"one in four\" or \"almost nine in ten\" are often easier for general audiences to grasp than percentages, and some research on health communication suggests that natural frequencies, such as \"10 out of 1,000 people\", can be understood more accurately than percentages or probabilities, particularly by people with limited numerical skills. Public statistical agencies, including the Office for National Statistics in the United Kingdom, publish guidance encouraging clear and consistent descriptions of figures for non-specialist readers.\n\nHowever, verbal descriptions introduce choices that can shape interpretation. Quantifiers such as \"only\", \"just\", \"as many as\" and \"a staggering\" carry evaluative meaning: describing 30 per cent as \"only a third\" suggests the figure is disappointingly low, while \"as many as a third\" suggests it is surprisingly high. Terms such as \"majority\" and \"minority\" can also be used loosely; writers are generally advised to reserve \"majority\" for figures above 50 per cent and to use more precise terms where possible.\n\nThe base of a percentage is equally important. A figure of 56 per cent means little unless readers know what it is a percentage of: all residents, all respondents, or all households contacted. Survey reports typically state the number of respondents and the response rate, since a low response rate may mean that those who replied differ systematically from those who did not, a problem known as non-response bias.\n\nGood practice in presenting survey data therefore combines several elements: a clear statement of the base, a percentage or proportion expressed in accessible language, the absolute number where useful, and a cautious, fair choice of evaluative words. Together, these allow readers to understand both the size of a figure and its significance.",
  perguntas=[
   ["What did Tversky and Kahneman find in 1981?", "Choices changed depending on how identical outcomes were described.", ["Choices changed depending on how identical outcomes were described.", "People always ignore numbers.", "Percentages are always misunderstood."]],
   ["What are natural frequencies?", "expressions such as 10 out of 1,000 people", ["expressions such as 10 out of 1,000 people", "percentages above 50", "numbers written in words"]],
   ["What does describing 30 per cent as only a third suggest?", "that the figure is disappointingly low", ["that the figure is disappointingly low", "that the figure is surprisingly high", "nothing at all"]],
   ["Why is the base of a percentage important?", "Readers need to know what it is a percentage of.", ["Readers need to know what it is a percentage of.", "It makes the number bigger.", "It is required by law."]],
   ["What is non-response bias?", "a difference between those who replied and those who did not", ["a difference between those who replied and those who did not", "a mistake in typing numbers", "a refusal to publish results"]],
  ],
  glossario=[["framing", "enquadramento", "encuadre", "the way information is presented"], ["quantifier", "quantificador", "cuantificador", "a word expressing quantity"], ["staggering", "espantoso", "asombroso", "extremely surprising"], ["loosely", "de forma imprecisa", "a la ligera", "not exactly"], ["systematically", "sistematicamente", "sistemáticamente", "in a consistent, non-random way"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um parágrafo (cerca de 150 palavras) apresentando os resultados de um inquérito real ou inventado (na escola, no trabalho, no prédio, num grupo): diga a base e a taxa de resposta, transforme pelo menos cinco porcentagens em expressões como \"quase nove em cada dez\" ou \"cerca de um terço\", inclua números reais e use palavras de avaliação com justiça. Use pelo menos oito expressões da lição.",
   es="Escribe un párrafo (unas 150 palabras) presentando los resultados de una encuesta real o inventada (en el colegio, en el trabajo, en el edificio, en un grupo): indica la base y la tasa de respuesta, convierte al menos cinco porcentajes en expresiones como \"casi nueve de cada diez\" o \"alrededor de un tercio\", incluye cifras reales y usa las palabras valorativas con justicia. Usa al menos ocho expresiones de la lección.",
   en="Write a paragraph (about 150 words) presenting the results of a real or invented survey (at school, at work, in your building, in a group): state the base and response rate, turn at least five percentages into expressions such as \"almost nine in ten\" or \"about a third\", include real numbers and use evaluative words fairly. Use at least eight expressions from the lesson."),
  min=150, usar=["response rate", "just over half", "Almost nine in ten", "about a third", "one in four", "A small but significant minority", "Hardly any", "respondents"],
  modelo="Last month, our company in Belo Horizonte surveyed all 240 employees about the new hybrid working policy, and 132 replied, a response rate of 55 per cent. In other words, just over half of the staff took part. Almost nine in ten respondents said that working from home two days a week had improved their work-life balance. However, only about a third felt that communication within teams had stayed as good as before, which suggests that this is the main area to work on. Around one in four said they would like a third day at home, while a quarter preferred to return to the office full-time. A small but significant minority, eleven people in total, reported that they lacked a suitable space to work at home. Hardly any respondents, just three, wanted to abolish the policy altogether. Overall, the results show strong support for hybrid working, with clear concerns about communication.",
  dicas=dict(pt="Last month, … surveyed… about…, and… replied, a response rate of… · In other words, just over half of… · Almost nine in ten respondents said that… · However, only about a third felt that…, which suggests that… · Around one in four said…, while… · A small but significant minority, … in total, reported that… · Hardly any respondents, just…, wanted to… · Overall, the results show…", es="Last month, … surveyed… about…, and… replied, a response rate of… · In other words, just over half of… · Almost nine in ten respondents said that… · However, only about a third felt that…, which suggests that… · Around one in four said…, while… · A small but significant minority, … in total, reported that… · Hardly any respondents, just…, wanted to… · Overall, the results show…", en="Last month, … surveyed… about…, and… replied, a response rate of… · In other words, just over half of… · Almost nine in ten respondents said that… · However, only about a third felt that…, which suggests that… · Around one in four said…, while… · A small but significant minority, … in total, reported that… · Hardly any respondents, just…, wanted to… · Overall, the results show…"),
 ),
 ex=[
  ["They ran a residents' ___.", "survey", ["survey", "surgery", "service"]],
  ["In ___ language.", "plain", ["plain", "plane", "plan"]],
  ["I've got the ___.", "spreadsheet", ["spreadsheet", "bedsheet", "spreadshot"]],
  ["Six hundred and twelve ___ sent.", "questionnaires", ["questionnaires", "questioners", "quarantines"]],
  ["A response ___ of fifty-six per cent.", "rate", ["rate", "rat", "ratio's"]],
  ["Very good for a ___ survey.", "postal", ["postal", "portal", "pastoral"]],
  ["___ over half of households replied.", "Just", ["Just", "Must", "Jest"]],
  ["Almost nine in ten ___.", "respondents", ["respondents", "respondent's", "residences"]],
  ["\"Only\" is a ___.", "judgement", ["judgement", "judge's", "jurisdiction"]],
  ["A small but significant ___.", "minority", ["minority", "majority's", "minister"]],
  ["___ anyone complained.", "Hardly", ["Hardly", "Hard", "Harshly"]],
  ["A ___ mentioned the price of eggs.", "handful", ["handful", "handle", "headful"]],
 ],
 ex2=[
  ["Such ___ effects.", "framing", ["framing", "farming", "flaming"]],
  ["___ such as \"only\" and \"just\".", "Quantifiers", ["Quantifiers", "Qualifiers's", "Quarterlies"]],
  ["\"A ___\" figure.", "staggering", ["staggering", "staggered", "swaggering"]],
  ["Terms used ___.", "loosely", ["loosely", "lousily", "lovely"]],
  ["Those who replied differ ___.", "systematically", ["systematically", "sympathetically", "symmetrically"]],
  ["Almost nobody: hardly ___.", "anyone", ["anyone", "anyway", "anything's"]],
  ["A small number: a ___.", "handful", ["handful", "mouthful", "handbook"]],
  ["A computer table of numbers: a ___.", "spreadsheet", ["spreadsheet", "spreadsheet's", "worksheet's"]],
 ],
 falar=[
  ["The council has asked the club a favour.", "A câmara pediu um favor ao clube.", "El ayuntamiento le ha pedido un favor al club."],
  ["That's very good for a postal survey.", "Isso é muito bom para um inquérito por correio.", "Es muy bueno para una encuesta por correo."],
  ["Just over half of households replied.", "Pouco mais da metade das famílias respondeu.", "Algo más de la mitad de los hogares respondió."],
  ["I may frame that and hang it on the wall.", "Talvez eu emoldure isso e pendure na parede.", "A lo mejor lo enmarco y lo cuelgo en la pared."],
  ["The word only tells people how to read it.", "A palavra apenas diz às pessoas como interpretar.", "La palabra solo le dice a la gente cómo leerlo."],
  ["Only is a judgement.", "Apenas é um julgamento.", "Solo es un juicio."],
  ["In a village it's dozens of families.", "Numa aldeia são dezenas de famílias.", "En un pueblo son decenas de familias."],
  ["Twenty-seven, to be exact.", "Vinte e sete, para ser exato.", "Veintisiete, para ser exactos."],
  ["What does the survey say about us?", "O que o inquérito diz sobre nós?", "¿Qué dice la encuesta de nosotros?"],
  ["I was one of the handful.", "Eu fui uma do punhado.", "Yo era una del puñado."],
 ],
 trans=[
  ["neg", "Most households replied to the survey.", ["Most households didn't reply to the survey.", "Most households did not reply to the survey."]],
  ["perg", "The residents are satisfied with the library.", ["Are the residents satisfied with the library?"]],
  ["sujeito", "The respondent is satisfied with the bus service.", ["The respondents are satisfied with the bus service."], "The respondents"],
  ["corrigir", "A third of residents is satisfied with the buses.", ["A third of residents are satisfied with the buses."]],
  ["corrigir", "Almost nine of ten respondents are satisfied.", ["Almost nine in ten respondents are satisfied.", "Almost nine out of ten respondents are satisfied."]],
  ["corrigir", "Hardly nobody complained.", ["Hardly anybody complained.", "Hardly anyone complained."]],
  ["corrigir", "Just over the half of households replied.", ["Just over half of households replied.", "Just over half of the households replied."]],
  ["completar", "(…o inquérito da câmara) …the council's ___", ["survey"]],
  ["completar", "(…a planilha do Gorka) …Gorka's ___", ["spreadsheet"]],
  ["completar", "(…a reunião aberta de janeiro) …the open meeting in ___", ["January"]],
 ],
))

L.append(dict(
 id=2032, tit="Up from, down by: change over time", pt="Mudanças ao longo do tempo: vocabulário (to double, to halve, to treble, a threefold increase, a decline, a drop, a surge, to level off, to recover, over the period, since, compared with, up from, down from, by, percentage points, per cent, a long-term trend, a short-term fluctuation) e como descrever mudanças com precisão (The figure rose from… to… · up from… in 1996 · fell by five percentage points · has almost doubled since… · The proportion has remained stable at around…) — trinta anos de dados da população de Irurtzun", es="Cambios a lo largo del tiempo: vocabulario (to double, to halve, to treble, a threefold increase, a decline, a drop, a surge, to level off, to recover, over the period, since, compared with, up from, down from, by, percentage points, per cent, a long-term trend, a short-term fluctuation) y cómo describir los cambios con precisión (The figure rose from… to… · up from… in 1996 · fell by five percentage points · has almost doubled since… · The proportion has remained stable at around…): treinta años de datos de población de Irurtzun", en="Change over time: vocabulary (to double, to halve, to treble, a threefold increase, a decline, a drop, a surge, to level off, to recover, over the period, since, compared with, up from, down from, by, percentage points, per cent, a long-term trend, a short-term fluctuation) and how to describe change precisely (The figure rose from… to… · up from… in 1996 · fell by five percentage points · has almost doubled since… · The proportion has remained stable at around…) — thirty years of Irurtzun population data",
 cenas=[dict(pt="Trinta anos", es="Treinta años", en="Thirty years"), dict(pt="Pontos percentuais", es="Puntos porcentuales", en="Percentage points")],
 dlg=[
  ["Gorka", "The council also gave us population figures from 1996 to 2026. In 1996, fourteen per cent of residents were over sixty-five. Now it's twenty-three per cent.", "A câmara também nos deu dados da população de 1996 a 2026. Em 1996, catorze por cento dos moradores tinham mais de sessenta e cinco anos. Agora são vinte e três por cento.", "El ayuntamiento también nos ha dado datos de población de 1996 a 2026. En 1996, el catorce por ciento de los vecinos tenía más de sesenta y cinco años. Ahora es el veintitrés por ciento."],
  ["Amaia", "So it rose by nine per cent.", "Então subiu nove por cento.", "O sea, que subió un nueve por ciento."],
  ["Raj", "Careful. It rose by nine percentage points. In relative terms, that's an increase of about sixty-four per cent. Those are very different statements.", "Cuidado. Subiu nove pontos percentuais. Em termos relativos, é um aumento de cerca de sessenta e quatro por cento. São afirmações muito diferentes.", "Cuidado. Subió nueve puntos porcentuales. En términos relativos, es un aumento de alrededor del sesenta y cuatro por ciento. Son afirmaciones muy distintas."],
  ["Pau", "Percentage points for the difference between two percentages. Per cent for relative change. Journalists mix them up all the time.", "Pontos percentuais para a diferença entre duas porcentagens. Por cento para a mudança relativa. Os jornalistas confundem isso o tempo todo.", "Puntos porcentuales para la diferencia entre dos porcentajes. Por ciento para el cambio relativo. Los periodistas los confunden constantemente."],
  ["Gorka", "Next: the number of children under ten fell from three hundred and ten in 1996 to two hundred and five in 2016, then recovered to two hundred and forty in 2026.", "Próximo: o número de crianças com menos de dez anos caiu de trezentas e dez em 1996 para duzentas e cinco em 2016, e depois se recuperou para duzentas e quarenta em 2026.", "Siguiente: el número de niños menores de diez años bajó de trescientos diez en 1996 a doscientos cinco en 2016, y luego se recuperó hasta doscientos cuarenta en 2026."],
  ["Lucía", "Two more soon. Make that two hundred and forty-two in March.", "Mais dois em breve. Pode contar duzentas e quarenta e duas em março.", "Dos más dentro de poco. Pon doscientos cuarenta y dos en marzo."],
  ["Mr Callan", "So: \"After falling by a third over twenty years, the number of young children has recovered since 2016, though it remains below its 1996 level.\" That captures the shape without listing every year.", "Então: \"Depois de cair um terço em vinte anos, o número de crianças pequenas se recuperou desde 2016, embora continue abaixo do nível de 1996.\" Isso capta a forma sem listar todos os anos.", "Entonces: \"Tras caer un tercio en veinte años, el número de niños pequeños se ha recuperado desde 2016, aunque sigue por debajo del nivel de 1996\". Eso recoge la forma sin enumerar todos los años."],
  ["Iratxe", "And library members? We had a hundred and fifty in 2006 and three hundred and ten now.", "E os sócios da biblioteca? Tínhamos cento e cinquenta em 2006 e trezentos e dez agora.", "¿Y los socios de la biblioteca? Teníamos ciento cincuenta en 2006 y trescientos diez ahora."],
 ],
 cena2=[
  ["Raj", "\"Library membership has more than doubled over the past twenty years, up from a hundred and fifty in 2006 to three hundred and ten today.\"", "\"O número de sócios da biblioteca mais que dobrou nos últimos vinte anos, passando de cento e cinquenta em 2006 para trezentos e dez hoje.\"", "\"El número de socios de la biblioteca se ha más que duplicado en los últimos veinte años, pasando de ciento cincuenta en 2006 a trescientos diez hoy\"."],
  ["Iratxe", "\"More than doubled\". I'm adding that to the framed nine in ten.", "\"Mais que dobrou\". Vou acrescentar isso ao quadro dos nove em cada dez.", "\"Se ha más que duplicado\". Lo añado al cuadro de los nueve de cada diez."],
  ["Gorka", "One warning: the 2020 figures show a strange drop in everything. That's the pandemic, a short-term fluctuation, not a trend.", "Um aviso: os números de 2020 mostram uma queda estranha em tudo. É a pandemia, uma oscilação de curto prazo, não uma tendência.", "Una advertencia: las cifras de 2020 muestran una caída rara en todo. Es la pandemia, una fluctuación a corto plazo, no una tendencia."],
  ["Mrs Goñi", "In 1956 there were forty children in my street alone. Now there are three, and two of them are Lucía's, and they haven't arrived yet.", "Em 1956 havia quarenta crianças só na minha rua. Agora são três, e duas delas são da Lucía, e ainda nem chegaram.", "En 1956 había cuarenta niños solo en mi calle. Ahora hay tres, y dos son de Lucía, y todavía no han llegado."],
 ],
 voc=[
  ["population figures", "dados da população", "datos de población", "numbers about how many people live somewhere"],
  ["percentage point", "ponto percentual", "punto porcentual", "the unit for the difference between percentages"],
  ["relative", "relativo", "relativo", "compared with the starting value"],
  ["mix up", "confundir", "confundir", "confuse one thing with another"],
  ["fall", "cair", "bajar", "become lower"],
  ["recover", "recuperar-se", "recuperarse", "return to a better level"],
  ["remain", "continuar, permanecer", "seguir", "stay"],
  ["below", "abaixo de", "por debajo de", "lower than"],
  ["level", "nível", "nivel", "an amount or position on a scale"],
  ["shape", "forma", "forma", "the general pattern"],
  ["membership", "número de sócios", "número de socios", "the members of an organisation"],
  ["double", "dobrar", "duplicarse", "become twice as large"],
  ["up from", "passando de, acima de", "frente a", "increased compared with"],
  ["drop", "queda", "caída", "a fall"],
  ["fluctuation", "oscilação", "fluctuación", "a change up and down"],
  ["trend", "tendência", "tendencia", "a general direction of change"],
 ],
 gram=dict(
  pt="<b>Pontos percentuais × por cento</b><br>• 14% → 23%: <i>rose by nine <b>percentage points</b></i> (diferença absoluta)<br>• o mesmo em termos relativos: <i>an increase of about 64 <b>per cent</b></i>" + HR +
     "<b>Preposições</b><br>• <i>rose <b>from</b> 150 <b>to</b> 310</i> · <i>rose <b>by</b> nine points</i> · <i>peaked <b>at</b>…</i><br>• <i>310 today, <b>up from</b> 150 in 2006</i> · <i><b>down from</b>…</i> · <i><b>compared with</b> 1996</i>" + HR +
     "<b>Verbos de multiplicação</b><br>• <i>double, treble/triple, halve</i> · <i>more than doubled · almost halved</i><br>• <i>a threefold increase</i> · <i>a fall of a third</i>" + HR +
     "<b>Present perfect para mudanças até agora</b><br>• <i>has more than doubled since 2006 · has recovered since 2016</i><br>• <b>forma, não lista</b>: <i>After falling by a third over twenty years, the number has recovered, though it remains below its 1996 level.</i>",
  es="<b>Puntos porcentuales × por ciento</b><br>• 14% → 23%: <i>rose by nine <b>percentage points</b></i> (diferencia absoluta)<br>• lo mismo en términos relativos: <i>an increase of about 64 <b>per cent</b></i>" + HR +
     "<b>Preposiciones</b><br>• <i>rose <b>from</b> 150 <b>to</b> 310</i> · <i>rose <b>by</b> nine points</i> · <i>peaked <b>at</b>…</i><br>• <i>310 today, <b>up from</b> 150 in 2006</i> · <i><b>down from</b>…</i> · <i><b>compared with</b> 1996</i>" + HR +
     "<b>Verbos de multiplicación</b><br>• <i>double, treble/triple, halve</i> · <i>more than doubled · almost halved</i><br>• <i>a threefold increase</i> · <i>a fall of a third</i>" + HR +
     "<b>Present perfect para cambios hasta ahora</b><br>• <i>has more than doubled since 2006 · has recovered since 2016</i><br>• <b>forma, no lista</b>: <i>After falling by a third over twenty years, the number has recovered, though it remains below its 1996 level.</i>",
  en="Percentage points vs per cent" + HR +
     "<i>from… to… · by… · up from… · down from… · compared with…</i>" + HR +
     "<i>double · treble · halve · a threefold increase</i>" + HR +
     "Present perfect · describe the shape, not every year",
 ),
 leitura=dict(
  tit="Points, per cent and the shape of change",
  texto="Describing how quantities change over time is one of the most common tasks in reporting data, and also one of the most frequent sources of confusion. A particularly common error involves the difference between percentage points and per cent. If unemployment rises from 5 per cent to 7 per cent, it has increased by two percentage points, but in relative terms it has risen by 40 per cent. Both statements are true, but they give very different impressions, and confusing them can mislead readers. Statistical agencies and style guides for journalists, including those of major news organisations, specifically warn against this mistake.\n\nThe distinction between absolute and relative change matters in many fields. In health communication, for example, a treatment that reduces the risk of a disease from 2 in 100 to 1 in 100 can be described as halving the risk, a 50 per cent relative reduction, or as reducing it by one percentage point. Researchers studying risk communication have found that relative figures tend to sound more impressive and can influence decisions, which is why many guidelines recommend reporting absolute figures alongside relative ones.\n\nThe choice of time period also shapes the story that data appear to tell. Starting a comparison in an unusually high or low year can exaggerate or hide a trend, a practice sometimes called cherry-picking. Short-term fluctuations, caused by events such as economic shocks, extreme weather or, more recently, the COVID-19 pandemic, may obscure longer-term patterns. Analysts therefore often present data over longer periods, use averages across several years or explicitly note unusual years.\n\nVerbal descriptions of change benefit from capturing the overall shape rather than listing every value. Phrases such as \"rose steadily\", \"fell sharply before recovering\" or \"levelled off\" summarise patterns that readers would otherwise have to reconstruct from figures. Comparisons with a reference point, such as \"up from\" or \"below its 1996 level\", help readers see the direction and size of change at a glance.\n\nPrecise use of multiplicative language is also important. \"Doubled\" means increased to twice the original value, an increase of 100 per cent, while expressions such as \"three times more\" are considered ambiguous by some style guides, since readers may interpret them either as three times as much or as four times the original. Clear wording, anchored in specific figures, helps avoid such misunderstandings.",
  perguntas=[
   ["If unemployment rises from 5 to 7 per cent, how has it changed?", "by two percentage points, or 40 per cent in relative terms", ["by two percentage points, or 40 per cent in relative terms", "by two per cent only", "by seven percentage points"]],
   ["Why do many guidelines recommend reporting absolute figures?", "Relative figures can sound more impressive and influence decisions.", ["Relative figures can sound more impressive and influence decisions.", "Absolute figures are always larger.", "Relative figures are illegal."]],
   ["What is cherry-picking in this context?", "choosing an unusual starting year to exaggerate or hide a trend", ["choosing an unusual starting year to exaggerate or hide a trend", "collecting data from farms", "using long periods"]],
   ["Why are verbal descriptions of overall shape useful?", "They summarise patterns readers would otherwise reconstruct.", ["They summarise patterns readers would otherwise reconstruct.", "They replace all numbers.", "They hide the data."]],
   ["Why do some style guides consider three times more ambiguous?", "Readers may interpret it as three or four times the original.", ["Readers may interpret it as three or four times the original.", "It is too informal.", "It refers only to money."]],
  ],
  glossario=[["impression", "impressão", "impresión", "an idea formed about something"], ["alongside", "junto com", "junto a", "together with"], ["cherry-picking", "escolha seletiva", "selección interesada", "choosing only favourable examples"], ["shock", "choque", "conmoción, crisis", "a sudden harmful event"], ["anchored", "ancorado", "anclado", "firmly fixed"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um parágrafo (cerca de 150 palavras) descrevendo como alguns números mudaram ao longo de vários anos na sua cidade, empresa ou área (população, preços, alunos, usuários): use pontos percentuais e porcentagens relativas corretamente, preposições como from/to/by/up from, verbos como double ou halve, e descreva a forma geral, mencionando uma oscilação de curto prazo. Use pelo menos oito expressões da lição.",
   es="Escribe un párrafo (unas 150 palabras) describiendo cómo han cambiado algunas cifras a lo largo de varios años en tu ciudad, empresa o campo (población, precios, alumnos, usuarios): usa correctamente puntos porcentuales y porcentajes relativos, preposiciones como from/to/by/up from, verbos como double o halve, y describe la forma general, mencionando una fluctuación a corto plazo. Usa al menos ocho expresiones de la lección.",
   en="Write a paragraph (about 150 words) describing how some figures have changed over several years in your town, company or field (population, prices, students, users): use percentage points and relative percentages correctly, prepositions such as from/to/by/up from, verbs such as double or halve, and describe the overall shape, mentioning a short-term fluctuation. Use at least eight expressions from the lesson."),
  min=150, usar=["percentage points", "per cent", "rose from", "up from", "more than doubled", "fell by", "short-term fluctuation", "remains below"],
  modelo="Between 2006 and 2026, the number of students at my old secondary school in Campina Grande changed in interesting ways. Total enrolment fell by about a fifth during the first decade, from 1,200 to 960, mainly because families moved to larger cities. Since 2016, however, it has recovered to 1,080, though it remains below its 2006 level. At the same time, the proportion of students going on to university rose from 22 to 41 per cent, an increase of nineteen percentage points. In relative terms, that is a rise of 86 per cent, so the share has almost doubled. The number of students taking the technical course in computing has more than doubled, reaching 230 this year, up from 105 in 2016. The figures for 2020 and 2021 show a sharp drop in attendance, but this was a short-term fluctuation caused by the pandemic rather than part of the long-term trend.",
  dicas=dict(pt="Between… and…, the number of… changed in interesting ways · Total… fell by about…, from… to…, mainly because… · Since…, however, it has recovered to…, though it remains below its… level · … rose from… to… per cent, an increase of… percentage points · In relative terms, that is a rise of… per cent · … has more than doubled, reaching…, up from… in… · The figures for… show…, but this was a short-term fluctuation…", es="Between… and…, the number of… changed in interesting ways · Total… fell by about…, from… to…, mainly because… · Since…, however, it has recovered to…, though it remains below its… level · … rose from… to… per cent, an increase of… percentage points · In relative terms, that is a rise of… per cent · … has more than doubled, reaching…, up from… in… · The figures for… show…, but this was a short-term fluctuation…", en="Between… and…, the number of… changed in interesting ways · Total… fell by about…, from… to…, mainly because… · Since…, however, it has recovered to…, though it remains below its… level · … rose from… to… per cent, an increase of… percentage points · In relative terms, that is a rise of… per cent · … has more than doubled, reaching…, up from… in… · The figures for… show…, but this was a short-term fluctuation…"),
 ),
 ex=[
  ["The council gave us population ___.", "figures", ["figures", "fingers", "fixtures"]],
  ["It rose by nine percentage ___.", "points", ["points", "pints", "prints"]],
  ["In ___ terms, that's an increase of 64%.", "relative", ["relative", "relevant", "reliable"]],
  ["Journalists ___ them up all the time.", "mix", ["mix", "fix", "mess"]],
  ["The number of children ___ from 310 to 205.", "fell", ["fell", "felt", "filled"]],
  ["Then it ___ to 240.", "recovered", ["recovered", "rediscovered", "removed"]],
  ["It ___ below its 1996 level.", "remains", ["remains", "reminds", "remarks"]],
  ["That captures the ___ without listing every year.", "shape", ["shape", "sheep", "shame"]],
  ["Library ___ has more than doubled.", "membership", ["membership", "memberships's", "partnership"]],
  ["___ from 150 in 2006.", "Up", ["Up", "On", "Off"]],
  ["A strange ___ in everything.", "drop", ["drop", "drip", "droop"]],
  ["A short-term ___, not a trend.", "fluctuation", ["fluctuation", "flotation", "fluency"]],
 ],
 ex2=[
  ["They give very different ___.", "impressions", ["impressions", "impressionists", "expressions"]],
  ["Absolute figures ___ relative ones.", "alongside", ["alongside", "aside", "along"]],
  ["A practice called cherry-___.", "picking", ["picking", "packing", "pecking"]],
  ["Economic ___.", "shocks", ["shocks", "socks", "shacks"]],
  ["Wording ___ in specific figures.", "anchored", ["anchored", "angered", "anchovy's"]],
  ["Become twice as large: ___.", "double", ["double", "dabble", "doubt"]],
  ["A general direction of change: a ___.", "trend", ["trend", "tread", "tend"]],
  ["Return to a better level: ___.", "recover", ["recover", "discover", "uncover"]],
 ],
 falar=[
  ["So it rose by nine per cent.", "Então subiu nove por cento.", "O sea, que subió un nueve por ciento."],
  ["Those are very different statements.", "São afirmações muito diferentes.", "Son afirmaciones muy distintas."],
  ["Journalists mix them up all the time.", "Os jornalistas confundem isso o tempo todo.", "Los periodistas los confunden constantemente."],
  ["Two more soon.", "Mais dois em breve.", "Dos más dentro de poco."],
  ["Make that two hundred and forty-two in March.", "Pode contar duzentas e quarenta e duas em março.", "Pon doscientos cuarenta y dos en marzo."],
  ["That captures the shape.", "Isso capta a forma.", "Eso recoge la forma."],
  ["Library membership has more than doubled.", "O número de sócios da biblioteca mais que dobrou.", "El número de socios de la biblioteca se ha más que duplicado."],
  ["One warning.", "Um aviso.", "Una advertencia."],
  ["That's the pandemic, not a trend.", "É a pandemia, não uma tendência.", "Es la pandemia, no una tendencia."],
  ["They haven't arrived yet.", "Ainda nem chegaram.", "Todavía no han llegado."],
 ],
 trans=[
  ["neg", "The number of children has returned to its 1996 level.", ["The number of children hasn't returned to its 1996 level.", "The number of children has not returned to its 1996 level."]],
  ["perg", "Library membership has doubled.", ["Has library membership doubled?"]],
  ["sujeito", "The figure shows a strange drop.", ["The figures show a strange drop."], "The figures"],
  ["corrigir", "It rose from 14 per cent until 23 per cent.", ["It rose from 14 per cent to 23 per cent."]],
  ["corrigir", "It rose by nine per cent points.", ["It rose by nine percentage points."]],
  ["corrigir", "Membership has more than double since 2006.", ["Membership has more than doubled since 2006."]],
  ["corrigir", "It is now 310, up of 150 in 2006.", ["It is now 310, up from 150 in 2006."]],
  ["completar", "(…os sócios da biblioteca) …the library's ___", ["members"]],
  ["completar", "(…os dados de 2020) …the 2020 ___", ["figures", "data"]],
  ["completar", "(…a rua da Mrs Goñi em 1956) …Mrs Goñi's ___ in 1956", ["street"]],
 ],
))

L.append(dict(
 id=2033, tit="Twice as many, by far the largest: comparing figures", pt="Comparar dados: vocabulário (twice as many, three times as much, half as many, slightly higher, considerably lower, by far, the largest share, the gap, the difference, to narrow, to widen, respectively, whereas, in contrast, proportionally, relatively) e como comparar números com clareza (… is twice as likely to… as… · The gap between… and… has narrowed · By far the most common answer was… · … and …, respectively · Proportionally, … is higher in…) — quem usa o ônibus e quem não usa", es="Comparar datos: vocabulario (twice as many, three times as much, half as many, slightly higher, considerably lower, by far, the largest share, the gap, the difference, to narrow, to widen, respectively, whereas, in contrast, proportionally, relatively) y cómo comparar cifras con claridad (… is twice as likely to… as… · The gap between… and… has narrowed · By far the most common answer was… · … and …, respectively · Proportionally, … is higher in…): quién usa el autobús y quién no", en="Comparing figures: vocabulary (twice as many, three times as much, half as many, slightly higher, considerably lower, by far, the largest share, the gap, the difference, to narrow, to widen, respectively, whereas, in contrast, proportionally, relatively) and how to compare numbers clearly (… is twice as likely to… as… · The gap between… and… has narrowed · By far the most common answer was… · … and …, respectively · Proportionally, … is higher in…) — who uses the bus and who doesn't",
 cenas=[dict(pt="Jovens e idosos", es="Jóvenes y mayores", en="Young and old"), dict(pt="Prioridades", es="Prioridades", en="Priorities")],
 dlg=[
  ["Gorka", "The survey splits the bus results by age. Among residents over sixty-five, forty-two per cent use the bus weekly. Among those aged eighteen to thirty-four, it's twenty-one per cent.", "O inquérito divide os resultados do ônibus por idade. Entre os moradores com mais de sessenta e cinco anos, quarenta e dois por cento usam o ônibus toda semana. Entre os de dezoito a trinta e quatro anos, são vinte e um por cento.", "La encuesta desglosa los resultados del autobús por edad. Entre los vecinos de más de sesenta y cinco años, el cuarenta y dos por ciento usa el autobús cada semana. Entre los de dieciocho a treinta y cuatro años, el veintiuno por ciento."],
  ["Pau", "So older residents are twice as likely to use the bus weekly as younger ones.", "Então os moradores mais velhos têm o dobro de probabilidade de usar o ônibus toda semana em relação aos mais jovens.", "O sea, que los vecinos mayores tienen el doble de probabilidades de usar el autobús cada semana que los jóvenes."],
  ["Lucía", "Which matters, because the older residents are also the least satisfied. Twenty-eight and thirty-nine per cent satisfied, respectively, for over-sixty-fives and under-thirty-fives.", "O que importa, porque os moradores mais velhos também são os menos satisfeitos. Vinte e oito e trinta e nove por cento satisfeitos, respectivamente, para os maiores de sessenta e cinco e os menores de trinta e cinco.", "Lo que importa, porque los mayores son también los menos satisfechos. Un veintiocho y un treinta y nueve por ciento de satisfechos, respectivamente, entre los mayores de sesenta y cinco y los menores de treinta y cinco."],
  ["Raj", "\"Respectively\" is useful, but don't overdo it. Two figures is fine; four in one sentence and the reader is lost.", "\"Respectivamente\" é útil, mas não exagere. Dois números tudo bem; quatro numa frase e o leitor se perde.", "\"Respectivamente\" es útil, pero no abuses. Dos cifras, bien; cuatro en una frase y el lector se pierde."],
  ["Gorka", "Then priorities. Forty-one per cent chose housing as the top priority, twenty-seven per cent public transport, eighteen per cent broadband and fourteen per cent other things.", "Depois as prioridades. Quarenta e um por cento escolheram a moradia como prioridade principal, vinte e sete por cento o transporte público, dezoito por cento a banda larga e catorze por cento outras coisas.", "Luego las prioridades. El cuarenta y uno por ciento eligió la vivienda como prioridad principal, el veintisiete por ciento el transporte público, el dieciocho por ciento la banda ancha y el catorce por ciento otras cosas."],
  ["Amaia", "\"By far the most common priority was housing, chosen by around two in five residents, considerably ahead of public transport.\"", "\"De longe, a prioridade mais comum foi a moradia, escolhida por cerca de dois em cada cinco moradores, bem à frente do transporte público.\"", "\"La prioridad más citada, con diferencia, fue la vivienda, elegida por unos dos de cada cinco vecinos, muy por delante del transporte público\"."],
  ["Mr Callan", "And compare with something people know. The last survey, in 2016?", "E compare com algo que as pessoas conheçam. O último inquérito, em 2016?", "Y compáralo con algo que la gente conozca. ¿La última encuesta, en 2016?"],
  ["Gorka", "In 2016, housing was chosen by only nineteen per cent. So the gap between housing and transport has widened considerably. In 2016 they were almost level.", "Em 2016, a moradia foi escolhida por apenas dezenove por cento. Então a diferença entre moradia e transporte aumentou bastante. Em 2016 estavam quase empatadas.", "En 2016, la vivienda solo la eligió un diecinueve por ciento. Así que la diferencia entre vivienda y transporte se ha ampliado considerablemente. En 2016 estaban casi igualadas."],
 ],
 cena2=[
  ["Raj", "That's a strong finding: housing has more than doubled as a priority in ten years. That's the headline.", "Esse é um resultado forte: a moradia mais que dobrou como prioridade em dez anos. Essa é a manchete.", "Es un resultado contundente: la vivienda se ha más que duplicado como prioridad en diez años. Ese es el titular."],
  ["Iratxe", "A responsible headline, I hope. No \"housing crisis explodes\".", "Uma manchete responsável, espero. Nada de \"crise da moradia explode\".", "Un titular responsable, espero. Nada de \"estalla la crisis de la vivienda\"."],
  ["Amaia", "\"Housing is now residents' top concern, chosen by twice as many as in 2016.\" Accurate and calm.", "\"A moradia é agora a principal preocupação dos moradores, escolhida pelo dobro de pessoas em relação a 2016.\" Preciso e calmo.", "\"La vivienda es ahora la principal preocupación vecinal, elegida por el doble de personas que en 2016\". Preciso y sereno."],
  ["Mrs Goñi", "My top priority was \"other\". I wrote: \"fewer surveys\". I see nobody has counted that.", "Minha prioridade principal foi \"outras\". Escrevi: \"menos inquéritos\". Vejo que ninguém contou isso.", "Mi prioridad principal fue \"otras\". Escribí: \"menos encuestas\". Veo que nadie lo ha contado."],
 ],
 voc=[
  ["split", "dividir", "desglosar", "divide into parts"],
  ["weekly", "toda semana", "cada semana", "every week"],
  ["twice as likely", "o dobro de probabilidade", "el doble de probabilidades", "with double the chance"],
  ["respectively", "respectivamente", "respectivamente", "in the order mentioned"],
  ["overdo", "exagerar", "abusar de", "do too much"],
  ["priority", "prioridade", "prioridad", "the most important thing"],
  ["housing", "moradia", "vivienda", "homes and accommodation"],
  ["by far", "de longe", "con diferencia", "by a great amount"],
  ["considerably ahead of", "bem à frente de", "muy por delante de", "much higher than"],
  ["gap", "diferença", "diferencia", "the distance between two figures"],
  ["widen", "aumentar, ampliar-se", "ampliarse", "become wider"],
  ["level", "empatado", "igualado", "equal"],
  ["headline", "manchete", "titular", "the main point, as in a newspaper title"],
  ["responsible", "responsável", "responsable", "careful and accurate"],
  ["concern", "preocupação", "preocupación", "a worry"],
  ["calm", "calmo", "sereno", "not excited"],
 ],
 gram=dict(
  pt="<b>Comparações de proporção</b><br>• <i>Older residents are <b>twice as likely to</b> use the bus <b>as</b> younger ones.</i><br>• <i>twice as many people as · half as much money as · three times as high as</i>" + HR +
     "<b>Grau da diferença</b><br>• pequena: <i>slightly, marginally higher</i> · grande: <i>considerably, substantially, far lower</i><br>• <i><b>By far</b> the most common priority was housing.</i> · <i>considerably ahead of…</i>" + HR +
     "<b>A diferença ao longo do tempo</b><br>• <i>The gap between housing and transport has <b>widened</b> / <b>narrowed</b>.</i><br>• <i>In 2016 they were almost level.</i>" + HR +
     "<b>respectively</b><br>• <i>28% and 39%, respectively, for over-65s and under-35s</i> · no máximo dois ou três pares por frase",
  es="<b>Comparaciones de proporción</b><br>• <i>Older residents are <b>twice as likely to</b> use the bus <b>as</b> younger ones.</i><br>• <i>twice as many people as · half as much money as · three times as high as</i>" + HR +
     "<b>Grado de la diferencia</b><br>• pequeña: <i>slightly, marginally higher</i> · grande: <i>considerably, substantially, far lower</i><br>• <i><b>By far</b> the most common priority was housing.</i> · <i>considerably ahead of…</i>" + HR +
     "<b>La diferencia a lo largo del tiempo</b><br>• <i>The gap between housing and transport has <b>widened</b> / <b>narrowed</b>.</i><br>• <i>In 2016 they were almost level.</i>" + HR +
     "<b>respectively</b><br>• <i>28% and 39%, respectively, for over-65s and under-35s</i> · como mucho dos o tres pares por frase",
  en="<i>twice as likely to… as… · twice as many… as… · half as much… as…</i>" + HR +
     "<i>slightly · considerably · by far · considerably ahead of</i>" + HR +
     "<i>The gap has widened / narrowed · almost level</i>" + HR +
     "<i>respectively</i> — don't overdo it",
 ),
 leitura=dict(
  tit="Comparison is the heart of statistics",
  texto="A single number rarely means much on its own. Whether 34 per cent satisfaction with a bus service is good or bad depends on what it is compared with: other services, other places, the same service in previous years or a target. Statisticians and data journalists often emphasise that meaningful interpretation requires an appropriate comparison, and the statistician Edward Tufte summarised a key principle of analytical design in the question \"Compared to what?\".\n\nComparisons between groups are especially common in survey reports. Results are frequently broken down by characteristics such as age, gender, income or location, revealing differences that overall averages may hide. Such breakdowns must be interpreted with care. Subgroups contain fewer respondents than the full sample, so their results are less precise, and apparently large differences between small groups may arise by chance. Reputable survey organisations often indicate when subgroup sizes are too small for reliable conclusions.\n\nLanguage plays an important role in making comparisons clear. Expressions such as \"twice as likely\" or \"half as many\" convey relative size directly, while phrases such as \"slightly higher\" and \"considerably lower\" indicate the magnitude of differences. The word \"respectively\" allows writers to pair several values with several categories in a single sentence, though style guides caution that it can make sentences hard to follow if overused.\n\nA well-known statistical phenomenon illustrates why careful comparison matters. Simpson's paradox, named after the statistician Edward Simpson, who described it in a 1951 paper, occurs when a trend that appears in several groups reverses or disappears when the groups are combined. A frequently cited example comes from an analysis of graduate admissions at the University of California, Berkeley, in 1973: overall figures suggested that men were admitted at a higher rate than women, but when departments were examined separately, most showed no such bias, partly because women had applied in larger numbers to more competitive departments. The example shows how aggregate comparisons can mislead if relevant subgroups are ignored.\n\nFor writers presenting data, the lesson is twofold: choose comparisons that are relevant and fair, and describe them in language that conveys both the direction and the size of differences, while acknowledging uncertainty where groups are small.",
  perguntas=[
   ["Why does a single number rarely mean much on its own?", "Its meaning depends on what it is compared with.", ["Its meaning depends on what it is compared with.", "Numbers are always wrong.", "Readers dislike numbers."]],
   ["Why must subgroup results be interpreted with care?", "Subgroups have fewer respondents, so results are less precise.", ["Subgroups have fewer respondents, so results are less precise.", "Subgroups are always biased.", "Subgroups are never published."]],
   ["What can make sentences hard to follow?", "overusing respectively", ["overusing respectively", "using percentages", "comparing two groups"]],
   ["What is Simpson's paradox?", "a trend in groups reversing or disappearing when combined", ["a trend in groups reversing or disappearing when combined", "a mistake in counting", "a type of graph"]],
   ["What did the Berkeley example show?", "Aggregate comparisons can mislead if subgroups are ignored.", ["Aggregate comparisons can mislead if subgroups are ignored.", "Women were never admitted.", "Departments had no data."]],
  ],
  glossario=[["target", "meta", "objetivo", "a level you aim to reach"], ["breakdown", "desagregação, divisão", "desglose", "a division into parts"], ["magnitude", "magnitude", "magnitud", "size"], ["aggregate", "agregado, total", "agregado", "combined into a whole"], ["twofold", "duplo", "doble", "having two parts"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um parágrafo (cerca de 150 palavras) comparando dados de dois ou mais grupos (idades, cidades, turmas, anos) sobre um tema que você conhece: use twice as likely, by far, slightly/considerably, respectively, the gap has widened/narrowed, e termine com a principal conclusão numa frase calma e precisa. Use pelo menos oito expressões da lição.",
   es="Escribe un párrafo (unas 150 palabras) comparando datos de dos o más grupos (edades, ciudades, clases, años) sobre un tema que conozcas: usa twice as likely, by far, slightly/considerably, respectively, the gap has widened/narrowed, y termina con la conclusión principal en una frase serena y precisa. Usa al menos ocho expresiones de la lección.",
   en="Write a paragraph (about 150 words) comparing data from two or more groups (ages, cities, classes, years) on a topic you know: use twice as likely, by far, slightly/considerably, respectively, the gap has widened/narrowed, and end with the main conclusion in a calm, precise sentence. Use at least eight expressions from the lesson."),
  min=150, usar=["twice as likely", "as", "respectively", "By far", "considerably", "slightly", "The gap between", "has narrowed"],
  modelo="A 2025 survey of internet use in Bahia shows clear differences between urban and rural households. Urban residents were twice as likely to have a fixed broadband connection as those in rural areas, with 68 and 34 per cent connected, respectively. By far the most common way of going online in rural areas was a mobile phone, used by nine in ten rural respondents, considerably more than the six in ten who mainly used phones in the cities. Satisfaction with connection speed was slightly higher in towns, though the difference was only four points and may not be meaningful given the size of the rural sample. Interestingly, the gap between the two groups has narrowed since 2019, when urban households were almost four times as likely to have broadband. In short, rural Bahia remains less connected than its cities, but the difference is shrinking, mainly thanks to the expansion of mobile networks.",
  dicas=dict(pt="A… survey of… shows clear differences between… · … were twice as likely to… as…, with… and… per cent…, respectively · By far the most common… was…, considerably more than… · … was slightly higher in…, though the difference… may not be meaningful given… · Interestingly, the gap between… has narrowed since…, when… · In short, …", es="A… survey of… shows clear differences between… · … were twice as likely to… as…, with… and… per cent…, respectively · By far the most common… was…, considerably more than… · … was slightly higher in…, though the difference… may not be meaningful given… · Interestingly, the gap between… has narrowed since…, when… · In short, …", en="A… survey of… shows clear differences between… · … were twice as likely to… as…, with… and… per cent…, respectively · By far the most common… was…, considerably more than… · … was slightly higher in…, though the difference… may not be meaningful given… · Interestingly, the gap between… has narrowed since…, when… · In short, …"),
 ),
 ex=[
  ["The survey ___ the bus results by age.", "splits", ["splits", "spills", "spits"]],
  ["Forty-two per cent use the bus ___.", "weekly", ["weekly", "weakly", "weekend"]],
  ["Twice as ___ to use the bus.", "likely", ["likely", "lively", "lonely"]],
  ["Twenty-eight and thirty-nine per cent, ___.", "respectively", ["respectively", "respectfully", "retrospectively"]],
  ["Don't ___ it.", "overdo", ["overdo", "overdue", "undo"]],
  ["The top ___.", "priority", ["priority", "property", "propriety"]],
  ["Forty-one per cent chose ___.", "housing", ["housing", "hosing", "housekeeping"]],
  ["___ far the most common priority.", "By", ["By", "So", "As"]],
  ["Considerably ___ of public transport.", "ahead", ["ahead", "ahold", "above's"]],
  ["The gap has ___ considerably.", "widened", ["widened", "wedded", "widowed"]],
  ["In 2016 they were almost ___.", "level", ["level", "label", "lever"]],
  ["Accurate and ___.", "calm", ["calm", "clam", "claim"]],
 ],
 ex2=[
  ["Compared with a ___.", "target", ["target", "tablet", "tariff"]],
  ["Results are broken down: a ___.", "breakdown", ["breakdown", "breakthrough", "breakfast"]],
  ["The ___ of differences.", "magnitude", ["magnitude", "multitude", "magnet's"]],
  ["___ comparisons can mislead.", "Aggregate", ["Aggregate", "Aggravate", "Aggressive"]],
  ["The lesson is ___.", "twofold", ["twofold", "tenfold", "twofaced"]],
  ["Homes and accommodation: ___.", "housing", ["housing", "hosting", "housework"]],
  ["The distance between two figures: the ___.", "gap", ["gap", "gape", "gas"]],
  ["Every week: ___.", "weekly", ["weekly", "weakling", "weekday"]],
 ],
 falar=[
  ["The survey splits the results by age.", "O inquérito divide os resultados por idade.", "La encuesta desglosa los resultados por edad."],
  ["Older residents are twice as likely to use the bus.", "Os moradores mais velhos têm o dobro de probabilidade de usar o ônibus.", "Los mayores tienen el doble de probabilidades de usar el autobús."],
  ["Don't overdo it.", "Não exagere.", "No abuses."],
  ["Four in one sentence and the reader is lost.", "Quatro numa frase e o leitor se perde.", "Cuatro en una frase y el lector se pierde."],
  ["Compare with something people know.", "Compare com algo que as pessoas conheçam.", "Compáralo con algo que la gente conozca."],
  ["In 2016 they were almost level.", "Em 2016 estavam quase empatadas.", "En 2016 estaban casi igualadas."],
  ["That's the headline.", "Essa é a manchete.", "Ese es el titular."],
  ["A responsible headline, I hope.", "Uma manchete responsável, espero.", "Un titular responsable, espero."],
  ["Accurate and calm.", "Preciso e calmo.", "Preciso y sereno."],
  ["Nobody has counted that.", "Ninguém contou isso.", "Nadie lo ha contado."],
 ],
 trans=[
  ["neg", "Younger residents use the bus more often.", ["Younger residents don't use the bus more often.", "Younger residents do not use the bus more often."]],
  ["perg", "The gap has widened since 2016.", ["Has the gap widened since 2016?"]],
  ["sujeito", "The older resident is less satisfied.", ["The older residents are less satisfied."], "The older residents"],
  ["corrigir", "Older residents are twice as likely to use the bus than younger ones.", ["Older residents are twice as likely to use the bus as younger ones."]],
  ["corrigir", "By far the more common priority was housing.", ["By far the most common priority was housing."]],
  ["corrigir", "Housing was chosen by twice as much people as in 2016.", ["Housing was chosen by twice as many people as in 2016."]],
  ["corrigir", "The gap between housing and transport has wided.", ["The gap between housing and transport has widened."]],
  ["completar", "(…as prioridades dos moradores) …the residents' ___", ["priorities"]],
  ["completar", "(…o inquérito de 2016) …the 2016 ___", ["survey"]],
  ["completar", "(…a resposta da Mrs Goñi) …Mrs Goñi's ___", ["answer"]],
 ],
))

L.append(dict(
 id=2034, tit="Roughly, just under, in the region of: approximation and precision", pt="Aproximação e precisão: vocabulário (roughly, approximately, around, about, just under, just over, nearly, almost, in the region of, upwards of, at least, at most, a range, an estimate, a margin of error, to round up, to round down, a decimal place, spurious precision) e como ser preciso na medida certa (an estimated 2,200 residents · between 25 and 30 · somewhere in the region of… · to the nearest… · give or take… · with a margin of error of plus or minus five points) — quantas pessoas vivem de fato em Irurtzun?", es="Aproximación y precisión: vocabulario (roughly, approximately, around, about, just under, just over, nearly, almost, in the region of, upwards of, at least, at most, a range, an estimate, a margin of error, to round up, to round down, a decimal place, spurious precision) y cómo ser preciso en su justa medida (an estimated 2,200 residents · between 25 and 30 · somewhere in the region of… · to the nearest… · give or take… · with a margin of error of plus or minus five points): ¿cuánta gente vive de verdad en Irurtzun?", en="Approximation and precision: vocabulary (roughly, approximately, around, about, just under, just over, nearly, almost, in the region of, upwards of, at least, at most, a range, an estimate, a margin of error, to round up, to round down, a decimal place, spurious precision) and how to be as precise as needed (an estimated 2,200 residents · between 25 and 30 · somewhere in the region of… · to the nearest… · give or take… · with a margin of error of plus or minus five points) — how many people really live in Irurtzun?",
 cenas=[dict(pt="Três números diferentes", es="Tres cifras distintas", en="Three different numbers"), dict(pt="Precisão falsa", es="Falsa precisión", en="False precision")],
 dlg=[
  ["Iratxe", "Simple question: how many people live in Irurtzun? The council website says 2,247. The survey report says \"approximately 2,200\". The tourist leaflet says \"nearly 2,500\".", "Pergunta simples: quantas pessoas vivem em Irurtzun? O site da câmara diz 2.247. O relatório do inquérito diz \"aproximadamente 2.200\". O folheto turístico diz \"quase 2.500\".", "Pregunta sencilla: ¿cuánta gente vive en Irurtzun? La web del ayuntamiento dice 2.247. El informe de la encuesta dice \"aproximadamente 2.200\". El folleto turístico dice \"casi 2.500\"."],
  ["Gorka", "The 2,247 is the official register on the first of January. \"Approximately 2,200\" rounds it down, which is fine. \"Nearly 2,500\" is wishful thinking.", "O 2.247 é o registro oficial em primeiro de janeiro. \"Aproximadamente 2.200\" arredonda para baixo, o que é aceitável. \"Quase 2.500\" é pensamento positivo.", "El 2.247 es el padrón oficial a uno de enero. \"Aproximadamente 2.200\" redondea a la baja, lo cual está bien. \"Casi 2.500\" es pura ilusión."],
  ["Mr Callan", "Unless they're counting summer visitors. Precision depends on purpose. For a talk, \"just over two thousand two hundred\" is perfect. For a funding application, give the exact figure and the date.", "A não ser que estejam contando os visitantes do verão. A precisão depende do objetivo. Para uma palestra, \"pouco mais de dois mil e duzentos\" é perfeito. Para um pedido de financiamento, dê o número exato e a data.", "A menos que cuenten a los veraneantes. La precisión depende del propósito. Para una charla, \"algo más de dos mil doscientos\" es perfecto. Para una solicitud de financiación, da la cifra exacta y la fecha."],
  ["Pau", "And never the opposite. The survey report says average satisfaction is \"62.47 per cent\". With three hundred and forty-one responses, two decimal places is spurious precision.", "E nunca o contrário. O relatório do inquérito diz que a satisfação média é \"62,47 por cento\". Com trezentas e quarenta e uma respostas, duas casas decimais é uma precisão falsa.", "Y nunca al revés. El informe dice que la satisfacción media es del \"62,47 por ciento\". Con trescientas cuarenta y una respuestas, dos decimales es una precisión falsa."],
  ["Raj", "Exactly. With a sample that size, the margin of error is roughly plus or minus five points. So \"about sixty per cent\" or \"around three in five\" is more honest.", "Exatamente. Com uma amostra desse tamanho, a margem de erro é de cerca de mais ou menos cinco pontos. Então \"cerca de sessenta por cento\" ou \"por volta de três em cada cinco\" é mais honesto.", "Exacto. Con una muestra de ese tamaño, el margen de error es de más o menos cinco puntos, aproximadamente. Así que \"alrededor del sesenta por ciento\" o \"unos tres de cada cinco\" es más honesto."],
  ["Amaia", "Wait, the margin of error is five points? Then the bus satisfaction, thirty-four per cent, could really be anywhere between twenty-nine and thirty-nine?", "Espera, a margem de erro é de cinco pontos? Então a satisfação com o ônibus, trinta e quatro por cento, pode na verdade estar entre vinte e nove e trinta e nove?", "Un momento, ¿el margen de error es de cinco puntos? Entonces la satisfacción con el autobús, el treinta y cuatro por ciento, ¿podría estar en realidad entre el veintinueve y el treinta y nueve?"],
  ["Raj", "Roughly, yes, and that's assuming the people who replied are representative. Still clearly lower than the library, though. Eighty-nine, give or take five, doesn't overlap with thirty-four, give or take five.", "Mais ou menos, sim, e isso supondo que quem respondeu é representativo. Mas ainda claramente abaixo da biblioteca. Oitenta e nove, com cinco para mais ou para menos, não se sobrepõe a trinta e quatro, com cinco para mais ou para menos.", "Más o menos, sí, y eso suponiendo que quienes respondieron sean representativos. Aun así, claramente por debajo de la biblioteca. Ochenta y nueve, cinco arriba o abajo, no se solapa con treinta y cuatro, cinco arriba o abajo."],
  ["Iratxe", "The library is safe, then. Within any margin of error.", "A biblioteca está segura, então. Dentro de qualquer margem de erro.", "La biblioteca está a salvo, entonces. Dentro de cualquier margen de error."],
 ],
 cena2=[
  ["Lucía", "When the midwife asked when the twins are due, I said \"the middle of March\". She said \"the fourteenth, give or take two weeks\". That's a margin of error I can live with.", "Quando a parteira perguntou quando os gêmeos vão nascer, eu disse \"meados de março\". Ela disse \"dia catorze, com duas semanas para mais ou para menos\". Essa é uma margem de erro com que eu consigo viver.", "Cuando la matrona me preguntó cuándo salen de cuentas los gemelos, dije \"a mediados de marzo\". Ella dijo \"el catorce, dos semanas arriba o abajo\". Es un margen de error con el que puedo vivir."],
  ["Gorka", "At the tax office, nothing is \"give or take\". Everything is to the nearest cent.", "Na Fazenda, nada é \"mais ou menos\". Tudo é até o último centavo.", "En Hacienda nada es \"más o menos\". Todo va al céntimo."],
  ["Teodoro", "At the cooperative, everything is \"roughly\". Roughly a kilo, roughly fresh, roughly on time.", "Na cooperativa, tudo é \"mais ou menos\". Mais ou menos um quilo, mais ou menos fresco, mais ou menos na hora.", "En la cooperativa todo es \"más o menos\". Más o menos un kilo, más o menos fresco, más o menos a tiempo."],
  ["Mrs Goñi", "I am eighty-seven. Not \"roughly ninety\", not \"in the region of eighty-five\". Eighty-seven, precisely.", "Eu tenho oitenta e sete anos. Não \"cerca de noventa\", nem \"na casa dos oitenta e cinco\". Oitenta e sete, precisamente.", "Tengo ochenta y siete años. No \"unos noventa\", ni \"en torno a los ochenta y cinco\". Ochenta y siete, exactamente."],
 ],
 voc=[
  ["approximately", "aproximadamente", "aproximadamente", "roughly, not exactly"],
  ["leaflet", "folheto", "folleto", "a small printed sheet with information"],
  ["official register", "registro oficial", "padrón oficial", "the government list of residents"],
  ["round down", "arredondar para baixo", "redondear a la baja", "change to a lower round number"],
  ["wishful thinking", "pensamento positivo, ilusão", "pura ilusión", "believing what you want to be true"],
  ["purpose", "objetivo", "propósito", "the reason for doing something"],
  ["funding application", "pedido de financiamento", "solicitud de financiación", "a formal request for money"],
  ["decimal place", "casa decimal", "decimal", "a digit after the decimal point"],
  ["spurious precision", "precisão falsa", "precisión falsa", "more exactness than the data justify"],
  ["margin of error", "margem de erro", "margen de error", "the likely range of inaccuracy"],
  ["plus or minus", "mais ou menos", "más o menos", "above or below by"],
  ["representative", "representativo", "representativo", "typical of the whole group"],
  ["give or take", "com... para mais ou para menos", "arriba o abajo", "approximately, with this difference"],
  ["midwife", "parteira", "matrona", "a person trained to help women give birth"],
  ["to the nearest", "até o último", "al... más próximo", "rounded to the closest unit"],
  ["precisely", "precisamente", "exactamente", "exactly"],
 ],
 gram=dict(
  pt="<b>Aproximação</b><br>• <i>approximately, roughly, around, about</i> 2,200<br>• <i>just under / just over</i> 2,200 · <i>nearly / almost</i> 2,250 (ainda abaixo)<br>• <i>in the region of, somewhere around</i> · <i>upwards of</i> (mais de) · <i>at least / at most</i><br>• <i>between 29 and 39 per cent</i> · <i>give or take five</i>" + HR +
     "<b>Arredondar</b><br>• <i>round up / round down</i> · <i>to the nearest hundred / whole number / cent</i><br>• <i>an estimated 2,200 residents</i>" + HR +
     "<b>Precisão na medida certa</b><br>• depende do objetivo: palestra → <i>just over 2,200</i> · documento oficial → <i>2,247 (1 January 2026)</i><br>• evite <i>spurious precision</i>: 62.47% com 341 respostas → <i>about 60%</i>" + HR +
     "<b>Margem de erro</b><br>• <i>with a margin of error of plus or minus five points</i> · se os intervalos não se sobrepõem, a diferença é clara",
  es="<b>Aproximación</b><br>• <i>approximately, roughly, around, about</i> 2,200<br>• <i>just under / just over</i> 2,200 · <i>nearly / almost</i> 2,250 (aún por debajo)<br>• <i>in the region of, somewhere around</i> · <i>upwards of</i> (más de) · <i>at least / at most</i><br>• <i>between 29 and 39 per cent</i> · <i>give or take five</i>" + HR +
     "<b>Redondear</b><br>• <i>round up / round down</i> · <i>to the nearest hundred / whole number / cent</i><br>• <i>an estimated 2,200 residents</i>" + HR +
     "<b>Precisión en su justa medida</b><br>• depende del propósito: charla → <i>just over 2,200</i> · documento oficial → <i>2,247 (1 January 2026)</i><br>• evita la <i>spurious precision</i>: 62,47% con 341 respuestas → <i>about 60%</i>" + HR +
     "<b>Margen de error</b><br>• <i>with a margin of error of plus or minus five points</i> · si los intervalos no se solapan, la diferencia es clara",
  en="<i>approximately · roughly · around · just under · just over · nearly · in the region of · upwards of · at least · at most · give or take</i>" + HR +
     "<i>round up / down · to the nearest… · an estimated…</i>" + HR +
     "Precision depends on purpose · avoid spurious precision" + HR +
     "<i>margin of error of plus or minus…</i>",
 ),
 leitura=dict(
  tit="How precise should a number be?",
  texto="Every number reported from data involves a choice about precision. Writers can present a figure exactly, round it, express it as a range or describe it approximately, and each choice affects how readers interpret its reliability. Guidance from statistical agencies and scientific style manuals generally recommends matching the precision of a reported figure to the precision of the underlying data and to the needs of the audience.\n\nSpurious precision, sometimes called false precision, occurs when numbers are reported with more decimal places or significant figures than the data can justify. Reporting that 62.47 per cent of respondents in a survey of a few hundred people were satisfied implies a level of accuracy that the sampling process cannot provide. Such figures may appear more authoritative, but they can mislead readers into overestimating certainty. Many style guides recommend rounding survey percentages to whole numbers for general audiences.\n\nThe concept of the margin of error captures part of this uncertainty. For a simple random sample, the margin of error for a percentage depends mainly on the sample size: a commonly quoted rule of thumb is that a sample of around 1,000 respondents gives a margin of error of about plus or minus three percentage points at the 95 per cent confidence level, while a sample of around 400 gives roughly plus or minus five. These calculations, however, assume random sampling and address only sampling error. They do not account for other problems, such as non-response, poorly worded questions or respondents giving inaccurate answers, which can be equally or more important.\n\nApproximate language allows writers to convey numbers in a way that is both accurate and accessible. Words such as \"roughly\", \"about\" and \"around\" indicate approximation without specifying its extent, while \"just under\" and \"just over\" indicate the direction of rounding. Ranges, such as \"between 29 and 39 per cent\", make uncertainty explicit. In some contexts, especially legal, financial or official ones, exact figures with clear dates and sources remain essential.\n\nThe cognitive psychologist Gerd Gigerenzer and other researchers in risk communication have argued that transparent presentation of uncertainty helps people make better decisions and can increase rather than decrease trust. Acknowledging that a figure is an estimate, explaining its likely range and avoiding unwarranted precision are therefore not signs of weak analysis but of honest communication.",
  perguntas=[
   ["What do style manuals generally recommend about precision?", "matching it to the precision of the data and audience needs", ["matching it to the precision of the data and audience needs", "always using two decimal places", "never using numbers"]],
   ["What is spurious precision?", "reporting more precision than the data can justify", ["reporting more precision than the data can justify", "rounding all numbers to zero", "a margin of error"]],
   ["What margin of error does a sample of about 400 typically give?", "roughly plus or minus five points", ["roughly plus or minus five points", "plus or minus one point", "plus or minus twenty points"]],
   ["What do margin of error calculations not account for?", "non-response, poor questions and inaccurate answers", ["non-response, poor questions and inaccurate answers", "sample size", "random sampling"]],
   ["What have Gigerenzer and others argued?", "Transparent presentation of uncertainty can increase trust.", ["Transparent presentation of uncertainty can increase trust.", "Uncertainty should always be hidden.", "Exact figures are always better."]],
  ],
  glossario=[["underlying", "subjacente", "subyacente", "forming the basis"], ["significant figures", "algarismos significativos", "cifras significativas", "digits that carry meaning about precision"], ["authoritative", "com autoridade", "autorizado", "seeming reliable and official"], ["extent", "extensão, grau", "grado", "the size or degree"], ["unwarranted", "injustificado", "injustificado", "not justified"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um parágrafo (cerca de 150 palavras) sobre um conjunto de números da sua vida, trabalho ou cidade em que a precisão importa: compare uma versão exata com versões aproximadas, explique qual usar em cada situação, aponte um caso de precisão falsa e mencione uma margem de erro ou intervalo. Use pelo menos oito expressões da lição.",
   es="Escribe un párrafo (unas 150 palabras) sobre un conjunto de cifras de tu vida, trabajo o ciudad en el que la precisión importe: compara una versión exacta con versiones aproximadas, explica cuál usar en cada situación, señala un caso de precisión falsa y menciona un margen de error o un intervalo. Usa al menos ocho expresiones de la lección.",
   en="Write a paragraph (about 150 words) about a set of figures from your life, work or town where precision matters: compare an exact version with approximate versions, explain which to use in each situation, point out a case of spurious precision and mention a margin of error or range. Use at least eight expressions from the lesson."),
  min=150, usar=["approximately", "just over", "an estimated", "rounded", "spurious precision", "margin of error", "between", "to the nearest"],
  modelo="When I prepared a presentation about the start-up where I worked in Florianópolis, I had to decide how precise to be. Our app had exactly 48,312 registered users on 1 June. In the investor report, I gave that exact figure with the date, because people would check it. In the conference talk, I said \"just over forty-eight thousand\", which is easier to remember. For the newspaper, the journalist rounded it to \"approximately 50,000\", which I thought was slightly generous but acceptable. The real problem came with our customer satisfaction survey. The first draft said that 87.36 per cent of users were happy, based on only 290 replies. That was spurious precision: with a sample that size, the margin of error is about plus or minus six points, so the true figure is probably somewhere between 81 and 93 per cent. In the end, we wrote \"an estimated 87 per cent\", rounded to the nearest whole number, and explained the sample size.",
  dicas=dict(pt="When I prepared…, I had to decide how precise to be · … had exactly… on… · In the… report, I gave that exact figure with the date, because… · In the… talk, I said \"just over…\", which… · For…, … rounded it to \"approximately…\", which… · The real problem came with… · The first draft said that…, based on only… That was spurious precision: … the margin of error is about…, so… somewhere between… and… · In the end, we wrote \"an estimated…\", rounded to the nearest…", es="When I prepared…, I had to decide how precise to be · … had exactly… on… · In the… report, I gave that exact figure with the date, because… · In the… talk, I said \"just over…\", which… · For…, … rounded it to \"approximately…\", which… · The real problem came with… · The first draft said that…, based on only… That was spurious precision: … the margin of error is about…, so… somewhere between… and… · In the end, we wrote \"an estimated…\", rounded to the nearest…", en="When I prepared…, I had to decide how precise to be · … had exactly… on… · In the… report, I gave that exact figure with the date, because… · In the… talk, I said \"just over…\", which… · For…, … rounded it to \"approximately…\", which… · The real problem came with… · The first draft said that…, based on only… That was spurious precision: … the margin of error is about…, so… somewhere between… and… · In the end, we wrote \"an estimated…\", rounded to the nearest…"),
 ),
 ex=[
  ["The report says \"___ 2,200\".", "approximately", ["approximately", "appropriately", "approvingly"]],
  ["The tourist ___ says nearly 2,500.", "leaflet", ["leaflet", "leafage", "lifelet"]],
  ["The official ___ on the first of January.", "register", ["register", "registrar's", "regiment"]],
  ["It ___ it down.", "rounds", ["rounds", "ruins", "rounders"]],
  ["\"Nearly 2,500\" is ___ thinking.", "wishful", ["wishful", "wistful", "watchful"]],
  ["Precision depends on ___.", "purpose", ["purpose", "propose", "porpoise"]],
  ["For a funding ___, give the exact figure.", "application", ["application", "appreciation", "applause"]],
  ["Two decimal ___.", "places", ["places", "plates", "plaices"]],
  ["That's ___ precision.", "spurious", ["spurious", "spacious", "serious"]],
  ["The ___ of error is roughly five points.", "margin", ["margin", "margarine", "marine"]],
  ["Eighty-nine, give or ___ five.", "take", ["take", "make", "tick"]],
  ["When the ___ asked when the twins are due.", "midwife", ["midwife", "midway", "midweek"]],
 ],
 ex2=[
  ["The precision of the ___ data.", "underlying", ["underlying", "underlining", "undertaking"]],
  ["Significant ___.", "figures", ["figures", "fingers", "fissures"]],
  ["Figures may appear more ___.", "authoritative", ["authoritative", "authorised's", "authentic"]],
  ["Without specifying its ___.", "extent", ["extent", "extant", "intent"]],
  ["Avoiding ___ precision.", "unwarranted", ["unwarranted", "unwanted", "unwarned"]],
  ["Exactly: ___.", "precisely", ["precisely", "previously", "presently"]],
  ["Typical of the whole group: ___.", "representative", ["representative", "repetitive", "preventative"]],
  ["A small printed sheet with information: a ___.", "leaflet", ["leaflet", "booklet's", "leafage"]],
 ],
 falar=[
  ["How many people live in Irurtzun?", "Quantas pessoas vivem em Irurtzun?", "¿Cuánta gente vive en Irurtzun?"],
  ["Nearly 2,500 is wishful thinking.", "Quase 2.500 é pensamento positivo.", "Casi 2.500 es pura ilusión."],
  ["Precision depends on purpose.", "A precisão depende do objetivo.", "La precisión depende del propósito."],
  ["Give the exact figure and the date.", "Dê o número exato e a data.", "Da la cifra exacta y la fecha."],
  ["That's spurious precision.", "Isso é uma precisão falsa.", "Eso es una precisión falsa."],
  ["About sixty per cent is more honest.", "Cerca de sessenta por cento é mais honesto.", "Alrededor del sesenta por ciento es más honesto."],
  ["The library is safe, then.", "A biblioteca está segura, então.", "La biblioteca está a salvo, entonces."],
  ["That's a margin of error I can live with.", "Essa é uma margem de erro com que eu consigo viver.", "Es un margen de error con el que puedo vivir."],
  ["Everything is to the nearest cent.", "Tudo é até o último centavo.", "Todo va al céntimo."],
  ["Eighty-seven, precisely.", "Oitenta e sete, precisamente.", "Ochenta y siete, exactamente."],
 ],
 trans=[
  ["neg", "Two decimal places are justified here.", ["Two decimal places aren't justified here.", "Two decimal places are not justified here."]],
  ["perg", "The margin of error is five points.", ["Is the margin of error five points?"]],
  ["sujeito", "The leaflet exaggerates the population.", ["The leaflets exaggerate the population."], "The leaflets"],
  ["corrigir", "The population is just over of 2,200.", ["The population is just over 2,200."]],
  ["corrigir", "It is rounded to the nearer hundred.", ["It is rounded to the nearest hundred."]],
  ["corrigir", "Between 29 to 39 per cent are satisfied.", ["Between 29 and 39 per cent are satisfied."]],
  ["corrigir", "Eighty-nine, give and take five.", ["Eighty-nine, give or take five."]],
  ["completar", "(…o site da câmara) …the council's ___", ["website"]],
  ["completar", "(…o folheto turístico exagerado) …the exaggerated tourist ___", ["leaflet"]],
  ["completar", "(…a parteira da Lucía) …Lucía's ___", ["midwife"]],
 ],
))

L.append(dict(
 id=2035, tit="Mean, median and the typical commute: averages", pt="Médias e distribuição: vocabulário (the mean, the median, the mode, an average, the typical, the range, the distribution, skewed, a long tail, an outlier, evenly spread, clustered, the majority fall between, a quarter of, the top ten per cent) e como explicar médias sem enganar (The average commute is 31 minutes, but the median is only 22 · Half of residents travel less than… · This average is pulled up by… · Most respondents fall between… and…) — o tempo de deslocamento até o trabalho", es="Medias y distribución: vocabulario (the mean, the median, the mode, an average, the typical, the range, the distribution, skewed, a long tail, an outlier, evenly spread, clustered, the majority fall between, a quarter of, the top ten per cent) y cómo explicar las medias sin engañar (The average commute is 31 minutes, but the median is only 22 · Half of residents travel less than… · This average is pulled up by… · Most respondents fall between… and…): el tiempo de desplazamiento al trabajo", en="Averages and distribution: vocabulary (the mean, the median, the mode, an average, the typical, the range, the distribution, skewed, a long tail, an outlier, evenly spread, clustered, the majority fall between, a quarter of, the top ten per cent) and how to explain averages without misleading (The average commute is 31 minutes, but the median is only 22 · Half of residents travel less than… · This average is pulled up by… · Most respondents fall between… and…) — the commute to work",
 cenas=[dict(pt="Trinta e um minutos?", es="¿Treinta y un minutos?", en="Thirty-one minutes?"), dict(pt="O morador típico", es="El vecino típico", en="The typical resident")],
 dlg=[
  ["Gorka", "Commuting times. The average commute to work is thirty-one minutes each way.", "Tempo de deslocamento. A média do trajeto até o trabalho é de trinta e um minutos em cada sentido.", "Tiempos de desplazamiento. La media del trayecto al trabajo es de treinta y un minutos por trayecto."],
  ["Pau", "That can't be typical. I drive to Pamplona in twenty minutes, and most people I know work closer than that.", "Isso não pode ser típico. Eu vou de carro a Pamplona em vinte minutos, e a maioria das pessoas que conheço trabalha mais perto.", "Eso no puede ser lo típico. Yo voy en coche a Pamplona en veinte minutos, y la mayoría de la gente que conozco trabaja más cerca."],
  ["Raj", "Check the median. The mean adds everything up and divides; the median is the middle value. If they're very different, the distribution is skewed.", "Confira a mediana. A média soma tudo e divide; a mediana é o valor do meio. Se forem muito diferentes, a distribuição é assimétrica.", "Mira la mediana. La media suma todo y divide; la mediana es el valor central. Si son muy distintas, la distribución está sesgada."],
  ["Gorka", "The median is twenty-two minutes. And there's a long tail: twenty-three people commute more than ninety minutes, mostly to Vitoria and San Sebastián.", "A mediana é de vinte e dois minutos. E há uma cauda longa: vinte e três pessoas levam mais de noventa minutos, principalmente para Vitória e San Sebastián.", "La mediana es de veintidós minutos. Y hay una cola larga: veintitrés personas tardan más de noventa minutos, sobre todo a Vitoria y San Sebastián."],
  ["Mr Callan", "So the average is pulled up by a small group of very long commutes. \"Half of residents travel less than twenty-two minutes to work\" is far more representative.", "Então a média é puxada para cima por um pequeno grupo de trajetos muito longos. \"Metade dos moradores leva menos de vinte e dois minutos até o trabalho\" é muito mais representativo.", "O sea, que la media la sube un grupo pequeño de trayectos muy largos. \"La mitad de los vecinos tarda menos de veintidós minutos en llegar al trabajo\" es mucho más representativo."],
  ["Lucía", "But don't hide the long commutes either. Those twenty-three people are exactly the ones who might leave the village.", "Mas também não esconda os trajetos longos. Essas vinte e três pessoas são exatamente as que podem sair da aldeia.", "Pero tampoco escondas los trayectos largos. Esas veintitrés personas son justo las que podrían irse del pueblo."],
  ["Amaia", "And the most common answer? The mode?", "E a resposta mais comum? A moda?", "¿Y la respuesta más frecuente? ¿La moda?"],
  ["Gorka", "Fifteen minutes. Most commutes are clustered between ten and twenty-five minutes, with a small group at zero: people who work in the village or from home.", "Quinze minutos. A maioria dos trajetos se concentra entre dez e vinte e cinco minutos, com um pequeno grupo no zero: pessoas que trabalham na aldeia ou em casa.", "Quince minutos. La mayoría de los trayectos se concentra entre diez y veinticinco minutos, con un grupo pequeño en cero: gente que trabaja en el pueblo o desde casa."],
 ],
 cena2=[
  ["Raj", "So the full picture: \"Most residents commute between ten and twenty-five minutes, and half travel less than twenty-two. However, a small group, about one in twelve workers, faces journeys of over ninety minutes, which raises the average to thirty-one.\"", "Então o quadro completo: \"A maioria dos moradores leva entre dez e vinte e cinco minutos, e metade leva menos de vinte e dois. No entanto, um pequeno grupo, cerca de um em cada doze trabalhadores, enfrenta trajetos de mais de noventa minutos, o que eleva a média para trinta e um.\"", "Entonces, el panorama completo: \"La mayoría de los vecinos tarda entre diez y veinticinco minutos, y la mitad, menos de veintidós. Sin embargo, un grupo pequeño, alrededor de uno de cada doce trabajadores, tiene trayectos de más de noventa minutos, lo que eleva la media a treinta y uno\"."],
  ["Iratxe", "Three sentences instead of one misleading number. I'm starting to see why statisticians are so careful.", "Três frases em vez de um número enganoso. Estou começando a entender por que os estatísticos são tão cuidadosos.", "Tres frases en lugar de una cifra engañosa. Empiezo a entender por qué los estadísticos son tan cuidadosos."],
  ["Teodoro", "My commute is forty seconds. Out of the front door, across the square, into the shop.", "Meu trajeto é de quarenta segundos. Sai pela porta da frente, atravessa a praça, entra na loja.", "Mi trayecto es de cuarenta segundos. Salgo por la puerta, cruzo la plaza y entro en la tienda."],
  ["Mrs Goñi", "Mine is zero. I retired in 1999. I'm the mode, Teodoro, and proud of it.", "O meu é zero. Me aposentei em 1999. Eu sou a moda, Teodoro, e com orgulho.", "El mío es cero. Me jubilé en 1999. Yo soy la moda, Teodoro, y a mucha honra."],
 ],
 voc=[
  ["commute", "trajeto (casa-trabalho)", "trayecto al trabajo", "the regular journey to work"],
  ["each way", "em cada sentido", "por trayecto", "in one direction"],
  ["typical", "típico", "típico", "normal for a group"],
  ["mean", "média aritmética", "media", "the sum divided by the number of values"],
  ["median", "mediana", "mediana", "the middle value"],
  ["distribution", "distribuição", "distribución", "how values are spread"],
  ["skewed", "assimétrico, enviesado", "sesgado", "not evenly balanced"],
  ["long tail", "cauda longa", "cola larga", "a few very high or low values far from most"],
  ["pull up", "puxar para cima", "subir, elevar", "raise"],
  ["mode", "moda", "moda", "the most common value"],
  ["clustered", "concentrado", "concentrado", "grouped closely together"],
  ["full picture", "quadro completo", "panorama completo", "the complete situation"],
  ["face", "enfrentar", "tener que afrontar", "have to deal with"],
  ["raise", "elevar", "elevar", "make higher"],
  ["statistician", "estatístico", "estadístico", "an expert in statistics"],
  ["retire", "aposentar-se", "jubilarse", "stop working because of age"],
 ],
 gram=dict(
  pt="<b>Três \"médias\"</b><br>• <i>mean</i>: soma ÷ número de valores · <i>median</i>: o valor do meio · <i>mode</i>: o valor mais frequente<br>• <i>average</i> costuma significar <i>mean</i> · em distribuições assimétricas (renda, tempo, preços), a mediana é mais representativa" + HR +
     "<b>Explicar sem enganar</b><br>• <i>The average commute is 31 minutes, but the median is only 22.</i><br>• <i>This average is pulled up by a small group of very long commutes.</i><br>• <i>Half of residents travel less than 22 minutes.</i>" + HR +
     "<b>Descrever a distribuição</b><br>• <i>Most respondents fall between 10 and 25 minutes.</i> · <i>clustered around…</i> · <i>evenly spread</i><br>• <i>a long tail of…</i> · <i>the top ten per cent</i> · <i>a quarter of workers…</i>" + HR +
     "<b>Não esconda os extremos</b><br>• o grupo da cauda pode ser o mais importante para a decisão",
  es="<b>Tres \"medias\"</b><br>• <i>mean</i>: suma ÷ número de valores · <i>median</i>: el valor central · <i>mode</i>: el valor más frecuente<br>• <i>average</i> suele significar <i>mean</i> · en distribuciones sesgadas (renta, tiempo, precios), la mediana es más representativa" + HR +
     "<b>Explicar sin engañar</b><br>• <i>The average commute is 31 minutes, but the median is only 22.</i><br>• <i>This average is pulled up by a small group of very long commutes.</i><br>• <i>Half of residents travel less than 22 minutes.</i>" + HR +
     "<b>Describir la distribución</b><br>• <i>Most respondents fall between 10 and 25 minutes.</i> · <i>clustered around…</i> · <i>evenly spread</i><br>• <i>a long tail of…</i> · <i>the top ten per cent</i> · <i>a quarter of workers…</i>" + HR +
     "<b>No escondas los extremos</b><br>• el grupo de la cola puede ser el más importante para la decisión",
  en="mean · median · mode · average usually = mean · median for skewed data" + HR +
     "<i>The average is…, but the median is only… · pulled up by… · Half of residents…</i>" + HR +
     "<i>Most fall between… · clustered around… · a long tail of… · the top ten per cent</i>" + HR +
     "Don't hide the extremes",
 ),
 leitura=dict(
  tit="Which average tells the truth?",
  texto="The word \"average\" is used in everyday English to mean typical or ordinary, but in statistics it can refer to several different measures of central tendency. The arithmetic mean is the sum of all values divided by their number. The median is the middle value when all values are arranged in order, so that half are above and half below. The mode is the most frequently occurring value. When data are symmetrically distributed, these measures are similar; when data are skewed, they can differ substantially.\n\nIncome is the classic example of a skewed distribution. In most countries, a relatively small number of people with very high incomes pull the mean well above the median. For this reason, statistical agencies such as the United States Census Bureau and Eurostat commonly report median household income as the main indicator of typical living standards. Using the mean in such contexts can give the impression that a typical household is better off than it actually is. The same applies to other variables with long tails, such as house prices, wealth, commuting times and hospital waiting times.\n\nThe classic popular guide How to Lie with Statistics, written by the journalist Darrell Huff and first published in 1954, devoted a chapter to what Huff called the \"well-chosen average\", showing how the same data could be summarised as a high or low figure depending on which measure was selected. Although some of the book's examples are now dated, it remains widely cited as an introduction to the ways in which statistics can mislead.\n\nAverages also hide variation. Two groups with the same mean can have very different distributions: in one, most values may be close to the average, while in the other, values may be widely spread or clustered at two extremes. Measures of spread, such as the range, the interquartile range and the standard deviation, and visual displays, such as histograms and box plots, help reveal such differences.\n\nFor writers presenting data to general audiences, good practice involves specifying which average is used, choosing the measure that best represents the typical case, and describing the spread when it matters. Mentioning important minorities at the extremes, such as households with very low incomes or residents with very long journeys, can be essential, since these groups are often the ones most affected by policy decisions.",
  perguntas=[
   ["What is the median?", "the middle value when values are in order", ["the middle value when values are in order", "the sum divided by the number of values", "the most frequent value"]],
   ["Why do agencies often report median household income?", "A few very high incomes pull the mean above the typical level.", ["A few very high incomes pull the mean above the typical level.", "The median is always higher.", "The mean is impossible to calculate."]],
   ["What did Darrell Huff call the problem of choosing a convenient measure?", "the well-chosen average", ["the well-chosen average", "the median trap", "the skewed mode"]],
   ["What do averages hide?", "variation", ["variation", "the sample size", "the date of the data"]],
   ["Why can mentioning minorities at the extremes be essential?", "They are often the most affected by policy decisions.", ["They are often the most affected by policy decisions.", "They are always mistakes.", "They make averages higher."]],
  ],
  glossario=[["central tendency", "tendência central", "tendencia central", "the typical or middle value of data"], ["symmetrically", "simetricamente", "simétricamente", "with both sides equal"], ["better off", "em melhor situação", "en mejor situación", "richer or more comfortable"], ["dated", "datado, ultrapassado", "anticuado", "old-fashioned"], ["spread", "dispersão", "dispersión", "how far values are from each other"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um parágrafo (cerca de 150 palavras) sobre um conjunto de dados com distribuição assimétrica que você conhece (salários, preços de imóveis, tempo de espera, idade de clientes): compare a média e a mediana, explique o que puxa a média, descreva onde se concentra a maioria e mencione o grupo nos extremos. Use pelo menos oito expressões da lição.",
   es="Escribe un párrafo (unas 150 palabras) sobre un conjunto de datos con distribución sesgada que conozcas (sueldos, precios de la vivienda, tiempos de espera, edad de los clientes): compara la media y la mediana, explica qué sube la media, describe dónde se concentra la mayoría y menciona el grupo de los extremos. Usa al menos ocho expresiones de la lección.",
   en="Write a paragraph (about 150 words) about a skewed set of data you know (salaries, house prices, waiting times, customer ages): compare the mean and the median, explain what pulls the mean up, describe where most values cluster and mention the group at the extremes. Use at least eight expressions from the lesson."),
  min=150, usar=["average", "median", "pulled up by", "skewed", "Half of", "Most", "fall between", "long tail"],
  modelo="According to a report on rents in Recife published last year, the average monthly rent for a two-bedroom flat was 2,900 reais. However, that figure gives a misleading picture of what most families actually pay. The median rent was only 2,100 reais, which means that half of the flats were rented for less than that. The distribution is clearly skewed: the average is pulled up by a relatively small number of luxury apartments in beachfront neighbourhoods such as Boa Viagem, where rents can exceed 8,000 reais. Most flats in the survey fall between 1,500 and 2,800 reais, and the most common rent, the mode, was around 1,800. There is a long tail at the top, but there is also an important group at the other extreme: about one in ten tenants paid less than 1,000 reais, often for flats in poor condition. For housing policy, both the typical renter and these vulnerable households deserve attention.",
  dicas=dict(pt="According to…, the average… was… · However, that figure gives a misleading picture of… · The median… was only…, which means that half of… · The distribution is clearly skewed: the average is pulled up by… · Most… fall between… and…, and the most common…, the mode, was… · There is a long tail at the top, but there is also… at the other extreme: … · For…, both… and… deserve attention", es="According to…, the average… was… · However, that figure gives a misleading picture of… · The median… was only…, which means that half of… · The distribution is clearly skewed: the average is pulled up by… · Most… fall between… and…, and the most common…, the mode, was… · There is a long tail at the top, but there is also… at the other extreme: … · For…, both… and… deserve attention", en="According to…, the average… was… · However, that figure gives a misleading picture of… · The median… was only…, which means that half of… · The distribution is clearly skewed: the average is pulled up by… · Most… fall between… and…, and the most common…, the mode, was… · There is a long tail at the top, but there is also… at the other extreme: … · For…, both… and… deserve attention"),
 ),
 ex=[
  ["The average ___ to work is thirty-one minutes.", "commute", ["commute", "compute", "commune"]],
  ["Thirty-one minutes each ___.", "way", ["way", "weigh", "wave"]],
  ["That can't be ___.", "typical", ["typical", "topical", "tropical"]],
  ["Check the ___.", "median", ["median", "meridian", "medium's"]],
  ["The ___ adds everything up and divides.", "mean", ["mean", "mien", "meal"]],
  ["The distribution is ___.", "skewed", ["skewed", "screwed", "skewered"]],
  ["There's a long ___.", "tail", ["tail", "tale", "tall"]],
  ["The average is ___ up by a small group.", "pulled", ["pulled", "polled", "pulsed"]],
  ["The most common answer is the ___.", "mode", ["mode", "mood", "model"]],
  ["Most commutes are ___ between ten and twenty-five minutes.", "clustered", ["clustered", "cluttered", "flustered"]],
  ["A small group ___ journeys of over ninety minutes.", "faces", ["faces", "fakes", "fades"]],
  ["I ___ in 1999.", "retired", ["retired", "rewired", "retried"]],
 ],
 ex2=[
  ["Measures of central ___.", "tendency", ["tendency", "tenancy", "tendon"]],
  ["When data are ___ distributed.", "symmetrically", ["symmetrically", "systematically's", "sympathetically"]],
  ["A typical household is better ___.", "off", ["off", "of", "out"]],
  ["Some examples are now ___.", "dated", ["dated", "dotted", "debated"]],
  ["Measures of ___.", "spread", ["spread", "spreed", "sprout"]],
  ["Half of residents travel less than the ___ time.", "median", ["median", "medal", "meadow"]],
  ["The most common value: the ___.", "mode", ["mode", "mould", "mole"]],
  ["Mrs Goñi decided to ___ in 1999.", "retire", ["retire", "retreat's", "rehire"]],
 ],
 falar=[
  ["That can't be typical.", "Isso não pode ser típico.", "Eso no puede ser lo típico."],
  ["Check the median.", "Confira a mediana.", "Mira la mediana."],
  ["There's a long tail.", "Há uma cauda longa.", "Hay una cola larga."],
  ["Don't hide the long commutes either.", "Também não esconda os trajetos longos.", "Tampoco escondas los trayectos largos."],
  ["And the most common answer?", "E a resposta mais comum?", "¿Y la respuesta más frecuente?"],
  ["So the full picture.", "Então o quadro completo.", "Entonces, el panorama completo."],
  ["Three sentences instead of one misleading number.", "Três frases em vez de um número enganoso.", "Tres frases en lugar de una cifra engañosa."],
  ["My commute is forty seconds.", "Meu trajeto é de quarenta segundos.", "Mi trayecto es de cuarenta segundos."],
  ["Mine is zero.", "O meu é zero.", "El mío es cero."],
  ["I'm the mode, and proud of it.", "Eu sou a moda, e com orgulho.", "Yo soy la moda, y a mucha honra."],
 ],
 trans=[
  ["neg", "The average commute is typical.", ["The average commute isn't typical.", "The average commute is not typical."]],
  ["perg", "The distribution is skewed.", ["Is the distribution skewed?"]],
  ["sujeito", "The long commute raises the average.", ["The long commutes raise the average."], "The long commutes"],
  ["corrigir", "The average is pulled up from a small group.", ["The average is pulled up by a small group."]],
  ["corrigir", "Half of residents travel less of twenty-two minutes.", ["Half of residents travel less than twenty-two minutes."]],
  ["corrigir", "Most commutes fall among ten and twenty-five minutes.", ["Most commutes fall between ten and twenty-five minutes."]],
  ["corrigir", "The average commute is thirty-one minutes each ways.", ["The average commute is thirty-one minutes each way."]],
  ["completar", "(…o trajeto do Teodoro) …Teodoro's ___", ["commute"]],
  ["completar", "(…a loja do outro lado da praça) …the shop across the ___", ["square"]],
  ["completar", "(…a aposentadoria da Mrs Goñi) …Mrs Goñi's ___", ["retirement"]],
 ],
))

ES = {
 "…o inquérito da câmara": "…la encuesta del ayuntamiento",
 "…a planilha do Gorka": "…la hoja de cálculo de Gorka",
 "…a reunião aberta de janeiro": "…la reunión abierta de enero",
 "…os sócios da biblioteca": "…los socios de la biblioteca",
 "…os dados de 2020": "…los datos de 2020",
 "…a rua da Mrs Goñi em 1956": "…la calle de Mrs Goñi en 1956",
 "…as prioridades dos moradores": "…las prioridades de los vecinos",
 "…o inquérito de 2016": "…la encuesta de 2016",
 "…a resposta da Mrs Goñi": "…la respuesta de Mrs Goñi",
 "…o site da câmara": "…la web del ayuntamiento",
 "…o folheto turístico exagerado": "…el folleto turístico exagerado",
 "…a parteira da Lucía": "…la matrona de Lucía",
 "…o trajeto do Teodoro": "…el trayecto de Teodoro",
 "…a loja do outro lado da praça": "…la tienda al otro lado de la plaza",
 "…a aposentadoria da Mrs Goñi": "…la jubilación de Mrs Goñi",
}

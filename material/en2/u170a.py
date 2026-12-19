# Evans Languages — inglês v2 · C2 · Unidade 170 "Leitura e escrita: o resumo C2" · lições 1691–1695
L = []
HR = '<hr class="gram-sep">'

L.append(dict(
 id=1691, tit="What's it really about? Reading for gist, main ideas and detail", pt="Ler no nível C2: ler para captar a ideia geral (skimming) e para buscar informação (scanning), identificar a ideia principal de cada parágrafo (topic sentence), distinguir ideia principal de exemplo, detalhe e digressão, e perguntar What is the writer's main point? — com um artigo longo que a Leire mandou de Bruxelas", es="Leer en nivel C2: leer para captar la idea general (skimming) y para buscar información (scanning), identificar la idea principal de cada párrafo (topic sentence), distinguir la idea principal del ejemplo, el detalle y la digresión, y preguntarse What is the writer's main point?, con un artículo largo que Leire envió desde Bruselas", en="Reading at C2: reading for gist (skimming) and for specific information (scanning), identifying the main idea of each paragraph (the topic sentence), distinguishing main ideas from examples, details and digressions, and asking What is the writer's main point? — with a long article Leire sent from Brussels",
 cenas=[dict(pt="O artigo de Bruxelas", es="El artículo de Bruselas", en="The article from Brussels"), dict(pt="A ideia principal", es="La idea principal", en="The main idea")],
 dlg=[
  ["Leire", "Hi everyone! I'm sending you an article we discussed at work. It's long, but it's fascinating. It's about the four-day working week.", "Oi, pessoal! Estou mandando para vocês um artigo que discutimos no trabalho. É longo, mas é fascinante. É sobre a semana de trabalho de quatro dias.", "¡Hola a todos! Os mando un artículo que comentamos en el trabajo. Es largo, pero fascinante. Trata de la semana laboral de cuatro días."],
  ["Tomás", "Three thousand words? I'll never finish it before class.", "Três mil palavras? Nunca vou terminar antes da aula.", "¿Tres mil palabras? No lo voy a terminar antes de clase."],
  ["Mr Callan", "You don't need to read every word first. Skim it: read the title, the first paragraph, the first sentence of each paragraph and the conclusion.", "Você não precisa ler cada palavra primeiro. Faça uma leitura rápida: leia o título, o primeiro parágrafo, a primeira frase de cada parágrafo e a conclusão.", "No hace falta que leas cada palabra primero. Échale un vistazo: lee el título, el primer párrafo, la primera frase de cada párrafo y la conclusión."],
  ["Siobhan", "Those first sentences are usually the topic sentences. They tell you what each paragraph is about.", "Essas primeiras frases geralmente são as frases-tópico. Elas dizem do que trata cada parágrafo.", "Esas primeras frases suelen ser las frases temáticas. Te dicen de qué trata cada párrafo."],
  ["Tomás", "OK. So the writer's main point is that a four-day week makes workers more productive.", "Certo. Então a ideia principal do autor é que a semana de quatro dias deixa os trabalhadores mais produtivos.", "Vale. Entonces la idea principal del autor es que la semana de cuatro días hace a los trabajadores más productivos."],
  ["Mr Callan", "Is it? Look again at the conclusion. Does the writer say it works everywhere?", "Será? Olhe de novo a conclusão. O autor diz que funciona em todo lugar?", "¿Seguro? Vuelve a mirar la conclusión. ¿Dice el autor que funciona en todas partes?"],
  ["Tomás", "No. Here it says: \"The evidence is promising, but it depends heavily on the type of work.\" So the main point is more cautious.", "Não. Aqui diz: \"A evidência é promissora, mas depende muito do tipo de trabalho.\" Então a ideia principal é mais cautelosa.", "No. Aquí dice: \"La evidencia es prometedora, pero depende mucho del tipo de trabajo.\" Así que la idea principal es más prudente."],
  ["Mr Callan", "Exactly. And the long story about the Icelandic company in paragraph four? Main idea or example?", "Exatamente. E a longa história sobre a empresa islandesa no quarto parágrafo? Ideia principal ou exemplo?", "Exacto. ¿Y la larga historia de la empresa islandesa del cuarto párrafo? ¿Idea principal o ejemplo?"],
 ],
 cena2=[
  ["Siobhan", "An example. It supports the main idea, but you could remove it and the argument would still stand.", "Um exemplo. Ele sustenta a ideia principal, mas daria para tirá-lo e o argumento continuaria de pé.", "Un ejemplo. Apoya la idea principal, pero podrías quitarlo y el argumento seguiría en pie."],
  ["Tomás", "And when I need the exact percentage of workers who were happier, I don't read everything again. I scan for numbers.", "E quando eu precisar da porcentagem exata de trabalhadores mais felizes, não leio tudo de novo. Procuro os números.", "Y cuando necesite el porcentaje exacto de trabajadores más contentos, no lo leo todo otra vez. Busco las cifras."],
  ["Mr Callan", "Skim for the gist, scan for details, then read carefully the parts that matter. That's how professionals read.", "Leitura rápida para a ideia geral, varredura para os detalhes, e depois leitura atenta das partes que importam. É assim que os profissionais leem.", "Lectura rápida para la idea general, búsqueda para los detalles y luego lectura atenta de lo que importa. Así leen los profesionales."],
  ["Leire", "That's exactly what I do at the Commission. Otherwise I'd still be reading last year's reports.", "É exatamente o que eu faço na Comissão. Senão eu ainda estaria lendo os relatórios do ano passado.", "Es justo lo que hago en la Comisión. Si no, todavía estaría leyendo los informes del año pasado."],
 ],
 voc=[
  ["gist", "ideia geral", "idea general", "the main meaning of a text"],
  ["skim", "ler por cima, leitura rápida", "leer por encima", "read quickly to get the gist"],
  ["scan", "procurar informação específica", "buscar información concreta", "look quickly for specific information"],
  ["topic sentence", "frase-tópico", "frase temática", "the sentence that states a paragraph's main idea"],
  ["main point", "ideia principal", "idea principal", "the most important idea"],
  ["four-day week", "semana de quatro dias", "semana de cuatro días", "working four days instead of five"],
  ["productive", "produtivo", "productivo", "achieving a lot"],
  ["cautious", "cauteloso", "prudente", "careful not to say too much"],
  ["promising", "promissor", "prometedor", "likely to be successful"],
  ["depend on", "depender de", "depender de", "be affected or decided by"],
  ["example", "exemplo", "ejemplo", "something that shows what a general idea means"],
  ["digression", "digressão", "digresión", "a part that moves away from the main subject"],
  ["the argument still stands", "o argumento continua de pé", "el argumento sigue en pie", "the argument remains valid"],
  ["percentage", "porcentagem", "porcentaje", "a number expressed as part of 100"],
  ["the parts that matter", "as partes que importam", "lo que importa", "the important sections"],
  ["Icelandic", "islandês", "islandés", "from Iceland"],
 ],
 gram=dict(
  pt="<b>Três modos de ler</b><br>• <b>skimming</b> (ideia geral): título, introdução, primeira frase de cada parágrafo, conclusão<br>• <b>scanning</b> (informação específica): procure números, nomes, datas, palavras-chave<br>• <b>leitura atenta</b>: só as partes que importam para a sua tarefa" + HR +
     "<b>A frase-tópico</b><br>• geralmente a primeira (às vezes a última) frase do parágrafo; o resto desenvolve, exemplifica ou justifica" + HR +
     "<b>Ideia principal × apoio</b><br>• principal: o que o autor quer que você aceite<br>• apoio: exemplos (<i>for instance, take the case of</i>), dados, citações, histórias<br>• teste: se eu tirar esta parte, o argumento continua de pé? Então é apoio" + HR +
     "<b>Cuidado com a conclusão</b><br>• a posição final do autor costuma ser mais cautelosa ou matizada do que o título sugere",
  es="<b>Tres modos de leer</b><br>• <b>skimming</b> (idea general): título, introducción, primera frase de cada párrafo, conclusión<br>• <b>scanning</b> (información concreta): busca cifras, nombres, fechas, palabras clave<br>• <b>lectura atenta</b>: solo de lo que importa para tu tarea" + HR +
     "<b>La frase temática</b><br>• suele ser la primera (a veces la última) del párrafo; el resto desarrolla, ejemplifica o justifica" + HR +
     "<b>Idea principal × apoyo</b><br>• principal: lo que el autor quiere que aceptes<br>• apoyo: ejemplos (<i>for instance, take the case of</i>), datos, citas, historias<br>• prueba: si quito esta parte, ¿sigue en pie el argumento? Entonces es apoyo" + HR +
     "<b>Ojo con la conclusión</b><br>• la postura final del autor suele ser más prudente o matizada de lo que sugiere el título",
  en="Skim for gist · scan for details · read carefully what matters" + HR +
     "Topic sentence: usually first in the paragraph" + HR +
     "Main idea vs support (examples, data, quotes, stories) · the removal test" + HR +
     "Check the conclusion: often more cautious than the title",
 ),
 leitura=dict(
  tit="Four days, five days' work?",
  texto="The idea of a four-day working week, once dismissed as a utopian fantasy, has moved steadily into the mainstream. Over the past decade, governments, trade unions and private companies in several countries have run trials in which employees work around thirty-two hours a week for the same pay. The results have attracted considerable attention, and not a little controversy.\n\nThe most widely reported trials took place in Iceland between 2015 and 2019, involving more than two thousand public sector workers. Researchers found that productivity remained the same or improved in most workplaces, while workers reported lower stress and a better balance between work and private life. Similar trials in Britain, Spain and elsewhere produced broadly comparable findings, with most participating companies choosing to continue the scheme afterwards.\n\nSupporters argue that the benefits go beyond individual wellbeing. Rested employees make fewer mistakes, take fewer sick days and are less likely to leave their jobs. Some economists suggest that a shorter week could also reduce commuting, lower energy use and distribute work more evenly across the population.\n\nCritics, however, raise several objections. Many of the trials were voluntary, meaning that the participating companies were probably those most likely to succeed. Others point out that the model works more easily in office jobs than in sectors such as healthcare, transport or retail, where services must be provided every day and cannot simply be compressed. In such cases, a four-day week may require hiring more staff, which increases costs.\n\nThere are also questions about how the results were measured. Productivity in many service jobs is notoriously difficult to define, and workers who know they are part of a trial may work harder simply because they are being observed.\n\nOn balance, the evidence is promising, but it depends heavily on the type of work and on how the change is introduced. A four-day week is unlikely to be a universal solution. It may, however, be an option worth considering for organisations willing to rethink not just the length of the working week, but the way work itself is organised.",
  perguntas=[
   ["What does the first paragraph mainly do?", "introduce the topic and its growing popularity", ["introduce the topic and its growing popularity", "give the writer's final opinion", "describe the Icelandic trial in detail"]],
   ["What did the Icelandic trials find?", "Productivity stayed the same or improved, and stress fell.", ["Productivity stayed the same or improved, and stress fell.", "Productivity fell sharply.", "Workers wanted to return to five days."]],
   ["What is one criticism mentioned in the text?", "Many trials were voluntary.", ["Many trials were voluntary.", "The trials were too long.", "Nobody measured the results."]],
   ["Why is the model harder in healthcare and transport?", "Services must be provided every day.", ["Services must be provided every day.", "Workers there earn less.", "These sectors refused to take part."]],
   ["What is the writer's overall position?", "cautiously positive, depending on the type of work", ["cautiously positive, depending on the type of work", "completely opposed", "enthusiastic about all sectors"]],
  ],
  glossario=[["utopian", "utópico", "utópico", "ideal but unrealistic"], ["mainstream", "corrente principal", "corriente dominante", "accepted by most people"], ["trade union", "sindicato", "sindicato", "an organisation that protects workers"], ["compress", "comprimir", "comprimir", "make smaller or shorter"], ["notoriously", "notoriamente", "notoriamente", "in a way that is well known, usually for a bad reason"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Leia de novo o texto \"Four days, five days' work?\" e escreva (cerca de 150 palavras): a ideia principal de cada parágrafo numa frase, a posição geral do autor e dois exemplos que o autor usa como apoio. Use pelo menos oito expressões da lição.",
   es="Vuelve a leer el texto \"Four days, five days' work?\" y escribe (unas 150 palabras): la idea principal de cada párrafo en una frase, la postura general del autor y dos ejemplos que usa como apoyo. Usa al menos ocho expresiones de la lección.",
   en="Reread the text \"Four days, five days' work?\" and write (about 150 words): the main idea of each paragraph in one sentence, the writer's overall position and two examples the writer uses as support. Use at least eight expressions from the lesson."),
  min=150, usar=["main idea", "topic sentence", "paragraph", "the writer's main point", "example", "supports", "cautious", "depends on"],
  modelo="Notes on \"Four days, five days' work?\"\n\nParagraph 1: the main idea is that the four-day week has become a serious topic of debate.\nParagraph 2: trials, especially in Iceland, suggest that productivity is maintained and stress is reduced.\nParagraph 3: the writer supports the idea with the view of supporters, who believe the benefits extend to companies, the economy and the environment.\nParagraph 4: critics argue that the trials were voluntary and that the model is harder to apply in some sectors.\nParagraph 5: the measurement of productivity is questionable.\nParagraph 6: the conclusion, which contains the writer's main point.\n\nIn each case, the topic sentence is the first sentence of the paragraph.\n\nThe writer's main point is cautious: the evidence is promising, but success depends on the type of work and on how the change is introduced.\n\nTwo examples that clearly support the argument, and which the writer develops in detail, are the Icelandic trials with two thousand public sector workers and the difficulty of compressing services in healthcare and transport.",
  dicas=dict(pt="Paragraph 1: the main idea is that… · Paragraph 2: … suggest that… · In each case, the topic sentence is… · The writer's main point is cautious: … depends on… · Two examples that support the argument are…", es="Paragraph 1: the main idea is that… · Paragraph 2: … suggest that… · In each case, the topic sentence is… · The writer's main point is cautious: … depends on… · Two examples that support the argument are…", en="Paragraph 1: the main idea is that… · Paragraph 2: … suggest that… · In each case, the topic sentence is… · The writer's main point is cautious: … depends on… · Two examples that support the argument are…"),
 ),
 ex=[
  ["Leire sent an article about the four-day working ___.", "week", ["week", "weak", "weekend"]],
  ["Reading quickly for the general idea is called ___.", "skimming", ["skimming", "scanning", "swimming"]],
  ["Read the first ___ of each paragraph.", "sentence", ["sentence", "sense", "sentiment"]],
  ["Those first sentences are usually the ___ sentences.", "topic", ["topic", "tropic", "typical"]],
  ["Tomás thinks the writer's main ___ is about productivity.", "point", ["point", "pint", "paint"]],
  ["The evidence is ___.", "promising", ["promising", "promised", "promise's"]],
  ["It depends heavily ___ the type of work.", "on", ["on", "of", "from"]],
  ["The real main point is more ___.", "cautious", ["cautious", "cautiously", "caution"]],
  ["The story about the Icelandic company is an ___.", "example", ["example", "exam", "exemplary"]],
  ["You could remove it and the argument would still ___.", "stand", ["stand", "stay's", "stood"]],
  ["Looking quickly for specific numbers is called ___.", "scanning", ["scanning", "skimming", "scamming"]],
  ["Read carefully the parts that ___.", "matter", ["matter", "material", "mattered's"]],
 ],
 ex2=[
  ["Once the idea was dismissed as a ___ fantasy.", "utopian", ["utopian", "European", "utility"]],
  ["The idea has moved into the ___.", "mainstream", ["mainstream", "main street", "downstream"]],
  ["Governments and trade ___ have run trials.", "unions", ["unions", "onions", "unities"]],
  ["Most companies chose to continue the ___.", "scheme", ["scheme", "scene", "schema"]],
  ["Some services cannot simply be ___.", "compressed", ["compressed", "compromised", "depressed"]],
  ["Productivity is ___ difficult to define.", "notoriously", ["notoriously", "notably", "nervously"]],
  ["On ___, the evidence is promising.", "balance", ["balance", "ballot", "basis"]],
  ["A part that moves away from the main subject is a ___.", "digression", ["digression", "depression", "direction"]],
 ],
 falar=[
  ["I'm sending you an article we discussed at work.", "Estou mandando para vocês um artigo que discutimos no trabalho.", "Os mando un artículo que comentamos en el trabajo."],
  ["Three thousand words? I'll never finish it before class.", "Três mil palavras? Nunca vou terminar antes da aula.", "¿Tres mil palabras? No lo voy a terminar antes de clase."],
  ["You don't need to read every word first.", "Você não precisa ler cada palavra primeiro.", "No hace falta que leas cada palabra primero."],
  ["Topic sentences tell you what each paragraph is about.", "As frases-tópico dizem do que trata cada parágrafo.", "Las frases temáticas te dicen de qué trata cada párrafo."],
  ["Look again at the conclusion.", "Olhe de novo a conclusão.", "Vuelve a mirar la conclusión."],
  ["The evidence is promising, but it depends heavily on the type of work.", "A evidência é promissora, mas depende muito do tipo de trabalho.", "La evidencia es prometedora, pero depende mucho del tipo de trabajo."],
  ["Main idea or example?", "Ideia principal ou exemplo?", "¿Idea principal o ejemplo?"],
  ["You could remove it and the argument would still stand.", "Daria para tirá-lo e o argumento continuaria de pé.", "Podrías quitarlo y el argumento seguiría en pie."],
  ["Skim for the gist, scan for details.", "Leitura rápida para a ideia geral, varredura para os detalhes.", "Lectura rápida para la idea general, búsqueda para los detalles."],
  ["That's how professionals read.", "É assim que os profissionais leem.", "Así leen los profesionales."],
 ],
 trans=[
  ["neg", "The writer says the four-day week works everywhere.", ["The writer doesn't say the four-day week works everywhere.", "The writer does not say the four-day week works everywhere."]],
  ["perg", "Leire discussed the article at work.", ["Did Leire discuss the article at work?"]],
  ["sujeito", "The topic sentence tells you what the paragraph is about.", ["Topic sentences tell you what the paragraph is about."], "Topic sentences"],
  ["corrigir", "The success depends heavily of the type of work.", ["The success depends heavily on the type of work."]],
  ["corrigir", "Tomás scanned the article for find the numbers.", ["Tomás scanned the article to find the numbers.", "Tomás scanned the article for the numbers."]],
  ["corrigir", "The writer's main point are more cautious.", ["The writer's main point is more cautious."]],
  ["corrigir", "If you remove the example, the argument would still stand.", ["If you removed the example, the argument would still stand.", "If you remove the example, the argument will still stand."]],
  ["completar", "(…o artigo da Leire) …Leire's ___", ["article"]],
  ["completar", "(…os testes na Islândia) …the trials in ___", ["Iceland"]],
  ["completar", "(…a conclusão do autor) …the writer's ___", ["conclusion"]],
 ],
))

L.append(dict(
 id=1692, tit="Admittedly, regrettably, surely: the writer's stance and tone", pt="Reconhecer a posição e o tom do autor: advérbios de atitude (admittedly, regrettably, surely, undeniably, needless to say, ironically), adjetivos avaliativos (a bold move, a misguided policy, a welcome step), verbos de relato que revelam opinião (claim, concede, insist, allege), perguntas retóricas, aspas e ironia; tons (critical, sceptical, enthusiastic, neutral, dismissive, ironic) — comparando dois artigos sobre o mesmo tema", es="Reconocer la postura y el tono del autor: adverbios de actitud (admittedly, regrettably, surely, undeniably, needless to say, ironically), adjetivos valorativos (a bold move, a misguided policy, a welcome step), verbos de estilo indirecto que revelan opinión (claim, concede, insist, allege), preguntas retóricas, comillas e ironía; tonos (critical, sceptical, enthusiastic, neutral, dismissive, ironic), comparando dos artículos sobre el mismo tema", en="Recognising the writer's stance and tone: attitude adverbs (admittedly, regrettably, surely, undeniably, needless to say, ironically), evaluative adjectives (a bold move, a misguided policy, a welcome step), reporting verbs that reveal opinion (claim, concede, insist, allege), rhetorical questions, scare quotes and irony; tones (critical, sceptical, enthusiastic, neutral, dismissive, ironic) — comparing two articles on the same topic",
 cenas=[dict(pt="Dois artigos, um tema", es="Dos artículos, un tema", en="Two articles, one topic"), dict(pt="Qual é o tom?", es="¿Cuál es el tono?", en="What's the tone?")],
 dlg=[
  ["Mr Callan", "I've given you two short articles about the four-day week. Same facts. Very different writers. What's the difference?", "Dei a vocês dois artigos curtos sobre a semana de quatro dias. Mesmos fatos. Autores muito diferentes. Qual é a diferença?", "Os he dado dos artículos cortos sobre la semana de cuatro días. Mismos datos. Autores muy distintos. ¿Cuál es la diferencia?"],
  ["Siobhan", "The first one is enthusiastic. Look: \"a bold and welcome step\", \"undeniably successful\", \"the results speak for themselves\".", "O primeiro é entusiasmado. Olhem: \"um passo ousado e bem-vindo\", \"inegavelmente bem-sucedido\", \"os resultados falam por si\".", "El primero es entusiasta. Mirad: \"un paso audaz y bienvenido\", \"indudablemente exitoso\", \"los resultados hablan por sí solos\"."],
  ["Xabier", "And the second one is sceptical. \"The so-called success\", \"supporters claim\", \"admittedly, some workers felt happier, but…\"", "E o segundo é cético. \"O suposto sucesso\", \"os defensores alegam\", \"é verdade que alguns trabalhadores se sentiram mais felizes, mas…\"", "Y el segundo es escéptico. \"El supuesto éxito\", \"los partidarios afirman\", \"hay que reconocer que algunos trabajadores se sintieron más felices, pero…\""],
  ["Mr Callan", "Good. Notice the reporting verbs. \"Claim\" suggests the writer doesn't fully believe it. \"Show\" or \"demonstrate\" would suggest the opposite.", "Muito bem. Reparem nos verbos de relato. \"Claim\" sugere que o autor não acredita totalmente. \"Show\" ou \"demonstrate\" sugeririam o contrário.", "Bien. Fijaos en los verbos de estilo indirecto. \"Claim\" sugiere que el autor no se lo cree del todo. \"Show\" o \"demonstrate\" sugerirían lo contrario."],
  ["Tomás", "And \"admittedly\" is interesting. The writer concedes a point, but only to attack it in the next sentence.", "E \"admittedly\" é interessante. O autor admite um ponto, mas só para atacá-lo na frase seguinte.", "Y \"admittedly\" es interesante. El autor concede un punto, pero solo para atacarlo en la frase siguiente."],
  ["Mr Callan", "Exactly. What about this line: \"Surely nobody believes that hospitals can close on Fridays?\"", "Exatamente. E esta frase: \"Certamente ninguém acredita que hospitais possam fechar às sextas, não é?\"", "Exacto. ¿Y esta frase?: \"¿No pensará nadie en serio que los hospitales pueden cerrar los viernes?\""],
  ["Siobhan", "A rhetorical question with \"surely\". The tone is almost dismissive, as if the idea were ridiculous.", "Uma pergunta retórica com \"surely\". O tom é quase de desdém, como se a ideia fosse ridícula.", "Una pregunta retórica con \"surely\". El tono es casi despectivo, como si la idea fuera ridícula."],
  ["Mr Callan", "Very good. In a C2 exam, you'll often be asked about the writer's attitude. The answer is hidden in exactly these small words.", "Muito bem. Numa prova C2, muitas vezes vão perguntar sobre a atitude do autor. A resposta está escondida exatamente nessas palavrinhas.", "Muy bien. En un examen C2 os preguntarán a menudo por la actitud del autor. La respuesta está escondida justo en estas palabritas."],
 ],
 cena2=[
  ["Xabier", "So which writer is right?", "Então qual autor está certo?", "¿Y cuál de los dos tiene razón?"],
  ["Mr Callan", "That's a different question. Recognising stance isn't the same as agreeing with it. A neutral summary must remove both tones.", "Essa é outra pergunta. Reconhecer a posição não é o mesmo que concordar com ela. Um resumo neutro deve tirar os dois tons.", "Esa es otra pregunta. Reconocer la postura no es lo mismo que estar de acuerdo. Un resumen neutral tiene que quitar los dos tonos."],
  ["Tomás", "So in my summary, instead of \"the so-called success\", I'd write \"the reported results\".", "Então no meu resumo, em vez de \"o suposto sucesso\", eu escreveria \"os resultados relatados\".", "Entonces en mi resumen, en vez de \"el supuesto éxito\", pondría \"los resultados publicados\"."],
  ["Mr Callan", "Needless to say, that's exactly right.", "Nem é preciso dizer que é exatamente isso.", "Ni que decir tiene que es exactamente así."],
 ],
 voc=[
  ["stance", "posição, postura", "postura", "a writer's attitude or opinion"],
  ["tone", "tom", "tono", "the feeling expressed by the way something is written"],
  ["enthusiastic", "entusiasmado", "entusiasta", "showing great interest and approval"],
  ["sceptical", "cético", "escéptico", "doubting that something is true"],
  ["dismissive", "desdenhoso", "despectivo", "showing that something is not worth considering"],
  ["admittedly", "é verdade que, reconheça-se", "hay que reconocer que", "used to admit something before arguing against it"],
  ["undeniably", "inegavelmente", "indudablemente", "in a way that cannot be denied"],
  ["surely", "certamente (com surpresa)", "seguramente, ¿no?", "used to express disbelief or to persuade"],
  ["regrettably", "lamentavelmente", "lamentablemente", "unfortunately"],
  ["needless to say", "nem é preciso dizer", "ni que decir tiene", "obviously"],
  ["claim", "alegar, afirmar", "afirmar", "say something is true without proof"],
  ["concede", "conceder, admitir", "conceder, reconocer", "admit that something is true"],
  ["evaluative", "avaliativo", "valorativo", "expressing a judgement"],
  ["bold", "ousado", "audaz", "brave and confident"],
  ["welcome", "bem-vindo", "bienvenido, positivo", "pleasing and wanted"],
  ["misguided", "equivocado", "desacertado", "based on wrong ideas"],
 ],
 gram=dict(
  pt="<b>Pistas da posição do autor</b><br>• advérbios de atitude: <i>admittedly · regrettably · surely · undeniably · needless to say · ironically · predictably</i><br>• adjetivos avaliativos: <i>a bold move · a welcome step · a misguided policy · a flawed study</i>" + HR +
     "<b>Verbos de relato</b><br>• neutros: <i>say · state · report · note</i><br>• positivos (o autor aceita): <i>show · demonstrate · prove · point out</i><br>• distanciados (o autor duvida): <i>claim · allege · insist · maintain</i><br>• concessão: <i>concede · acknowledge · admit</i>" + HR +
     "<b>Outros sinais</b><br>• <i>Admittedly…, but…</i> = concede para atacar · perguntas retóricas com <i>surely</i> · aspas e <i>so-called</i> = ironia" + HR +
     "<b>Tons</b><br>• <i>enthusiastic · critical · sceptical · dismissive · neutral · ironic · cautious · alarmist</i><br>• resumo neutro: tire os sinais de tom (<i>so-called success → reported results</i>)",
  es="<b>Pistas de la postura del autor</b><br>• adverbios de actitud: <i>admittedly · regrettably · surely · undeniably · needless to say · ironically · predictably</i><br>• adjetivos valorativos: <i>a bold move · a welcome step · a misguided policy · a flawed study</i>" + HR +
     "<b>Verbos de estilo indirecto</b><br>• neutros: <i>say · state · report · note</i><br>• positivos (el autor lo acepta): <i>show · demonstrate · prove · point out</i><br>• distanciados (el autor duda): <i>claim · allege · insist · maintain</i><br>• concesión: <i>concede · acknowledge · admit</i>" + HR +
     "<b>Otras señales</b><br>• <i>Admittedly…, but…</i> = concede para atacar · preguntas retóricas con <i>surely</i> · comillas y <i>so-called</i> = ironía" + HR +
     "<b>Tonos</b><br>• <i>enthusiastic · critical · sceptical · dismissive · neutral · ironic · cautious · alarmist</i><br>• resumen neutral: quita las señales de tono (<i>so-called success → reported results</i>)",
  en="Attitude adverbs: <i>admittedly · regrettably · surely · undeniably · needless to say</i> · evaluative adjectives" + HR +
     "Reporting verbs: neutral (<i>say, state</i>) · accepting (<i>show, demonstrate</i>) · distancing (<i>claim, allege</i>) · conceding (<i>concede, acknowledge</i>)" + HR +
     "<i>Admittedly…, but…</i> · rhetorical <i>surely</i> · scare quotes" + HR +
     "Tones · a neutral summary removes them",
 ),
 leitura=dict(
  tit="Reading the writer, not just the words",
  texto="Two newspaper articles can report exactly the same facts and leave readers with completely different impressions. The difference lies not in what is said but in how it is said: in the choice of verbs, adjectives and adverbs, in what is placed first and what is buried at the end, and in what is quoted, questioned or left out altogether. Learning to notice these choices is one of the defining skills of an advanced reader.\n\nConsider reporting verbs. A journalist who writes that a minister \"said\" something is neutral; one who writes that the minister \"admitted\" it implies that it was embarrassing or reluctantly revealed; one who writes that the minister \"claimed\" it suggests doubt. Similarly, the word \"insisted\" can make a speaker sound stubborn, while \"pointed out\" makes them sound reasonable. Readers rarely notice these choices consciously, but they shape opinion powerfully.\n\nAttitude adverbs work in a similar way. \"Regrettably, the plan was rejected\" tells us that the writer supported the plan. \"Predictably, the plan was rejected\" suggests that the writer saw the rejection coming, and perhaps thought it typical of those who rejected it. \"Admittedly\" signals a concession, usually followed by a \"but\" that carries the writer's real view. \"Surely\", particularly in a question, invites the reader to share the writer's disbelief.\n\nEvaluative language can also be subtle. Describing a policy as \"ambitious\" may be praise or a polite way of saying unrealistic. Calling a study \"controversial\" may simply mean that people disagree about it, or may hint that it is unreliable. Context is everything.\n\nNone of this means that every writer is trying to manipulate readers. Most writing involves some point of view, and expressing it openly is often more honest than pretending to be completely neutral. The problem arises when readers absorb a writer's stance without realising it, mistaking opinion for fact.\n\nFor learners preparing for advanced examinations, questions about the writer's attitude are among the most challenging. The best strategy is to look not only at the main statements but at the small words around them: the adverbs, the verbs, the adjectives, and the quiet shifts in tone that reveal what the writer really thinks.",
  perguntas=[
   ["Where does the difference between two reports of the same facts lie?", "in how the facts are presented", ["in how the facts are presented", "in the number of facts", "in the length of the articles"]],
   ["What does \"claimed\" suggest?", "doubt", ["doubt", "agreement", "neutrality"]],
   ["What does \"Regrettably, the plan was rejected\" show?", "The writer supported the plan.", ["The writer supported the plan.", "The writer opposed the plan.", "The writer has no opinion."]],
   ["What can \"ambitious\" mean, according to the text?", "praise or a polite way of saying unrealistic", ["praise or a polite way of saying unrealistic", "always negative", "always positive"]],
   ["What is the best strategy for attitude questions?", "look at the small words around the main statements", ["look at the small words around the main statements", "read only the title", "count the paragraphs"]],
  ],
  glossario=[["buried", "enterrado, escondido", "enterrado, escondido", "hidden where it is hard to find"], ["reluctantly", "relutantemente", "a regañadientes", "unwillingly"], ["stubborn", "teimoso", "terco", "refusing to change your mind"], ["hint", "insinuar, dar a entender", "insinuar", "suggest indirectly"], ["absorb", "absorver", "absorber", "take in without noticing"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva duas versões curtas (cerca de 75 palavras cada) do mesmo fato — por exemplo, a cidade decidiu fechar uma rua ao trânsito: uma entusiasmada e outra cética. Depois, uma frase neutra. Use pelo menos oito palavras da lição que revelam posição.",
   es="Escribe dos versiones cortas (unas 75 palabras cada una) del mismo hecho —por ejemplo, el ayuntamiento ha decidido cerrar una calle al tráfico—: una entusiasta y otra escéptica. Después, una frase neutral. Usa al menos ocho palabras de la lección que revelen postura.",
   en="Write two short versions (about 75 words each) of the same fact — for example, the town council has decided to close a street to traffic: one enthusiastic and one sceptical. Then add one neutral sentence. Use at least eight words from the lesson that reveal stance."),
  min=150, usar=["a bold", "welcome", "undeniably", "Admittedly", "claim", "so-called", "Surely", "Needless to say"],
  modelo="Version 1 (enthusiastic)\n\nIn a bold and welcome decision, Irurtzun town council has closed the main street to cars. The move is undeniably good news for families, who can now walk safely to school, and for local shops, which expect more customers on foot. Studies from other towns show that pedestrian streets reduce pollution and bring communities together. Needless to say, children are already playing where cars once parked.\n\nVersion 2 (sceptical)\n\nThe town council has closed the main street to cars in what it calls an \"exciting experiment\". Supporters claim that the so-called pedestrian zone will bring more customers to local shops. Admittedly, the street is quieter. But surely someone has considered the elderly residents who can no longer park outside their homes? Regrettably, nobody asked them before the decision was made.\n\nNeutral version\n\nThe town council has closed the main street to cars; the decision has been welcomed by some residents and criticised by others.",
  dicas=dict(pt="Versão 1: In a bold and welcome decision, … · undeniably good news · Studies… show that… · Needless to say, … · Versão 2: in what it calls an \"…\" · Supporters claim that the so-called… · Admittedly, … But surely…? · Regrettably, … · Versão neutra: … has been welcomed by some… and criticised by others", es="Versión 1: In a bold and welcome decision, … · undeniably good news · Studies… show that… · Needless to say, … · Versión 2: in what it calls an \"…\" · Supporters claim that the so-called… · Admittedly, … But surely…? · Regrettably, … · Versión neutral: … has been welcomed by some… and criticised by others", en="Version 1: In a bold and welcome decision, … · undeniably good news · Studies… show that… · Needless to say, … · Version 2: in what it calls an \"…\" · Supporters claim that the so-called… · Admittedly, … But surely…? · Regrettably, … · Neutral version: … has been welcomed by some… and criticised by others"),
 ),
 ex=[
  ["The two articles have the same facts but different ___.", "writers", ["writers", "writings", "writes"]],
  ["The first article is ___.", "enthusiastic", ["enthusiastic", "enthusiasm", "enthusiast"]],
  ["\"A bold and ___ step.\"", "welcome", ["welcome", "welcomed's", "well come"]],
  ["The second article is ___.", "sceptical", ["sceptical", "septic", "spectacle"]],
  ["\"Supporters ___\" suggests doubt.", "claim", ["claim", "clam", "claimed's"]],
  ["\"___, some workers felt happier, but…\"", "Admittedly", ["Admittedly", "Admitted", "Admission"]],
  ["The writer ___ a point, but only to attack it.", "concedes", ["concedes", "conceives", "conceals"]],
  ["\"___ nobody believes that hospitals can close on Fridays?\"", "Surely", ["Surely", "Sure", "Securely"]],
  ["The tone is almost ___.", "dismissive", ["dismissive", "dismissal", "dismissed's"]],
  ["Recognising ___ isn't the same as agreeing with it.", "stance", ["stance", "stanza", "distance"]],
  ["A neutral summary must remove both ___.", "tones", ["tones", "tons", "tunes"]],
  ["\"___ to say, that's exactly right.\"", "Needless", ["Needless", "Needful", "Needlessly"]],
 ],
 ex2=[
  ["\"Admitted\" implies something was ___ revealed.", "reluctantly", ["reluctantly", "reluctant", "relevantly"]],
  ["\"Insisted\" can make a speaker sound ___.", "stubborn", ["stubborn", "stubble", "stable"]],
  ["\"___, the plan was rejected\" shows the writer saw it coming.", "Predictably", ["Predictably", "Predictable", "Prediction"]],
  ["Calling a study \"controversial\" may ___ that it is unreliable.", "hint", ["hint", "hunt", "hind"]],
  ["Readers may ___ a writer's stance without realising it.", "absorb", ["absorb", "observe", "absurd"]],
  ["Important facts may be ___ at the end.", "buried", ["buried", "burned", "hurried"]],
  ["A policy based on wrong ideas is ___.", "misguided", ["misguided", "guided", "misled's"]],
  ["Words expressing a judgement are ___.", "evaluative", ["evaluative", "evaluation", "evacuated"]],
 ],
 falar=[
  ["Same facts. Very different writers.", "Mesmos fatos. Autores muito diferentes.", "Mismos datos. Autores muy distintos."],
  ["The first one is enthusiastic.", "O primeiro é entusiasmado.", "El primero es entusiasta."],
  ["And the second one is sceptical.", "E o segundo é cético.", "Y el segundo es escéptico."],
  ["Notice the reporting verbs.", "Reparem nos verbos de relato.", "Fijaos en los verbos de estilo indirecto."],
  ["Claim suggests the writer doesn't fully believe it.", "Claim sugere que o autor não acredita totalmente.", "Claim sugiere que el autor no se lo cree del todo."],
  ["The writer concedes a point, but only to attack it.", "O autor admite um ponto, mas só para atacá-lo.", "El autor concede un punto, pero solo para atacarlo."],
  ["The tone is almost dismissive.", "O tom é quase de desdém.", "El tono es casi despectivo."],
  ["Recognising stance isn't the same as agreeing with it.", "Reconhecer a posição não é o mesmo que concordar com ela.", "Reconocer la postura no es lo mismo que estar de acuerdo."],
  ["A neutral summary must remove both tones.", "Um resumo neutro deve tirar os dois tons.", "Un resumen neutral tiene que quitar los dos tonos."],
  ["Needless to say, that's exactly right.", "Nem é preciso dizer que é exatamente isso.", "Ni que decir tiene que es exactamente así."],
 ],
 trans=[
  ["neg", "The second writer believes the claims.", ["The second writer doesn't believe the claims.", "The second writer does not believe the claims."]],
  ["perg", "The first article is enthusiastic.", ["Is the first article enthusiastic?"]],
  ["sujeito", "The writer concedes a point before attacking it.", ["The writers concede a point before attacking it."], "The writers"],
  ["corrigir", "Admittedly, some workers felt happier, and the results are weak.", ["Admittedly, some workers felt happier, but the results are weak."]],
  ["corrigir", "The second article is sceptic about the four-day week.", ["The second article is sceptical about the four-day week."]],
  ["corrigir", "Needless saying, Tomás was exactly right.", ["Needless to say, Tomás was exactly right."]],
  ["corrigir", "Recognising stance isn't the same that agreeing with it.", ["Recognising stance isn't the same as agreeing with it."]],
  ["completar", "(…a atitude do autor do segundo artigo) …the attitude of the second ___", ["writer"]],
  ["completar", "(…os verbos de relato) …the reporting ___", ["verbs"]],
  ["completar", "(…um resumo neutro) …a neutral ___", ["summary"]],
 ],
))

L.append(dict(
 id=1693, tit="In other words: paraphrasing without copying", pt="Parafrasear no nível C2: dizer a mesma ideia com outras palavras — sinônimos e expressões equivalentes (reduce → cut, bring down), mudar a classe das palavras (decide → decision, productive → productivity), reorganizar a frase (ativa ↔ passiva, ordem das orações), condensar, e evitar os erros comuns (copiar frases, mudar o sentido, trocar só uma palavra) — reescrevendo trechos do artigo para o resumo", es="Parafrasear en nivel C2: decir la misma idea con otras palabras: sinónimos y expresiones equivalentes (reduce → cut, bring down), cambiar la categoría de las palabras (decide → decision, productive → productivity), reorganizar la frase (activa ↔ pasiva, orden de las oraciones), condensar, y evitar los errores frecuentes (copiar frases, cambiar el sentido, cambiar solo una palabra), reescribiendo fragmentos del artículo para el resumen", en="Paraphrasing at C2: saying the same idea in other words — synonyms and equivalent expressions (reduce → cut, bring down), changing word class (decide → decision, productive → productivity), restructuring the sentence (active ↔ passive, clause order), condensing, and avoiding common mistakes (copying sentences, changing the meaning, swapping only one word) — rewriting parts of the article for a summary",
 cenas=[dict(pt="Com suas palavras", es="Con tus palabras", en="In your own words"), dict(pt="Não mude o sentido", es="No cambies el sentido", en="Don't change the meaning")],
 dlg=[
  ["Mr Callan", "Today we practise paraphrasing. Original sentence: \"Researchers found that productivity remained the same or improved in most workplaces.\"", "Hoje vamos praticar paráfrase. Frase original: \"Pesquisadores descobriram que a produtividade se manteve ou melhorou na maioria dos locais de trabalho.\"", "Hoy practicamos la paráfrasis. Frase original: \"Los investigadores descubrieron que la productividad se mantuvo o mejoró en la mayoría de los lugares de trabajo.\""],
  ["Xabier", "\"Researchers discovered that productivity stayed the same or got better in most workplaces.\"", "\"Pesquisadores descobriram que a produtividade ficou igual ou melhorou na maioria dos locais de trabalho.\"", "\"Los investigadores descubrieron que la productividad se quedó igual o mejoró en la mayoría de los lugares de trabajo.\""],
  ["Mr Callan", "That's not a paraphrase, Xabier. You've just swapped three words. The structure is identical.", "Isso não é uma paráfrase, Xabier. Você só trocou três palavras. A estrutura é idêntica.", "Eso no es una paráfrasis, Xabier. Solo has cambiado tres palabras. La estructura es idéntica."],
  ["Siobhan", "\"In most of the workplaces studied, there was no fall in productivity, and in many cases it rose.\"", "\"Na maioria dos locais de trabalho estudados, não houve queda de produtividade, e em muitos casos ela aumentou.\"", "\"En la mayoría de los lugares de trabajo estudiados no hubo caída de la productividad, y en muchos casos aumentó.\""],
  ["Mr Callan", "Much better. You've changed the order, used nouns like \"fall\", and the meaning is the same.", "Muito melhor. Você mudou a ordem, usou substantivos como \"fall\", e o sentido é o mesmo.", "Mucho mejor. Has cambiado el orden, has usado sustantivos como \"fall\" y el sentido es el mismo."],
  ["Tomás", "My turn: \"The four-day week makes everyone more productive.\"", "Minha vez: \"A semana de quatro dias deixa todo mundo mais produtivo.\"", "Me toca: \"La semana de cuatro días hace a todo el mundo más productivo.\""],
  ["Mr Callan", "Careful, Tomás. The original said \"most workplaces\" and \"the same or improved\". You've changed the meaning. Everyone and more productive are much stronger claims.", "Cuidado, Tomás. O original dizia \"a maioria dos locais\" e \"se manteve ou melhorou\". Você mudou o sentido. Todo mundo e mais produtivo são afirmações muito mais fortes.", "Cuidado, Tomás. El original decía \"la mayoría de los lugares\" y \"se mantuvo o mejoró\". Has cambiado el sentido. Todo el mundo y más productivo son afirmaciones mucho más fuertes."],
  ["Tomás", "Right. A paraphrase must keep the same level of certainty.", "Certo. Uma paráfrase deve manter o mesmo grau de certeza.", "Vale. Una paráfrasis tiene que mantener el mismo grado de certeza."],
 ],
 cena2=[
  ["Mr Callan", "One more technique: change the word class. \"Workers decided to continue the scheme.\"", "Mais uma técnica: mudar a classe da palavra. \"Os trabalhadores decidiram continuar o programa.\"", "Una técnica más: cambiar la categoría de la palabra. \"Los trabajadores decidieron continuar con el programa.\""],
  ["Siobhan", "\"The decision to continue the scheme was taken by the workers.\" Verb to noun, and active to passive.", "\"A decisão de continuar o programa foi tomada pelos trabalhadores.\" Verbo para substantivo, e ativa para passiva.", "\"La decisión de continuar con el programa la tomaron los trabajadores.\" Verbo a sustantivo, y activa a pasiva."],
  ["Xabier", "Or: \"The workers chose to keep the scheme going.\"", "Ou: \"Os trabalhadores optaram por manter o programa.\"", "O: \"Los trabajadores optaron por mantener el programa.\""],
  ["Mr Callan", "Both good. Paraphrasing isn't about finding clever synonyms. It's about understanding the idea so well that you can rebuild it.", "Ambas boas. Parafrasear não é encontrar sinônimos espertos. É entender a ideia tão bem que você consegue reconstruí-la.", "Las dos están bien. Parafrasear no es encontrar sinónimos ingeniosos. Es entender la idea tan bien que puedas reconstruirla."],
 ],
 voc=[
  ["paraphrase", "paráfrase, parafrasear", "paráfrasis, parafrasear", "express the same meaning in different words"],
  ["in other words", "em outras palavras", "en otras palabras", "said differently"],
  ["swap", "trocar", "cambiar", "replace one thing with another"],
  ["structure", "estrutura", "estructura", "the way parts are arranged"],
  ["identical", "idêntico", "idéntico", "exactly the same"],
  ["word class", "classe gramatical", "categoría gramatical", "noun, verb, adjective, etc."],
  ["synonym", "sinônimo", "sinónimo", "a word with the same meaning"],
  ["level of certainty", "grau de certeza", "grado de certeza", "how sure a statement is"],
  ["claim", "afirmação", "afirmación", "a statement that something is true"],
  ["rebuild", "reconstruir", "reconstruir", "build again"],
  ["keep something going", "manter algo funcionando", "mantener algo en marcha", "continue something"],
  ["fall", "queda", "caída", "a decrease"],
  ["rise", "aumentar, subir", "aumentar, subir", "increase"],
  ["condense", "condensar", "condensar", "express in fewer words"],
  ["plagiarism", "plágio", "plagio", "copying someone else's words as your own"],
  ["equivalent", "equivalente", "equivalente", "having the same value or meaning"],
 ],
 gram=dict(
  pt="<b>Técnicas de paráfrase</b><br>• sinônimos e equivalentes: <i>found → discovered, showed · improved → rose, got better · most → the majority of</i><br>• mudar a classe da palavra: <i>decided → the decision · productive → productivity · fell → a fall in</i><br>• reorganizar: ativa ↔ passiva; inverter a ordem das orações; começar por outro elemento" + HR +
     "<b>Exemplo</b><br>• original: <i>Researchers found that productivity remained the same or improved in most workplaces.</i><br>• paráfrase: <i>In most of the workplaces studied, there was no fall in productivity, and in many cases it rose.</i>" + HR +
     "<b>Erros comuns</b><br>• trocar só algumas palavras (estrutura idêntica = quase cópia)<br>• mudar o sentido ou o grau de certeza: <i>most → everyone · may → will</i><br>• sinônimos inadequados ao contexto: <i>scheme</i> (programa) ≠ <i>plot</i> (conspiração)" + HR +
     "<b>Método</b><br>• leia, entenda, feche o texto, escreva, compare com o original",
  es="<b>Técnicas de paráfrasis</b><br>• sinónimos y equivalentes: <i>found → discovered, showed · improved → rose, got better · most → the majority of</i><br>• cambiar la categoría de la palabra: <i>decided → the decision · productive → productivity · fell → a fall in</i><br>• reorganizar: activa ↔ pasiva; invertir el orden de las oraciones; empezar por otro elemento" + HR +
     "<b>Ejemplo</b><br>• original: <i>Researchers found that productivity remained the same or improved in most workplaces.</i><br>• paráfrasis: <i>In most of the workplaces studied, there was no fall in productivity, and in many cases it rose.</i>" + HR +
     "<b>Errores frecuentes</b><br>• cambiar solo unas palabras (estructura idéntica = casi copia)<br>• cambiar el sentido o el grado de certeza: <i>most → everyone · may → will</i><br>• sinónimos inadecuados al contexto: <i>scheme</i> (programa) ≠ <i>plot</i> (conspiración)" + HR +
     "<b>Método</b><br>• lee, entiende, cierra el texto, escribe, compara con el original",
  en="Synonyms · change word class · restructure (active ↔ passive, clause order)" + HR +
     "<i>Researchers found that… → In most of the workplaces studied, there was no fall in…</i>" + HR +
     "Mistakes: swapping a few words · changing meaning or certainty · wrong synonyms" + HR +
     "Read, understand, close the text, write, compare",
 ),
 leitura=dict(
  tit="Why paraphrasing is harder than it looks",
  texto="Teachers of academic writing often say that paraphrasing is the single most important skill their students need to develop, and the one they find hardest. To paraphrase is to express another writer's idea in your own words and structure while keeping its meaning intact. It sounds simple. In practice, it requires a deep understanding of the original, a wide vocabulary and considerable control of grammar.\n\nThe most common problem is what researchers call \"patchwriting\": copying a sentence and replacing some of its words with synonyms while leaving the structure unchanged. Patchwriting is not always deliberate dishonesty. It often occurs when writers, particularly those working in a second language, do not yet understand the original fully, or lack the confidence to rebuild it in their own way. Nevertheless, universities usually treat it as a form of plagiarism, because the resulting text still depends too closely on the source.\n\nA second problem is distortion. In an effort to sound different, writers sometimes change the meaning of the original, often by making it stronger or more general. A source that says a treatment \"may reduce symptoms in some patients\" becomes, in careless paraphrase, \"the treatment cures the disease\". Such changes can have serious consequences, especially in scientific, legal and medical contexts.\n\nExperienced writers tend to follow a similar process. They read the original passage carefully, sometimes several times, until they understand not just the words but the idea behind them. Then they put the original aside and write the idea from memory, using their own vocabulary and structure. Finally, they compare their version with the source, checking that nothing important has been lost, added or exaggerated, and that no distinctive phrases have been copied without quotation marks.\n\nUseful techniques include changing the word class of key terms, turning verbs into nouns or vice versa; switching between active and passive; reordering information; and combining or splitting sentences. Synonyms have their place, but they are the least important tool, and the most dangerous, since few words are perfect substitutes for others.\n\nUltimately, a good paraphrase is evidence of understanding. That is precisely why examiners ask for it.",
  perguntas=[
   ["What is paraphrasing?", "expressing another writer's idea in your own words and structure", ["expressing another writer's idea in your own words and structure", "copying a text exactly", "translating a text"]],
   ["What is patchwriting?", "replacing some words but keeping the structure", ["replacing some words but keeping the structure", "writing on a patch of paper", "writing without punctuation"]],
   ["What is distortion in paraphrase?", "changing the meaning of the original", ["changing the meaning of the original", "making the text shorter", "using quotation marks"]],
   ["What do experienced writers do after writing from memory?", "compare their version with the source", ["compare their version with the source", "delete the original", "ask a friend to rewrite it"]],
   ["Why are synonyms called the most dangerous tool?", "Few words are perfect substitutes for others.", ["Few words are perfect substitutes for others.", "They are too difficult to find.", "Examiners forbid them."]],
  ],
  glossario=[["intact", "intacto", "intacto", "complete and undamaged"], ["patchwriting", "colcha de retalhos (cópia disfarçada)", "copia maquillada", "copying with only a few words changed"], ["distortion", "distorção", "distorsión", "a change that makes something false"], ["substitute", "substituto", "sustituto", "something used in place of another"], ["vice versa", "vice-versa", "viceversa", "the other way round"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Parafraseie cinco frases do texto \"Four days, five days' work?\" (lição 1691) e, para cada uma, diga em poucas palavras que técnica usou. Total: cerca de 150 palavras. Use pelo menos oito expressões da lição.",
   es="Parafrasea cinco frases del texto \"Four days, five days' work?\" (lección 1691) y, para cada una, di en pocas palabras qué técnica has usado. En total, unas 150 palabras. Usa al menos ocho expresiones de la lección.",
   en="Paraphrase five sentences from the text \"Four days, five days' work?\" (lesson 1691) and, for each one, say briefly which technique you used. About 150 words in total. Use at least eight expressions from the lesson."),
  min=150, usar=["Original", "Paraphrase", "word class", "active", "passive", "synonym", "the same meaning", "level of certainty"],
  modelo="1. Original: \"Critics raise several objections.\"\nParaphrase: \"Several objections have been raised by those who oppose the idea.\"\nTechnique: active to passive, and a phrase instead of \"critics\".\n\n2. Original: \"Rested employees make fewer mistakes.\"\nParaphrase: \"When workers are well rested, errors become less frequent.\"\nTechnique: a synonym for \"mistakes\" and a completely new clause order.\n\n3. Original: \"Many of the trials were voluntary.\"\nParaphrase: \"Participation in a large number of the trials was voluntary.\"\nTechnique: change of word class, from \"trials were\" to the noun \"participation\".\n\n4. Original: \"A four-day week may require hiring more staff.\"\nParaphrase: \"Companies might need to take on extra employees.\"\nTechnique: same level of certainty, with \"might\" for \"may\".\n\n5. Original: \"The evidence is promising.\"\nParaphrase: \"The results so far give cause for optimism.\"\nTechnique: a completely new structure with the same meaning, which is the most difficult but also the most effective method.",
  dicas=dict(pt="1. Original: \"…\" · Paraphrase: \"…\" · Technique: active to passive · a synonym for… · a new clause order · change of word class · same level of certainty · a completely new structure with the same meaning", es="1. Original: \"…\" · Paraphrase: \"…\" · Technique: active to passive · a synonym for… · a new clause order · change of word class · same level of certainty · a completely new structure with the same meaning", en="1. Original: \"…\" · Paraphrase: \"…\" · Technique: active to passive · a synonym for… · a new clause order · change of word class · same level of certainty · a completely new structure with the same meaning"),
 ),
 ex=[
  ["Today they practise ___.", "paraphrasing", ["paraphrasing", "paragraphing", "parachuting"]],
  ["Xabier just ___ three words.", "swapped", ["swapped", "swept", "stopped"]],
  ["The structure was ___.", "identical", ["identical", "identity", "ideal"]],
  ["Siobhan used nouns like \"___\".", "fall", ["fall", "fell", "fail"]],
  ["Tomás changed the ___.", "meaning", ["meaning", "means", "mining"]],
  ["\"Everyone\" is a much stronger ___.", "claim", ["claim", "clam", "climb"]],
  ["A paraphrase must keep the same level of ___.", "certainty", ["certainty", "certain", "certificate"]],
  ["Another technique is to change the word ___.", "class", ["class", "glass", "clause"]],
  ["\"The ___ to continue the scheme was taken by the workers.\"", "decision", ["decision", "decide", "decisive"]],
  ["Verb to noun, and active to ___.", "passive", ["passive", "passion", "passage"]],
  ["\"The workers chose to keep the scheme ___.\"", "going", ["going", "gone", "go's"]],
  ["It's about understanding the idea so well that you can ___ it.", "rebuild", ["rebuild", "rebuilt", "rebel"]],
 ],
 ex2=[
  ["A paraphrase keeps the meaning ___.", "intact", ["intact", "in fact", "contact"]],
  ["Copying with a few words changed is called ___.", "patchwriting", ["patchwriting", "handwriting", "typewriting"]],
  ["Universities treat patchwriting as a form of ___.", "plagiarism", ["plagiarism", "pluralism", "pragmatism"]],
  ["Changing the meaning of the original is ___.", "distortion", ["distortion", "distraction", "destruction"]],
  ["Few words are perfect ___ for others.", "substitutes", ["substitutes", "subscribers", "substances"]],
  ["Turning verbs into nouns or ___ versa.", "vice", ["vice", "voice", "vise"]],
  ["A word with the same meaning is a ___.", "synonym", ["synonym", "antonym", "cinnamon"]],
  ["A good paraphrase is ___ of understanding.", "evidence", ["evidence", "evident", "evade"]],
 ],
 falar=[
  ["Today we practise paraphrasing.", "Hoje vamos praticar paráfrase.", "Hoy practicamos la paráfrasis."],
  ["That's not a paraphrase. You've just swapped three words.", "Isso não é uma paráfrase. Você só trocou três palavras.", "Eso no es una paráfrasis. Solo has cambiado tres palabras."],
  ["The structure is identical.", "A estrutura é idêntica.", "La estructura es idéntica."],
  ["In most of the workplaces studied, there was no fall in productivity.", "Na maioria dos locais de trabalho estudados, não houve queda de produtividade.", "En la mayoría de los lugares de trabajo estudiados no hubo caída de la productividad."],
  ["You've changed the order, and the meaning is the same.", "Você mudou a ordem, e o sentido é o mesmo.", "Has cambiado el orden y el sentido es el mismo."],
  ["Careful. You've changed the meaning.", "Cuidado. Você mudou o sentido.", "Cuidado. Has cambiado el sentido."],
  ["A paraphrase must keep the same level of certainty.", "Uma paráfrase deve manter o mesmo grau de certeza.", "Una paráfrasis tiene que mantener el mismo grado de certeza."],
  ["Change the word class.", "Mude a classe da palavra.", "Cambia la categoría de la palabra."],
  ["The decision to continue the scheme was taken by the workers.", "A decisão de continuar o programa foi tomada pelos trabalhadores.", "La decisión de continuar con el programa la tomaron los trabajadores."],
  ["Paraphrasing isn't about finding clever synonyms.", "Parafrasear não é encontrar sinônimos espertos.", "Parafrasear no es encontrar sinónimos ingeniosos."],
 ],
 trans=[
  ["neg", "Xabier's version was a good paraphrase.", ["Xabier's version wasn't a good paraphrase.", "Xabier's version was not a good paraphrase."]],
  ["perg", "Tomás changed the meaning of the sentence.", ["Did Tomás change the meaning of the sentence?"]],
  ["sujeito", "The student swaps words instead of paraphrasing.", ["The students swap words instead of paraphrasing."], "The students"],
  ["corrigir", "The decision to continue the scheme was made from the workers.", ["The decision to continue the scheme was made by the workers.", "The decision to continue the scheme was taken by the workers."]],
  ["corrigir", "A paraphrase must keep the same level of certain.", ["A paraphrase must keep the same level of certainty."]],
  ["corrigir", "In most of the workplaces studied, there was no fall of productivity.", ["In most of the workplaces studied, there was no fall in productivity."]],
  ["corrigir", "The workers chose keeping the scheme going.", ["The workers chose to keep the scheme going."]],
  ["completar", "(…a frase original) …the original ___", ["sentence"]],
  ["completar", "(…a versão do Xabier) …Xabier's ___", ["version"]],
  ["completar", "(…a estrutura da frase) …the structure of the ___", ["sentence"]],
 ],
))

L.append(dict(
 id=1694, tit="Less is more: how to summarise", pt="Resumir no nível C2: identificar os pontos essenciais, eliminar exemplos, repetições, citações e detalhes, agrupar ideias semelhantes, usar nominalização e orações reduzidas para condensar (the introduction of…, having found that…), manter a ordem lógica e o equilíbrio do original, não acrescentar opinião, e respeitar o limite de palavras — resumindo o artigo em 80 palavras", es="Resumir en nivel C2: identificar los puntos esenciales, eliminar ejemplos, repeticiones, citas y detalles, agrupar ideas parecidas, usar la nominalización y oraciones reducidas para condensar (the introduction of…, having found that…), mantener el orden lógico y el equilibrio del original, no añadir opinión y respetar el límite de palabras, resumiendo el artículo en 80 palabras", en="Summarising at C2: identifying the essential points, removing examples, repetition, quotations and details, grouping similar ideas, using nominalisation and reduced clauses to condense (the introduction of…, having found that…), keeping the logical order and balance of the original, adding no opinion, and respecting the word limit — summarising the article in 80 words",
 cenas=[dict(pt="Oitenta palavras", es="Ochenta palabras", en="Eighty words"), dict(pt="O que fica e o que sai", es="Qué se queda y qué se va", en="What stays and what goes")],
 dlg=[
  ["Mr Callan", "Your task: summarise Leire's article in no more than eighty words. Six hundred words down to eighty.", "A tarefa de vocês: resumir o artigo da Leire em no máximo oitenta palavras. De seiscentas palavras para oitenta.", "Vuestra tarea: resumir el artículo de Leire en ochenta palabras como máximo. De seiscientas a ochenta."],
  ["Xabier", "Eighty? I've already written a hundred and fifty, and I'm only on paragraph three.", "Oitenta? Já escrevi cento e cinquenta, e estou só no terceiro parágrafo.", "¿Ochenta? Ya llevo ciento cincuenta y solo voy por el tercer párrafo."],
  ["Mr Callan", "Then you're including too much. What's the first thing you can remove?", "Então você está incluindo coisas demais. Qual é a primeira coisa que você pode tirar?", "Entonces estás metiendo demasiado. ¿Qué es lo primero que puedes quitar?"],
  ["Siobhan", "Examples. The Icelandic trial, the two thousand workers, the specific countries. Keep the finding, lose the details.", "Os exemplos. O teste na Islândia, os dois mil trabalhadores, os países específicos. Mantenha a conclusão, perca os detalhes.", "Los ejemplos. La prueba de Islandia, los dos mil trabajadores, los países concretos. Quédate con el hallazgo y quita los detalles."],
  ["Tomás", "And I can group the benefits. Instead of fewer mistakes, fewer sick days and lower staff turnover, I write \"improvements for employers\".", "E eu posso agrupar os benefícios. Em vez de menos erros, menos faltas por doença e menor rotatividade, escrevo \"melhorias para os empregadores\".", "Y puedo agrupar los beneficios. En vez de menos errores, menos bajas y menos rotación de personal, escribo \"mejoras para las empresas\"."],
  ["Mr Callan", "Good. Nominalisation helps too. \"Trials in which employees worked thirty-two hours\" becomes \"trials of a shorter week\".", "Muito bem. A nominalização também ajuda. \"Testes em que os empregados trabalharam trinta e duas horas\" vira \"testes de uma semana mais curta\".", "Bien. La nominalización también ayuda. \"Pruebas en las que los empleados trabajaron treinta y dos horas\" se convierte en \"pruebas de una semana más corta\"."],
  ["Xabier", "Should I say that I think it's a great idea?", "Devo dizer que acho uma ótima ideia?", "¿Debo decir que me parece una idea genial?"],
  ["Mr Callan", "No. A summary reports the writer's ideas, not yours. And keep the balance: the writer gave equal space to benefits and objections, so should you.", "Não. Um resumo relata as ideias do autor, não as suas. E mantenha o equilíbrio: o autor deu o mesmo espaço a benefícios e objeções, você também deve dar.", "No. Un resumen recoge las ideas del autor, no las tuyas. Y mantén el equilibrio: el autor dio el mismo espacio a los beneficios y a las objeciones, así que tú también."],
 ],
 cena2=[
  ["Siobhan", "Here's mine. Seventy-eight words. \"Trials of a shorter working week suggest that productivity can be maintained while employee wellbeing improves…\"", "Aqui está o meu. Setenta e oito palavras. \"Testes de uma semana de trabalho mais curta sugerem que a produtividade pode ser mantida enquanto o bem-estar dos empregados melhora…\"", "Aquí está el mío. Setenta y ocho palabras. \"Las pruebas de una semana laboral más corta sugieren que la productividad puede mantenerse mientras mejora el bienestar de los empleados…\""],
  ["Mr Callan", "Excellent opening. It combines two paragraphs in one sentence.", "Abertura excelente. Combina dois parágrafos numa frase.", "Un inicio excelente. Combina dos párrafos en una frase."],
  ["Tomás", "Mine is eighty-three. Can I go slightly over?", "O meu tem oitenta e três. Posso passar um pouco?", "El mío tiene ochenta y tres. ¿Me puedo pasar un poco?"],
  ["Mr Callan", "In an exam, no. Every word must earn its place. Find five words you don't need. There always are.", "Numa prova, não. Cada palavra precisa merecer seu lugar. Encontre cinco palavras de que você não precisa. Sempre há.", "En un examen, no. Cada palabra tiene que ganarse su sitio. Busca cinco palabras que no necesites. Siempre las hay."],
 ],
 voc=[
  ["summarise", "resumir", "resumir", "give the main points briefly"],
  ["summary", "resumo", "resumen", "a short statement of the main points"],
  ["word limit", "limite de palavras", "límite de palabras", "the maximum number of words allowed"],
  ["no more than", "no máximo", "como máximo", "not exceeding"],
  ["essential", "essencial", "esencial", "absolutely necessary"],
  ["finding", "conclusão, resultado", "hallazgo, resultado", "something discovered by research"],
  ["group", "agrupar", "agrupar", "put together similar things"],
  ["staff turnover", "rotatividade de pessoal", "rotación de personal", "the rate at which employees leave"],
  ["sick day", "falta por doença", "baja por enfermedad", "a day off work because of illness"],
  ["nominalisation", "nominalização", "nominalización", "using nouns instead of verbs or clauses"],
  ["balance", "equilíbrio", "equilibrio", "equal treatment of different parts"],
  ["equal space", "mesmo espaço", "el mismo espacio", "the same amount of text"],
  ["objection", "objeção", "objeción", "a reason against something"],
  ["earn its place", "merecer seu lugar", "ganarse su sitio", "be useful enough to be included"],
  ["go over", "passar do limite", "pasarse", "exceed a limit"],
  ["condense", "condensar", "condensar", "make shorter"],
 ],
 gram=dict(
  pt="<b>O que tirar</b><br>• exemplos, casos, nomes, números específicos, citações, histórias, repetições, digressões" + HR +
     "<b>Como condensar</b><br>• agrupar: <i>fewer mistakes, fewer sick days, lower turnover → benefits for employers</i><br>• nominalização: <i>trials in which employees worked 32 hours → trials of a shorter week</i><br>• orações reduzidas: <i>After researchers had studied… → Having studied…</i><br>• combinar parágrafos numa frase com conectores: <i>while, although, whereas</i>" + HR +
     "<b>O que manter</b><br>• a ideia principal e os pontos de apoio essenciais<br>• a ordem lógica e o equilíbrio do original (prós e contras na mesma proporção)<br>• o grau de certeza do autor (<i>suggest, may</i>)" + HR +
     "<b>Regras</b><br>• sem opinião própria · com suas palavras · dentro do limite: cada palavra precisa merecer seu lugar",
  es="<b>Qué quitar</b><br>• ejemplos, casos, nombres, cifras concretas, citas, historias, repeticiones, digresiones" + HR +
     "<b>Cómo condensar</b><br>• agrupar: <i>fewer mistakes, fewer sick days, lower turnover → benefits for employers</i><br>• nominalización: <i>trials in which employees worked 32 hours → trials of a shorter week</i><br>• oraciones reducidas: <i>After researchers had studied… → Having studied…</i><br>• combinar párrafos en una frase con conectores: <i>while, although, whereas</i>" + HR +
     "<b>Qué mantener</b><br>• la idea principal y los puntos de apoyo esenciales<br>• el orden lógico y el equilibrio del original (pros y contras en la misma proporción)<br>• el grado de certeza del autor (<i>suggest, may</i>)" + HR +
     "<b>Reglas</b><br>• sin opinión propia · con tus palabras · dentro del límite: cada palabra tiene que ganarse su sitio",
  en="Remove: examples, names, specific numbers, quotations, stories, repetition, digressions" + HR +
     "Condense: group · nominalise · reduced clauses · combine paragraphs with linkers" + HR +
     "Keep: main idea, essential support, logical order, balance, the writer's certainty" + HR +
     "No opinion · your own words · every word must earn its place",
 ),
 leitura=dict(
  tit="The discipline of brevity",
  texto="\"I would have written a shorter letter, but I did not have the time.\" The remark, usually attributed to the French philosopher Blaise Pascal, captures a truth that every writer eventually discovers: brevity is not the easy option. Saying something in fewer words requires more thought, not less, because the writer must decide what really matters and find the most economical way of expressing it.\n\nSummary writing is a formal exercise in this discipline. It appears in school examinations, university courses and advanced language tests, and it is an everyday task in many professions. Lawyers summarise cases, doctors summarise patient histories, civil servants summarise reports for ministers who have no time to read them, and journalists summarise events for readers who will give them a few seconds of attention.\n\nGood summaries share several characteristics. They identify the central argument and the most important supporting points, while leaving out examples, illustrations and repetition. They preserve the original's balance: if a writer devoted half of an article to arguments against a proposal, a summary that mentions only the arguments in favour is misleading, however accurate each individual sentence may be. They also preserve the writer's level of certainty, avoiding the temptation to turn \"suggests\" into \"proves\".\n\nTechniques for compression are largely grammatical. Nominalisation, turning verbs and clauses into noun phrases, allows complex ideas to be packed into fewer words: \"the government decided to raise taxes, which angered many voters\" becomes \"the government's unpopular tax rise\". Participle clauses, relative clauses and carefully chosen linking words allow several sentences to be combined. General terms can replace lists: \"cars, buses and lorries\" becomes \"road vehicles\".\n\nThere are risks, however. Excessive compression can produce dense, abstract prose that is difficult to read, and too much generalisation can remove the very details that gave an argument its force. A summary for a busy minister needs to be short; it also needs to be clear.\n\nUltimately, summarising is a test of understanding. It is impossible to summarise well a text that one has not fully grasped, which is why teachers and examiners value it so highly, and why the effort of writing a shorter letter is almost always worth making.",
  perguntas=[
   ["What does Pascal's remark suggest?", "Writing briefly takes more effort.", ["Writing briefly takes more effort.", "Short letters are rude.", "Long letters are better."]],
   ["Which professionals are mentioned as summarising?", "lawyers, doctors, civil servants and journalists", ["lawyers, doctors, civil servants and journalists", "only teachers", "only students"]],
   ["Why can a summary of accurate sentences still be misleading?", "It may not preserve the original's balance.", ["It may not preserve the original's balance.", "It may be too short.", "It may use the passive voice."]],
   ["What is nominalisation?", "turning verbs and clauses into noun phrases", ["turning verbs and clauses into noun phrases", "naming the writer", "using more adjectives"]],
   ["What risk of excessive compression does the text mention?", "dense, abstract prose that is hard to read", ["dense, abstract prose that is hard to read", "too many examples", "a text that is too long"]],
  ],
  glossario=[["brevity", "brevidade", "brevedad", "the quality of being short"], ["economical", "econômico", "económico", "using no more than necessary"], ["civil servant", "funcionário público", "funcionario", "a person who works for the government"], ["misleading", "enganoso", "engañoso", "giving a wrong idea"], ["dense", "denso", "denso", "difficult to understand because full of information"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um resumo do texto \"The discipline of brevity\" em no máximo 80 palavras. Depois, em cerca de 70 palavras, explique o que você tirou, o que agrupou e que técnica de condensação usou. Total: cerca de 150 palavras.",
   es="Escribe un resumen del texto \"The discipline of brevity\" en 80 palabras como máximo. Después, en unas 70 palabras, explica qué quitaste, qué agrupaste y qué técnica de condensación usaste. En total, unas 150 palabras.",
   en="Write a summary of the text \"The discipline of brevity\" in no more than 80 words. Then, in about 70 words, explain what you removed, what you grouped and which condensing technique you used. About 150 words in total."),
  min=150, usar=["The writer argues that", "summary", "balance", "level of certainty", "removed", "grouped", "nominalisation", "word limit"],
  modelo="Summary (78 words)\n\nThe writer argues that brevity demands more effort than length, since it requires deciding what matters most. Summarising is a common professional task. An effective summary keeps the central argument and key supporting points, omits illustrations, and preserves both the balance and the level of certainty of the original. Grammatical techniques such as nominalisation and sentence combination help to condense, although over-compression may reduce clarity. Above all, summarising demonstrates genuine understanding.\n\nCommentary\n\nI removed the quotation from Pascal, the list of professions and the examples of compression. I grouped lawyers, doctors, civil servants and journalists into \"a common professional task\". I also used nominalisation in phrases such as \"over-compression\" and \"sentence combination\". Finally, I kept the order of the original and stayed within the word limit, with two words to spare, and I did not add any opinion of my own, however tempting that was. Every word had to earn its place.",
  dicas=dict(pt="Summary: The writer argues that… · An effective summary keeps… omits… and preserves… · … help to condense, although… · Above all, … · Commentary: I removed… · I grouped… into… · I used nominalisation in… · I kept the order… and stayed within the word limit", es="Summary: The writer argues that… · An effective summary keeps… omits… and preserves… · … help to condense, although… · Above all, … · Commentary: I removed… · I grouped… into… · I used nominalisation in… · I kept the order… and stayed within the word limit", en="Summary: The writer argues that… · An effective summary keeps… omits… and preserves… · … help to condense, although… · Above all, … · Commentary: I removed… · I grouped… into… · I used nominalisation in… · I kept the order… and stayed within the word limit"),
 ),
 ex=[
  ["Summarise the article in no more ___ eighty words.", "than", ["than", "then", "that"]],
  ["Xabier is including too ___.", "much", ["much", "many", "more's"]],
  ["The first thing to remove is the ___.", "examples", ["examples", "exams", "exits"]],
  ["Keep the ___, lose the details.", "finding", ["finding", "founding", "funding"]],
  ["Tomás can ___ the benefits.", "group", ["group", "grope", "grip"]],
  ["Fewer mistakes, fewer sick days and lower staff ___.", "turnover", ["turnover", "turnout", "takeover"]],
  ["Using nouns to condense is called ___.", "nominalisation", ["nominalisation", "nomination", "normalisation"]],
  ["A summary reports the writer's ideas, not ___.", "yours", ["yours", "your's", "you"]],
  ["Keep the ___ between benefits and objections.", "balance", ["balance", "ballot", "balcony"]],
  ["Siobhan's opening ___ two paragraphs in one sentence.", "combines", ["combines", "compares", "complains"]],
  ["Can Tomás go slightly ___?", "over", ["over", "up", "out"]],
  ["Every word must ___ its place.", "earn", ["earn", "learn", "yearn"]],
 ],
 ex2=[
  ["Pascal would have written a ___ letter.", "shorter", ["shorter", "shortest", "short's"]],
  ["The quality of being short is ___.", "brevity", ["brevity", "bravery", "gravity"]],
  ["Saying things in few words is ___.", "economical", ["economical", "economic", "ecological"]],
  ["___ servants summarise reports for ministers.", "Civil", ["Civil", "Civic", "Civilian"]],
  ["A summary that ignores balance is ___.", "misleading", ["misleading", "misled", "mislaying"]],
  ["Avoid turning \"suggests\" into \"___\".", "proves", ["proves", "provides", "prevents"]],
  ["Excessive compression can produce ___ prose.", "dense", ["dense", "dance", "tense"]],
  ["\"Cars, buses and lorries\" becomes \"road ___\".", "vehicles", ["vehicles", "vessels", "vehicular"]],
 ],
 falar=[
  ["Summarise the article in no more than eighty words.", "Resumam o artigo em no máximo oitenta palavras.", "Resumid el artículo en ochenta palabras como máximo."],
  ["I've already written a hundred and fifty.", "Já escrevi cento e cinquenta.", "Ya llevo ciento cincuenta."],
  ["What's the first thing you can remove?", "Qual é a primeira coisa que você pode tirar?", "¿Qué es lo primero que puedes quitar?"],
  ["Keep the finding, lose the details.", "Mantenha a conclusão, perca os detalhes.", "Quédate con el hallazgo y quita los detalles."],
  ["I can group the benefits.", "Eu posso agrupar os benefícios.", "Puedo agrupar los beneficios."],
  ["Nominalisation helps too.", "A nominalização também ajuda.", "La nominalización también ayuda."],
  ["A summary reports the writer's ideas, not yours.", "Um resumo relata as ideias do autor, não as suas.", "Un resumen recoge las ideas del autor, no las tuyas."],
  ["Keep the balance.", "Mantenha o equilíbrio.", "Mantén el equilibrio."],
  ["Can I go slightly over?", "Posso passar um pouco?", "¿Me puedo pasar un poco?"],
  ["Every word must earn its place.", "Cada palavra precisa merecer seu lugar.", "Cada palabra tiene que ganarse su sitio."],
 ],
 trans=[
  ["neg", "A summary should include your own opinion.", ["A summary shouldn't include your own opinion.", "A summary should not include your own opinion."]],
  ["perg", "Siobhan's summary has seventy-eight words.", ["Does Siobhan's summary have seventy-eight words?", "Has Siobhan's summary got seventy-eight words?"]],
  ["sujeito", "The student includes too much detail.", ["The students include too much detail."], "The students"],
  ["corrigir", "Summarise the article in no more that eighty words.", ["Summarise the article in no more than eighty words."]],
  ["corrigir", "A summary reports the writer's ideas, not your.", ["A summary reports the writer's ideas, not yours."]],
  ["corrigir", "Every word must win its place in a summary.", ["Every word must earn its place in a summary."]],
  ["corrigir", "The writer gave equal space for benefits and objections.", ["The writer gave equal space to benefits and objections."]],
  ["completar", "(…o limite de palavras) …the word ___", ["limit"]],
  ["completar", "(…o resumo da Siobhan) …Siobhan's ___", ["summary"]],
  ["completar", "(…os benefícios para os empregadores) …the benefits for ___", ["employers"]],
 ],
))

L.append(dict(
 id=1695, tit="The writer contends that: the language of summary", pt="A linguagem do resumo: introduzir o texto e o autor (In her article, X argues that… · The text examines…), verbos de relato com nuance (argue, contend, maintain, suggest, acknowledge, question, dismiss, highlight, emphasise, conclude), conectores para relatar a estrutura (The writer goes on to…, She then turns to…, Finally, she concludes that…), manter a distância (according to the writer, in the writer's view) e o tempo presente — escrevendo o resumo final", es="El lenguaje del resumen: presentar el texto y al autor (In her article, X argues that… · The text examines…), verbos de estilo indirecto con matices (argue, contend, maintain, suggest, acknowledge, question, dismiss, highlight, emphasise, conclude), conectores para relatar la estructura (The writer goes on to…, She then turns to…, Finally, she concludes that…), mantener la distancia (according to the writer, in the writer's view) y el presente, escribiendo el resumen final", en="The language of summary: introducing the text and writer (In her article, X argues that… · The text examines…), nuanced reporting verbs (argue, contend, maintain, suggest, acknowledge, question, dismiss, highlight, emphasise, conclude), linking the structure (The writer goes on to…, She then turns to…, Finally, she concludes that…), keeping distance (according to the writer, in the writer's view) and using the present tense — writing the final summary",
 cenas=[dict(pt="Os verbos certos", es="Los verbos adecuados", en="The right verbs"), dict(pt="O resumo final", es="El resumen final", en="The final summary")],
 dlg=[
  ["Tomás", "My summary keeps saying \"the writer says\". The writer says this, the writer says that. It sounds so repetitive.", "Meu resumo fica repetindo \"the writer says\". O autor diz isso, o autor diz aquilo. Soa tão repetitivo.", "Mi resumen repite todo el rato \"the writer says\". El autor dice esto, el autor dice aquello. Suena muy repetitivo."],
  ["Mr Callan", "And imprecise. \"Says\" tells us nothing about what the writer is doing. Is she arguing? Admitting? Questioning?", "E impreciso. \"Says\" não diz nada sobre o que o autor está fazendo. Ela está argumentando? Admitindo? Questionando?", "E impreciso. \"Says\" no dice nada de lo que hace el autor. ¿Está argumentando? ¿Reconociendo? ¿Cuestionando?"],
  ["Siobhan", "In paragraph four, she acknowledges the criticism. In paragraph five, she questions how productivity was measured.", "No quarto parágrafo, ela reconhece as críticas. No quinto, ela questiona como a produtividade foi medida.", "En el cuarto párrafo reconoce las críticas. En el quinto cuestiona cómo se midió la productividad."],
  ["Mr Callan", "Exactly. And in the conclusion?", "Exatamente. E na conclusão?", "Exacto. ¿Y en la conclusión?"],
  ["Tomás", "She concludes that the evidence is promising but limited. Or she maintains that it isn't a universal solution.", "Ela conclui que a evidência é promissora, mas limitada. Ou ela sustenta que não é uma solução universal.", "Concluye que la evidencia es prometedora pero limitada. O sostiene que no es una solución universal."],
  ["Mr Callan", "Good. And to show the structure, use phrases like \"The writer goes on to…\", \"She then turns to…\".", "Muito bem. E para mostrar a estrutura, use frases como \"The writer goes on to…\", \"She then turns to…\".", "Bien. Y para mostrar la estructura, usa frases como \"The writer goes on to…\", \"She then turns to…\"."],
  ["Xabier", "Should it be in the past? \"The writer argued\"?", "Deveria ser no passado? \"The writer argued\"?", "¿Tiene que ir en pasado? ¿\"The writer argued\"?"],
  ["Mr Callan", "Usually the present. The text still exists, so the writer still argues. It's a convention in English.", "Geralmente no presente. O texto ainda existe, então o autor ainda argumenta. É uma convenção em inglês.", "Normalmente en presente. El texto sigue existiendo, así que el autor sigue argumentando. Es una convención del inglés."],
 ],
 cena2=[
  ["Tomás", "Final version: \"In her article, the writer examines the four-day working week. She argues that trials have produced encouraging results…\"", "Versão final: \"Em seu artigo, a autora examina a semana de trabalho de quatro dias. Ela argumenta que os testes produziram resultados encorajadores…\"", "Versión final: \"En su artículo, la autora analiza la semana laboral de cuatro días. Sostiene que las pruebas han dado resultados alentadores…\""],
  ["Mr Callan", "Very good. Clear, precise, and nobody could tell whether you personally agree.", "Muito bom. Claro, preciso, e ninguém conseguiria saber se você pessoalmente concorda.", "Muy bien. Claro, preciso, y nadie podría saber si tú personalmente estás de acuerdo."],
  ["Tomás", "Do I agree? I'm not telling. A good summary keeps its secrets.", "Se eu concordo? Não vou contar. Um bom resumo guarda seus segredos.", "¿Que si estoy de acuerdo? No lo pienso decir. Un buen resumen guarda sus secretos."],
  ["Leire", "Tomás, if it helps, my boss works four days a week. And he's the least productive person in the building.", "Tomás, se ajudar, meu chefe trabalha quatro dias por semana. E é a pessoa menos produtiva do prédio.", "Tomás, por si sirve de algo, mi jefe trabaja cuatro días a la semana. Y es la persona menos productiva del edificio."],
 ],
 voc=[
  ["repetitive", "repetitivo", "repetitivo", "repeating the same thing too often"],
  ["imprecise", "impreciso", "impreciso", "not exact"],
  ["argue", "argumentar, sustentar", "argumentar, sostener", "give reasons to support an idea"],
  ["contend", "sustentar, afirmar", "sostener, afirmar", "state firmly that something is true"],
  ["maintain", "sustentar, manter", "sostener, mantener", "continue to say something is true"],
  ["acknowledge", "reconhecer", "reconocer", "accept that something is true"],
  ["question", "questionar", "cuestionar", "express doubt about"],
  ["highlight", "destacar", "destacar", "draw attention to"],
  ["emphasise", "enfatizar", "subrayar, recalcar", "give special importance to"],
  ["conclude", "concluir", "concluir", "reach a final judgement"],
  ["go on to", "passar a, em seguida", "pasar a", "do something next"],
  ["turn to", "passar a tratar de", "pasar a tratar", "start dealing with a new subject"],
  ["examine", "examinar, analisar", "analizar", "look at carefully"],
  ["encouraging", "encorajador", "alentador", "giving hope"],
  ["convention", "convenção", "convención", "an accepted way of doing something"],
  ["dismiss", "descartar, rejeitar", "descartar, rechazar", "decide something is not worth considering"],
 ],
 gram=dict(
  pt="<b>Apresentar o texto</b><br>• <i>In her article \"…\", X argues that… · The text examines / explores / discusses… · The writer's central claim is that…</i>" + HR +
     "<b>Verbos de relato com nuance</b><br>• posição: <i>argue · contend · maintain · claim · insist</i><br>• concessão: <i>acknowledge · concede · admit</i><br>• dúvida/rejeição: <i>question · challenge · dismiss · reject</i><br>• foco: <i>highlight · emphasise · stress · point out</i><br>• final: <i>conclude · suggest · propose · recommend</i>" + HR +
     "<b>Mostrar a estrutura</b><br>• <i>The writer begins by… · She goes on to… · She then turns to… · Finally, she concludes that…</i>" + HR +
     "<b>Convenções</b><br>• presente simples: <i>the writer argues</i> (o texto continua existindo)<br>• distância: <i>according to the writer · in the writer's view</i><br>• nada de opinião pessoal",
  es="<b>Presentar el texto</b><br>• <i>In her article \"…\", X argues that… · The text examines / explores / discusses… · The writer's central claim is that…</i>" + HR +
     "<b>Verbos de estilo indirecto con matices</b><br>• postura: <i>argue · contend · maintain · claim · insist</i><br>• concesión: <i>acknowledge · concede · admit</i><br>• duda/rechazo: <i>question · challenge · dismiss · reject</i><br>• foco: <i>highlight · emphasise · stress · point out</i><br>• final: <i>conclude · suggest · propose · recommend</i>" + HR +
     "<b>Mostrar la estructura</b><br>• <i>The writer begins by… · She goes on to… · She then turns to… · Finally, she concludes that…</i>" + HR +
     "<b>Convenciones</b><br>• presente simple: <i>the writer argues</i> (el texto sigue existiendo)<br>• distancia: <i>according to the writer · in the writer's view</i><br>• nada de opinión personal",
  en="<i>In her article, X argues that… · The text examines…</i>" + HR +
     "<i>argue · contend · maintain · acknowledge · concede · question · dismiss · highlight · emphasise · conclude</i>" + HR +
     "<i>The writer begins by… · goes on to… · then turns to… · Finally, concludes that…</i>" + HR +
     "Present simple · <i>according to the writer</i> · no personal opinion",
 ),
 leitura=dict(
  tit="Choosing the right reporting verb",
  texto="When writers report what others have said, the verb they choose can be as important as the information itself. English offers an unusually rich set of reporting verbs, and each carries its own shade of meaning. Using them accurately is one of the clearest markers of advanced academic and professional writing.\n\nSome verbs simply introduce a position. \"Argue\", \"contend\" and \"maintain\" all suggest that the writer is presenting a view supported by reasons. \"Maintain\" adds a sense of persistence, often in the face of disagreement, while \"contend\" is slightly more formal and suggests that the point is open to debate. \"Claim\" is similar, but frequently implies that the reporter has doubts about the statement.\n\nOther verbs signal concession. A writer who \"acknowledges\" or \"concedes\" a point accepts that it has some validity, usually before arguing that it does not change the overall conclusion. These verbs are particularly useful in summaries, because they capture the balance of an argument in a single word.\n\nA third group expresses doubt or opposition. To \"question\" an idea is to raise doubts about it; to \"challenge\" it is to argue more actively against it; to \"dismiss\" it is to treat it as unworthy of serious consideration. The difference between \"The writer questions the evidence\" and \"The writer dismisses the evidence\" is considerable, and choosing the wrong verb can misrepresent the original text.\n\nA fourth group concerns emphasis. Verbs such as \"highlight\", \"emphasise\", \"stress\" and \"underline\" indicate that a point is particularly important to the writer. Finally, verbs such as \"conclude\", \"propose\" and \"recommend\" typically report the outcome of an argument.\n\nTwo grammatical points deserve attention. First, many reporting verbs follow different patterns: one \"argues that\", \"questions whether\", \"emphasises the importance of\" and \"recommends that something be done\". Second, in summaries and academic discussions, English normally uses the present simple to report written texts, even old ones: \"Plato argues\", \"Darwin suggests\". This convention reflects the idea that a text continues to speak to its readers.\n\nFor learners, the goal is not to memorise long lists, but to read attentively and notice how skilled writers use these verbs in context. Over time, choosing the right one becomes a matter of instinct.",
  perguntas=[
   ["What does \"claim\" frequently imply?", "The reporter has doubts.", ["The reporter has doubts.", "The statement is proven.", "The writer is angry."]],
   ["Why are \"acknowledge\" and \"concede\" useful in summaries?", "They capture the balance of an argument in one word.", ["They capture the balance of an argument in one word.", "They are short.", "They are always positive."]],
   ["What is the difference between \"question\" and \"dismiss\"?", "Dismiss treats the idea as unworthy of consideration.", ["Dismiss treats the idea as unworthy of consideration.", "They mean exactly the same.", "Question is more negative."]],
   ["Which pattern does \"recommend\" follow?", "recommend that something be done", ["recommend that something be done", "recommend whether", "recommend to doing"]],
   ["Why is the present simple used to report written texts?", "A text continues to speak to its readers.", ["A text continues to speak to its readers.", "The past tense is too difficult.", "All writers are alive."]],
  ],
  glossario=[["shade of meaning", "nuance de sentido", "matiz", "a small difference in meaning"], ["persistence", "persistência", "persistencia", "continuing firmly"], ["validity", "validade", "validez", "the quality of being reasonable"], ["misrepresent", "deturpar", "tergiversar", "describe falsely"], ["instinct", "instinto", "instinto", "a natural ability that doesn't need thought"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um resumo (cerca de 150 palavras) do texto \"Four days, five days' work?\" (lição 1691) usando a linguagem desta lição: apresente o texto, use pelo menos seis verbos de relato diferentes e precisos, mostre a estrutura e mantenha a neutralidade.",
   es="Escribe un resumen (unas 150 palabras) del texto \"Four days, five days' work?\" (lección 1691) usando el lenguaje de esta lección: presenta el texto, usa al menos seis verbos de estilo indirecto distintos y precisos, muestra la estructura y mantén la neutralidad.",
   en="Write a summary (about 150 words) of the text \"Four days, five days' work?\" (lesson 1691) using the language of this lesson: introduce the text, use at least six different, precise reporting verbs, show the structure and stay neutral."),
  min=150, usar=["The text examines", "The writer begins by", "argues", "goes on to", "acknowledges", "questions", "then turns to", "concludes that"],
  modelo="The text examines the four-day working week, an idea that, as the writer argues, has recently moved from the margins into mainstream debate.\n\nThe writer begins by outlining the results of trials in several countries, highlighting evidence that productivity can be maintained while stress is reduced. Supporters, she reports, argue that the benefits extend to employers, the economy and the environment.\n\nThe writer goes on to present the main objections. She acknowledges that many trials were voluntary and therefore possibly unrepresentative, and points out that the model is harder to apply in sectors such as healthcare and transport, where it may increase costs. She also questions how productivity was measured, noting that participants may have worked harder simply because they were being observed.\n\nShe then turns to an overall assessment and concludes that the evidence is encouraging but depends on the type of work. In her view, the four-day week is not a universal solution, though it deserves consideration by organisations prepared to rethink how work is organised.",
  dicas=dict(pt="The text examines… · The writer begins by outlining… highlighting… · Supporters, she reports, argue that… · The writer goes on to… · She acknowledges that… and points out that… · She also questions how… · She then turns to… and concludes that… · In her view, …", es="The text examines… · The writer begins by outlining… highlighting… · Supporters, she reports, argue that… · The writer goes on to… · She acknowledges that… and points out that… · She also questions how… · She then turns to… and concludes that… · In her view, …", en="The text examines… · The writer begins by outlining… highlighting… · Supporters, she reports, argue that… · The writer goes on to… · She acknowledges that… and points out that… · She also questions how… · She then turns to… and concludes that… · In her view, …"),
 ),
 ex=[
  ["Tomás's summary sounds ___.", "repetitive", ["repetitive", "repetition", "repeated's"]],
  ["\"Says\" is ___.", "imprecise", ["imprecise", "precise", "impressive"]],
  ["In paragraph four, she ___ the criticism.", "acknowledges", ["acknowledges", "acknowledge's", "knowledges"]],
  ["In paragraph five, she ___ how productivity was measured.", "questions", ["questions", "quests", "questioned's"]],
  ["She ___ that the evidence is promising but limited.", "concludes", ["concludes", "conclusion", "includes"]],
  ["She ___ that it isn't a universal solution.", "maintains", ["maintains", "mountains", "maintenance"]],
  ["\"The writer goes ___ to…\"", "on", ["on", "in", "up"]],
  ["\"She then ___ to…\"", "turns", ["turns", "returns", "turned's"]],
  ["Use the ___ tense in a summary.", "present", ["present", "presence", "past"]],
  ["The text still ___, so the writer still argues.", "exists", ["exists", "exits", "existed's"]],
  ["It's a ___ in English.", "convention", ["convention", "conversation", "invention"]],
  ["Nobody could tell whether Tomás personally ___.", "agrees", ["agrees", "agree", "agreed's"]],
 ],
 ex2=[
  ["Each reporting verb has its own ___ of meaning.", "shade", ["shade", "shape", "shadow"]],
  ["\"Maintain\" adds a sense of ___.", "persistence", ["persistence", "persuasion", "presence"]],
  ["Conceding a point accepts its ___.", "validity", ["validity", "valley", "velocity"]],
  ["The wrong verb can ___ the original text.", "misrepresent", ["misrepresent", "represent", "misprint"]],
  ["To ___ an idea is to treat it as unworthy.", "dismiss", ["dismiss", "dismay", "dismount"]],
  ["One \"recommends that something ___ done\".", "be", ["be", "is", "being"]],
  ["Over time, choosing the right verb becomes ___.", "instinct", ["instinct", "extinct", "distinct"]],
  ["\"Highlight\", \"emphasise\" and \"stress\" show ___.", "emphasis", ["emphasis", "empathy", "emphatic"]],
 ],
 falar=[
  ["My summary keeps saying the writer says.", "Meu resumo fica repetindo the writer says.", "Mi resumen repite todo el rato the writer says."],
  ["It sounds so repetitive.", "Soa tão repetitivo.", "Suena muy repetitivo."],
  ["Is she arguing? Admitting? Questioning?", "Ela está argumentando? Admitindo? Questionando?", "¿Está argumentando? ¿Reconociendo? ¿Cuestionando?"],
  ["In paragraph four, she acknowledges the criticism.", "No quarto parágrafo, ela reconhece as críticas.", "En el cuarto párrafo reconoce las críticas."],
  ["She concludes that the evidence is promising but limited.", "Ela conclui que a evidência é promissora, mas limitada.", "Concluye que la evidencia es prometedora pero limitada."],
  ["The writer goes on to present the objections.", "O autor passa a apresentar as objeções.", "El autor pasa a presentar las objeciones."],
  ["Usually the present. The text still exists.", "Geralmente no presente. O texto ainda existe.", "Normalmente en presente. El texto sigue existiendo."],
  ["Clear, precise, and nobody could tell whether you agree.", "Claro, preciso, e ninguém conseguiria saber se você concorda.", "Claro, preciso, y nadie podría saber si estás de acuerdo."],
  ["A good summary keeps its secrets.", "Um bom resumo guarda seus segredos.", "Un buen resumen guarda sus secretos."],
  ["My boss works four days a week.", "Meu chefe trabalha quatro dias por semana.", "Mi jefe trabaja cuatro días a la semana."],
 ],
 trans=[
  ["neg", "The writer dismisses the criticism.", ["The writer doesn't dismiss the criticism.", "The writer does not dismiss the criticism."]],
  ["perg", "The writer questions how productivity was measured.", ["Does the writer question how productivity was measured?"]],
  ["sujeito", "The writer acknowledges the criticism.", ["The writers acknowledge the criticism."], "The writers"],
  ["corrigir", "The writer goes on to presenting the objections.", ["The writer goes on to present the objections."]],
  ["corrigir", "The writer recommends that the idea is considered carefully.", ["The writer recommends that the idea be considered carefully."]],
  ["corrigir", "The writer questions that productivity was measured correctly.", ["The writer questions whether productivity was measured correctly."]],
  ["corrigir", "The writer emphasises on the importance of balance.", ["The writer emphasises the importance of balance."]],
  ["completar", "(…a versão final do Tomás) …Tomás's final ___", ["version"]],
  ["completar", "(…o chefe da Leire) …Leire's ___", ["boss"]],
  ["completar", "(…uma solução universal) …a universal ___", ["solution"]],
 ],
))

ES = {
 "…o artigo da Leire": "…el artículo de Leire",
 "…os testes na Islândia": "…las pruebas de Islandia",
 "…a conclusão do autor": "…la conclusión del autor",
 "…a atitude do autor do segundo artigo": "…la actitud del autor del segundo artículo",
 "…os verbos de relato": "…los verbos de estilo indirecto",
 "…um resumo neutro": "…un resumen neutral",
 "…a frase original": "…la frase original",
 "…a versão do Xabier": "…la versión de Xabier",
 "…a estrutura da frase": "…la estructura de la frase",
 "…o limite de palavras": "…el límite de palabras",
 "…o resumo da Siobhan": "…el resumen de Siobhan",
 "…os benefícios para os empregadores": "…los beneficios para las empresas",
 "…a versão final do Tomás": "…la versión final de Tomás",
 "…o chefe da Leire": "…el jefe de Leire",
 "…uma solução universal": "…una solución universal",
}

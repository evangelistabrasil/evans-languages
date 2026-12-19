# Evans Languages — inglês v2 · C2 · Unidade 201 "Ler artigos científicos" · lições 2001–2005
L = []
HR = '<hr class="gram-sep">'

L.append(dict(
 id=2001, tit="Inside a research paper: the anatomy of an article", pt="A estrutura de um artigo científico: vocabulário (a research paper, a journal, an abstract, an introduction, a literature review, methods, results, a discussion, a conclusion, references, a research question, a hypothesis, findings, a co-author, peer-reviewed) e como orientar-se num artigo (The paper sets out to… · The research question is whether… · In the methods section, they describe… · The main finding is that… · The discussion places this in the context of…) — o Raj apresenta o artigo que escreveu com o professor de Galway", es="La estructura de un artículo científico: vocabulario (a research paper, a journal, an abstract, an introduction, a literature review, methods, results, a discussion, a conclusion, references, a research question, a hypothesis, findings, a co-author, peer-reviewed) y cómo orientarse en un artículo (The paper sets out to… · The research question is whether… · In the methods section, they describe… · The main finding is that… · The discussion places this in the context of…): Raj presenta el artículo que escribió con el profesor de Galway", en="The structure of a research paper: vocabulary (a research paper, a journal, an abstract, an introduction, a literature review, methods, results, a discussion, a conclusion, references, a research question, a hypothesis, findings, a co-author, peer-reviewed) and how to find your way around an article (The paper sets out to… · The research question is whether… · In the methods section, they describe… · The main finding is that… · The discussion places this in the context of…) — Raj presents the paper he wrote with the professor in Galway",
 cenas=[dict(pt="O artigo do Raj", es="El artículo de Raj", en="Raj's paper"), dict(pt="Um mapa", es="Un mapa", en="A map")],
 dlg=[
  ["Raj", "Welcome to academic English. Here it is: our paper, published last month in a peer-reviewed journal. \"Community participation and public acceptance of rural renewable energy projects: evidence from Ireland and Spain.\"", "Bem-vindos ao inglês acadêmico. Aqui está: nosso artigo, publicado mês passado numa revista revisada por pares. \"Participação comunitária e aceitação pública de projetos rurais de energia renovável: evidências da Irlanda e da Espanha.\"", "Bienvenidos al inglés académico. Aquí está: nuestro artículo, publicado el mes pasado en una revista con revisión por pares. \"Participación comunitaria y aceptación pública de proyectos rurales de energías renovables: datos de Irlanda y España\"."],
  ["Mrs Goñi", "Congratulations. I understood about half of the title, which is more than I expected.", "Parabéns. Entendi mais ou menos metade do título, o que é mais do que eu esperava.", "Enhorabuena. He entendido más o menos la mitad del título, que es más de lo que esperaba."],
  ["Raj", "Most scientific papers follow the same structure, often called IMRaD: introduction, methods, results and discussion. Once you know the map, a paper becomes much less frightening.", "A maioria dos artigos científicos segue a mesma estrutura, muitas vezes chamada de IMRaD: introdução, métodos, resultados e discussão. Depois que você conhece o mapa, um artigo fica muito menos assustador.", "La mayoría de los artículos científicos siguen la misma estructura, que suele llamarse IMRyD: introducción, métodos, resultados y discusión. Cuando conoces el mapa, un artículo da mucho menos miedo."],
  ["Lucía", "So what does the introduction do?", "Então o que a introdução faz?", "¿Y qué hace la introducción?"],
  ["Raj", "It explains why the topic matters and what previous studies have found, the literature review, and then identifies a gap. Our research question is whether involving residents early in a project increases local support for it.", "Explica por que o tema importa e o que estudos anteriores encontraram, a revisão da literatura, e depois identifica uma lacuna. Nossa pergunta de pesquisa é se envolver os moradores cedo num projeto aumenta o apoio local a ele.", "Explica por qué importa el tema y qué han encontrado los estudios anteriores, la revisión bibliográfica, y luego identifica una laguna. Nuestra pregunta de investigación es si implicar pronto a los vecinos en un proyecto aumenta el apoyo local."],
  ["Pau", "And in the methods section, you describe exactly how you studied it, so that someone else could repeat it?", "E na seção de métodos, vocês descrevem exatamente como estudaram, para que outra pessoa possa repetir?", "¿Y en la sección de métodos describís exactamente cómo lo estudiasteis, para que otra persona pueda repetirlo?"],
  ["Raj", "Exactly. We surveyed 1,180 residents in twenty-four villages with wind or solar projects, and interviewed forty people. Then the results section reports what we found, without interpretation. The main finding is that support was about twenty percentage points higher where residents were consulted before planning began.", "Exatamente. Fizemos uma pesquisa com 1.180 moradores em vinte e quatro aldeias com projetos eólicos ou solares, e entrevistamos quarenta pessoas. Depois a seção de resultados relata o que encontramos, sem interpretação. A principal descoberta é que o apoio foi uns vinte pontos percentuais maior onde os moradores foram consultados antes do início do planejamento.", "Exacto. Encuestamos a 1.180 vecinos de veinticuatro pueblos con proyectos eólicos o solares y entrevistamos a cuarenta personas. Luego la sección de resultados recoge lo que encontramos, sin interpretarlo. El hallazgo principal es que el apoyo era unos veinte puntos porcentuales mayor donde se consultó a los vecinos antes de empezar la planificación."],
  ["Amaia", "And the discussion places this in the context of other research, and admits what the study can't tell us?", "E a discussão situa isso no contexto de outras pesquisas, e admite o que o estudo não pode nos dizer?", "¿Y la discusión lo sitúa en el contexto de otras investigaciones y reconoce lo que el estudio no puede decirnos?"],
 ],
 cena2=[
  ["Raj", "Exactly. And at the end, the references: every source we cited. Fifty-three of them.", "Exatamente. E no final, as referências: todas as fontes que citamos. Cinquenta e três.", "Exacto. Y al final, las referencias: todas las fuentes que hemos citado. Cincuenta y tres."],
  ["Gorka", "Did the village of Irurtzun make it into the paper?", "A aldeia de Irurtzun entrou no artigo?", "¿Sale Irurtzun en el artículo?"],
  ["Raj", "Anonymously. Village S14. The solar panels on the school roof from the participatory budget.", "Anonimamente. Aldeia S14. Os painéis solares no telhado da escola, do orçamento participativo.", "De forma anónima. Pueblo S14. Las placas solares del tejado del colegio, de los presupuestos participativos."],
  ["Mrs Goñi", "S14. After eighty-seven years, I've finally been published, under a code name.", "S14. Depois de oitenta e sete anos, finalmente fui publicada, com um codinome.", "S14. Después de ochenta y siete años, por fin me han publicado, con nombre en clave."],
 ],
 voc=[
  ["peer-reviewed", "revisado por pares", "con revisión por pares", "checked by other experts before publication"],
  ["journal", "revista científica", "revista científica", "a publication of academic articles"],
  ["renewable energy", "energia renovável", "energías renovables", "energy from sources such as wind and sun"],
  ["structure", "estrutura", "estructura", "the way something is organised"],
  ["literature review", "revisão da literatura", "revisión bibliográfica", "a summary of previous research"],
  ["gap", "lacuna", "laguna", "something missing in knowledge"],
  ["research question", "pergunta de pesquisa", "pregunta de investigación", "the question a study tries to answer"],
  ["methods", "métodos", "métodos", "how a study was carried out"],
  ["survey", "fazer uma pesquisa (com)", "encuestar", "ask many people questions"],
  ["results", "resultados", "resultados", "what a study found"],
  ["interpretation", "interpretação", "interpretación", "an explanation of meaning"],
  ["finding", "descoberta, resultado", "hallazgo", "something discovered by research"],
  ["percentage point", "ponto percentual", "punto porcentual", "a unit of difference between percentages"],
  ["discussion", "discussão", "discusión", "the section interpreting the results"],
  ["references", "referências", "referencias", "the list of sources cited"],
  ["anonymously", "anonimamente", "de forma anónima", "without a name"],
 ],
 gram=dict(
  pt="<b>Orientar-se num artigo científico</b><br>• <i>The paper sets out to examine whether…</i><br>• <i>The research question is whether involving residents early increases support.</i><br>• <i>In the methods section, they describe how they surveyed 1,180 residents.</i><br>• <i>The main finding is that support was about twenty percentage points higher.</i><br>• <i>The discussion places this in the context of other research.</i>" + HR +
     "<b>Estrutura IMRaD</b><br>• <i>abstract</i> (resumo) · <i>introduction</i> (contexto, revisão da literatura, lacuna, pergunta) · <i>methods</i> · <i>results</i> · <i>discussion</i> (interpretação, limitações) · <i>conclusion</i> · <i>references</i>" + HR +
     "<b>Tempos verbais típicos</b><br>• passado nos métodos e resultados: <i>We surveyed… · Support was higher…</i><br>• presente para conhecimento geral e para o próprio artigo: <i>This paper examines… · Previous studies suggest…</i>" + HR +
     "<b>percent × percentage point</b><br>• de 40% para 60% = +20 <i>percentage points</i> (= +50 <i>per cent</i>)",
  es="<b>Orientarse en un artículo científico</b><br>• <i>The paper sets out to examine whether…</i><br>• <i>The research question is whether involving residents early increases support.</i><br>• <i>In the methods section, they describe how they surveyed 1,180 residents.</i><br>• <i>The main finding is that support was about twenty percentage points higher.</i><br>• <i>The discussion places this in the context of other research.</i>" + HR +
     "<b>Estructura IMRyD</b><br>• <i>abstract</i> (resumen) · <i>introduction</i> (contexto, revisión bibliográfica, laguna, pregunta) · <i>methods</i> · <i>results</i> · <i>discussion</i> (interpretación, limitaciones) · <i>conclusion</i> · <i>references</i>" + HR +
     "<b>Tiempos verbales habituales</b><br>• pasado en métodos y resultados: <i>We surveyed… · Support was higher…</i><br>• presente para el conocimiento general y el propio artículo: <i>This paper examines… · Previous studies suggest…</i>" + HR +
     "<b>percent × percentage point</b><br>• del 40% al 60% = +20 <i>percentage points</i> (= +50 <i>per cent</i>)",
  en="<i>The paper sets out to… · The research question is whether… · In the methods section, they describe… · The main finding is that… · The discussion places this in the context of…</i>" + HR +
     "IMRaD: introduction · methods · results · discussion" + HR +
     "Past for methods and results · present for general knowledge" + HR +
     "per cent vs percentage point",
 ),
 leitura=dict(
  tit="How research papers are organised",
  texto="Research papers, also called journal articles or scientific papers, are the main way in which researchers communicate new findings to one another. Although conventions differ between disciplines, a large proportion of papers in the natural, medical and social sciences follow a broadly similar structure, often known by the acronym IMRaD: introduction, methods, results and discussion. This structure became increasingly standard in scientific journals during the twentieth century, and many journals now require it.\n\nThe structure reflects the logic of empirical research. The introduction explains why a topic matters, summarises relevant previous research and identifies what is not yet known, often described as a gap in the literature. It usually ends by stating the research question, hypothesis or aim of the study. The methods section describes how the study was carried out, including the participants or materials, the procedures used and the methods of analysis, in enough detail that other researchers could, in principle, repeat it. The results section reports the findings, typically using text, tables and figures, and is generally expected to present data without extensive interpretation. The discussion interprets the results, relates them to previous research, considers alternative explanations, acknowledges limitations and suggests implications and directions for future research.\n\nOther standard elements surround this core. The title and abstract provide a concise summary for readers deciding whether to read further. Keywords help databases classify the article. Acknowledgements thank contributors and funders, and statements on funding and conflicts of interest increase transparency. The reference list identifies all sources cited, using a citation style specified by the journal.\n\nExperienced readers rarely read papers from beginning to end. Researchers commonly report reading the title and abstract first, then looking at figures and tables, and reading the discussion or conclusion before deciding whether to examine the methods in detail. For non-specialist readers, the introduction and discussion are often the most accessible sections, while the methods and results may require specialised knowledge.\n\nCo-authorship is common in many fields, and large collaborative papers may list dozens or even hundreds of authors. Journals increasingly ask authors to describe their individual contributions, reflecting growing attention to transparency and credit in research.",
  perguntas=[
   ["What does IMRaD stand for?", "introduction, methods, results and discussion", ["introduction, methods, results and discussion", "ideas, models, references and data", "interviews, maps, reviews and diagrams"]],
   ["What does the introduction usually end by stating?", "the research question, hypothesis or aim", ["the research question, hypothesis or aim", "the final conclusions", "the list of references"]],
   ["Why must the methods section be detailed?", "so that others could, in principle, repeat the study", ["so that others could, in principle, repeat the study", "to make the paper longer", "to hide the results"]],
   ["What is the results section generally expected to do?", "present data without extensive interpretation", ["present data without extensive interpretation", "give the author's opinions", "summarise previous research"]],
   ["How do experienced readers usually read papers?", "title and abstract first, then figures and discussion", ["title and abstract first, then figures and discussion", "always from beginning to end", "only the references"]],
  ],
  glossario=[["discipline", "disciplina", "disciplina", "a field of study"], ["empirical", "empírico", "empírico", "based on observation or experiment"], ["implication", "implicação", "implicación", "a possible effect or consequence"], ["funder", "financiador", "financiador", "an organisation that pays for research"], ["accessible", "acessível", "accesible", "easy to understand"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um parágrafo (cerca de 150 palavras) explicando a estrutura de um artigo científico (real ou imaginado, sobre um tema que interesse a você) a alguém que nunca leu um: o que cada seção faz, a pergunta de pesquisa, os métodos e a principal descoberta. Use pelo menos oito expressões da lição.",
   es="Escribe un párrafo (unas 150 palabras) explicando la estructura de un artículo científico (real o imaginario, sobre un tema que te interese) a alguien que nunca ha leído uno: qué hace cada sección, la pregunta de investigación, los métodos y el hallazgo principal. Usa al menos ocho expresiones de la lección.",
   en="Write a paragraph (about 150 words) explaining the structure of a research paper (real or imagined, on a topic that interests you) to someone who has never read one: what each section does, the research question, the methods and the main finding. Use at least eight expressions from the lesson."),
  min=150, usar=["The paper sets out to", "literature review", "gap", "The research question is whether", "In the methods section", "results", "The main finding is that", "discussion"],
  modelo="Last week I read a research paper about cycling to school, published in a public health journal. If you've never read one, here's how it works. The paper sets out to examine why so few children in Brazilian cities cycle to school. The introduction begins with a short literature review, showing that most previous studies were carried out in Europe, which leaves a gap for research in Latin America. The research question is whether parents' fear of traffic, rather than distance, is the main reason. In the methods section, the authors describe how they surveyed 2,300 parents in Curitiba and Recife and analysed school travel data. The results section presents the figures in tables, with very little comment. The main finding is that parents who considered their streets dangerous were three times less likely to let their children cycle, even when the school was close. Finally, the discussion explains what cities could change and admits that the study relied on what parents said, not on what they actually did.",
  dicas=dict(pt="Last week I read a research paper about…, published in… · If you've never read one, here's how it works · The paper sets out to examine… · The introduction begins with a short literature review, showing that…, which leaves a gap for… · The research question is whether… · In the methods section, the authors describe how… · The results section presents… · The main finding is that… · Finally, the discussion explains… and admits that…", es="Last week I read a research paper about…, published in… · If you've never read one, here's how it works · The paper sets out to examine… · The introduction begins with a short literature review, showing that…, which leaves a gap for… · The research question is whether… · In the methods section, the authors describe how… · The results section presents… · The main finding is that… · Finally, the discussion explains… and admits that…", en="Last week I read a research paper about…, published in… · If you've never read one, here's how it works · The paper sets out to examine… · The introduction begins with a short literature review, showing that…, which leaves a gap for… · The research question is whether… · In the methods section, the authors describe how… · The results section presents… · The main finding is that… · Finally, the discussion explains… and admits that…"),
 ),
 ex=[
  ["Published in a peer-reviewed ___.", "journal", ["journal", "journey", "jungle"]],
  ["Rural ___ energy projects.", "renewable", ["renewable", "removable", "reliable"]],
  ["Most papers follow the same ___.", "structure", ["structure", "stricture", "stature"]],
  ["The ___ review summarises previous studies.", "literature", ["literature", "literacy", "litigation"]],
  ["And then identifies a ___.", "gap", ["gap", "gape", "cap"]],
  ["Our research ___ is whether…", "question", ["question", "quest", "quotation"]],
  ["In the ___ section, you describe how you studied it.", "methods", ["methods", "metres", "motives"]],
  ["We ___ 1,180 residents.", "surveyed", ["surveyed", "surveilled", "survived"]],
  ["Without ___.", "interpretation", ["interpretation", "interruption", "interception"]],
  ["The main ___ is that support was higher.", "finding", ["finding", "funding", "fending"]],
  ["Twenty ___ points higher.", "percentage", ["percentage", "percentile's", "parentage"]],
  ["Every source we cited: the ___.", "references", ["references", "reverences", "preferences"]],
 ],
 ex2=[
  ["Conventions differ between ___.", "disciplines", ["disciplines", "disciples", "discipline's"]],
  ["The logic of ___ research.", "empirical", ["empirical", "imperial", "emphatic"]],
  ["___ and directions for future research.", "Implications", ["Implications", "Imitations", "Implants"]],
  ["Acknowledgements thank ___.", "funders", ["funders", "founders", "fenders"]],
  ["The most ___ sections.", "accessible", ["accessible", "acceptable", "accountable"]],
  ["Checked by other experts: ___.", "peer-reviewed", ["peer-reviewed", "pre-reviewed", "peer-pressured"]],
  ["The list of sources cited: the ___.", "references", ["references", "inferences", "conferences"]],
  ["Something discovered by research: a ___.", "finding", ["finding", "founding", "feeding"]],
 ],
 falar=[
  ["Welcome to academic English.", "Bem-vindos ao inglês acadêmico.", "Bienvenidos al inglés académico."],
  ["I understood about half of the title.", "Entendi mais ou menos metade do título.", "He entendido más o menos la mitad del título."],
  ["Once you know the map, a paper becomes much less frightening.", "Depois que você conhece o mapa, um artigo fica muito menos assustador.", "Cuando conoces el mapa, un artículo da mucho menos miedo."],
  ["So what does the introduction do?", "Então o que a introdução faz?", "¿Y qué hace la introducción?"],
  ["Someone else could repeat it.", "Outra pessoa poderia repetir.", "Otra persona podría repetirlo."],
  ["The results section reports what we found.", "A seção de resultados relata o que encontramos.", "La sección de resultados recoge lo que encontramos."],
  ["It admits what the study can't tell us.", "Admite o que o estudo não pode nos dizer.", "Reconoce lo que el estudio no puede decirnos."],
  ["Fifty-three of them.", "Cinquenta e três.", "Cincuenta y tres."],
  ["Did the village make it into the paper?", "A aldeia entrou no artigo?", "¿Sale el pueblo en el artículo?"],
  ["I've finally been published, under a code name.", "Finalmente fui publicada, com um codinome.", "Por fin me han publicado, con nombre en clave."],
 ],
 trans=[
  ["neg", "The results section interprets the data.", ["The results section doesn't interpret the data.", "The results section does not interpret the data."]],
  ["perg", "The paper was peer-reviewed.", ["Was the paper peer-reviewed?"]],
  ["sujeito", "The paper follows the IMRaD structure.", ["The papers follow the IMRaD structure."], "The papers"],
  ["corrigir", "The research question is if involving residents increases support.", ["The research question is whether involving residents increases support."]],
  ["corrigir", "Support was twenty percents higher.", ["Support was twenty percentage points higher.", "Support was twenty per cent higher."]],
  ["corrigir", "In the methods section, they describe how did they study it.", ["In the methods section, they describe how they studied it."]],
  ["corrigir", "The paper sets up to examine community participation.", ["The paper sets out to examine community participation."]],
  ["completar", "(…o artigo do Raj) …Raj's ___", ["paper"]],
  ["completar", "(…as vinte e quatro aldeias) …the twenty-four ___", ["villages"]],
  ["completar", "(…o professor de Galway) …the professor in ___", ["Galway"]],
 ],
))

L.append(dict(
 id=2002, tit="Is it worth reading? Getting the most from an abstract", pt="Ler o resumo (abstract) e decidir se vale a pena: vocabulário (an abstract, keywords, a background, an aim, a design, a sample, a key result, a conclusion, to skim, to scan, relevant, a database, a search term, open access, a paywall) e como avaliar rapidamente um artigo (Judging by the abstract… · It seems to focus on… rather than… · The key result appears to be… · It's worth reading in full if… · It's not directly relevant to…) — a Amaia procura artigos sobre mediação comunitária", es="Leer el resumen (abstract) y decidir si merece la pena: vocabulario (an abstract, keywords, a background, an aim, a design, a sample, a key result, a conclusion, to skim, to scan, relevant, a database, a search term, open access, a paywall) y cómo valorar rápidamente un artículo (Judging by the abstract… · It seems to focus on… rather than… · The key result appears to be… · It's worth reading in full if… · It's not directly relevant to…): Amaia busca artículos sobre mediación comunitaria", en="Reading the abstract and deciding whether it's worth it: vocabulary (an abstract, keywords, a background, an aim, a design, a sample, a key result, a conclusion, to skim, to scan, relevant, a database, a search term, open access, a paywall) and how to evaluate an article quickly (Judging by the abstract… · It seems to focus on… rather than… · The key result appears to be… · It's worth reading in full if… · It's not directly relevant to…) — Amaia searches for articles on community mediation",
 cenas=[dict(pt="Trezentos resultados", es="Trescientos resultados", en="Three hundred results"), dict(pt="Dois minutos por resumo", es="Dos minutos por resumen", en="Two minutes per abstract")],
 dlg=[
  ["Amaia", "The regional mediation service has asked me to write a short report on what research says about volunteer mediators in rural communities. I searched a database and got three hundred results. I can't read three hundred papers.", "O serviço regional de mediação me pediu para escrever um relatório curto sobre o que a pesquisa diz a respeito de mediadores voluntários em comunidades rurais. Pesquisei numa base de dados e tive trezentos resultados. Não consigo ler trezentos artigos.", "El servicio foral de mediación me ha pedido un breve informe sobre lo que dice la investigación acerca de los mediadores voluntarios en comunidades rurales. He buscado en una base de datos y me han salido trescientos resultados. No puedo leer trescientos artículos."],
  ["Raj", "Nobody can. That's what abstracts are for. Skim the titles first, then read the abstracts of the most promising thirty. Two minutes each.", "Ninguém consegue. É para isso que servem os resumos. Passe os olhos pelos títulos primeiro, depois leia os resumos dos trinta mais promissores. Dois minutos cada.", "Nadie puede. Para eso están los resúmenes. Echa un vistazo a los títulos primero y luego lee los resúmenes de los treinta más prometedores. Dos minutos cada uno."],
  ["Amaia", "Here's the first one: \"Background: Community mediation programmes are expanding, but little is known about rural contexts. Aim: To examine outcomes of volunteer-led mediation in small towns. Design: Mixed-methods study of 312 cases in Scotland. Results: Agreements were reached in 68% of cases. Conclusion: Volunteer mediation is effective in rural settings.\"", "Aqui está o primeiro: \"Contexto: Programas de mediação comunitária estão em expansão, mas pouco se sabe sobre contextos rurais. Objetivo: Examinar os resultados da mediação conduzida por voluntários em cidades pequenas. Desenho: Estudo de métodos mistos com 312 casos na Escócia. Resultados: Acordos foram alcançados em 68% dos casos. Conclusão: A mediação voluntária é eficaz em contextos rurais.\"", "Aquí está el primero: \"Contexto: Los programas de mediación comunitaria están en expansión, pero se sabe poco sobre los contextos rurales. Objetivo: Analizar los resultados de la mediación a cargo de voluntarios en localidades pequeñas. Diseño: Estudio de métodos mixtos de 312 casos en Escocia. Resultados: Se alcanzaron acuerdos en el 68% de los casos. Conclusión: La mediación voluntaria es eficaz en entornos rurales\"."],
  ["Gorka", "Judging by the abstract, it's highly relevant: rural, volunteers, a decent sample. The key result appears to be the sixty-eight per cent.", "A julgar pelo resumo, é muito relevante: rural, voluntários, uma amostra razoável. O resultado principal parece ser os sessenta e oito por cento.", "A juzgar por el resumen, es muy pertinente: rural, voluntarios, una muestra decente. El resultado clave parece ser el sesenta y ocho por ciento."],
  ["Mr Callan", "But notice the conclusion: \"effective\". Sixty-eight per cent of agreements is a result, but effective compared with what? Courts? No mediation at all? The abstract doesn't say.", "Mas reparem na conclusão: \"eficaz\". Sessenta e oito por cento de acordos é um resultado, mas eficaz comparado com o quê? Tribunais? Nenhuma mediação? O resumo não diz.", "Pero fijaos en la conclusión: \"eficaz\". Un sesenta y ocho por ciento de acuerdos es un resultado, pero ¿eficaz comparado con qué? ¿Con los tribunales? ¿Con no mediar? El resumen no lo dice."],
  ["Amaia", "So it's worth reading in full if I want to know whether the agreements lasted, and how they compare with other options.", "Então vale a pena ler inteiro se eu quiser saber se os acordos duraram, e como se comparam com outras opções.", "Entonces merece la pena leerlo entero si quiero saber si los acuerdos se mantuvieron y cómo se comparan con otras opciones."],
  ["Lucía", "The second one seems to focus on workplace mediation rather than communities. Not directly relevant.", "O segundo parece focar em mediação no local de trabalho e não em comunidades. Não é diretamente relevante.", "El segundo parece centrarse en la mediación laboral más que en la comunitaria. No es directamente pertinente."],
  ["Raj", "And check the keywords and the search terms. Try \"neighbour disputes\" and \"restorative practice\" as well as \"mediation\". Different fields use different words for similar things.", "E confira as palavras-chave e os termos de busca. Tente \"neighbour disputes\" e \"restorative practice\" além de \"mediation\". Áreas diferentes usam palavras diferentes para coisas parecidas.", "Y revisa las palabras clave y los términos de búsqueda. Prueba con \"neighbour disputes\" y \"restorative practice\" además de \"mediation\". Cada disciplina usa palabras distintas para cosas parecidas."],
 ],
 cena2=[
  ["Amaia", "Thirty abstracts, one hour. Eight papers to read in full. And three of them are behind a paywall.", "Trinta resumos, uma hora. Oito artigos para ler inteiros. E três deles estão atrás de um paywall.", "Treinta resúmenes, una hora. Ocho artículos para leer enteros. Y tres de ellos están tras un muro de pago."],
  ["Raj", "Check whether there's an open-access version in a university repository. Or email the authors: most researchers are delighted when someone actually wants to read their work.", "Veja se há uma versão de acesso aberto num repositório universitário. Ou mande e-mail aos autores: a maioria dos pesquisadores fica encantada quando alguém realmente quer ler seu trabalho.", "Mira si hay una versión en acceso abierto en algún repositorio universitario. O escribe a los autores: a casi todos los investigadores les encanta que alguien quiera leer su trabajo de verdad."],
  ["Iratxe", "And the library can request articles through interlibrary loan. Free, if you're patient.", "E a biblioteca pode solicitar artigos por empréstimo entre bibliotecas. De graça, se você tiver paciência.", "Y la biblioteca puede pedir artículos por préstamo interbibliotecario. Gratis, si tienes paciencia."],
  ["Mrs Goñi", "In my day, the abstract was what the priest summarised from the newspaper after Mass. Two minutes, very selective.", "No meu tempo, o resumo era o que o padre resumia do jornal depois da missa. Dois minutos, muito seletivo.", "En mis tiempos, el resumen era lo que el cura nos contaba del periódico después de misa. Dos minutos, muy selectivo."],
 ],
 voc=[
  ["database", "base de dados", "base de datos", "an organised collection of information"],
  ["skim", "passar os olhos", "echar un vistazo", "read quickly for the main idea"],
  ["promising", "promissor", "prometedor", "likely to be useful"],
  ["background", "contexto", "contexto", "information about the situation"],
  ["aim", "objetivo", "objetivo", "what a study tries to do"],
  ["mixed-methods", "métodos mistos", "métodos mixtos", "combining numbers and interviews"],
  ["outcome", "resultado", "resultado", "the result of a process"],
  ["judging by", "a julgar por", "a juzgar por", "based on"],
  ["relevant", "relevante, pertinente", "pertinente", "connected with what you need"],
  ["decent", "razoável", "decente", "good enough"],
  ["sample", "amostra", "muestra", "the people or items studied"],
  ["read in full", "ler inteiro", "leer entero", "read completely"],
  ["keywords", "palavras-chave", "palabras clave", "important words that describe a text"],
  ["paywall", "paywall, muro de pagamento", "muro de pago", "a barrier requiring payment to read"],
  ["open access", "acesso aberto", "acceso abierto", "free to read online"],
  ["interlibrary loan", "empréstimo entre bibliotecas", "préstamo interbibliotecario", "borrowing from another library"],
 ],
 gram=dict(
  pt="<b>Avaliar rapidamente um artigo</b><br>• <i>Judging by the abstract, it's highly relevant.</i><br>• <i>It seems to focus on workplace mediation rather than communities.</i><br>• <i>The key result appears to be the sixty-eight per cent.</i><br>• <i>It's worth reading in full if I want to know whether the agreements lasted.</i><br>• <i>It's not directly relevant to my report.</i>" + HR +
     "<b>Resumo estruturado</b><br>• <i>Background · Aim · Design / Methods · Results · Conclusion</i>" + HR +
     "<b>Estratégias de leitura</b><br>• <i>skim</i>: ler rápido para a ideia geral · <i>scan</i>: procurar uma informação específica<br>• títulos → resumos → figuras → discussão → métodos" + HR +
     "<b>seem / appear + to (cautela)</b><br>• <i>It seems to focus on… · The key result appears to be…</i>",
  es="<b>Valorar rápidamente un artículo</b><br>• <i>Judging by the abstract, it's highly relevant.</i><br>• <i>It seems to focus on workplace mediation rather than communities.</i><br>• <i>The key result appears to be the sixty-eight per cent.</i><br>• <i>It's worth reading in full if I want to know whether the agreements lasted.</i><br>• <i>It's not directly relevant to my report.</i>" + HR +
     "<b>Resumen estructurado</b><br>• <i>Background · Aim · Design / Methods · Results · Conclusion</i>" + HR +
     "<b>Estrategias de lectura</b><br>• <i>skim</i>: leer rápido para captar la idea general · <i>scan</i>: buscar un dato concreto<br>• títulos → resúmenes → figuras → discusión → métodos" + HR +
     "<b>seem / appear + to (prudencia)</b><br>• <i>It seems to focus on… · The key result appears to be…</i>",
  en="<i>Judging by the abstract… · It seems to focus on… rather than… · The key result appears to be… · It's worth reading in full if… · It's not directly relevant to…</i>" + HR +
     "Background · Aim · Design · Results · Conclusion" + HR +
     "skim vs scan" + HR +
     "<i>seems to · appears to be</i>",
 ),
 leitura=dict(
  tit="Two hundred words that decide everything",
  texto="An abstract is a brief summary of a research paper, usually between 150 and 300 words, placed at the beginning of the article. Because databases and search engines often display only titles and abstracts, and because many readers cannot access or do not have time to read full texts, the abstract is frequently the only part of a paper that most people read. It therefore plays a decisive role in whether an article is read, cited or ignored.\n\nMany journals, especially in medicine and the health and social sciences, require structured abstracts with headings such as background, aim or objective, methods or design, results and conclusions. Others accept unstructured abstracts written as a single paragraph, although these usually follow the same sequence. A good abstract allows readers to understand what question was asked, how it was investigated, what was found and what the authors conclude, without needing to read the full paper.\n\nResearchers have studied how abstracts represent their papers and have found that they are not always accurate. Studies in several fields have reported cases in which abstracts emphasised favourable results, omitted important limitations or drew stronger conclusions than the full text supported, a phenomenon sometimes referred to as spin. For this reason, guidance for readers commonly advises treating abstracts as a starting point rather than a substitute for the full paper, particularly when findings will inform important decisions.\n\nEfficient reading strategies are especially important when reviewing large numbers of studies. Skimming involves reading quickly to grasp the general content, while scanning involves searching for specific information, such as the sample size or the setting. Researchers conducting literature reviews often screen titles and abstracts against predefined criteria before deciding which full texts to obtain, a process formalised in systematic reviews.\n\nAccess to full texts remains uneven. Many journals operate subscription models, placing articles behind paywalls, while open-access publishing makes articles freely available, often funded by publication fees or institutions. Policies requiring publicly funded research to be openly available have expanded in recent years, and many authors deposit versions of their articles in institutional or subject repositories. Libraries also provide access through subscriptions and interlibrary loan services.",
  perguntas=[
   ["Why is the abstract so important?", "It is often the only part of a paper most people read.", ["It is often the only part of a paper most people read.", "It contains all the data.", "It is always written by the editor."]],
   ["What headings might a structured abstract contain?", "background, aim, methods, results and conclusions", ["background, aim, methods, results and conclusions", "chapter one, chapter two", "acknowledgements only"]],
   ["What is \"spin\" in abstracts?", "emphasising favourable results or drawing stronger conclusions than supported", ["emphasising favourable results or drawing stronger conclusions than supported", "a type of graph", "a citation style"]],
   ["What is the difference between skimming and scanning?", "Skimming grasps general content; scanning searches for specific information.", ["Skimming grasps general content; scanning searches for specific information.", "They are the same.", "Scanning means reading every word."]],
   ["How do many authors make their articles available?", "by depositing versions in repositories", ["by depositing versions in repositories", "by selling them on paper", "by hiding them"]],
  ],
  glossario=[["decisive", "decisivo", "decisivo", "having a great influence on the result"], ["omit", "omitir", "omitir", "leave out"], ["spin", "distorção favorável", "sesgo favorable", "presenting information in a favourable way"], ["screen", "triar", "cribar", "examine to select suitable items"], ["repository", "repositório", "repositorio", "an online archive of documents"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um parágrafo (cerca de 150 palavras) avaliando o resumo de um artigo (real ou imaginado) sobre um tema que você pesquisa ou que interessa a você: o que ele parece investigar, a amostra, o resultado principal, o que falta no resumo e se vale a pena ler inteiro. Use pelo menos oito expressões da lição.",
   es="Escribe un párrafo (unas 150 palabras) valorando el resumen de un artículo (real o imaginario) sobre un tema que investigues o que te interese: qué parece estudiar, la muestra, el resultado clave, qué falta en el resumen y si merece la pena leerlo entero. Usa al menos ocho expresiones de la lección.",
   en="Write a paragraph (about 150 words) evaluating the abstract of an article (real or imagined) on a topic you research or are interested in: what it seems to investigate, the sample, the key result, what is missing from the abstract and whether it's worth reading in full. Use at least eight expressions from the lesson."),
  min=150, usar=["abstract", "Judging by the abstract", "It seems to focus on", "rather than", "sample", "The key result appears to be", "It's worth reading in full if", "relevant"],
  modelo="For my dissertation on bilingual education in Brazil, I've been reading abstracts all week. One of the most promising is a study published in an education journal last year. Judging by the abstract, the authors compared reading skills in bilingual and monolingual primary schools. It seems to focus on Portuguese–English programmes in private schools rather than on indigenous or border communities, which is a pity. The sample is quite large: 1,450 children in four states. The key result appears to be that bilingual pupils read in Portuguese as well as their monolingual peers by the age of ten, despite being slower at first. However, the abstract says nothing about the families' income, which could easily explain part of the difference. It's worth reading in full if the methods section explains how the schools were selected. Even so, it is highly relevant to my second chapter, so I've added it to my list of eight essential papers.",
  dicas=dict(pt="For my…, I've been reading abstracts all week · One of the most promising is… · Judging by the abstract, the authors… · It seems to focus on… rather than on… · The sample is… · The key result appears to be that… · However, the abstract says nothing about…, which could… · It's worth reading in full if… · Even so, it is highly relevant to…", es="For my…, I've been reading abstracts all week · One of the most promising is… · Judging by the abstract, the authors… · It seems to focus on… rather than on… · The sample is… · The key result appears to be that… · However, the abstract says nothing about…, which could… · It's worth reading in full if… · Even so, it is highly relevant to…", en="For my…, I've been reading abstracts all week · One of the most promising is… · Judging by the abstract, the authors… · It seems to focus on… rather than on… · The sample is… · The key result appears to be that… · However, the abstract says nothing about…, which could… · It's worth reading in full if… · Even so, it is highly relevant to…"),
 ),
 ex=[
  ["I searched a ___ and got three hundred results.", "database", ["database", "datebook", "debate"]],
  ["___ the titles first.", "Skim", ["Skim", "Swim", "Skip"]],
  ["The abstracts of the most ___ thirty.", "promising", ["promising", "promoting", "prominent"]],
  ["___: Community mediation programmes are expanding.", "Background", ["Background", "Backdrop's", "Backlog"]],
  ["To examine ___ of volunteer-led mediation.", "outcomes", ["outcomes", "incomes", "outings"]],
  ["___ by the abstract, it's highly relevant.", "Judging", ["Judging", "Judgement", "Jugging"]],
  ["A ___ sample.", "decent", ["decent", "descent", "recent"]],
  ["It's worth reading in ___.", "full", ["full", "fill", "fool"]],
  ["Not directly ___.", "relevant", ["relevant", "reverent", "relevance"]],
  ["Check the ___ and the search terms.", "keywords", ["keywords", "keyboards", "keynotes"]],
  ["Behind a ___.", "paywall", ["paywall", "payroll", "payload"]],
  ["An open-___ version.", "access", ["access", "excess", "assess"]],
 ],
 ex2=[
  ["The abstract plays a ___ role.", "decisive", ["decisive", "divisive", "derisive"]],
  ["Abstracts ___ important limitations.", "omitted", ["omitted", "emitted", "admitted"]],
  ["A phenomenon referred to as ___.", "spin", ["spin", "span", "spine"]],
  ["Researchers ___ titles and abstracts.", "screen", ["screen", "scream", "scene"]],
  ["Institutional ___.", "repositories", ["repositories", "depositories's", "respiratories"]],
  ["Read quickly for the main idea: ___.", "skim", ["skim", "skin", "slim"]],
  ["The people studied: the ___.", "sample", ["sample", "simple", "ample"]],
  ["Free to read online: open ___.", "access", ["access", "acclaim", "assets"]],
 ],
 falar=[
  ["I can't read three hundred papers.", "Não consigo ler trezentos artigos.", "No puedo leer trescientos artículos."],
  ["Nobody can.", "Ninguém consegue.", "Nadie puede."],
  ["That's what abstracts are for.", "É para isso que servem os resumos.", "Para eso están los resúmenes."],
  ["Two minutes each.", "Dois minutos cada.", "Dos minutos cada uno."],
  ["Effective compared with what?", "Eficaz comparado com o quê?", "¿Eficaz comparado con qué?"],
  ["The abstract doesn't say.", "O resumo não diz.", "El resumen no lo dice."],
  ["Not directly relevant.", "Não é diretamente relevante.", "No es directamente pertinente."],
  ["Different fields use different words for similar things.", "Áreas diferentes usam palavras diferentes para coisas parecidas.", "Cada disciplina usa palabras distintas para cosas parecidas."],
  ["Email the authors.", "Mande e-mail aos autores.", "Escribe a los autores."],
  ["Free, if you're patient.", "De graça, se você tiver paciência.", "Gratis, si tienes paciencia."],
 ],
 trans=[
  ["neg", "The abstract explains the comparison.", ["The abstract doesn't explain the comparison.", "The abstract does not explain the comparison."]],
  ["perg", "The paper is behind a paywall.", ["Is the paper behind a paywall?"]],
  ["sujeito", "The abstract is relevant.", ["The abstracts are relevant."], "The abstracts"],
  ["corrigir", "Judging from the abstract, it's high relevant.", ["Judging from the abstract, it's highly relevant.", "Judging by the abstract, it's highly relevant."]],
  ["corrigir", "It seems to focus on workplaces rather that communities.", ["It seems to focus on workplaces rather than communities."]],
  ["corrigir", "It's worth to read in full.", ["It's worth reading in full."]],
  ["corrigir", "The key result appears being sixty-eight per cent.", ["The key result appears to be sixty-eight per cent."]],
  ["completar", "(…o serviço regional de mediação) …the regional mediation ___", ["service"]],
  ["completar", "(…os casos na Escócia) …the cases in ___", ["Scotland"]],
  ["completar", "(…o empréstimo entre bibliotecas) …the interlibrary ___", ["loan"]],
 ],
))

L.append(dict(
 id=2003, tit="Samples, controls and significance: the language of methods", pt="Métodos e estatística básica: vocabulário (a sample, sample size, random, a randomised controlled trial, a control group, a variable, a participant, a survey, a questionnaire, statistically significant, a p-value, a confidence interval, an effect size, a margin of error, an average, a median, a standard deviation) e como descrever e questionar métodos (Participants were randomly assigned to… · The difference was statistically significant, but… · The sample was too small to… · A larger effect would be… · I'd want to know how they measured…) — o Pau ajuda a cooperativa a avaliar o teste dos preços", es="Métodos y estadística básica: vocabulario (a sample, sample size, random, a randomised controlled trial, a control group, a variable, a participant, a survey, a questionnaire, statistically significant, a p-value, a confidence interval, an effect size, a margin of error, an average, a median, a standard deviation) y cómo describir y cuestionar métodos (Participants were randomly assigned to… · The difference was statistically significant, but… · The sample was too small to… · A larger effect would be… · I'd want to know how they measured…): Pau ayuda a la cooperativa a evaluar la prueba de precios", en="Methods and basic statistics: vocabulary (a sample, sample size, random, a randomised controlled trial, a control group, a variable, a participant, a survey, a questionnaire, statistically significant, a p-value, a confidence interval, an effect size, a margin of error, an average, a median, a standard deviation) and how to describe and question methods (Participants were randomly assigned to… · The difference was statistically significant, but… · The sample was too small to… · A larger effect would be… · I'd want to know how they measured…) — Pau helps the cooperative evaluate its price test",
 cenas=[dict(pt="O teste do pão", es="La prueba del pan", en="The bread test"), dict(pt="Significativo ou importante?", es="¿Significativo o importante?", en="Significant or important?")],
 dlg=[
  ["Teodoro", "The cooperative tried something. For four weeks, on two random days a week, we placed the local bread at the entrance instead of at the back. On those days, sales of local bread went up.", "A cooperativa tentou uma coisa. Durante quatro semanas, em dois dias aleatórios por semana, colocamos o pão local na entrada em vez de no fundo. Nesses dias, as vendas de pão local subiram.", "La cooperativa probó algo. Durante cuatro semanas, dos días al azar por semana, pusimos el pan local en la entrada en vez de al fondo. Esos días subieron las ventas de pan local."],
  ["Pau", "That's actually a well-designed little experiment. The days with the bread at the entrance were the treatment condition, and the other days were the control. And you chose the days randomly, so it wasn't just busy Saturdays.", "Na verdade, é um pequeno experimento bem desenhado. Os dias com o pão na entrada foram a condição de tratamento, e os outros dias foram o controle. E vocês escolheram os dias aleatoriamente, então não eram só os sábados movimentados.", "La verdad es que es un pequeño experimento bien diseñado. Los días con el pan en la entrada eran la condición experimental y los demás, el control. Y elegisteis los días al azar, así que no eran solo los sábados con más gente."],
  ["Teodoro", "On average, we sold forty-one loaves on entrance days and thirty-five on normal days.", "Em média, vendemos quarenta e um pães nos dias da entrada e trinta e cinco nos dias normais.", "De media, vendimos cuarenta y una barras los días de la entrada y treinta y cinco los días normales."],
  ["Raj", "The question is whether that difference is real or just chance. With only eight treatment days, the sample is small. Daily sales vary a lot anyway: some Tuesdays you sell twenty, some fifty.", "A questão é se essa diferença é real ou só acaso. Com apenas oito dias de tratamento, a amostra é pequena. As vendas diárias variam muito de qualquer forma: algumas terças vocês vendem vinte, outras cinquenta.", "La cuestión es si esa diferencia es real o pura casualidad. Con solo ocho días experimentales, la muestra es pequeña. Las ventas diarias varían mucho de todos modos: unos martes vendéis veinte y otros cincuenta."],
  ["Pau", "I ran a quick test. The difference was statistically significant, but only just: the p-value was about 0.04. That means a difference this large would be fairly unlikely if the bread's position made no difference at all.", "Fiz um teste rápido. A diferença foi estatisticamente significativa, mas por pouco: o valor-p foi uns 0,04. Isso quer dizer que uma diferença desse tamanho seria bem improvável se a posição do pão não fizesse diferença nenhuma.", "He hecho una prueba rápida. La diferencia fue estadísticamente significativa, pero por los pelos: el valor p fue de 0,04 más o menos. Eso significa que una diferencia así sería bastante improbable si la posición del pan no influyera en absoluto."],
  ["Gorka", "\"Significant\" sounds impressive, but in statistics it doesn't mean \"important\". Six loaves a day is the effect size. Is that big enough to matter?", "\"Significativo\" parece impressionante, mas em estatística não quer dizer \"importante\". Seis pães por dia é o tamanho do efeito. Isso é grande o bastante para importar?", "\"Significativo\" suena impresionante, pero en estadística no significa \"importante\". Seis barras al día es el tamaño del efecto. ¿Es lo bastante grande como para importar?"],
  ["Amaia", "For the bakery in Lekunberri, six loaves a day is about forty euros a week. For them, it matters.", "Para a padaria de Lekunberri, seis pães por dia são uns quarenta euros por semana. Para eles, importa.", "Para la panadería de Lekunberri, seis barras al día son unos cuarenta euros a la semana. Para ellos, sí importa."],
  ["Raj", "And I'd want to know how you measured sales. Did you count loaves from the till, or from what was left at closing time?", "E eu gostaria de saber como vocês mediram as vendas. Contaram os pães pelo caixa, ou pelo que sobrou na hora de fechar?", "Y me gustaría saber cómo medisteis las ventas. ¿Contasteis las barras por la caja o por lo que sobraba al cerrar?"],
 ],
 cena2=[
  ["Teodoro", "From the till. Every loaf has a code.", "Pelo caixa. Cada pão tem um código.", "Por la caja. Cada barra tiene su código."],
  ["Pau", "Good, that's more reliable. My recommendation: repeat it for another eight weeks. A larger sample would give us a more precise estimate.", "Ótimo, isso é mais confiável. Minha recomendação: repetir por mais oito semanas. Uma amostra maior nos daria uma estimativa mais precisa.", "Bien, eso es más fiable. Mi recomendación: repetirlo otras ocho semanas. Una muestra más grande nos daría una estimación más precisa."],
  ["Mr Callan", "Teodoro, you realise you've just conducted a randomised controlled trial in a village grocery?", "Teodoro, você percebe que acabou de conduzir um ensaio clínico randomizado numa mercearia de aldeia?", "Teodoro, ¿te das cuenta de que acabas de hacer un ensayo controlado aleatorizado en una tienda de pueblo?"],
  ["Mrs Goñi", "My mother did the same with her cakes in 1950. Cakes by the window sold better. She didn't need a p-value; she had eyes.", "Minha mãe fez o mesmo com os bolos dela em 1950. Os bolos perto da janela vendiam mais. Ela não precisava de valor-p; tinha olhos.", "Mi madre hizo lo mismo con sus bizcochos en 1950. Los del escaparate se vendían mejor. No necesitaba un valor p; tenía ojos."],
 ],
 voc=[
  ["random", "aleatório", "al azar, aleatorio", "chosen by chance"],
  ["entrance", "entrada", "entrada", "the place where you go in"],
  ["well-designed", "bem desenhado", "bien diseñado", "carefully planned"],
  ["treatment", "tratamento (condição)", "condición experimental", "the condition being tested"],
  ["control", "controle", "control", "the comparison condition without treatment"],
  ["on average", "em média", "de media", "typically"],
  ["chance", "acaso", "casualidad, azar", "luck, without a cause"],
  ["vary", "variar", "variar", "change from one case to another"],
  ["statistically significant", "estatisticamente significativo", "estadísticamente significativo", "unlikely to be due to chance alone"],
  ["p-value", "valor-p", "valor p", "a measure of how surprising data would be if there were no effect"],
  ["unlikely", "improvável", "improbable", "probably not true or not happening"],
  ["effect size", "tamanho do efeito", "tamaño del efecto", "how large a difference is"],
  ["measure", "medir", "medir", "find the size or amount of"],
  ["till", "caixa (registradora)", "caja", "the machine where you pay in a shop"],
  ["reliable", "confiável", "fiable", "able to be trusted"],
  ["randomised controlled trial", "ensaio clínico randomizado", "ensayo controlado aleatorizado", "an experiment with random assignment to groups"],
 ],
 gram=dict(
  pt="<b>Descrever e questionar métodos</b><br>• <i>The days were randomly assigned to the treatment or control condition.</i><br>• <i>The difference was statistically significant, but only just.</i><br>• <i>The sample was too small to give a precise estimate.</i><br>• <i>A larger sample would give us a more precise estimate.</i><br>• <i>I'd want to know how they measured sales.</i>" + HR +
     "<b>Conceitos-chave</b><br>• <i>sample / sample size</i> · <i>random assignment</i> · <i>control group</i> · <i>average (mean) · median</i><br>• <i>statistically significant</i> = improvável por acaso, não necessariamente importante<br>• <i>effect size</i> = o tamanho da diferença · <i>confidence interval</i> = margem de valores plausíveis" + HR +
     "<b>Passiva nos métodos</b><br>• <i>Participants were randomly assigned… · Sales were measured from the till.</i>" + HR +
     "<b>significant × important</b><br>• em estatística, <i>significant</i> não quer dizer <i>important</i>",
  es="<b>Describir y cuestionar métodos</b><br>• <i>The days were randomly assigned to the treatment or control condition.</i><br>• <i>The difference was statistically significant, but only just.</i><br>• <i>The sample was too small to give a precise estimate.</i><br>• <i>A larger sample would give us a more precise estimate.</i><br>• <i>I'd want to know how they measured sales.</i>" + HR +
     "<b>Conceptos clave</b><br>• <i>sample / sample size</i> · <i>random assignment</i> · <i>control group</i> · <i>average (mean) · median</i><br>• <i>statistically significant</i> = improbable por azar, no necesariamente importante<br>• <i>effect size</i> = el tamaño de la diferencia · <i>confidence interval</i> = margen de valores plausibles" + HR +
     "<b>Pasiva en los métodos</b><br>• <i>Participants were randomly assigned… · Sales were measured from the till.</i>" + HR +
     "<b>significant × important</b><br>• en estadística, <i>significant</i> no significa <i>important</i>",
  en="<i>Participants were randomly assigned to… · The difference was statistically significant, but… · The sample was too small to… · A larger effect would be… · I'd want to know how they measured…</i>" + HR +
     "sample · control group · mean · median · significance · effect size · confidence interval" + HR +
     "<i>were randomly assigned · were measured</i>" + HR +
     "significant ≠ important",
 ),
 leitura=dict(
  tit="What the numbers in a methods section mean",
  texto="The methods and results sections of research papers use technical vocabulary that can intimidate non-specialist readers, yet a small number of key concepts explains much of what they contain. Understanding these concepts allows readers to judge how much confidence a study's conclusions deserve.\n\nA sample is the group of people, places or objects actually studied, chosen to represent a larger population. Larger samples generally provide more precise estimates, although how a sample is selected matters as much as its size. A random sample, in which every member of the population has a known chance of selection, reduces the risk that the sample differs systematically from the population. Many studies use convenience samples, such as volunteers or students, which are easier to obtain but may not be representative.\n\nTo test whether an intervention has an effect, researchers often compare a treatment group, which receives the intervention, with a control group, which does not. In a randomised controlled trial, participants or units are assigned to groups by chance, which helps ensure that the groups are similar in other respects, so that differences in outcomes can be attributed to the intervention. Randomised controlled trials are considered the strongest design for establishing cause and effect in many fields, although they are not always ethical or practical.\n\nStatistical significance is one of the most frequently misunderstood concepts. A result is usually described as statistically significant when the p-value, a measure of how surprising the observed data would be if there were no real effect, falls below a threshold, often 0.05. Significance does not mean that an effect is large or important; with a very large sample, even tiny differences can be statistically significant. In 2016, the American Statistical Association issued a statement warning against over-reliance on p-values and emphasising that scientific conclusions should not be based solely on whether a p-value passes a specific threshold.\n\nFor this reason, many researchers and journals now emphasise effect sizes, which describe how large a difference or relationship is, and confidence intervals, which give a range of values consistent with the data. A study might find, for example, that an intervention increased sales by six units per day, with a 95% confidence interval from one to eleven, indicating that the true effect could plausibly be small or moderately large. Reporting both the size of an effect and the uncertainty around it gives readers a far more informative picture than a single statement of significance.",
  perguntas=[
   ["What is a sample?", "the group actually studied, chosen to represent a larger population", ["the group actually studied, chosen to represent a larger population", "the whole population", "a type of graph"]],
   ["Why is random assignment useful in trials?", "It helps ensure groups are similar in other respects.", ["It helps ensure groups are similar in other respects.", "It makes the study cheaper.", "It guarantees a large effect."]],
   ["What does statistical significance NOT mean?", "that an effect is large or important", ["that an effect is large or important", "that the data are surprising under no effect", "that a threshold was passed"]],
   ["What did the American Statistical Association warn against in 2016?", "over-reliance on p-values", ["over-reliance on p-values", "using samples", "publishing results"]],
   ["What does a confidence interval give?", "a range of values consistent with the data", ["a range of values consistent with the data", "the exact true value", "the sample size"]],
  ],
  glossario=[["representative", "representativo", "representativo", "typical of a larger group"], ["intervention", "intervenção", "intervención", "an action intended to produce an effect"], ["attribute", "atribuir", "atribuir", "say that something is caused by"], ["threshold", "limiar", "umbral", "a level at which something changes"], ["plausibly", "plausivelmente", "verosímilmente", "in a way that is reasonable to believe"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um parágrafo (cerca de 150 palavras) descrevendo um pequeno experimento (real ou imaginado) no trabalho, na escola ou em casa: o que foi testado, grupo de tratamento e de controle, amostra, resultado, se foi significativo, o tamanho do efeito e o que você melhoraria. Use pelo menos oito expressões da lição.",
   es="Escribe un párrafo (unas 150 palabras) describiendo un pequeño experimento (real o imaginario) en el trabajo, en clase o en casa: qué se probó, grupo experimental y de control, muestra, resultado, si fue significativo, el tamaño del efecto y qué mejorarías. Usa al menos ocho expresiones de la lección.",
   en="Write a paragraph (about 150 words) describing a small experiment (real or imagined) at work, school or home: what was tested, treatment and control groups, sample, result, whether it was significant, the effect size and what you would improve. Use at least eight expressions from the lesson."),
  min=150, usar=["randomly assigned", "control group", "sample", "On average", "statistically significant", "effect size", "I'd want to know how", "A larger sample"],
  modelo="Last semester, our English department in Belém tried a small experiment to see whether short daily vocabulary quizzes improved students' results. Twelve classes were randomly assigned to two groups: six classes did a five-minute quiz at the start of every lesson, while the other six formed the control group and followed the normal course. The sample included about 340 students. At the end of the semester, everyone took the same vocabulary test. On average, students in the quiz group scored 74 out of 100, compared with 69 in the control group. Our statistics teacher confirmed that the difference was statistically significant. The effect size, five points, is modest but meaningful for a five-minute activity. However, some teachers were more enthusiastic about the quizzes than others, so I'd want to know how much the teachers themselves influenced the result. A larger sample, with classes from several schools, would give us a more reliable picture.",
  dicas=dict(pt="Last semester, our… tried a small experiment to see whether… · … classes were randomly assigned to two groups: …, while the other… formed the control group… · The sample included… · At the end of…, everyone… · On average, students in the… group scored…, compared with… · … confirmed that the difference was statistically significant · The effect size, …, is modest but… · However, …, so I'd want to know how… · A larger sample, …, would give us…", es="Last semester, our… tried a small experiment to see whether… · … classes were randomly assigned to two groups: …, while the other… formed the control group… · The sample included… · At the end of…, everyone… · On average, students in the… group scored…, compared with… · … confirmed that the difference was statistically significant · The effect size, …, is modest but… · However, …, so I'd want to know how… · A larger sample, …, would give us…", en="Last semester, our… tried a small experiment to see whether… · … classes were randomly assigned to two groups: …, while the other… formed the control group… · The sample included… · At the end of…, everyone… · On average, students in the… group scored…, compared with… · … confirmed that the difference was statistically significant · The effect size, …, is modest but… · However, …, so I'd want to know how… · A larger sample, …, would give us…"),
 ),
 ex=[
  ["On two ___ days a week.", "random", ["random", "ransom", "rancid"]],
  ["At the ___ instead of at the back.", "entrance", ["entrance", "entrants", "entrancement"]],
  ["A ___ little experiment.", "well-designed", ["well-designed", "well-dressed", "well-defined's"]],
  ["The other days were the ___.", "control", ["control", "contrast", "contract"]],
  ["On ___, we sold forty-one loaves.", "average", ["average", "overage", "beverage"]],
  ["Real or just ___.", "chance", ["chance", "change", "charge"]],
  ["Daily sales ___ a lot.", "vary", ["vary", "very", "veer"]],
  ["Statistically ___, but only just.", "significant", ["significant", "signified", "sufficient"]],
  ["The ___ was about 0.04.", "p-value", ["p-value", "pay-value", "pre-value"]],
  ["Six loaves a day is the effect ___.", "size", ["size", "side", "sign"]],
  ["Did you count loaves from the ___?", "till", ["till", "tile", "tilt"]],
  ["That's more ___.", "reliable", ["reliable", "reliant", "relatable"]],
 ],
 ex2=[
  ["Samples may not be ___.", "representative", ["representative", "representation's", "repressive"]],
  ["To test an ___.", "intervention", ["intervention", "invention", "intervening"]],
  ["Differences can be ___ to the intervention.", "attributed", ["attributed", "attracted", "attended"]],
  ["Below a ___, often 0.05.", "threshold", ["threshold", "thresher", "household"]],
  ["The effect could ___ be small.", "plausibly", ["plausibly", "possibly's", "palpably"]],
  ["Chosen by chance: ___.", "random", ["random", "rapid", "rampant"]],
  ["The comparison group: the ___ group.", "control", ["control", "central", "contact"]],
  ["How large a difference is: the effect ___.", "size", ["size", "scale's", "seize"]],
 ],
 falar=[
  ["The cooperative tried something.", "A cooperativa tentou uma coisa.", "La cooperativa probó algo."],
  ["That's actually a well-designed little experiment.", "Na verdade, é um pequeno experimento bem desenhado.", "La verdad es que es un pequeño experimento bien diseñado."],
  ["Is that difference real or just chance?", "Essa diferença é real ou só acaso?", "¿Esa diferencia es real o pura casualidad?"],
  ["The sample is small.", "A amostra é pequena.", "La muestra es pequeña."],
  ["It was significant, but only just.", "Foi significativo, mas por pouco.", "Fue significativo, pero por los pelos."],
  ["Significant doesn't mean important.", "Significativo não quer dizer importante.", "Significativo no significa importante."],
  ["For them, it matters.", "Para eles, importa.", "Para ellos, sí importa."],
  ["Every loaf has a code.", "Cada pão tem um código.", "Cada barra tiene su código."],
  ["Repeat it for another eight weeks.", "Repetir por mais oito semanas.", "Repetirlo otras ocho semanas."],
  ["She didn't need a p-value; she had eyes.", "Ela não precisava de valor-p; tinha olhos.", "No necesitaba un valor p; tenía ojos."],
 ],
 trans=[
  ["neg", "The difference was large.", ["The difference wasn't large.", "The difference was not large."]],
  ["perg", "The days were chosen randomly.", ["Were the days chosen randomly?"]],
  ["sujeito", "The loaf has a code.", ["The loaves have a code.", "The loaves have codes."], "The loaves"],
  ["corrigir", "The days were random assigned.", ["The days were randomly assigned."]],
  ["corrigir", "In average, we sold forty-one loaves.", ["On average, we sold forty-one loaves."]],
  ["corrigir", "A larger sample would gave us a better estimate.", ["A larger sample would give us a better estimate."]],
  ["corrigir", "I'd want to know how did they measure sales.", ["I'd want to know how they measured sales."]],
  ["completar", "(…o pão local na entrada) …the local bread at the ___", ["entrance"]],
  ["completar", "(…o caixa da loja) …the shop's ___", ["till"]],
  ["completar", "(…os bolos da mãe da Mrs Goñi) …her mother's ___", ["cakes"]],
 ],
))

L.append(dict(
 id=2004, tit="Coffee and long life: correlation is not causation", pt="Correlação não é causalidade: vocabulário (a correlation, a causal link, causation, a confounding variable, a confounder, reverse causation, an association, an observational study, a coincidence, to control for, to adjust for, linked to, associated with, a mechanism, spurious) e como questionar afirmações sobre causas (That's a correlation, not necessarily a cause · It could be the other way round · A third factor might explain both · Did they control for…? · What's the proposed mechanism?) — uma manchete diz que quem toma café vive mais", es="Correlación no es causalidad: vocabulario (a correlation, a causal link, causation, a confounding variable, a confounder, reverse causation, an association, an observational study, a coincidence, to control for, to adjust for, linked to, associated with, a mechanism, spurious) y cómo cuestionar afirmaciones sobre causas (That's a correlation, not necessarily a cause · It could be the other way round · A third factor might explain both · Did they control for…? · What's the proposed mechanism?): un titular dice que quien toma café vive más", en="Correlation is not causation: vocabulary (a correlation, a causal link, causation, a confounding variable, a confounder, reverse causation, an association, an observational study, a coincidence, to control for, to adjust for, linked to, associated with, a mechanism, spurious) and how to question claims about causes (That's a correlation, not necessarily a cause · It could be the other way round · A third factor might explain both · Did they control for…? · What's the proposed mechanism?) — a headline says coffee drinkers live longer",
 cenas=[dict(pt="A manchete", es="El titular", en="The headline"), dict(pt="Cegonhas e bebês", es="Cigüeñas y bebés", en="Storks and babies")],
 dlg=[
  ["Begoña", "Look at this headline: \"Coffee drinkers live longer, says study.\" I'm putting it on the wall behind the counter.", "Olhem esta manchete: \"Quem toma café vive mais, diz estudo.\" Vou colocar na parede atrás do balcão.", "Mirad este titular: \"Los que beben café viven más, según un estudio\". Lo voy a colgar en la pared detrás de la barra."],
  ["Raj", "Before you do, let's read the study. It's an observational study: researchers followed thousands of people for years and found that those who drank two or three cups a day were less likely to die during the study period.", "Antes disso, vamos ler o estudo. É um estudo observacional: pesquisadores acompanharam milhares de pessoas por anos e descobriram que as que tomavam duas ou três xícaras por dia tinham menos probabilidade de morrer durante o período do estudo.", "Antes de hacerlo, leamos el estudio. Es un estudio observacional: los investigadores siguieron a miles de personas durante años y vieron que las que tomaban dos o tres tazas al día tenían menos probabilidades de morir durante el periodo del estudio."],
  ["Gorka", "That's a correlation, not necessarily a cause. Maybe coffee helps. Or maybe people who drink coffee are different in other ways.", "Isso é uma correlação, não necessariamente uma causa. Talvez o café ajude. Ou talvez as pessoas que tomam café sejam diferentes de outras formas.", "Eso es una correlación, no necesariamente una causa. Quizá el café ayude. O quizá quienes toman café son distintos en otros aspectos."],
  ["Lucía", "For example, people who are already seriously ill often stop drinking coffee. So it could be the other way round: poor health leads to less coffee, not less coffee to poor health.", "Por exemplo, pessoas que já estão gravemente doentes muitas vezes param de tomar café. Então pode ser o contrário: a saúde ruim leva a menos café, e não menos café à saúde ruim.", "Por ejemplo, la gente que ya está gravemente enferma suele dejar el café. Así que podría ser al revés: la mala salud lleva a tomar menos café, y no al revés."],
  ["Pau", "Or a third factor might explain both. Coffee drinkers in some countries tend to have more social lives: they meet friends in cafés. Social contact is associated with better health too.", "Ou um terceiro fator pode explicar os dois. Quem toma café em alguns países tende a ter uma vida social mais ativa: encontra amigos em cafés. O contato social também está associado a uma saúde melhor.", "O un tercer factor podría explicar ambas cosas. En algunos países, los que toman café suelen tener más vida social: quedan con amigos en cafeterías. El contacto social también se asocia a una mejor salud."],
  ["Raj", "To be fair, the researchers adjusted for several confounders: age, smoking, income and existing illnesses. The association remained, but weaker.", "Para ser justo, os pesquisadores ajustaram para vários fatores de confusão: idade, tabagismo, renda e doenças preexistentes. A associação permaneceu, mas mais fraca.", "Para ser justos, los investigadores ajustaron por varios factores de confusión: edad, tabaco, ingresos y enfermedades previas. La asociación se mantuvo, pero más débil."],
  ["Mr Callan", "And what's the proposed mechanism? How exactly would coffee lengthen life?", "E qual é o mecanismo proposto? Como exatamente o café prolongaria a vida?", "¿Y cuál es el mecanismo propuesto? ¿Cómo exactamente alargaría el café la vida?"],
  ["Raj", "The paper suggests some compounds in coffee might reduce inflammation, but it says clearly that the study cannot establish cause and effect. The headline simply ignored that sentence.", "O artigo sugere que alguns compostos do café podem reduzir a inflamação, mas diz claramente que o estudo não pode estabelecer causa e efeito. A manchete simplesmente ignorou essa frase.", "El artículo sugiere que algunos compuestos del café podrían reducir la inflamación, pero dice claramente que el estudio no puede establecer causa y efecto. El titular simplemente ignoró esa frase."],
 ],
 cena2=[
  ["Begoña", "So what can I put on the wall?", "Então o que posso colocar na parede?", "¿Y qué pongo en la pared?"],
  ["Amaia", "\"Moderate coffee drinking is associated with longer life in some studies. Meeting friends probably helps too.\" Honest, and good for business.", "\"O consumo moderado de café está associado a uma vida mais longa em alguns estudos. Encontrar os amigos provavelmente também ajuda.\" Honesto, e bom para os negócios.", "\"El consumo moderado de café se asocia a una vida más larga en algunos estudios. Quedar con amigos seguramente también ayuda\". Honrado, y bueno para el negocio."],
  ["Pau", "My favourite example of a spurious correlation: in some regions, the number of storks is correlated with the number of babies born. Storks don't bring babies; both are more common in rural areas.", "Meu exemplo favorito de correlação espúria: em algumas regiões, o número de cegonhas está correlacionado com o número de bebês nascidos. Cegonhas não trazem bebês; os dois são mais comuns em áreas rurais.", "Mi ejemplo favorito de correlación espuria: en algunas regiones, el número de cigüeñas se correlaciona con el número de nacimientos. Las cigüeñas no traen bebés; ambas cosas son más frecuentes en las zonas rurales."],
  ["Lucía", "Please don't tell the twins.", "Por favor, não contem aos gêmeos.", "Por favor, no se lo contéis a los mellizos."],
 ],
 voc=[
  ["headline", "manchete", "titular", "the title of a news article"],
  ["counter", "balcão", "barra", "a long surface where customers are served"],
  ["observational study", "estudo observacional", "estudio observacional", "a study that observes without intervening"],
  ["follow", "acompanhar", "seguir", "observe over time"],
  ["correlation", "correlação", "correlación", "a relationship in which two things change together"],
  ["cause", "causa", "causa", "something that makes something happen"],
  ["the other way round", "o contrário", "al revés", "in the opposite direction"],
  ["third factor", "terceiro fator", "tercer factor", "another variable affecting both"],
  ["associated with", "associado a", "asociado a", "connected with"],
  ["adjust for", "ajustar para", "ajustar por", "take into account statistically"],
  ["confounder", "fator de confusão", "factor de confusión", "a variable that distorts a relationship"],
  ["association", "associação", "asociación", "a statistical connection"],
  ["mechanism", "mecanismo", "mecanismo", "the process by which something happens"],
  ["compound", "composto", "compuesto", "a chemical substance"],
  ["inflammation", "inflamação", "inflamación", "a reaction of the body causing swelling"],
  ["spurious", "espúrio", "espurio", "false, not genuine"],
 ],
 gram=dict(
  pt="<b>Questionar afirmações sobre causas</b><br>• <i>That's a correlation, not necessarily a cause.</i><br>• <i>It could be the other way round: poor health leads to less coffee.</i><br>• <i>A third factor might explain both.</i><br>• <i>Did they control for age, smoking and income?</i><br>• <i>What's the proposed mechanism?</i>" + HR +
     "<b>Linguagem cautelosa sobre associações</b><br>• <i>is associated with · is linked to · is correlated with</i> (não <i>causes</i>)<br>• <i>The study cannot establish cause and effect.</i>" + HR +
     "<b>Três explicações alternativas</b><br>• acaso (<i>chance</i>) · causalidade reversa (<i>reverse causation</i>) · fator de confusão (<i>confounder</i>)" + HR +
     "<b>Modais de possibilidade</b><br>• <i>might / could / may</i>: <i>A third factor might explain both.</i>",
  es="<b>Cuestionar afirmaciones sobre causas</b><br>• <i>That's a correlation, not necessarily a cause.</i><br>• <i>It could be the other way round: poor health leads to less coffee.</i><br>• <i>A third factor might explain both.</i><br>• <i>Did they control for age, smoking and income?</i><br>• <i>What's the proposed mechanism?</i>" + HR +
     "<b>Lenguaje prudente sobre asociaciones</b><br>• <i>is associated with · is linked to · is correlated with</i> (no <i>causes</i>)<br>• <i>The study cannot establish cause and effect.</i>" + HR +
     "<b>Tres explicaciones alternativas</b><br>• azar (<i>chance</i>) · causalidad inversa (<i>reverse causation</i>) · factor de confusión (<i>confounder</i>)" + HR +
     "<b>Modales de posibilidad</b><br>• <i>might / could / may</i>: <i>A third factor might explain both.</i>",
  en="<i>That's a correlation, not necessarily a cause · It could be the other way round · A third factor might explain both · Did they control for…? · What's the proposed mechanism?</i>" + HR +
     "<i>is associated with · is linked to</i>" + HR +
     "Chance · reverse causation · confounders" + HR +
     "<i>might · could · may</i>",
 ),
 leitura=dict(
  tit="Why correlation does not imply causation",
  texto="One of the most important principles in interpreting research is that correlation does not imply causation. A correlation describes a statistical relationship in which two variables tend to change together. Such relationships can arise because one variable causes the other, but they can also arise for other reasons, and confusing correlation with causation is among the most common errors in the public discussion of science.\n\nThere are several ways in which a correlation can exist without a direct causal link. The first is chance: when many variables are examined, some will appear related purely by coincidence. The second is reverse causation, in which the direction of influence is the opposite of what is assumed. If people who are ill tend to reduce certain habits, those habits may appear protective even if they have no effect. The third is confounding, in which a third variable influences both the supposed cause and the outcome. Income, age, education and lifestyle are frequent confounders in studies of health and behaviour.\n\nObservational studies, which observe people without assigning them to different conditions, are particularly vulnerable to these problems. They remain extremely valuable, especially when experiments would be impractical or unethical, and much important knowledge, such as the link between smoking and lung cancer, was established largely through observational research. To strengthen causal inferences, researchers use statistical techniques to adjust for known confounders, study whether the relationship follows a plausible pattern, such as a dose-response relationship, and look for consistent results across different populations and methods.\n\nThe epidemiologist Austin Bradford Hill proposed in 1965 a set of considerations, often called the Bradford Hill criteria, for assessing whether an observed association is likely to be causal. They include the strength and consistency of the association, the timing of cause and effect, biological plausibility and evidence from experiments. These considerations are not a checklist that proves causation, but they provide a framework for weighing evidence.\n\nIn public communication, the distinction often disappears. Studies reporting associations are frequently presented in headlines as if they had demonstrated cause and effect. Research examining press releases and news coverage has found that exaggerated causal claims in news stories often originate in press releases issued by universities and journals themselves. Careful readers therefore look for phrases such as \"associated with\" and \"linked to\" in the original research, and ask whether alternative explanations have been considered.",
  perguntas=[
   ["What is a correlation?", "a statistical relationship in which two variables tend to change together", ["a statistical relationship in which two variables tend to change together", "proof that one thing causes another", "a type of experiment"]],
   ["What is reverse causation?", "the direction of influence being opposite to what is assumed", ["the direction of influence being opposite to what is assumed", "a third variable affecting both", "a random coincidence"]],
   ["Why are observational studies still valuable?", "Experiments are sometimes impractical or unethical.", ["Experiments are sometimes impractical or unethical.", "They always prove causation.", "They are the cheapest to publish."]],
   ["What did Austin Bradford Hill propose?", "considerations for assessing whether an association is causal", ["considerations for assessing whether an association is causal", "a ban on observational studies", "a new statistical test"]],
   ["Where do exaggerated causal claims in the news often originate?", "in press releases issued by universities and journals", ["in press releases issued by universities and journals", "only in social media", "in the original abstracts always"]],
  ],
  glossario=[["imply", "implicar", "implicar", "suggest as a necessary consequence"], ["coincidence", "coincidência", "coincidencia", "events happening together by chance"], ["inference", "inferência", "inferencia", "a conclusion drawn from evidence"], ["dose-response", "dose-resposta", "dosis-respuesta", "a relationship where more exposure has more effect"], ["plausibility", "plausibilidade", "verosimilitud", "being reasonable to believe"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um parágrafo (cerca de 150 palavras) analisando uma manchete que afirma uma relação de causa (real ou inventada, ex.: \"Quem lê mais ganha mais\", \"Cachorros fazem as pessoas mais felizes\"): explique por que pode ser só correlação, proponha causalidade reversa e um fator de confusão, e reescreva a manchete com honestidade. Use pelo menos oito expressões da lição.",
   es="Escribe un párrafo (unas 150 palabras) analizando un titular que afirma una relación causal (real o inventado, p. ej.: \"Quien lee más gana más\", \"Los perros hacen más feliz a la gente\"): explica por qué puede ser solo correlación, propón causalidad inversa y un factor de confusión, y reescribe el titular con honradez. Usa al menos ocho expresiones de la lección.",
   en="Write a paragraph (about 150 words) analysing a headline claiming a causal relationship (real or invented, e.g. \"Reading more makes you earn more\", \"Dogs make people happier\"): explain why it may only be a correlation, suggest reverse causation and a confounder, and rewrite the headline honestly. Use at least eight expressions from the lesson."),
  min=150, usar=["headline", "correlation, not necessarily a cause", "It could be the other way round", "A third factor might explain both", "control for", "associated with", "mechanism", "observational study"],
  modelo="A popular news website recently published the headline \"Playing a musical instrument makes children better at maths\". The article was based on an observational study of 3,000 schoolchildren in São Paulo, which found that those who played an instrument had higher maths scores. However, that's a correlation, not necessarily a cause. It could be the other way round: children who are already good at maths may find it easier to read music and stay in music classes. A third factor might explain both. Families with higher incomes can afford private music lessons and also tend to provide more support with homework. The researchers say they tried to control for family income, but they didn't have information about parents' education. As for the proposed mechanism, the article mentions that music involves counting and patterns, but the study itself didn't test this. A more honest headline would be: \"Playing an instrument associated with better maths scores, but the reasons are unclear\".",
  dicas=dict(pt="A popular news website recently published the headline \"…\" · The article was based on an observational study of…, which found that… · However, that's a correlation, not necessarily a cause · It could be the other way round: … · A third factor might explain both. … · The researchers say they tried to control for…, but… · As for the proposed mechanism, … · A more honest headline would be: \"… associated with…\"", es="A popular news website recently published the headline \"…\" · The article was based on an observational study of…, which found that… · However, that's a correlation, not necessarily a cause · It could be the other way round: … · A third factor might explain both. … · The researchers say they tried to control for…, but… · As for the proposed mechanism, … · A more honest headline would be: \"… associated with…\"", en="A popular news website recently published the headline \"…\" · The article was based on an observational study of…, which found that… · However, that's a correlation, not necessarily a cause · It could be the other way round: … · A third factor might explain both. … · The researchers say they tried to control for…, but… · As for the proposed mechanism, … · A more honest headline would be: \"… associated with…\""),
 ),
 ex=[
  ["Look at this ___.", "headline", ["headline", "hairline", "headland"]],
  ["On the wall behind the ___.", "counter", ["counter", "encounter", "cantor"]],
  ["It's an ___ study.", "observational", ["observational", "obligational", "operational"]],
  ["The coffee study found a ___ between cups and lifespan.", "correlation", ["correlation", "corporation", "correction"]],
  ["It could be the other way ___.", "round", ["round", "around's", "ground"]],
  ["A third ___ might explain both.", "factor", ["factor", "fracture", "faction"]],
  ["Social contact is ___ with better health.", "associated", ["associated", "assimilated", "assassinated"]],
  ["The researchers ___ for several confounders.", "adjusted", ["adjusted", "adapted", "admitted"]],
  ["The ___ remained, but weaker.", "association", ["association", "assumption", "assertion"]],
  ["What's the proposed ___?", "mechanism", ["mechanism", "mechanic", "mesmerism"]],
  ["Compounds might reduce ___.", "inflammation", ["inflammation", "information", "inflation"]],
  ["A ___ correlation.", "spurious", ["spurious", "spacious", "serious"]],
 ],
 ex2=[
  ["Correlation does not ___ causation.", "imply", ["imply", "employ", "apply"]],
  ["Related purely by ___.", "coincidence", ["coincidence", "coexistence", "confidence"]],
  ["To strengthen causal ___.", "inferences", ["inferences", "interferences", "inheritances"]],
  ["A ___ relationship.", "dose-response", ["dose-response", "close-response", "dose-reaction's"]],
  ["Biological ___.", "plausibility", ["plausibility", "possibility's", "palatability"]],
  ["False, not genuine: ___.", "spurious", ["spurious", "spurring", "sparse"]],
  ["A variable that distorts a relationship: a ___.", "confounder", ["confounder", "cofounder", "conformer"]],
  ["Take into account statistically: adjust ___.", "for", ["for", "to", "with"]],
 ],
 falar=[
  ["I'm putting it on the wall.", "Vou colocar na parede.", "Lo voy a colgar en la pared."],
  ["Before you do, let's read the study.", "Antes disso, vamos ler o estudo.", "Antes de hacerlo, leamos el estudio."],
  ["That's a correlation, not necessarily a cause.", "Isso é uma correlação, não necessariamente uma causa.", "Eso es una correlación, no necesariamente una causa."],
  ["It could be the other way round.", "Pode ser o contrário.", "Podría ser al revés."],
  ["A third factor might explain both.", "Um terceiro fator pode explicar os dois.", "Un tercer factor podría explicar ambas cosas."],
  ["The association remained, but weaker.", "A associação permaneceu, mas mais fraca.", "La asociación se mantuvo, pero más débil."],
  ["What's the proposed mechanism?", "Qual é o mecanismo proposto?", "¿Cuál es el mecanismo propuesto?"],
  ["The headline simply ignored that sentence.", "A manchete simplesmente ignorou essa frase.", "El titular simplemente ignoró esa frase."],
  ["Honest, and good for business.", "Honesto, e bom para os negócios.", "Honrado, y bueno para el negocio."],
  ["Storks don't bring babies.", "Cegonhas não trazem bebês.", "Las cigüeñas no traen bebés."],
 ],
 trans=[
  ["neg", "The study proves that coffee causes long life.", ["The study doesn't prove that coffee causes long life.", "The study does not prove that coffee causes long life."]],
  ["perg", "The researchers adjusted for smoking.", ["Did the researchers adjust for smoking?"]],
  ["sujeito", "The confounder affects the result.", ["The confounders affect the result."], "The confounders"],
  ["corrigir", "Coffee drinking is associated to longer life.", ["Coffee drinking is associated with longer life."]],
  ["corrigir", "Did they control of age?", ["Did they control for age?"]],
  ["corrigir", "Poor health could lead to less coffee, not the other way.", ["Poor health could lead to less coffee, not the other way round.", "Poor health could lead to less coffee, not the other way around."]],
  ["corrigir", "The study cannot establish cause and the effect.", ["The study cannot establish cause and effect."]],
  ["completar", "(…a parede atrás do balcão) …the wall behind the ___", ["counter"]],
  ["completar", "(…o número de cegonhas) …the number of ___", ["storks"]],
  ["completar", "(…o cartaz da Begoña) …Begoña's ___", ["sign"]],
 ],
))

L.append(dict(
 id=2005, tit="What could have gone wrong? Limitations and bias", pt="Limitações e vieses: vocabulário (a limitation, bias, selection bias, self-reported data, recall bias, a small sample, generalisability, publication bias, a conflict of interest, funding, replication, to overstate, to acknowledge, a caveat, a blind spot) e como discutir limitações com equilíbrio (One limitation is that… · The findings may not generalise to… · The authors acknowledge that… · It's worth bearing in mind that… · That doesn't invalidate the study, but…) — o Raj lê em voz alta as limitações do seu próprio artigo", es="Limitaciones y sesgos: vocabulario (a limitation, bias, selection bias, self-reported data, recall bias, a small sample, generalisability, publication bias, a conflict of interest, funding, replication, to overstate, to acknowledge, a caveat, a blind spot) y cómo debatir las limitaciones con equilibrio (One limitation is that… · The findings may not generalise to… · The authors acknowledge that… · It's worth bearing in mind that… · That doesn't invalidate the study, but…): Raj lee en voz alta las limitaciones de su propio artículo", en="Limitations and bias: vocabulary (a limitation, bias, selection bias, self-reported data, recall bias, a small sample, generalisability, publication bias, a conflict of interest, funding, replication, to overstate, to acknowledge, a caveat, a blind spot) and how to discuss limitations in a balanced way (One limitation is that… · The findings may not generalise to… · The authors acknowledge that… · It's worth bearing in mind that… · That doesn't invalidate the study, but…) — Raj reads aloud the limitations of his own paper",
 cenas=[dict(pt="As fraquezas do artigo", es="Los puntos débiles del artículo", en="The paper's weaknesses"), dict(pt="Quem pagou?", es="¿Quién pagó?", en="Who paid?")],
 dlg=[
  ["Raj", "Today I'm going to do something uncomfortable: read you the limitations section of my own paper. Every honest study has one.", "Hoje vou fazer algo desconfortável: ler para vocês a seção de limitações do meu próprio artigo. Todo estudo honesto tem uma.", "Hoy voy a hacer algo incómodo: leeros la sección de limitaciones de mi propio artículo. Todo estudio honrado tiene una."],
  ["Raj", "\"One limitation is that villages were not randomly selected. Project developers helped us identify sites, which may have introduced selection bias: they may have pointed us towards their more successful projects.\"", "\"Uma limitação é que as aldeias não foram selecionadas aleatoriamente. Os promotores dos projetos nos ajudaram a identificar os locais, o que pode ter introduzido um viés de seleção: eles podem ter nos indicado seus projetos mais bem-sucedidos.\"", "\"Una limitación es que los pueblos no se seleccionaron al azar. Los promotores de los proyectos nos ayudaron a identificar los emplazamientos, lo que puede haber introducido un sesgo de selección: quizá nos orientaron hacia sus proyectos con más éxito\"."],
  ["Gorka", "That's a serious one. If the companies chose the villages, the results might look better than reality.", "Essa é séria. Se as empresas escolheram as aldeias, os resultados podem parecer melhores do que a realidade.", "Esa es seria. Si las empresas eligieron los pueblos, los resultados podrían parecer mejores de lo que son."],
  ["Raj", "\"Second, support was measured through self-reported data. Residents may have overstated their support when speaking to researchers.\" People like to seem reasonable.", "\"Segundo, o apoio foi medido por dados autodeclarados. Os moradores podem ter exagerado o apoio ao falar com os pesquisadores.\" As pessoas gostam de parecer razoáveis.", "\"En segundo lugar, el apoyo se midió mediante datos autodeclarados. Puede que los vecinos exageraran su apoyo al hablar con los investigadores\". A la gente le gusta parecer razonable."],
  ["Lucía", "And people's memories change. If you ask whether they were consulted five years ago, they might not remember accurately. That's recall bias.", "E as memórias das pessoas mudam. Se você pergunta se foram consultadas há cinco anos, talvez não lembrem com precisão. Isso é viés de memória.", "Y los recuerdos cambian. Si preguntas a alguien si le consultaron hace cinco años, puede que no lo recuerde bien. Eso es el sesgo de recuerdo."],
  ["Raj", "\"Third, the findings may not generalise to larger projects or to countries with different planning systems.\" Twenty-four villages in two countries is a start, not the whole world.", "\"Terceiro, os resultados podem não se generalizar para projetos maiores ou para países com sistemas de planejamento diferentes.\" Vinte e quatro aldeias em dois países é um começo, não o mundo inteiro.", "\"En tercer lugar, los resultados podrían no ser generalizables a proyectos más grandes ni a países con sistemas de planificación distintos\". Veinticuatro pueblos en dos países son un comienzo, no el mundo entero."],
  ["Amaia", "And who funded the study? It's worth bearing in mind that funding can create a conflict of interest.", "E quem financiou o estudo? Vale ter em mente que o financiamento pode criar um conflito de interesse.", "¿Y quién financió el estudio? Conviene tener en cuenta que la financiación puede crear un conflicto de intereses."],
  ["Raj", "A public research council, and the paper declares that no energy company paid for it. But one co-author has advised a renewable energy association, and that's declared too.", "Um conselho público de pesquisa, e o artigo declara que nenhuma empresa de energia pagou por ele. Mas um dos coautores já assessorou uma associação de energias renováveis, e isso também está declarado.", "Un consejo público de investigación, y el artículo declara que ninguna empresa energética lo pagó. Pero uno de los coautores ha asesorado a una asociación de energías renovables, y eso también está declarado."],
 ],
 cena2=[
  ["Pau", "After all that, should we still believe your main finding?", "Depois de tudo isso, ainda devemos acreditar na sua principal descoberta?", "Después de todo eso, ¿seguimos creyéndonos tu hallazgo principal?"],
  ["Raj", "With caveats. That doesn't invalidate the study, but it means the twenty-point difference is probably an upper estimate. The direction is likely right; the size is uncertain.", "Com ressalvas. Isso não invalida o estudo, mas significa que a diferença de vinte pontos é provavelmente uma estimativa máxima. A direção provavelmente está certa; o tamanho é incerto.", "Con matices. Eso no invalida el estudio, pero significa que la diferencia de veinte puntos es probablemente una estimación al alza. La dirección probablemente es correcta; el tamaño es incierto."],
  ["Mr Callan", "That is the most trustworthy sentence a researcher can say.", "Essa é a frase mais confiável que um pesquisador pode dizer.", "Es la frase más fiable que puede decir un investigador."],
  ["Mrs Goñi", "My late husband also had limitations. He acknowledged none of them. You're a better scientist than he was a husband.", "Meu falecido marido também tinha limitações. Não reconheceu nenhuma. Você é um cientista melhor do que ele foi marido.", "Mi difunto marido también tenía limitaciones. No reconoció ninguna. Eres mejor científico de lo que él fue marido."],
 ],
 voc=[
  ["uncomfortable", "desconfortável", "incómodo", "not pleasant"],
  ["limitation", "limitação", "limitación", "a weakness of a study"],
  ["randomly selected", "selecionado aleatoriamente", "seleccionado al azar", "chosen by chance"],
  ["developer", "promotor (de projetos)", "promotor", "a company that develops projects"],
  ["selection bias", "viés de seleção", "sesgo de selección", "distortion caused by how participants are chosen"],
  ["self-reported", "autodeclarado", "autodeclarado", "reported by participants themselves"],
  ["overstate", "exagerar", "exagerar", "say something is greater than it is"],
  ["recall bias", "viés de memória", "sesgo de recuerdo", "distortion caused by inaccurate memories"],
  ["generalise", "generalizar", "generalizar", "apply to a wider group"],
  ["fund", "financiar", "financiar", "pay for"],
  ["bear in mind", "ter em mente", "tener en cuenta", "remember and consider"],
  ["conflict of interest", "conflito de interesse", "conflicto de intereses", "a situation where interests may affect judgement"],
  ["caveat", "ressalva", "matiz, salvedad", "a warning or limitation"],
  ["invalidate", "invalidar", "invalidar", "show to be wrong"],
  ["upper estimate", "estimativa máxima", "estimación al alza", "the highest likely value"],
  ["acknowledge", "reconhecer", "reconocer", "accept that something is true"],
 ],
 gram=dict(
  pt="<b>Discutir limitações com equilíbrio</b><br>• <i>One limitation is that villages were not randomly selected.</i><br>• <i>The findings may not generalise to larger projects.</i><br>• <i>The authors acknowledge that support was self-reported.</i><br>• <i>It's worth bearing in mind that funding can create a conflict of interest.</i><br>• <i>That doesn't invalidate the study, but…</i>" + HR +
     "<b>Vieses comuns</b><br>• <i>selection bias</i> (como os participantes foram escolhidos) · <i>self-report / social desirability</i> (querer parecer bem) · <i>recall bias</i> (memória) · <i>publication bias</i> (resultados positivos publicados com mais frequência) · conflitos de interesse" + HR +
     "<b>may have + particípio (possibilidade no passado)</b><br>• <i>Residents may have overstated their support. · This may have introduced bias.</i>" + HR +
     "<b>Ordinais para listar</b><br>• <i>First, … Second, … Third, …</i>",
  es="<b>Debatir las limitaciones con equilibrio</b><br>• <i>One limitation is that villages were not randomly selected.</i><br>• <i>The findings may not generalise to larger projects.</i><br>• <i>The authors acknowledge that support was self-reported.</i><br>• <i>It's worth bearing in mind that funding can create a conflict of interest.</i><br>• <i>That doesn't invalidate the study, but…</i>" + HR +
     "<b>Sesgos habituales</b><br>• <i>selection bias</i> (cómo se eligen los participantes) · <i>self-report / social desirability</i> (querer quedar bien) · <i>recall bias</i> (memoria) · <i>publication bias</i> (se publican más los resultados positivos) · conflictos de intereses" + HR +
     "<b>may have + participio (posibilidad en el pasado)</b><br>• <i>Residents may have overstated their support. · This may have introduced bias.</i>" + HR +
     "<b>Ordinales para enumerar</b><br>• <i>First, … Second, … Third, …</i>",
  en="<i>One limitation is that… · The findings may not generalise to… · The authors acknowledge that… · It's worth bearing in mind that… · That doesn't invalidate the study, but…</i>" + HR +
     "selection bias · self-report · recall bias · publication bias · conflicts of interest" + HR +
     "<i>may have overstated</i>" + HR +
     "<i>First · Second · Third</i>",
 ),
 leitura=dict(
  tit="Every study has weaknesses",
  texto="No study is perfect. Every piece of research involves choices about whom to study, what to measure and how to analyse data, and each choice brings potential weaknesses. Recognising these limitations is not a sign of poor research; on the contrary, a clear and honest discussion of limitations is widely regarded as a mark of scientific integrity, and many journals require authors to include one.\n\nBias, in the scientific sense, refers to systematic error: a tendency for results to deviate from the truth in a particular direction, rather than random variation. Selection bias arises when the people or units studied differ systematically from the population of interest, for example when participants are volunteers who are healthier or more motivated than average. Information bias arises from errors in measurement. Self-reported data, collected through questionnaires or interviews, are vulnerable to social desirability bias, in which people give answers that present them favourably, and to recall bias, in which memories of past events are incomplete or distorted.\n\nGeneralisability, also called external validity, concerns whether findings from a particular study apply to other populations, places or times. Results from a small number of sites or from a specific cultural context may not hold elsewhere. Researchers often discuss which groups their conclusions can reasonably be extended to.\n\nSome biases operate at the level of science as a whole. Publication bias refers to the tendency for studies with positive or striking results to be published more often than studies finding no effect, which can distort the overall picture in a field. Conflicts of interest, including financial relationships with companies whose products are being studied, have been associated in several systematic reviews with conclusions more favourable to sponsors. Disclosure requirements, trial registration, in which studies are publicly registered before they begin, and the publication of all results regardless of outcome are among the reforms introduced to address these problems.\n\nReplication, repeating studies to see whether results hold, is another safeguard. Large-scale replication projects in psychology and other fields during the 2010s found that a substantial proportion of published findings could not be reproduced with the same strength, prompting wide discussion often described as a replication crisis and leading to changes in research practices.\n\nFor readers, the key lesson is balance. Limitations rarely make a study worthless, but they affect how confidently its conclusions can be applied.",
  perguntas=[
   ["How is a clear discussion of limitations regarded?", "as a mark of scientific integrity", ["as a mark of scientific integrity", "as a sign of poor research", "as unnecessary"]],
   ["What does bias mean in the scientific sense?", "systematic error in a particular direction", ["systematic error in a particular direction", "random variation", "a personal opinion"]],
   ["What is social desirability bias?", "people giving answers that present them favourably", ["people giving answers that present them favourably", "researchers choosing sites", "journals publishing positive results"]],
   ["What is publication bias?", "studies with positive results being published more often", ["studies with positive results being published more often", "studies being too long", "authors citing themselves"]],
   ["What did large replication projects in the 2010s find?", "Many findings could not be reproduced with the same strength.", ["Many findings could not be reproduced with the same strength.", "All findings were confirmed.", "Replication is impossible."]],
  ],
  glossario=[["deviate", "desviar-se", "desviarse", "move away from"], ["vulnerable", "vulnerável", "vulnerable", "easily affected"], ["external validity", "validade externa", "validez externa", "how far results apply elsewhere"], ["sponsor", "patrocinador", "patrocinador", "an organisation that pays for something"], ["safeguard", "salvaguarda", "salvaguarda", "a protection against harm"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um parágrafo (cerca de 150 palavras) discutindo as limitações de um estudo, pesquisa de opinião ou relatório que você leu (real ou imaginado): seleção da amostra, dados autodeclarados, generalização, financiamento — e diga se as limitações invalidam ou apenas qualificam as conclusões. Use pelo menos oito expressões da lição.",
   es="Escribe un párrafo (unas 150 palabras) debatiendo las limitaciones de un estudio, encuesta o informe que hayas leído (real o imaginario): selección de la muestra, datos autodeclarados, generalización, financiación; y di si las limitaciones invalidan o solo matizan las conclusiones. Usa al menos ocho expresiones de la lección.",
   en="Write a paragraph (about 150 words) discussing the limitations of a study, survey or report you have read (real or imagined): sample selection, self-reported data, generalisability, funding — and say whether the limitations invalidate or just qualify the conclusions. Use at least eight expressions from the lesson."),
  min=150, usar=["One limitation is that", "selection bias", "self-reported", "may have", "may not generalise to", "It's worth bearing in mind that", "conflict of interest", "That doesn't invalidate the study, but"],
  modelo="A recent survey reported that 85% of remote workers in Brazil feel more productive at home than in the office. The finding is interesting, but its limitations matter. One limitation is that the survey was conducted online and promoted by a company that sells home-office furniture, so participants chose themselves. This could easily introduce selection bias, since people who enjoy working from home were probably more likely to answer. Second, productivity was self-reported: workers may have overstated how efficient they are, and no one checked their actual output. Third, most respondents lived in São Paulo and Rio de Janeiro, so the results may not generalise to smaller cities or to jobs with less flexibility. It's worth bearing in mind that the sponsor has an obvious conflict of interest, although the report does declare its funding. That doesn't invalidate the study, but it means the 85% figure should be treated as an optimistic upper estimate rather than a reliable fact.",
  dicas=dict(pt="A recent survey reported that… · The finding is interesting, but its limitations matter · One limitation is that… · This could easily introduce selection bias, since… · Second, … was self-reported: … may have overstated… · Third, … so the results may not generalise to… · It's worth bearing in mind that… has an obvious conflict of interest, although… · That doesn't invalidate the study, but it means…", es="A recent survey reported that… · The finding is interesting, but its limitations matter · One limitation is that… · This could easily introduce selection bias, since… · Second, … was self-reported: … may have overstated… · Third, … so the results may not generalise to… · It's worth bearing in mind that… has an obvious conflict of interest, although… · That doesn't invalidate the study, but it means…", en="A recent survey reported that… · The finding is interesting, but its limitations matter · One limitation is that… · This could easily introduce selection bias, since… · Second, … was self-reported: … may have overstated… · Third, … so the results may not generalise to… · It's worth bearing in mind that… has an obvious conflict of interest, although… · That doesn't invalidate the study, but it means…"),
 ),
 ex=[
  ["Something ___: read my own limitations.", "uncomfortable", ["uncomfortable", "unconformable", "uncontrollable"]],
  ["Villages were not ___ selected.", "randomly", ["randomly", "rapidly", "roughly"]],
  ["Project ___ helped us identify sites.", "developers", ["developers", "envelopes", "deliverers"]],
  ["That may have introduced selection ___.", "bias", ["bias", "basis", "bass"]],
  ["Support was measured through ___ data.", "self-reported", ["self-reported", "self-respected", "self-repeated"]],
  ["Residents may have ___ their support.", "overstated", ["overstated", "overstayed", "overrated's"]],
  ["That's ___ bias.", "recall", ["recall", "recoil", "regal"]],
  ["The findings may not ___ to larger projects.", "generalise", ["generalise", "generate", "gentrify"]],
  ["It's worth ___ in mind.", "bearing", ["bearing", "baring", "barring"]],
  ["With ___.", "caveats", ["caveats", "cravats", "caverns"]],
  ["That doesn't ___ the study.", "invalidate", ["invalidate", "invigorate", "validate"]],
  ["He ___ none of them.", "acknowledged", ["acknowledged", "accommodated", "abridged"]],
 ],
 ex2=[
  ["Results ___ from the truth.", "deviate", ["deviate", "devote", "derive"]],
  ["Self-reports are ___ to bias.", "vulnerable", ["vulnerable", "venerable", "valuable"]],
  ["External ___.", "validity", ["validity", "vanity", "velocity"]],
  ["Conclusions favourable to ___.", "sponsors", ["sponsors", "spinners", "sponges"]],
  ["Replication is another ___.", "safeguard", ["safeguard", "safekeeping", "safe bet"]],
  ["A warning or limitation: a ___.", "caveat", ["caveat", "cavity", "caviar"]],
  ["Say something is greater than it is: ___.", "overstate", ["overstate", "overtake", "overtime"]],
  ["Apply to a wider group: ___.", "generalise", ["generalise", "genuflect", "genealogise"]],
 ],
 falar=[
  ["Every honest study has one.", "Todo estudo honesto tem uma.", "Todo estudio honrado tiene una."],
  ["That's a serious one.", "Essa é séria.", "Esa es seria."],
  ["People like to seem reasonable.", "As pessoas gostam de parecer razoáveis.", "A la gente le gusta parecer razonable."],
  ["People's memories change.", "As memórias das pessoas mudam.", "Los recuerdos cambian."],
  ["It's a start, not the whole world.", "É um começo, não o mundo inteiro.", "Es un comienzo, no el mundo entero."],
  ["Who funded the study?", "Quem financiou o estudo?", "¿Quién financió el estudio?"],
  ["That's declared too.", "Isso também está declarado.", "Eso también está declarado."],
  ["With caveats.", "Com ressalvas.", "Con matices."],
  ["The direction is likely right; the size is uncertain.", "A direção provavelmente está certa; o tamanho é incerto.", "La dirección probablemente es correcta; el tamaño es incierto."],
  ["You're a better scientist than he was a husband.", "Você é um cientista melhor do que ele foi marido.", "Eres mejor científico de lo que él fue marido."],
 ],
 trans=[
  ["neg", "The villages were randomly selected.", ["The villages weren't randomly selected.", "The villages were not randomly selected."]],
  ["perg", "The paper declares its funding.", ["Does the paper declare its funding?"]],
  ["sujeito", "The limitation is serious.", ["The limitations are serious."], "The limitations"],
  ["corrigir", "Residents may have overstate their support.", ["Residents may have overstated their support."]],
  ["corrigir", "The findings may not generalise for larger projects.", ["The findings may not generalise to larger projects."]],
  ["corrigir", "It's worth to bear in mind that funding matters.", ["It's worth bearing in mind that funding matters."]],
  ["corrigir", "That doesn't invalidates the study.", ["That doesn't invalidate the study."]],
  ["completar", "(…a seção de limitações) …the limitations ___", ["section"]],
  ["completar", "(…o conselho público de pesquisa) …the public research ___", ["council"]],
  ["completar", "(…o falecido marido da Mrs Goñi) …Mrs Goñi's late ___", ["husband"]],
 ],
))

ES = {
 "…o artigo do Raj": "…el artículo de Raj",
 "…as vinte e quatro aldeias": "…los veinticuatro pueblos",
 "…o professor de Galway": "…el profesor de Galway",
 "…o serviço regional de mediação": "…el servicio foral de mediación",
 "…os casos na Escócia": "…los casos de Escocia",
 "…o empréstimo entre bibliotecas": "…el préstamo interbibliotecario",
 "…o pão local na entrada": "…el pan local en la entrada",
 "…o caixa da loja": "…la caja de la tienda",
 "…os bolos da mãe da Mrs Goñi": "…los bizcochos de la madre de Mrs Goñi",
 "…a parede atrás do balcão": "…la pared detrás de la barra",
 "…o número de cegonhas": "…el número de cigüeñas",
 "…o cartaz da Begoña": "…el cartel de Begoña",
 "…a seção de limitações": "…la sección de limitaciones",
 "…o conselho público de pesquisa": "…el consejo público de investigación",
 "…o falecido marido da Mrs Goñi": "…el difunto marido de Mrs Goñi",
}

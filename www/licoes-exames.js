// Evans Languages — Francês, trilha DELF · DALF · TCF · TEF (lições 121–130)
// Formato: dlg = [personagem, francês, português, espanhol] · voc = [francês, português, espanhol] · ex = [frase com ___, resposta, [opções]]
// Made by Evangelista PS
window.LICOES = window.LICOES || [];
window.LICOES.push(
{
  id: 121, fr: "Quel examen choisir ?", pt: "DELF, DALF, TCF ou TEF: qual prova fazer?", es: "DELF, DALF, TCF o TEF: ¿qué examen hacer?",
  dlg: [
    ["Lucas", "Bonjour, madame. Je dois prouver mon niveau de français, mais je ne sais pas quel examen passer.", "Bom dia, senhora. Preciso comprovar meu nível de francês, mas não sei que prova fazer.", "Buenos días, señora. Tengo que demostrar mi nivel de francés, pero no sé qué examen hacer."],
    ["Conseillère", "Tout dépend de votre projet. C'est pour des études, pour le travail ou pour l'immigration ?", "Tudo depende do seu projeto. É para estudar, para trabalhar ou para imigrar?", "Todo depende de tu proyecto. ¿Es para estudiar, para trabajar o para emigrar?"],
    ["Lucas", "Je voudrais m'inscrire dans une université en France, et peut-être vivre au Canada plus tard.", "Eu queria me matricular numa universidade na França e, talvez, morar no Canadá depois.", "Quisiera matricularme en una universidad en Francia y, quizás, vivir en Canadá más adelante."],
    ["Conseillère", "Alors, il y a deux familles. Le DELF et le DALF sont des diplômes : on les obtient une fois, et ils sont valables à vie.", "Então, há duas famílias. O DELF e o DALF são diplomas: você obtém uma vez, e eles valem para a vida toda.", "Entonces hay dos familias. El DELF y el DALF son diplomas: se obtienen una vez y son válidos de por vida."],
    ["Lucas", "Et le TCF et le TEF ?", "E o TCF e o TEF?", "¿Y el TCF y el TEF?"],
    ["Conseillère", "Ce sont des tests. Ils donnent un niveau, de A1 à C2, mais les résultats sont valables deux ans seulement.", "São testes. Eles dão um nível, do A1 ao C2, mas os resultados valem só dois anos.", "Son pruebas. Dan un nivel, del A1 al C2, pero los resultados solo son válidos dos años."],
    ["Lucas", "On peut échouer à un test ?", "Dá para ser reprovado num teste?", "¿Se puede suspender una prueba?"],
    ["Conseillère", "Non, au TCF et au TEF, on ne réussit pas et on n'échoue pas : on obtient un score. Au DELF, en revanche, il faut 50 points sur 100.", "Não. No TCF e no TEF ninguém passa nem reprova: você recebe uma nota. Já no DELF é preciso fazer 50 pontos de 100.", "No. En el TCF y el TEF no se aprueba ni se suspende: se obtiene una puntuación. En el DELF, en cambio, hacen falta 50 puntos de 100."],
    ["Lucas", "Pour le Canada, lequel est accepté ?", "Para o Canadá, qual é aceito?", "Para Canadá, ¿cuál se acepta?"],
    ["Conseillère", "Pour l'immigration au Canada, ce sont le TCF Canada et le TEF Canada. Vérifiez toujours les exigences avant de vous inscrire.", "Para imigrar para o Canadá, são o TCF Canada e o TEF Canada. Sempre confira as exigências antes de se inscrever.", "Para emigrar a Canadá, son el TCF Canada y el TEF Canada. Comprueba siempre los requisitos antes de inscribirte."]
  ],
  voc: [
    ["passer un examen", "fazer uma prova", "hacer un examen"],
    ["réussir un examen", "passar numa prova", "aprobar un examen"],
    ["échouer (à un examen)", "ser reprovado", "suspender (un examen)"],
    ["un diplôme", "um diploma", "un diploma"],
    ["un test", "um teste", "una prueba"],
    ["valable à vie", "válido para a vida toda", "válido de por vida"],
    ["valable deux ans", "válido por dois anos", "válido durante dos años"],
    ["s'inscrire (à un examen)", "inscrever-se (numa prova)", "inscribirse (en un examen)"],
    ["un centre d'examen", "um centro de provas", "un centro examinador"],
    ["une épreuve", "uma prova (uma das partes)", "una prueba (una de las partes)"],
    ["une note", "uma nota", "una nota"],
    ["un score", "uma pontuação", "una puntuación"],
    ["une exigence", "uma exigência", "un requisito"],
    ["une attestation", "um atestado / certificado de resultado", "un certificado de resultados"],
    ["la naturalisation", "a naturalização", "la naturalización"],
    ["un niveau du CECRL", "um nível do Quadro Europeu", "un nivel del MCER"]
  ],
  gram: {
    pt: "<b>Duas famílias de provas</b><br><b>Diplomas — DELF e DALF</b> (Ministério da Educação da França, aplicados pela France Éducation international)<br>• Um diploma por nível: DELF A1, A2, B1, B2 · DALF C1, C2<br>• 4 provas de 25 pontos cada; para obter o diploma: <b>50/100</b> e no mínimo <b>5/25 em cada prova</b> (abaixo disso, reprova)<br>• <b>Válidos para a vida toda</b><hr class=\"gram-sep\"><b>Testes — TCF e TEF</b><br>• <b>TCF</b> (France Éducation international) e <b>TEF</b> (CCI Paris Île-de-France, “Le français des affaires”)<br>• Não existe aprovação: você recebe uma <b>pontuação</b> que vira um nível do A1 ao C2<br>• Resultados válidos por <b>2 anos</b><br>• Versões para cada objetivo: TCF tout public, TCF para a DAP (universidades), TCF IRN e TEF IRN (residência e nacionalidade francesa), TCF Canada e TEF Canada (imigração para o Canadá)<hr class=\"gram-sep\"><b>Qual escolher?</b><br>• Quer um título para o currículo, que não vence: <b>DELF/DALF</b><br>• Universidade francesa (DAP): <b>TCF</b> com a prova escrita, ou DELF B2/DALF<br>• Imigração para o Canadá: <b>TCF Canada</b> ou <b>TEF Canada</b><br>• Na França, desde 1º de janeiro de 2026 cada pedido de residência ou de nacionalidade exige um nível mínimo de francês (A2, B1 ou B2, conforme o pedido)<br><br><b>Para falar das provas em francês</b><br>• <i><b>passer</b> un examen</i> = fazer a prova (cuidado: não quer dizer “passar”!)<br>• <i><b>réussir</b> un examen</i> = passar, ser aprovado · <i><b>échouer</b> à un examen</i> = ser reprovado<br><br><b>Dica:</b> as regras mudam de tempos em tempos. Confira sempre no site oficial da prova e do órgão que vai receber o seu resultado.",
    es: "<b>Dos familias de exámenes</b><br><b>Diplomas — DELF y DALF</b> (Ministerio de Educación de Francia, aplicados por France Éducation international)<br>• Un diploma por nivel: DELF A1, A2, B1, B2 · DALF C1, C2<br>• 4 pruebas de 25 puntos cada una; para obtener el diploma: <b>50/100</b> y como mínimo <b>5/25 en cada prueba</b> (por debajo, se suspende)<br>• <b>Válidos de por vida</b><hr class=\"gram-sep\"><b>Pruebas de nivel — TCF y TEF</b><br>• <b>TCF</b> (France Éducation international) y <b>TEF</b> (CCI Paris Île-de-France, «Le français des affaires»)<br>• No se aprueba ni se suspende: se obtiene una <b>puntuación</b> que se convierte en un nivel del A1 al C2<br>• Resultados válidos <b>2 años</b><br>• Versiones para cada objetivo: TCF tout public, TCF para la DAP (universidades), TCF IRN y TEF IRN (residencia y nacionalidad francesa), TCF Canada y TEF Canada (inmigración a Canadá)<hr class=\"gram-sep\"><b>¿Cuál elegir?</b><br>• Quieres un título para el currículum que no caduca: <b>DELF/DALF</b><br>• Universidad francesa (DAP): <b>TCF</b> con la prueba escrita, o DELF B2/DALF<br>• Inmigración a Canadá: <b>TCF Canada</b> o <b>TEF Canada</b><br>• En Francia, desde el 1 de enero de 2026 cada solicitud de residencia o de nacionalidad exige un nivel mínimo de francés (A2, B1 o B2, según la solicitud)<br><br><b>Para hablar de los exámenes en francés</b><br>• <i><b>passer</b> un examen</i> = hacer el examen (¡ojo: no significa «aprobar»!)<br>• <i><b>réussir</b> un examen</i> = aprobar · <i><b>échouer</b> à un examen</i> = suspender<br><br><b>Consejo:</b> las normas cambian de vez en cuando. Comprueba siempre en la web oficial del examen y del organismo que va a recibir tu resultado."
  },
  ex: [
    ["Je vais ___ le DELF B2 en juin. (fazer / hacer)", "passer", ["passer", "réussir", "faire"]],
    ["Bravo ! Tu as ___ ton examen ! (passou / aprobaste)", "réussi", ["réussi", "passé", "échoué"]],
    ["Le DELF est un diplôme valable ___.", "à vie", ["à vie", "deux ans", "un an"]],
    ["Les résultats du TCF sont valables ___.", "deux ans", ["deux ans", "à vie", "dix ans"]],
    ["Au DELF, il faut au minimum ___ points sur 100.", "50", ["50", "60", "70"]],
    ["Une note inférieure à 5 sur 25 dans une épreuve est ___.", "éliminatoire", ["éliminatoire", "excellente", "facultative"]],
    ["Pour immigrer au Canada, on passe le TCF Canada ou le ___ Canada.", "TEF", ["TEF", "DELF", "DALF"]],
    ["Le DALF correspond aux niveaux ___.", "C1 et C2", ["C1 et C2", "A1 et A2", "B1 et B2"]],
    ["Au TCF, on ne réussit pas et on n'échoue pas : on obtient un ___.", "score", ["score", "diplôme", "prix"]],
    ["Je dois m'___ avant la date limite.", "inscrire", ["inscrire", "échouer", "obtenir"]]
  ]
},
{
  id: 122, fr: "DELF B1 : parler de soi et donner son avis", pt: "DELF B1: o formato e a prova oral", es: "DELF B1: el formato y la prueba oral",
  dlg: [
    ["Examinatrice", "Bonjour, asseyez-vous. Nous allons commencer par l'entretien dirigé. Parlez-moi un peu de vous.", "Bom dia, sente-se. Vamos começar pela entrevista dirigida. Fale um pouco sobre você.", "Buenos días, siéntese. Vamos a empezar por la entrevista dirigida. Hábleme un poco de usted."],
    ["Candidate", "Je m'appelle Ana, j'ai vingt-six ans et je suis infirmière à São Paulo.", "Eu me chamo Ana, tenho vinte e seis anos e sou enfermeira em São Paulo.", "Me llamo Ana, tengo veintiséis años y soy enfermera en São Paulo."],
    ["Examinatrice", "Pourquoi est-ce que vous apprenez le français ?", "Por que você está aprendendo francês?", "¿Por qué aprende francés?"],
    ["Candidate", "Parce que j'aimerais travailler dans un hôpital à Montréal. J'ai déjà commencé à me renseigner.", "Porque eu gostaria de trabalhar num hospital em Montreal. Já comecei a me informar.", "Porque me gustaría trabajar en un hospital en Montreal. Ya he empezado a informarme."],
    ["Examinatrice", "Très bien. Maintenant, l'exercice en interaction : vous voulez rendre un pantalon dans un magasin. Je suis le vendeur.", "Muito bem. Agora, o exercício de interação: você quer devolver uma calça numa loja. Eu sou o vendedor.", "Muy bien. Ahora, el ejercicio de interacción: quiere devolver un pantalón en una tienda. Yo soy el vendedor."],
    ["Candidate", "Bonjour, monsieur. J'ai acheté ce pantalon samedi, mais il est trop petit. Est-ce que je pourrais l'échanger ?", "Bom dia, senhor. Comprei esta calça no sábado, mas ela ficou pequena. Eu poderia trocá-la?", "Buenos días, señor. Compré este pantalón el sábado, pero me queda pequeño. ¿Podría cambiarlo?"],
    ["Examinatrice", "Parfait. Pour la dernière partie, lisez ce document et donnez votre point de vue.", "Perfeito. Para a última parte, leia este documento e dê o seu ponto de vista.", "Perfecto. Para la última parte, lea este documento y dé su punto de vista."],
    ["Candidate", "Le texte parle du télétravail. À mon avis, c'est une bonne chose, mais il y a aussi des inconvénients.", "O texto fala do teletrabalho. Na minha opinião, é uma coisa boa, mas também tem desvantagens.", "El texto habla del teletrabajo. En mi opinión, es algo bueno, pero también tiene inconvenientes."],
    ["Candidate", "D'abord, on gagne du temps. Ensuite, on peut mieux s'organiser. Cependant, on se sent parfois seul.", "Primeiro, a gente ganha tempo. Depois, pode se organizar melhor. Porém, às vezes a gente se sente sozinho.", "Primero, se gana tiempo. Luego, uno puede organizarse mejor. Sin embargo, a veces uno se siente solo."],
    ["Examinatrice", "Merci, c'est terminé. Vous recevrez vos résultats dans quelques semaines.", "Obrigada, terminou. Você vai receber os resultados em algumas semanas.", "Gracias, hemos terminado. Recibirá sus resultados en unas semanas."]
  ],
  voc: [
    ["l'entretien dirigé", "a entrevista dirigida", "la entrevista dirigida"],
    ["l'exercice en interaction", "o exercício de interação (simulação)", "el ejercicio de interacción (simulación)"],
    ["exprimer un point de vue", "expressar um ponto de vista", "expresar un punto de vista"],
    ["un document déclencheur", "um documento de partida (que puxa o tema)", "un documento desencadenante"],
    ["à mon avis", "na minha opinião", "en mi opinión"],
    ["je pense que", "eu acho que", "creo que"],
    ["d'abord", "primeiro", "primero"],
    ["ensuite", "depois / em seguida", "luego / después"],
    ["enfin", "por fim", "por último"],
    ["cependant", "porém / no entanto", "sin embargo"],
    ["un avantage", "uma vantagem", "una ventaja"],
    ["un inconvénient", "uma desvantagem", "un inconveniente"],
    ["se renseigner", "informar-se", "informarse"],
    ["échanger (un article)", "trocar (um produto)", "cambiar (un artículo)"],
    ["le temps de préparation", "o tempo de preparação", "el tiempo de preparación"],
    ["un examinateur / une examinatrice", "um examinador / uma examinadora", "un examinador / una examinadora"]
  ],
  gram: {
    pt: "<b>O DELF B1 por dentro</b> (cada prova vale 25 pontos)<br>• <b>Compreensão oral</b>: 3 exercícios, cerca de 25 min<br>• <b>Compreensão escrita</b>: 2 exercícios, 45 min<br>• <b>Produção escrita</b>: 1 texto de <b>160 palavras no mínimo</b> (dar a sua opinião, contar uma experiência: carta, artigo, mensagem num fórum), 45 min<br>• <b>Produção oral</b>: cerca de 15 min, com 10 min de preparação só para a 3ª parte<hr class=\"gram-sep\"><b>As 3 partes da prova oral</b><br>1. <b>Entretien dirigé</b> (sem preparação): fale de você, dos seus estudos, do trabalho, dos seus projetos<br>2. <b>Exercice en interaction</b>: uma simulação do dia a dia — reclamar, negociar, convencer (o examinador faz o outro papel)<br>3. <b>Expression d'un point de vue</b>: você lê um documento curto, tira o tema e dá a sua opinião com exemplos<hr class=\"gram-sep\"><b>Ferramentas que o examinador quer ouvir no B1</b><br>• Opinião: <i>à mon avis, je pense que, je trouve que</i><br>• Organizar: <i>d'abord… ensuite… enfin</i><br>• Contrastar: <i>mais, cependant, par contre</i><br>• Pedir com educação: <i>est-ce que je pourrais…?</i> (condicional)<br>• Contar o passado: <i>passé composé</i> + <i>imparfait</i><br><br><b>Dica:</b> no exercício de interação, cumprimente, explique o problema, proponha uma solução e agradeça. Seja educado do começo ao fim — o tom adequado também conta ponto.",
    es: "<b>El DELF B1 por dentro</b> (cada prueba vale 25 puntos)<br>• <b>Comprensión oral</b>: 3 ejercicios, unos 25 min<br>• <b>Comprensión escrita</b>: 2 ejercicios, 45 min<br>• <b>Producción escrita</b>: 1 texto de <b>160 palabras como mínimo</b> (dar tu opinión, contar una experiencia: carta, artículo, mensaje en un foro), 45 min<br>• <b>Producción oral</b>: unos 15 min, con 10 min de preparación solo para la 3.ª parte<hr class=\"gram-sep\"><b>Las 3 partes de la prueba oral</b><br>1. <b>Entretien dirigé</b> (sin preparación): habla de ti, de tus estudios, del trabajo, de tus proyectos<br>2. <b>Exercice en interaction</b>: una simulación de la vida diaria — reclamar, negociar, convencer (el examinador hace el otro papel)<br>3. <b>Expression d'un point de vue</b>: lees un documento corto, sacas el tema y das tu opinión con ejemplos<hr class=\"gram-sep\"><b>Herramientas que el examinador quiere oír en el B1</b><br>• Opinión: <i>à mon avis, je pense que, je trouve que</i><br>• Ordenar: <i>d'abord… ensuite… enfin</i><br>• Contrastar: <i>mais, cependant, par contre</i><br>• Pedir con cortesía: <i>est-ce que je pourrais…?</i> (condicional)<br>• Contar el pasado: <i>passé composé</i> + <i>imparfait</i><br><br><b>Consejo:</b> en el ejercicio de interacción, saluda, explica el problema, propón una solución y da las gracias. Sé educado de principio a fin: el tono adecuado también suma puntos."
  },
  ex: [
    ["___, je voudrais vous parler de mon travail. (primeiro / primero)", "D'abord", ["D'abord", "Enfin", "Cependant"]],
    ["À mon ___, le télétravail est une bonne idée.", "avis", ["avis", "point", "pensée"]],
    ["Est-ce que je ___ échanger ce pantalon ?", "pourrais", ["pourrais", "pourrai", "peux pas"]],
    ["C'est pratique. ___, on se sent parfois seul. (porém / sin embargo)", "Cependant", ["Cependant", "D'abord", "Donc"]],
    ["Au DELF B1, la production écrite demande au minimum ___ mots.", "160", ["160", "250", "80"]],
    ["La première partie de l'oral s'appelle l'entretien ___.", "dirigé", ["dirigé", "libre", "écrit"]],
    ["Dans l'exercice en ___, l'examinateur joue un rôle.", "interaction", ["interaction", "synthèse", "dictée"]],
    ["Hier, j'___ un pantalon dans ce magasin.", "ai acheté", ["ai acheté", "achetais", "achèterai"]],
    ["Le télétravail a des avantages et des ___.", "inconvénients", ["inconvénients", "diplômes", "examens"]],
    ["Je ___ que c'est une bonne solution.", "pense", ["pense", "pensé", "penser"]]
  ]
},
{
  id: 123, fr: "DELF B2 : lire et écouter sans paniquer", pt: "DELF B2: as provas de compreensão", es: "DELF B2: las pruebas de comprensión",
  dlg: [
    ["Professeur", "Pour les épreuves de compréhension du DELF B2, la méthode compte autant que le niveau.", "Nas provas de compreensão do DELF B2, o método conta tanto quanto o nível.", "En las pruebas de comprensión del DELF B2, el método cuenta tanto como el nivel."],
    ["Mariana", "J'ai peur de ne pas tout comprendre à l'oral. Les documents vont vite.", "Tenho medo de não entender tudo na prova oral. Os áudios são rápidos.", "Me da miedo no entenderlo todo en la prueba oral. Los audios van rápido."],
    ["Professeur", "Vous n'avez pas besoin de tout comprendre. Lisez d'abord les questions : elles vous disent ce qu'il faut écouter.", "Você não precisa entender tudo. Leia primeiro as perguntas: elas dizem o que você tem de escutar.", "No necesitas entenderlo todo. Lee primero las preguntas: te dicen qué tienes que escuchar."],
    ["Mariana", "Et on entend les documents deux fois ?", "E a gente ouve os áudios duas vezes?", "¿Y se oyen los audios dos veces?"],
    ["Professeur", "Pas toujours. Certains documents courts ne passent qu'une seule fois. Il faut être concentrée dès le début.", "Nem sempre. Alguns áudios curtos tocam uma vez só. É preciso estar concentrada desde o começo.", "No siempre. Algunos audios cortos solo se ponen una vez. Hay que estar concentrada desde el principio."],
    ["Mariana", "Et pour la lecture ? Les textes sont longs…", "E a leitura? Os textos são longos…", "¿Y la lectura? Los textos son largos…"],
    ["Professeur", "Survolez le texte pour trouver le thème, puis cherchez les mots-clés des questions. Attention aux pièges : le texte utilise souvent des synonymes.", "Passe o olho no texto para achar o tema e depois procure as palavras-chave das perguntas. Cuidado com as armadilhas: o texto costuma usar sinônimos.", "Echa un vistazo al texto para encontrar el tema y luego busca las palabras clave de las preguntas. Cuidado con las trampas: el texto suele usar sinónimos."],
    ["Mariana", "Les questions sont à choix multiple ?", "As perguntas são de múltipla escolha?", "¿Las preguntas son de opción múltiple?"],
    ["Professeur", "Dans le nouveau format, oui, presque uniquement. Éliminez d'abord les réponses fausses, puis choisissez la meilleure.", "No formato novo, sim, quase só isso. Primeiro elimine as respostas erradas e depois escolha a melhor.", "En el nuevo formato, sí, casi solo eso. Primero elimina las respuestas falsas y luego elige la mejor."],
    ["Mariana", "D'accord. Je ne laisserai aucune question sans réponse !", "Combinado. Não vou deixar nenhuma pergunta sem resposta!", "De acuerdo. ¡No dejaré ninguna pregunta sin responder!"]
  ],
  voc: [
    ["la compréhension de l'oral", "a compreensão oral", "la comprensión oral"],
    ["la compréhension des écrits", "a compreensão escrita", "la comprensión escrita"],
    ["une écoute", "uma audição (cada vez que o áudio toca)", "una escucha"],
    ["un QCM (questionnaire à choix multiple)", "uma questão de múltipla escolha", "una pregunta de opción múltiple"],
    ["une consigne", "o enunciado / a instrução", "el enunciado / la consigna"],
    ["un mot-clé", "uma palavra-chave", "una palabra clave"],
    ["survoler un texte", "passar o olho num texto", "echar un vistazo a un texto"],
    ["repérer", "localizar / identificar", "localizar / identificar"],
    ["un piège", "uma armadilha / pegadinha", "una trampa"],
    ["un synonyme", "um sinônimo", "un sinónimo"],
    ["éliminer une réponse", "eliminar uma resposta", "eliminar una respuesta"],
    ["prendre des notes", "fazer anotações", "tomar apuntes"],
    ["le sens général", "o sentido geral", "el sentido general"],
    ["un texte argumentatif", "um texto argumentativo", "un texto argumentativo"],
    ["l'auteur prétend que", "o autor afirma que", "el autor afirma que"],
    ["sous-entendre", "dar a entender (sem dizer)", "dar a entender"]
  ],
  gram: {
    pt: "<b>As compreensões do DELF B2</b> (25 pontos cada)<br>• <b>Compreensão oral</b>: 2 exercícios, cerca de <b>30 min</b>. Áudios de até 8 minutos no total (entrevista, rádio, reportagem); alguns tocam <b>duas vezes</b>, outros <b>uma vez só</b><br>• <b>Compreensão escrita</b>: 2 exercícios, <b>1 hora</b>. Um texto informativo sobre a França ou o mundo francófono e um texto argumentativo<br>• Hoje existem dois formatos de compreensão em circulação; o novo é quase todo de <b>múltipla escolha (QCM)</b>. Nenhum formato favorece ou prejudica o candidato<hr class=\"gram-sep\"><b>Método em 4 passos</b><br>1. <b>Leia as perguntas antes</b> do áudio ou do texto e sublinhe as palavras-chave<br>2. <b>Sentido geral primeiro</b>: quem fala, sobre o quê, com que objetivo (informar, convencer, criticar)<br>3. <b>Procure sinônimos</b>, não as mesmas palavras: <i>augmenter</i> = <i>être en hausse</i>; <i>diminuer</i> = <i>être en baisse</i><br>4. <b>Elimine</b> as opções falsas e marque a melhor — <b>nunca deixe em branco</b><hr class=\"gram-sep\"><b>Palavras que mostram a opinião do autor</b><br>• Certeza: <i>il est évident que, sans aucun doute</i><br>• Dúvida: <i>il semble que, il est possible que</i> (+ subjuntivo)<br>• Crítica: <i>il est regrettable que, on peut déplorer</i><br>• Concessão: <i>certes… mais, bien que</i> (+ subjuntivo)<br><br><b>Dica:</b> treine com rádio em francês (RFI, France Info) ouvindo 3 minutos e resumindo em voz alta em uma frase.",
    es: "<b>Las comprensiones del DELF B2</b> (25 puntos cada una)<br>• <b>Comprensión oral</b>: 2 ejercicios, unos <b>30 min</b>. Audios de hasta 8 minutos en total (entrevista, radio, reportaje); algunos se oyen <b>dos veces</b> y otros <b>una sola vez</b><br>• <b>Comprensión escrita</b>: 2 ejercicios, <b>1 hora</b>. Un texto informativo sobre Francia o el mundo francófono y un texto argumentativo<br>• Hoy circulan dos formatos de comprensión; el nuevo es casi todo de <b>opción múltiple (QCM)</b>. Ningún formato favorece ni perjudica al candidato<hr class=\"gram-sep\"><b>Método en 4 pasos</b><br>1. <b>Lee las preguntas antes</b> del audio o del texto y subraya las palabras clave<br>2. <b>Primero el sentido general</b>: quién habla, de qué y con qué objetivo (informar, convencer, criticar)<br>3. <b>Busca sinónimos</b>, no las mismas palabras: <i>augmenter</i> = <i>être en hausse</i>; <i>diminuer</i> = <i>être en baisse</i><br>4. <b>Elimina</b> las opciones falsas y marca la mejor: <b>nunca dejes nada en blanco</b><hr class=\"gram-sep\"><b>Palabras que muestran la opinión del autor</b><br>• Certeza: <i>il est évident que, sans aucun doute</i><br>• Duda: <i>il semble que, il est possible que</i> (+ subjuntivo)<br>• Crítica: <i>il est regrettable que, on peut déplorer</i><br>• Concesión: <i>certes… mais, bien que</i> (+ subjuntivo)<br><br><b>Consejo:</b> practica con radio en francés (RFI, France Info): escucha 3 minutos y resume en voz alta en una frase."
  },
  ex: [
    ["Lisez d'abord les ___ avant d'écouter le document.", "questions", ["questions", "réponses", "notes"]],
    ["« Les prix augmentent » = « les prix sont en ___ ».", "hausse", ["hausse", "baisse", "panne"]],
    ["« Le chômage diminue » = « le chômage est en ___ ».", "baisse", ["baisse", "hausse", "colère"]],
    ["Au DELF B2, la compréhension des écrits dure ___.", "1 heure", ["1 heure", "30 minutes", "2 heures"]],
    ["Certains documents courts ne passent qu'une ___ fois.", "seule", ["seule", "deuxième", "autre"]],
    ["Il est possible que l'auteur ___ raison.", "ait", ["ait", "a", "aura"]],
    ["___, le projet coûte cher, mais il est utile. (é verdade que / es cierto que)", "Certes", ["Certes", "Ensuite", "Donc"]],
    ["Bien que le texte ___ long, il est clair.", "soit", ["soit", "est", "sera"]],
    ["Je ne laisserai ___ question sans réponse.", "aucune", ["aucune", "chaque", "toute"]],
    ["Dans un QCM, on ___ d'abord les réponses fausses.", "élimine", ["élimine", "écrit", "répète"]]
  ]
},
{
  id: 124, fr: "DELF B2 : écrire un texte argumenté", pt: "DELF B2: a produção escrita argumentativa", es: "DELF B2: la producción escrita argumentativa",
  dlg: [
    ["Professeur", "Le sujet de cette semaine : votre ville veut interdire les voitures dans le centre. Vous écrivez au maire.", "O tema desta semana: a sua cidade quer proibir os carros no centro. Você escreve ao prefeito.", "El tema de esta semana: tu ciudad quiere prohibir los coches en el centro. Escribes al alcalde."],
    ["Diego", "C'est une lettre formelle, alors. Je commence par « Monsieur le Maire » ?", "Então é uma carta formal. Começo com “Senhor Prefeito”?", "Entonces es una carta formal. ¿Empiezo con «Señor Alcalde»?"],
    ["Professeur", "Exactement. Et vous annoncez tout de suite votre position : vous êtes pour ou contre ?", "Exatamente. E você já anuncia a sua posição: você é a favor ou contra?", "Exacto. Y anuncias enseguida tu postura: ¿estás a favor o en contra?"],
    ["Diego", "Je suis plutôt pour, mais je voudrais proposer des solutions pour les commerçants.", "Sou mais a favor, mas queria propor soluções para os comerciantes.", "Estoy más bien a favor, pero quisiera proponer soluciones para los comerciantes."],
    ["Professeur", "Très bien. Un paragraphe par argument, avec un exemple concret à chaque fois.", "Muito bem. Um parágrafo por argumento, com um exemplo concreto em cada um.", "Muy bien. Un párrafo por argumento, con un ejemplo concreto en cada uno."],
    ["Diego", "Combien de mots faut-il écrire ?", "Quantas palavras é preciso escrever?", "¿Cuántas palabras hay que escribir?"],
    ["Professeur", "Deux cent cinquante au minimum. Si vous écrivez moins, vous perdez des points.", "No mínimo duzentas e cinquenta. Se escrever menos, perde pontos.", "Doscientas cincuenta como mínimo. Si escribes menos, pierdes puntos."],
    ["Diego", "Et pour relier les idées ? J'utilise toujours « et » et « mais »…", "E para ligar as ideias? Eu sempre uso “e” e “mas”…", "¿Y para unir las ideas? Siempre uso «y» y «pero»…"],
    ["Professeur", "Variez : « de plus », « en revanche », « par conséquent », « c'est pourquoi ». Les connecteurs font partie de la note.", "Varie: “além disso”, “por outro lado”, “consequentemente”, “é por isso que”. Os conectivos fazem parte da nota.", "Varía: «además», «en cambio», «por consiguiente», «por eso». Los conectores forman parte de la nota."],
    ["Diego", "Et je termine par « Veuillez agréer, Monsieur le Maire, l'expression de mes salutations distinguées ».", "E termino com a fórmula formal de despedida.", "Y termino con la fórmula formal de despedida."]
  ],
  voc: [
    ["la production écrite", "a produção escrita", "la producción escrita"],
    ["une lettre formelle", "uma carta formal", "una carta formal"],
    ["un article critique", "um artigo de opinião / crítica", "un artículo de opinión / crítica"],
    ["prendre position", "tomar posição", "tomar postura"],
    ["un argument", "um argumento", "un argumento"],
    ["un exemple concret", "um exemplo concreto", "un ejemplo concreto"],
    ["un connecteur logique", "um conectivo", "un conector"],
    ["de plus", "além disso", "además"],
    ["en revanche", "por outro lado / em compensação", "en cambio"],
    ["par conséquent", "consequentemente", "por consiguiente"],
    ["c'est pourquoi", "é por isso que", "por eso"],
    ["en conclusion", "em conclusão", "en conclusión"],
    ["un paragraphe", "um parágrafo", "un párrafo"],
    ["le destinataire", "o destinatário", "el destinatario"],
    ["une formule de politesse", "uma fórmula de cortesia", "una fórmula de cortesía"],
    ["interdire", "proibir", "prohibir"]
  ],
  gram: {
    pt: "<b>A produção escrita do DELF B2</b><br>• <b>1 texto de 250 palavras no mínimo</b>, em <b>1 hora</b>, valendo 25 pontos<br>• Tipo: <b>tomar posição com argumentos</b> — carta formal (a um prefeito, a um diretor, a um jornal), artigo crítico, contribuição para um debate num fórum<br>• O que conta: cumprir a tarefa (tema, tipo de texto, número de palavras), organização em parágrafos, conectivos, registro adequado, vocabulário e gramática do B2<hr class=\"gram-sep\"><b>Plano que funciona</b><br>1. <b>Introdução</b>: apresente o tema e anuncie a sua posição<br>2. <b>2 ou 3 argumentos</b>, um por parágrafo, cada um com um exemplo concreto<br>3. <b>Concessão</b>: reconheça um argumento contrário (<i>certes…, mais…</i>)<br>4. <b>Conclusão</b>: retome a posição e proponha uma solução<hr class=\"gram-sep\"><b>Conectivos para variar</b><br>• Somar: <i>de plus, en outre, par ailleurs</i><br>• Opor: <i>en revanche, toutefois, néanmoins</i><br>• Consequência: <i>par conséquent, c'est pourquoi, donc</i><br>• Causa: <i>car, en effet, étant donné que</i><br><br><b>Carta formal</b><br>• Abertura: <i>Monsieur le Maire, / Madame la Directrice,</i><br>• Fecho: <i>Veuillez agréer, Monsieur le Maire, l'expression de mes salutations distinguées.</i><br><br><b>Dica:</b> reserve 10 minutos para o plano e 10 para reler. Conte as palavras: abaixo de 250, você perde pontos.",
    es: "<b>La producción escrita del DELF B2</b><br>• <b>1 texto de 250 palabras como mínimo</b>, en <b>1 hora</b>, que vale 25 puntos<br>• Tipo: <b>tomar postura con argumentos</b> — carta formal (a un alcalde, a un director, a un periódico), artículo crítico, contribución a un debate en un foro<br>• Lo que cuenta: cumplir la tarea (tema, tipo de texto, número de palabras), organización en párrafos, conectores, registro adecuado, vocabulario y gramática de B2<hr class=\"gram-sep\"><b>Un plan que funciona</b><br>1. <b>Introducción</b>: presenta el tema y anuncia tu postura<br>2. <b>2 o 3 argumentos</b>, uno por párrafo, cada uno con un ejemplo concreto<br>3. <b>Concesión</b>: reconoce un argumento contrario (<i>certes…, mais…</i>)<br>4. <b>Conclusión</b>: retoma tu postura y propón una solución<hr class=\"gram-sep\"><b>Conectores para variar</b><br>• Añadir: <i>de plus, en outre, par ailleurs</i><br>• Oponer: <i>en revanche, toutefois, néanmoins</i><br>• Consecuencia: <i>par conséquent, c'est pourquoi, donc</i><br>• Causa: <i>car, en effet, étant donné que</i><br><br><b>Carta formal</b><br>• Saludo: <i>Monsieur le Maire, / Madame la Directrice,</i><br>• Despedida: <i>Veuillez agréer, Monsieur le Maire, l'expression de mes salutations distinguées.</i><br><br><b>Consejo:</b> reserva 10 minutos para el plan y 10 para releer. Cuenta las palabras: por debajo de 250, pierdes puntos."
  },
  ex: [
    ["La production écrite du DELF B2 demande au minimum ___ mots.", "250", ["250", "160", "500"]],
    ["Le centre-ville est pollué. ___, il faut limiter les voitures. (por isso / por eso)", "C'est pourquoi", ["C'est pourquoi", "En revanche", "Certes"]],
    ["Le projet est utile. ___, il coûte cher. (por outro lado / en cambio)", "En revanche", ["En revanche", "De plus", "Donc"]],
    ["Les rues seront plus calmes. ___, l'air sera plus propre. (além disso / además)", "De plus", ["De plus", "Toutefois", "Car"]],
    ["Je soutiens ce projet ___ il améliore la qualité de vie.", "car", ["car", "mais", "donc"]],
    ["___ Monsieur le Maire, l'expression de mes salutations distinguées.", "Veuillez agréer", ["Veuillez agréer", "Salut", "Bisous"]],
    ["Pour une lettre au maire, on commence par « Monsieur le ___ ».", "Maire", ["Maire", "Président", "Copain"]],
    ["___, cette mesure a des limites, mais elle est nécessaire.", "Certes", ["Certes", "Ensuite", "Car"]],
    ["Il faut écrire un paragraphe par ___.", "argument", ["argument", "phrase", "mot"]],
    ["La ville veut ___ les voitures dans le centre.", "interdire", ["interdire", "interdit", "interdisant"]]
  ]
},
{
  id: 125, fr: "DELF B2 : défendre son point de vue à l'oral", pt: "DELF B2: a prova oral", es: "DELF B2: la prueba oral",
  dlg: [
    ["Examinateur", "Vous avez eu trente minutes de préparation. Présentez-nous le document et votre point de vue.", "Você teve trinta minutos de preparação. Apresente o documento e o seu ponto de vista.", "Ha tenido treinta minutos de preparación. Preséntenos el documento y su punto de vista."],
    ["Camila", "Ce document est un article sur l'usage des écrans par les enfants. Il pose la question suivante : faut-il les limiter ?", "Este documento é um artigo sobre o uso de telas pelas crianças. Ele levanta a seguinte questão: é preciso limitar?", "Este documento es un artículo sobre el uso de pantallas por los niños. Plantea la siguiente pregunta: ¿hay que limitarlas?"],
    ["Camila", "Je vais d'abord présenter les risques, puis les avantages, avant de donner mon opinion.", "Primeiro vou apresentar os riscos, depois as vantagens, antes de dar a minha opinião.", "Primero voy a presentar los riesgos, luego las ventajas, antes de dar mi opinión."],
    ["Camila", "En conclusion, je suis favorable à une limite, à condition que les parents montrent l'exemple.", "Em conclusão, sou a favor de um limite, desde que os pais deem o exemplo.", "En conclusión, estoy a favor de un límite, siempre que los padres den ejemplo."],
    ["Examinateur", "Mais les écrans permettent aussi d'apprendre. Vous ne trouvez pas que limiter, c'est punir ?", "Mas as telas também ajudam a aprender. Você não acha que limitar é punir?", "Pero las pantallas también permiten aprender. ¿No cree que limitar es castigar?"],
    ["Camila", "Je comprends votre point de vue. Cependant, limiter ne veut pas dire interdire.", "Entendo o seu ponto de vista. Porém, limitar não quer dizer proibir.", "Entiendo su punto de vista. Sin embargo, limitar no significa prohibir."],
    ["Examinateur", "Et si un enfant utilise l'écran pour ses devoirs ?", "E se uma criança usa a tela para fazer a lição de casa?", "¿Y si un niño usa la pantalla para sus deberes?"],
    ["Camila", "Dans ce cas, c'est différent. Ce qui compte, c'est le contenu, pas seulement le temps.", "Nesse caso, é diferente. O que importa é o conteúdo, não só o tempo.", "En ese caso, es diferente. Lo que importa es el contenido, no solo el tiempo."],
    ["Examinateur", "Vous changez d'avis, alors ?", "Então você mudou de opinião?", "¿Entonces cambia de opinión?"],
    ["Camila", "Pas tout à fait : je nuance ma position. Une limite reste utile pour les loisirs.", "Não exatamente: eu matizo a minha posição. Um limite continua útil para o lazer.", "No del todo: matizo mi postura. Un límite sigue siendo útil para el ocio."]
  ],
  voc: [
    ["la production orale", "a produção oral", "la producción oral"],
    ["le monologue suivi", "o monólogo (a sua apresentação)", "el monólogo"],
    ["présenter un document", "apresentar um documento", "presentar un documento"],
    ["une problématique", "uma questão central / um problema a discutir", "una problemática"],
    ["poser une question", "levantar uma questão", "plantear una pregunta"],
    ["être favorable à", "ser a favor de", "estar a favor de"],
    ["à condition que (+ subj.)", "desde que", "siempre que (+ subj.)"],
    ["je comprends votre point de vue", "entendo o seu ponto de vista", "entiendo su punto de vista"],
    ["nuancer", "matizar", "matizar"],
    ["changer d'avis", "mudar de opinião", "cambiar de opinión"],
    ["défendre une idée", "defender uma ideia", "defender una idea"],
    ["contredire", "contradizer", "contradecir"],
    ["dans ce cas", "nesse caso", "en ese caso"],
    ["ce qui compte, c'est…", "o que importa é…", "lo que importa es…"],
    ["montrer l'exemple", "dar o exemplo", "dar ejemplo"],
    ["le jury", "a banca examinadora", "el tribunal"]
  ],
  gram: {
    pt: "<b>A prova oral do DELF B2</b><br>• <b>30 minutos de preparação</b> + <b>20 minutos</b> diante de 2 examinadores · 25 pontos<br>• <b>2 partes</b>: <b>monólogo</b> (você apresenta o documento e defende um ponto de vista) e <b>interação</b> (o examinador discute, contradiz, faz você justificar)<br>• Você recebe um documento curto (artigo, gráfico, cartaz) que só serve para <b>puxar o tema</b>: não é para resumir linha por linha<hr class=\"gram-sep\"><b>Roteiro do monólogo</b><br>1. Apresente o documento: <i>Ce document est un article tiré de… Il traite de…</i><br>2. Diga a questão central: <i>Il pose la question suivante : …</i><br>3. Anuncie o plano: <i>Je vais d'abord…, puis…, avant de…</i><br>4. Argumentos com exemplos (de preferência da sua experiência)<br>5. Conclusão com a sua posição<hr class=\"gram-sep\"><b>No debate: concordar, discordar, matizar</b><br>• <i>Je comprends votre point de vue, cependant…</i><br>• <i>Je ne suis pas tout à fait d'accord, parce que…</i><br>• <i>Dans ce cas, c'est différent.</i> · <i>Je nuance ma position.</i><br>• Condição: <i>à condition que</i> + subjuntivo → <i>à condition que les parents <b>montrent</b> l'exemple</i><br><br><b>Dica:</b> o examinador contradiz de propósito. Ele quer ver você defender, justificar e matizar — não precisa “ganhar” a discussão. Mudar um pouco de posição com bons argumentos é sinal de nível B2.",
    es: "<b>La prueba oral del DELF B2</b><br>• <b>30 minutos de preparación</b> + <b>20 minutos</b> ante 2 examinadores · 25 puntos<br>• <b>2 partes</b>: <b>monólogo</b> (presentas el documento y defiendes un punto de vista) e <b>interacción</b> (el examinador debate, te contradice y te hace justificar)<br>• Recibes un documento corto (artículo, gráfico, cartel) que solo sirve para <b>plantear el tema</b>: no hay que resumirlo línea por línea<hr class=\"gram-sep\"><b>Guion del monólogo</b><br>1. Presenta el documento: <i>Ce document est un article tiré de… Il traite de…</i><br>2. Di la pregunta central: <i>Il pose la question suivante : …</i><br>3. Anuncia el plan: <i>Je vais d'abord…, puis…, avant de…</i><br>4. Argumentos con ejemplos (mejor de tu experiencia)<br>5. Conclusión con tu postura<hr class=\"gram-sep\"><b>En el debate: estar de acuerdo, discrepar, matizar</b><br>• <i>Je comprends votre point de vue, cependant…</i><br>• <i>Je ne suis pas tout à fait d'accord, parce que…</i><br>• <i>Dans ce cas, c'est différent.</i> · <i>Je nuance ma position.</i><br>• Condición: <i>à condition que</i> + subjuntivo → <i>à condition que les parents <b>montrent</b> l'exemple</i><br><br><b>Consejo:</b> el examinador te contradice a propósito. Quiere verte defender, justificar y matizar; no hace falta «ganar» el debate. Cambiar un poco de postura con buenos argumentos es señal de nivel B2."
  },
  ex: [
    ["Au DELF B2, on a ___ minutes de préparation pour l'oral.", "30", ["30", "10", "60"]],
    ["Ce document ___ de l'usage des écrans.", "traite", ["traite", "parle de", "dit"]],
    ["Je suis favorable à une limite, à condition que les parents ___ l'exemple.", "montrent", ["montrent", "montreront", "montraient"]],
    ["Je ___ votre point de vue, cependant je ne suis pas d'accord.", "comprends", ["comprends", "comprend", "compris"]],
    ["Je ne change pas d'avis, je ___ ma position.", "nuance", ["nuance", "perds", "oublie"]],
    ["Je vais d'abord présenter les risques, ___ les avantages.", "puis", ["puis", "car", "donc"]],
    ["Dans ce ___, c'est différent.", "cas", ["cas", "fois", "moment"]],
    ["Ce qui ___, c'est le contenu.", "compte", ["compte", "comptes", "compté"]],
    ["Il pose la question ___ : faut-il limiter les écrans ?", "suivante", ["suivante", "suivant", "suivie"]],
    ["Je ne suis pas ___ à fait d'accord.", "tout", ["tout", "très", "bien"]]
  ]
},
{
  id: 126, fr: "DALF C1 : la synthèse et l'essai", pt: "DALF C1: a síntese e o ensaio argumentativo", es: "DALF C1: la síntesis y el ensayo argumentativo",
  dlg: [
    ["Professeure", "Au DALF C1, la production écrite dure deux heures et demie et comporte deux parties : une synthèse et un essai.", "No DALF C1, a produção escrita dura duas horas e meia e tem duas partes: uma síntese e um ensaio.", "En el DALF C1, la producción escrita dura dos horas y media y tiene dos partes: una síntesis y un ensayo."],
    ["Rafael", "Une synthèse, c'est un résumé de chaque texte ?", "Uma síntese é um resumo de cada texto?", "¿Una síntesis es un resumen de cada texto?"],
    ["Professeure", "Non, justement. Vous lisez deux documents et vous écrivez un seul texte qui croise leurs idées.", "Não, justamente. Você lê dois documentos e escreve um único texto que cruza as ideias deles.", "No, precisamente. Lees dos documentos y escribes un único texto que cruza sus ideas."],
    ["Rafael", "Et je peux donner mon avis dans la synthèse ?", "E posso dar a minha opinião na síntese?", "¿Y puedo dar mi opinión en la síntesis?"],
    ["Professeure", "Surtout pas ! La synthèse est objective. Pas d'opinion, pas d'exemples personnels, et pas de phrases recopiées.", "De jeito nenhum! A síntese é objetiva. Nada de opinião, nada de exemplos pessoais e nada de frases copiadas.", "¡Ni hablar! La síntesis es objetiva. Nada de opinión, nada de ejemplos personales y nada de frases copiadas."],
    ["Rafael", "Combien de mots ?", "Quantas palavras?", "¿Cuántas palabras?"],
    ["Professeure", "Entre deux cent vingt et deux cent quarante mots. Il faut respecter cette fourchette.", "Entre duzentas e vinte e duzentas e quarenta palavras. É preciso respeitar essa faixa.", "Entre doscientas veinte y doscientas cuarenta palabras. Hay que respetar ese margen."],
    ["Rafael", "Et l'essai, c'est là que je donne mon opinion ?", "E o ensaio é onde eu dou a minha opinião?", "¿Y el ensayo es donde doy mi opinión?"],
    ["Professeure", "Oui. Vous prenez position sur une question liée au thème, en deux cent cinquante mots au moins, avec une vraie argumentation.", "Sim. Você toma posição sobre uma questão ligada ao tema, em pelo menos duzentas e cinquenta palavras, com uma argumentação de verdade.", "Sí. Tomas postura sobre una pregunta relacionada con el tema, en al menos doscientas cincuenta palabras, con una argumentación de verdad."],
    ["Rafael", "Donc la synthèse montre que je comprends, et l'essai montre que je sais argumenter.", "Então a síntese mostra que eu entendo, e o ensaio mostra que eu sei argumentar.", "O sea, la síntesis demuestra que entiendo, y el ensayo, que sé argumentar."]
  ],
  voc: [
    ["une synthèse", "uma síntese", "una síntesis"],
    ["un essai argumenté", "um ensaio argumentativo", "un ensayo argumentativo"],
    ["croiser les idées", "cruzar as ideias", "cruzar las ideas"],
    ["objectif / objective", "objetivo(a)", "objetivo(a)"],
    ["reformuler", "reformular / dizer com outras palavras", "reformular"],
    ["recopier", "copiar", "copiar"],
    ["une fourchette", "uma faixa (entre um mínimo e um máximo)", "un margen / una horquilla"],
    ["selon l'auteur", "segundo o autor", "según el autor"],
    ["les deux documents s'accordent sur", "os dois documentos concordam sobre", "los dos documentos coinciden en"],
    ["alors que", "enquanto (contraste)", "mientras que"],
    ["quant à", "quanto a", "en cuanto a"],
    ["il convient de", "convém / é preciso", "conviene"],
    ["en somme", "em suma", "en suma"],
    ["une problématique", "uma questão central", "una problemática"],
    ["le plan", "o plano / a estrutura", "el esquema / la estructura"],
    ["un titre", "um título", "un título"]
  ],
  gram: {
    pt: "<b>O DALF C1 por dentro</b> (4 provas de 25 pontos; 50/100 e 5/25 em cada para obter o diploma)<br>• <b>Compreensão oral</b>: cerca de 40 min — um documento longo (entrevista, conferência), ouvido duas vezes, e documentos curtos, ouvidos uma vez<br>• <b>Compreensão escrita</b>: 50 min — um texto de ideias, literário ou jornalístico<br>• <b>Produção escrita</b>: <b>2h30</b> — síntese + ensaio (as provas coletivas somam cerca de 4 horas)<br>• <b>Produção oral</b>: 30 min, com <b>1 hora de preparação</b> (lição 127)<hr class=\"gram-sep\"><b>A síntese (220 a 240 palavras)</b><br>• Junta as ideias de vários documentos (cerca de 1.000 palavras no total) num <b>texto único</b>, com título e plano próprio<br>• <b>Proibido</b>: dar opinião, acrescentar exemplos seus, copiar frases dos textos<br>• Reformule com as suas palavras e compare: <i>les deux auteurs s'accordent sur…</i> · <i>alors que le premier…, le second…</i> · <i>quant à…</i><hr class=\"gram-sep\"><b>O ensaio argumentativo (250 palavras no mínimo)</b><br>• Agora sim: você <b>toma posição</b> sobre uma questão ligada ao tema dos documentos<br>• Introdução com a questão central, 2 ou 3 argumentos com exemplos, concessão, conclusão<br>• Registro cuidado: <i>il convient de, force est de constater que, en somme</i><br><br><b>Dica:</b> divida o tempo. Uns 70 minutos para a síntese (ler, anotar, planejar, escrever) e uns 60 para o ensaio, com 10 minutos para reler os dois.",
    es: "<b>El DALF C1 por dentro</b> (4 pruebas de 25 puntos; 50/100 y 5/25 en cada una para obtener el diploma)<br>• <b>Comprensión oral</b>: unos 40 min — un documento largo (entrevista, conferencia), que se oye dos veces, y documentos cortos, que se oyen una vez<br>• <b>Comprensión escrita</b>: 50 min — un texto de ideas, literario o periodístico<br>• <b>Producción escrita</b>: <b>2 h 30</b> — síntesis + ensayo (las pruebas colectivas suman unas 4 horas)<br>• <b>Producción oral</b>: 30 min, con <b>1 hora de preparación</b> (lección 127)<hr class=\"gram-sep\"><b>La síntesis (220 a 240 palabras)</b><br>• Reúne las ideas de varios documentos (unas 1.000 palabras en total) en un <b>texto único</b>, con título y estructura propia<br>• <b>Prohibido</b>: dar tu opinión, añadir ejemplos tuyos, copiar frases de los textos<br>• Reformula con tus palabras y compara: <i>les deux auteurs s'accordent sur…</i> · <i>alors que le premier…, le second…</i> · <i>quant à…</i><hr class=\"gram-sep\"><b>El ensayo argumentativo (250 palabras como mínimo)</b><br>• Ahora sí: <b>tomas postura</b> sobre una pregunta relacionada con el tema de los documentos<br>• Introducción con la pregunta central, 2 o 3 argumentos con ejemplos, concesión, conclusión<br>• Registro cuidado: <i>il convient de, force est de constater que, en somme</i><br><br><b>Consejo:</b> reparte el tiempo. Unos 70 minutos para la síntesis (leer, anotar, planificar, escribir) y unos 60 para el ensayo, con 10 minutos para releer los dos."
  },
  ex: [
    ["La production écrite du DALF C1 dure ___.", "2 h 30", ["2 h 30", "1 heure", "45 minutes"]],
    ["Dans la synthèse, on ne donne pas son ___.", "opinion", ["opinion", "titre", "plan"]],
    ["La synthèse fait entre 220 et ___ mots.", "240", ["240", "160", "500"]],
    ["L'essai argumenté fait au minimum ___ mots.", "250", ["250", "100", "160"]],
    ["Le premier auteur est optimiste, ___ le second est inquiet. (enquanto / mientras que)", "alors que", ["alors que", "parce que", "donc"]],
    ["___ au second document, il propose une solution. (quanto a / en cuanto a)", "Quant", ["Quant", "Selon", "Malgré"]],
    ["Les deux documents s'___ sur un point : il faut agir.", "accordent", ["accordent", "accorde", "accordant"]],
    ["Dans une synthèse, il faut ___ les idées avec ses propres mots.", "reformuler", ["reformuler", "recopier", "inventer"]],
    ["Il ___ de distinguer les faits des opinions. (convém / conviene)", "convient", ["convient", "faut que", "doit"]],
    ["___, la question reste ouverte. (em suma / en suma)", "En somme", ["En somme", "D'abord", "Pourtant"]]
  ]
},
{
  id: 127, fr: "DALF C1 et C2 : l'exposé et le débat", pt: "DALF C1 e C2: a exposição e o debate com a banca", es: "DALF C1 y C2: la exposición y el debate con el tribunal",
  dlg: [
    ["Membre du jury", "Bonjour. Vous avez eu une heure pour préparer votre exposé. Nous vous écoutons.", "Bom dia. Você teve uma hora para preparar a sua exposição. Estamos ouvindo.", "Buenos días. Ha tenido una hora para preparar su exposición. Le escuchamos."],
    ["Juliana", "Merci. Les documents portent sur le télétravail. Ma problématique sera la suivante : le télétravail rend-il les salariés plus libres ?", "Obrigada. Os documentos tratam do teletrabalho. A minha questão central será a seguinte: o teletrabalho deixa os funcionários mais livres?", "Gracias. Los documentos tratan del teletrabajo. Mi problemática será la siguiente: ¿hace el teletrabajo más libres a los empleados?"],
    ["Juliana", "Dans une première partie, je montrerai ses avantages ; dans une seconde partie, j'en analyserai les limites.", "Numa primeira parte, vou mostrar as vantagens; numa segunda parte, vou analisar os limites.", "En una primera parte, mostraré sus ventajas; en una segunda parte, analizaré sus límites."],
    ["Juliana", "Pour conclure, il me semble que le télétravail n'apporte de la liberté que s'il est choisi, et non imposé.", "Para concluir, me parece que o teletrabalho só traz liberdade se for escolhido, e não imposto.", "Para concluir, me parece que el teletrabajo solo aporta libertad si se elige, y no si se impone."],
    ["Membre du jury", "Vous dites « choisi ». Mais beaucoup d'entreprises l'imposent pour faire des économies. Qu'en pensez-vous ?", "Você diz “escolhido”. Mas muitas empresas o impõem para economizar. O que você acha disso?", "Usted dice «elegido». Pero muchas empresas lo imponen para ahorrar. ¿Qué opina?"],
    ["Juliana", "C'est une excellente question. Je dirais que c'est justement là que se situe la limite.", "É uma ótima pergunta. Eu diria que é justamente aí que está o limite.", "Es una pregunta excelente. Yo diría que precisamente ahí está el límite."],
    ["Juliana", "Si je peux me permettre un exemple : dans mon entreprise, ceux qui ont choisi le télétravail sont plus satisfaits.", "Se me permite um exemplo: na minha empresa, quem escolheu o teletrabalho está mais satisfeito.", "Si me permite un ejemplo: en mi empresa, quienes eligieron el teletrabajo están más satisfechos."],
    ["Membre du jury", "Et la solitude dont parle le second document ?", "E a solidão de que fala o segundo documento?", "¿Y la soledad de la que habla el segundo documento?"],
    ["Juliana", "Je reconnais que c'est un vrai risque. Toutefois, il peut être réduit par des journées au bureau.", "Reconheço que é um risco real. Ainda assim, ele pode ser reduzido com alguns dias no escritório.", "Reconozco que es un riesgo real. No obstante, puede reducirse con días en la oficina."],
    ["Membre du jury", "Merci, madame. L'épreuve est terminée.", "Obrigado, senhora. A prova terminou.", "Gracias, señora. La prueba ha terminado."]
  ],
  voc: [
    ["un exposé", "uma exposição / apresentação oral", "una exposición oral"],
    ["porter sur", "tratar de", "tratar de"],
    ["dans une première partie", "numa primeira parte", "en una primera parte"],
    ["il me semble que", "me parece que", "me parece que"],
    ["ne… que", "só / somente", "solo"],
    ["imposer", "impor", "imponer"],
    ["qu'en pensez-vous ?", "o que o(a) senhor(a) acha disso?", "¿qué opina usted?"],
    ["c'est une excellente question", "é uma ótima pergunta", "es una pregunta excelente"],
    ["je dirais que", "eu diria que", "yo diría que"],
    ["si je peux me permettre", "se me permite", "si me permite"],
    ["je reconnais que", "reconheço que", "reconozco que"],
    ["toutefois", "ainda assim / porém", "no obstante"],
    ["un compte rendu", "um relato / resumo (de um documento)", "un informe / resumen"],
    ["un document sonore", "um documento sonoro (áudio)", "un documento sonoro"],
    ["argumenter", "argumentar", "argumentar"],
    ["le jury", "a banca examinadora", "el tribunal"]
  ],
  gram: {
    pt: "<b>A prova oral do DALF C1</b><br>• <b>1 hora de preparação</b> + <b>30 minutos</b> diante da banca · 25 pontos<br>• Você recebe vários documentos escritos sobre um tema e prepara uma <b>exposição</b> (cerca de 8 a 10 minutos), seguida de uma <b>discussão com a banca</b><br>• A exposição precisa ter <b>problemática + plano anunciado + conclusão</b>: não é um resumo dos documentos<hr class=\"gram-sep\"><b>O DALF C2 em resumo</b><br>• Só 2 provas, de 50 pontos cada (também 50/100 para obter o diploma)<br>• <b>Compreensão e produção orais</b>: relato de um documento sonoro, exposição sobre a questão que ele levanta e debate com a banca — 30 min, com 1 hora de preparação<br>• <b>Compreensão e produção escritas</b>: um texto estruturado (artigo, editorial, relatório…) a partir de um dossiê de documentos — 3h30<hr class=\"gram-sep\"><b>Frases que dão tempo para pensar</b><br>• <i>C'est une excellente question.</i> · <i>Si je comprends bien, vous voulez dire que…</i><br>• <i>Je dirais que…</i> · <i>Il me semble que…</i><br><b>Concordar em parte</b>: <i>Je reconnais que…, toutefois…</i> · <i>Certes, mais…</i><br><b>Restrição</b>: <i>ne… que</i> = só → <i>le télétravail <b>n'</b>apporte de la liberté <b>que</b> s'il est choisi</i><br><br><b>Dica:</b> na preparação, não escreva o texto inteiro. Anote a problemática, o plano e palavras-chave, e fale olhando para a banca. Ler em voz alta tira pontos.",
    es: "<b>La prueba oral del DALF C1</b><br>• <b>1 hora de preparación</b> + <b>30 minutos</b> ante el tribunal · 25 puntos<br>• Recibes varios documentos escritos sobre un tema y preparas una <b>exposición</b> (unos 8 a 10 minutos), seguida de una <b>discusión con el tribunal</b><br>• La exposición necesita <b>problemática + plan anunciado + conclusión</b>: no es un resumen de los documentos<hr class=\"gram-sep\"><b>El DALF C2 en resumen</b><br>• Solo 2 pruebas, de 50 puntos cada una (también 50/100 para obtener el diploma)<br>• <b>Comprensión y producción orales</b>: informe de un documento sonoro, exposición sobre la pregunta que plantea y debate con el tribunal — 30 min, con 1 hora de preparación<br>• <b>Comprensión y producción escritas</b>: un texto estructurado (artículo, editorial, informe…) a partir de un dosier de documentos — 3 h 30<hr class=\"gram-sep\"><b>Frases que dan tiempo para pensar</b><br>• <i>C'est une excellente question.</i> · <i>Si je comprends bien, vous voulez dire que…</i><br>• <i>Je dirais que…</i> · <i>Il me semble que…</i><br><b>Estar de acuerdo en parte</b>: <i>Je reconnais que…, toutefois…</i> · <i>Certes, mais…</i><br><b>Restricción</b>: <i>ne… que</i> = solo → <i>le télétravail <b>n'</b>apporte de la liberté <b>que</b> s'il est choisi</i><br><br><b>Consejo:</b> en la preparación, no escribas el texto entero. Anota la problemática, el plan y palabras clave, y habla mirando al tribunal. Leer en voz alta resta puntos."
  },
  ex: [
    ["Au DALF C1, on a ___ de préparation pour l'oral.", "1 heure", ["1 heure", "10 minutes", "30 minutes"]],
    ["Les documents ___ sur le télétravail. (tratam / tratan)", "portent", ["portent", "parlent", "disent"]],
    ["Le télétravail n'apporte de la liberté ___ s'il est choisi.", "que", ["que", "pas", "plus"]],
    ["Je ___ que c'est un vrai risque. (reconheço / reconozco)", "reconnais", ["reconnais", "reconnaît", "reconnu"]],
    ["C'est un risque. ___, il peut être réduit. (ainda assim / no obstante)", "Toutefois", ["Toutefois", "D'abord", "Car"]],
    ["Qu'en ___-vous ?", "pensez", ["pensez", "pensiez", "penser"]],
    ["Il me ___ que le télétravail doit être choisi.", "semble", ["semble", "semblent", "sembler"]],
    ["Si je peux me ___ un exemple…", "permettre", ["permettre", "permis", "permet"]],
    ["Au DALF C2, l'épreuve écrite dure ___.", "3 h 30", ["3 h 30", "1 heure", "45 minutes"]],
    ["Dans une ___ partie, j'analyserai les limites.", "seconde", ["seconde", "deux", "deuxièmes"]]
  ]
},
{
  id: 128, fr: "Le TCF : un test pour chaque projet", pt: "TCF: tout public, DAP, IRN e Canada", es: "TCF: tout public, DAP, IRN y Canadá",
  dlg: [
    ["Hélène", "Bienvenue au centre d'examen. Vous passez quelle version du TCF ?", "Bem-vindo ao centro de provas. Qual versão do TCF você vai fazer?", "Bienvenido al centro examinador. ¿Qué versión del TCF vas a hacer?"],
    ["Pedro", "Le TCF Canada. Je prépare une demande de résidence permanente.", "O TCF Canada. Estou preparando um pedido de residência permanente.", "El TCF Canada. Estoy preparando una solicitud de residencia permanente."],
    ["Hélène", "Alors vous avez quatre épreuves obligatoires : compréhension orale, compréhension écrite, expression écrite et expression orale.", "Então você tem quatro provas obrigatórias: compreensão oral, compreensão escrita, expressão escrita e expressão oral.", "Entonces tienes cuatro pruebas obligatorias: comprensión oral, comprensión escrita, expresión escrita y expresión oral."],
    ["Pedro", "Les compréhensions, ce sont des QCM ?", "As compreensões são de múltipla escolha?", "¿Las comprensiones son de opción múltiple?"],
    ["Hélène", "Oui, trente-neuf questions chacune, avec quatre réponses possibles et une seule correcte. Les questions sont de plus en plus difficiles.", "Sim, trinta e nove perguntas cada uma, com quatro respostas possíveis e só uma correta. As perguntas ficam cada vez mais difíceis.", "Sí, treinta y nueve preguntas cada una, con cuatro respuestas posibles y solo una correcta. Las preguntas son cada vez más difíciles."],
    ["Pedro", "Et si je ne connais pas la réponse ?", "E se eu não souber a resposta?", "¿Y si no sé la respuesta?"],
    ["Hélène", "Répondez quand même. Il n'y a pas de points négatifs, et chaque question vous fait gagner des points.", "Responda mesmo assim. Não há pontos negativos, e cada pergunta faz você ganhar pontos.", "Responde de todos modos. No hay puntos negativos, y cada pregunta te hace ganar puntos."],
    ["Pedro", "Et l'expression orale, ça dure combien de temps ?", "E a expressão oral dura quanto tempo?", "¿Y cuánto dura la expresión oral?"],
    ["Hélène", "Douze minutes, en face à face avec un examinateur, en trois tâches. Pour la deuxième, vous avez deux minutes de préparation.", "Doze minutos, cara a cara com um examinador, em três tarefas. Para a segunda, você tem dois minutos de preparação.", "Doce minutos, cara a cara con un examinador, en tres tareas. Para la segunda, tienes dos minutos de preparación."],
    ["Pedro", "Merci beaucoup. Je me sens un peu plus tranquille.", "Muito obrigado. Estou um pouco mais tranquilo.", "Muchas gracias. Me siento un poco más tranquilo."]
  ],
  voc: [
    ["une épreuve obligatoire", "uma prova obrigatória", "una prueba obligatoria"],
    ["une épreuve facultative", "uma prova opcional", "una prueba opcional"],
    ["la maîtrise des structures de la langue", "o domínio das estruturas da língua (gramática e vocabulário)", "el dominio de las estructuras de la lengua"],
    ["l'expression écrite", "a expressão escrita", "la expresión escrita"],
    ["l'expression orale", "a expressão oral", "la expresión oral"],
    ["une tâche", "uma tarefa", "una tarea"],
    ["en face à face", "cara a cara", "cara a cara"],
    ["de plus en plus difficile", "cada vez mais difícil", "cada vez más difícil"],
    ["des points négatifs", "pontos negativos (desconto por erro)", "puntos negativos"],
    ["une demande de résidence", "um pedido de residência", "una solicitud de residencia"],
    ["la DAP (demande d'admission préalable)", "a DAP (pedido de admissão prévia na universidade)", "la DAP (solicitud de admisión previa)"],
    ["un niveau minimum", "um nível mínimo", "un nivel mínimo"],
    ["obtenir un score", "obter uma pontuação", "obtener una puntuación"],
    ["une session", "uma data de prova / sessão", "una convocatoria"],
    ["sur ordinateur / sur papier", "no computador / no papel", "en ordenador / en papel"],
    ["tranquille", "tranquilo(a)", "tranquilo(a)"]
  ],
  gram: {
    pt: "<b>Uma família de testes, várias versões</b> (France Éducation international · resultado do A1 ao C2 · válido 2 anos)<br><b>TCF tout public</b> — estudo, trabalho, uso pessoal<br>• 3 provas obrigatórias, todas de múltipla escolha: compreensão oral (29 perguntas, 25 min), domínio das estruturas da língua (18 perguntas, 15 min), compreensão escrita (29 perguntas, 45 min)<br>• 2 provas opcionais: expressão escrita (3 tarefas, 60 min) e expressão oral (3 tarefas, 12 min)<br><b>TCF para a DAP</b> — para entrar numa universidade francesa: o tout public com a <b>expressão escrita obrigatória</b><br><b>TCF IRN</b> — residência e nacionalidade francesa; desde maio de 2025 avalia até o nível B2<hr class=\"gram-sep\"><b>TCF Canada</b> — imigração e cidadania canadense (cerca de 2h47 no total)<br>• Compreensão oral: 39 perguntas, 35 min · Compreensão escrita: 39 perguntas, 60 min<br>• Expressão escrita: 3 tarefas, 60 min<br>• Expressão oral: 3 tarefas, 12 min, cara a cara (2 min de preparação)<br>• A nota vira um nível <b>NCLC</b> (a escala canadense, lição 129). Para refazer o teste, é preciso esperar <b>20 dias</b> entre uma prova e outra<hr class=\"gram-sep\"><b>Como funciona a múltipla escolha do TCF</b><br>• 4 opções e só uma certa · as perguntas ficam <b>cada vez mais difíceis</b><br>• Não existe desconto por erro: <b>responda tudo</b><br>• As primeiras perguntas são fáceis, mas não se apresse: um erro bobo nelas custa caro<br><br><b>Dica:</b> antes de se inscrever, confira qual versão o órgão pede (universidade, prefeitura francesa ou governo do Canadá). Um TCF tout public não substitui o TCF Canada.",
    es: "<b>Una familia de pruebas, varias versiones</b> (France Éducation international · resultado del A1 al C2 · válido 2 años)<br><b>TCF tout public</b> — estudios, trabajo, uso personal<br>• 3 pruebas obligatorias, todas de opción múltiple: comprensión oral (29 preguntas, 25 min), dominio de las estructuras de la lengua (18 preguntas, 15 min), comprensión escrita (29 preguntas, 45 min)<br>• 2 pruebas opcionales: expresión escrita (3 tareas, 60 min) y expresión oral (3 tareas, 12 min)<br><b>TCF para la DAP</b> — para entrar en una universidad francesa: el tout public con la <b>expresión escrita obligatoria</b><br><b>TCF IRN</b> — residencia y nacionalidad francesa; desde mayo de 2025 evalúa hasta el nivel B2<hr class=\"gram-sep\"><b>TCF Canada</b> — inmigración y ciudadanía canadiense (unas 2 h 47 en total)<br>• Comprensión oral: 39 preguntas, 35 min · Comprensión escrita: 39 preguntas, 60 min<br>• Expresión escrita: 3 tareas, 60 min<br>• Expresión oral: 3 tareas, 12 min, cara a cara (2 min de preparación)<br>• La nota se convierte en un nivel <b>NCLC</b> (la escala canadiense, lección 129). Para repetir la prueba, hay que esperar <b>20 días</b> entre una y otra<hr class=\"gram-sep\"><b>Cómo funciona la opción múltiple del TCF</b><br>• 4 opciones y solo una correcta · las preguntas son <b>cada vez más difíciles</b><br>• No se resta por error: <b>responde todo</b><br>• Las primeras preguntas son fáciles, pero no te apresures: un error tonto en ellas sale caro<br><br><b>Consejo:</b> antes de inscribirte, comprueba qué versión pide el organismo (universidad, prefectura francesa o gobierno de Canadá). Un TCF tout public no sustituye al TCF Canada."
  },
  ex: [
    ["Le TCF Canada comporte ___ épreuves obligatoires.", "quatre", ["quatre", "trois", "deux"]],
    ["Au TCF Canada, la compréhension orale a ___ questions.", "39", ["39", "29", "18"]],
    ["L'expression orale du TCF dure ___ minutes.", "12", ["12", "30", "60"]],
    ["Au TCF, il n'y a pas de points ___ : répondez à tout.", "négatifs", ["négatifs", "positifs", "faciles"]],
    ["Les questions sont de plus en plus ___.", "difficiles", ["difficiles", "faciles", "courtes"]],
    ["Pour la DAP, l'expression écrite est ___.", "obligatoire", ["obligatoire", "facultative", "interdite"]],
    ["Le TCF tout public a trois épreuves obligatoires et deux épreuves ___.", "facultatives", ["facultatives", "orales", "finales"]],
    ["L'expression orale se passe en face à face ___ un examinateur.", "avec", ["avec", "sans", "contre"]],
    ["Je prépare une ___ de résidence permanente.", "demande", ["demande", "question", "réponse"]],
    ["Les résultats du TCF sont valables ___ ans.", "deux", ["deux", "cinq", "dix"]]
  ]
},
{
  id: 129, fr: "Le TEF Canada et les niveaux NCLC", pt: "TEF Canada e os níveis NCLC", es: "TEF Canada y los niveles NCLC",
  dlg: [
    ["Examinateur", "Pour la section A de l'expression orale, vous appelez une école de langues. Vous voulez des informations sur un cours du soir.", "Na seção A da expressão oral, você liga para uma escola de idiomas. Quer informações sobre um curso noturno.", "En la sección A de la expresión oral, llamas a una escuela de idiomas. Quieres información sobre un curso nocturno."],
    ["Bianca", "Bonjour, j'ai vu votre annonce. Pourriez-vous me dire combien coûte le cours et quand il commence ?", "Bom dia, vi o seu anúncio. Poderia me dizer quanto custa o curso e quando começa?", "Buenos días, he visto su anuncio. ¿Podría decirme cuánto cuesta el curso y cuándo empieza?"],
    ["Examinateur", "Il commence le 3 février et coûte deux cents dollars.", "Começa no dia 3 de fevereiro e custa duzentos dólares.", "Empieza el 3 de febrero y cuesta doscientos dólares."],
    ["Bianca", "Et est-ce qu'il y a une réduction pour les étudiants ? Combien d'élèves y a-t-il par groupe ?", "E tem desconto para estudantes? Quantos alunos há por turma?", "¿Y hay descuento para estudiantes? ¿Cuántos alumnos hay por grupo?"],
    ["Examinateur", "Très bien, c'est terminé pour la section A. Section B : votre ami hésite à s'inscrire à un club de sport. Convainquez-le.", "Muito bem, terminou a seção A. Seção B: o seu amigo está em dúvida se entra num clube esportivo. Convença-o.", "Muy bien, hemos terminado la sección A. Sección B: tu amigo duda si apuntarse a un club deportivo. Convéncelo."],
    ["Bianca", "Écoute, je suis sûre que ça va te plaire. Tu dis toujours que tu es stressé, non ?", "Escuta, tenho certeza de que você vai gostar. Você sempre diz que está estressado, não é?", "Oye, seguro que te va a gustar. Siempre dices que estás estresado, ¿no?"],
    ["Examinateur", "Oui, mais je n'ai pas le temps, et c'est trop cher.", "Sim, mas não tenho tempo, e é caro demais.", "Sí, pero no tengo tiempo y es demasiado caro."],
    ["Bianca", "Je comprends, mais il y a des cours à sept heures du matin. Et en plus, la première semaine est gratuite !", "Entendo, mas tem aulas às sete da manhã. E, além disso, a primeira semana é grátis!", "Lo entiendo, pero hay clases a las siete de la mañana. ¡Y además, la primera semana es gratis!"],
    ["Examinateur", "Hmm… Tu as peut-être raison.", "Hum… Talvez você tenha razão.", "Mmm… Quizás tengas razón."],
    ["Bianca", "Essaie une semaine. Si ça ne te plaît pas, tu arrêtes. Tu n'as rien à perdre !", "Experimenta uma semana. Se não gostar, você para. Você não tem nada a perder!", "Prueba una semana. Si no te gusta, lo dejas. ¡No tienes nada que perder!"]
  ],
  voc: [
    ["la section A / la section B", "a seção A / a seção B", "la sección A / la sección B"],
    ["obtenir des informations", "obter informações", "obtener información"],
    ["convaincre", "convencer", "convencer"],
    ["une annonce", "um anúncio", "un anuncio"],
    ["pourriez-vous me dire…?", "poderia me dizer…?", "¿podría decirme…?"],
    ["une réduction", "um desconto", "un descuento"],
    ["hésiter à", "estar em dúvida / hesitar em", "dudar en"],
    ["tu as raison", "você tem razão", "tienes razón"],
    ["tu n'as rien à perdre", "você não tem nada a perder", "no tienes nada que perder"],
    ["une objection", "uma objeção", "una objeción"],
    ["la suite d'un article", "a continuação de um artigo", "la continuación de un artículo"],
    ["justifier son point de vue", "justificar o seu ponto de vista", "justificar su punto de vista"],
    ["les NCLC (niveaux de compétence linguistique canadiens)", "os NCLC (níveis canadenses de competência linguística)", "los NCLC (niveles canadienses de competencia lingüística)"],
    ["la résidence permanente", "a residência permanente", "la residencia permanente"],
    ["la citoyenneté", "a cidadania", "la ciudadanía"],
    ["une attestation de résultats", "um certificado de resultados", "un certificado de resultados"]
  ],
  gram: {
    pt: "<b>O TEF Canada</b> (CCI Paris Île-de-France, “Le français des affaires” · resultados válidos <b>2 anos</b>)<br>• <b>Compreensão escrita</b>: 40 perguntas de múltipla escolha, 60 min<br>• <b>Compreensão oral</b>: 40 perguntas de múltipla escolha, 40 min<br>• <b>Expressão escrita</b>: 1 hora, 2 seções — <b>A</b> (25 min): continuar um artigo, 80 palavras no mínimo · <b>B</b> (35 min): defender o seu ponto de vista, 200 palavras no mínimo<br>• <b>Expressão oral</b>: 15 min, 2 seções — <b>A</b> (5 min): <b>obter informações</b> fazendo perguntas · <b>B</b> (10 min): <b>convencer</b> um amigo que levanta objeções<br>• Para a cidadania canadense, só são pedidas a compreensão oral e a expressão oral<hr class=\"gram-sep\"><b>Os níveis NCLC</b><br>• O Canadá não usa o Quadro Europeu (A1–C2) para a imigração: usa os <b>NCLC</b>, de 1 a 12, um nível para cada competência<br>• O governo do Canadá aceita para o francês o <b>TEF Canada</b> e o <b>TCF Canada</b><br>• Referência frequente: <b>NCLC 7</b> nas quatro competências, que corresponde mais ou menos ao começo do B2<hr class=\"gram-sep\"><b>Ferramentas para a expressão oral</b><br>• Seção A — perguntas variadas e educadas: <i>Pourriez-vous me dire…? · Est-ce qu'il y a…? · Combien…? · À quelle heure…?</i> (faça umas 10 perguntas diferentes)<br>• Seção B — responder às objeções: <i>Je comprends, mais… · En plus… · Tu n'as rien à perdre ! · Imagine que…</i><br><br><b>Dica:</b> na seção A, quem pergunta é você: não espere o examinador puxar assunto. Na seção B, o examinador resiste de propósito — continue argumentando até o fim.",
    es: "<b>El TEF Canada</b> (CCI Paris Île-de-France, «Le français des affaires» · resultados válidos <b>2 años</b>)<br>• <b>Comprensión escrita</b>: 40 preguntas de opción múltiple, 60 min<br>• <b>Comprensión oral</b>: 40 preguntas de opción múltiple, 40 min<br>• <b>Expresión escrita</b>: 1 hora, 2 secciones — <b>A</b> (25 min): continuar un artículo, 80 palabras como mínimo · <b>B</b> (35 min): defender tu punto de vista, 200 palabras como mínimo<br>• <b>Expresión oral</b>: 15 min, 2 secciones — <b>A</b> (5 min): <b>obtener información</b> haciendo preguntas · <b>B</b> (10 min): <b>convencer</b> a un amigo que pone objeciones<br>• Para la ciudadanía canadiense, solo se piden la comprensión oral y la expresión oral<hr class=\"gram-sep\"><b>Los niveles NCLC</b><br>• Canadá no usa el Marco Europeo (A1–C2) para la inmigración: usa los <b>NCLC</b>, del 1 al 12, un nivel para cada competencia<br>• El gobierno de Canadá acepta para el francés el <b>TEF Canada</b> y el <b>TCF Canada</b><br>• Referencia frecuente: <b>NCLC 7</b> en las cuatro competencias, que corresponde más o menos al inicio del B2<hr class=\"gram-sep\"><b>Herramientas para la expresión oral</b><br>• Sección A — preguntas variadas y corteses: <i>Pourriez-vous me dire…? · Est-ce qu'il y a…? · Combien…? · À quelle heure…?</i> (haz unas 10 preguntas distintas)<br>• Sección B — responder a las objeciones: <i>Je comprends, mais… · En plus… · Tu n'as rien à perdre ! · Imagine que…</i><br><br><b>Consejo:</b> en la sección A, quien pregunta eres tú: no esperes a que el examinador saque tema. En la sección B, el examinador se resiste a propósito: sigue argumentando hasta el final."
  },
  ex: [
    ["___-vous me dire quand le cours commence ?", "Pourriez", ["Pourriez", "Pouvez pas", "Pourrez"]],
    ["Est-ce qu'il y a une ___ pour les étudiants ? (desconto / descuento)", "réduction", ["réduction", "augmentation", "annonce"]],
    ["Dans la section A, il faut ___ des informations.", "obtenir", ["obtenir", "donner", "oublier"]],
    ["Dans la section B, il faut ___ un ami.", "convaincre", ["convaincre", "appeler", "quitter"]],
    ["Essaie une semaine : tu n'as rien à ___ !", "perdre", ["perdre", "gagner", "faire"]],
    ["Tu as peut-être ___. (razão / razón)", "raison", ["raison", "tort", "temps"]],
    ["L'expression orale du TEF Canada dure ___ minutes.", "15", ["15", "60", "30"]],
    ["La section B de l'expression écrite demande au minimum ___ mots.", "200", ["200", "80", "250"]],
    ["Pour l'immigration, le Canada utilise les niveaux ___.", "NCLC", ["NCLC", "CECRL", "DELF"]],
    ["Mon ami ___ à s'inscrire au club.", "hésite", ["hésite", "hésitent", "hésiter"]]
  ]
},
{
  id: 130, fr: "Le jour J : la stratégie finale", pt: "O dia da prova: a estratégia final", es: "El día del examen: la estrategia final",
  dlg: [
    ["Coach", "Demain, c'est le jour J. Vous avez votre convocation et votre pièce d'identité ?", "Amanhã é o grande dia. Você tem a sua convocação e o seu documento de identidade?", "Mañana es el gran día. ¿Tienes tu convocatoria y tu documento de identidad?"],
    ["Larissa", "Oui, tout est prêt. Mais je suis un peu stressée.", "Sim, está tudo pronto. Mas estou um pouco nervosa.", "Sí, todo está listo. Pero estoy un poco nerviosa."],
    ["Coach", "C'est normal. Ce soir, pas de révisions : dormez bien. Le cerveau a besoin de repos.", "É normal. Hoje à noite, nada de revisão: durma bem. O cérebro precisa descansar.", "Es normal. Esta noche, nada de repasar: duerme bien. El cerebro necesita descanso."],
    ["Larissa", "Et pendant l'épreuve, si je bloque sur une question ?", "E durante a prova, se eu travar numa pergunta?", "¿Y durante la prueba, si me bloqueo en una pregunta?"],
    ["Coach", "Vous passez à la suivante et vous y revenez à la fin. Ne perdez jamais trop de temps sur une seule question.", "Passe para a seguinte e volte a ela no fim. Nunca perca tempo demais numa pergunta só.", "Pasa a la siguiente y vuelve a ella al final. Nunca pierdas demasiado tiempo en una sola pregunta."],
    ["Larissa", "Et à l'oral, si je ne comprends pas l'examinateur ?", "E na prova oral, se eu não entender o examinador?", "¿Y en la oral, si no entiendo al examinador?"],
    ["Coach", "Demandez poliment : « Pardon, pourriez-vous répéter, s'il vous plaît ? » C'est tout à fait accepté.", "Peça com educação: “Desculpe, poderia repetir, por favor?” Isso é totalmente aceito.", "Pide con cortesía: «Perdón, ¿podría repetir, por favor?». Está totalmente aceptado."],
    ["Larissa", "Et si je fais une erreur en parlant ?", "E se eu errar enquanto falo?", "¿Y si cometo un error al hablar?"],
    ["Coach", "Corrigez-vous simplement et continuez. Les examinateurs évaluent la communication, pas la perfection.", "Simplesmente se corrija e continue. Os examinadores avaliam a comunicação, não a perfeição.", "Simplemente corrígete y sigue. Los examinadores evalúan la comunicación, no la perfección."],
    ["Larissa", "Merci pour tout. Je me sens prête !", "Obrigada por tudo. Eu me sinto pronta!", "Gracias por todo. ¡Me siento preparada!"]
  ],
  voc: [
    ["le jour J", "o grande dia (o dia da prova)", "el día D (el día del examen)"],
    ["une convocation", "uma convocação (o documento com data e local)", "una convocatoria"],
    ["une pièce d'identité", "um documento de identidade", "un documento de identidad"],
    ["être stressé(e)", "estar nervoso(a) / estressado(a)", "estar nervioso(a) / estresado(a)"],
    ["réviser", "revisar / estudar a matéria", "repasar"],
    ["bloquer sur une question", "travar numa pergunta", "bloquearse en una pregunta"],
    ["passer à la suivante", "passar para a seguinte", "pasar a la siguiente"],
    ["revenir à", "voltar a", "volver a"],
    ["gérer son temps", "administrar o tempo", "gestionar el tiempo"],
    ["pourriez-vous répéter ?", "poderia repetir?", "¿podría repetir?"],
    ["se corriger", "corrigir-se", "corregirse"],
    ["un brouillon", "um rascunho", "un borrador"],
    ["relire sa copie", "reler a prova (o que escreveu)", "releer el examen"],
    ["respirer profondément", "respirar fundo", "respirar hondo"],
    ["se sentir prêt(e)", "sentir-se pronto(a)", "sentirse preparado(a)"],
    ["les résultats", "os resultados", "los resultados"]
  ],
  gram: {
    pt: "<b>Antes da prova</b><br>• Separe a <b>convocação</b> e um <b>documento de identidade com foto</b> (sem ele, você não entra)<br>• Chegue cedo: atrasos podem impedir a entrada nas provas coletivas<br>• Na véspera, nada de estudar até tarde: <b>durma bem</b><br>• Faça pelo menos uma prova de exemplo completa, cronometrada, nas semanas anteriores (os sites oficiais do DELF/DALF, do TCF e do TEF têm modelos)<hr class=\"gram-sep\"><b>Durante as compreensões</b><br>• Leia as perguntas antes · travou? <b>passe para a seguinte</b> e volte no fim<br>• Múltipla escolha: elimine as opções falsas e <b>nunca deixe em branco</b><br><b>Durante a produção escrita</b><br>• 10 min de plano no rascunho · escreva · 10 min para <b>reler</b> (acentos, concordâncias, número de palavras)<br><b>Durante a prova oral</b><br>• Não entendeu? <i>Pardon, pourriez-vous répéter, s'il vous plaît ?</i><br>• Precisa de tempo? <i>Laissez-moi réfléchir un instant…</i><br>• Errou? Corrija-se e siga: <i>…pardon, je voulais dire…</i><hr class=\"gram-sep\"><b>Resumo das provas desta trilha</b><br>• DELF B1/B2 e DALF C1/C2: diplomas para a vida toda · 50/100 para passar<br>• TCF (tout public, DAP, IRN, Canada) e TEF (IRN, Canada…): pontuação válida 2 anos<br>• Canadá: TCF Canada ou TEF Canada · níveis NCLC<br><br><b>Dica:</b> os examinadores avaliam se você consegue <b>se comunicar</b>, não se você é perfeito. Fale com calma, organize as ideias e mostre o francês que você aprendeu. Bonne chance !",
    es: "<b>Antes del examen</b><br>• Ten a mano la <b>convocatoria</b> y un <b>documento de identidad con foto</b> (sin él, no entras)<br>• Llega temprano: los retrasos pueden impedir la entrada en las pruebas colectivas<br>• La víspera, nada de estudiar hasta tarde: <b>duerme bien</b><br>• Haz al menos un examen de muestra completo, cronometrado, en las semanas anteriores (las webs oficiales del DELF/DALF, del TCF y del TEF tienen modelos)<hr class=\"gram-sep\"><b>Durante las comprensiones</b><br>• Lee las preguntas antes · ¿te bloqueas? <b>pasa a la siguiente</b> y vuelve al final<br>• Opción múltiple: elimina las opciones falsas y <b>nunca dejes nada en blanco</b><br><b>Durante la producción escrita</b><br>• 10 min de plan en el borrador · escribe · 10 min para <b>releer</b> (acentos, concordancias, número de palabras)<br><b>Durante la prueba oral</b><br>• ¿No entendiste? <i>Pardon, pourriez-vous répéter, s'il vous plaît ?</i><br>• ¿Necesitas tiempo? <i>Laissez-moi réfléchir un instant…</i><br>• ¿Te equivocaste? Corrígete y sigue: <i>…pardon, je voulais dire…</i><hr class=\"gram-sep\"><b>Resumen de los exámenes de esta ruta</b><br>• DELF B1/B2 y DALF C1/C2: diplomas de por vida · 50/100 para aprobar<br>• TCF (tout public, DAP, IRN, Canada) y TEF (IRN, Canada…): puntuación válida 2 años<br>• Canadá: TCF Canada o TEF Canada · niveles NCLC<br><br><b>Consejo:</b> los examinadores evalúan si eres capaz de <b>comunicarte</b>, no si eres perfecto. Habla con calma, organiza las ideas y muestra el francés que has aprendido. Bonne chance !"
  },
  ex: [
    ["Le jour de l'examen, apportez votre ___ d'identité.", "pièce", ["pièce", "carte postale", "copie"]],
    ["Si vous bloquez, passez à la question ___.", "suivante", ["suivante", "précédente", "dernière"]],
    ["Pardon, ___-vous répéter, s'il vous plaît ?", "pourriez", ["pourriez", "pouvais", "pourrons"]],
    ["Laissez-moi ___ un instant.", "réfléchir", ["réfléchir", "réfléchis", "réfléchi"]],
    ["La veille de l'examen, il vaut mieux bien ___.", "dormir", ["dormir", "réviser toute la nuit", "sortir"]],
    ["Gardez dix minutes pour ___ votre copie.", "relire", ["relire", "déchirer", "oublier"]],
    ["Je suis un peu ___ avant l'examen. (nervosa / nerviosa)", "stressée", ["stressée", "fatiguant", "contente de rien"]],
    ["Les examinateurs évaluent la communication, pas la ___.", "perfection", ["perfection", "politesse", "couleur"]],
    ["J'ai fait une erreur : je me ___ et je continue.", "corrige", ["corrige", "corriger", "corrigé"]],
    ["Je me sens ___ ! (pronta / preparada)", "prête", ["prête", "prêt", "prêts"]]
  ]
}
);

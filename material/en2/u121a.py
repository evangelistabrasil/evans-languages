# Evans Languages — inglês v2 · C1 · Unidade 121 "Identidade e pertencimento" · lições 1201–1205
L = []
HR = '<hr class="gram-sep">'

L.append(dict(
 id=1201, tit="I'm seeing things differently now that I've moved abroad", pt="Verbos de estado em uso dinâmico: see (encontrar-se / namorar), think (considerar), have (experiência), feel, look, taste, be (comportamento) — a diferença de sentido entre o simples e o contínuo", es="Verbos de estado con uso dinámico: see (quedar / salir con alguien), think (plantearse), have (experiencia), feel, look, taste, be (comportamiento) — la diferencia de sentido entre el simple y el continuo", en="Stative verbs used dynamically: see (meet / date), think (consider), have (experience), feel, look, taste, be (behaviour) — the change in meaning between simple and continuous",
 cenas=[dict(pt="Um ano em Pamplona", es="Un año en Pamplona", en="A year in Pamplona"), dict(pt="O jantar de boas-vindas", es="La cena de bienvenida", en="The welcome dinner")],
 dlg=[
  ["Amaia", "Tomás, you've been in Pamplona for a year now. Do you think of it as home yet?", "Tomás, você já está em Pamplona há um ano. Você já a considera a sua casa?", "Tomás, ya llevas un año en Pamplona. ¿La consideras ya tu casa?"],
  ["Tomás", "I'm thinking about that a lot at the moment, actually. I think I'm starting to feel I belong here.", "Estou pensando muito nisso no momento, na verdade. Acho que estou começando a sentir que pertenço a este lugar.", "Lo estoy pensando mucho últimamente, la verdad. Creo que empiezo a sentir que pertenezco a este lugar."],
  ["Amaia", "That's a big change. When you arrived, you were seeing everything as a tourist.", "É uma grande mudança. Quando você chegou, via tudo como turista.", "Es un gran cambio. Cuando llegaste, lo veías todo como un turista."],
  ["Tomás", "True. And now I'm seeing someone from Estella, so I'm meeting her whole family on Sunday.", "É verdade. E agora estou saindo com alguém de Estella, então vou conhecer a família inteira dela no domingo.", "Es verdad. Y ahora estoy saliendo con alguien de Estella, así que el domingo conozco a toda su familia."],
  ["Amaia", "Wow! You're having quite a year, aren't you?", "Nossa! Você está tendo um ano e tanto, não é?", "¡Vaya! Estás teniendo un año increíble, ¿no?"],
  ["Tomás", "I am. I have a feeling it's the best decision I've ever made.", "Estou. Tenho a impressão de que é a melhor decisão que já tomei.", "Sí. Tengo la sensación de que es la mejor decisión que he tomado nunca."],
  ["Amaia", "You look happier than when you first came. You looked lost for months.", "Você parece mais feliz do que quando chegou. Pareceu perdido durante meses.", "Se te ve más feliz que cuando llegaste. Durante meses parecías perdido."],
  ["Tomás", "I was lost! But I'm looking at it all differently now.", "Eu estava perdido! Mas agora estou olhando para tudo de um jeito diferente.", "¡Estaba perdido! Pero ahora lo estoy viendo todo de otra manera."],
 ],
 cena2=[
  ["Amaia's mother", "Tomás, you're very quiet tonight. You're not usually shy.", "Tomás, você está muito quieto hoje. Você normalmente não é tímido.", "Tomás, estás muy callado esta noche. Normalmente no eres tímido."],
  ["Tomás", "I'm just being polite — and I'm tasting your famous menestra for the first time!", "Só estou sendo educado — e estou provando a sua famosa menestra pela primeira vez!", "Solo estoy siendo educado, ¡y estoy probando tu famosa menestra por primera vez!"],
  ["Amaia's mother", "And how does it taste?", "E qual é o gosto?", "¿Y qué tal sabe?"],
  ["Tomás", "It tastes like home — even though it isn't my home. Or perhaps it is now.", "Tem gosto de casa — mesmo não sendo a minha casa. Ou talvez agora seja.", "Sabe a casa, aunque no sea mi casa. O quizá ahora sí lo sea."],
 ],
 voc=[
  ["think of sth as", "considerar algo como", "considerar algo como", "regard something as"],
  ["be thinking about", "estar pensando em, considerando", "estar planteándose", "be considering"],
  ["belong", "pertencer", "pertenecer", "feel that you are part of a place or group"],
  ["see sb", "sair com alguém, namorar", "salir con alguien", "be in a romantic relationship with"],
  ["have quite a year", "ter um ano e tanto", "tener un año increíble", "experience a remarkable year"],
  ["have a feeling", "ter a impressão", "tener la sensación", "sense that something is true"],
  ["look lost", "parecer perdido", "parecer perdido", "appear confused or out of place"],
  ["look at sth differently", "ver algo de outro jeito", "verlo de otra manera", "have a new perspective"],
  ["be being + adj", "estar sendo (comportamento)", "estar siendo / portarse", "behave in a temporary way"],
  ["shy", "tímido", "tímido", "nervous with other people"],
  ["taste (dynamic)", "provar, experimentar", "probar", "try food to see its flavour"],
  ["taste like", "ter gosto de", "saber a", "have the flavour of"],
  ["menestra", "menestra (prato de verduras)", "menestra", "a Navarrese vegetable dish"],
  ["even though", "mesmo que, embora", "aunque", "despite the fact that"],
  ["perspective", "perspectiva", "perspectiva", "a way of seeing things"],
  ["stative verb", "verbo de estado", "verbo de estado", "a verb describing a state, not an action"],
 ],
 gram=dict(
  pt="<b>Verbos de estado que mudam de sentido no contínuo</b><br>• <b>think</b>: <i>I think it's home</i> (opinião) × <i>I'm thinking about moving</i> (considerar)<br>• <b>see</b>: <i>I see what you mean</i> (entender) × <i>I'm seeing someone</i> (namorar) · <i>I'm seeing the doctor at 5</i> (encontro)<br>• <b>have</b>: <i>I have a flat</i> (posse) × <i>I'm having a great year / lunch / a baby</i> (experiência, ação)<br>• <b>look</b>: <i>You look happy</i> (aparência) × <i>I'm looking at it differently</i> (olhar, considerar)<br>• <b>taste / smell</b>: <i>It tastes like home</i> (característica) × <i>I'm tasting the menestra</i> (provar)" + HR +
     "<b>be + being + adjetivo</b> = comportamento temporário, muitas vezes deliberado<br>• <i>You're not usually shy.</i> (caráter) × <i>I'm just being polite.</i> (agora, por escolha)<br>• <i>He's being difficult / silly / generous today.</i>" + HR +
     "<b>feel</b>: simples e contínuo quase com o mesmo sentido para sensações<br>• <i>I feel / I'm feeling much better.</i> · mas opinião só no simples: <i>I feel (that) we should go.</i>" + HR +
     "<b>Atenção no C1</b><br>• <i>I'm loving it</i> é coloquial (publicidade, fala) — evite em textos formais<br>• <i>appear</i>: <i>She appears tired</i> (parece) × <i>She's appearing in a film</i> (atuar)",
  es="<b>Verbos de estado que cambian de sentido en continuo</b><br>• <b>think</b>: <i>I think it's home</i> (opinión) × <i>I'm thinking about moving</i> (planteárselo)<br>• <b>see</b>: <i>I see what you mean</i> (entender) × <i>I'm seeing someone</i> (salir con alguien) · <i>I'm seeing the doctor at 5</i> (cita)<br>• <b>have</b>: <i>I have a flat</i> (posesión) × <i>I'm having a great year / lunch / a baby</i> (experiencia, acción)<br>• <b>look</b>: <i>You look happy</i> (aspecto) × <i>I'm looking at it differently</i> (mirar, considerar)<br>• <b>taste / smell</b>: <i>It tastes like home</i> (característica) × <i>I'm tasting the menestra</i> (probar)" + HR +
     "<b>be + being + adjetivo</b> = comportamiento temporal, a menudo deliberado<br>• <i>You're not usually shy.</i> (carácter) × <i>I'm just being polite.</i> (ahora, por elección)<br>• <i>He's being difficult / silly / generous today.</i>" + HR +
     "<b>feel</b>: simple y continuo casi con el mismo sentido para sensaciones<br>• <i>I feel / I'm feeling much better.</i> · pero opinión solo en simple: <i>I feel (that) we should go.</i>" + HR +
     "<b>Atención en el C1</b><br>• <i>I'm loving it</i> es coloquial (publicidad, habla): evítalo en textos formales<br>• <i>appear</i>: <i>She appears tired</i> (parece) × <i>She's appearing in a film</i> (actuar)",
  en="<i>I think × I'm thinking about · I see × I'm seeing someone · I have × I'm having a great year · You look × I'm looking at · It tastes × I'm tasting</i>" + HR +
     "<i>You're not usually shy × I'm just being polite</i>" + HR +
     "<i>I feel / I'm feeling better · I feel that…</i>" + HR +
     "<i>I'm loving it</i> (informal) · <i>appear</i> × <i>be appearing</i>",
 ),
 leitura=dict(
  tit="When does a new place become home?",
  texto="Psychologists who study migration often distinguish between living in a place and belonging to it. The first is a practical matter: you have an address, a job, a favourite bakery. The second is emotional, and it rarely happens overnight.\nIn the early months, newcomers tend to see their surroundings through a tourist's eyes. Everything is either charming or irritating, and comparisons with \"back home\" are constant. Many describe feeling like spectators, watching local life without really taking part in it. This stage can be exciting, but it is also tiring: every simple task, from opening a bank account to understanding a joke, requires effort.\nResearchers have found that the turning point usually comes not from big events but from small, repeated interactions. The baker who remembers your order, the neighbour who asks about your weekend, the first time someone asks you for directions — and you know the answer. These moments signal that you are no longer simply observing the community; you are becoming part of it.\nRelationships play a crucial role. People who form close friendships or romantic relationships with locals generally report a stronger sense of belonging, partly because they gain access to family traditions, celebrations and the unwritten rules that guidebooks never explain.\nInterestingly, belonging to a new place does not necessarily mean losing your original identity. Many long-term migrants describe a \"double belonging\": they feel at home in two places, and slightly foreign in both. Rather than a loss, they see this as an enrichment — a way of seeing the world from more than one perspective.",
  perguntas=[
   ["What is the difference between living in a place and belonging to it?", "Living is practical; belonging is emotional.", ["Living is practical; belonging is emotional.", "They mean exactly the same.", "Belonging only depends on your address."]],
   ["How do newcomers tend to see their surroundings at first?", "through a tourist's eyes", ["through a tourist's eyes", "like local experts", "with no interest at all"]],
   ["What usually causes the turning point, according to researchers?", "small, repeated interactions", ["small, repeated interactions", "big national events", "learning grammar rules"]],
   ["Why do relationships with locals help?", "They give access to traditions and unwritten rules.", ["They give access to traditions and unwritten rules.", "They make the language unnecessary.", "They replace the need for a job."]],
   ["How do many long-term migrants describe their identity?", "as a double belonging", ["as a double belonging", "as a complete loss", "as purely local"]],
  ],
  glossario=[["overnight", "da noite para o dia", "de la noche a la mañana", "very quickly, suddenly"], ["newcomer", "recém-chegado", "recién llegado", "a person who has recently arrived"], ["spectator", "espectador", "espectador", "a person who watches"], ["unwritten rules", "regras não escritas", "reglas no escritas", "customs everyone knows but nobody writes down"], ["enrichment", "enriquecimento", "enriquecimiento", "something that improves your life"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um parágrafo (cerca de 130 palavras) sobre um lugar ou grupo ao qual você sente que pertence (ou não pertence ainda). Use pelo menos seis verbos de estado em uso simples e contínuo com sentidos diferentes (think / be thinking, see / be seeing, have / be having, look / be looking, be / be being, feel).",
   es="Escribe un párrafo (unas 130 palabras) sobre un lugar o grupo al que sientes que perteneces (o al que todavía no perteneces). Usa al menos seis verbos de estado en simple y en continuo con sentidos distintos (think / be thinking, see / be seeing, have / be having, look / be looking, be / be being, feel).",
   en="Write a paragraph (about 130 words) about a place or group you feel you belong to (or don't belong to yet). Use at least six stative verbs in simple and continuous forms with different meanings (think / be thinking, see / be seeing, have / be having, look / be looking, be / be being, feel)."),
  min=120, usar=["I think", "I'm thinking about", "I'm having", "I have a feeling", "I see", "I'm seeing", "I'm being", "look", "I feel"],
  modelo="When I first arrived in Irurtzun, I didn't think I would ever feel at home in such a small town. Today I think I was wrong: now I'm thinking about buying a flat here, which says a lot.\nI'm having a much better year than I expected. I have a feeling that the turning point came when my neighbour, Joxe, invited me to help with the village festival. I see now that belonging isn't about where you were born, but about what you share with people.\nThese days I'm seeing my Basque teacher twice a week, and I'm trying hard to speak only Basque with her, even when I'm being lazy and want to switch to Spanish. People tell me I look much more relaxed than last year. Honestly, I feel that this town has adopted me.",
  dicas=dict(pt="When I first arrived in…, I didn't think… · Now I'm thinking about… · I'm having a… year · I have a feeling that… · I see now that… · These days I'm seeing… · …even when I'm being… · People tell me I look… · Honestly, I feel that…", es="When I first arrived in…, I didn't think… · Now I'm thinking about… · I'm having a… year · I have a feeling that… · I see now that… · These days I'm seeing… · …even when I'm being… · People tell me I look… · Honestly, I feel that…", en="When I first arrived in…, I didn't think… · Now I'm thinking about… · I'm having a… year · I have a feeling that… · I see now that… · These days I'm seeing… · …even when I'm being… · People tell me I look… · Honestly, I feel that…"),
 ),
 ex=[
  ["Tomás, do you think ___ Pamplona as home yet?", "of", ["of", "about", "on"]],
  ["I'm ___ about that a lot at the moment, actually.", "thinking", ["thinking", "think", "thought"]],
  ["I'm starting to feel I ___ here.", "belong", ["belong", "am belonging", "belonged to"]],
  ["When you arrived, you were ___ everything as a tourist.", "seeing", ["seeing", "see", "seen"]],
  ["Now I'm ___ someone from Estella.", "seeing", ["seeing", "see", "watching"]],
  ["You're ___ quite a year, aren't you?", "having", ["having", "have", "had"]],
  ["I ___ a feeling it's the best decision I've ever made.", "have", ["have", "am having", "had of"]],
  ["You ___ happier than when you first came.", "look", ["look", "are looking at", "watch"]],
  ["I'm ___ at it all differently now.", "looking", ["looking", "look", "seeing"]],
  ["You're not usually ___.", "shy", ["shy", "shine", "sly"]],
  ["I'm just ___ polite.", "being", ["being", "been", "be"]],
  ["It ___ like home — even though it isn't my home.", "tastes", ["tastes", "is tasting", "tasting"]],
 ],
 ex2=[
  ["I ___ what you mean, Tomás, but I still think Pamplona is too cold.", "see", ["see", "am seeing", "watch"]],
  ["She's ___ a baby in March.", "having", ["having", "has", "have"]],
  ["Why are you ___ so difficult today?", "being", ["being", "been", "be"]],
  ["Amaia's mother's menestra ___ delicious.", "smells", ["smells", "is smelling", "smelling"]],
  ["I'm ___ the doctor at five o'clock.", "seeing", ["seeing", "see", "watching"]],
  ["We ___ of moving to the coast next year.", "are thinking", ["are thinking", "think", "thought of"]],
  ["She ___ to be very tired after the journey.", "appears", ["appears", "is appearing", "appearing"]],
  ["He's ___ in a new play at the Gayarre theatre.", "appearing", ["appearing", "appears", "appear"]],
 ],
 falar=[
  ["Do you think of Pamplona as home yet?", "Você já considera Pamplona a sua casa?", "¿Ya consideras Pamplona tu casa?"],
  ["I'm thinking about that a lot at the moment.", "Estou pensando muito nisso no momento.", "Lo estoy pensando mucho últimamente."],
  ["I'm starting to feel I belong here.", "Estou começando a sentir que pertenço a este lugar.", "Empiezo a sentir que pertenezco a este lugar."],
  ["Now I'm seeing someone from Estella.", "Agora estou saindo com alguém de Estella.", "Ahora estoy saliendo con alguien de Estella."],
  ["You're having quite a year, aren't you?", "Você está tendo um ano e tanto, não é?", "Estás teniendo un año increíble, ¿no?"],
  ["I have a feeling it's the best decision I've ever made.", "Tenho a impressão de que é a melhor decisão que já tomei.", "Tengo la sensación de que es la mejor decisión que he tomado nunca."],
  ["You look happier than when you first came.", "Você parece mais feliz do que quando chegou.", "Se te ve más feliz que cuando llegaste."],
  ["I'm looking at it all differently now.", "Agora estou olhando para tudo de um jeito diferente.", "Ahora lo estoy viendo todo de otra manera."],
  ["I'm just being polite.", "Só estou sendo educado.", "Solo estoy siendo educado."],
  ["It tastes like home — even though it isn't my home.", "Tem gosto de casa — mesmo não sendo a minha casa.", "Sabe a casa, aunque no sea mi casa."],
 ],
 trans=[
  ["neg", "Tomás is being polite.", ["Tomás isn't being polite.", "Tomás is not being polite."]],
  ["perg", "Tomás is seeing someone from Estella.", ["Is Tomás seeing someone from Estella?"]],
  ["sujeito", "Tomás is having quite a year.", ["Tomás and his new girlfriend are having quite a year."], "Tomás and his new girlfriend"],
  ["corrigir", "I'm thinking that Pamplona is a lovely city. (opinion)", ["I think that Pamplona is a lovely city.", "I think Pamplona is a lovely city."]],
  ["corrigir", "This menestra is tasting delicious.", ["This menestra tastes delicious."]],
  ["corrigir", "He is rude today, but he isn't usually like that. (temporary behaviour)", ["He's being rude today, but he isn't usually like that.", "He is being rude today, but he isn't usually like that."]],
  ["corrigir", "I have a great time in Navarra this year.", ["I'm having a great time in Navarra this year."]],
  ["completar", "(…estou saindo com alguém de Estella) I'm ___ someone from Estella", ["seeing"]],
  ["completar", "(…tem gosto de casa) It tastes like ___", ["home"]],
  ["completar", "(…só estou sendo educado) I'm just being ___", ["polite"]],
 ],
))

L.append(dict(
 id=1202, tit="It's the first time I've felt like a local", pt="Present perfect × past simple com nuance no C1: notícias e resultados (has just been announced), períodos não terminados (this year, in my life), It's the first / second time + present perfect, superlativo + ever, e o past simple com tempo terminado mesmo implícito (Did you see the match?)", es="Present perfect × past simple con matices en el C1: noticias y resultados (has just been announced), periodos no terminados (this year, in my life), It's the first / second time + present perfect, superlativo + ever, y el past simple con tiempo terminado aunque sea implícito (Did you see the match?)", en="Present perfect vs past simple with C1 nuance: news and results (has just been announced), unfinished periods (this year, in my life), It's the first / second time + present perfect, superlative + ever, and the past simple with finished time even when implied (Did you see the match?)",
 cenas=[dict(pt="A pergunta do turista", es="La pregunta del turista", en="The tourist's question"), dict(pt="O jogo de ontem", es="El partido de ayer", en="Yesterday's match")],
 dlg=[
  ["Tomás", "Amaia, something amazing has just happened. A tourist asked me for directions to the cathedral!", "Amaia, acabou de acontecer uma coisa incrível. Um turista me pediu informações para chegar à catedral!", "Amaia, acaba de pasar algo increíble. ¡Un turista me ha preguntado cómo llegar a la catedral!"],
  ["Amaia", "And did you know the way?", "E você sabia o caminho?", "¿Y sabías el camino?"],
  ["Tomás", "Of course! It's the first time I've felt like a real local.", "Claro! É a primeira vez que me sinto um morador de verdade.", "¡Claro! Es la primera vez que me siento un auténtico vecino."],
  ["Amaia", "How many times have you walked that route since you moved here?", "Quantas vezes você já fez esse caminho desde que se mudou para cá?", "¿Cuántas veces has hecho ese recorrido desde que te mudaste aquí?"],
  ["Tomás", "Hundreds. I've walked it almost every day this year.", "Centenas. Fiz esse caminho quase todos os dias este ano.", "Cientos. Lo he hecho casi todos los días este año."],
  ["Amaia", "Then it's not surprising. When did you last get lost?", "Então não é surpresa. Quando foi a última vez que você se perdeu?", "Entonces no es raro. ¿Cuándo fue la última vez que te perdiste?"],
  ["Tomás", "I got lost in the old town in February, during the carnival.", "Eu me perdi no centro histórico em fevereiro, durante o carnaval.", "Me perdí en el casco antiguo en febrero, durante los carnavales."],
  ["Amaia", "Well, this is the best news I've heard all week!", "Bem, esta é a melhor notícia que ouvi a semana toda!", "¡Bueno, es la mejor noticia que he oído en toda la semana!"],
 ],
 cena2=[
  ["Amaia", "Did you see the Osasuna match last night?", "Você viu o jogo do Osasuna ontem à noite?", "¿Viste el partido de Osasuna anoche?"],
  ["Tomás", "I did! It's the second time I've watched a whole match without understanding the offside rule.", "Vi! É a segunda vez que assisto a um jogo inteiro sem entender a regra do impedimento.", "¡Sí! Es la segunda vez que veo un partido entero sin entender la regla del fuera de juego."],
  ["Amaia", "Have you ever asked anyone to explain it?", "Você já pediu para alguém explicar?", "¿Alguna vez le has pedido a alguien que te lo explique?"],
  ["Tomás", "My neighbour tried last Sunday. He gave up after twenty minutes!", "O meu vizinho tentou no domingo passado. Ele desistiu depois de vinte minutos!", "Mi vecino lo intentó el domingo pasado. ¡Se rindió a los veinte minutos!"],
 ],
 voc=[
  ["ask for directions", "pedir informações (caminho)", "preguntar cómo llegar", "ask how to get somewhere"],
  ["cathedral", "catedral", "catedral", "the main church of a city"],
  ["know the way", "saber o caminho", "saber el camino", "know how to get somewhere"],
  ["feel like a local", "sentir-se um morador", "sentirse un vecino más", "feel you belong to a place"],
  ["route", "trajeto, caminho", "recorrido, ruta", "the way you travel"],
  ["get lost", "perder-se", "perderse", "not know where you are"],
  ["old town", "centro histórico", "casco antiguo", "the historic centre of a city"],
  ["carnival", "carnaval", "carnaval", "a festival with costumes and parades"],
  ["it's not surprising", "não é surpresa", "no es raro", "it is expected"],
  ["match", "jogo, partida", "partido", "a sports game"],
  ["offside rule", "regra do impedimento", "regla del fuera de juego", "a football rule about player position"],
  ["give up", "desistir", "rendirse", "stop trying"],
  ["it's the first time", "é a primeira vez", "es la primera vez", "it has never happened before"],
  ["ever", "alguma vez, já", "alguna vez", "at any time"],
  ["neighbour", "vizinho", "vecino", "a person who lives near you"],
  ["since", "desde que", "desde que", "from a time in the past until now"],
 ],
 gram=dict(
  pt="<b>Present perfect: o passado ligado ao agora</b><br>• Notícias e resultados: <i>Something amazing has just happened. · The results have been announced.</i><br>• Período não terminado: <i>I've walked it every day <b>this year</b>. · I've lived here <b>since</b> 2025.</i><br>• Experiência de vida: <i>Have you ever asked anyone?</i>" + HR +
     "<b>Estruturas fixas com present perfect</b><br>• <i>It's the first / second / third time I've felt…</i> (✘ <i>It's the first time I feel</i>)<br>• Superlativo + <i>ever</i>: <i>the best news I've heard all week · the best decision I've ever made</i><br>• No passado: <i>It was the first time I <b>had</b> seen snow.</i>" + HR +
     "<b>Past simple: tempo terminado (mesmo implícito)</b><br>• <i>When did you last get lost? · I got lost in February.</i><br>• Implícito pelo contexto: <i>Did you see the match?</i> (o jogo de ontem) · <i>Who wrote this note?</i>" + HR +
     "<b>Nuance C1</b><br>• Jornalismo: notícia no present perfect, detalhes no passado — <i>A fire has destroyed… It started at 3 a.m.</i><br>• Pessoa falecida / período encerrado: <i>Picasso painted…</i> (✘ <i>has painted</i>)",
  es="<b>Present perfect: el pasado unido al ahora</b><br>• Noticias y resultados: <i>Something amazing has just happened. · The results have been announced.</i><br>• Periodo no terminado: <i>I've walked it every day <b>this year</b>. · I've lived here <b>since</b> 2025.</i><br>• Experiencia vital: <i>Have you ever asked anyone?</i>" + HR +
     "<b>Estructuras fijas con present perfect</b><br>• <i>It's the first / second / third time I've felt…</i> (✘ <i>It's the first time I feel</i>)<br>• Superlativo + <i>ever</i>: <i>the best news I've heard all week · the best decision I've ever made</i><br>• En pasado: <i>It was the first time I <b>had</b> seen snow.</i>" + HR +
     "<b>Past simple: tiempo terminado (aunque sea implícito)</b><br>• <i>When did you last get lost? · I got lost in February.</i><br>• Implícito por el contexto: <i>Did you see the match?</i> (el de ayer) · <i>Who wrote this note?</i>" + HR +
     "<b>Matiz C1</b><br>• Periodismo: noticia en present perfect, detalles en pasado — <i>A fire has destroyed… It started at 3 a.m.</i><br>• Persona fallecida / periodo cerrado: <i>Picasso painted…</i> (✘ <i>has painted</i>)",
  en="<i>has just happened · this year · since · Have you ever…?</i>" + HR +
     "<i>It's the first time I've… · the best… I've ever… · It was the first time I had…</i>" + HR +
     "<i>When did you last…? · Did you see the match?</i>" + HR +
     "News: perfect headline, past details · <i>Picasso painted</i>",
 ),
 leitura=dict(
  tit="News report: Pamplona welcomes record number of new residents",
  texto="Pamplona has registered its highest number of new residents in two decades, according to figures released by the city council this morning. More than 6,000 people have moved to the city over the past twelve months, the majority from other parts of Spain, Latin America and Eastern Europe.\nThe increase has surprised local officials. \"We have never seen growth like this,\" said the deputy mayor at a press conference. \"It's the first time in many years that the population of the old town has actually risen.\"\nExperts point to several factors. Remote working, which became widespread during the pandemic, has allowed many professionals to leave expensive cities such as Madrid and Barcelona. Pamplona's quality of life, relatively affordable housing and good transport links have also played a role.\nNot everyone is celebrating, however. Rents in some neighbourhoods have risen by almost fifteen per cent since last year, and residents' associations have warned that some long-term tenants can no longer afford to stay.\nFor the newcomers themselves, the experience has generally been positive. Lucía Ferreyra, a graphic designer from Rosario, Argentina, arrived in March. \"The first weeks were hard,\" she admitted. \"I didn't know anyone, and I got lost every day. But last week a neighbour invited me to her daughter's birthday party. It was the first time I had felt part of the community.\"\nThe council has announced that it will open a new welcome office for international residents in January, offering language classes, legal advice and social activities.",
  perguntas=[
   ["How many people have moved to Pamplona in the past twelve months?", "more than 6,000", ["more than 6,000", "about 600", "exactly 60,000"]],
   ["What has happened for the first time in many years?", "The population of the old town has risen.", ["The population of the old town has risen.", "Rents have fallen.", "The city has lost residents."]],
   ["What factor has allowed professionals to leave Madrid and Barcelona?", "remote working", ["remote working", "lower taxes in Navarra", "a new airport"]],
   ["What problem have residents' associations warned about?", "Some long-term tenants can no longer afford to stay.", ["Some long-term tenants can no longer afford to stay.", "There are too many empty flats.", "The trains are too slow."]],
   ["What will the council open in January?", "a welcome office for international residents", ["a welcome office for international residents", "a new university", "a shopping centre"]],
  ],
  glossario=[["figures", "números, dados", "cifras", "statistics"], ["deputy mayor", "vice-prefeito", "teniente de alcalde", "the mayor's assistant"], ["widespread", "generalizado", "generalizado", "happening in many places"], ["tenant", "inquilino", "inquilino", "a person who rents a home"], ["legal advice", "orientação jurídica", "asesoramiento jurídico", "help with the law"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva uma pequena notícia (cerca de 130 palavras) sobre algo que aconteceu recentemente no seu bairro, cidade ou trabalho. Comece com o present perfect (a notícia) e passe ao past simple (os detalhes). Inclua It's the first time + present perfect e um superlativo com ever.",
   es="Escribe una breve noticia (unas 130 palabras) sobre algo que ha pasado recientemente en tu barrio, ciudad o trabajo. Empieza con el present perfect (la noticia) y pasa al past simple (los detalles). Incluye It's the first time + present perfect y un superlativo con ever.",
   en="Write a short news report (about 130 words) about something that has happened recently in your neighbourhood, town or workplace. Start with the present perfect (the news) and move to the past simple (the details). Include It's the first time + present perfect and a superlative with ever."),
  min=120, usar=["has opened", "have", "It's the first time", "has ever", "opened", "said", "the biggest", "since"],
  modelo="Irurtzun's first coworking space has opened\nA coworking space for remote workers has opened in Irurtzun, and it has already attracted more than thirty members. It's the first time the town has had a shared office of this kind.\nThe space opened last Monday in the old railway building, which the council renovated last year. At the opening ceremony, the mayor said it was \"the biggest investment the town has ever made in young people\".\nMany of the members moved to the area during the last few years. Ane Goñi, a web developer, said she had previously travelled to Pamplona every day. \"Since the centre opened, I've saved two hours a day,\" she explained.\nThe organisers have announced free workshops for local businesses next month.",
  dicas=dict(pt="Título · X has opened in…, and it has already… · It's the first time the town has had… · The space opened last… · At the opening ceremony, the mayor said it was \"the biggest… the town has ever…\" · … moved to the area… · Since the centre opened, I've… · The organisers have announced…", es="Título · X has opened in…, and it has already… · It's the first time the town has had… · The space opened last… · At the opening ceremony, the mayor said it was \"the biggest… the town has ever…\" · … moved to the area… · Since the centre opened, I've… · The organisers have announced…", en="Title · X has opened in…, and it has already… · It's the first time the town has had… · The space opened last… · At the opening ceremony, the mayor said it was \"the biggest… the town has ever…\" · … moved to the area… · Since the centre opened, I've… · The organisers have announced…"),
 ),
 ex=[
  ["Something amazing has just ___.", "happened", ["happened", "happen", "happening"]],
  ["A tourist asked me for ___ to the cathedral!", "directions", ["directions", "directors", "addresses of"]],
  ["And did you know the ___?", "way", ["way", "road of", "path of"]],
  ["It's the first time I've ___ like a real local.", "felt", ["felt", "feel", "feeling"]],
  ["How many times have you ___ that route since you moved here?", "walked", ["walked", "walk", "walking"]],
  ["I've walked it almost every day this ___.", "year", ["year", "years", "yearly"]],
  ["When did you last ___ lost?", "get", ["get", "got", "getting"]],
  ["I got lost in the old ___ in February.", "town", ["town", "city of", "centre of"]],
  ["This is the best news I've ___ all week!", "heard", ["heard", "hear", "hearing"]],
  ["___ you see the Osasuna match last night?", "Did", ["Did", "Have", "Do"]],
  ["…without understanding the ___ rule.", "offside", ["offside", "outside", "offset"]],
  ["He gave ___ after twenty minutes!", "up", ["up", "in", "out"]],
 ],
 ex2=[
  ["It's the second time I ___ this film.", "have seen", ["have seen", "see", "saw"]],
  ["It was the first time she ___ snow.", "had seen", ["had seen", "has seen", "saw"]],
  ["Picasso ___ more than 13,000 paintings.", "painted", ["painted", "has painted", "paints"]],
  ["A fire has destroyed a factory. It ___ at 3 a.m.", "started", ["started", "has started", "starts"]],
  ["___ you ever been to Bilbao?", "Have", ["Have", "Did", "Were"]],
  ["She has lived in Estella ___ 2019.", "since", ["since", "for", "from of"]],
  ["Who ___ this note on my desk?", "wrote", ["wrote", "has written of", "writes"]],
  ["That's the most beautiful beach I've ___ seen.", "ever", ["ever", "never", "already"]],
 ],
 falar=[
  ["Something amazing has just happened.", "Acabou de acontecer uma coisa incrível.", "Acaba de pasar algo increíble."],
  ["A tourist asked me for directions to the cathedral!", "Um turista me pediu informações para chegar à catedral!", "¡Un turista me ha preguntado cómo llegar a la catedral!"],
  ["It's the first time I've felt like a real local.", "É a primeira vez que me sinto um morador de verdade.", "Es la primera vez que me siento un auténtico vecino."],
  ["How many times have you walked that route?", "Quantas vezes você já fez esse caminho?", "¿Cuántas veces has hecho ese recorrido?"],
  ["I've walked it almost every day this year.", "Fiz esse caminho quase todos os dias este ano.", "Lo he hecho casi todos los días este año."],
  ["When did you last get lost?", "Quando foi a última vez que você se perdeu?", "¿Cuándo fue la última vez que te perdiste?"],
  ["I got lost in the old town in February.", "Eu me perdi no centro histórico em fevereiro.", "Me perdí en el casco antiguo en febrero."],
  ["This is the best news I've heard all week!", "Esta é a melhor notícia que ouvi a semana toda!", "¡Es la mejor noticia que he oído en toda la semana!"],
  ["Did you see the Osasuna match last night?", "Você viu o jogo do Osasuna ontem à noite?", "¿Viste el partido de Osasuna anoche?"],
  ["He gave up after twenty minutes!", "Ele desistiu depois de vinte minutos!", "¡Se rindió a los veinte minutos!"],
 ],
 trans=[
  ["neg", "Tomás has felt like a local before.", ["Tomás hasn't felt like a local before.", "Tomás has not felt like a local before."]],
  ["perg", "Tomás got lost in the old town in February.", ["Did Tomás get lost in the old town in February?"]],
  ["sujeito", "Tomás has walked that route hundreds of times.", ["Amaia and her brother have walked that route hundreds of times."], "Amaia and her brother"],
  ["corrigir", "It's the first time I feel like a local.", ["It's the first time I've felt like a local."]],
  ["corrigir", "I've got lost in the old town last February.", ["I got lost in the old town last February."]],
  ["corrigir", "It was the first time she has seen snow.", ["It was the first time she had seen snow."]],
  ["corrigir", "This is the best news I heard all week.", ["This is the best news I've heard all week."]],
  ["completar", "(…a regra do impedimento) …the offside ___", ["rule"]],
  ["completar", "(…um turista me pediu informações) A tourist asked me for ___", ["directions"]],
  ["completar", "(…sentir-se um morador de verdade) …felt like a real ___", ["local"]],
 ],
))

L.append(dict(
 id=1203, tit="I've been meaning to tell you: I've been learning Basque", pt="Perfect continuous no C1: ênfase na duração e na atividade (I've been learning Basque for months), resultados visíveis (You've been crying?), ações repetidas que irritam (Someone's been using my mug!), I've been meaning to…, e o past perfect continuous para explicar uma situação passada", es="Perfect continuous en el C1: énfasis en la duración y la actividad (I've been learning Basque for months), resultados visibles (You've been crying?), acciones repetidas que molestan (Someone's been using my mug!), I've been meaning to… y el past perfect continuous para explicar una situación pasada", en="Perfect continuous at C1: emphasis on duration and activity (I've been learning Basque for months), visible results (You've been crying?), annoying repeated actions (Someone's been using my mug!), I've been meaning to…, and the past perfect continuous to explain a past situation",
 cenas=[dict(pt="Um segredo", es="Un secreto", en="A secret"), dict(pt="A caneca", es="La taza", en="The mug")],
 dlg=[
  ["Tomás", "Amaia, I've been meaning to tell you something for weeks. Kaixo, zer moduz?", "Amaia, faz semanas que estou querendo te contar uma coisa. Kaixo, zer moduz?", "Amaia, llevo semanas queriendo contarte algo. Kaixo, zer moduz?"],
  ["Amaia", "What?! Have you been learning Basque behind my back?", "O quê?! Você anda aprendendo basco escondido de mim?", "¿Qué? ¿Has estado aprendiendo euskera a mis espaldas?"],
  ["Tomás", "I've been going to classes at the euskaltegi since September. Three evenings a week.", "Estou frequentando aulas no euskaltegi desde setembro. Três noites por semana.", "Voy a clases al euskaltegi desde septiembre. Tres tardes a la semana."],
  ["Amaia", "That explains why you've been looking so tired on Thursdays!", "Isso explica por que você tem parecido tão cansado às quintas!", "¡Eso explica por qué los jueves se te ve tan cansado!"],
  ["Tomás", "Exactly. I've been studying until midnight. And I've learned about four hundred words.", "Exatamente. Tenho estudado até a meia-noite. E aprendi umas quatrocentas palavras.", "Exacto. He estado estudiando hasta medianoche. Y he aprendido unas cuatrocientas palabras."],
  ["Amaia", "My grandmother will be thrilled. She's been complaining that nobody speaks Basque to her any more.", "A minha avó vai ficar emocionada. Ela anda reclamando que ninguém mais fala basco com ela.", "Mi abuela se va a poner contentísima. Lleva tiempo quejándose de que ya nadie le habla en euskera."],
  ["Tomás", "That's actually why I started. I'd been feeling left out at family lunches.", "Na verdade, foi por isso que comecei. Eu vinha me sentindo excluído nos almoços de família.", "En realidad, por eso empecé. Me venía sintiendo excluido en las comidas familiares."],
  ["Amaia", "Well, from now on, you'll be the star of every lunch!", "Bem, de agora em diante, você vai ser a estrela de todos os almoços!", "¡Pues a partir de ahora vas a ser la estrella de todas las comidas!"],
 ],
 cena2=[
  ["Amaia", "Tomás, have you been using my blue mug again? It's got coffee stains all over it.", "Tomás, você andou usando a minha caneca azul de novo? Está toda manchada de café.", "Tomás, ¿has vuelto a usar mi taza azul? Está llena de manchas de café."],
  ["Tomás", "Guilty. I've been drinking a lot of coffee lately — Basque verbs are exhausting!", "Culpado. Tenho tomado muito café ultimamente — os verbos bascos são exaustivos!", "Culpable. Últimamente bebo mucho café: ¡los verbos en euskera son agotadores!"],
  ["Amaia", "How many cups have you had today?", "Quantas xícaras você tomou hoje?", "¿Cuántas tazas te has tomado hoy?"],
  ["Tomás", "Only four. I've been trying to cut down!", "Só quatro. Estou tentando diminuir!", "Solo cuatro. ¡Estoy intentando reducir!"],
 ],
 voc=[
  ["I've been meaning to", "faz tempo que quero", "llevo tiempo queriendo", "I have intended to for some time"],
  ["Basque", "basco (língua)", "euskera", "the language of the Basque Country and parts of Navarra"],
  ["behind sb's back", "escondido de alguém", "a espaldas de alguien", "secretly, without telling them"],
  ["euskaltegi", "escola de basco", "euskaltegi (academia de euskera)", "a school for adults learning Basque"],
  ["that explains why", "isso explica por que", "eso explica por qué", "now I understand the reason"],
  ["thrilled", "emocionado, encantado", "contentísimo", "extremely pleased"],
  ["complain", "reclamar", "quejarse", "say you are unhappy about something"],
  ["not… any more", "não… mais", "ya no", "no longer"],
  ["feel left out", "sentir-se excluído", "sentirse excluido", "feel that you are not included"],
  ["from now on", "de agora em diante", "a partir de ahora", "starting now and continuing"],
  ["mug", "caneca", "taza (grande)", "a large cup"],
  ["stain", "mancha", "mancha", "a dirty mark"],
  ["guilty", "culpado", "culpable", "responsible for doing something wrong"],
  ["lately", "ultimamente", "últimamente", "recently"],
  ["exhausting", "exaustivo", "agotador", "very tiring"],
  ["cut down", "diminuir", "reducir", "do or use less of something"],
 ],
 gram=dict(
  pt="<b>Present perfect continuous: atividade e duração</b><br>• <i>I've been going to classes since September.</i> (a atividade, em andamento)<br>• × simple para resultado / quantidade: <i>I've learned about 400 words. · How many cups have you had?</i>" + HR +
     "<b>Resultados visíveis e queixas</b><br>• Evidência: <i>You've been crying? · Have you been using my mug? It's got coffee stains.</i><br>• Irritação (ação repetida): <i>She's been complaining that nobody speaks Basque to her.</i>" + HR +
     "<b>Expressões úteis</b><br>• <i>I've been meaning to tell you / call you / ask you…</i> (intenção adiada)<br>• <i>lately / recently / all day / for ages</i>" + HR +
     "<b>Past perfect continuous: a causa de uma situação passada</b><br>• <i>I started because I'd been feeling left out.</i><br>• <i>Her eyes were red: she'd been crying.</i><br>• Lembre: verbos de estado não vão no contínuo — <i>I'd known her for years</i> (✘ <i>had been knowing</i>)",
  es="<b>Present perfect continuous: actividad y duración</b><br>• <i>I've been going to classes since September.</i> (la actividad, en curso)<br>• × simple para resultado / cantidad: <i>I've learned about 400 words. · How many cups have you had?</i>" + HR +
     "<b>Resultados visibles y quejas</b><br>• Evidencia: <i>You've been crying? · Have you been using my mug? It's got coffee stains.</i><br>• Fastidio (acción repetida): <i>She's been complaining that nobody speaks Basque to her.</i>" + HR +
     "<b>Expresiones útiles</b><br>• <i>I've been meaning to tell you / call you / ask you…</i> (intención aplazada)<br>• <i>lately / recently / all day / for ages</i>" + HR +
     "<b>Past perfect continuous: la causa de una situación pasada</b><br>• <i>I started because I'd been feeling left out.</i><br>• <i>Her eyes were red: she'd been crying.</i><br>• Recuerda: los verbos de estado no van en continuo — <i>I'd known her for years</i> (✘ <i>had been knowing</i>)",
  en="<i>I've been going to classes since… × I've learned 400 words</i>" + HR +
     "<i>Have you been using my mug? · She's been complaining…</i>" + HR +
     "<i>I've been meaning to… · lately · for ages</i>" + HR +
     "<i>I'd been feeling left out · she'd been crying · I'd known her (stative)</i>",
 ),
 leitura=dict(
  tit="Learning a minority language: why newcomers are signing up",
  texto="For decades, adult classes in Basque were attended mainly by local people who wanted to recover the language of their grandparents. Recently, however, euskaltegis in Navarra and the Basque Country have been noticing a new trend: a growing number of their students were born outside Spain.\nTeachers say the motivations are varied. Some newcomers have been looking for jobs in the public sector, where knowledge of Basque can be an advantage. Others have children at Basque-medium schools and want to help with homework. But many mention something less practical: the desire to belong.\n\"I'd been living in Hernani for three years before I started,\" explains Kofi Mensah, a nurse from Ghana. \"I spoke Spanish well, but I always felt slightly outside. When my neighbours switched to Basque, I lost the thread of the conversation. Now, when I answer them in Basque, their faces light up.\"\nLearning a minority language is not easy. Basque is not related to any other living language in Europe, and its grammar, with its complex system of verb forms, has been challenging generations of learners. Many students admit that they have been tempted to give up.\nYet those who persevere often describe the experience as transformative. Linguists point out that speaking a community's own language sends a powerful message of respect. It shows that the newcomer is not simply living in the area, but has been making an effort to understand its culture from the inside.\nAs one teacher in Pamplona put it: \"For a newcomer, learning Basque is not only about communication. It's about saying: I'm here to stay.\"",
  perguntas=[
   ["What new trend have euskaltegis been noticing?", "more students born outside Spain", ["more students born outside Spain", "fewer students overall", "only elderly students"]],
   ["Which practical motivation is mentioned?", "jobs in the public sector", ["jobs in the public sector", "cheaper housing", "tourism"]],
   ["How did Kofi feel before learning Basque?", "slightly outside", ["slightly outside", "completely at home", "angry with his neighbours"]],
   ["Why is Basque difficult, according to the text?", "It is unrelated to other European languages and has complex verbs.", ["It is unrelated to other European languages and has complex verbs.", "It has no grammar.", "Nobody teaches it."]],
   ["What message does speaking a community's language send?", "a message of respect", ["a message of respect", "a political message", "no message at all"]],
  ],
  glossario=[["minority language", "língua minoritária", "lengua minoritaria", "a language spoken by a small part of a population"], ["Basque-medium school", "escola com ensino em basco", "escuela en euskera (modelo D)", "a school that teaches in Basque"], ["lose the thread", "perder o fio da meada", "perder el hilo", "stop following a conversation"], ["light up", "iluminar-se", "iluminarse", "show sudden happiness"], ["persevere", "perseverar", "perseverar", "continue despite difficulties"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva uma mensagem (cerca de 130 palavras) a um amigo contando algo que você vem fazendo há algum tempo sem contar a ninguém (aprender algo, treinar, um projeto). Use I've been meaning to, present perfect continuous para a atividade, present perfect simple para resultados e um past perfect continuous para explicar por que começou.",
   es="Escribe un mensaje (unas 130 palabras) a un amigo contándole algo que llevas tiempo haciendo sin decírselo a nadie (aprender algo, entrenar, un proyecto). Usa I've been meaning to, present perfect continuous para la actividad, present perfect simple para los resultados y un past perfect continuous para explicar por qué empezaste.",
   en="Write a message (about 130 words) to a friend telling them about something you have been doing for some time without telling anyone (learning something, training, a project). Use I've been meaning to, the present perfect continuous for the activity, the present perfect simple for results and a past perfect continuous to explain why you started."),
  min=120, usar=["I've been meaning to", "I've been", "since", "I've", "so far", "I'd been", "That's why", "lately"],
  modelo="Hi Aitor,\nI've been meaning to tell you something for ages, so here it is: I've been learning to play the txistu! I've been going to lessons at the music school in Pamplona since October, every Tuesday and Thursday evening.\nSo far, I've learned six traditional songs, and I've already played at my neighbour's birthday party — badly, but everyone clapped anyway.\nI started because I'd been feeling a bit disconnected from local culture. Every time there was a festival, I'd been watching the musicians and wishing I could join in. That's why I finally signed up.\nLately I've been practising so much that my flatmate has started wearing earplugs! Come to the San Fermín rehearsal in June and you'll hear me.\nBest,\nTomás",
  dicas=dict(pt="Hi…, I've been meaning to tell you… for ages · I've been… since… · So far, I've… · I started because I'd been feeling… · …I'd been watching… and wishing… · That's why I… · Lately I've been… · Come to… and you'll…", es="Hi…, I've been meaning to tell you… for ages · I've been… since… · So far, I've… · I started because I'd been feeling… · …I'd been watching… and wishing… · That's why I… · Lately I've been… · Come to… and you'll…", en="Hi…, I've been meaning to tell you… for ages · I've been… since… · So far, I've… · I started because I'd been feeling… · …I'd been watching… and wishing… · That's why I… · Lately I've been… · Come to… and you'll…"),
 ),
 ex=[
  ["I've been ___ to tell you something for weeks.", "meaning", ["meaning", "meant", "mean"]],
  ["Have you been learning Basque behind my ___?", "back", ["back", "back of", "backside"]],
  ["I've been ___ to classes at the euskaltegi since September.", "going", ["going", "gone", "go"]],
  ["That ___ why you've been looking so tired on Thursdays!", "explains", ["explains", "explain", "explaining"]],
  ["I've been studying ___ midnight.", "until", ["until", "since", "for"]],
  ["And I've ___ about four hundred words.", "learned", ["learned", "been learning", "learn"]],
  ["My grandmother will be ___.", "thrilled", ["thrilled", "thrilling", "thrill"]],
  ["She's been complaining that nobody speaks Basque to her any ___.", "more", ["more", "longer", "again"]],
  ["I'd been feeling left ___ at family lunches.", "out", ["out", "off", "away"]],
  ["It's got coffee ___ all over it.", "stains", ["stains", "stairs", "strains"]],
  ["I've been drinking a lot of coffee ___.", "lately", ["lately", "late", "latest"]],
  ["I've been trying to cut ___!", "down", ["down", "off", "out"]],
 ],
 ex2=[
  ["Your eyes are red, Leire. Have you been ___ at that sad film?", "crying", ["crying", "cried", "cry"]],
  ["She'd been ___ for hours when the bus finally arrived.", "waiting", ["waiting", "waited", "wait"]],
  ["I've ___ three chapters of the book so far.", "read", ["read", "been reading", "reading"]],
  ["We had known each other ___ years before we got married.", "for", ["for", "since", "during"]],
  ["How long have you been ___ here?", "living", ["living", "lived", "live"]],
  ["The ground was wet because it had been ___ all night.", "raining", ["raining", "rained", "rain"]],
  ["Someone has been ___ my laptop without asking!", "using", ["using", "used", "use"]],
  ["I've been meaning to ___ you about the party.", "ask", ["ask", "asking", "asked"]],
 ],
 falar=[
  ["I've been meaning to tell you something for weeks.", "Faz semanas que estou querendo te contar uma coisa.", "Llevo semanas queriendo contarte algo."],
  ["Have you been learning Basque behind my back?", "Você anda aprendendo basco escondido de mim?", "¿Has estado aprendiendo euskera a mis espaldas?"],
  ["I've been going to classes since September.", "Estou frequentando aulas desde setembro.", "Voy a clases desde septiembre."],
  ["That explains why you've been looking so tired!", "Isso explica por que você tem parecido tão cansado!", "¡Eso explica por qué se te ve tan cansado!"],
  ["I've learned about four hundred words.", "Aprendi umas quatrocentas palavras.", "He aprendido unas cuatrocientas palabras."],
  ["She's been complaining that nobody speaks Basque to her any more.", "Ela anda reclamando que ninguém mais fala basco com ela.", "Lleva tiempo quejándose de que ya nadie le habla en euskera."],
  ["I'd been feeling left out at family lunches.", "Eu vinha me sentindo excluído nos almoços de família.", "Me venía sintiendo excluido en las comidas familiares."],
  ["Have you been using my blue mug again?", "Você andou usando a minha caneca azul de novo?", "¿Has vuelto a usar mi taza azul?"],
  ["Basque verbs are exhausting!", "Os verbos bascos são exaustivos!", "¡Los verbos en euskera son agotadores!"],
  ["I've been trying to cut down!", "Estou tentando diminuir!", "¡Estoy intentando reducir!"],
 ],
 trans=[
  ["neg", "Tomás has been studying until midnight.", ["Tomás hasn't been studying until midnight.", "Tomás has not been studying until midnight."]],
  ["perg", "Tomás has been going to classes since September.", ["Has Tomás been going to classes since September?"]],
  ["sujeito", "Tomás has been learning Basque.", ["More and more newcomers in Navarra have been learning Basque."], "More and more newcomers in Navarra"],
  ["corrigir", "I've been learning four hundred words so far.", ["I've learned four hundred words so far."]],
  ["corrigir", "I'm going to classes since September.", ["I've been going to classes since September."]],
  ["corrigir", "We had been knowing each other for years.", ["We had known each other for years."]],
  ["corrigir", "I've been meaning telling you for weeks.", ["I've been meaning to tell you for weeks."]],
  ["completar", "(…escondido de mim) …behind my ___", ["back"]],
  ["completar", "(…me sentindo excluído) …feeling left ___", ["out"]],
  ["completar", "(…manchas de café) …coffee ___", ["stains"]],
 ],
))

L.append(dict(
 id=1204, tit="Roots, heritage and a sense of belonging", pt="Vocabulário C1 de identidade e pertencimento: heritage, roots, ancestry, upbringing, sense of belonging, to be rooted in, to put down roots, uprooted, displaced, to assimilate, to integrate, diaspora, hybrid identity, e collocations (strong sense of, deep-rooted, cultural heritage)", es="Vocabulario C1 de identidad y pertenencia: heritage, roots, ancestry, upbringing, sense of belonging, to be rooted in, to put down roots, uprooted, displaced, to assimilate, to integrate, diaspora, hybrid identity, y colocaciones (strong sense of, deep-rooted, cultural heritage)", en="C1 vocabulary of identity and belonging: heritage, roots, ancestry, upbringing, sense of belonging, to be rooted in, to put down roots, uprooted, displaced, to assimilate, to integrate, diaspora, hybrid identity, and collocations (strong sense of, deep-rooted, cultural heritage)",
 cenas=[dict(pt="A árvore genealógica", es="El árbol genealógico", en="The family tree"), dict(pt="Raízes em dois lugares", es="Raíces en dos lugares", en="Roots in two places")],
 dlg=[
  ["Amaia", "My cousin has just traced our family tree back to the seventeenth century. Our roots are all in the Baztan valley.", "O meu primo acabou de reconstruir a nossa árvore genealógica até o século dezessete. As nossas raízes estão todas no vale de Baztan.", "Mi primo acaba de remontar nuestro árbol genealógico hasta el siglo diecisiete. Todas nuestras raíces están en el valle de Baztán."],
  ["Tomás", "That's incredible. My ancestry is much more mixed — Portuguese, Italian and Indigenous Brazilian.", "Isso é incrível. A minha ascendência é bem mais misturada — portuguesa, italiana e indígena brasileira.", "Es increíble. Mi ascendencia es mucho más mezclada: portuguesa, italiana e indígena brasileña."],
  ["Amaia", "Do you feel a strong sense of belonging to any of those cultures?", "Você sente um forte sentimento de pertencimento a alguma dessas culturas?", "¿Sientes un fuerte sentimiento de pertenencia a alguna de esas culturas?"],
  ["Tomás", "Not really. My upbringing was very urban — São Paulo is such a melting pot that nobody asks where you're from.", "Na verdade, não. A minha criação foi muito urbana — São Paulo é um caldeirão tão grande que ninguém pergunta de onde você é.", "La verdad es que no. Me crie en un ambiente muy urbano: São Paulo es tal crisol que nadie te pregunta de dónde eres."],
  ["Amaia", "Here it's the opposite. Traditions are deep-rooted, and people are very proud of their cultural heritage.", "Aqui é o contrário. As tradições são profundamente enraizadas, e as pessoas têm muito orgulho da sua herança cultural.", "Aquí es al revés. Las tradiciones están muy arraigadas y la gente está muy orgullosa de su patrimonio cultural."],
  ["Tomás", "I've noticed. At first I felt uprooted, but now I think I'm starting to put down roots here.", "Já percebi. No começo me senti desenraizado, mas agora acho que estou começando a criar raízes aqui.", "Ya me he dado cuenta. Al principio me sentí desarraigado, pero ahora creo que empiezo a echar raíces aquí."],
  ["Amaia", "Do you think you'll ever fully assimilate?", "Você acha que algum dia vai se assimilar completamente?", "¿Crees que llegarás a asimilarte del todo?"],
  ["Tomás", "I'd rather integrate than assimilate. I want to keep my Brazilian side too — a kind of hybrid identity.", "Prefiro me integrar a me assimilar. Quero manter o meu lado brasileiro também — uma espécie de identidade híbrida.", "Prefiero integrarme a asimilarme. Quiero mantener también mi lado brasileño: una especie de identidad híbrida."],
 ],
 cena2=[
  ["Amaia", "My great-uncle emigrated to Argentina in 1950. His grandchildren still call themselves Basque.", "O meu tio-avô emigrou para a Argentina em 1950. Os netos dele ainda se dizem bascos.", "Mi tío abuelo emigró a Argentina en 1950. Sus nietos todavía se consideran vascos."],
  ["Tomás", "The diaspora often keeps traditions alive more faithfully than people back home.", "A diáspora muitas vezes mantém as tradições vivas com mais fidelidade do que as pessoas que ficaram.", "La diáspora a menudo mantiene vivas las tradiciones con más fidelidad que la gente que se quedó."],
  ["Amaia", "That's true. They still dance the same dances my grandparents danced.", "É verdade. Eles ainda dançam as mesmas danças que os meus avós dançavam.", "Es verdad. Todavía bailan las mismas danzas que bailaban mis abuelos."],
  ["Tomás", "Identity isn't just where you live. It's what you choose to carry with you.", "Identidade não é só onde você vive. É o que você escolhe levar com você.", "La identidad no es solo dónde vives. Es lo que eliges llevar contigo."],
 ],
 voc=[
  ["trace back", "rastrear, remontar", "remontar, rastrear", "find the origins of something"],
  ["roots", "raízes", "raíces", "the place or culture you come from"],
  ["ancestry", "ascendência", "ascendencia", "your family origins"],
  ["sense of belonging", "sentimento de pertencimento", "sentimiento de pertenencia", "the feeling of being part of a group"],
  ["upbringing", "criação, educação familiar", "crianza, educación", "the way you were raised as a child"],
  ["melting pot", "caldeirão cultural", "crisol de culturas", "a place where many cultures mix"],
  ["deep-rooted", "profundamente enraizado", "muy arraigado", "firmly established"],
  ["cultural heritage", "herança cultural", "patrimonio cultural", "traditions passed down from the past"],
  ["uprooted", "desenraizado", "desarraigado", "removed from your home or culture"],
  ["put down roots", "criar raízes", "echar raíces", "settle in a place"],
  ["assimilate", "assimilar-se", "asimilarse", "become completely like the majority"],
  ["integrate", "integrar-se", "integrarse", "become part of a group while keeping your identity"],
  ["hybrid identity", "identidade híbrida", "identidad híbrida", "an identity mixing two or more cultures"],
  ["emigrate", "emigrar", "emigrar", "leave your country to live in another"],
  ["diaspora", "diáspora", "diáspora", "people living outside their ancestral homeland"],
  ["faithfully", "fielmente", "fielmente", "accurately and loyally"],
 ],
 gram=dict(
  pt="<b>Collocations de identidade</b><br>• <i>a strong / deep / growing sense of belonging · a sense of identity / community</i><br>• <i>cultural / national heritage · mixed / Basque ancestry · a rural / strict / urban upbringing</i><br>• <i>deep-rooted traditions / beliefs · firmly rooted in the community</i>" + HR +
     "<b>Raízes: expressões</b><br>• <i>put down roots</i> (criar raízes) · <i>feel uprooted</i> · <i>be rooted in</i> (ter origem em) · <i>go back to your roots</i> (voltar às origens) · <i>trace sth back to</i>" + HR +
     "<b>Assimilate × integrate</b><br>• <i>assimilate</i> = tornar-se igual à maioria, perdendo a cultura de origem<br>• <i>integrate</i> = fazer parte, mantendo a própria identidade<br>• Substantivos: <i>assimilation, integration, displacement, emigration / immigration</i>" + HR +
     "<b>Emigrate × immigrate × migrate</b><br>• <i>emigrate <b>from</b></i> (sair) · <i>immigrate <b>to</b></i> (chegar) · <i>migrate</i> (mudar, inclusive animais) · <i>expat</i> (informal, trabalhador no exterior)",
  es="<b>Colocaciones de identidad</b><br>• <i>a strong / deep / growing sense of belonging · a sense of identity / community</i><br>• <i>cultural / national heritage · mixed / Basque ancestry · a rural / strict / urban upbringing</i><br>• <i>deep-rooted traditions / beliefs · firmly rooted in the community</i>" + HR +
     "<b>Raíces: expresiones</b><br>• <i>put down roots</i> (echar raíces) · <i>feel uprooted</i> · <i>be rooted in</i> (tener su origen en) · <i>go back to your roots</i> (volver a los orígenes) · <i>trace sth back to</i>" + HR +
     "<b>Assimilate × integrate</b><br>• <i>assimilate</i> = volverse igual a la mayoría, perdiendo la cultura de origen<br>• <i>integrate</i> = formar parte, manteniendo la propia identidad<br>• Sustantivos: <i>assimilation, integration, displacement, emigration / immigration</i>" + HR +
     "<b>Emigrate × immigrate × migrate</b><br>• <i>emigrate <b>from</b></i> (salir) · <i>immigrate <b>to</b></i> (llegar) · <i>migrate</i> (desplazarse, también animales) · <i>expat</i> (informal, trabajador en el extranjero)",
  en="<i>a strong sense of belonging · cultural heritage · mixed ancestry · urban upbringing · deep-rooted</i>" + HR +
     "<i>put down roots · feel uprooted · be rooted in · go back to your roots</i>" + HR +
     "<i>assimilate</i> (lose) × <i>integrate</i> (keep)" + HR +
     "<i>emigrate from · immigrate to · migrate · expat</i>",
 ),
 leitura=dict(
  tit="The Basque diaspora: keeping a culture alive far from home",
  texto="Few small nations have a diaspora as widespread or as well organised as the Basques. Between the nineteenth and mid-twentieth centuries, hundreds of thousands emigrated from the Basque Country and Navarra, driven by poverty, inheritance laws that left younger children without land, and later by the Spanish Civil War. They settled mainly in Argentina, Uruguay, Chile, Mexico and the western United States, where many found work as shepherds.\nWhat is remarkable is how firmly these communities have held on to their cultural heritage. Across the Americas there are more than 150 Basque clubs, known as euskal etxeak, where descendants meet to dance, cook, play pelota and, increasingly, study the Basque language. In Boise, Idaho, a city with a deep-rooted Basque community, a festival called Jaialdi attracts thousands of visitors every five years.\nResearchers have observed an interesting phenomenon among the third and fourth generations. Many grew up speaking only Spanish or English, with little interest in their ancestry. Yet in adulthood, a significant number have chosen to \"go back to their roots\", travelling to the villages their great-grandparents left and even applying for Spanish citizenship.\nThis renewed interest has been supported by the Basque government, which offers scholarships, online language courses and exchange programmes for young people of Basque descent.\nThe diaspora also challenges simple ideas about identity. Most members do not see any contradiction in feeling both Argentinian and Basque, or American and Basque. Their identity is not a matter of choosing one country over another, but of carrying several belongings at once.",
  perguntas=[
   ["Why did many Basques emigrate?", "poverty, inheritance laws and later the Civil War", ["poverty, inheritance laws and later the Civil War", "to study abroad", "because of tourism"]],
   ["What work did many find in the western United States?", "as shepherds", ["as shepherds", "as bankers", "as fishermen in Alaska"]],
   ["What are euskal etxeak?", "Basque clubs where descendants meet", ["Basque clubs where descendants meet", "Basque restaurants in Spain", "language schools in Navarra"]],
   ["What have many third- and fourth-generation descendants done?", "gone back to their roots", ["gone back to their roots", "forgotten their ancestry completely", "moved to Asia"]],
   ["How do most diaspora members see their identity?", "as carrying several belongings at once", ["as carrying several belongings at once", "as a choice between two countries", "as purely Basque"]],
  ],
  glossario=[["widespread", "disseminado", "extendido", "found in many places"], ["inheritance", "herança", "herencia", "property received when someone dies"], ["shepherd", "pastor", "pastor", "a person who looks after sheep"], ["descendant", "descendente", "descendiente", "a person related to someone who lived long ago"], ["of Basque descent", "de ascendência basca", "de ascendencia vasca", "with Basque ancestors"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um texto (cerca de 140 palavras) sobre as suas raízes e a sua identidade: a sua ascendência, a sua criação, onde você sente que pertence e se você se considera integrado ou assimilado no lugar onde vive. Use pelo menos oito palavras ou expressões da lição.",
   es="Escribe un texto (unas 140 palabras) sobre tus raíces y tu identidad: tu ascendencia, tu crianza, dónde sientes que perteneces y si te consideras integrado o asimilado en el lugar donde vives. Usa al menos ocho palabras o expresiones de la lección.",
   en="Write a text (about 140 words) about your roots and your identity: your ancestry, your upbringing, where you feel you belong and whether you consider yourself integrated or assimilated where you live. Use at least eight words or expressions from the lesson."),
  min=130, usar=["ancestry", "upbringing", "roots", "sense of belonging", "cultural heritage", "uprooted", "put down roots", "integrate", "hybrid identity"],
  modelo="My ancestry is a typical Brazilian mixture: Portuguese on my father's side, Italian and Indigenous on my mother's. My upbringing in a big city meant that I never thought much about my roots — everyone around me came from somewhere else.\nIt was only when I moved to Spain that I began to think about my sense of belonging. In Navarra, people are very attached to their cultural heritage: festivals, songs and recipes have been passed down for centuries. At first I felt uprooted and slightly invisible.\nNow, after two years, I think I've started to put down roots. I've made friends, joined a local choir and even started learning Basque. Still, I don't want to lose my Brazilian side. My aim is to integrate, not to assimilate. I'd describe myself as having a hybrid identity — and I've come to see that as a strength.",
  dicas=dict(pt="My ancestry is…: … on my father's side, … on my mother's · My upbringing in… meant that I never thought much about my roots · It was only when… that I began to think about my sense of belonging · … very attached to their cultural heritage · At first I felt uprooted… · Now… I've started to put down roots · My aim is to integrate, not to assimilate · I'd describe myself as having a hybrid identity", es="My ancestry is…: … on my father's side, … on my mother's · My upbringing in… meant that I never thought much about my roots · It was only when… that I began to think about my sense of belonging · … very attached to their cultural heritage · At first I felt uprooted… · Now… I've started to put down roots · My aim is to integrate, not to assimilate · I'd describe myself as having a hybrid identity", en="My ancestry is…: … on my father's side, … on my mother's · My upbringing in… meant that I never thought much about my roots · It was only when… that I began to think about my sense of belonging · … very attached to their cultural heritage · At first I felt uprooted… · Now… I've started to put down roots · My aim is to integrate, not to assimilate · I'd describe myself as having a hybrid identity"),
 ),
 ex=[
  ["My cousin has just traced our family tree ___ to the seventeenth century.", "back", ["back", "up", "over"]],
  ["Our ___ are all in the Baztan valley.", "roots", ["roots", "routes", "roofs"]],
  ["My ___ is much more mixed.", "ancestry", ["ancestry", "ancestor", "ancient"]],
  ["Do you feel a strong sense of ___ to any of those cultures?", "belonging", ["belonging", "belongings", "belong"]],
  ["My ___ was very urban.", "upbringing", ["upbringing", "bringing up of", "upgrading"]],
  ["São Paulo is such a melting ___.", "pot", ["pot", "point", "plate"]],
  ["Traditions are deep-___.", "rooted", ["rooted", "routed", "rotted"]],
  ["People are very proud of their cultural ___.", "heritage", ["heritage", "hermitage", "heredity"]],
  ["At first I felt ___.", "uprooted", ["uprooted", "rooted", "upset of"]],
  ["I'm starting to put ___ roots here.", "down", ["down", "up", "on"]],
  ["I'd rather ___ than assimilate.", "integrate", ["integrate", "integral", "integrity"]],
  ["The ___ often keeps traditions alive more faithfully.", "diaspora", ["diaspora", "dispersion", "disparity"]],
 ],
 ex2=[
  ["My grandfather emigrated ___ Spain in 1950.", "from", ["from", "to", "of"]],
  ["Thousands of people immigrated ___ Argentina.", "to", ["to", "from", "at"]],
  ["The festival is firmly rooted ___ local tradition.", "in", ["in", "on", "at"]],
  ["She went back to her ___ and moved to her grandmother's village.", "roots", ["roots", "routes", "roofs"]],
  ["He has a growing ___ of identity as a European.", "sense", ["sense", "sensation", "sensibility"]],
  ["Birds ___ south every winter.", "migrate", ["migrate", "emigrate", "immigrate"]],
  ["Full ___ means losing your original culture.", "assimilation", ["assimilation", "integration", "association"]],
  ["She is of Irish ___.", "descent", ["descent", "decent", "dissent"]],
 ],
 falar=[
  ["Our roots are all in the Baztan valley.", "As nossas raízes estão todas no vale de Baztan.", "Todas nuestras raíces están en el valle de Baztán."],
  ["My ancestry is much more mixed.", "A minha ascendência é bem mais misturada.", "Mi ascendencia es mucho más mezclada."],
  ["Do you feel a strong sense of belonging to any of those cultures?", "Você sente um forte sentimento de pertencimento a alguma dessas culturas?", "¿Sientes un fuerte sentimiento de pertenencia a alguna de esas culturas?"],
  ["My upbringing was very urban.", "A minha criação foi muito urbana.", "Me crie en un ambiente muy urbano."],
  ["Traditions are deep-rooted here.", "As tradições aqui são profundamente enraizadas.", "Aquí las tradiciones están muy arraigadas."],
  ["At first I felt uprooted.", "No começo me senti desenraizado.", "Al principio me sentí desarraigado."],
  ["I'm starting to put down roots here.", "Estou começando a criar raízes aqui.", "Empiezo a echar raíces aquí."],
  ["I'd rather integrate than assimilate.", "Prefiro me integrar a me assimilar.", "Prefiero integrarme a asimilarme."],
  ["A kind of hybrid identity.", "Uma espécie de identidade híbrida.", "Una especie de identidad híbrida."],
  ["Identity is what you choose to carry with you.", "Identidade é o que você escolhe levar com você.", "La identidad es lo que eliges llevar contigo."],
 ],
 trans=[
  ["neg", "Tomás feels a strong sense of belonging to Brazil.", ["Tomás doesn't feel a strong sense of belonging to Brazil.", "Tomás does not feel a strong sense of belonging to Brazil."]],
  ["perg", "Your cousin has traced your family tree.", ["Has your cousin traced your family tree?"]],
  ["sujeito", "Amaia's great-uncle emigrated to Argentina.", ["Thousands of young Navarrese emigrated to Argentina."], "Thousands of young Navarrese"],
  ["corrigir", "My grandparents emigrated to Spain from Argentina. (they left Spain)", ["My grandparents emigrated from Spain to Argentina."]],
  ["corrigir", "I'm starting to put up roots here.", ["I'm starting to put down roots here."]],
  ["corrigir", "She has a strong feeling of belong.", ["She has a strong sense of belonging."]],
  ["corrigir", "The traditions here are deep-routed.", ["The traditions here are deep-rooted."]],
  ["completar", "(…um caldeirão cultural) …a melting ___", ["pot"]],
  ["completar", "(…a herança cultural deles) …their cultural ___", ["heritage"]],
  ["completar", "(…uma identidade híbrida) …a hybrid ___", ["identity"]],
 ],
))

L.append(dict(
 id=1205, tit="Like a fish out of water: feeling in and out of place", pt="Expressões para falar de adaptação: fit in, stand out, feel at home, feel like an outsider, a fish out of water, find your feet, settle in, learn the ropes, take sth in your stride, go native; e graus de intensidade (slightly, somewhat, utterly, completely)", es="Expresiones para hablar de adaptación: fit in, stand out, feel at home, feel like an outsider, a fish out of water, find your feet, settle in, learn the ropes, take sth in your stride, go native; y grados de intensidad (slightly, somewhat, utterly, completely)", en="Expressions for talking about adapting: fit in, stand out, feel at home, feel like an outsider, a fish out of water, find your feet, settle in, learn the ropes, take sth in your stride, go native; and degrees of intensity (slightly, somewhat, utterly, completely)",
 cenas=[dict(pt="O primeiro dia na empresa", es="El primer día en la empresa", en="The first day at the company"), dict(pt="Seis meses depois", es="Seis meses después", en="Six months later")],
 dlg=[
  ["Amaia", "How was your first week at the engineering firm in Orkoien?", "Como foi a sua primeira semana na empresa de engenharia em Orkoien?", "¿Qué tal tu primera semana en la empresa de ingeniería de Orkoien?"],
  ["Tomás", "Honestly? I felt like a fish out of water. Everyone was speaking Basque at lunch, and I couldn't follow a word.", "Sinceramente? Me senti um peixe fora d'água. Todo mundo falava basco no almoço, e eu não conseguia acompanhar nada.", "¿Sinceramente? Me sentí como pez fuera del agua. Todos hablaban euskera en la comida y no entendía ni una palabra."],
  ["Amaia", "That must have been hard. Did you feel like an outsider?", "Deve ter sido difícil. Você se sentiu um estranho?", "Debió de ser duro. ¿Te sentiste un extraño?"],
  ["Tomás", "Somewhat. I also stood out because I was the only one wearing a tie!", "Um pouco. Também chamei a atenção porque era o único de gravata!", "Algo. ¡También llamaba la atención porque era el único con corbata!"],
  ["Amaia", "Ha! Give it time. You'll find your feet soon.", "Ha! Dê tempo ao tempo. Logo você se ambienta.", "¡Ja! Dale tiempo. Pronto te harás con el sitio."],
  ["Tomás", "My manager says it takes about three months to learn the ropes.", "O meu gerente diz que leva uns três meses para pegar o jeito.", "Mi jefe dice que se tardan unos tres meses en aprender cómo funciona todo."],
  ["Amaia", "And you've always taken change in your stride. You'll be fine.", "E você sempre lidou bem com mudanças. Você vai ficar bem.", "Y tú siempre te has tomado los cambios con calma. Te irá bien."],
  ["Tomás", "I hope so. I'd really like to fit in without pretending to be someone I'm not.", "Espero que sim. Eu queria muito me enturmar sem fingir ser quem não sou.", "Eso espero. Me gustaría mucho encajar sin fingir ser alguien que no soy."],
 ],
 cena2=[
  ["Amaia", "Six months later — look at you! Txapela, Basque greetings and a pintxo in your hand.", "Seis meses depois — olha só para você! Txapela, cumprimentos em basco e um pintxo na mão.", "Seis meses después, ¡mírate! Txapela, saludos en euskera y un pintxo en la mano."],
  ["Tomás", "I've settled in completely. My colleagues joke that I've gone native.", "Eu me adaptei completamente. Os meus colegas brincam que eu virei nativo.", "Me he adaptado por completo. Mis compañeros bromean con que me he vuelto uno más."],
  ["Amaia", "Do you still feel out of place sometimes?", "Você ainda se sente deslocado às vezes?", "¿Todavía te sientes fuera de lugar a veces?"],
  ["Tomás", "Only slightly — usually when they start talking about football from the 1980s!", "Só um pouquinho — geralmente quando começam a falar de futebol dos anos 80!", "Solo un poco: ¡normalmente cuando empiezan a hablar del fútbol de los ochenta!"],
 ],
 voc=[
  ["firm", "empresa", "empresa", "a company"],
  ["a fish out of water", "um peixe fora d'água", "como pez fuera del agua", "someone in an unfamiliar situation"],
  ["follow (a conversation)", "acompanhar (uma conversa)", "seguir (una conversación)", "understand as it continues"],
  ["outsider", "estranho, alguém de fora", "extraño, forastero", "a person not accepted as part of a group"],
  ["somewhat", "um pouco, de certa forma", "algo, en cierta medida", "to some degree"],
  ["stand out", "destacar-se, chamar a atenção", "destacar, llamar la atención", "be very noticeable"],
  ["give it time", "dê tempo ao tempo", "dale tiempo", "be patient"],
  ["find your feet", "ambientar-se", "hacerse con el sitio", "become confident in a new situation"],
  ["learn the ropes", "pegar o jeito, aprender o funcionamento", "aprender cómo funciona todo", "learn how to do a job"],
  ["take sth in your stride", "lidar bem com algo", "tomarse algo con calma", "deal with something calmly"],
  ["fit in", "enturmar-se, encaixar-se", "encajar", "be accepted by a group"],
  ["pretend", "fingir", "fingir", "behave as if something is true when it isn't"],
  ["settle in", "adaptar-se, instalar-se", "adaptarse, instalarse", "become comfortable in a new place"],
  ["go native", "virar nativo", "volverse uno más", "adopt the local way of life completely"],
  ["feel out of place", "sentir-se deslocado", "sentirse fuera de lugar", "feel you don't belong"],
  ["slightly", "levemente, um pouco", "ligeramente, un poco", "a little"],
 ],
 gram=dict(
  pt="<b>Sentir-se dentro ou fora</b><br>• Dentro: <i>fit in · feel at home · settle in · find your feet · blend in · go native</i> (humor)<br>• Fora: <i>feel like an outsider · feel out of place · stand out · a fish out of water · stick out like a sore thumb</i>" + HR +
     "<b>Adaptar-se a algo novo</b><br>• <i>learn the ropes</i> (aprender o funcionamento) · <i>get the hang of sth</i> (pegar o jeito) · <i>take sth in your stride</i> (lidar com calma) · <i>give it time</i>" + HR +
     "<b>Graduar a intensidade</b><br>• Fraco: <i>slightly · a little · somewhat · a bit</i><br>• Médio: <i>quite · fairly · rather</i><br>• Forte: <i>very · really · deeply</i><br>• Absoluto (com adjetivos extremos): <i>completely · utterly · totally · absolutely</i> — <i>utterly lost, completely at home</i>" + HR +
     "<b>Atenção</b><br>• <i>fit in</i> (ser aceito) × <i>fit</i> (servir: <i>the shirt fits</i>)<br>• <i>stand out</i> pode ser positivo (<i>her work stands out</i>) ou negativo",
  es="<b>Sentirse dentro o fuera</b><br>• Dentro: <i>fit in · feel at home · settle in · find your feet · blend in · go native</i> (humor)<br>• Fuera: <i>feel like an outsider · feel out of place · stand out · a fish out of water · stick out like a sore thumb</i>" + HR +
     "<b>Adaptarse a algo nuevo</b><br>• <i>learn the ropes</i> (aprender cómo funciona) · <i>get the hang of sth</i> (pillarle el truco) · <i>take sth in your stride</i> (tomárselo con calma) · <i>give it time</i>" + HR +
     "<b>Graduar la intensidad</b><br>• Débil: <i>slightly · a little · somewhat · a bit</i><br>• Medio: <i>quite · fairly · rather</i><br>• Fuerte: <i>very · really · deeply</i><br>• Absoluto (con adjetivos extremos): <i>completely · utterly · totally · absolutely</i> — <i>utterly lost, completely at home</i>" + HR +
     "<b>Atención</b><br>• <i>fit in</i> (ser aceptado) × <i>fit</i> (quedar bien: <i>the shirt fits</i>)<br>• <i>stand out</i> puede ser positivo (<i>her work stands out</i>) o negativo",
  en="<i>fit in · feel at home · settle in · find your feet · go native</i> × <i>feel like an outsider · stand out · a fish out of water</i>" + HR +
     "<i>learn the ropes · get the hang of · take sth in your stride</i>" + HR +
     "<i>slightly · somewhat · quite · rather · deeply · utterly · completely</i>" + HR +
     "<i>fit in</i> × <i>fit</i> · <i>stand out</i> (+/−)",
 ),
 leitura=dict(
  tit="Culture shock: the four stages of adapting",
  texto="Anyone who has moved abroad will be familiar with the emotional rollercoaster that follows. In the 1950s, the anthropologist Kalervo Oberg popularised the term \"culture shock\" to describe it, and later researchers proposed a model with four stages.\nThe first is often called the honeymoon stage. Everything seems fascinating: the food, the architecture, the way people greet each other. Newcomers take small problems in their stride and feel somewhat like explorers.\nThe second stage, frustration, usually begins after a few weeks or months. The novelty wears off, and differences that once seemed charming become irritating. Simple tasks, such as making a phone call or understanding a bill, can feel utterly exhausting. Many people feel like outsiders and miss home intensely. This is when some decide to return.\nThose who stay generally enter the adjustment stage. They begin to learn the ropes, develop routines and make friends. They understand the jokes, or at least why people are laughing. Gradually, they find their feet.\nFinally comes adaptation, sometimes called acceptance. Newcomers feel at home, even if they never completely fit in. Interestingly, many also experience \"reverse culture shock\" when they visit their country of origin: home suddenly feels slightly foreign.\nCritics point out that the model is a simplification. Not everyone goes through all four stages, and the order is not always the same. Personality, language skills and the support of a local network all make a significant difference. Still, many expats say that simply knowing the stages exist helped them understand that their frustration was normal — and temporary.",
  perguntas=[
   ["Who popularised the term \"culture shock\"?", "Kalervo Oberg", ["Kalervo Oberg", "a modern tourist agency", "Sigmund Freud"]],
   ["What characterises the honeymoon stage?", "Everything seems fascinating.", ["Everything seems fascinating.", "Everything is irritating.", "People want to go home."]],
   ["When do some people decide to return home?", "during the frustration stage", ["during the frustration stage", "during the honeymoon stage", "after full adaptation"]],
   ["What is reverse culture shock?", "Home feels foreign when you visit it.", ["Home feels foreign when you visit it.", "The new country feels like home.", "You forget your language."]],
   ["What do critics say about the model?", "It is a simplification.", ["It is a simplification.", "It is completely accurate.", "It only applies to students."]],
  ],
  glossario=[["rollercoaster", "montanha-russa", "montaña rusa", "a situation with many ups and downs"], ["honeymoon", "lua de mel", "luna de miel", "a happy early period"], ["novelty", "novidade", "novedad", "the quality of being new"], ["wear off", "passar, perder o efeito", "pasarse, desaparecer", "gradually disappear"], ["reverse", "inverso", "inverso", "opposite"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um relato (cerca de 140 palavras) sobre uma situação em que você se sentiu um peixe fora d'água (um novo emprego, uma escola, um país, um grupo) e como você se adaptou. Use pelo menos sete expressões da lição e três advérbios de intensidade diferentes.",
   es="Escribe un relato (unas 140 palabras) sobre una situación en la que te sentiste como pez fuera del agua (un nuevo trabajo, una escuela, un país, un grupo) y cómo te adaptaste. Usa al menos siete expresiones de la lección y tres adverbios de intensidad distintos.",
   en="Write an account (about 140 words) of a situation in which you felt like a fish out of water (a new job, school, country or group) and how you adapted. Use at least seven expressions from the lesson and three different intensity adverbs."),
  min=130, usar=["a fish out of water", "stood out", "felt like an outsider", "learn the ropes", "find my feet", "fit in", "settled in", "utterly", "slightly"],
  modelo="When I started my engineering course, I felt like a fish out of water. Most of my classmates were five years younger than me and had studied together at school, so they already knew each other. I stood out immediately: I was the only one with a Brazilian accent, and the only one who asked so many questions.\nFor the first few weeks, I felt like an outsider and was utterly exhausted by the end of each day. It took me a while to learn the ropes — how the online platform worked, which professors expected formal emails, and where to find the best coffee.\nGradually, I started to find my feet. Joining a study group made a huge difference, and I began to fit in without changing who I was. By the second term, I had settled in completely. Now I only feel slightly out of place when they talk about TV programmes from their childhood.",
  dicas=dict(pt="When I started…, I felt like a fish out of water · I stood out immediately: … · For the first few weeks, I felt like an outsider and was utterly… · It took me a while to learn the ropes — … · Gradually, I started to find my feet · …I began to fit in without… · By…, I had settled in completely · Now I only feel slightly…", es="When I started…, I felt like a fish out of water · I stood out immediately: … · For the first few weeks, I felt like an outsider and was utterly… · It took me a while to learn the ropes — … · Gradually, I started to find my feet · …I began to fit in without… · By…, I had settled in completely · Now I only feel slightly…", en="When I started…, I felt like a fish out of water · I stood out immediately: … · For the first few weeks, I felt like an outsider and was utterly… · It took me a while to learn the ropes — … · Gradually, I started to find my feet · …I began to fit in without… · By…, I had settled in completely · Now I only feel slightly…"),
 ),
 ex=[
  ["How was your first week at the engineering ___ in Orkoien?", "firm", ["firm", "farm", "form"]],
  ["I felt like a fish out of ___.", "water", ["water", "waters", "sea"]],
  ["Everyone was speaking Basque at lunch, and I couldn't ___ a word.", "follow", ["follow", "fallow", "fellow"]],
  ["Did you feel like an ___?", "outsider", ["outsider", "outside", "outskirt"]],
  ["I also stood ___ because I was the only one wearing a tie!", "out", ["out", "up", "off"]],
  ["Give it time. You'll find your ___ soon.", "feet", ["feet", "foot", "feat"]],
  ["It takes about three months to learn the ___.", "ropes", ["ropes", "robes", "roles"]],
  ["You've always taken change in your ___.", "stride", ["stride", "strike", "stripe"]],
  ["I'd really like to fit ___ without pretending.", "in", ["in", "on", "up"]],
  ["I've settled ___ completely.", "in", ["in", "on", "down of"]],
  ["My colleagues joke that I've gone ___.", "native", ["native", "nation", "natural"]],
  ["Do you still feel out of ___ sometimes?", "place", ["place", "space", "plate"]],
 ],
 ex2=[
  ["She was ___ exhausted after her first day in Bilbao.", "utterly", ["utterly", "slightly", "somewhat of"]],
  ["The new software is ___ complicated, but I'm getting used to it.", "somewhat", ["somewhat", "utterly", "absolute"]],
  ["It took me a week to get the ___ of the new system.", "hang", ["hang", "hand", "hung"]],
  ["Her painting really stands ___ from the others.", "out", ["out", "off", "up"]],
  ["He stuck out like a sore ___ in his bright orange suit.", "thumb", ["thumb", "finger", "toe"]],
  ["The jacket doesn't ___ me any more; it's too small.", "fit", ["fit", "fit in", "suit in"]],
  ["Moving abroad was a shock, but she took it in her ___.", "stride", ["stride", "strike", "string"]],
  ["Spies try to blend ___ with the crowd.", "in", ["in", "out", "up"]],
 ],
 falar=[
  ["How was your first week at the engineering firm?", "Como foi a sua primeira semana na empresa de engenharia?", "¿Qué tal tu primera semana en la empresa de ingeniería?"],
  ["Honestly? I felt like a fish out of water.", "Sinceramente? Me senti um peixe fora d'água.", "¿Sinceramente? Me sentí como pez fuera del agua."],
  ["Did you feel like an outsider?", "Você se sentiu um estranho?", "¿Te sentiste un extraño?"],
  ["I stood out because I was the only one wearing a tie!", "Chamei a atenção porque era o único de gravata!", "¡Llamaba la atención porque era el único con corbata!"],
  ["Give it time. You'll find your feet soon.", "Dê tempo ao tempo. Logo você se ambienta.", "Dale tiempo. Pronto te harás con el sitio."],
  ["It takes about three months to learn the ropes.", "Leva uns três meses para pegar o jeito.", "Se tardan unos tres meses en aprender cómo funciona todo."],
  ["You've always taken change in your stride.", "Você sempre lidou bem com mudanças.", "Tú siempre te has tomado los cambios con calma."],
  ["I'd like to fit in without pretending to be someone I'm not.", "Eu queria me enturmar sem fingir ser quem não sou.", "Me gustaría encajar sin fingir ser alguien que no soy."],
  ["I've settled in completely.", "Eu me adaptei completamente.", "Me he adaptado por completo."],
  ["My colleagues joke that I've gone native.", "Os meus colegas brincam que eu virei nativo.", "Mis compañeros bromean con que me he vuelto uno más."],
 ],
 trans=[
  ["neg", "Tomás felt like an outsider.", ["Tomás didn't feel like an outsider.", "Tomás did not feel like an outsider."]],
  ["perg", "Tomás has settled in completely.", ["Has Tomás settled in completely?"]],
  ["sujeito", "Tomás stood out at the firm.", ["The two new engineers from Brazil stood out at the firm."], "The two new engineers from Brazil"],
  ["corrigir", "I felt like a fish out of the sea.", ["I felt like a fish out of water."]],
  ["corrigir", "It takes three months to learn the ropes of. (remove the extra word)", ["It takes three months to learn the ropes."]],
  ["corrigir", "I'd like to fit without pretending. (be accepted)", ["I'd like to fit in without pretending."]],
  ["corrigir", "She was very exhausted. (extreme adjective)", ["She was utterly exhausted.", "She was completely exhausted.", "She was absolutely exhausted."]],
  ["completar", "(…aprender como funciona o trabalho) …learn the ___", ["ropes"]],
  ["completar", "(…lidar bem com a mudança) …take change in your ___", ["stride"]],
  ["completar", "(…se sentir deslocado) …feel out of ___", ["place"]],
 ],
))

ES = {
 "…estou saindo com alguém de Estella": "…estoy saliendo con alguien de Estella",
 "…tem gosto de casa": "…sabe a casa",
 "…só estou sendo educado": "…solo estoy siendo educado",
 "…a regra do impedimento": "…la regla del fuera de juego",
 "…um turista me pediu informações": "…un turista me preguntó cómo llegar",
 "…sentir-se um morador de verdade": "…sentirse un auténtico vecino",
 "…escondido de mim": "…a mis espaldas",
 "…me sentindo excluído": "…sintiéndome excluido",
 "…manchas de café": "…manchas de café",
 "…um caldeirão cultural": "…un crisol de culturas",
 "…a herança cultural deles": "…su patrimonio cultural",
 "…uma identidade híbrida": "…una identidad híbrida",
 "…aprender como funciona o trabalho": "…aprender cómo funciona todo",
 "…lidar bem com a mudança": "…tomarse los cambios con calma",
 "…se sentir deslocado": "…sentirse fuera de lugar",
}

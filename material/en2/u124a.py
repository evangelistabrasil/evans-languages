# Evans Languages — inglês v2 · C1 · Unidade 124 "O trabalho no futuro" · lições 1231–1235
L = []
HR = '<hr class="gram-sep">'

L.append(dict(
 id=1231, tit="AI is bound to change our jobs, and the factory is set to close", pt="Futuro com certeza e horário: be bound to / be certain to (certeza), be likely / unlikely to (probabilidade), be set to (previsto, jornalístico), be due to (programado, com horário), e a diferença entre will, be going to e essas estruturas", es="Futuro con certeza y calendario: be bound to / be certain to (certeza), be likely / unlikely to (probabilidad), be set to (previsto, periodístico), be due to (programado, con horario), y la diferencia entre will, be going to y estas estructuras", en="The future with certainty and scheduling: be bound to / be certain to (certainty), be likely / unlikely to (probability), be set to (expected, journalistic), be due to (scheduled), and the difference between will, be going to and these structures",
 cenas=[dict(pt="A notícia da fábrica", es="La noticia de la fábrica", en="The factory news"), dict(pt="A reunião marcada", es="La reunión prevista", en="The scheduled meeting")],
 dlg=[
  ["Iker", "Have you seen the news? The old car-parts factory in Landaben is set to close next year.", "Você viu a notícia? A antiga fábrica de autopeças em Landaben deve fechar no ano que vem.", "¿Has visto la noticia? La antigua fábrica de piezas de coche de Landaben va a cerrar el año que viene."],
  ["Tomás", "I'm not surprised. With so much automation, more factories are bound to close.", "Não estou surpreso. Com tanta automação, mais fábricas certamente vão fechar.", "No me sorprende. Con tanta automatización, seguro que cierran más fábricas."],
  ["Iker", "What will happen to the four hundred workers?", "O que vai acontecer com os quatrocentos trabalhadores?", "¿Qué pasará con los cuatrocientos trabajadores?"],
  ["Tomás", "Some are likely to move to the new battery plant, but the older ones are unlikely to find similar jobs.", "Alguns provavelmente vão para a nova fábrica de baterias, mas os mais velhos dificilmente vão encontrar empregos parecidos.", "Es probable que algunos pasen a la nueva planta de baterías, pero es poco probable que los mayores encuentren trabajos parecidos."],
  ["Iker", "The government is due to announce a retraining plan on Friday.", "O governo deve anunciar um plano de requalificação na sexta.", "El Gobierno tiene previsto anunciar un plan de reciclaje profesional el viernes."],
  ["Tomás", "That's bound to help, but only if the courses are practical.", "Isso certamente vai ajudar, mas só se os cursos forem práticos.", "Eso seguro que ayuda, pero solo si los cursos son prácticos."],
  ["Iker", "Do you think AI will replace engineers like us too?", "Você acha que a IA vai substituir engenheiros como nós também?", "¿Crees que la IA también sustituirá a ingenieros como nosotros?"],
  ["Tomás", "It's certain to change our jobs. But I'm going to make sure I learn to work with it, not against it.", "Com certeza vai mudar os nossos empregos. Mas vou garantir que aprenda a trabalhar com ela, não contra ela.", "Seguro que cambiará nuestro trabajo. Pero me voy a asegurar de aprender a trabajar con ella, no contra ella."],
 ],
 cena2=[
  ["Maite", "Tomás, the meeting with the battery company is due to start at ten.", "Tomás, a reunião com a empresa de baterias está marcada para começar às dez.", "Tomás, la reunión con la empresa de baterías está prevista para las diez."],
  ["Tomás", "And their CEO is due to arrive from Munich at nine thirty, right?", "E o CEO deles deve chegar de Munique às nove e meia, certo?", "Y su director general tiene que llegar de Múnich a las nueve y media, ¿no?"],
  ["Maite", "Yes, but with this fog, the flight is likely to be delayed.", "Sim, mas com essa neblina, o voo provavelmente vai atrasar.", "Sí, pero con esta niebla, es probable que el vuelo se retrase."],
  ["Tomás", "Then we're bound to start late. I'll get more coffee.", "Então certamente vamos começar atrasados. Vou buscar mais café.", "Entonces seguro que empezamos tarde. Voy a por más café."],
 ],
 voc=[
  ["car parts", "autopeças", "piezas de coche", "pieces used to build cars"],
  ["be set to", "estar previsto para, dever", "estar previsto que", "be expected to happen"],
  ["automation", "automação", "automatización", "the use of machines instead of people"],
  ["be bound to", "certamente vai", "seguro que", "be certain to happen"],
  ["be likely to", "provavelmente vai", "es probable que", "be probable"],
  ["be unlikely to", "dificilmente vai", "es poco probable que", "be improbable"],
  ["battery plant", "fábrica de baterias", "planta de baterías", "a factory that makes batteries"],
  ["be due to", "estar marcado para", "estar previsto para", "be scheduled to happen"],
  ["retraining", "requalificação", "reciclaje profesional", "learning new skills for a new job"],
  ["practical", "prático", "práctico", "useful in real situations"],
  ["replace", "substituir", "sustituir", "take the place of"],
  ["be certain to", "com certeza vai", "es seguro que", "be sure to happen"],
  ["CEO", "diretor executivo", "director general", "the head of a company"],
  ["fog", "neblina", "niebla", "thick cloud near the ground"],
  ["delay", "atrasar", "retrasar", "make late"],
  ["announce", "anunciar", "anunciar", "make public"],
 ],
 gram=dict(
  pt="<b>Certeza e probabilidade</b><br>• <i>be bound to / be certain to / be sure to</i> (certeza): <i>More factories are bound to close.</i><br>• <i>be likely to</i> (provável) × <i>be unlikely to</i> (improvável): <i>The older workers are unlikely to find similar jobs.</i><br>• Também: <i>It's likely that… · There's every chance that…</i>" + HR +
     "<b>Planejado e programado</b><br>• <i>be set to</i> (previsto, muito usado em notícias): <i>The factory is set to close next year.</i><br>• <i>be due to</i> (programado, com horário): <i>The meeting is due to start at ten. · The CEO is due to arrive at 9.30.</i><br>• <i>be due</i> sem verbo: <i>The baby is due in May. · The rent is due on Friday.</i>" + HR +
     "<b>Comparação com will / going to</b><br>• <i>will</i>: previsão geral, decisão agora · <i>going to</i>: intenção, evidência · <i>bound / likely / set / due</i>: mais precisos e formais" + HR +
     "<b>Atenção</b><br>• <i>be likely to do</i> (✘ <i>be likely doing</i>) · <i>be due to</i> (programado) ≠ <i>due to</i> (por causa de)",
  es="<b>Certeza y probabilidad</b><br>• <i>be bound to / be certain to / be sure to</i> (certeza): <i>More factories are bound to close.</i><br>• <i>be likely to</i> (probable) × <i>be unlikely to</i> (improbable): <i>The older workers are unlikely to find similar jobs.</i><br>• También: <i>It's likely that… · There's every chance that…</i>" + HR +
     "<b>Previsto y programado</b><br>• <i>be set to</i> (previsto, muy usado en noticias): <i>The factory is set to close next year.</i><br>• <i>be due to</i> (programado, con horario): <i>The meeting is due to start at ten. · The CEO is due to arrive at 9.30.</i><br>• <i>be due</i> sin verbo: <i>The baby is due in May. · The rent is due on Friday.</i>" + HR +
     "<b>Comparación con will / going to</b><br>• <i>will</i>: predicción general, decisión en el momento · <i>going to</i>: intención, evidencia · <i>bound / likely / set / due</i>: más precisos y formales" + HR +
     "<b>Atención</b><br>• <i>be likely to do</i> (✘ <i>be likely doing</i>) · <i>be due to</i> (programado) ≠ <i>due to</i> (debido a)",
  en="<i>be bound to · be certain to · be likely / unlikely to</i>" + HR +
     "<i>be set to</i> (news) · <i>be due to</i> (schedule) · <i>The baby is due in May</i>" + HR +
     "will · going to · bound / likely / set / due" + HR +
     "<i>be likely to do · be due to ≠ due to</i>",
 ),
 leitura=dict(
  tit="News report: Landaben factory set to close as automation advances",
  texto="One of Navarra's oldest car-parts factories is set to close by the end of next year, the company announced yesterday. The plant in Landaben, which has operated since 1978, currently employs around four hundred people.\nIn a statement, the company said that \"increasing automation and changes in the car industry\" had made the factory no longer competitive. Production is due to move to a highly automated plant in Eastern Europe, where fewer than eighty workers are expected to produce the same number of parts.\nUnions reacted angrily. \"This decision is bound to have a devastating effect on dozens of families,\" said a spokesperson. \"Many of these workers are over fifty and are unlikely to find similar jobs in the region.\"\nThe news is not entirely negative, however. A new electric-battery plant, which is set to open just ten kilometres away in 2028, is likely to create around six hundred jobs. Regional authorities are due to present a retraining programme on Friday, designed to help former factory workers gain the technical skills the new plant will require.\nEconomists say the closure reflects a wider trend. As robots and artificial intelligence become cheaper and more capable, many routine manufacturing jobs are certain to disappear. At the same time, new roles in maintenance, programming and quality control are likely to emerge. The challenge, experts agree, is ensuring that workers are not left behind during the transition.\n\"The future of work is not something that will simply happen to us,\" said one regional official. \"It is something we are going to have to plan for.\"",
  perguntas=[
   ["When is the factory set to close?", "by the end of next year", ["by the end of next year", "next week", "in 1978"]],
   ["Where is production due to move?", "to a highly automated plant in Eastern Europe", ["to a highly automated plant in Eastern Europe", "to Pamplona city centre", "to a plant in Brazil"]],
   ["Why are many older workers unlikely to find similar jobs?", "They are over fifty.", ["They are over fifty.", "They don't want to work.", "There are no jobs at all."]],
   ["How many jobs is the battery plant likely to create?", "around six hundred", ["around six hundred", "around eighty", "around four thousand"]],
   ["What does the official say about the future of work?", "It is something we have to plan for.", ["It is something we have to plan for.", "It will simply happen to us.", "It is not important."]],
  ],
  glossario=[["competitive", "competitivo", "competitivo", "able to compete successfully"], ["union", "sindicato", "sindicato", "an organisation that protects workers"], ["spokesperson", "porta-voz", "portavoz", "a person who speaks for a group"], ["emerge", "surgir", "surgir", "appear"], ["leave behind", "deixar para trás", "dejar atrás", "fail to include"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva uma pequena notícia (cerca de 130 palavras) sobre uma mudança prevista na sua cidade ou setor de trabalho (uma empresa que abre ou fecha, um novo serviço). Use be set to, be due to, be bound to, be likely to e be unlikely to.",
   es="Escribe una breve noticia (unas 130 palabras) sobre un cambio previsto en tu ciudad o sector laboral (una empresa que abre o cierra, un nuevo servicio). Usa be set to, be due to, be bound to, be likely to y be unlikely to.",
   en="Write a short news report (about 130 words) about an expected change in your town or work sector (a company opening or closing, a new service). Use be set to, be due to, be bound to, be likely to and be unlikely to."),
  min=120, usar=["is set to", "is due to", "is bound to", "is likely to", "are unlikely to", "according to", "expected to", "next year"],
  modelo="New tech centre set to open in Irurtzun\nA technology centre for small businesses is set to open in Irurtzun next year, according to the town council. The building, a former railway warehouse, is due to be renovated this summer, and the first companies are expected to move in by October.\nThe project is bound to attract young professionals who currently commute to Pamplona every day. The council says it is likely to create around forty jobs in its first two years, mainly in software development and digital marketing.\nNot everyone is convinced. Some local shop owners believe that the new jobs are unlikely to benefit traditional businesses. \"We need customers, not just offices,\" said one baker.\nThe mayor is due to present the full plan at a public meeting on 12 March.",
  dicas=dict(pt="Título · X is set to open in… next year, according to… · The building… is due to be renovated… · …are expected to… by… · The project is bound to attract… · …says it is likely to create… · Some… believe that… are unlikely to… · The mayor is due to present…", es="Título · X is set to open in… next year, according to… · The building… is due to be renovated… · …are expected to… by… · The project is bound to attract… · …says it is likely to create… · Some… believe that… are unlikely to… · The mayor is due to present…", en="Title · X is set to open in… next year, according to… · The building… is due to be renovated… · …are expected to… by… · The project is bound to attract… · …says it is likely to create… · Some… believe that… are unlikely to… · The mayor is due to present…"),
 ),
 ex=[
  ["The old car-parts factory is ___ to close next year.", "set", ["set", "sit", "settled"]],
  ["With so much automation, more factories are ___ to close.", "bound", ["bound", "bond", "found"]],
  ["Some are ___ to move to the new battery plant.", "likely", ["likely", "like", "likeable"]],
  ["The older ones are ___ to find similar jobs.", "unlikely", ["unlikely", "unlike", "unlikable"]],
  ["The government is ___ to announce a retraining plan on Friday.", "due", ["due", "dew", "done"]],
  ["…a ___ plan on Friday.", "retraining", ["retraining", "restraining", "retreating"]],
  ["That's bound to help, but only if the courses are ___.", "practical", ["practical", "practise", "practically"]],
  ["Do you think AI will ___ engineers like us too?", "replace", ["replace", "relapse", "rely"]],
  ["It's ___ to change our jobs.", "certain", ["certain", "certainly", "certainty"]],
  ["The meeting is due to ___ at ten.", "start", ["start", "starting", "started"]],
  ["With this fog, the flight is likely to be ___.", "delayed", ["delayed", "delay", "delaying"]],
  ["Then we're bound ___ start late.", "to", ["to", "for", "that"]],
 ],
 ex2=[
  ["The baby is ___ in May.", "due", ["due", "set", "bound"]],
  ["The rent is due ___ Friday.", "on", ["on", "in", "at"]],
  ["Prices are likely ___ rise next year.", "to", ["to", "that", "of"]],
  ["The new law is set ___ come into force in January.", "to", ["to", "for", "that"]],
  ["There's every ___ that the project will succeed.", "chance", ["chance", "change", "choice"]],
  ["It's ___ to rain later, so take an umbrella.", "bound", ["bound", "due", "set"]],
  ["The train is ___ to arrive at 14.25.", "due", ["due", "bound", "likely of"]],
  ["She's ___ to win; she's the best player by far.", "certain", ["certain", "uncertain", "certainly"]],
 ],
 falar=[
  ["The old car-parts factory is set to close next year.", "A antiga fábrica de autopeças deve fechar no ano que vem.", "La antigua fábrica de piezas de coche va a cerrar el año que viene."],
  ["More factories are bound to close.", "Mais fábricas certamente vão fechar.", "Seguro que cierran más fábricas."],
  ["Some are likely to move to the new battery plant.", "Alguns provavelmente vão para a nova fábrica de baterias.", "Es probable que algunos pasen a la nueva planta de baterías."],
  ["The older ones are unlikely to find similar jobs.", "Os mais velhos dificilmente vão encontrar empregos parecidos.", "Es poco probable que los mayores encuentren trabajos parecidos."],
  ["The government is due to announce a retraining plan on Friday.", "O governo deve anunciar um plano de requalificação na sexta.", "El Gobierno tiene previsto anunciar un plan de reciclaje el viernes."],
  ["Do you think AI will replace engineers like us too?", "Você acha que a IA vai substituir engenheiros como nós também?", "¿Crees que la IA también sustituirá a ingenieros como nosotros?"],
  ["It's certain to change our jobs.", "Com certeza vai mudar os nossos empregos.", "Seguro que cambiará nuestro trabajo."],
  ["The meeting is due to start at ten.", "A reunião está marcada para começar às dez.", "La reunión está prevista para las diez."],
  ["With this fog, the flight is likely to be delayed.", "Com essa neblina, o voo provavelmente vai atrasar.", "Con esta niebla, es probable que el vuelo se retrase."],
  ["Then we're bound to start late.", "Então certamente vamos começar atrasados.", "Entonces seguro que empezamos tarde."],
 ],
 trans=[
  ["neg", "The factory is set to close next year.", ["The factory isn't set to close next year.", "The factory is not set to close next year."]],
  ["perg", "The meeting is due to start at ten.", ["Is the meeting due to start at ten?"]],
  ["sujeito", "Tomás is bound to start late.", ["All the engineers at the plant are bound to start late."], "All the engineers at the plant"],
  ["corrigir", "The flight is likely being delayed.", ["The flight is likely to be delayed."]],
  ["corrigir", "The meeting is due starting at ten.", ["The meeting is due to start at ten."]],
  ["corrigir", "More factories are bounded to close.", ["More factories are bound to close."]],
  ["corrigir", "The older workers are not likely finding jobs.", ["The older workers are not likely to find jobs.", "The older workers are unlikely to find jobs."]],
  ["completar", "(…um plano de requalificação) …a retraining ___", ["plan"]],
  ["completar", "(…a nova fábrica de baterias) …the new battery ___", ["plant"]],
  ["completar", "(…a antiga fábrica de autopeças) …the old car-parts ___", ["factory"]],
 ],
))

L.append(dict(
 id=1232, tit="The company is on the verge of a breakthrough — and the minister is to visit", pt="Futuro iminente e formal: be about to, be on the verge / brink / point of + -ing, be poised to, be on the point of; be to + infinitivo para planos oficiais, ordens e destino (The minister is to visit…, You are to report at nine, He was never to return); e em condicionais formais (If we are to succeed…)", es="Futuro inminente y formal: be about to, be on the verge / brink / point of + -ing, be poised to; be to + infinitivo para planes oficiales, órdenes y destino (The minister is to visit…, You are to report at nine, He was never to return); y en condicionales formales (If we are to succeed…)", en="Imminent and formal future: be about to, be on the verge / brink / point of + -ing, be poised to; be to + infinitive for official plans, orders and destiny (The minister is to visit…, You are to report at nine, He was never to return); and in formal conditionals (If we are to succeed…)",
 cenas=[dict(pt="O laboratório de baterias", es="El laboratorio de baterías", en="The battery lab"), dict(pt="A visita oficial", es="La visita oficial", en="The official visit")],
 dlg=[
  ["Maite", "How's the new battery prototype going?", "Como vai o novo protótipo de bateria?", "¿Qué tal va el nuevo prototipo de batería?"],
  ["Tomás", "We're on the verge of a breakthrough. The latest tests show it charges twice as fast.", "Estamos à beira de um grande avanço. Os últimos testes mostram que ele carrega duas vezes mais rápido.", "Estamos al borde de un gran avance. Las últimas pruebas muestran que se carga el doble de rápido."],
  ["Maite", "That's amazing! When will it be ready?", "Isso é incrível! Quando vai estar pronto?", "¡Es increíble! ¿Cuándo estará listo?"],
  ["Tomás", "We're about to start the final safety tests. If we are to meet the deadline, we can't afford any mistakes.", "Estamos prestes a começar os últimos testes de segurança. Se quisermos cumprir o prazo, não podemos nos dar ao luxo de errar.", "Estamos a punto de empezar las pruebas finales de seguridad. Si queremos cumplir el plazo, no podemos permitirnos ningún error."],
  ["Maite", "I heard two competitors are poised to launch similar batteries.", "Ouvi dizer que dois concorrentes estão prontos para lançar baterias parecidas.", "He oído que dos competidores están preparados para lanzar baterías parecidas."],
  ["Tomás", "Yes, and last year we were on the brink of losing the contract because of delays.", "Sim, e no ano passado estivemos à beira de perder o contrato por causa de atrasos.", "Sí, y el año pasado estuvimos a punto de perder el contrato por los retrasos."],
  ["Maite", "Well, by the way, the regional minister is to visit the lab next Thursday.", "Bem, a propósito, o conselheiro regional vai visitar o laboratório na próxima quinta.", "Bueno, por cierto, el consejero regional va a visitar el laboratorio el jueves que viene."],
  ["Tomás", "Next Thursday? Then I was just on the point of booking a holiday — not any more!", "Na próxima quinta? Então eu estava justamente a ponto de reservar umas férias — não mais!", "¿El jueves que viene? Pues estaba a punto de reservar unas vacaciones… ¡ya no!"],
 ],
 cena2=[
  ["Manager", "Everyone, a few instructions. All staff are to wear lab coats during the visit.", "Pessoal, algumas instruções. Toda a equipe deve usar jaleco durante a visita.", "A todos, unas instrucciones. Todo el personal debe llevar bata durante la visita."],
  ["Manager", "Visitors are not to touch the prototype under any circumstances.", "Os visitantes não devem tocar no protótipo em hipótese alguma.", "Los visitantes no deben tocar el prototipo bajo ningún concepto."],
  ["Tomás", "And who is to present the results?", "E quem vai apresentar os resultados?", "¿Y quién va a presentar los resultados?"],
  ["Manager", "You are, Tomás. You're the one who's been working on it day and night.", "Você, Tomás. Você é quem tem trabalhado nisso dia e noite.", "Tú, Tomás. Eres el que ha estado trabajando en ello día y noche."],
 ],
 voc=[
  ["prototype", "protótipo", "prototipo", "a first model of a new product"],
  ["on the verge of", "à beira de", "al borde de", "very close to"],
  ["breakthrough", "grande avanço", "gran avance", "an important discovery"],
  ["charge", "carregar", "cargar", "fill a battery with electricity"],
  ["be about to", "estar prestes a", "estar a punto de", "be going to happen very soon"],
  ["safety test", "teste de segurança", "prueba de seguridad", "a test to check something is safe"],
  ["meet a deadline", "cumprir um prazo", "cumplir un plazo", "finish on time"],
  ["can't afford", "não pode se dar ao luxo de", "no poder permitirse", "be unable to accept the risk of"],
  ["competitor", "concorrente", "competidor", "a rival company"],
  ["be poised to", "estar pronto para", "estar preparado para", "be ready to act soon"],
  ["launch", "lançar", "lanzar", "introduce a new product"],
  ["on the brink of", "à beira de (algo ruim)", "al borde de", "very close to (often a disaster)"],
  ["minister", "ministro, conselheiro", "ministro, consejero", "a member of a government"],
  ["on the point of", "a ponto de", "a punto de", "just about to"],
  ["lab coat", "jaleco", "bata de laboratorio", "a white coat worn in a laboratory"],
  ["under any circumstances", "em hipótese alguma", "bajo ningún concepto", "never"],
 ],
 gram=dict(
  pt="<b>Futuro iminente</b><br>• <i>be about to + infinitivo</i>: <i>We're about to start the tests.</i><br>• <i>be on the verge / brink / point of + -ing / substantivo</i>: <i>on the verge of a breakthrough · on the brink of losing the contract · on the point of booking a holiday</i><br>• <i>brink</i> costuma indicar algo negativo · <i>be poised to</i> (pronto para agir): <i>Competitors are poised to launch…</i>" + HR +
     "<b>be to + infinitivo (formal)</b><br>• Planos oficiais: <i>The minister is to visit the lab next Thursday.</i> (muito usado em notícias)<br>• Ordens e regras: <i>All staff are to wear lab coats. · Visitors are not to touch the prototype.</i><br>• Destino (narrativa): <i>He left Navarra in 1950; he was never to return.</i>" + HR +
     "<b>If + be to (condição necessária)</b><br>• <i>If we are to meet the deadline, we can't afford mistakes.</i> (= se quisermos…)" + HR +
     "<b>Atenção</b><br>• <i>be about to</i> não aceita expressão de tempo: ✘ <i>We're about to start tomorrow.</i> → <i>We're due to start tomorrow.</i>",
  es="<b>Futuro inminente</b><br>• <i>be about to + infinitivo</i>: <i>We're about to start the tests.</i><br>• <i>be on the verge / brink / point of + -ing / sustantivo</i>: <i>on the verge of a breakthrough · on the brink of losing the contract · on the point of booking a holiday</i><br>• <i>brink</i> suele indicar algo negativo · <i>be poised to</i> (preparado para actuar): <i>Competitors are poised to launch…</i>" + HR +
     "<b>be to + infinitivo (formal)</b><br>• Planes oficiales: <i>The minister is to visit the lab next Thursday.</i> (muy usado en noticias)<br>• Órdenes y normas: <i>All staff are to wear lab coats. · Visitors are not to touch the prototype.</i><br>• Destino (narración): <i>He left Navarra in 1950; he was never to return.</i>" + HR +
     "<b>If + be to (condición necesaria)</b><br>• <i>If we are to meet the deadline, we can't afford mistakes.</i> (= si queremos…)" + HR +
     "<b>Atención</b><br>• <i>be about to</i> no admite expresión de tiempo: ✘ <i>We're about to start tomorrow.</i> → <i>We're due to start tomorrow.</i>",
  en="<i>be about to · on the verge / brink / point of -ing · be poised to</i>" + HR +
     "<i>The minister is to visit · Staff are to wear… · Visitors are not to touch · He was never to return</i>" + HR +
     "<i>If we are to meet the deadline, …</i>" + HR +
     "No time expression with <i>be about to</i>",
 ),
 leitura=dict(
  tit="On the verge of a battery revolution?",
  texto="For years, the electric-car industry has been held back by one stubborn problem: batteries. They are heavy, expensive, slow to charge and dependent on scarce materials such as cobalt and lithium. Now, several research teams claim to be on the verge of a breakthrough that could transform not only transport but the way we store energy at home.\nThe most promising technology is the solid-state battery, which replaces the flammable liquid inside conventional batteries with a solid material. In theory, solid-state batteries could charge in minutes, last for many more years and be considerably safer. Several major car manufacturers are poised to launch the first commercial models before the end of the decade.\nThe road to success has not been smooth. In the past, many promising technologies seemed to be on the point of success, only to fail when production moved from the laboratory to the factory. One start-up in California was on the brink of bankruptcy last year after its batteries failed safety tests.\nGovernments are watching closely. The European Commission is to invest billions of euros in battery research over the next five years, and several regions, including Navarra, are competing to host new factories. Officials argue that if Europe is to remain competitive with Asia and North America, it must develop its own battery industry rather than relying on imports.\nFor workers, the stakes are high. A successful battery industry could create thousands of skilled jobs. Yet if the expected breakthrough fails to arrive, or arrives elsewhere first, regions that have bet heavily on it may find themselves left behind.",
  perguntas=[
   ["What problem has held back the electric-car industry?", "batteries", ["batteries", "tyres", "fuel prices"]],
   ["What does a solid-state battery replace?", "the flammable liquid inside conventional batteries", ["the flammable liquid inside conventional batteries", "the car engine", "the electricity network"]],
   ["What happened to many promising technologies in the past?", "They failed when production moved to the factory.", ["They failed when production moved to the factory.", "They were immediately successful.", "They were banned."]],
   ["What is the European Commission to do?", "invest billions in battery research", ["invest billions in battery research", "ban electric cars", "close all factories"]],
   ["What risk do regions face?", "being left behind if the breakthrough fails", ["being left behind if the breakthrough fails", "too many jobs", "too much energy"]],
  ],
  glossario=[["hold back", "frear, impedir", "frenar", "prevent from progressing"], ["scarce", "escasso", "escaso", "rare, not enough"], ["flammable", "inflamável", "inflamable", "easily set on fire"], ["bankruptcy", "falência", "quiebra", "being unable to pay debts"], ["stakes", "o que está em jogo", "lo que está en juego", "what can be won or lost"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um aviso interno (cerca de 120 palavras) de uma empresa sobre uma visita oficial ou um lançamento importante. Use be to para planos e instruções (positivo e negativo), be about to, on the verge of e uma condição com If we are to…",
   es="Escribe un aviso interno (unas 120 palabras) de una empresa sobre una visita oficial o un lanzamiento importante. Usa be to para planes e instrucciones (afirmativo y negativo), be about to, on the verge of y una condición con If we are to…",
   en="Write an internal company notice (about 120 words) about an official visit or an important launch. Use be to for plans and instructions (positive and negative), be about to, on the verge of and a condition with If we are to…"),
  min=110, usar=["is to visit", "are to", "are not to", "about to", "on the verge of", "If we are to", "poised to", "under any circumstances"],
  modelo="To all staff: official visit on Thursday\nAs many of you know, our team is on the verge of completing the new battery prototype, and we are about to begin the final safety tests.\nThe regional minister for industry is to visit the laboratory on Thursday at 11 a.m., together with journalists from two newspapers.\nPlease note the following instructions. All staff are to wear lab coats and identification badges throughout the visit. Visitors are not to enter the testing room under any circumstances.\nTomás Ribeiro is to present the latest results.\nSeveral competitors are poised to launch similar products this year. If we are to secure public funding, this visit must go perfectly.\nThank you for your cooperation.\nMaite Goñi, Operations Manager",
  dicas=dict(pt="Título · As many of you know, our team is on the verge of… and we are about to… · The… is to visit… on… · Please note the following instructions · All staff are to… · Visitors are not to… under any circumstances · X is to present… · Several competitors are poised to… · If we are to…, this visit must… · Thank you for your cooperation", es="Título · As many of you know, our team is on the verge of… and we are about to… · The… is to visit… on… · Please note the following instructions · All staff are to… · Visitors are not to… under any circumstances · X is to present… · Several competitors are poised to… · If we are to…, this visit must… · Thank you for your cooperation", en="Title · As many of you know, our team is on the verge of… and we are about to… · The… is to visit… on… · Please note the following instructions · All staff are to… · Visitors are not to… under any circumstances · X is to present… · Several competitors are poised to… · If we are to…, this visit must… · Thank you for your cooperation"),
 ),
 ex=[
  ["How's the new battery ___ going?", "prototype", ["prototype", "protocol", "prototypes of"]],
  ["We're on the ___ of a breakthrough.", "verge", ["verge", "verse", "virgin"]],
  ["We're on the verge of a ___.", "breakthrough", ["breakthrough", "breakdown", "breakout"]],
  ["The latest tests show it ___ twice as fast.", "charges", ["charges", "changes", "chargers"]],
  ["We're ___ to start the final safety tests.", "about", ["about", "around", "above"]],
  ["If we are ___ meet the deadline, we can't afford any mistakes.", "to", ["to", "for", "-"]],
  ["…we can't ___ any mistakes.", "afford", ["afford", "effort", "allow of"]],
  ["Two competitors are ___ to launch similar batteries.", "poised", ["poised", "posed", "poisoned"]],
  ["We were on the ___ of losing the contract.", "brink", ["brink", "drink", "brick"]],
  ["The regional minister is ___ visit the lab next Thursday.", "to", ["to", "for", "going of"]],
  ["I was just on the ___ of booking a holiday.", "point", ["point", "pint", "paint"]],
  ["All staff are to wear lab ___.", "coats", ["coats", "cots", "coasts"]],
 ],
 ex2=[
  ["Visitors are not ___ touch the prototype.", "to", ["to", "for", "-"]],
  ["He left his village in 1950; he was never ___ return.", "to", ["to", "for", "-"]],
  ["The company is on the brink of ___.", "bankruptcy", ["bankruptcy", "bankrupt", "banking"]],
  ["Hurry up! The train is ___ to leave.", "about", ["about", "due of", "set of"]],
  ["The two countries are on the ___ of war.", "brink", ["brink", "verge of", "edge of"]],
  ["The president ___ to meet the prime minister tomorrow.", "is", ["is", "are", "will"]],
  ["Scientists are on the verge of ___ a cure.", "finding", ["finding", "to find", "find"]],
  ["Under no ___ should you open this door.", "circumstances", ["circumstances", "circumstance", "conditions of"]],
 ],
 falar=[
  ["We're on the verge of a breakthrough.", "Estamos à beira de um grande avanço.", "Estamos al borde de un gran avance."],
  ["The latest tests show it charges twice as fast.", "Os últimos testes mostram que ele carrega duas vezes mais rápido.", "Las últimas pruebas muestran que se carga el doble de rápido."],
  ["We're about to start the final safety tests.", "Estamos prestes a começar os últimos testes de segurança.", "Estamos a punto de empezar las pruebas finales de seguridad."],
  ["If we are to meet the deadline, we can't afford any mistakes.", "Se quisermos cumprir o prazo, não podemos nos dar ao luxo de errar.", "Si queremos cumplir el plazo, no podemos permitirnos ningún error."],
  ["Two competitors are poised to launch similar batteries.", "Dois concorrentes estão prontos para lançar baterias parecidas.", "Dos competidores están preparados para lanzar baterías parecidas."],
  ["Last year we were on the brink of losing the contract.", "No ano passado estivemos à beira de perder o contrato.", "El año pasado estuvimos a punto de perder el contrato."],
  ["The regional minister is to visit the lab next Thursday.", "O conselheiro regional vai visitar o laboratório na próxima quinta.", "El consejero regional va a visitar el laboratorio el jueves que viene."],
  ["I was just on the point of booking a holiday.", "Eu estava justamente a ponto de reservar umas férias.", "Estaba a punto de reservar unas vacaciones."],
  ["All staff are to wear lab coats during the visit.", "Toda a equipe deve usar jaleco durante a visita.", "Todo el personal debe llevar bata durante la visita."],
  ["Visitors are not to touch the prototype under any circumstances.", "Os visitantes não devem tocar no protótipo em hipótese alguma.", "Los visitantes no deben tocar el prototipo bajo ningún concepto."],
 ],
 trans=[
  ["neg", "The minister is to visit the lab.", ["The minister isn't to visit the lab.", "The minister is not to visit the lab."]],
  ["perg", "The team is on the verge of a breakthrough.", ["Is the team on the verge of a breakthrough?"]],
  ["sujeito", "Tomás is to present the results.", ["Tomás and Maite are to present the results."], "Tomás and Maite"],
  ["corrigir", "We're about to start the tests next month.", ["We're due to start the tests next month.", "We're going to start the tests next month."]],
  ["corrigir", "We're on the verge to find a solution.", ["We're on the verge of finding a solution."]],
  ["corrigir", "If we are meeting the deadline, we can't make mistakes. (formal condition)", ["If we are to meet the deadline, we can't make mistakes."]],
  ["corrigir", "Visitors are not touch the prototype.", ["Visitors are not to touch the prototype."]],
  ["completar", "(…um grande avanço) …a ___", ["breakthrough"]],
  ["completar", "(…os testes de segurança) …the safety ___", ["tests"]],
  ["completar", "(…cumprir o prazo do protótipo) …meet the prototype ___", ["deadline"]],
 ],
))

L.append(dict(
 id=1233, tit="Gig workers, side hustles and burnout: the vocabulary of modern work", pt="Vocabulário C1 do trabalho moderno: gig economy, freelance, zero-hours contract, side hustle, portfolio career, remote / hybrid work, automation, redundant (demitido / desnecessário), obsolete, upskill / reskill, burnout, job security, work-life balance, e collocations (job market, labour shortage, career prospects)", es="Vocabulario C1 del trabajo moderno: gig economy, freelance, zero-hours contract, side hustle, portfolio career, remote / hybrid work, automation, redundant (despedido / innecesario), obsolete, upskill / reskill, burnout, job security, work-life balance, y colocaciones (job market, labour shortage, career prospects)", en="C1 vocabulary of modern work: gig economy, freelance, zero-hours contract, side hustle, portfolio career, remote / hybrid work, automation, redundant (dismissed / unnecessary), obsolete, upskill / reskill, burnout, job security, work-life balance, and collocations (job market, labour shortage, career prospects)",
 cenas=[dict(pt="Três amigos, três trabalhos", es="Tres amigos, tres trabajos", en="Three friends, three jobs"), dict(pt="O esgotamento", es="El agotamiento", en="Burnout")],
 dlg=[
  ["Iker", "So, Leire, are you still working as a delivery rider?", "Então, Leire, você ainda trabalha como entregadora?", "Bueno, Leire, ¿sigues trabajando de repartidora?"],
  ["Leire", "Yes, it's gig work — no fixed hours, no job security. Some weeks I earn well, others hardly anything.", "Sim, é trabalho por aplicativo — sem horário fixo, sem estabilidade. Em algumas semanas ganho bem, em outras quase nada.", "Sí, es trabajo por encargo: sin horario fijo, sin estabilidad. Hay semanas que gano bien y otras casi nada."],
  ["Tomás", "I couldn't cope with that uncertainty. I need a regular salary.", "Eu não conseguiria lidar com essa incerteza. Preciso de um salário fixo.", "Yo no podría con esa incertidumbre. Necesito un sueldo fijo."],
  ["Leire", "Well, I've got a side hustle too. I design websites for local shops in the evenings.", "Bem, eu também tenho um trabalho extra. Faço sites para lojas locais à noite.", "Bueno, también tengo un trabajillo extra. Diseño webs para tiendas del barrio por las tardes."],
  ["Iker", "That's what they call a portfolio career — several jobs at once.", "É o que chamam de carreira portfólio — vários trabalhos ao mesmo tempo.", "Eso es lo que llaman una carrera de portafolio: varios trabajos a la vez."],
  ["Tomás", "My cousin was made redundant last year when his bank closed half its branches.", "O meu primo foi demitido no ano passado quando o banco dele fechou metade das agências.", "A mi primo lo despidieron el año pasado cuando su banco cerró la mitad de las sucursales."],
  ["Leire", "Did he find something else?", "Ele encontrou outra coisa?", "¿Encontró otra cosa?"],
  ["Tomás", "He reskilled as a data analyst. His old job had become obsolete anyway.", "Ele se requalificou como analista de dados. O antigo emprego tinha se tornado obsoleto de qualquer forma.", "Se recicló como analista de datos. Su antiguo trabajo se había quedado obsoleto de todos modos."],
 ],
 cena2=[
  ["Iker", "Leire, you look exhausted. Are you OK?", "Leire, você parece exausta. Está tudo bem?", "Leire, te veo agotada. ¿Estás bien?"],
  ["Leire", "Not really. Between deliveries and websites, I'm working seventy hours a week. I think I'm close to burnout.", "Não muito. Entre entregas e sites, estou trabalhando setenta horas por semana. Acho que estou perto do esgotamento.", "La verdad es que no. Entre repartos y webs, trabajo setenta horas a la semana. Creo que estoy al borde del agotamiento."],
  ["Tomás", "That's not a healthy work-life balance. You need at least one day off.", "Isso não é um equilíbrio saudável entre trabalho e vida pessoal. Você precisa de pelo menos um dia de folga.", "Eso no es un equilibrio sano entre trabajo y vida personal. Necesitas al menos un día libre."],
  ["Leire", "I know. Maybe I should upskill and look for a hybrid job with proper hours.", "Eu sei. Talvez eu devesse me aperfeiçoar e procurar um trabalho híbrido com horário decente.", "Lo sé. Quizá debería formarme más y buscar un trabajo híbrido con un horario como es debido."],
 ],
 voc=[
  ["delivery rider", "entregador", "repartidor", "a person who delivers food by bike or motorbike"],
  ["gig work", "trabalho por aplicativo / por encargo", "trabajo por encargo", "short-term, flexible paid tasks"],
  ["job security", "estabilidade no emprego", "estabilidad laboral", "confidence that you will keep your job"],
  ["cope with", "lidar com", "sobrellevar", "deal successfully with something difficult"],
  ["salary", "salário", "sueldo", "regular payment for work"],
  ["side hustle", "trabalho extra, bico", "trabajillo extra", "a second job done in free time"],
  ["portfolio career", "carreira portfólio", "carrera de portafolio", "having several jobs at once"],
  ["be made redundant", "ser demitido (por corte)", "ser despedido (por recorte)", "lose your job because it is no longer needed"],
  ["branch", "agência, filial", "sucursal", "a local office of a company"],
  ["reskill", "requalificar-se", "reciclarse", "learn new skills for a different job"],
  ["obsolete", "obsoleto", "obsoleto", "no longer used or needed"],
  ["burnout", "esgotamento", "agotamiento, burnout", "extreme exhaustion from overwork"],
  ["work-life balance", "equilíbrio entre trabalho e vida pessoal", "conciliación", "the balance between work and personal life"],
  ["day off", "dia de folga", "día libre", "a day when you don't work"],
  ["upskill", "aperfeiçoar-se", "mejorar las competencias", "improve your skills"],
  ["hybrid job", "trabalho híbrido", "trabajo híbrido", "working partly at home and partly in an office"],
 ],
 gram=dict(
  pt="<b>Tipos de trabalho</b><br>• <i>a permanent / full-time / part-time job · freelance work · gig work · a zero-hours contract · a side hustle · a portfolio career · remote / hybrid work</i>" + HR +
     "<b>Perder o emprego</b><br>• <i>be made redundant</i> (corte de postos) · <i>be fired / sacked / dismissed</i> (por culpa) · <i>be laid off</i> (temporário ou corte)<br>• <i>redundant</i> também significa desnecessário: <i>a redundant word</i>" + HR +
     "<b>Mudanças e habilidades</b><br>• <i>upskill</i> (melhorar no mesmo campo) × <i>reskill</i> (aprender outra profissão) · <i>become obsolete · be replaced by machines · automation</i>" + HR +
     "<b>Collocations</b><br>• <i>the job market · a labour shortage · career prospects · job satisfaction · job security · a healthy work-life balance · suffer from burnout · flexible hours</i>",
  es="<b>Tipos de trabajo</b><br>• <i>a permanent / full-time / part-time job · freelance work · gig work · a zero-hours contract · a side hustle · a portfolio career · remote / hybrid work</i>" + HR +
     "<b>Perder el trabajo</b><br>• <i>be made redundant</i> (recorte de plantilla) · <i>be fired / sacked / dismissed</i> (por culpa) · <i>be laid off</i> (temporal o recorte)<br>• <i>redundant</i> también significa innecesario: <i>a redundant word</i>" + HR +
     "<b>Cambios y competencias</b><br>• <i>upskill</i> (mejorar en el mismo campo) × <i>reskill</i> (aprender otra profesión) · <i>become obsolete · be replaced by machines · automation</i>" + HR +
     "<b>Colocaciones</b><br>• <i>the job market · a labour shortage · career prospects · job satisfaction · job security · a healthy work-life balance · suffer from burnout · flexible hours</i>",
  en="<i>permanent · freelance · gig work · zero-hours contract · side hustle · portfolio career · hybrid</i>" + HR +
     "<i>be made redundant · be fired · be laid off · redundant (unnecessary)</i>" + HR +
     "<i>upskill × reskill · obsolete · automation</i>" + HR +
     "<i>job market · labour shortage · career prospects · work-life balance · burnout</i>",
 ),
 leitura=dict(
  tit="The new world of work: freedom or insecurity?",
  texto="Twenty years ago, most young Europeans expected to find a permanent, full-time job and stay with the same employer for many years. Today, that model is increasingly rare. A growing number of workers combine freelance projects, part-time contracts and side hustles in what has become known as a portfolio career.\nSupporters of this new world of work emphasise its freedom. Freelancers can choose their projects, set their own hours and work from anywhere with an internet connection. For parents, students or people with caring responsibilities, such flexibility can be invaluable. Many also enjoy the variety: a graphic designer might work for a publishing house in the morning, teach an online course in the afternoon and sell illustrations at weekends.\nCritics, however, warn that flexibility often comes at a price. Gig workers — such as delivery riders and ride-sharing drivers — typically have no paid holidays, no sick pay and little job security. Income can vary dramatically from week to week, making it difficult to plan for the future, rent a flat or take out a mortgage. Some economists argue that the gig economy has shifted risk from companies onto individuals.\nAt the same time, automation is changing the job market. Routine tasks in manufacturing, banking and administration are increasingly performed by machines, and some jobs have already become obsolete. Yet new roles are also appearing, particularly in technology, healthcare and green energy, where many countries face labour shortages.\nPerhaps the biggest risk of all is burnout. When work can be done anywhere and at any time, it can also invade every corner of life. Maintaining a healthy work-life balance, experts say, is likely to become one of the most important skills of the coming decades.",
  perguntas=[
   ["What did most young Europeans expect twenty years ago?", "a permanent, full-time job with one employer", ["a permanent, full-time job with one employer", "a portfolio career", "to work as freelancers"]],
   ["What do supporters of portfolio careers emphasise?", "freedom and flexibility", ["freedom and flexibility", "high salaries", "job security"]],
   ["What do gig workers typically lack?", "paid holidays, sick pay and job security", ["paid holidays, sick pay and job security", "internet access", "customers"]],
   ["Where do many countries face labour shortages?", "technology, healthcare and green energy", ["technology, healthcare and green energy", "banking and administration", "manufacturing only"]],
   ["What may become one of the most important skills?", "maintaining a healthy work-life balance", ["maintaining a healthy work-life balance", "working seventy hours a week", "avoiding technology"]],
  ],
  glossario=[["employer", "empregador", "empleador", "a person or company that employs people"], ["invaluable", "inestimável", "inestimable", "extremely useful"], ["sick pay", "auxílio-doença", "baja pagada", "money paid when you are ill"], ["take out a mortgage", "fazer um financiamento imobiliário", "pedir una hipoteca", "borrow money to buy a home"], ["invade", "invadir", "invadir", "enter and take over"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Descreva (cerca de 130 palavras) a situação profissional de três pessoas que você conhece (ou inventadas): uma com emprego fixo, uma freelancer ou com trabalho por aplicativo, e uma que mudou de profissão. Use pelo menos dez palavras ou expressões da lição.",
   es="Describe (unas 130 palabras) la situación laboral de tres personas que conozcas (o inventadas): una con trabajo fijo, una autónoma o con trabajo por encargo, y una que haya cambiado de profesión. Usa al menos diez palabras o expresiones de la lección.",
   en="Describe (about 130 words) the work situation of three people you know (or invent them): one with a permanent job, one freelancer or gig worker, and one who changed profession. Use at least ten words or expressions from the lesson."),
  min=120, usar=["permanent job", "job security", "freelance", "side hustle", "gig", "made redundant", "reskilled", "obsolete", "work-life balance", "burnout"],
  modelo="My sister Paula has a permanent job as a nurse in São Paulo. The hours are long, but she has good job security and a regular salary, which she says is worth the stress.\nMy friend Leire, on the other hand, works freelance as a web designer and does gig work as a delivery rider at weekends. She loves the freedom, but her income changes every month, and last winter she came close to burnout.\nFinally, my cousin Rafael was made redundant from his bank when it closed most of its local branches. His old role had become obsolete, so he reskilled as a data analyst. Now he works in a hybrid job, with three days at home, and he has a much better work-life balance. He even has a side hustle teaching Excel online.",
  dicas=dict(pt="My… has a permanent job as… · …she has good job security and… · My friend…, on the other hand, works freelance as… and does gig work as… · She loves the freedom, but… came close to burnout · Finally, my… was made redundant from… · His old role had become obsolete, so he reskilled as… · Now he works in a hybrid job… better work-life balance · He even has a side hustle…", es="My… has a permanent job as… · …she has good job security and… · My friend…, on the other hand, works freelance as… and does gig work as… · She loves the freedom, but… came close to burnout · Finally, my… was made redundant from… · His old role had become obsolete, so he reskilled as… · Now he works in a hybrid job… better work-life balance · He even has a side hustle…", en="My… has a permanent job as… · …she has good job security and… · My friend…, on the other hand, works freelance as… and does gig work as… · She loves the freedom, but… came close to burnout · Finally, my… was made redundant from… · His old role had become obsolete, so he reskilled as… · Now he works in a hybrid job… better work-life balance · He even has a side hustle…"),
 ),
 ex=[
  ["Are you still working as a delivery ___?", "rider", ["rider", "writer", "ride"]],
  ["It's ___ work — no fixed hours.", "gig", ["gig", "big", "dig"]],
  ["…no fixed hours, no job ___.", "security", ["security", "safety of", "secure"]],
  ["I couldn't ___ with that uncertainty.", "cope", ["cope", "cape", "copy"]],
  ["I need a regular ___.", "salary", ["salary", "celery", "sale"]],
  ["I've got a side ___ too.", "hustle", ["hustle", "hassle", "castle"]],
  ["That's what they call a ___ career.", "portfolio", ["portfolio", "portion", "portable"]],
  ["My cousin was made ___ last year.", "redundant", ["redundant", "abundant", "redundancy"]],
  ["…when his bank closed half its ___.", "branches", ["branches", "benches", "brunches"]],
  ["He ___ as a data analyst.", "reskilled", ["reskilled", "reskill", "reskilling"]],
  ["His old job had become ___ anyway.", "obsolete", ["obsolete", "absolute", "obscure"]],
  ["I think I'm close to ___.", "burnout", ["burnout", "burn-up", "outburst"]],
 ],
 ex2=[
  ["That's not a healthy work-life ___.", "balance", ["balance", "balcony", "ballast"]],
  ["You need at least one day ___.", "off", ["off", "out", "free of"]],
  ["Maybe I should ___ and look for a better job.", "upskill", ["upskill", "upset", "upgrade of"]],
  ["Many hospitals face a ___ shortage.", "labour", ["labour", "labor of", "labourer"]],
  ["The ___ market is very competitive for young graduates.", "job", ["job", "work", "career"]],
  ["She works on a zero-___ contract.", "hours", ["hours", "hour", "time"]],
  ["Two hundred workers were laid ___ last month.", "off", ["off", "out", "down"]],
  ["Delete that sentence — it's ___.", "redundant", ["redundant", "redundancy", "abundant"]],
 ],
 falar=[
  ["Are you still working as a delivery rider?", "Você ainda trabalha como entregadora?", "¿Sigues trabajando de repartidora?"],
  ["It's gig work — no fixed hours, no job security.", "É trabalho por aplicativo — sem horário fixo, sem estabilidade.", "Es trabajo por encargo: sin horario fijo, sin estabilidad."],
  ["I couldn't cope with that uncertainty.", "Eu não conseguiria lidar com essa incerteza.", "Yo no podría con esa incertidumbre."],
  ["I've got a side hustle too.", "Eu também tenho um trabalho extra.", "También tengo un trabajillo extra."],
  ["That's what they call a portfolio career.", "É o que chamam de carreira portfólio.", "Eso es lo que llaman una carrera de portafolio."],
  ["My cousin was made redundant last year.", "O meu primo foi demitido no ano passado.", "A mi primo lo despidieron el año pasado."],
  ["He reskilled as a data analyst.", "Ele se requalificou como analista de dados.", "Se recicló como analista de datos."],
  ["His old job had become obsolete anyway.", "O antigo emprego tinha se tornado obsoleto de qualquer forma.", "Su antiguo trabajo se había quedado obsoleto de todos modos."],
  ["I think I'm close to burnout.", "Acho que estou perto do esgotamento.", "Creo que estoy al borde del agotamiento."],
  ["That's not a healthy work-life balance.", "Isso não é um equilíbrio saudável entre trabalho e vida pessoal.", "Eso no es un equilibrio sano entre trabajo y vida personal."],
 ],
 trans=[
  ["neg", "Leire has job security.", ["Leire doesn't have job security.", "Leire does not have job security.", "Leire has no job security."]],
  ["perg", "Tomás's cousin was made redundant.", ["Was Tomás's cousin made redundant?"]],
  ["sujeito", "Leire has a side hustle.", ["More and more young professionals have a side hustle."], "More and more young professionals"],
  ["corrigir", "My cousin was made redundance last year.", ["My cousin was made redundant last year."]],
  ["corrigir", "I couldn't cope that uncertainty.", ["I couldn't cope with that uncertainty."]],
  ["corrigir", "He upskilled as a data analyst after working in a bank. (new profession)", ["He reskilled as a data analyst after working in a bank."]],
  ["corrigir", "She has a good balance of work-life.", ["She has a good work-life balance."]],
  ["completar", "(…um trabalho extra) …a side ___", ["hustle"]],
  ["completar", "(…estabilidade no emprego) …job ___", ["security"]],
  ["completar", "(…uma carreira portfólio) …a portfolio ___", ["career"]],
 ],
))

L.append(dict(
 id=1234, tit="I was going to retire at sixty, but things turned out differently", pt="Futuro no passado: was / were going to (plano que não se realizou), was about to (prestes a, interrompido), was to (estava previsto) e was to have + particípio (estava previsto, mas não aconteceu), would (futuro visto do passado: I knew he would…), e was due to / was supposed to", es="Futuro en el pasado: was / were going to (plan que no se cumplió), was about to (a punto de, interrumpido), was to (estaba previsto) y was to have + participio (estaba previsto, pero no ocurrió), would (futuro visto desde el pasado: I knew he would…), y was due to / was supposed to", en="The future in the past: was / were going to (unfulfilled plans), was about to (interrupted), was to (was planned) and was to have + past participle (planned but didn't happen), would (future seen from the past: I knew he would…), and was due to / was supposed to",
 cenas=[dict(pt="A aposentadoria", es="La jubilación", en="Retirement"), dict(pt="Uma carreira inesperada", es="Una carrera inesperada", en="An unexpected career")],
 dlg=[
  ["Tomás", "Patxi, I thought you were going to retire last year!", "Patxi, achei que você ia se aposentar no ano passado!", "¡Patxi, creía que te ibas a jubilar el año pasado!"],
  ["Patxi", "I was going to retire at sixty, but things turned out differently.", "Eu ia me aposentar aos sessenta, mas as coisas saíram diferentes.", "Me iba a jubilar a los sesenta, pero las cosas salieron de otra manera."],
  ["Tomás", "What happened?", "O que aconteceu?", "¿Qué pasó?"],
  ["Patxi", "I was about to sign the papers when the company asked me to train the new robotics team.", "Eu estava prestes a assinar os papéis quando a empresa me pediu para treinar a nova equipe de robótica.", "Estaba a punto de firmar los papeles cuando la empresa me pidió que formara al nuevo equipo de robótica."],
  ["Tomás", "And you agreed?", "E você aceitou?", "¿Y aceptaste?"],
  ["Patxi", "Well, I was to have spent the summer sailing with my wife. But I knew I would miss the work too much.", "Bem, eu ia passar o verão velejando com a minha esposa. Mas eu sabia que ia sentir muita falta do trabalho.", "Bueno, iba a pasar el verano navegando con mi mujer. Pero sabía que echaría demasiado de menos el trabajo."],
  ["Tomás", "What did your wife say?", "O que a sua esposa disse?", "¿Y qué dijo tu mujer?"],
  ["Patxi", "She said she'd known all along that I wouldn't be able to stop. She went sailing with her sister instead!", "Ela disse que sempre soube que eu não ia conseguir parar. Ela foi velejar com a irmã no meu lugar!", "Dijo que siempre había sabido que no sería capaz de parar. ¡Se fue a navegar con su hermana!"],
 ],
 cena2=[
  ["Tomás", "How did you start in engineering, Patxi?", "Como você começou na engenharia, Patxi?", "¿Cómo empezaste en la ingeniería, Patxi?"],
  ["Patxi", "By accident. I was supposed to study law, like my father. I was due to start in October 1983.", "Por acaso. Eu deveria estudar direito, como o meu pai. Eu ia começar em outubro de 1983.", "Por casualidad. Se suponía que iba a estudiar Derecho, como mi padre. Tenía que empezar en octubre de 1983."],
  ["Tomás", "And then?", "E depois?", "¿Y entonces?"],
  ["Patxi", "That summer I fixed a neighbour's tractor. Little did I know that I was to spend forty years working with machines.", "Naquele verão consertei o trator de um vizinho. Mal sabia eu que ia passar quarenta anos trabalhando com máquinas.", "Ese verano arreglé el tractor de un vecino. Poco me imaginaba que iba a pasarme cuarenta años trabajando con máquinas."],
 ],
 voc=[
  ["retire", "aposentar-se", "jubilarse", "stop working because of age"],
  ["turn out", "acabar, resultar", "salir, resultar", "happen in a particular way"],
  ["sign the papers", "assinar os papéis", "firmar los papeles", "sign official documents"],
  ["robotics", "robótica", "robótica", "the science of robots"],
  ["train", "treinar, formar", "formar", "teach skills to"],
  ["agree", "concordar, aceitar", "aceptar", "say yes"],
  ["sail", "velejar", "navegar a vela", "travel on water in a boat with sails"],
  ["miss", "sentir falta de", "echar de menos", "feel sad because something is absent"],
  ["all along", "o tempo todo, desde o início", "desde el principio", "from the beginning"],
  ["instead", "em vez disso", "en su lugar", "as an alternative"],
  ["by accident", "por acaso", "por casualidad", "without planning"],
  ["law", "direito", "Derecho", "the study of legal systems"],
  ["be due to", "estar previsto para", "tener previsto", "be scheduled to"],
  ["tractor", "trator", "tractor", "a vehicle used on farms"],
  ["little did I know", "mal sabia eu", "poco me imaginaba", "I had no idea (literary)"],
  ["machine", "máquina", "máquina", "a piece of equipment with moving parts"],
 ],
 gram=dict(
  pt="<b>Planos que não se realizaram</b><br>• <i>was / were going to</i>: <i>I was going to retire at sixty, but…</i><br>• <i>was supposed to / was due to</i>: <i>I was supposed to study law. · I was due to start in October.</i><br>• <i>was to have + particípio</i> (formal): <i>I was to have spent the summer sailing.</i> (mas não passei)" + HR +
     "<b>Prestes a, mas interrompido</b><br>• <i>was about to / was on the point of</i>: <i>I was about to sign the papers when…</i>" + HR +
     "<b>Futuro visto do passado</b><br>• <i>would</i>: <i>I knew I would miss the work. · She'd known all along that I wouldn't stop.</i><br>• <i>was to</i> (destino, narrativa): <i>I was to spend forty years working with machines.</i><br>• <i>Little did I know that…</i> (inversão, tom literário)" + HR +
     "<b>Resumo</b><br>• plano → <i>was going to</i> · obrigação/expectativa → <i>was supposed to</i> · horário → <i>was due to</i> · iminente → <i>was about to</i> · destino → <i>was to</i> · não aconteceu (formal) → <i>was to have done</i>",
  es="<b>Planes que no se cumplieron</b><br>• <i>was / were going to</i>: <i>I was going to retire at sixty, but…</i><br>• <i>was supposed to / was due to</i>: <i>I was supposed to study law. · I was due to start in October.</i><br>• <i>was to have + participio</i> (formal): <i>I was to have spent the summer sailing.</i> (pero no lo hice)" + HR +
     "<b>A punto de, pero interrumpido</b><br>• <i>was about to / was on the point of</i>: <i>I was about to sign the papers when…</i>" + HR +
     "<b>Futuro visto desde el pasado</b><br>• <i>would</i>: <i>I knew I would miss the work. · She'd known all along that I wouldn't stop.</i><br>• <i>was to</i> (destino, narración): <i>I was to spend forty years working with machines.</i><br>• <i>Little did I know that…</i> (inversión, tono literario)" + HR +
     "<b>Resumen</b><br>• plan → <i>was going to</i> · obligación/expectativa → <i>was supposed to</i> · horario → <i>was due to</i> · inminente → <i>was about to</i> · destino → <i>was to</i> · no ocurrió (formal) → <i>was to have done</i>",
  en="<i>was going to · was supposed to · was due to · was to have spent</i>" + HR +
     "<i>I was about to sign the papers when…</i>" + HR +
     "<i>I knew I would… · She'd known I wouldn't… · I was to spend forty years… · Little did I know…</i>" + HR +
     "plan · expectation · schedule · imminent · destiny · unfulfilled",
 ),
 leitura=dict(
  tit="Careers that didn't go to plan",
  texto="Few people end up doing exactly what they planned at eighteen. A recent survey of workers in Spain found that more than half are in a profession completely different from the one they had originally chosen. Their stories reveal how unpredictable working lives can be.\nAinhoa Etxeberria was going to be a lawyer. She had been accepted at a prestigious university in Madrid and was due to start her degree in September. That summer, however, she volunteered at a wildlife centre in the Pyrenees. \"I was supposed to stay for two weeks,\" she says. \"I stayed for two years.\" She is now a vet specialising in birds of prey.\nJavier Moreno's story is the opposite. He trained as a chef and was about to open his own restaurant in Bilbao when the pandemic struck. The restaurant was to have opened in April 2020. Instead, he found himself teaching cooking classes online, which became so successful that he now runs a culinary education company with thirty employees. \"Little did I know that the worst moment of my career would turn into the best,\" he says.\nFor others, the change came later in life. Mercedes López worked in a bank for twenty-five years. She was on the point of accepting early retirement when a colleague suggested she apply for a role in the bank's new cybersecurity team. \"I knew nothing about technology,\" she admits. \"I was sure I would fail.\" Instead, she discovered a talent she never knew she had.\nCareer experts say these stories illustrate an important lesson. In a rapidly changing job market, flexibility, curiosity and a willingness to learn may matter more than any carefully drawn plan.",
  perguntas=[
   ["What did the survey find?", "More than half work in a different profession from the original choice.", ["More than half work in a different profession from the original choice.", "Most people do exactly what they planned.", "Nobody changes career."]],
   ["What was Ainhoa going to be?", "a lawyer", ["a lawyer", "a chef", "a banker"]],
   ["What happened to Javier's restaurant?", "It was to have opened in 2020, but the pandemic struck.", ["It was to have opened in 2020, but the pandemic struck.", "It became the best in Bilbao.", "He sold it in 2019."]],
   ["What was Mercedes about to accept?", "early retirement", ["early retirement", "a job in Madrid", "a promotion to director"]],
   ["What lesson do career experts draw?", "Flexibility and curiosity may matter more than plans.", ["Flexibility and curiosity may matter more than plans.", "Always follow your first plan.", "Never change jobs."]],
  ],
  glossario=[["prestigious", "prestigioso", "prestigioso", "respected and admired"], ["wildlife centre", "centro de fauna", "centro de recuperación de fauna", "a place that cares for wild animals"], ["bird of prey", "ave de rapina", "ave rapaz", "a bird that hunts other animals"], ["culinary", "culinário", "culinario", "related to cooking"], ["willingness", "disposição", "disposición", "being ready to do something"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Conte (cerca de 130 palavras) a história de um plano de vida ou carreira — seu ou de alguém que você conhece — que mudou. Use was going to, was supposed to / was due to, was about to… when…, was to have + particípio, would no futuro do passado e Little did I know.",
   es="Cuenta (unas 130 palabras) la historia de un plan de vida o de carrera —tuyo o de alguien que conozcas— que cambió. Usa was going to, was supposed to / was due to, was about to… when…, was to have + participio, would como futuro del pasado y Little did I know.",
   en="Tell the story (about 130 words) of a life or career plan — yours or someone else's — that changed. Use was going to, was supposed to / was due to, was about to… when…, was to have + past participle, would as future in the past and Little did I know."),
  min=120, usar=["I was going to", "was supposed to", "was due to", "I was about to", "when", "was to have", "would", "Little did I know"],
  modelo="When I finished school in São Paulo, I was going to study medicine, like my older brother. My parents were proud, and I was supposed to start the preparation course in January. I was due to take the entrance exam that November.\nThen, one evening, my uncle Hildemar showed me how he repaired computers in his small workshop. I was about to go home when he asked me to help him fix an old laptop. I stayed until midnight.\nI was to have started the medicine course a few weeks later, but I never did. I knew my parents would be disappointed, and they were — at first.\nLittle did I know that, years later, I would be living in Spain, studying engineering and building apps that people use in different countries.",
  dicas=dict(pt="When I…, I was going to… · I was supposed to start… · I was due to take… · Then, one evening, … · I was about to… when… · I was to have started…, but I never did · I knew… would… · Little did I know that, years later, I would be…", es="When I…, I was going to… · I was supposed to start… · I was due to take… · Then, one evening, … · I was about to… when… · I was to have started…, but I never did · I knew… would… · Little did I know that, years later, I would be…", en="When I…, I was going to… · I was supposed to start… · I was due to take… · Then, one evening, … · I was about to… when… · I was to have started…, but I never did · I knew… would… · Little did I know that, years later, I would be…"),
 ),
 ex=[
  ["I thought you were going to ___ last year!", "retire", ["retire", "retired", "retiring"]],
  ["I was going to retire at sixty, but things turned ___ differently.", "out", ["out", "up", "over"]],
  ["I was about to ___ the papers when the company called.", "sign", ["sign", "sing", "signal"]],
  ["…asked me to train the new ___ team.", "robotics", ["robotics", "robots of", "robotic"]],
  ["I was to have ___ the summer sailing with my wife.", "spent", ["spent", "spend", "spending"]],
  ["But I knew I ___ miss the work too much.", "would", ["would", "will", "was"]],
  ["She said she'd known all ___ that I wouldn't be able to stop.", "along", ["along", "alone", "long"]],
  ["She went sailing with her sister ___!", "instead", ["instead", "instead of", "instance"]],
  ["By ___. I was supposed to study law.", "accident", ["accident", "incident", "accidental"]],
  ["I was ___ to study law, like my father.", "supposed", ["supposed", "suppose", "supposing"]],
  ["I was ___ to start in October 1983.", "due", ["due", "set of", "bound of"]],
  ["Little ___ I know that I would spend forty years working with machines.", "did", ["did", "do", "had"]],
 ],
 ex2=[
  ["We were going to go to the beach, ___ it rained.", "but", ["but", "and", "so"]],
  ["The concert was to have ___ place in May, but it was cancelled.", "taken", ["taken", "took", "take"]],
  ["She was on the ___ of leaving when the phone rang.", "point", ["point", "pint", "edge of"]],
  ["He promised he ___ call, but he never did.", "would", ["would", "will", "was"]],
  ["The plane was due to ___ at six, but it was delayed.", "land", ["land", "landed", "landing"]],
  ["I ___ going to call you, but I forgot.", "was", ["was", "were", "had"]],
  ["Little did she ___ that she would become famous.", "know", ["know", "knew", "known"]],
  ["They were ___ to arrive at noon, but they're still not here.", "supposed", ["supposed", "suppose", "supposing"]],
 ],
 falar=[
  ["I thought you were going to retire last year!", "Achei que você ia se aposentar no ano passado!", "¡Creía que te ibas a jubilar el año pasado!"],
  ["I was going to retire at sixty, but things turned out differently.", "Eu ia me aposentar aos sessenta, mas as coisas saíram diferentes.", "Me iba a jubilar a los sesenta, pero las cosas salieron de otra manera."],
  ["I was about to sign the papers when the company called.", "Eu estava prestes a assinar os papéis quando a empresa ligou.", "Estaba a punto de firmar los papeles cuando llamó la empresa."],
  ["I was to have spent the summer sailing with my wife.", "Eu ia passar o verão velejando com a minha esposa.", "Iba a pasar el verano navegando con mi mujer."],
  ["I knew I would miss the work too much.", "Eu sabia que ia sentir muita falta do trabalho.", "Sabía que echaría demasiado de menos el trabajo."],
  ["She'd known all along that I wouldn't be able to stop.", "Ela sempre soube que eu não ia conseguir parar.", "Siempre había sabido que no sería capaz de parar."],
  ["She went sailing with her sister instead!", "Ela foi velejar com a irmã no meu lugar!", "¡Se fue a navegar con su hermana!"],
  ["I was supposed to study law, like my father.", "Eu deveria estudar direito, como o meu pai.", "Se suponía que iba a estudiar Derecho, como mi padre."],
  ["That summer I fixed a neighbour's tractor.", "Naquele verão consertei o trator de um vizinho.", "Ese verano arreglé el tractor de un vecino."],
  ["Little did I know that I was to spend forty years working with machines.", "Mal sabia eu que ia passar quarenta anos trabalhando com máquinas.", "Poco me imaginaba que iba a pasarme cuarenta años trabajando con máquinas."],
 ],
 trans=[
  ["neg", "Patxi retired at sixty.", ["Patxi didn't retire at sixty.", "Patxi did not retire at sixty."]],
  ["perg", "Patxi was going to retire last year.", ["Was Patxi going to retire last year?"]],
  ["sujeito", "Patxi was supposed to study law.", ["Patxi and his brother were supposed to study law."], "Patxi and his brother"],
  ["corrigir", "I was to have spend the summer sailing.", ["I was to have spent the summer sailing."]],
  ["corrigir", "I knew I will miss the work.", ["I knew I would miss the work."]],
  ["corrigir", "Little I knew that I would become an engineer.", ["Little did I know that I would become an engineer."]],
  ["corrigir", "I was about signing the papers when they called.", ["I was about to sign the papers when they called."]],
  ["completar", "(…as coisas saíram diferentes) …things turned ___ differently", ["out"]],
  ["completar", "(…a nova equipe de robótica) …the new robotics ___", ["team"]],
  ["completar", "(…o trator de um vizinho) …a neighbour's ___", ["tractor"]],
 ],
))

L.append(dict(
 id=1235, tit="In all likelihood, robots will take over the boring tasks", pt="Expressar graus de certeza sobre o futuro: there's every chance / a good chance / little chance that…, in all likelihood, the odds are that…, it's doubtful whether…, it's a foregone conclusion, there's no way…, I wouldn't be surprised if…, I'd be amazed if…, chances are…, e advérbios (undoubtedly, conceivably, inevitably)", es="Expresar grados de certeza sobre el futuro: there's every chance / a good chance / little chance that…, in all likelihood, the odds are that…, it's doubtful whether…, it's a foregone conclusion, there's no way…, I wouldn't be surprised if…, I'd be amazed if…, chances are…, y adverbios (undoubtedly, conceivably, inevitably)", en="Expressing degrees of certainty about the future: there's every chance / a good chance / little chance that…, in all likelihood, the odds are that…, it's doubtful whether…, it's a foregone conclusion, there's no way…, I wouldn't be surprised if…, I'd be amazed if…, chances are…, and adverbs (undoubtedly, conceivably, inevitably)",
 cenas=[dict(pt="O debate no café", es="El debate en la cafetería", en="The café debate"), dict(pt="A aposta", es="La apuesta", en="The bet")],
 dlg=[
  ["Iker", "Be honest, Tomás. In twenty years, will robots be doing our jobs?", "Seja sincero, Tomás. Daqui a vinte anos, os robôs vão estar fazendo os nossos trabalhos?", "Sé sincero, Tomás. Dentro de veinte años, ¿los robots harán nuestro trabajo?"],
  ["Tomás", "In all likelihood, they'll take over the boring, repetitive tasks. But there's little chance they'll replace us completely.", "Com toda a probabilidade, vão assumir as tarefas chatas e repetitivas. Mas há pouca chance de nos substituírem completamente.", "Con toda probabilidad, se encargarán de las tareas aburridas y repetitivas. Pero hay pocas posibilidades de que nos sustituyan del todo."],
  ["Iker", "Why are you so sure?", "Por que você tem tanta certeza?", "¿Por qué estás tan seguro?"],
  ["Tomás", "I'm not sure. But engineering needs judgement and creativity. It's doubtful whether AI will ever have both.", "Não tenho certeza. Mas a engenharia exige discernimento e criatividade. É duvidoso que a IA chegue a ter as duas coisas.", "No estoy seguro. Pero la ingeniería necesita criterio y creatividad. Es dudoso que la IA llegue a tener ambas."],
  ["Leire", "Delivery riders aren't so lucky. The odds are that drones will deliver most food within ten years.", "Os entregadores não têm tanta sorte. O mais provável é que drones entreguem a maior parte da comida em dez anos.", "Los repartidores no tienen tanta suerte. Lo más probable es que los drones repartan la mayor parte de la comida en diez años."],
  ["Iker", "I wouldn't be surprised if that happened even sooner.", "Eu não ficaria surpreso se isso acontecesse ainda mais cedo.", "No me sorprendería que pasara incluso antes."],
  ["Tomás", "Conceivably. But I'd be amazed if drones could climb the stairs in the old town of Pamplona!", "É concebível. Mas eu ficaria espantado se os drones conseguissem subir as escadas do centro histórico de Pamplona!", "Es posible. ¡Pero me asombraría que los drones pudieran subir las escaleras del casco antiguo de Pamplona!"],
  ["Leire", "Good point. Chances are I'll keep my job a bit longer, then.", "Bem lembrado. Então é provável que eu mantenha o meu emprego mais um tempo.", "Buena observación. Entonces lo más probable es que conserve mi trabajo un tiempo más."],
 ],
 cena2=[
  ["Iker", "Let's make a bet. I say there's every chance self-driving buses will be running in Pamplona by 2035.", "Vamos fazer uma aposta. Eu digo que há toda a chance de ônibus autônomos estarem circulando em Pamplona até 2035.", "Hagamos una apuesta. Yo digo que hay muchas posibilidades de que haya autobuses autónomos en Pamplona en 2035."],
  ["Tomás", "No way. There's no way the city council will approve them that quickly.", "De jeito nenhum. Não tem como a prefeitura aprová-los tão rápido.", "Ni hablar. Es imposible que el ayuntamiento los apruebe tan rápido."],
  ["Leire", "The loser pays for dinner at the txoko. Agreed?", "Quem perder paga o jantar no txoko. Combinado?", "El que pierda paga la cena en el txoko. ¿Hecho?"],
  ["Iker", "Agreed. Although with Tomás cooking, the result is a foregone conclusion — we'll all win!", "Combinado. Embora, com o Tomás cozinhando, o resultado seja previsível — todos vamos ganhar!", "Hecho. Aunque con Tomás cocinando, el resultado está cantado: ¡ganamos todos!"],
 ],
 voc=[
  ["take over", "assumir", "encargarse de, asumir", "start doing a task instead of someone else"],
  ["repetitive", "repetitivo", "repetitivo", "done in the same way many times"],
  ["in all likelihood", "com toda a probabilidade", "con toda probabilidad", "very probably"],
  ["there's little chance", "há pouca chance", "hay pocas posibilidades", "it is unlikely"],
  ["judgement", "discernimento", "criterio", "the ability to make good decisions"],
  ["it's doubtful whether", "é duvidoso que", "es dudoso que", "it is unlikely that"],
  ["the odds are that", "o mais provável é que", "lo más probable es que", "it is likely that"],
  ["drone", "drone", "dron", "a small flying machine without a pilot"],
  ["I wouldn't be surprised if", "eu não ficaria surpreso se", "no me sorprendería que", "I think it's quite likely"],
  ["conceivably", "possivelmente, é concebível", "posiblemente", "possibly"],
  ["I'd be amazed if", "eu ficaria espantado se", "me asombraría que", "I think it's very unlikely"],
  ["chances are", "é provável que", "lo más probable es que", "it is likely that"],
  ["bet", "aposta", "apuesta", "an agreement to risk money on a result"],
  ["self-driving", "autônomo", "autónomo", "able to drive without a person"],
  ["there's no way", "não tem como", "es imposible que", "it is impossible"],
  ["a foregone conclusion", "um resultado previsível", "algo cantado, previsible", "a result that is certain"],
 ],
 gram=dict(
  pt="<b>Do mais certo ao mais improvável</b><br>• Certo: <i>undoubtedly · inevitably · it's a foregone conclusion · there's no doubt that…</i><br>• Muito provável: <i>in all likelihood · there's every chance that… · the odds are that… · chances are…</i><br>• Possível: <i>conceivably · there's a good / fair chance that… · I wouldn't be surprised if…</i><br>• Improvável: <i>there's little chance that… · it's doubtful whether… · I'd be amazed if…</i><br>• Impossível: <i>there's no way… · there's no chance…</i>" + HR +
     "<b>Estrutura</b><br>• <i>There's every chance that drones <b>will</b> deliver…</i> · <i>The odds are that…</i><br>• Hipotético: <i>I wouldn't be surprised if that <b>happened</b>. · I'd be amazed if drones <b>could</b>…</i> (passado)" + HR +
     "<b>Advérbios de certeza</b><br>• <i>undoubtedly, inevitably, probably, possibly, conceivably</i> — normalmente antes do verbo principal: <i>Robots will undoubtedly…</i>" + HR +
     "<b>Atenção</b><br>• <i>It's doubtful <b>whether / if</b>…</i> · <i>There's no way <b>(that)</b> the council will…</i>",
  es="<b>De lo más seguro a lo más improbable</b><br>• Seguro: <i>undoubtedly · inevitably · it's a foregone conclusion · there's no doubt that…</i><br>• Muy probable: <i>in all likelihood · there's every chance that… · the odds are that… · chances are…</i><br>• Posible: <i>conceivably · there's a good / fair chance that… · I wouldn't be surprised if…</i><br>• Improbable: <i>there's little chance that… · it's doubtful whether… · I'd be amazed if…</i><br>• Imposible: <i>there's no way… · there's no chance…</i>" + HR +
     "<b>Estructura</b><br>• <i>There's every chance that drones <b>will</b> deliver…</i> · <i>The odds are that…</i><br>• Hipotético: <i>I wouldn't be surprised if that <b>happened</b>. · I'd be amazed if drones <b>could</b>…</i> (pasado)" + HR +
     "<b>Adverbios de certeza</b><br>• <i>undoubtedly, inevitably, probably, possibly, conceivably</i> — normalmente antes del verbo principal: <i>Robots will undoubtedly…</i>" + HR +
     "<b>Atención</b><br>• <i>It's doubtful <b>whether / if</b>…</i> · <i>There's no way <b>(that)</b> the council will…</i>",
  en="Certain → impossible: <i>undoubtedly · in all likelihood · every chance · the odds are · conceivably · little chance · doubtful whether · no way</i>" + HR +
     "<i>I wouldn't be surprised if it happened · I'd be amazed if they could…</i>" + HR +
     "<i>Robots will undoubtedly… · inevitably · conceivably</i>" + HR +
     "<i>doubtful whether · no way (that)</i>",
 ),
 leitura=dict(
  tit="Predicting the future of work: why experts disagree",
  texto="Few questions generate as much debate as the future of work in an age of artificial intelligence. Predictions range from the optimistic to the apocalyptic, and even the experts struggle to agree.\nOne influential study, published in 2013, estimated that nearly half of all jobs in the United States were at high risk of automation within two decades. The figure made headlines around the world. Later research, however, suggested that such estimates were almost certainly exaggerated. Most jobs, it argued, consist of many different tasks, and while some of those tasks are likely to be automated, there is little chance that entire professions will vanish overnight.\nWhat seems undoubtedly true is that the nature of many jobs will change. In all likelihood, routine tasks — data entry, basic accounting, simple customer service — will increasingly be performed by machines. The odds are that workers in these areas will need to shift towards tasks that require judgement, creativity and human interaction.\nWhether new jobs will be created fast enough to replace those that disappear is far less clear. Historically, technological revolutions have eventually generated more jobs than they destroyed, but the transition has often been painful, especially for older and less-qualified workers. Some economists believe the AI revolution will follow the same pattern; others doubt whether this time will be the same, given the speed at which the technology is developing.\nPerhaps the only safe prediction is that any confident prediction is likely to be wrong. As one researcher put it: \"I'd be amazed if anyone could tell you exactly what the job market will look like in 2050. But I'd be equally amazed if it looked anything like today's.\"",
  perguntas=[
   ["What did the 2013 study estimate?", "nearly half of US jobs were at high risk of automation", ["nearly half of US jobs were at high risk of automation", "no jobs would be affected", "all jobs would disappear by 2020"]],
   ["What did later research suggest?", "Such estimates were almost certainly exaggerated.", ["Such estimates were almost certainly exaggerated.", "The estimates were too low.", "Automation had stopped."]],
   ["Which tasks are likely to be automated?", "routine tasks like data entry", ["routine tasks like data entry", "creative tasks", "tasks requiring human interaction"]],
   ["Who has the transition often been painful for?", "older and less-qualified workers", ["older and less-qualified workers", "company owners", "university students"]],
   ["What is the only safe prediction, according to the text?", "Any confident prediction is likely to be wrong.", ["Any confident prediction is likely to be wrong.", "Robots will replace everyone.", "Nothing will change."]],
  ],
  glossario=[["apocalyptic", "apocalíptico", "apocalíptico", "predicting disaster"], ["make headlines", "virar manchete", "ser noticia", "be reported widely in the news"], ["vanish", "desaparecer", "desaparecer", "disappear suddenly"], ["data entry", "digitação de dados", "introducción de datos", "typing information into a computer"], ["less-qualified", "menos qualificado", "menos cualificado", "with fewer skills or qualifications"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva uma previsão (cerca de 130 palavras) sobre como será a sua profissão (ou uma que te interessa) em 2040. Use pelo menos oito expressões diferentes de grau de certeza da lição, indo do certo ao impossível.",
   es="Escribe una predicción (unas 130 palabras) sobre cómo será tu profesión (o una que te interese) en 2040. Usa al menos ocho expresiones distintas de grado de certeza de la lección, desde lo seguro hasta lo imposible.",
   en="Write a prediction (about 130 words) about what your profession (or one that interests you) will be like in 2040. Use at least eight different expressions of certainty from the lesson, ranging from certain to impossible."),
  min=120, usar=["will undoubtedly", "In all likelihood", "The odds are that", "there's every chance", "I wouldn't be surprised if", "it's doubtful whether", "I'd be amazed if", "There's no way"],
  modelo="Software engineering in 2040\nThe job of a software engineer will undoubtedly look very different in 2040. In all likelihood, AI tools will write most of the routine code, and engineers will spend more time designing systems and checking what machines produce.\nThe odds are that teams will be smaller and more international, and there's every chance that most of us will work remotely at least part of the time. I wouldn't be surprised if programming languages as we know them became much less important.\nHowever, it's doubtful whether AI will be able to understand clients' real needs without human help. I'd be amazed if companies trusted machines to make important ethical decisions on their own.\nThere's no way engineering will disappear completely. If anything, people who understand both technology and humans will be more valuable than ever.",
  dicas=dict(pt="Título · … will undoubtedly look very different in… · In all likelihood, … · The odds are that…, and there's every chance that… · I wouldn't be surprised if… (passado) · However, it's doubtful whether… · I'd be amazed if… (passado) · There's no way… · If anything, …", es="Título · … will undoubtedly look very different in… · In all likelihood, … · The odds are that…, and there's every chance that… · I wouldn't be surprised if… (pasado) · However, it's doubtful whether… · I'd be amazed if… (pasado) · There's no way… · If anything, …", en="Title · … will undoubtedly look very different in… · In all likelihood, … · The odds are that…, and there's every chance that… · I wouldn't be surprised if… (past) · However, it's doubtful whether… · I'd be amazed if… (past) · There's no way… · If anything, …"),
 ),
 ex=[
  ["In all ___, they'll take over the boring tasks.", "likelihood", ["likelihood", "likeness", "likely"]],
  ["…the boring, ___ tasks.", "repetitive", ["repetitive", "repetition", "repeated of"]],
  ["There's ___ chance they'll replace us completely.", "little", ["little", "few", "less"]],
  ["Engineering needs ___ and creativity.", "judgement", ["judgement", "judge", "judging"]],
  ["It's ___ whether AI will ever have both.", "doubtful", ["doubtful", "doubtless", "doubting"]],
  ["The ___ are that drones will deliver most food.", "odds", ["odds", "ends", "adds"]],
  ["I wouldn't be surprised if that ___ even sooner.", "happened", ["happened", "happens", "will happen"]],
  ["___. But I'd be amazed if drones could climb the stairs.", "Conceivably", ["Conceivably", "Conceivable", "Conceive"]],
  ["___ are I'll keep my job a bit longer.", "Chances", ["Chances", "Chance", "Changes"]],
  ["Let's make a ___.", "bet", ["bet", "bed", "bat"]],
  ["There's ___ chance self-driving buses will be running by 2035.", "every", ["every", "all", "each"]],
  ["The result is a ___ conclusion.", "foregone", ["foregone", "forgotten", "forgone of"]],
 ],
 ex2=[
  ["There's no ___ the council will approve them that quickly.", "way", ["way", "road", "means of"]],
  ["Prices will ___ rise after the new tax.", "inevitably", ["inevitably", "inevitable", "inevitability"]],
  ["I'd be amazed if she ___ the race.", "won", ["won", "wins", "will win"]],
  ["There's a good ___ that it will rain tomorrow.", "chance", ["chance", "change", "choice"]],
  ["It's doubtful ___ the project will finish on time.", "whether", ["whether", "weather", "that of"]],
  ["The new law will ___ affect thousands of workers.", "undoubtedly", ["undoubtedly", "undoubted", "doubtfully"]],
  ["The odds are ___ we'll lose the match.", "that", ["that", "what", "which"]],
  ["The loser ___ for dinner.", "pays", ["pays", "pay", "paying"]],
 ],
 falar=[
  ["In twenty years, will robots be doing our jobs?", "Daqui a vinte anos, os robôs vão estar fazendo os nossos trabalhos?", "Dentro de veinte años, ¿los robots harán nuestro trabajo?"],
  ["In all likelihood, they'll take over the boring, repetitive tasks.", "Com toda a probabilidade, vão assumir as tarefas chatas e repetitivas.", "Con toda probabilidad, se encargarán de las tareas aburridas y repetitivas."],
  ["There's little chance they'll replace us completely.", "Há pouca chance de nos substituírem completamente.", "Hay pocas posibilidades de que nos sustituyan del todo."],
  ["It's doubtful whether AI will ever have both.", "É duvidoso que a IA chegue a ter as duas coisas.", "Es dudoso que la IA llegue a tener ambas."],
  ["The odds are that drones will deliver most food within ten years.", "O mais provável é que drones entreguem a maior parte da comida em dez anos.", "Lo más probable es que los drones repartan la mayor parte de la comida en diez años."],
  ["I wouldn't be surprised if that happened even sooner.", "Eu não ficaria surpreso se isso acontecesse ainda mais cedo.", "No me sorprendería que pasara incluso antes."],
  ["I'd be amazed if drones could climb the stairs in the old town!", "Eu ficaria espantado se os drones conseguissem subir as escadas do centro histórico!", "¡Me asombraría que los drones pudieran subir las escaleras del casco antiguo!"],
  ["Chances are I'll keep my job a bit longer.", "É provável que eu mantenha o meu emprego mais um tempo.", "Lo más probable es que conserve mi trabajo un tiempo más."],
  ["There's no way the city council will approve them that quickly.", "Não tem como a prefeitura aprová-los tão rápido.", "Es imposible que el ayuntamiento los apruebe tan rápido."],
  ["The loser pays for dinner at the txoko.", "Quem perder paga o jantar no txoko.", "El que pierda paga la cena en el txoko."],
 ],
 trans=[
  ["neg", "Robots will replace engineers completely.", ["Robots won't replace engineers completely.", "Robots will not replace engineers completely."]],
  ["perg", "Drones will deliver most food within ten years.", ["Will drones deliver most food within ten years?"]],
  ["sujeito", "Leire will keep her job a bit longer.", ["Most delivery riders in Pamplona will keep their jobs a bit longer."], "Most delivery riders in Pamplona"],
  ["corrigir", "I wouldn't be surprised if that will happen sooner.", ["I wouldn't be surprised if that happened sooner."]],
  ["corrigir", "I'd be amazed if drones can climb stairs.", ["I'd be amazed if drones could climb stairs."]],
  ["corrigir", "It's doubtful that whether AI will be creative.", ["It's doubtful whether AI will be creative."]],
  ["corrigir", "In all likely, robots will take over boring tasks.", ["In all likelihood, robots will take over boring tasks."]],
  ["completar", "(…um resultado previsível) …a foregone ___", ["conclusion"]],
  ["completar", "(…ônibus autônomos) …self-driving ___", ["buses"]],
  ["completar", "(…as tarefas repetitivas) …the repetitive ___", ["tasks"]],
 ],
))

ES = {
 "…um plano de requalificação": "…un plan de reciclaje profesional",
 "…a nova fábrica de baterias": "…la nueva planta de baterías",
 "…a antiga fábrica de autopeças": "…la antigua fábrica de piezas de coche",
 "…um grande avanço": "…un gran avance",
 "…os testes de segurança": "…las pruebas de seguridad",
 "…cumprir o prazo do protótipo": "…cumplir el plazo del prototipo",
 "…um trabalho extra": "…un trabajillo extra",
 "…estabilidade no emprego": "…estabilidad laboral",
 "…uma carreira portfólio": "…una carrera de portafolio",
 "…as coisas saíram diferentes": "…las cosas salieron de otra manera",
 "…a nova equipe de robótica": "…el nuevo equipo de robótica",
 "…o trator de um vizinho": "…el tractor de un vecino",
 "…um resultado previsível": "…algo cantado",
 "…ônibus autônomos": "…autobuses autónomos",
 "…as tarefas repetitivas": "…las tareas repetitivas",
}

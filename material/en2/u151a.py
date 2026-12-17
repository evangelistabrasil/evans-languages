# Evans Languages — inglês v2 · C1 · Unidade 151 "O espaço e a exploração" · lições 1501–1505
L = []
HR = '<hr class="gram-sep">'

L.append(dict(
 id=1501, tit="I was going to be an astronaut: the future in the past", pt="O futuro no passado no C1: was / were going to (planos que mudaram), was about to / was on the point of (algo iminente que foi interrompido), would (futuro visto do passado), was to / was to have + particípio (destino ou plano oficial que não aconteceu) e was due to (horário previsto)", es="El futuro en el pasado en el C1: was / were going to (planes que cambiaron), was about to / was on the point of (algo inminente que se interrumpió), would (futuro visto desde el pasado), was to / was to have + participio (destino o plan oficial que no se cumplió) y was due to (horario previsto)", en="The future in the past at C1: was / were going to (plans that changed), was about to / was on the point of (something imminent that was interrupted), would (the future seen from the past), was to / was to have + past participle (destiny or an official plan that didn't happen) and was due to (scheduled time)",
 cenas=[dict(pt="No planetário de Pamplona", es="En el planetario de Pamplona", en="At the Pamplona planetarium"), dict(pt="O sonho de criança", es="El sueño de la infancia", en="A childhood dream")],
 dlg=[
  ["Leire", "You look like a child in a sweet shop, Tomás. Have you always loved space?", "Você está parecendo criança em loja de doces, Tomás. Você sempre amou o espaço?", "Pareces un niño en una tienda de golosinas, Tomás. ¿Siempre te ha encantado el espacio?"],
  ["Tomás", "Always. When I was seven, I was going to be an astronaut. I had it all planned.", "Sempre. Quando eu tinha sete anos, eu ia ser astronauta. Tinha tudo planejado.", "Siempre. A los siete años iba a ser astronauta. Lo tenía todo planeado."],
  ["Leire", "What happened?", "O que aconteceu?", "¿Y qué pasó?"],
  ["Tomás", "I found out you needed perfect eyesight. I was about to give up science completely, but my grandfather bought me a telescope.", "Descobri que precisava ter visão perfeita. Eu estava a ponto de largar a ciência de vez, mas o meu avô me deu um telescópio.", "Descubrí que hacía falta una vista perfecta. Estaba a punto de dejar las ciencias por completo, pero mi abuelo me regaló un telescopio."],
  ["Leire", "And that changed everything?", "E isso mudou tudo?", "¿Y eso lo cambió todo?"],
  ["Tomás", "Yes. I didn't know it then, but that telescope would lead me to engineering — and eventually to Navarre.", "Sim. Eu não sabia na época, mas aquele telescópio ia me levar à engenharia — e, no fim, a Navarra.", "Sí. Entonces no lo sabía, pero ese telescopio me llevaría a la ingeniería, y al final a Navarra."],
  ["Leire", "The show is due to start in five minutes. Is it about Mars?", "A sessão está prevista para começar em cinco minutos. É sobre Marte?", "La sesión está prevista para dentro de cinco minutos. ¿Es sobre Marte?"],
  ["Tomás", "It was to have been about Mars, but they've changed it to the history of the Moon landings.", "Era para ter sido sobre Marte, mas mudaram para a história das idas à Lua.", "Iba a ser sobre Marte, pero la han cambiado por la historia de los alunizajes."],
 ],
 cena2=[
  ["Leire", "Did you know one of the astronauts was on the point of missing the launch because of a fever?", "Você sabia que um dos astronautas esteve a ponto de perder o lançamento por causa de uma febre?", "¿Sabías que uno de los astronautas estuvo a punto de perderse el lanzamiento por una fiebre?"],
  ["Tomás", "Yes, and another one was to become the first person to walk on the Moon.", "Sim, e outro estava destinado a se tornar a primeira pessoa a andar na Lua.", "Sí, y otro estaba destinado a convertirse en la primera persona en pisar la Luna."],
  ["Leire", "Imagine knowing at the launch that your name would be in every history book.", "Imagina saber no lançamento que o seu nome estaria em todos os livros de história.", "Imagina saber en el lanzamiento que tu nombre estaría en todos los libros de historia."],
  ["Tomás", "Shh — the lights are going down. It's about to begin.", "Shh — as luzes estão apagando. Vai começar.", "Chis, se apagan las luces. Está a punto de empezar."],
 ],
 voc=[
  ["planetarium", "planetário", "planetario", "a building where images of the night sky are shown"],
  ["astronaut", "astronauta", "astronauta", "a person trained to travel into space"],
  ["was going to", "ia (plano no passado)", "iba a", "a past plan that may not have happened"],
  ["eyesight", "visão", "vista", "the ability to see"],
  ["was about to", "estava a ponto de", "estaba a punto de", "was going to do something very soon"],
  ["telescope", "telescópio", "telescopio", "an instrument for seeing distant objects"],
  ["would (future in the past)", "ia (futuro visto do passado)", "condicional (futuro en el pasado)", "the future from a past point of view"],
  ["eventually", "no fim, finalmente", "al final, con el tiempo", "after a long time"],
  ["be due to", "estar previsto para", "estar previsto que", "be scheduled to"],
  ["was to have been", "era para ter sido", "iba a haber sido", "a past plan that did not happen"],
  ["Moon landing", "ida à Lua, pouso na Lua", "alunizaje", "arriving on the surface of the Moon"],
  ["be on the point of", "estar a ponto de", "estar a punto de", "be about to"],
  ["launch", "lançamento", "lanzamiento", "the sending of a spacecraft into the air"],
  ["fever", "febre", "fiebre", "a high body temperature"],
  ["was to (destiny)", "estava destinado a", "estaba destinado a", "used for what happened later as if planned by fate"],
  ["history book", "livro de história", "libro de historia", "a book about the past"],
 ],
 gram=dict(
  pt="<b>was / were going to</b><br>• Plano no passado, muitas vezes não realizado: <i>When I was seven, I was going to be an astronaut.</i>" + HR +
     "<b>was about to / was on the point of + -ing</b><br>• Algo iminente: <i>I was about to give up science. · He was on the point of missing the launch.</i>" + HR +
     "<b>would</b><br>• O futuro visto de um momento no passado: <i>That telescope would lead me to engineering.</i> · <i>She knew her name would be in every history book.</i>" + HR +
     "<b>was to / was to have + particípio · was due to</b><br>• Destino: <i>He was to become the first person on the Moon.</i><br>• Plano não realizado: <i>It was to have been about Mars.</i><br>• Horário: <i>The show was due to start at seven.</i>",
  es="<b>was / were going to</b><br>• Plan en el pasado, a menudo no realizado: <i>When I was seven, I was going to be an astronaut.</i>" + HR +
     "<b>was about to / was on the point of + -ing</b><br>• Algo inminente: <i>I was about to give up science. · He was on the point of missing the launch.</i>" + HR +
     "<b>would</b><br>• El futuro visto desde un momento del pasado: <i>That telescope would lead me to engineering.</i> · <i>She knew her name would be in every history book.</i>" + HR +
     "<b>was to / was to have + participio · was due to</b><br>• Destino: <i>He was to become the first person on the Moon.</i><br>• Plan no realizado: <i>It was to have been about Mars.</i><br>• Horario: <i>The show was due to start at seven.</i>",
  en="<i>was going to</i> — a past plan (often not realised)" + HR +
     "<i>was about to · was on the point of + -ing</i> — imminent" + HR +
     "<i>would</i> — the future seen from the past" + HR +
     "<i>was to</i> (destiny) · <i>was to have been</i> (unrealised) · <i>was due to</i> (schedule)",
 ),
 leitura=dict(
  tit="The mission that almost didn't happen",
  texto="In the summer of 1969, three men sat at the top of a rocket in Florida, waiting for a launch that would change history. Few people watching on television knew how many times the mission had nearly been delayed or cancelled.\nThe original plan was very different. The first Moon landing was to have taken place on an earlier mission, but engineers discovered that the lunar module was not ready. A later mission was going to attempt the landing instead, and the crews were reorganised several times. Only months before the launch did it become clear which astronauts were to make history.\nEven on the day of the landing, the mission was on the point of being abandoned. As the lunar module descended, alarms sounded repeatedly because the onboard computer was overloaded. Engineers in Houston had only seconds to decide whether the crew should continue. They decided that the alarms were not dangerous, and the descent went on. Then, just as the module was about to land, the astronauts realised that the planned landing site was covered in large rocks. The commander took manual control and flew on, searching for a safe place, with very little fuel remaining.\nWhen the module finally touched down, the world did not yet know that the moment would become one of the most famous in human history. The astronauts themselves were too busy with checklists to celebrate.\nDecades later, historians still debate what would have happened if any of those decisions had gone the other way. What is certain is that success depended as much on quick thinking as on careful planning.",
  perguntas=[
   ["Why was the first landing not attempted on an earlier mission?", "The lunar module was not ready.", ["The lunar module was not ready.", "The weather was bad.", "The crew was ill."]],
   ["What caused the alarms during the descent?", "The onboard computer was overloaded.", ["The onboard computer was overloaded.", "The fuel tank was empty.", "A door was open."]],
   ["What was the problem with the planned landing site?", "It was covered in large rocks.", ["It was covered in large rocks.", "It was too dark.", "It was full of water."]],
   ["What did the commander do?", "took manual control and flew on", ["took manual control and flew on", "returned to Earth", "turned off the computer"]],
   ["What did success depend on, according to the text?", "quick thinking as much as careful planning", ["quick thinking as much as careful planning", "luck only", "the weather"]],
  ],
  glossario=[["rocket", "foguete", "cohete", "a vehicle that travels into space"], ["lunar module", "módulo lunar", "módulo lunar", "the part of a spacecraft that lands on the Moon"], ["crew", "tripulação", "tripulación", "the people working on a spacecraft"], ["descend", "descer", "descender", "move downwards"], ["touch down", "pousar", "tomar tierra, posarse", "land"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um parágrafo (cerca de 130 palavras) sobre um plano ou sonho da sua infância e o que aconteceu de verdade. Use pelo menos oito estruturas do futuro no passado: was going to, was about to, was on the point of, would, was to, was to have + particípio, was due to.",
   es="Escribe un párrafo (unas 130 palabras) sobre un plan o sueño de tu infancia y lo que pasó en realidad. Usa al menos ocho estructuras del futuro en el pasado: was going to, was about to, was on the point of, would, was to, was to have + participio, was due to.",
   en="Write a paragraph (about 130 words) about a childhood plan or dream and what really happened. Use at least eight future-in-the-past structures: was going to, was about to, was on the point of, would, was to, was to have + past participle, was due to."),
  min=120, usar=["I was going to be", "was to have", "was due to", "I was about to", "would", "was on the point of", "was to become", "I didn't know then"],
  modelo="When I was ten, I was going to be a professional footballer. My uncle had promised that I would play for a big club in São Paulo, and I believed him completely.\nThat summer, I was to have attended a trial at a famous academy, and my bus was due to leave at six in the morning. I was about to get on it when my mother received a phone call: the trial had been cancelled.\nI was so disappointed that I was on the point of giving up football altogether. Instead, I joined the school robotics club, just to have something to do on Saturdays.\nI didn't know then that the club would change my life. One of the other members was to become my best friend, and our first robot was the reason I chose to study engineering.",
  dicas=dict(pt="When I was ten, I was going to be… · …had promised that I would… · …I was to have attended… · …my bus was due to leave at… · I was about to get on it when… · …I was on the point of giving up… · I didn't know then that… would… · One of the other members was to become…", es="When I was ten, I was going to be… · …had promised that I would… · …I was to have attended… · …my bus was due to leave at… · I was about to get on it when… · …I was on the point of giving up… · I didn't know then that… would… · One of the other members was to become…", en="When I was ten, I was going to be… · …had promised that I would… · …I was to have attended… · …my bus was due to leave at… · I was about to get on it when… · …I was on the point of giving up… · I didn't know then that… would… · One of the other members was to become…"),
 ),
 ex=[
  ["Tomás looks like a child in a sweet ___.", "shop", ["shop", "ship", "shape"]],
  ["When he was seven, Tomás was ___ to be an astronaut.", "going", ["going", "gone", "goes"]],
  ["Tomás found out you needed perfect ___.", "eyesight", ["eyesight", "insight", "eyelid"]],
  ["Tomás was ___ to give up science completely.", "about", ["about", "around", "above"]],
  ["Tomás's grandfather bought him a ___.", "telescope", ["telescope", "microscope", "telephone"]],
  ["That telescope ___ lead Tomás to engineering.", "would", ["would", "will", "was"]],
  ["…and ___ to Navarre.", "eventually", ["eventually", "eventual", "events"]],
  ["The planetarium show is ___ to start in five minutes.", "due", ["due", "dew", "do"]],
  ["The show was to have ___ about Mars.", "been", ["been", "be", "being"]],
  ["They've changed it to the history of the Moon ___.", "landings", ["landings", "landlords", "lands"]],
  ["One astronaut was on the point of ___ the launch.", "missing", ["missing", "miss", "missed"]],
  ["Another astronaut ___ to become the first person to walk on the Moon.", "was", ["was", "would", "had"]],
 ],
 ex2=[
  ["She knew her name ___ be in every history book.", "would", ["would", "will", "shall"]],
  ["Shh — the planetarium show is ___ to begin.", "about", ["about", "around", "due of"]],
  ["Leire was going to study astronomy, but she ___ medicine instead.", "chose", ["chose", "choose", "chosen"]],
  ["The rocket was ___ to launch at 9.32, and it did.", "due", ["due", "dew", "duty"]],
  ["Xabier was on the ___ of leaving when the stars appeared.", "point", ["point", "verge of's", "edge's"]],
  ["The trip to the observatory was to ___ taken place in May, but it was cancelled.", "have", ["have", "has", "had"]],
  ["Little did Tomás know that he ___ one day live in Spain.", "would", ["would", "will", "was"]],
  ["The astronauts were ___ to land when the alarm sounded.", "about", ["about", "around", "almost"]],
 ],
 falar=[
  ["When I was seven, I was going to be an astronaut.", "Quando eu tinha sete anos, eu ia ser astronauta.", "A los siete años iba a ser astronauta."],
  ["I was about to give up science completely.", "Eu estava a ponto de largar a ciência de vez.", "Estaba a punto de dejar las ciencias por completo."],
  ["My grandfather bought me a telescope.", "O meu avô me deu um telescópio.", "Mi abuelo me regaló un telescopio."],
  ["That telescope would lead me to engineering — and eventually to Navarre.", "Aquele telescópio ia me levar à engenharia — e, no fim, a Navarra.", "Ese telescopio me llevaría a la ingeniería, y al final a Navarra."],
  ["The show is due to start in five minutes.", "A sessão está prevista para começar em cinco minutos.", "La sesión está prevista para dentro de cinco minutos."],
  ["It was to have been about Mars.", "Era para ter sido sobre Marte.", "Iba a ser sobre Marte."],
  ["One of the astronauts was on the point of missing the launch.", "Um dos astronautas esteve a ponto de perder o lançamento.", "Uno de los astronautas estuvo a punto de perderse el lanzamiento."],
  ["Another one was to become the first person to walk on the Moon.", "Outro estava destinado a se tornar a primeira pessoa a andar na Lua.", "Otro estaba destinado a convertirse en la primera persona en pisar la Luna."],
  ["Imagine knowing that your name would be in every history book.", "Imagina saber que o seu nome estaria em todos os livros de história.", "Imagina saber que tu nombre estaría en todos los libros de historia."],
  ["The lights are going down. It's about to begin.", "As luzes estão apagando. Vai começar.", "Se apagan las luces. Está a punto de empezar."],
 ],
 trans=[
  ["neg", "Tomás was going to be a doctor as a child.", ["Tomás wasn't going to be a doctor as a child.", "Tomás was not going to be a doctor as a child."]],
  ["perg", "Tomás's grandfather bought him a telescope.", ["Did Tomás's grandfather buy him a telescope?"]],
  ["sujeito", "The astronaut was about to land.", ["The astronauts were about to land."], "The astronauts"],
  ["corrigir", "When I was seven, I will be an astronaut.", ["When I was seven, I was going to be an astronaut."]],
  ["corrigir", "The show was to be about Mars, but they changed it last week.", ["The show was to have been about Mars, but they changed it last week."]],
  ["corrigir", "Tomás was about giving up science.", ["Tomás was about to give up science.", "Tomás was on the point of giving up science."]],
  ["corrigir", "He didn't know that the telescope will change his life.", ["He didn't know that the telescope would change his life."]],
  ["completar", "(…o planetário de Pamplona) …the Pamplona ___", ["planetarium"]],
  ["completar", "(…o telescópio do avô) …Grandpa's ___", ["telescope"]],
  ["completar", "(…o lançamento do foguete) …the rocket ___", ["launch"]],
 ],
))

L.append(dict(
 id=1502, tit="Lift-off: the vocabulary of space travel", pt="Vocabulário das viagens espaciais no C1: lançamento e voo (launch, lift-off, blast off, orbit, re-enter the atmosphere, splash down), naves e equipamentos (spacecraft, space station, satellite, rover, probe, payload), pessoas e missões (crew, mission control, spacewalk) e a física básica (gravity, weightlessness, zero gravity)", es="Vocabulario de los viajes espaciales en el C1: lanzamiento y vuelo (launch, lift-off, blast off, orbit, re-enter the atmosphere, splash down), naves y equipos (spacecraft, space station, satellite, rover, probe, payload), personas y misiones (crew, mission control, spacewalk) y la física básica (gravity, weightlessness, zero gravity)", en="Space travel vocabulary at C1: launch and flight (launch, lift-off, blast off, orbit, re-enter the atmosphere, splash down), craft and equipment (spacecraft, space station, satellite, rover, probe, payload), people and missions (crew, mission control, spacewalk) and basic physics (gravity, weightlessness, zero gravity)",
 cenas=[dict(pt="O lançamento ao vivo", es="El lanzamiento en directo", en="The live launch"), dict(pt="A vida na estação", es="La vida en la estación", en="Life on the station")],
 dlg=[
  ["Xabier", "Tomás, come quick! They're showing the launch live. A new crew is going to the space station.", "Tomás, vem rápido! Estão mostrando o lançamento ao vivo. Uma nova tripulação está indo para a estação espacial.", "¡Tomás, ven rápido! Están dando el lanzamiento en directo. Una nueva tripulación va a la estación espacial."],
  ["Tomás", "Ten, nine, eight… and lift-off! Look at the flames!", "Dez, nove, oito… e decolagem! Olha as chamas!", "Diez, nueve, ocho… ¡y despegue! ¡Mira las llamas!"],
  ["Xabier", "How long will it take them to reach orbit?", "Quanto tempo eles vão levar para chegar à órbita?", "¿Cuánto tardarán en llegar a la órbita?"],
  ["Tomás", "About nine minutes. Then the spacecraft will need a day or so to dock with the station.", "Uns nove minutos. Depois a nave vai precisar de mais ou menos um dia para se acoplar à estação.", "Unos nueve minutos. Luego la nave necesitará más o menos un día para acoplarse a la estación."],
  ["Xabier", "What's the payload? Just the astronauts?", "Qual é a carga? Só os astronautas?", "¿Cuál es la carga? ¿Solo los astronautas?"],
  ["Tomás", "No, they're also carrying supplies and experiments — plants, mice, even a small satellite.", "Não, eles também levam suprimentos e experimentos — plantas, camundongos, até um pequeno satélite.", "No, también llevan suministros y experimentos: plantas, ratones, hasta un pequeño satélite."],
  ["Xabier", "Listen to mission control. Everyone sounds so calm.", "Escuta o controle da missão. Todo mundo parece tão calmo.", "Escucha al control de la misión. Todos suenan tan tranquilos."],
  ["Tomás", "They've trained for years. The dangerous part is re-entering the atmosphere at the end.", "Eles treinaram por anos. A parte perigosa é reentrar na atmosfera no final.", "Llevan años entrenando. Lo peligroso es la reentrada en la atmósfera al final."],
 ],
 cena2=[
  ["Xabier", "How do they sleep without gravity?", "Como eles dormem sem gravidade?", "¿Cómo duermen sin gravedad?"],
  ["Tomás", "In sleeping bags tied to the wall. With weightlessness, there's no up or down.", "Em sacos de dormir presos na parede. Sem peso, não existe em cima nem embaixo.", "En sacos de dormir atados a la pared. Con la ingravidez, no hay arriba ni abajo."],
  ["Xabier", "And when they come home?", "E quando eles voltam?", "¿Y cuando vuelven?"],
  ["Tomás", "The capsule splashes down in the sea, and they can hardly walk for the first few days. Their muscles have forgotten gravity.", "A cápsula cai no mar, e eles mal conseguem andar nos primeiros dias. Os músculos esqueceram a gravidade.", "La cápsula amerriza en el mar y apenas pueden caminar los primeros días. Sus músculos han olvidado la gravedad."],
 ],
 voc=[
  ["live", "ao vivo", "en directo", "broadcast as it happens"],
  ["crew", "tripulação", "tripulación", "the people working on a spacecraft"],
  ["space station", "estação espacial", "estación espacial", "a large spacecraft where people live and work"],
  ["lift-off", "decolagem", "despegue", "the moment a rocket leaves the ground"],
  ["orbit", "órbita", "órbita", "the path of an object around a planet"],
  ["spacecraft", "nave espacial", "nave espacial", "a vehicle for travelling in space"],
  ["dock", "acoplar-se", "acoplarse", "join with another spacecraft"],
  ["payload", "carga útil", "carga útil", "what a rocket carries"],
  ["supplies", "suprimentos", "suministros", "food, water and equipment"],
  ["satellite", "satélite", "satélite", "an object that orbits a planet"],
  ["mission control", "controle da missão", "control de la misión", "the team on Earth that directs a mission"],
  ["re-enter the atmosphere", "reentrar na atmosfera", "reentrar en la atmósfera", "come back into the air around Earth"],
  ["gravity", "gravidade", "gravedad", "the force that pulls things to the ground"],
  ["weightlessness", "ausência de peso", "ingravidez", "the state of having no weight"],
  ["capsule", "cápsula", "cápsula", "a small part of a spacecraft for the crew"],
  ["splash down", "amerissar, cair no mar", "amerizar", "land in the sea"],
 ],
 gram=dict(
  pt="<b>Lançamento e voo</b><br>• <i>launch · lift-off / blast off · reach orbit · go into orbit around · dock with · re-enter the atmosphere · splash down / touch down</i>" + HR +
     "<b>Naves e equipamentos</b><br>• <i>spacecraft</i> (plural igual: <i>two spacecraft</i>) · <i>space station · satellite · rover</i> (veículo que anda) · <i>probe</i> (sonda sem tripulação) · <i>payload</i>" + HR +
     "<b>Pessoas e missões</b><br>• <i>crew · astronaut · mission control · a spacewalk · a crewed / uncrewed mission</i>" + HR +
     "<b>Física</b><br>• <i>gravity · weightlessness · zero gravity · the atmosphere · a vacuum</i><br>• Substantivo e verbo: <i>a launch / to launch · an orbit / to orbit</i>",
  es="<b>Lanzamiento y vuelo</b><br>• <i>launch · lift-off / blast off · reach orbit · go into orbit around · dock with · re-enter the atmosphere · splash down / touch down</i>" + HR +
     "<b>Naves y equipos</b><br>• <i>spacecraft</i> (plural igual: <i>two spacecraft</i>) · <i>space station · satellite · rover</i> (vehículo con ruedas) · <i>probe</i> (sonda sin tripulación) · <i>payload</i>" + HR +
     "<b>Personas y misiones</b><br>• <i>crew · astronaut · mission control · a spacewalk · a crewed / uncrewed mission</i>" + HR +
     "<b>Física</b><br>• <i>gravity · weightlessness · zero gravity · the atmosphere · a vacuum</i><br>• Sustantivo y verbo: <i>a launch / to launch · an orbit / to orbit</i>",
  en="<i>launch · lift-off · reach orbit · dock with · re-enter the atmosphere · splash down</i>" + HR +
     "<i>spacecraft</i> (same plural) · <i>space station · satellite · rover · probe · payload</i>" + HR +
     "<i>crew · mission control · spacewalk · crewed / uncrewed</i>" + HR +
     "<i>gravity · weightlessness · a vacuum</i>",
 ),
 leitura=dict(
  tit="Living on the space station",
  texto="For more than two decades, there has been a permanent human presence in orbit around the Earth. The International Space Station, roughly the size of a football field, travels at about 28,000 kilometres per hour and circles the planet approximately every ninety minutes. Its crew therefore sees around sixteen sunrises and sixteen sunsets every day.\nLife on board is very different from life on Earth. In weightlessness, nothing stays where you put it: tools, food and even drops of water float away unless they are fixed with straps or Velcro. Astronauts sleep in small cabins, zipped into sleeping bags attached to the wall, and they exercise for around two hours a day to prevent their muscles and bones from weakening.\nMost of the crew's time is spent on scientific experiments. Researchers on Earth use the station to study how plants grow without gravity, how the human body changes during long missions and how materials behave in space. Some of this research is directly relevant to future journeys to the Moon and Mars, which will last far longer than a typical stay on the station.\nSupplies are delivered regularly by uncrewed cargo spacecraft, which dock with the station and are later filled with rubbish before burning up as they re-enter the atmosphere. Water is carefully recycled, including, famously, the moisture from astronauts' breath and urine.\nReturning to Earth can be the hardest part. After months in orbit, astronauts often struggle to stand and walk, and it may take weeks for their sense of balance to recover fully.",
  perguntas=[
   ["How often does the station circle the Earth?", "approximately every ninety minutes", ["approximately every ninety minutes", "once a day", "once a week"]],
   ["Why must objects be fixed with straps or Velcro?", "They float away in weightlessness.", ["They float away in weightlessness.", "The station shakes.", "There is too much wind."]],
   ["Why do astronauts exercise for two hours a day?", "to prevent muscles and bones from weakening", ["to prevent muscles and bones from weakening", "to keep warm", "to pass the time"]],
   ["What happens to cargo spacecraft after use?", "They burn up during re-entry, full of rubbish.", ["They burn up during re-entry, full of rubbish.", "They stay attached forever.", "They fly to Mars."]],
   ["What can be the hardest part of a mission?", "returning to Earth", ["returning to Earth", "the launch", "the experiments"]],
  ],
  glossario=[["permanent", "permanente", "permanente", "lasting for a long time"], ["strap", "alça, correia", "correa", "a strip of material used to hold something"], ["cargo", "carga", "carga", "goods carried by a vehicle"], ["moisture", "umidade", "humedad", "small drops of water"], ["balance", "equilíbrio", "equilibrio", "the ability to stay upright"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um parágrafo (cerca de 130 palavras) imaginando um dia na estação espacial, do ponto de vista de um astronauta. Use pelo menos oito palavras e expressões do vocabulário espacial.",
   es="Escribe un párrafo (unas 130 palabras) imaginando un día en la estación espacial, desde el punto de vista de un astronauta. Usa al menos ocho palabras y expresiones del vocabulario espacial.",
   en="Write a paragraph (about 130 words) imagining a day on the space station from an astronaut's point of view. Use at least eight words and expressions from space vocabulary."),
  min=120, usar=["orbit", "crew", "weightlessness", "gravity", "mission control", "spacecraft", "docked", "re-enter the atmosphere"],
  modelo="Day 47 in orbit. I woke up at six, unzipped my sleeping bag and floated towards the kitchen, where the rest of the crew were already having breakfast. After seven weeks, I've almost got used to weightlessness, although I still lose my spoon at least once a day.\nIn the morning, I worked on an experiment about how tomato plants grow without gravity. The results are surprising: the roots seem confused about which direction to grow in.\nAt lunchtime, we had a video call with mission control. They confirmed that a cargo spacecraft carrying fresh fruit had successfully docked with the station.\nIn the afternoon, I did my two hours of exercise and then spent half an hour looking at Brazil through the window.\nIn three weeks, our capsule will re-enter the atmosphere. I'll miss this view.",
  dicas=dict(pt="Day 47 in orbit · …the rest of the crew were already… · …I've almost got used to weightlessness, although… · …how… grow without gravity · …we had a video call with mission control · …a cargo spacecraft… had successfully docked with… · …our capsule will re-enter the atmosphere", es="Day 47 in orbit · …the rest of the crew were already… · …I've almost got used to weightlessness, although… · …how… grow without gravity · …we had a video call with mission control · …a cargo spacecraft… had successfully docked with… · …our capsule will re-enter the atmosphere", en="Day 47 in orbit · …the rest of the crew were already… · …I've almost got used to weightlessness, although… · …how… grow without gravity · …we had a video call with mission control · …a cargo spacecraft… had successfully docked with… · …our capsule will re-enter the atmosphere"),
 ),
 ex=[
  ["They're showing the launch ___.", "live", ["live", "life", "alive"]],
  ["A new ___ is going to the space station.", "crew", ["crew", "crow", "screw"]],
  ["Ten, nine, eight… and ___!", "lift-off", ["lift-off", "lift-up", "lift-out"]],
  ["How long will it take them to reach ___?", "orbit", ["orbit", "orbital", "habit"]],
  ["The ___ will need a day to dock with the station.", "spacecraft", ["spacecraft", "spaceship's", "spacecrafts"]],
  ["The spacecraft will ___ with the station.", "dock", ["dock", "duck", "deck"]],
  ["What's the ___? Just the astronauts?", "payload", ["payload", "payroll", "download"]],
  ["They're also carrying ___ and experiments.", "supplies", ["supplies", "surprises", "suppliers"]],
  ["They're even carrying a small ___.", "satellite", ["satellite", "settlement", "saddle"]],
  ["Listen to mission ___.", "control", ["control", "controller's", "console"]],
  ["The dangerous part is re-entering the ___.", "atmosphere", ["atmosphere", "hemisphere", "atmospheric"]],
  ["How do they sleep without ___?", "gravity", ["gravity", "gravy", "graveyard"]],
 ],
 ex2=[
  ["With ___, there's no up or down.", "weightlessness", ["weightlessness", "weightless", "weighting"]],
  ["The capsule ___ down in the sea.", "splashes", ["splashes", "splatters", "smashes"]],
  ["The astronauts' ___ have forgotten gravity.", "muscles", ["muscles", "mussels", "muzzles"]],
  ["Two ___ docked with the station last month.", "spacecraft", ["spacecraft", "spacecrafts", "spacecraft's"]],
  ["A ___ is a robot vehicle that drives on another planet.", "rover", ["rover", "rower", "river"]],
  ["The uncrewed ___ sent back photos of Saturn's moons.", "probe", ["probe", "prove", "probation"]],
  ["One astronaut went on a six-hour ___ to repair a solar panel.", "spacewalk", ["spacewalk", "spacewalking", "walkspace"]],
  ["Sound cannot travel in a ___.", "vacuum", ["vacuum", "vacancy", "vaccine"]],
 ],
 falar=[
  ["They're showing the launch live.", "Estão mostrando o lançamento ao vivo.", "Están dando el lanzamiento en directo."],
  ["A new crew is going to the space station.", "Uma nova tripulação está indo para a estação espacial.", "Una nueva tripulación va a la estación espacial."],
  ["Ten, nine, eight… and lift-off!", "Dez, nove, oito… e decolagem!", "Diez, nueve, ocho… ¡y despegue!"],
  ["The spacecraft will need a day to dock with the station.", "A nave vai precisar de um dia para se acoplar à estação.", "La nave necesitará un día para acoplarse a la estación."],
  ["They're also carrying supplies and experiments.", "Eles também levam suprimentos e experimentos.", "También llevan suministros y experimentos."],
  ["Listen to mission control. Everyone sounds so calm.", "Escuta o controle da missão. Todo mundo parece tão calmo.", "Escucha al control de la misión. Todos suenan tan tranquilos."],
  ["The dangerous part is re-entering the atmosphere.", "A parte perigosa é reentrar na atmosfera.", "Lo peligroso es la reentrada en la atmósfera."],
  ["How do they sleep without gravity?", "Como eles dormem sem gravidade?", "¿Cómo duermen sin gravedad?"],
  ["With weightlessness, there's no up or down.", "Sem peso, não existe em cima nem embaixo.", "Con la ingravidez, no hay arriba ni abajo."],
  ["The capsule splashes down in the sea.", "A cápsula cai no mar.", "La cápsula amerriza en el mar."],
 ],
 trans=[
  ["neg", "The crew can walk easily after the mission.", ["The crew can't walk easily after the mission.", "The crew cannot walk easily after the mission."]],
  ["perg", "The spacecraft has docked with the station.", ["Has the spacecraft docked with the station?"]],
  ["sujeito", "The astronaut sleeps in a sleeping bag.", ["The astronauts sleep in sleeping bags."], "The astronauts"],
  ["corrigir", "Three spacecrafts docked with the station this year.", ["Three spacecraft docked with the station this year."]],
  ["corrigir", "The capsule splashed up in the sea.", ["The capsule splashed down in the sea."]],
  ["corrigir", "The spacecraft will dock to the station tomorrow.", ["The spacecraft will dock with the station tomorrow."]],
  ["corrigir", "The crew re-entered into the atmosphere safely.", ["The crew re-entered the atmosphere safely."]],
  ["completar", "(…a estação espacial internacional) …the International Space ___", ["Station"]],
  ["completar", "(…a tripulação da nave) …the spacecraft's ___", ["crew"]],
  ["completar", "(…os sacos de dormir dos astronautas) …the astronauts' sleeping ___", ["bags"]],
 ],
))

L.append(dict(
 id=1503, tit="Far-fetched or plausible? The language of probability", pt="A linguagem da probabilidade no C1: substantivos (probability, likelihood, the odds, a chance in a million), adjetivos (plausible, conceivable, inconceivable, far-fetched, remote, slim) e expressões (in all likelihood, there's every chance that, the odds are that, it's a safe bet that, I wouldn't rule it out) — para falar de vida em outros planetas", es="El lenguaje de la probabilidad en el C1: sustantivos (probability, likelihood, the odds, a chance in a million), adjetivos (plausible, conceivable, inconceivable, far-fetched, remote, slim) y expresiones (in all likelihood, there's every chance that, the odds are that, it's a safe bet that, I wouldn't rule it out), para hablar de vida en otros planetas", en="The language of probability at C1: nouns (probability, likelihood, the odds, a chance in a million), adjectives (plausible, conceivable, inconceivable, far-fetched, remote, slim) and expressions (in all likelihood, there's every chance that, the odds are that, it's a safe bet that, I wouldn't rule it out) — to talk about life on other planets",
 cenas=[dict(pt="Estamos sozinhos?", es="¿Estamos solos?", en="Are we alone?"), dict(pt="Uma aposta", es="Una apuesta", en="A bet")],
 dlg=[
  ["Iker", "Do you honestly think there's life on other planets, Tomás?", "Você acha mesmo que existe vida em outros planetas, Tomás?", "¿De verdad crees que hay vida en otros planetas, Tomás?"],
  ["Tomás", "Simple life, almost certainly. With billions of planets in our galaxy alone, the odds are that bacteria exist somewhere.", "Vida simples, quase com certeza. Com bilhões de planetas só na nossa galáxia, o mais provável é que existam bactérias em algum lugar.", "Vida simple, casi seguro. Con miles de millones de planetas solo en nuestra galaxia, lo más probable es que existan bacterias en algún sitio."],
  ["Iker", "And intelligent aliens? Little green men?", "E alienígenas inteligentes? Homenzinhos verdes?", "¿Y extraterrestres inteligentes? ¿Hombrecillos verdes?"],
  ["Tomás", "It's not inconceivable, but the likelihood of us ever meeting them is extremely remote.", "Não é inconcebível, mas a probabilidade de algum dia os encontrarmos é extremamente remota.", "No es inconcebible, pero la probabilidad de que lleguemos a conocerlos es remotísima."],
  ["Iker", "My uncle says aliens built the pyramids.", "O meu tio diz que alienígenas construíram as pirâmides.", "Mi tío dice que los extraterrestres construyeron las pirámides."],
  ["Tomás", "That's completely far-fetched. There's plenty of evidence that people built them.", "Isso é totalmente absurdo. Há muita evidência de que foram pessoas que as construíram.", "Eso es totalmente descabellado. Hay muchísimas pruebas de que las construyeron personas."],
  ["Iker", "What about life on one of Jupiter's moons? I read something about oceans under the ice.", "E vida numa das luas de Júpiter? Li algo sobre oceanos debaixo do gelo.", "¿Y vida en una de las lunas de Júpiter? Leí algo sobre océanos bajo el hielo."],
  ["Tomás", "That's actually plausible. I wouldn't rule it out. In all likelihood, it's one of the best places to look.", "Isso é plausível, na verdade. Eu não descartaria. Com toda a probabilidade, é um dos melhores lugares para procurar.", "Eso sí es plausible. No lo descartaría. Con toda probabilidad, es uno de los mejores sitios para buscar."],
 ],
 cena2=[
  ["Iker", "Let's make a bet. Will we find life before 2050?", "Vamos fazer uma aposta. A gente vai encontrar vida antes de 2050?", "Hagamos una apuesta. ¿Encontraremos vida antes de 2050?"],
  ["Tomás", "There's every chance we'll find signs of it. But proof? The chances are slim.", "Há toda a chance de encontrarmos sinais dela. Mas prova? As chances são pequenas.", "Es muy posible que encontremos indicios. ¿Pero pruebas? Las posibilidades son escasas."],
  ["Iker", "OK. I say yes. The loser buys dinner.", "Ok. Eu digo que sim. Quem perder paga o jantar.", "Vale. Yo digo que sí. El que pierda paga la cena."],
  ["Tomás", "It's a safe bet that we'll both have forgotten by then!", "É quase certo que a gente já vai ter esquecido até lá!", "¡Lo más seguro es que para entonces los dos nos hayamos olvidado!"],
 ],
 voc=[
  ["almost certainly", "quase com certeza", "casi con toda seguridad", "very probably"],
  ["galaxy", "galáxia", "galaxia", "a very large group of stars"],
  ["the odds are that", "o mais provável é que", "lo más probable es que", "it is likely that"],
  ["bacteria", "bactérias", "bacterias", "very small living things"],
  ["alien", "alienígena", "extraterrestre", "a creature from another planet"],
  ["inconceivable", "inconcebível", "inconcebible", "impossible to imagine"],
  ["likelihood", "probabilidade", "probabilidad", "how likely something is"],
  ["remote", "remoto", "remoto", "very small (of a chance)"],
  ["far-fetched", "absurdo, rebuscado", "descabellado, inverosímil", "very unlikely to be true"],
  ["plausible", "plausível", "plausible", "possibly true"],
  ["rule out", "descartar", "descartar", "decide that something is impossible"],
  ["in all likelihood", "com toda a probabilidade", "con toda probabilidad", "very probably"],
  ["make a bet", "fazer uma aposta", "hacer una apuesta", "agree that the loser will pay"],
  ["there's every chance", "há toda a chance", "es muy posible", "it is very likely"],
  ["slim", "pequeno, remoto (chance)", "escaso", "very small"],
  ["a safe bet", "uma aposta segura, quase certo", "una apuesta segura", "something very likely to happen"],
 ],
 gram=dict(
  pt="<b>Muito provável</b><br>• <i>almost certainly · in all likelihood · there's every chance that… · the odds are that… · it's a safe bet that…</i>" + HR +
     "<b>Possível</b><br>• <i>plausible · conceivable · it's not inconceivable that… · I wouldn't rule it out</i>" + HR +
     "<b>Pouco provável / impossível</b><br>• <i>the chances are slim · a remote possibility · far-fetched · inconceivable · a chance in a million</i>" + HR +
     "<b>Substantivos e colocações</b><br>• <i>the likelihood of + -ing / that · the probability of · the odds of / against</i><br>• <i>The odds are against it.</i> (= improvável) · <i>The odds are that…</i> (= provável)",
  es="<b>Muy probable</b><br>• <i>almost certainly · in all likelihood · there's every chance that… · the odds are that… · it's a safe bet that…</i>" + HR +
     "<b>Posible</b><br>• <i>plausible · conceivable · it's not inconceivable that… · I wouldn't rule it out</i>" + HR +
     "<b>Poco probable / imposible</b><br>• <i>the chances are slim · a remote possibility · far-fetched · inconceivable · a chance in a million</i>" + HR +
     "<b>Sustantivos y colocaciones</b><br>• <i>the likelihood of + -ing / that · the probability of · the odds of / against</i><br>• <i>The odds are against it.</i> (= improbable) · <i>The odds are that…</i> (= probable)",
  en="Likely: <i>almost certainly · in all likelihood · there's every chance · the odds are that · a safe bet</i>" + HR +
     "Possible: <i>plausible · conceivable · not inconceivable · I wouldn't rule it out</i>" + HR +
     "Unlikely: <i>slim · remote · far-fetched · inconceivable</i>" + HR +
     "<i>the likelihood of · the odds are against it</i>",
 ),
 leitura=dict(
  tit="Is anybody out there?",
  texto="For most of human history, the question of whether life exists elsewhere in the universe belonged to philosophy and science fiction. Today it is a serious scientific field, known as astrobiology, and the answer seems more within reach than ever before.\nOne reason for optimism is the sheer number of planets. Since the 1990s, astronomers have confirmed the existence of thousands of planets orbiting other stars, and statistical estimates suggest that our galaxy alone may contain billions. A significant proportion of these are thought to lie in the so-called habitable zone, where temperatures might allow liquid water to exist. Given these numbers, many scientists consider it highly plausible that simple life has arisen somewhere.\nCloser to home, several places in our own solar system are considered promising. Mars once had rivers and lakes, and microscopic life may conceivably survive beneath its surface. Some of the icy moons of Jupiter and Saturn are believed to hide vast oceans under their frozen crusts, and in all likelihood these oceans contain many of the chemical ingredients that life requires.\nIntelligent life is a different matter. Despite decades of searching for radio signals, no convincing evidence has been found. Some researchers argue that technological civilisations may be extremely rare, or that they tend to last only a short time. Others point out that the distances involved are so enormous that, even if such civilisations exist, the odds of contact are slim.\nWhatever the answer, the discovery of even a single microbe beyond Earth would be one of the most significant events in history, changing our understanding of life itself.",
  perguntas=[
   ["What is astrobiology?", "the scientific study of life in the universe", ["the scientific study of life in the universe", "a type of science fiction", "the study of stars only"]],
   ["What is the habitable zone?", "a region where liquid water might exist", ["a region where liquid water might exist", "the surface of the Sun", "a part of the Earth"]],
   ["What do some icy moons of Jupiter and Saturn hide?", "oceans under their frozen crusts", ["oceans under their frozen crusts", "volcanoes of gold", "ancient cities"]],
   ["What has decades of searching for radio signals produced?", "no convincing evidence", ["no convincing evidence", "proof of aliens", "thousands of messages"]],
   ["What would be one of the most significant events in history?", "the discovery of a single microbe beyond Earth", ["the discovery of a single microbe beyond Earth", "a new telescope", "a trip to the Moon"]],
  ],
  glossario=[["within reach", "ao alcance", "al alcance", "possible to achieve"], ["sheer", "puro, enorme", "enorme, mero", "used to emphasise size or amount"], ["arise", "surgir", "surgir", "begin to exist"], ["crust", "crosta", "corteza", "the hard outer layer"], ["microbe", "micróbio", "microbio", "a very small living thing"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um parágrafo (cerca de 130 palavras) dando a sua opinião sobre três possibilidades: (1) encontrar vida simples em outro planeta, (2) contato com alienígenas inteligentes, (3) uma teoria da conspiração sobre o espaço. Use pelo menos oito expressões de probabilidade.",
   es="Escribe un párrafo (unas 130 palabras) dando tu opinión sobre tres posibilidades: (1) encontrar vida simple en otro planeta, (2) contacto con extraterrestres inteligentes, (3) una teoría de la conspiración sobre el espacio. Usa al menos ocho expresiones de probabilidad.",
   en="Write a paragraph (about 130 words) giving your opinion on three possibilities: (1) finding simple life on another planet, (2) contact with intelligent aliens, (3) a conspiracy theory about space. Use at least eight expressions of probability."),
  min=120, usar=["almost certainly", "the odds are that", "in all likelihood", "it's not inconceivable", "the chances", "slim", "far-fetched", "I wouldn't rule it out"],
  modelo="In my view, simple life almost certainly exists somewhere beyond Earth. With so many planets in our galaxy, the odds are that at least a few of them have the right conditions. In all likelihood, the first discovery will be something very small, such as bacteria in an underground ocean.\nIntelligent aliens are a different story. It's not inconceivable that other civilisations exist, but the distances are so enormous that the chances of meeting them are extremely slim.\nAs for conspiracy theories, the idea that the Moon landings were filmed in a studio is completely far-fetched. Thousands of engineers worked on the missions, and the evidence is overwhelming.\nStill, the universe has surprised us many times before. If you asked me whether we will find life in my lifetime, I wouldn't rule it out.",
  dicas=dict(pt="In my view, simple life almost certainly… · …the odds are that… · In all likelihood, … · It's not inconceivable that…, but… · …the chances of… are extremely slim · …is completely far-fetched · …I wouldn't rule it out", es="In my view, simple life almost certainly… · …the odds are that… · In all likelihood, … · It's not inconceivable that…, but… · …the chances of… are extremely slim · …is completely far-fetched · …I wouldn't rule it out", en="In my view, simple life almost certainly… · …the odds are that… · In all likelihood, … · It's not inconceivable that…, but… · …the chances of… are extremely slim · …is completely far-fetched · …I wouldn't rule it out"),
 ),
 ex=[
  ["Simple life on other planets? ___ certainly.", "Almost", ["Almost", "Most", "Nearly all"]],
  ["There are billions of planets in our ___ alone.", "galaxy", ["galaxy", "gallery", "galaxies'"]],
  ["The ___ are that bacteria exist somewhere.", "odds", ["odds", "ends", "adds"]],
  ["Little green men? It's not ___.", "inconceivable", ["inconceivable", "unconceivable", "inconsiderable"]],
  ["The ___ of meeting aliens is extremely remote.", "likelihood", ["likelihood", "likeness", "livelihood"]],
  ["The chance of meeting intelligent aliens is extremely ___.", "remote", ["remote", "removed", "remorse"]],
  ["Iker's uncle says ___ built the pyramids.", "aliens", ["aliens", "allies", "alleys"]],
  ["Aliens building the pyramids? That's completely ___.", "far-fetched", ["far-fetched", "far-reaching", "far-flung"]],
  ["Life on one of Jupiter's moons is actually ___.", "plausible", ["plausible", "applause", "pleasurable"]],
  ["Tomás wouldn't ___ it out.", "rule", ["rule", "roll", "rush"]],
  ["In all ___, it's one of the best places to look.", "likelihood", ["likelihood", "likely", "likewise"]],
  ["Let's make a ___. Will we find life before 2050?", "bet", ["bet", "bat", "beat"]],
 ],
 ex2=[
  ["There's every ___ we'll find signs of life.", "chance", ["chance", "change", "choice"]],
  ["But proof? The chances are ___.", "slim", ["slim", "slum", "slime"]],
  ["It's a safe ___ that we'll both have forgotten.", "bet", ["bet", "bed", "best"]],
  ["The odds are ___ finding intelligent life soon.", "against", ["against", "again", "among"]],
  ["Winning the lottery is a chance in a ___.", "million", ["million", "millions", "millennium"]],
  ["It's ___ that Mars once had simple life.", "conceivable", ["conceivable", "conceited", "concealed"]],
  ["Scientists have found microscopic ___ in Antarctic ice.", "bacteria", ["bacteria", "bacterias", "batteries"]],
  ["The ___ of rain tomorrow is about seventy per cent.", "probability", ["probability", "probably", "probable"]],
 ],
 falar=[
  ["Do you honestly think there's life on other planets?", "Você acha mesmo que existe vida em outros planetas?", "¿De verdad crees que hay vida en otros planetas?"],
  ["The odds are that bacteria exist somewhere.", "O mais provável é que existam bactérias em algum lugar.", "Lo más probable es que existan bacterias en algún sitio."],
  ["It's not inconceivable, but the likelihood of meeting them is extremely remote.", "Não é inconcebível, mas a probabilidade de encontrá-los é extremamente remota.", "No es inconcebible, pero la probabilidad de conocerlos es remotísima."],
  ["That's completely far-fetched.", "Isso é totalmente absurdo.", "Eso es totalmente descabellado."],
  ["That's actually plausible. I wouldn't rule it out.", "Isso é plausível, na verdade. Eu não descartaria.", "Eso sí es plausible. No lo descartaría."],
  ["In all likelihood, it's one of the best places to look.", "Com toda a probabilidade, é um dos melhores lugares para procurar.", "Con toda probabilidad, es uno de los mejores sitios para buscar."],
  ["Let's make a bet. Will we find life before 2050?", "Vamos fazer uma aposta. A gente vai encontrar vida antes de 2050?", "Hagamos una apuesta. ¿Encontraremos vida antes de 2050?"],
  ["There's every chance we'll find signs of it.", "Há toda a chance de encontrarmos sinais dela.", "Es muy posible que encontremos indicios."],
  ["But proof? The chances are slim.", "Mas prova? As chances são pequenas.", "¿Pero pruebas? Las posibilidades son escasas."],
  ["It's a safe bet that we'll both have forgotten by then!", "É quase certo que a gente já vai ter esquecido até lá!", "¡Lo más seguro es que para entonces nos hayamos olvidado!"],
 ],
 trans=[
  ["neg", "Tomás believes aliens built the pyramids.", ["Tomás doesn't believe aliens built the pyramids.", "Tomás does not believe aliens built the pyramids."]],
  ["perg", "Life on Jupiter's moons is plausible.", ["Is life on Jupiter's moons plausible?"]],
  ["sujeito", "The scientist wouldn't rule it out.", ["The scientists wouldn't rule it out."], "The scientists"],
  ["corrigir", "The odds is that bacteria exist somewhere.", ["The odds are that bacteria exist somewhere."]],
  ["corrigir", "In all likely, it's the best place to look.", ["In all likelihood, it's the best place to look."]],
  ["corrigir", "Tomás wouldn't rule out it.", ["Tomás wouldn't rule it out."]],
  ["corrigir", "The chances to find aliens are slim.", ["The chances of finding aliens are slim."]],
  ["completar", "(…as luas de Júpiter) …Jupiter's ___", ["moons"]],
  ["completar", "(…a aposta do Iker e do Tomás) …Iker and Tomás's ___", ["bet"]],
  ["completar", "(…os oceanos debaixo do gelo) …the oceans under the ___", ["ice"]],
 ],
))

L.append(dict(
 id=1504, tit="Setting out into the unknown: phrasal verbs of exploration", pt="Phrasal verbs de exploração e descoberta no C1: set off / set out (partir), set out to (ter como objetivo), venture out / into, press on, turn back, come across / stumble upon (encontrar por acaso), look into (investigar), map out, touch down, blast off e die out — com a diferença entre set off e set out to", es="Phrasal verbs de exploración y descubrimiento en el C1: set off / set out (partir), set out to (proponerse), venture out / into, press on, turn back, come across / stumble upon (encontrar por casualidad), look into (investigar), map out, touch down, blast off y die out, con la diferencia entre set off y set out to", en="Phrasal verbs of exploration and discovery at C1: set off / set out (leave), set out to (aim to), venture out / into, press on, turn back, come across / stumble upon (find by chance), look into (investigate), map out, touch down, blast off and die out — and the difference between set off and set out to",
 cenas=[dict(pt="A caverna de Urbasa", es="La cueva de Urbasa", en="The Urbasa cave"), dict(pt="A descoberta", es="El descubrimiento", en="The discovery")],
 dlg=[
  ["Leire", "We set off from the car park at seven. The plan was to explore the cave near the Urederra river.", "Saímos do estacionamento às sete. O plano era explorar a caverna perto do rio Urederra.", "Salimos del aparcamiento a las siete. El plan era explorar la cueva cerca del río Urederra."],
  ["Tomás", "You set out to find the underground lake, didn't you?", "Vocês tinham como objetivo encontrar o lago subterrâneo, não era?", "Os propusisteis encontrar el lago subterráneo, ¿no?"],
  ["Leire", "Yes. After an hour, the passage got so narrow that Xabier wanted to turn back.", "Sim. Depois de uma hora, a passagem ficou tão estreita que o Xabier quis voltar.", "Sí. Al cabo de una hora, el pasadizo se estrechó tanto que Xabier quiso dar la vuelta."],
  ["Tomás", "But you pressed on?", "Mas vocês seguiram em frente?", "¿Pero seguisteis adelante?"],
  ["Leire", "We pressed on, very slowly. And then we came across something amazing: paintings on the wall.", "Seguimos, bem devagar. E aí encontramos algo incrível: pinturas na parede.", "Seguimos, muy despacio. Y entonces nos encontramos con algo increíble: pinturas en la pared."],
  ["Tomás", "Cave paintings? You stumbled upon a prehistoric site?", "Pinturas rupestres? Vocês toparam com um sítio pré-histórico?", "¿Pinturas rupestres? ¿Os topasteis con un yacimiento prehistórico?"],
  ["Leire", "Maybe. We didn't touch anything. We took photos and ventured out again very carefully.", "Talvez. Não tocamos em nada. Tiramos fotos e saímos de novo com muito cuidado.", "Puede ser. No tocamos nada. Hicimos fotos y volvimos a salir con mucho cuidado."],
  ["Tomás", "You must report it. The experts will want to look into it.", "Vocês precisam comunicar. Os especialistas vão querer investigar.", "Tenéis que comunicarlo. Los expertos querrán investigarlo."],
 ],
 cena2=[
  ["Leire", "We did. An archaeologist from Pamplona called this morning. They're going to map out the whole cave.", "Comunicamos. Uma arqueóloga de Pamplona ligou hoje de manhã. Eles vão mapear a caverna inteira.", "Lo hicimos. Una arqueóloga de Pamplona ha llamado esta mañana. Van a cartografiar toda la cueva."],
  ["Tomás", "How old could the paintings be?", "Quantos anos as pinturas podem ter?", "¿Cuántos años pueden tener las pinturas?"],
  ["Leire", "She thinks they might show animals that died out thousands of years ago.", "Ela acha que podem mostrar animais que se extinguiram há milhares de anos.", "Cree que podrían representar animales que se extinguieron hace miles de años."],
  ["Tomás", "Incredible. Astronauts explore space, and you explore the past.", "Incrível. Os astronautas exploram o espaço, e você explora o passado.", "Increíble. Los astronautas exploran el espacio y tú exploras el pasado."],
 ],
 voc=[
  ["set off", "partir, sair", "salir, ponerse en camino", "start a journey"],
  ["cave", "caverna", "cueva", "a large hole in a hill or under the ground"],
  ["set out to", "ter como objetivo, propor-se", "proponerse", "start something with a particular aim"],
  ["underground lake", "lago subterrâneo", "lago subterráneo", "a lake under the ground"],
  ["passage", "passagem", "pasadizo", "a narrow way through"],
  ["narrow", "estreito", "estrecho", "not wide"],
  ["turn back", "voltar, dar meia-volta", "dar la vuelta", "return the way you came"],
  ["press on", "seguir em frente", "seguir adelante", "continue despite difficulties"],
  ["come across", "encontrar por acaso", "encontrarse con, dar con", "find by chance"],
  ["cave painting", "pintura rupestre", "pintura rupestre", "an ancient picture on a cave wall"],
  ["stumble upon", "topar com", "toparse con", "discover by accident"],
  ["venture out", "aventurar-se a sair", "aventurarse a salir", "go out carefully into danger"],
  ["look into", "investigar", "investigar", "examine"],
  ["archaeologist", "arqueólogo", "arqueólogo", "a person who studies ancient remains"],
  ["map out", "mapear, planejar em detalhe", "cartografiar, trazar", "plan or draw in detail"],
  ["die out", "extinguir-se", "extinguirse", "disappear completely"],
 ],
 gram=dict(
  pt="<b>Partir e seguir</b><br>• <i>set off / set out</i> = partir: <i>We set off at seven.</i><br>• <i>press on</i> = continuar apesar das dificuldades · <i>turn back</i> = voltar" + HR +
     "<b>set out to + infinitivo</b><br>• = ter como objetivo: <i>We set out to find the underground lake.</i><br>• Não confunda: <i>set off to the cave</i> (partir para) × <i>set out to find</i> (propor-se)" + HR +
     "<b>Encontrar e investigar</b><br>• <i>come across / stumble upon</i> = encontrar por acaso (inseparáveis): <i>We came across some paintings.</i><br>• <i>look into</i> = investigar · <i>map out</i> = mapear, planejar" + HR +
     "<b>Outros</b><br>• <i>venture out / into · touch down · blast off · die out</i> (extinguir-se)",
  es="<b>Salir y seguir</b><br>• <i>set off / set out</i> = salir: <i>We set off at seven.</i><br>• <i>press on</i> = seguir pese a las dificultades · <i>turn back</i> = dar la vuelta" + HR +
     "<b>set out to + infinitivo</b><br>• = proponerse: <i>We set out to find the underground lake.</i><br>• No confundas: <i>set off to the cave</i> (salir hacia) × <i>set out to find</i> (proponerse)" + HR +
     "<b>Encontrar e investigar</b><br>• <i>come across / stumble upon</i> = encontrar por casualidad (inseparables): <i>We came across some paintings.</i><br>• <i>look into</i> = investigar · <i>map out</i> = cartografiar, planificar" + HR +
     "<b>Otros</b><br>• <i>venture out / into · touch down · blast off · die out</i> (extinguirse)",
  en="<i>set off / set out</i> (leave) · <i>press on · turn back</i>" + HR +
     "<i>set out to + infinitive</i> = aim to" + HR +
     "<i>come across · stumble upon · look into · map out</i>" + HR +
     "<i>venture out · touch down · blast off · die out</i>",
 ),
 leitura=dict(
  tit="Explorers of the deep: the world under our feet",
  texto="We often speak of space as the final frontier, but large parts of our own planet remain unexplored. The deep ocean, for example, is less well mapped than the surface of Mars, and every year divers and scientists stumble upon species that have never been described before.\nCaves are another frontier. Northern Spain contains some of the most important cave systems in Europe, and many of them were discovered by accident. In several famous cases, children or shepherds came across an entrance while looking for a lost animal or simply playing, and pressed on into the darkness to find walls covered in prehistoric paintings. Some of these images show animals, such as bison and mammoths, that died out in the region thousands of years ago.\nModern cave exploration is very different from these early adventures. Teams set out with detailed plans, specialised equipment and strict safety rules. They map out each passage carefully, often using laser scanners to create three-dimensional models. Where passages are flooded, cave divers venture into narrow underwater tunnels, one of the most dangerous activities in exploration. Knowing when to turn back is considered the most important skill of all.\nWhen a new site is found, archaeologists and geologists look into its history, and access is often restricted to protect fragile paintings from the damage caused by human breath, light and bacteria. Some of the most famous caves are now closed to the public, and visitors see exact replicas instead.\nThese discoveries remind us that exploration is not only about going further away. Sometimes the most remarkable finds are hidden almost beneath our feet.",
  perguntas=[
   ["What is less well mapped than the surface of Mars?", "the deep ocean", ["the deep ocean", "the Moon", "the Sahara"]],
   ["How were many Spanish caves discovered?", "by accident", ["by accident", "by satellites", "by archaeologists only"]],
   ["What do modern teams use to create 3D models?", "laser scanners", ["laser scanners", "drawings", "cameras on balloons"]],
   ["What is considered the most important skill?", "knowing when to turn back", ["knowing when to turn back", "swimming fast", "painting walls"]],
   ["Why is access to some caves restricted?", "to protect fragile paintings", ["to protect fragile paintings", "because they are private", "because of wild animals"]],
  ],
  glossario=[["frontier", "fronteira", "frontera", "the limit of what is known"], ["species", "espécie", "especie", "a group of similar animals or plants"], ["mammoth", "mamute", "mamut", "a large extinct elephant-like animal"], ["flooded", "inundado", "inundado", "covered with water"], ["replica", "réplica", "réplica", "an exact copy"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um parágrafo (cerca de 130 palavras) narrando uma pequena expedição ou passeio (real ou imaginário) em que você descobriu algo inesperado. Use pelo menos oito phrasal verbs de exploração e descoberta.",
   es="Escribe un párrafo (unas 130 palabras) narrando una pequeña expedición o excursión (real o imaginaria) en la que descubriste algo inesperado. Usa al menos ocho phrasal verbs de exploración y descubrimiento.",
   en="Write a paragraph (about 130 words) describing a small expedition or trip (real or imaginary) in which you discovered something unexpected. Use at least eight phrasal verbs of exploration and discovery."),
  min=120, usar=["set off", "set out to", "turn back", "pressed on", "came across", "ventured", "looked into", "died out"],
  modelo="Two summers ago, my cousins and I set off early one morning to walk along an old railway line near my grandparents' village in Paraná. We had set out to reach a waterfall that our grandfather had described, but nobody knew exactly where it was.\nAfter three hours of walking in the heat, my youngest cousin wanted to turn back. The rest of us pressed on, and just before lunchtime we came across an abandoned railway station, almost hidden by trees.\nWe ventured inside very carefully. On one wall there was an old timetable from 1958, and in a drawer we found tickets and letters.\nWhen we got home, my grandfather looked into the station's history. It turned out that the line had closed when the coffee trade in the region died out.\nWe never found the waterfall, but nobody minded.",
  dicas=dict(pt="…my cousins and I set off early one morning to… · We had set out to reach… · …my youngest cousin wanted to turn back · The rest of us pressed on, and… we came across… · We ventured inside very carefully · …my grandfather looked into… · …when the coffee trade in the region died out", es="…my cousins and I set off early one morning to… · We had set out to reach… · …my youngest cousin wanted to turn back · The rest of us pressed on, and… we came across… · We ventured inside very carefully · …my grandfather looked into… · …when the coffee trade in the region died out", en="…my cousins and I set off early one morning to… · We had set out to reach… · …my youngest cousin wanted to turn back · The rest of us pressed on, and… we came across… · We ventured inside very carefully · …my grandfather looked into… · …when the coffee trade in the region died out"),
 ),
 ex=[
  ["Leire's group set ___ from the car park at seven.", "off", ["off", "up", "in"]],
  ["The plan was to explore the ___ near the Urederra river.", "cave", ["cave", "cove", "carve"]],
  ["They set out ___ find the underground lake.", "to", ["to", "for", "on"]],
  ["They wanted to find the ___ lake.", "underground", ["underground", "underwater's", "undergone"]],
  ["The ___ got so narrow after an hour.", "passage", ["passage", "passenger", "message"]],
  ["The passage got so ___ that Xabier wanted to stop.", "narrow", ["narrow", "marrow", "arrow"]],
  ["Xabier wanted to turn ___.", "back", ["back", "round's", "off"]],
  ["Leire and Xabier pressed ___, very slowly.", "on", ["on", "in", "up"]],
  ["Then they came ___ something amazing.", "across", ["across", "along", "around"]],
  ["Did they stumble ___ a prehistoric site?", "upon", ["upon", "over", "into's"]],
  ["They ventured ___ again very carefully.", "out", ["out", "off", "up"]],
  ["The experts will want to look ___ it.", "into", ["into", "onto", "after"]],
 ],
 ex2=[
  ["An ___ from Pamplona called this morning.", "archaeologist", ["archaeologist", "astrologist", "anthropology"]],
  ["They're going to map ___ the whole cave.", "out", ["out", "up", "off"]],
  ["The paintings might show animals that died ___ long ago.", "out", ["out", "off", "away"]],
  ["The rocket blasted ___ at dawn.", "off", ["off", "out", "up"]],
  ["The spacecraft touched ___ on Mars.", "down", ["down", "up", "off"]],
  ["Leire set ___ to prove that the lake existed.", "out", ["out", "off", "up"]],
  ["Despite the rain, the explorers pressed ___ to the summit.", "on", ["on", "in", "at"]],
  ["Xabier came ___ an old coin in the mud.", "across", ["across", "over", "through"]],
 ],
 falar=[
  ["We set off from the car park at seven.", "Saímos do estacionamento às sete.", "Salimos del aparcamiento a las siete."],
  ["You set out to find the underground lake, didn't you?", "Vocês tinham como objetivo encontrar o lago subterrâneo, não era?", "Os propusisteis encontrar el lago subterráneo, ¿no?"],
  ["The passage got so narrow that Xabier wanted to turn back.", "A passagem ficou tão estreita que o Xabier quis voltar.", "El pasadizo se estrechó tanto que Xabier quiso dar la vuelta."],
  ["We pressed on, very slowly.", "Seguimos em frente, bem devagar.", "Seguimos adelante, muy despacio."],
  ["Then we came across paintings on the wall.", "Aí encontramos pinturas na parede.", "Entonces nos encontramos con pinturas en la pared."],
  ["Did you stumble upon a prehistoric site?", "Vocês toparam com um sítio pré-histórico?", "¿Os topasteis con un yacimiento prehistórico?"],
  ["We took photos and ventured out again very carefully.", "Tiramos fotos e saímos de novo com muito cuidado.", "Hicimos fotos y volvimos a salir con mucho cuidado."],
  ["The experts will want to look into it.", "Os especialistas vão querer investigar.", "Los expertos querrán investigarlo."],
  ["They're going to map out the whole cave.", "Eles vão mapear a caverna inteira.", "Van a cartografiar toda la cueva."],
  ["The paintings might show animals that died out thousands of years ago.", "As pinturas podem mostrar animais que se extinguiram há milhares de anos.", "Las pinturas podrían representar animales que se extinguieron hace miles de años."],
 ],
 trans=[
  ["neg", "Leire touched the cave paintings.", ["Leire didn't touch the cave paintings.", "Leire did not touch the cave paintings."]],
  ["perg", "Xabier wanted to turn back.", ["Did Xabier want to turn back?"]],
  ["sujeito", "The archaeologist is going to map out the cave.", ["The archaeologists are going to map out the cave."], "The archaeologists"],
  ["corrigir", "We came some paintings across in the cave.", ["We came across some paintings in the cave."]],
  ["corrigir", "They set out finding the underground lake.", ["They set out to find the underground lake."]],
  ["corrigir", "The mammoths died off out thousands of years ago.", ["The mammoths died out thousands of years ago."]],
  ["corrigir", "Leire pressed in despite the narrow passage.", ["Leire pressed on despite the narrow passage."]],
  ["completar", "(…as pinturas rupestres) …the cave ___", ["paintings"]],
  ["completar", "(…o lago subterrâneo de Urbasa) …the underground ___ in Urbasa", ["lake"]],
  ["completar", "(…a arqueóloga de Pamplona) …the ___ from Pamplona", ["archaeologist"]],
 ],
))

L.append(dict(
 id=1505, tit="Granted, but…: conceding and countering in a debate on space spending", pt="Debater no C1: conceder um ponto e rebater (granted, admittedly, I take your point, that's a fair point, but…; that said, even so, be that as it may, all the same), contrastar (whereas, while, on the contrary) e desmontar o argumento do outro (that doesn't necessarily mean that…, the problem with that argument is…) — no debate sobre o custo da exploração espacial", es="Debatir en el C1: conceder un punto y rebatir (granted, admittedly, I take your point, that's a fair point, but…; that said, even so, be that as it may, all the same), contrastar (whereas, while, on the contrary) y desmontar el argumento del otro (that doesn't necessarily mean that…, the problem with that argument is…), en el debate sobre el coste de la exploración espacial", en="Debating at C1: conceding a point and countering (granted, admittedly, I take your point, that's a fair point, but…; that said, even so, be that as it may, all the same), contrasting (whereas, while, on the contrary) and challenging an argument (that doesn't necessarily mean that…, the problem with that argument is…) — in a debate on the cost of space exploration",
 cenas=[dict(pt="O debate da universidade", es="El debate de la universidad", en="The university debate"), dict(pt="O veredito", es="El veredicto", en="The verdict")],
 dlg=[
  ["Iratxe", "Space exploration is a waste of money. We should spend it on hospitals and schools here on Earth.", "A exploração espacial é um desperdício de dinheiro. Deveríamos gastá-lo em hospitais e escolas aqui na Terra.", "La exploración espacial es un despilfarro. Deberíamos gastar ese dinero en hospitales y colegios aquí en la Tierra."],
  ["Tomás", "Granted, the budgets are enormous. But space agencies spend far less than most people think — a tiny fraction of public spending.", "É verdade, os orçamentos são enormes. Mas as agências espaciais gastam bem menos do que a maioria pensa — uma fração mínima do gasto público.", "Es cierto que los presupuestos son enormes. Pero las agencias espaciales gastan mucho menos de lo que se cree: una fracción mínima del gasto público."],
  ["Iratxe", "Even so, every euro spent on rockets is a euro not spent on nurses.", "Mesmo assim, cada euro gasto em foguetes é um euro que não vai para enfermeiros.", "Aun así, cada euro gastado en cohetes es un euro que no va a enfermeras."],
  ["Tomás", "I take your point. That said, satellites help farmers predict droughts and help doctors reach remote areas.", "Entendo o seu ponto. Dito isso, os satélites ajudam os agricultores a prever secas e os médicos a chegar a regiões remotas.", "Entiendo lo que dices. Dicho esto, los satélites ayudan a los agricultores a prever sequías y a los médicos a llegar a zonas remotas."],
  ["Iratxe", "Admittedly, satellites are useful. But do we really need to send people to Mars?", "É verdade que os satélites são úteis. Mas precisamos mesmo mandar pessoas a Marte?", "Hay que reconocer que los satélites son útiles. ¿Pero de verdad hace falta mandar gente a Marte?"],
  ["Tomás", "That's a fair point. Whereas robots are cheaper, humans can make decisions on the spot.", "Bem colocado. Enquanto os robôs são mais baratos, os humanos podem tomar decisões na hora.", "Es un argumento razonable. Mientras que los robots son más baratos, los humanos pueden tomar decisiones sobre la marcha."],
  ["Iratxe", "Be that as it may, the risks are enormous.", "Seja como for, os riscos são enormes.", "Sea como sea, los riesgos son enormes."],
  ["Tomás", "True, but that doesn't necessarily mean we shouldn't go. Every great journey in history involved risk.", "É verdade, mas isso não quer dizer necessariamente que não devamos ir. Toda grande viagem da história envolveu risco.", "Cierto, pero eso no significa necesariamente que no debamos ir. Todos los grandes viajes de la historia han supuesto riesgos."],
 ],
 cena2=[
  ["Ms Okafor", "Excellent debate. Iratxe, you defended your position firmly. Tomás, you conceded points gracefully.", "Debate excelente. Iratxe, você defendeu a sua posição com firmeza. Tomás, você concedeu pontos com elegância.", "Excelente debate. Iratxe, has defendido tu postura con firmeza. Tomás, has concedido puntos con elegancia."],
  ["Iratxe", "All the same, I still think hospitals come first.", "Mesmo assim, continuo achando que os hospitais vêm primeiro.", "Aun así, sigo pensando que los hospitales van primero."],
  ["Tomás", "And I still think we can afford both.", "E eu continuo achando que dá para pagar os dois.", "Y yo sigo pensando que podemos permitirnos ambas cosas."],
  ["Ms Okafor", "On the contrary, that's exactly how a good debate should end: with respect and disagreement.", "Pelo contrário, é exatamente assim que um bom debate deve terminar: com respeito e discordância.", "Al contrario, así es exactamente como debe terminar un buen debate: con respeto y desacuerdo."],
 ],
 voc=[
  ["waste of money", "desperdício de dinheiro", "despilfarro", "a bad use of money"],
  ["granted", "é verdade que, concedo", "es cierto que, de acuerdo", "used to accept a point before disagreeing"],
  ["budget", "orçamento", "presupuesto", "the money available for something"],
  ["space agency", "agência espacial", "agencia espacial", "an organisation that runs space programmes"],
  ["fraction", "fração", "fracción", "a small part"],
  ["even so", "mesmo assim", "aun así", "despite that"],
  ["I take your point", "entendo o seu ponto", "entiendo lo que dices", "I accept what you say"],
  ["that said", "dito isso", "dicho esto", "used to introduce a contrasting idea"],
  ["drought", "seca", "sequía", "a long period without rain"],
  ["admittedly", "é verdade que, reconheço que", "hay que reconocer que", "used to accept a point"],
  ["a fair point", "um argumento válido", "un argumento razonable", "a reasonable argument"],
  ["whereas", "enquanto, ao passo que", "mientras que", "used to contrast two facts"],
  ["on the spot", "na hora, ali mesmo", "sobre la marcha, en el acto", "immediately, where something happens"],
  ["be that as it may", "seja como for", "sea como sea", "despite that"],
  ["gracefully", "com elegância", "con elegancia", "in a polite and pleasant way"],
  ["all the same", "mesmo assim", "aun así", "despite that"],
 ],
 gram=dict(
  pt="<b>Conceder um ponto</b><br>• <i>Granted, … · Admittedly, … · I take your point. · That's a fair point. · True, but…</i>" + HR +
     "<b>Rebater depois de conceder</b><br>• <i>That said, … · Even so, … · Be that as it may, … · All the same, … · Nevertheless, …</i>" + HR +
     "<b>Contrastar</b><br>• <i>Whereas robots are cheaper, humans can…</i> · <i>While I agree that…, …</i><br>• <i>On the contrary</i> = ao contrário (nega o que foi dito); não é o mesmo que <i>on the other hand</i>" + HR +
     "<b>Questionar o argumento</b><br>• <i>That doesn't necessarily mean that… · The problem with that argument is… · I'm not sure that follows.</i>",
  es="<b>Conceder un punto</b><br>• <i>Granted, … · Admittedly, … · I take your point. · That's a fair point. · True, but…</i>" + HR +
     "<b>Rebatir después de conceder</b><br>• <i>That said, … · Even so, … · Be that as it may, … · All the same, … · Nevertheless, …</i>" + HR +
     "<b>Contrastar</b><br>• <i>Whereas robots are cheaper, humans can…</i> · <i>While I agree that…, …</i><br>• <i>On the contrary</i> = al contrario (niega lo dicho); no es lo mismo que <i>on the other hand</i>" + HR +
     "<b>Cuestionar el argumento</b><br>• <i>That doesn't necessarily mean that… · The problem with that argument is… · I'm not sure that follows.</i>",
  en="Conceding: <i>Granted · Admittedly · I take your point · That's a fair point · True, but</i>" + HR +
     "Countering: <i>That said · Even so · Be that as it may · All the same</i>" + HR +
     "<i>Whereas · While</i> · <i>On the contrary</i> ≠ <i>on the other hand</i>" + HR +
     "<i>That doesn't necessarily mean that… · The problem with that argument is…</i>",
 ),
 leitura=dict(
  tit="Should we spend billions on space?",
  texto="Every time a space agency announces an ambitious new mission, the same question returns: with so many problems on Earth, can we justify spending billions on exploring space?\nCritics make a powerful case. Public money is limited, and every budget involves choices. Funds used to build rockets could, in theory, pay for hospitals, schools or measures against climate change. Sending humans to Mars, in particular, is enormously expensive and dangerous, and robots can already perform many scientific tasks at a fraction of the cost.\nSupporters, however, point out that space budgets are far smaller than most people imagine. In many countries, they represent well under one per cent of public spending. Moreover, much of the money is not literally sent into space; it pays the salaries of engineers, scientists and technicians on Earth, and it supports high-technology industries.\nThey also emphasise practical benefits. Satellites are essential for weather forecasting, navigation, communications and monitoring the environment, including deforestation and the melting of ice sheets. Technologies developed for space have found their way into medicine, water purification and everyday products.\nThen there are less measurable benefits. Space missions inspire young people to study science and engineering, and images of the Earth from space have changed the way many people think about the fragility of our planet.\nGranted, these arguments do not settle the debate. Reasonable people will always disagree about priorities. That said, the choice may not be as simple as \"space or Earth\". As one scientist put it, \"We explore space not to escape our problems, but to understand them better.\"",
  perguntas=[
   ["What is the critics' main argument?", "The money could be spent on problems on Earth.", ["The money could be spent on problems on Earth.", "Space is boring.", "Rockets are too slow."]],
   ["How large are space budgets in many countries?", "well under one per cent of public spending", ["well under one per cent of public spending", "half of public spending", "more than defence"]],
   ["Where does much of the money actually go?", "salaries and industries on Earth", ["salaries and industries on Earth", "into space literally", "to other planets"]],
   ["Which practical benefit of satellites is mentioned?", "monitoring the environment", ["monitoring the environment", "growing food in space", "building hospitals"]],
   ["What does the scientist's quotation suggest?", "Space exploration helps us understand our problems.", ["Space exploration helps us understand our problems.", "We should leave Earth.", "Space has no benefits."]],
  ],
  glossario=[["justify", "justificar", "justificar", "give good reasons for"], ["in theory", "em teoria", "en teoría", "according to ideas, not reality"], ["navigation", "navegação", "navegación", "finding your way"], ["purification", "purificação", "purificación", "making something clean"], ["settle", "resolver", "zanjar, resolver", "end a disagreement"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um parágrafo (cerca de 130 palavras) respondendo a esta afirmação: \"Sending humans to Mars is a waste of money.\" Conceda pelo menos dois pontos do outro lado e rebata cada um, usando pelo menos oito expressões de concessão e contraste.",
   es="Escribe un párrafo (unas 130 palabras) respondiendo a esta afirmación: \"Sending humans to Mars is a waste of money.\" Concede al menos dos puntos del otro lado y rebate cada uno, usando al menos ocho expresiones de concesión y contraste.",
   en="Write a paragraph (about 130 words) responding to this statement: \"Sending humans to Mars is a waste of money.\" Concede at least two points to the other side and counter each one, using at least eight expressions of concession and contrast."),
  min=120, usar=["Granted", "That said", "Admittedly", "Even so", "I take the point that", "whereas", "Be that as it may", "doesn't necessarily mean"],
  modelo="Granted, a crewed mission to Mars would cost an enormous amount of money. That said, the investment would be spread over many years and many countries, and most of it would be spent on jobs and research here on Earth.\nAdmittedly, robots are cheaper and do not risk their lives. Even so, they are slow and limited, whereas a human geologist could examine dozens of rocks in a single afternoon and make decisions on the spot.\nI take the point that we have urgent problems at home, such as poverty and climate change. Be that as it may, history shows that exploration often produces unexpected benefits, from new materials to new medical techniques.\nIn short, the high cost of a Mars mission doesn't necessarily mean that it is a waste of money. It may be one of the best investments we can make.",
  dicas=dict(pt="Granted, … That said, … · Admittedly, … Even so, … whereas… · I take the point that… · Be that as it may, history shows that… · In short, … doesn't necessarily mean that…", es="Granted, … That said, … · Admittedly, … Even so, … whereas… · I take the point that… · Be that as it may, history shows that… · In short, … doesn't necessarily mean that…", en="Granted, … That said, … · Admittedly, … Even so, … whereas… · I take the point that… · Be that as it may, history shows that… · In short, … doesn't necessarily mean that…"),
 ),
 ex=[
  ["Iratxe says space exploration is a ___ of money.", "waste", ["waste", "waist", "taste"]],
  ["___, the budgets are enormous.", "Granted", ["Granted", "Granting", "Grant"]],
  ["Granted, the space ___ are enormous.", "budgets", ["budgets", "buckets", "budges"]],
  ["Space agencies spend a tiny ___ of public spending.", "fraction", ["fraction", "friction", "faction"]],
  ["Even ___, every euro spent on rockets is a euro not spent on nurses.", "so", ["so", "though", "if"]],
  ["I take your ___.", "point", ["point", "pint", "paint"]],
  ["That ___, satellites help farmers predict droughts.", "said", ["said", "says", "saying"]],
  ["Satellites help farmers predict ___.", "droughts", ["droughts", "draughts", "doubts"]],
  ["___, satellites are useful.", "Admittedly", ["Admittedly", "Admitted", "Admittance"]],
  ["Tomás admits that Iratxe's argument about Mars is a ___ point.", "fair", ["fair", "fare", "fairy"]],
  ["___ robots are cheaper, humans can make decisions on the spot.", "Whereas", ["Whereas", "Whereby", "Wherever"]],
  ["Humans can make decisions on the ___.", "spot", ["spot", "spit", "sport"]],
 ],
 ex2=[
  ["Be that as it ___, the risks are enormous.", "may", ["may", "might be", "can"]],
  ["That doesn't ___ mean we shouldn't go.", "necessarily", ["necessarily", "necessary", "necessity"]],
  ["Tomás conceded points ___.", "gracefully", ["gracefully", "graceful", "gratefully"]],
  ["All the ___, Iratxe still thinks hospitals come first.", "same", ["same", "time", "way"]],
  ["On the ___, that's exactly how a good debate should end.", "contrary", ["contrary", "contrast", "country"]],
  ["The problem with that ___ is that it ignores the benefits.", "argument", ["argument", "agreement", "augment"]],
  ["___ I agree that rockets are expensive, satellites are essential.", "While", ["While", "During", "Whereby"]],
  ["Tomás thinks we can ___ both hospitals and space.", "afford", ["afford", "effort", "afraid"]],
 ],
 falar=[
  ["Space exploration is a waste of money.", "A exploração espacial é um desperdício de dinheiro.", "La exploración espacial es un despilfarro."],
  ["Granted, the budgets are enormous.", "É verdade, os orçamentos são enormes.", "Es cierto que los presupuestos son enormes."],
  ["Even so, every euro spent on rockets is a euro not spent on nurses.", "Mesmo assim, cada euro gasto em foguetes é um euro que não vai para enfermeiros.", "Aun así, cada euro gastado en cohetes es un euro que no va a enfermeras."],
  ["I take your point. That said, satellites help farmers predict droughts.", "Entendo o seu ponto. Dito isso, os satélites ajudam os agricultores a prever secas.", "Entiendo lo que dices. Dicho esto, los satélites ayudan a los agricultores a prever sequías."],
  ["Admittedly, satellites are useful.", "É verdade que os satélites são úteis.", "Hay que reconocer que los satélites son útiles."],
  ["Whereas robots are cheaper, humans can make decisions on the spot.", "Enquanto os robôs são mais baratos, os humanos podem tomar decisões na hora.", "Mientras que los robots son más baratos, los humanos pueden decidir sobre la marcha."],
  ["Be that as it may, the risks are enormous.", "Seja como for, os riscos são enormes.", "Sea como sea, los riesgos son enormes."],
  ["That doesn't necessarily mean we shouldn't go.", "Isso não quer dizer necessariamente que não devamos ir.", "Eso no significa necesariamente que no debamos ir."],
  ["All the same, I still think hospitals come first.", "Mesmo assim, continuo achando que os hospitais vêm primeiro.", "Aun así, sigo pensando que los hospitales van primero."],
  ["A good debate should end with respect and disagreement.", "Um bom debate deve terminar com respeito e discordância.", "Un buen debate debe terminar con respeto y desacuerdo."],
 ],
 trans=[
  ["neg", "Iratxe agrees with Tomás about Mars.", ["Iratxe doesn't agree with Tomás about Mars.", "Iratxe does not agree with Tomás about Mars."]],
  ["perg", "Satellites help farmers predict droughts.", ["Do satellites help farmers predict droughts?"]],
  ["sujeito", "The space agency spends a tiny fraction of public money.", ["Space agencies spend a tiny fraction of public money."], "Space agencies"],
  ["corrigir", "Granting, the budgets are enormous.", ["Granted, the budgets are enormous."]],
  ["corrigir", "Be that as it might, the risks are enormous.", ["Be that as it may, the risks are enormous."]],
  ["corrigir", "That say, satellites are very useful.", ["That said, satellites are very useful."]],
  ["corrigir", "I take your points, but space is still worth it.", ["I take your point, but space is still worth it."]],
  ["completar", "(…o orçamento da agência espacial) …the space agency's ___", ["budget"]],
  ["completar", "(…o debate da universidade sobre o espaço) …the university ___ on space", ["debate"]],
  ["completar", "(…as secas previstas pelos satélites) …the ___ predicted by satellites", ["droughts"]],
 ],
))

ES = {
 "…o planetário de Pamplona": "…el planetario de Pamplona",
 "…o telescópio do avô": "…el telescopio del abuelo",
 "…o lançamento do foguete": "…el lanzamiento del cohete",
 "…a estação espacial internacional": "…la Estación Espacial Internacional",
 "…a tripulação da nave": "…la tripulación de la nave",
 "…os sacos de dormir dos astronautas": "…los sacos de dormir de los astronautas",
 "…as luas de Júpiter": "…las lunas de Júpiter",
 "…a aposta do Iker e do Tomás": "…la apuesta de Iker y Tomás",
 "…os oceanos debaixo do gelo": "…los océanos bajo el hielo",
 "…as pinturas rupestres": "…las pinturas rupestres",
 "…o lago subterrâneo de Urbasa": "…el lago subterráneo de Urbasa",
 "…a arqueóloga de Pamplona": "…la arqueóloga de Pamplona",
 "…o orçamento da agência espacial": "…el presupuesto de la agencia espacial",
 "…o debate da universidade sobre o espaço": "…el debate de la universidad sobre el espacio",
 "…as secas previstas pelos satélites": "…las sequías previstas por los satélites",
}

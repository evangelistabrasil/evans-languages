# Evans Languages — inglês v2 · C1 · Unidade 136 "Tecnologia e privacidade" · lições 1356–1360
L = []
HR = '<hr class="gram-sep">'

L.append(dict(
 id=1356, tit="So as not to be recognised: infinitives of purpose and result, and surveillance vocabulary", pt="Infinitivos de finalidade e resultado: in order to / so as to (+ not), only to + infinitivo (resultado inesperado: I rushed to the station, only to find…), too / enough + infinitivo, e vocabulário de vigilância (CCTV, facial recognition, biometric data, surveillance, anonymity, encryption, backdoor)", es="Infinitivos de finalidad y resultado: in order to / so as to (+ not), only to + infinitivo (resultado inesperado: I rushed to the station, only to find…), too / enough + infinitivo, y vocabulario de vigilancia (CCTV, facial recognition, biometric data, surveillance, anonymity, encryption, backdoor)", en="Infinitives of purpose and result: in order to / so as to (+ not), only to + infinitive (unexpected result: I rushed to the station, only to find…), too / enough + infinitive, and surveillance vocabulary (CCTV, facial recognition, biometric data, surveillance, anonymity, encryption, backdoor)",
 cenas=[dict(pt="As câmeras na estação", es="Las cámaras de la estación", en="The cameras at the station"), dict(pt="Mensagens criptografadas", es="Mensajes cifrados", en="Encrypted messages")],
 dlg=[
  ["Leire", "Have you seen the new cameras at Pamplona bus station? They use facial recognition.", "Você viu as novas câmeras na rodoviária de Pamplona? Elas usam reconhecimento facial.", "¿Has visto las cámaras nuevas de la estación de autobuses de Pamplona? Usan reconocimiento facial."],
  ["Tomás", "Really? I thought CCTV was only used to record images in case of incidents.", "Sério? Eu achava que o circuito fechado só era usado para gravar imagens em caso de incidentes.", "¿En serio? Pensaba que las cámaras de vigilancia solo se usaban para grabar imágenes por si había incidentes."],
  ["Leire", "These ones compare faces with a database in order to identify people automatically.", "Estas comparam rostos com um banco de dados para identificar pessoas automaticamente.", "Estas comparan las caras con una base de datos para identificar a la gente automáticamente."],
  ["Tomás", "That's biometric data. In Europe, its use is strictly limited so as to protect people's privacy.", "Isso são dados biométricos. Na Europa, o uso deles é estritamente limitado para proteger a privacidade das pessoas.", "Eso son datos biométricos. En Europa su uso está muy limitado para proteger la privacidad de las personas."],
  ["Leire", "Apparently it's just a pilot project. A friend went to complain, only to be told the system wasn't switched on yet.", "Parece que é só um projeto-piloto. Uma amiga foi reclamar, só para ouvir que o sistema ainda não estava ligado.", "Al parecer es solo un proyecto piloto. Una amiga fue a quejarse y resulta que le dijeron que el sistema aún no estaba encendido."],
  ["Tomás", "Some people wear masks or caps so as not to be recognised.", "Algumas pessoas usam máscaras ou bonés para não serem reconhecidas.", "Hay gente que lleva mascarilla o gorra para que no la reconozcan."],
  ["Leire", "The technology is too powerful to be used without clear rules.", "A tecnologia é poderosa demais para ser usada sem regras claras.", "La tecnología es demasiado potente como para usarla sin normas claras."],
  ["Tomás", "Agreed. And I'm not sure the public is informed enough to judge the risks.", "Concordo. E não tenho certeza se o público está informado o suficiente para avaliar os riscos.", "De acuerdo. Y no estoy seguro de que la gente esté lo bastante informada para valorar los riesgos."],
 ],
 cena2=[
  ["Leire", "Is it true that my messaging app uses encryption?", "É verdade que o meu app de mensagens usa criptografia?", "¿Es verdad que mi app de mensajería usa cifrado?"],
  ["Tomás", "Most of them use end-to-end encryption, so nobody except you and the recipient can read the messages.", "A maioria usa criptografia de ponta a ponta, então ninguém além de você e do destinatário pode ler as mensagens.", "La mayoría usa cifrado de extremo a extremo, así que nadie salvo tú y el destinatario puede leer los mensajes."],
  ["Leire", "But some governments want a backdoor in order to read criminals' messages.", "Mas alguns governos querem uma porta dos fundos para ler mensagens de criminosos.", "Pero algunos gobiernos quieren una puerta trasera para leer los mensajes de los delincuentes."],
  ["Tomás", "Experts warn that a backdoor for the police would soon be found by hackers too. Anonymity and security are hard to balance.", "Os especialistas alertam que uma porta dos fundos para a polícia logo seria encontrada por hackers também. Anonimato e segurança são difíceis de equilibrar.", "Los expertos advierten de que una puerta trasera para la policía pronto la encontrarían también los hackers. El anonimato y la seguridad son difíciles de equilibrar."],
 ],
 voc=[
  ["facial recognition", "reconhecimento facial", "reconocimiento facial", "technology that identifies faces"],
  ["CCTV", "circuito fechado de TV", "cámaras de vigilancia", "security cameras"],
  ["incident", "incidente", "incidente", "an event, often a problem"],
  ["database", "banco de dados", "base de datos", "an organised collection of data"],
  ["identify", "identificar", "identificar", "recognise who someone is"],
  ["biometric data", "dados biométricos", "datos biométricos", "data about physical features like faces or fingerprints"],
  ["pilot project", "projeto-piloto", "proyecto piloto", "a small trial before a bigger project"],
  ["so as not to", "para não", "para no", "in order not to"],
  ["recognise", "reconhecer", "reconocer", "know who someone is"],
  ["only to", "só para (resultado inesperado)", "para luego, y resulta que", "with the surprising result that"],
  ["encryption", "criptografia", "cifrado", "turning data into secret code"],
  ["end-to-end", "de ponta a ponta", "de extremo a extremo", "from sender to recipient only"],
  ["recipient", "destinatário", "destinatario", "the person who receives something"],
  ["backdoor", "porta dos fundos (acesso oculto)", "puerta trasera", "a secret way into a system"],
  ["anonymity", "anonimato", "anonimato", "being unknown"],
  ["surveillance", "vigilância", "vigilancia", "careful watching of people"],
 ],
 gram=dict(
  pt="<b>Finalidade</b><br>• <i>to / in order to / so as to</i> + infinitivo<br>• <i>They compare faces in order to identify people. · Its use is limited so as to protect privacy.</i><br>• Negativa: <i>so as not to / in order not to be recognised</i> (✘ <i>not to</i> sozinho é menos formal)" + HR +
     "<b>Resultado inesperado: only to</b><br>• <i>She went to complain, only to be told the system wasn't on.</i> (= e descobriu que…)<br>• <i>I rushed to the station, only to find the bus had gone.</i>" + HR +
     "<b>too / enough + infinitivo</b><br>• <i>too powerful to be used without rules · informed enough to judge the risks</i><br>• Com sujeito: <i>too complicated for most users to understand</i>" + HR +
     "<b>Vocabulário</b><br>• <i>CCTV · facial recognition · biometric data · surveillance · encryption · end-to-end · backdoor · anonymity</i>",
  es="<b>Finalidad</b><br>• <i>to / in order to / so as to</i> + infinitivo<br>• <i>They compare faces in order to identify people. · Its use is limited so as to protect privacy.</i><br>• Negativa: <i>so as not to / in order not to be recognised</i> (✘ <i>not to</i> solo es menos formal)" + HR +
     "<b>Resultado inesperado: only to</b><br>• <i>She went to complain, only to be told the system wasn't on.</i> (= y resulta que…)<br>• <i>I rushed to the station, only to find the bus had gone.</i>" + HR +
     "<b>too / enough + infinitivo</b><br>• <i>too powerful to be used without rules · informed enough to judge the risks</i><br>• Con sujeto: <i>too complicated for most users to understand</i>" + HR +
     "<b>Vocabulario</b><br>• <i>CCTV · facial recognition · biometric data · surveillance · encryption · end-to-end · backdoor · anonymity</i>",
  en="<i>in order to · so as to · so as not to · in order not to</i>" + HR +
     "<i>…, only to be told / only to find</i> (unexpected result)" + HR +
     "<i>too powerful to be used · informed enough to judge · too complicated for users to understand</i>" + HR +
     "<i>CCTV · facial recognition · biometric data · encryption · backdoor · anonymity</i>",
 ),
 leitura=dict(
  tit="Faces in the crowd",
  texto="Facial recognition technology has advanced remarkably over the past decade. Systems can now compare a face captured by a camera with millions of images in a database in a fraction of a second. Supporters argue that the technology can be used to find missing people, identify suspects and make airports and stadiums safer. Critics warn that it threatens to end anonymity in public spaces altogether.\nThe concerns are not only about privacy. Several studies have found that some facial recognition systems are less accurate at identifying women and people with darker skin, raising the risk of mistaken identification. There have been cases in which innocent people were wrongly identified, only to be released after hours or days of questioning.\nIn response, the European Union has adopted rules that strictly limit the use of real-time facial recognition by police in public spaces, allowing it only in specific circumstances and with authorisation. Biometric data, such as facial images and fingerprints, is considered particularly sensitive under European data protection law, so as to prevent it from being collected and used without proper safeguards.\nThe debate over encryption raises similar questions. Most messaging apps now use end-to-end encryption, which means that messages cannot be read by anyone except the sender and the recipient — not even the company itself. Some governments have argued that law enforcement agencies need a way to access encrypted messages in order to investigate serious crimes. Security experts, however, almost unanimously warn that any backdoor created for the authorities would weaken security for everyone, as it could eventually be discovered and exploited by criminals.\nAt the heart of both debates lies the same question: how much freedom are we willing to give up in exchange for security?",
  perguntas=[
   ["What can facial recognition systems now do?", "compare a face with millions of images almost instantly", ["compare a face with millions of images almost instantly", "read people's minds", "only recognise famous people"]],
   ["What problem have studies found with some systems?", "They are less accurate for women and people with darker skin.", ["They are less accurate for women and people with darker skin.", "They are too slow.", "They only work at night."]],
   ["What has the EU done?", "strictly limited real-time police facial recognition", ["strictly limited real-time police facial recognition", "banned all cameras", "required facial recognition everywhere"]],
   ["What does end-to-end encryption mean?", "Only the sender and recipient can read messages.", ["Only the sender and recipient can read messages.", "The company reads all messages.", "Messages are public."]],
   ["Why do experts oppose backdoors?", "They would weaken security for everyone.", ["They would weaken security for everyone.", "They are too expensive.", "They are impossible to create."]],
  ],
  glossario=[["suspect", "suspeito", "sospechoso", "a person thought to have done something wrong"], ["real-time", "em tempo real", "en tiempo real", "happening immediately"], ["safeguard", "salvaguarda", "salvaguarda", "a protection against harm"], ["law enforcement", "forças de segurança", "fuerzas de seguridad", "police and similar authorities"], ["unanimously", "por unanimidade", "por unanimidad", "with everyone agreeing"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um parágrafo (cerca de 120 palavras) dando a sua opinião sobre o uso de reconhecimento facial na sua cidade. Use pelo menos três estruturas de finalidade (in order to, so as to, so as not to), uma com only to e duas com too / enough + infinitivo.",
   es="Escribe un párrafo (unas 120 palabras) dando tu opinión sobre el uso del reconocimiento facial en tu ciudad. Usa al menos tres estructuras de finalidad (in order to, so as to, so as not to), una con only to y dos con too / enough + infinitivo.",
   en="Write a paragraph (about 120 words) giving your opinion on the use of facial recognition in your town. Use at least three purpose structures (in order to, so as to, so as not to), one with only to and two with too / enough + infinitive."),
  min=110, usar=["in order to", "so as to", "so as not to", "only to", "too", "enough to", "facial recognition", "biometric data"],
  modelo="Last year, our town council installed new cameras in the main square in order to reduce vandalism. Some residents later discovered that the system could also use facial recognition, which caused an intense debate.\nIn my view, this technology is too powerful to be used without strict rules. Biometric data should be stored only for a short time so as to protect people's privacy, and cameras should be clearly signposted so as not to create a feeling of constant surveillance.\nA neighbour of mine asked the council how the data was being used, only to receive a vague two-line reply. I don't think citizens are informed enough to make a real decision.\nSecurity matters, of course, but so does freedom.",
  dicas=dict(pt="Last year, … installed… in order to… · In my view, this technology is too powerful to be used without… · Biometric data should be… so as to… and cameras should be… so as not to… · A neighbour of mine asked…, only to receive… · I don't think citizens are informed enough to… · Security matters, of course, but…", es="Last year, … installed… in order to… · In my view, this technology is too powerful to be used without… · Biometric data should be… so as to… and cameras should be… so as not to… · A neighbour of mine asked…, only to receive… · I don't think citizens are informed enough to… · Security matters, of course, but…", en="Last year, … installed… in order to… · In my view, this technology is too powerful to be used without… · Biometric data should be… so as to… and cameras should be… so as not to… · A neighbour of mine asked…, only to receive… · I don't think citizens are informed enough to… · Security matters, of course, but…"),
 ),
 ex=[
  ["The new cameras use facial ___.", "recognition", ["recognition", "recognise", "recognised"]],
  ["I thought ___ was only used to record images.", "CCTV", ["CCTV", "CVTC", "TV of"]],
  ["They compare faces with a ___.", "database", ["database", "data based", "databank of"]],
  ["…in order ___ identify people automatically.", "to", ["to", "for", "that"]],
  ["That's ___ data.", "biometric", ["biometric", "biological", "biographic"]],
  ["Its use is limited so as ___ protect privacy.", "to", ["to", "for", "that"]],
  ["It's just a ___ project.", "pilot", ["pilot", "plot", "pillow"]],
  ["She went to complain, only ___ be told it wasn't on.", "to", ["to", "for", "that"]],
  ["They wear caps so as ___ to be recognised.", "not", ["not", "no", "don't"]],
  ["The technology is too powerful ___ be used without rules.", "to", ["to", "for", "that"]],
  ["I'm not sure the public is informed ___ to judge.", "enough", ["enough", "too", "so"]],
  ["Most apps use end-to-end ___.", "encryption", ["encryption", "encrypted", "inscription"]],
 ],
 ex2=[
  ["Nobody except you and the ___ can read the messages.", "recipient", ["recipient", "recipe", "receipt"]],
  ["Some governments want a ___ to read messages.", "backdoor", ["backdoor", "background", "backyard"]],
  ["___ and security are hard to balance.", "Anonymity", ["Anonymity", "Anonymous", "Anonymously"]],
  ["Mass ___ threatens freedom.", "surveillance", ["surveillance", "survival", "survey"]],
  ["Tomás rushed to the station, only ___ find the bus had gone.", "to", ["to", "for", "that"]],
  ["The app is too complicated for most users ___ understand.", "to", ["to", "for", "that"]],
  ["Leire turned off her location so as not ___ be tracked.", "to", ["to", "for", "that"]],
  ["The cameras can ___ people in seconds.", "identify", ["identify", "identity", "identical"]],
 ],
 falar=[
  ["The new cameras use facial recognition.", "As novas câmeras usam reconhecimento facial.", "Las cámaras nuevas usan reconocimiento facial."],
  ["They compare faces with a database in order to identify people.", "Elas comparam rostos com um banco de dados para identificar pessoas.", "Comparan las caras con una base de datos para identificar a la gente."],
  ["Its use is limited so as to protect people's privacy.", "O uso é limitado para proteger a privacidade das pessoas.", "Su uso está limitado para proteger la privacidad de las personas."],
  ["She went to complain, only to be told the system wasn't switched on.", "Ela foi reclamar, só para ouvir que o sistema não estava ligado.", "Fue a quejarse y resulta que le dijeron que el sistema no estaba encendido."],
  ["Some people wear caps so as not to be recognised.", "Algumas pessoas usam bonés para não serem reconhecidas.", "Hay gente que lleva gorra para que no la reconozcan."],
  ["The technology is too powerful to be used without clear rules.", "A tecnologia é poderosa demais para ser usada sem regras claras.", "La tecnología es demasiado potente para usarla sin normas claras."],
  ["The public isn't informed enough to judge the risks.", "O público não está informado o suficiente para avaliar os riscos.", "La gente no está lo bastante informada para valorar los riesgos."],
  ["Most apps use end-to-end encryption.", "A maioria dos apps usa criptografia de ponta a ponta.", "La mayoría de las apps usa cifrado de extremo a extremo."],
  ["Some governments want a backdoor.", "Alguns governos querem uma porta dos fundos.", "Algunos gobiernos quieren una puerta trasera."],
  ["Anonymity and security are hard to balance.", "Anonimato e segurança são difíceis de equilibrar.", "El anonimato y la seguridad son difíciles de equilibrar."],
 ],
 trans=[
  ["neg", "The facial recognition system is switched on.", ["The facial recognition system isn't switched on.", "The facial recognition system is not switched on."]],
  ["perg", "The messaging app uses encryption.", ["Does the messaging app use encryption?"]],
  ["sujeito", "Leire's friend complained to the station.", ["Leire's friend and her husband complained to the station."], "Leire's friend and her husband"],
  ["corrigir", "They wear caps so as to not be recognised.", ["They wear caps so as not to be recognised."]],
  ["corrigir", "It's too powerful for be used without rules.", ["It's too powerful to be used without rules."]],
  ["corrigir", "The public isn't enough informed to judge.", ["The public isn't informed enough to judge."]],
  ["corrigir", "She went to complain, only for being told it was off.", ["She went to complain, only to be told it was off."]],
  ["completar", "(…o reconhecimento facial) …facial ___", ["recognition"]],
  ["completar", "(…os dados biométricos) …biometric ___", ["data"]],
  ["completar", "(…o projeto-piloto) …the pilot ___", ["project"]],
 ],
))

L.append(dict(
 id=1357, tit="To cut a long story short, the fridge locked me out: fixed infinitive expressions", pt="Expressões fixas com infinitivo para comentar e organizar uma história: to be honest, to tell the truth, to put it mildly, to say the least, needless to say, so to speak, to cut a long story short, to make matters worse, to top it all, to begin with, strange to say, e vocabulário de casa inteligente (smart home, smart lock, thermostat, firmware update, glitch, reboot)", es="Expresiones fijas con infinitivo para comentar y organizar una historia: to be honest, to tell the truth, to put it mildly, to say the least, needless to say, so to speak, to cut a long story short, to make matters worse, to top it all, to begin with, strange to say, y vocabulario de casa inteligente (smart home, smart lock, thermostat, firmware update, glitch, reboot)", en="Fixed infinitive expressions to comment on and organise a story: to be honest, to tell the truth, to put it mildly, to say the least, needless to say, so to speak, to cut a long story short, to make matters worse, to top it all, to begin with, strange to say, and smart home vocabulary (smart home, smart lock, thermostat, firmware update, glitch, reboot)",
 cenas=[dict(pt="A casa inteligente do Iker", es="La casa inteligente de Iker", en="Iker's smart home"), dict(pt="Volta ao básico", es="Vuelta a lo básico", en="Back to basics")],
 dlg=[
  ["Iker", "You won't believe my weekend. To put it mildly, my smart home was not very smart.", "Você não vai acreditar no meu fim de semana. Para dizer o mínimo, a minha casa inteligente não foi muito inteligente.", "No te vas a creer mi fin de semana. Por decirlo suavemente, mi casa inteligente no fue muy inteligente."],
  ["Tomás", "What happened?", "O que aconteceu?", "¿Qué pasó?"],
  ["Iker", "To begin with, there was a firmware update on Saturday night. Strange to say, after it, the smart lock refused to recognise my phone.", "Para começar, teve uma atualização de firmware no sábado à noite. Por incrível que pareça, depois dela, a fechadura inteligente se recusou a reconhecer o meu celular.", "Para empezar, hubo una actualización de firmware el sábado por la noche. Aunque parezca raro, después de ella la cerradura inteligente se negó a reconocer mi móvil."],
  ["Tomás", "You were locked out?", "Você ficou trancado do lado de fora?", "¿Te quedaste fuera?"],
  ["Iker", "Exactly. And to make matters worse, it was raining and my battery was at five per cent.", "Exatamente. E para piorar, estava chovendo e a minha bateria estava em cinco por cento.", "Exacto. Y para colmo de males, llovía y tenía el móvil al cinco por ciento."],
  ["Tomás", "Needless to say, you didn't have a normal key.", "Nem preciso dizer que você não tinha uma chave normal.", "Ni que decir tiene que no tenías una llave normal."],
  ["Iker", "Of course not! To cut a long story short, I spent two hours at a neighbour's waiting for a technician to reboot the system.", "Claro que não! Resumindo, passei duas horas na casa de um vizinho esperando um técnico reiniciar o sistema.", "¡Claro que no! En resumidas cuentas, pasé dos horas en casa de un vecino esperando a que un técnico reiniciara el sistema."],
  ["Tomás", "And to top it all, I bet the thermostat had also gone crazy.", "E para completar, aposto que o termostato também tinha enlouquecido.", "Y para rematar, seguro que el termostato también se había vuelto loco."],
 ],
 cena2=[
  ["Iker", "How did you guess? The heating was at thirty degrees when I finally got in.", "Como você adivinhou? O aquecimento estava em trinta graus quando finalmente consegui entrar.", "¿Cómo lo has adivinado? La calefacción estaba a treinta grados cuando por fin entré."],
  ["Tomás", "To be honest, that's why I don't trust smart homes. One glitch and everything stops working.", "Para ser sincero, é por isso que eu não confio em casas inteligentes. Uma falha e tudo para de funcionar.", "La verdad, por eso no me fío de las casas inteligentes. Un fallo y deja de funcionar todo."],
  ["Iker", "To tell the truth, I'm thinking of going back to a normal lock — the old-fashioned way, so to speak.", "Para falar a verdade, estou pensando em voltar para uma fechadura normal — à moda antiga, por assim dizer.", "A decir verdad, estoy pensando en volver a una cerradura normal: a la antigua, por así decirlo."],
  ["Tomás", "That would be wise, to say the least!", "Isso seria sensato, para dizer o mínimo!", "¡Eso sería prudente, como mínimo!"],
 ],
 voc=[
  ["to put it mildly", "para dizer o mínimo", "por decirlo suavemente", "used to say something is much worse than described"],
  ["smart home", "casa inteligente", "casa inteligente", "a home with internet-connected devices"],
  ["firmware update", "atualização de firmware", "actualización de firmware", "new internal software for a device"],
  ["strange to say", "por incrível que pareça", "aunque parezca raro", "surprisingly"],
  ["smart lock", "fechadura inteligente", "cerradura inteligente", "a lock controlled by phone"],
  ["be locked out", "ficar trancado do lado de fora", "quedarse fuera", "be unable to enter"],
  ["to make matters worse", "para piorar", "para colmo de males", "adding another problem"],
  ["needless to say", "nem preciso dizer", "ni que decir tiene", "obviously"],
  ["to cut a long story short", "resumindo", "en resumidas cuentas", "to summarise"],
  ["technician", "técnico", "técnico", "a skilled worker who repairs machines"],
  ["reboot", "reiniciar", "reiniciar", "restart a computer system"],
  ["to top it all", "para completar", "para rematar", "as the final bad thing"],
  ["thermostat", "termostato", "termostato", "a device controlling temperature"],
  ["glitch", "falha, defeito", "fallo", "a small technical problem"],
  ["so to speak", "por assim dizer", "por así decirlo", "used when a phrase is not literal"],
  ["to say the least", "para dizer o mínimo", "como mínimo", "the situation is even more extreme"],
 ],
 gram=dict(
  pt="<b>Comentar com sinceridade</b><br>• <i>To be honest, … · To tell the truth, … · Strange to say, …</i>" + HR +
     "<b>Suavizar ou intensificar</b><br>• <i>To put it mildly, …</i> (era muito pior) · <i>…, to say the least.</i> (no final da frase)<br>• <i>Needless to say, …</i> (é óbvio) · <i>…, so to speak.</i> (sentido não literal)" + HR +
     "<b>Organizar uma história</b><br>• <i>To begin with, … · To make matters worse, … · To top it all, … · To cut a long story short, …</i>" + HR +
     "<b>Atenção</b><br>• São expressões fixas: não mudam de forma (✘ <i>to cutting a long story short</i>)<br>• Geralmente separadas por vírgula",
  es="<b>Comentar con sinceridad</b><br>• <i>To be honest, … · To tell the truth, … · Strange to say, …</i>" + HR +
     "<b>Suavizar o intensificar</b><br>• <i>To put it mildly, …</i> (era mucho peor) · <i>…, to say the least.</i> (al final de la frase)<br>• <i>Needless to say, …</i> (es obvio) · <i>…, so to speak.</i> (sentido no literal)" + HR +
     "<b>Organizar una historia</b><br>• <i>To begin with, … · To make matters worse, … · To top it all, … · To cut a long story short, …</i>" + HR +
     "<b>Atención</b><br>• Son expresiones fijas: no cambian de forma (✘ <i>to cutting a long story short</i>)<br>• Normalmente van separadas por coma",
  en="<i>To be honest · To tell the truth · Strange to say</i>" + HR +
     "<i>To put it mildly · to say the least · Needless to say · so to speak</i>" + HR +
     "<i>To begin with · To make matters worse · To top it all · To cut a long story short</i>" + HR +
     "Fixed expressions, usually with commas",
 ),
 leitura=dict(
  tit="When the smart home turns stupid",
  texto="The promise of the smart home is seductive: lights that switch on as you arrive, heating that adjusts itself to your schedule, doors that open with a tap on your phone. Millions of households now own at least one connected device, from voice-controlled speakers to video doorbells. Yet as the stories shared on technology forums reveal, the reality can be rather less convenient.\nTo begin with, smart devices depend on software, and software needs updating. Updates are essential to fix security problems, but they occasionally introduce new glitches. Users have reported smart locks that stopped recognising their owners after an update, thermostats that set the temperature to the maximum overnight and lights that began switching on and off by themselves at three in the morning.\nTo make matters worse, many devices depend on the manufacturer's servers. If the company decides to stop supporting a product — or goes out of business — devices that cost hundreds of euros can become useless overnight. Several well-known brands have shut down services for older models, leaving customers with what one critic called, to put it mildly, \"very expensive paperweights\".\nSecurity is another concern. Poorly protected cameras and baby monitors have been accessed by strangers, and connected devices with weak default passwords can be recruited into networks used for cyberattacks. Needless to say, experts recommend changing default passwords immediately and keeping all devices updated.\nNone of this means that smart homes are a bad idea. For many people, particularly those with limited mobility, connected devices offer genuine independence. But, to say the least, it would be wise to keep a physical key somewhere safe — just in case.",
  perguntas=[
   ["What is the promise of the smart home?", "convenience, such as automatic lights and heating", ["convenience, such as automatic lights and heating", "cheaper houses", "fewer devices"]],
   ["What problem can software updates cause?", "new glitches", ["new glitches", "cheaper electricity", "faster internet"]],
   ["What happens if a manufacturer stops supporting a product?", "Devices can become useless.", ["Devices can become useless.", "Devices become free.", "Devices work better."]],
   ["What security advice do experts give?", "change default passwords and keep devices updated", ["change default passwords and keep devices updated", "never use passwords", "turn off updates"]],
   ["Who can benefit especially from smart homes?", "people with limited mobility", ["people with limited mobility", "nobody", "only technicians"]],
  ],
  glossario=[["seductive", "sedutor", "seductor", "very attractive"], ["manufacturer", "fabricante", "fabricante", "a company that makes products"], ["go out of business", "falir", "cerrar, quebrar", "stop trading because of failure"], ["paperweight", "peso de papel", "pisapapeles", "a heavy object (here: something useless)"], ["default password", "senha padrão", "contraseña por defecto", "the password a device comes with"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva uma história curta (cerca de 130 palavras) sobre um dia em que a tecnologia deu errado (real ou imaginado). Use pelo menos sete expressões fixas com infinitivo da lição para organizar e comentar a história.",
   es="Escribe una historia breve (unas 130 palabras) sobre un día en que la tecnología falló (real o imaginado). Usa al menos siete expresiones fijas con infinitivo de la lección para organizar y comentar la historia.",
   en="Write a short story (about 130 words) about a day when technology went wrong (real or imagined). Use at least seven fixed infinitive expressions from the lesson to organise and comment on the story."),
  min=120, usar=["To begin with", "Strange to say", "To make matters worse", "Needless to say", "To top it all", "To cut a long story short", "to say the least", "To be honest"],
  modelo="Last Monday was, to put it mildly, a disastrous day for technology.\nTo begin with, my laptop decided to install a two-hour update just as I was about to submit an assignment. Strange to say, the university website was also down, so I couldn't upload anything from my phone.\nTo make matters worse, my wireless headphones stopped connecting, and I had an online exam at three o'clock. Needless to say, I panicked.\nTo top it all, the Wi-Fi in my flat went off during the exam.\nTo cut a long story short, I had to run to the library, where I finished with four minutes to spare. The experience was stressful, to say the least.\nTo be honest, it taught me to always have a backup plan.",
  dicas=dict(pt="Last… was, to put it mildly, … · To begin with, … · Strange to say, … · To make matters worse, … · Needless to say, … · To top it all, … · To cut a long story short, … · …, to say the least · To be honest, it taught me…", es="Last… was, to put it mildly, … · To begin with, … · Strange to say, … · To make matters worse, … · Needless to say, … · To top it all, … · To cut a long story short, … · …, to say the least · To be honest, it taught me…", en="Last… was, to put it mildly, … · To begin with, … · Strange to say, … · To make matters worse, … · Needless to say, … · To top it all, … · To cut a long story short, … · …, to say the least · To be honest, it taught me…"),
 ),
 ex=[
  ["To put it ___, my smart home was not very smart.", "mildly", ["mildly", "mild", "softly"]],
  ["To begin ___, there was a firmware update.", "with", ["with", "by", "for"]],
  ["Strange to ___, the lock refused to recognise my phone.", "say", ["say", "tell", "speak"]],
  ["The smart ___ refused to recognise my phone.", "lock", ["lock", "look", "luck"]],
  ["You were locked ___?", "out", ["out", "off", "away"]],
  ["To make matters ___, it was raining.", "worse", ["worse", "worst", "bad"]],
  ["___ to say, you didn't have a normal key.", "Needless", ["Needless", "Needful", "Needed"]],
  ["To cut a long story ___, I spent two hours at a neighbour's.", "short", ["short", "shorter", "brief"]],
  ["…waiting for a technician to ___ the system.", "reboot", ["reboot", "reload of", "rebook"]],
  ["And to top it ___, the thermostat had gone crazy.", "all", ["all", "off", "up"]],
  ["The ___ was set to thirty degrees.", "thermostat", ["thermostat", "thermometer", "thermos"]],
  ["One ___ and everything stops working.", "glitch", ["glitch", "glance", "ditch"]],
 ],
 ex2=[
  ["To tell the ___, I'm thinking of going back to a normal lock.", "truth", ["truth", "true", "trust"]],
  ["The old-fashioned way, so to ___.", "speak", ["speak", "say", "tell"]],
  ["That would be wise, to say the ___!", "least", ["least", "less", "last"]],
  ["To be ___, I prefer normal keys.", "honest", ["honest", "honestly", "honesty"]],
  ["There was a ___ update on Saturday night.", "firmware", ["firmware", "software of", "firework"]],
  ["Iker's ___ home has twenty connected devices.", "smart", ["smart", "clever of", "intelligent of"]],
  ["The concert was disappointing, to put it ___.", "mildly", ["mildly", "mild", "lightly"]],
  ["___ to say, the update fixed nothing.", "Needless", ["Needless", "Useless", "Pointless"]],
 ],
 falar=[
  ["To put it mildly, my smart home was not very smart.", "Para dizer o mínimo, a minha casa inteligente não foi muito inteligente.", "Por decirlo suavemente, mi casa inteligente no fue muy inteligente."],
  ["To begin with, there was a firmware update.", "Para começar, teve uma atualização de firmware.", "Para empezar, hubo una actualización de firmware."],
  ["Strange to say, the lock refused to recognise my phone.", "Por incrível que pareça, a fechadura se recusou a reconhecer o meu celular.", "Aunque parezca raro, la cerradura se negó a reconocer mi móvil."],
  ["To make matters worse, it was raining.", "Para piorar, estava chovendo.", "Para colmo de males, llovía."],
  ["Needless to say, I didn't have a normal key.", "Nem preciso dizer que eu não tinha uma chave normal.", "Ni que decir tiene que no tenía una llave normal."],
  ["To cut a long story short, I waited two hours for a technician.", "Resumindo, esperei duas horas por um técnico.", "En resumidas cuentas, esperé dos horas a un técnico."],
  ["And to top it all, the thermostat had gone crazy.", "E para completar, o termostato tinha enlouquecido.", "Y para rematar, el termostato se había vuelto loco."],
  ["To be honest, that's why I don't trust smart homes.", "Para ser sincero, é por isso que eu não confio em casas inteligentes.", "La verdad, por eso no me fío de las casas inteligentes."],
  ["The old-fashioned way, so to speak.", "À moda antiga, por assim dizer.", "A la antigua, por así decirlo."],
  ["That would be wise, to say the least!", "Isso seria sensato, para dizer o mínimo!", "¡Eso sería prudente, como mínimo!"],
 ],
 trans=[
  ["neg", "The smart lock recognised Iker's phone.", ["The smart lock didn't recognise Iker's phone.", "The smart lock did not recognise Iker's phone."]],
  ["perg", "Iker was locked out.", ["Was Iker locked out?"]],
  ["sujeito", "Iker waited for a technician.", ["Iker and his girlfriend waited for a technician."], "Iker and his girlfriend"],
  ["corrigir", "To making matters worse, it was raining.", ["To make matters worse, it was raining."]],
  ["corrigir", "To cut a long history short, I waited two hours.", ["To cut a long story short, I waited two hours."]],
  ["corrigir", "Needless to tell, I panicked.", ["Needless to say, I panicked."]],
  ["corrigir", "It was disappointing, to say the less.", ["It was disappointing, to say the least."]],
  ["completar", "(…a fechadura inteligente) …the smart ___", ["lock"]],
  ["completar", "(…a atualização de firmware) …the firmware ___", ["update"]],
  ["completar", "(…uma chave normal) …a normal ___", ["key"]],
 ],
))

L.append(dict(
 id=1358, tit="It's easy to use and well worth downloading: adjectives with infinitives and -ing", pt="Adjetivos + infinitivo (easy to use, difficult to understand, hard to find, likely to succeed), adjetivo + for + pessoa + infinitivo (difficult for older users to read), worth / no use / no point + -ing, (it's) a waste of time + -ing, e vocabulário de design de aplicativos (user-friendly, interface, accessibility, font size, onboarding, feedback, beta tester)", es="Adjetivos + infinitivo (easy to use, difficult to understand, hard to find, likely to succeed), adjetivo + for + persona + infinitivo (difficult for older users to read), worth / no use / no point + -ing, (it's) a waste of time + -ing, y vocabulario de diseño de aplicaciones (user-friendly, interface, accessibility, font size, onboarding, feedback, beta tester)", en="Adjectives + infinitive (easy to use, difficult to understand, hard to find, likely to succeed), adjective + for + person + infinitive (difficult for older users to read), worth / no use / no point + -ing, (it's) a waste of time + -ing, and app design vocabulary (user-friendly, interface, accessibility, font size, onboarding, feedback, beta tester)",
 cenas=[dict(pt="O teste com a avó", es="La prueba con la abuela", en="Testing with Grandma"), dict(pt="O feedback", es="Los comentarios", en="The feedback")],
 dlg=[
  ["Tomás", "Maite, could your grandmother test my alarm app? I want to know if it's easy to use for older people.", "Maite, a sua avó poderia testar o meu app de despertador? Quero saber se é fácil de usar para pessoas mais velhas.", "Maite, ¿podría tu abuela probar mi app de despertador? Quiero saber si es fácil de usar para gente mayor."],
  ["Maite", "Sure. She's a brilliant beta tester — very honest!", "Claro. Ela é uma ótima testadora beta — muito sincera!", "Claro. Es una probadora beta estupenda: ¡muy sincera!"],
  ["Maite", "First comment: the text is too small. It's difficult for her to read without glasses.", "Primeiro comentário: o texto é pequeno demais. É difícil para ela ler sem óculos.", "Primer comentario: el texto es demasiado pequeño. Le cuesta leerlo sin gafas."],
  ["Tomás", "Good point. I'll increase the default font size and add an accessibility setting.", "Boa observação. Vou aumentar o tamanho padrão da fonte e adicionar uma configuração de acessibilidade.", "Buena observación. Aumentaré el tamaño de letra por defecto y añadiré un ajuste de accesibilidad."],
  ["Maite", "Second: the settings button is hard to find. She says it's no use having features nobody can see.", "Segundo: o botão de configurações é difícil de achar. Ela diz que não adianta ter funções que ninguém consegue ver.", "Segundo: el botón de ajustes es difícil de encontrar. Dice que de nada sirve tener funciones que nadie ve."],
  ["Tomás", "She's absolutely right. What else?", "Ela tem toda razão. O que mais?", "Tiene toda la razón. ¿Qué más?"],
  ["Maite", "Good news: once she understood it, she found the interface pleasant to use. She says it's well worth downloading.", "Boa notícia: depois que ela entendeu, achou a interface agradável de usar. Ela diz que vale muito a pena baixar.", "Buena noticia: cuando lo entendió, la interfaz le pareció agradable de usar. Dice que merece mucho la pena descargarla."],
  ["Tomás", "That's the best review I could hope for!", "Essa é a melhor avaliação que eu poderia esperar!", "¡Es la mejor reseña que podía esperar!"],
 ],
 cena2=[
  ["Tomás", "I think I need a short onboarding tutorial when the app opens for the first time.", "Acho que preciso de um tutorial curto de introdução quando o app abrir pela primeira vez.", "Creo que necesito un tutorial de bienvenida corto cuando se abra la app por primera vez."],
  ["Maite", "Good idea, but keep it short. Long tutorials are a waste of time — nobody reads them.", "Boa ideia, mas mantenha curto. Tutoriais longos são perda de tempo — ninguém lê.", "Buena idea, pero que sea corto. Los tutoriales largos son una pérdida de tiempo: nadie los lee."],
  ["Tomás", "Three screens maximum. Is it worth adding voice instructions too?", "Três telas no máximo. Vale a pena adicionar instruções por voz também?", "Tres pantallas como máximo. ¿Merece la pena añadir también instrucciones por voz?"],
  ["Maite", "Definitely. That would make it more user-friendly and more likely to be recommended.", "Com certeza. Isso o tornaria mais fácil de usar e com mais chance de ser recomendado.", "Sin duda. Eso la haría más fácil de usar y con más posibilidades de que la recomienden."],
 ],
 voc=[
  ["easy to use", "fácil de usar", "fácil de usar", "simple for people to operate"],
  ["beta tester", "testador beta", "probador beta", "a person who tests software before release"],
  ["glasses", "óculos", "gafas", "lenses worn to see better"],
  ["default", "padrão", "por defecto", "the standard setting"],
  ["font size", "tamanho da fonte", "tamaño de letra", "how big the text is"],
  ["accessibility", "acessibilidade", "accesibilidad", "how easy something is for everyone to use"],
  ["hard to find", "difícil de achar", "difícil de encontrar", "not easy to locate"],
  ["it's no use", "não adianta", "de nada sirve", "it is pointless"],
  ["feature", "função, recurso", "función", "a part of a product that does something"],
  ["interface", "interface", "interfaz", "the screens and controls a user sees"],
  ["worth downloading", "vale a pena baixar", "merece la pena descargarla", "good enough to download"],
  ["onboarding", "introdução (para novos usuários)", "bienvenida, onboarding", "helping new users start"],
  ["a waste of time", "perda de tempo", "pérdida de tiempo", "time used for nothing useful"],
  ["user-friendly", "fácil de usar", "intuitivo, fácil de usar", "easy for users"],
  ["likely to", "com chance de", "con probabilidades de", "probably going to"],
  ["feedback", "retorno, comentários", "comentarios, valoración", "opinions about something"],
 ],
 gram=dict(
  pt="<b>Adjetivo + infinitivo</b><br>• <i>easy to use · hard to find · difficult to understand · pleasant to use · likely to succeed</i><br>• O sujeito é o objeto do verbo: <i>The app is easy to use.</i> (✘ <i>easy to use it</i>)" + HR +
     "<b>Adjetivo + for + pessoa + infinitivo</b><br>• <i>It's difficult for her to read without glasses. · It's important for users to feel safe.</i>" + HR +
     "<b>worth · no use · no point · a waste of time + -ing</b><br>• <i>It's well worth downloading. · It's no use having features nobody can see.</i><br>• <i>There's no point adding more buttons. · Long tutorials are a waste of time.</i>" + HR +
     "<b>Passiva</b><br>• <i>more likely to be recommended · easy to be found</i> (✘) → <i>easy to find</i>",
  es="<b>Adjetivo + infinitivo</b><br>• <i>easy to use · hard to find · difficult to understand · pleasant to use · likely to succeed</i><br>• El sujeto es el objeto del verbo: <i>The app is easy to use.</i> (✘ <i>easy to use it</i>)" + HR +
     "<b>Adjetivo + for + persona + infinitivo</b><br>• <i>It's difficult for her to read without glasses. · It's important for users to feel safe.</i>" + HR +
     "<b>worth · no use · no point · a waste of time + -ing</b><br>• <i>It's well worth downloading. · It's no use having features nobody can see.</i><br>• <i>There's no point adding more buttons. · Long tutorials are a waste of time.</i>" + HR +
     "<b>Pasiva</b><br>• <i>more likely to be recommended · easy to be found</i> (✘) → <i>easy to find</i>",
  en="<i>easy to use · hard to find · difficult to understand · likely to succeed</i> (✘ <i>easy to use it</i>)" + HR +
     "<i>difficult for her to read · important for users to feel safe</i>" + HR +
     "<i>well worth downloading · no use having · no point adding · a waste of time</i>" + HR +
     "<i>likely to be recommended</i> · ✘ <i>easy to be found</i>",
 ),
 leitura=dict(
  tit="Designing for everyone",
  texto="Around one in six people in the world lives with some form of disability, and populations in many countries are ageing rapidly. Yet a surprising number of apps and websites remain difficult for many users to navigate. Tiny text, low colour contrast, buttons that are hard to tap and complex menus can exclude millions of potential users.\nAccessible design, sometimes called inclusive design, aims to make digital products easy to use for as many people as possible, regardless of age or ability. Some of its principles are simple. Text should be large enough to read comfortably and users should be able to increase its size. Colours should have sufficient contrast. Important functions should not depend on colour alone, as this makes them hard to distinguish for people with colour blindness. All images should have text descriptions so that screen readers — software used by blind and partially sighted people — can describe them aloud.\nDesigners often discover that features developed for accessibility turn out to be useful for everyone. Captions on videos, originally intended for deaf viewers, are now widely used by people watching in noisy places or without sound. Voice control, essential for some users with limited mobility, is convenient for anyone whose hands are busy.\nIt is also worth remembering that accessibility is increasingly a legal requirement. Under the European Accessibility Act, many digital products and services sold in the EU must meet accessibility standards.\nFor small developers, the best advice is perhaps the simplest: test your product with real people, including older users and people with disabilities, as early as possible. It is no use discovering after launch that half of your potential users cannot find the main button.",
  perguntas=[
   ["How many people live with some form of disability?", "around one in six", ["around one in six", "one in a hundred", "almost nobody"]],
   ["What does accessible design aim to do?", "make products easy to use for as many people as possible", ["make products easy to use for as many people as possible", "make products more expensive", "only help young users"]],
   ["Why shouldn't important functions depend on colour alone?", "People with colour blindness may not distinguish them.", ["People with colour blindness may not distinguish them.", "Colours are too expensive.", "Screens can't show colours."]],
   ["What example shows accessibility features helping everyone?", "captions on videos", ["captions on videos", "tiny text", "complex menus"]],
   ["What is the best advice for small developers?", "test with real people, including older and disabled users, early", ["test with real people, including older and disabled users, early", "launch first and test later", "ignore accessibility"]],
  ],
  glossario=[["navigate", "navegar", "navegar, moverse por", "find your way around"], ["contrast", "contraste", "contraste", "the difference between colours"], ["colour blindness", "daltonismo", "daltonismo", "difficulty seeing differences between colours"], ["screen reader", "leitor de tela", "lector de pantalla", "software that reads text aloud"], ["caption", "legenda", "subtítulo", "text shown on screen for speech"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva uma avaliação curta (cerca de 120 palavras) de um app ou site que você usa, comentando o design e a acessibilidade. Use pelo menos quatro adjetivos + infinitivo, uma estrutura com for + pessoa + infinitivo, e worth, no use ou no point + -ing.",
   es="Escribe una valoración breve (unas 120 palabras) de una app o web que uses, comentando el diseño y la accesibilidad. Usa al menos cuatro adjetivos + infinitivo, una estructura con for + persona + infinitivo, y worth, no use o no point + -ing.",
   en="Write a short review (about 120 words) of an app or website you use, commenting on design and accessibility. Use at least four adjectives + infinitive, one structure with for + person + infinitive, and worth, no use or no point + -ing."),
  min=110, usar=["easy to use", "hard to find", "difficult for", "to read", "pleasant to", "worth", "no point", "user-friendly", "font size"],
  modelo="I use the regional bus app almost every day to travel between Irurtzun and Pamplona. Overall, it is easy to use: you can check timetables and buy tickets in a few seconds.\nHowever, the design has some problems. The button for changing the language is hard to find, and the default font size is very small, which makes the timetable difficult for my older neighbours to read. There is also no point offering a \"night mode\" if half the text becomes invisible.\nOn the positive side, the payment screen is clear and pleasant to look at, and the app is likely to save you money with its monthly pass.\nAll things considered, it is well worth downloading, but it could be much more user-friendly.",
  dicas=dict(pt="I use the… app almost every day to… Overall, it is easy to use: … · However, … The button for… is hard to find, and the default font size…, which makes… difficult for… to read · There is also no point… · On the positive side, … pleasant to look at… likely to… · All things considered, it is well worth downloading, but… user-friendly", es="I use the… app almost every day to… Overall, it is easy to use: … · However, … The button for… is hard to find, and the default font size…, which makes… difficult for… to read · There is also no point… · On the positive side, … pleasant to look at… likely to… · All things considered, it is well worth downloading, but… user-friendly", en="I use the… app almost every day to… Overall, it is easy to use: … · However, … The button for… is hard to find, and the default font size…, which makes… difficult for… to read · There is also no point… · On the positive side, … pleasant to look at… likely to… · All things considered, it is well worth downloading, but… user-friendly"),
 ),
 ex=[
  ["I want to know if it's easy to ___ for older people.", "use", ["use", "using", "used"]],
  ["She's a brilliant ___ tester.", "beta", ["beta", "better", "bet"]],
  ["It's difficult ___ her to read without glasses.", "for", ["for", "to", "of"]],
  ["It's difficult for her ___ read without glasses.", "to", ["to", "for", "-ing"]],
  ["I'll increase the default font ___.", "size", ["size", "side", "sight"]],
  ["…and add an ___ setting.", "accessibility", ["accessibility", "accessible", "access of"]],
  ["The settings button is hard ___ find.", "to", ["to", "for", "-ing"]],
  ["It's no use ___ features nobody can see.", "having", ["having", "to have", "have"]],
  ["She found the ___ pleasant to use.", "interface", ["interface", "interfere", "internet"]],
  ["She says it's well worth ___.", "downloading", ["downloading", "to download", "download"]],
  ["Long tutorials are a ___ of time.", "waste", ["waste", "waist", "wasted"]],
  ["Is it worth ___ voice instructions too?", "adding", ["adding", "to add", "add"]],
 ],
 ex2=[
  ["That would make it more ___.", "user-friendly", ["user-friendly", "friendly-user", "user-friend"]],
  ["…and more likely to be ___.", "recommended", ["recommended", "recommend", "recommending"]],
  ["There's no point ___ more buttons.", "adding", ["adding", "to add", "add"]],
  ["Grandma's ___ was very honest.", "feedback", ["feedback", "feed", "backfeed"]],
  ["The new interface is ___ to understand.", "easy", ["easy", "easily", "ease"]],
  ["The onboarding ___ has three screens.", "tutorial", ["tutorial", "tutor", "tuition"]],
  ["The app is likely ___ succeed.", "to", ["to", "for", "-ing"]],
  ["This ___ lets users make the text bigger.", "feature", ["feature", "future", "figure"]],
 ],
 falar=[
  ["I want to know if it's easy to use for older people.", "Quero saber se é fácil de usar para pessoas mais velhas.", "Quiero saber si es fácil de usar para gente mayor."],
  ["She's a brilliant beta tester.", "Ela é uma ótima testadora beta.", "Es una probadora beta estupenda."],
  ["It's difficult for her to read without glasses.", "É difícil para ela ler sem óculos.", "Le cuesta leerlo sin gafas."],
  ["I'll increase the default font size.", "Vou aumentar o tamanho padrão da fonte.", "Aumentaré el tamaño de letra por defecto."],
  ["The settings button is hard to find.", "O botão de configurações é difícil de achar.", "El botón de ajustes es difícil de encontrar."],
  ["It's no use having features nobody can see.", "Não adianta ter funções que ninguém consegue ver.", "De nada sirve tener funciones que nadie ve."],
  ["She found the interface pleasant to use.", "Ela achou a interface agradável de usar.", "La interfaz le pareció agradable de usar."],
  ["It's well worth downloading.", "Vale muito a pena baixar.", "Merece mucho la pena descargarla."],
  ["Long tutorials are a waste of time.", "Tutoriais longos são perda de tempo.", "Los tutoriales largos son una pérdida de tiempo."],
  ["That would make it more user-friendly.", "Isso o tornaria mais fácil de usar.", "Eso la haría más fácil de usar."],
 ],
 trans=[
  ["neg", "The settings button is easy to find.", ["The settings button isn't easy to find.", "The settings button is not easy to find."]],
  ["perg", "The app is worth downloading.", ["Is the app worth downloading?"]],
  ["sujeito", "Maite's grandmother tested the app.", ["Maite's grandmother and her friends tested the app."], "Maite's grandmother and her friends"],
  ["corrigir", "The app is easy to use it.", ["The app is easy to use."]],
  ["corrigir", "It's worth to download.", ["It's worth downloading."]],
  ["corrigir", "It's difficult to her to read.", ["It's difficult for her to read."]],
  ["corrigir", "There's no point to add more buttons.", ["There's no point adding more buttons.", "There's no point in adding more buttons."]],
  ["completar", "(…o tamanho da fonte) …the font ___", ["size"]],
  ["completar", "(…o botão de configurações) …the settings ___", ["button"]],
  ["completar", "(…o app de despertador) …the alarm ___", ["app"]],
 ],
))

L.append(dict(
 id=1359, tit="Reading and writing: a C1 email of advice — staying safe online", pt="Leitura e escrita: o e-mail C1 de conselhos para um grupo — tom semiformal e amigável, objetivo claro, conselhos organizados em pontos ou parágrafos, explicação do porquê de cada conselho, linguagem de conselho com nuance, infinitivos e gerúndios variados, e encerramento com oferta de ajuda", es="Lectura y escritura: el correo C1 de consejos para un grupo — tono semiformal y cercano, objetivo claro, consejos organizados en puntos o párrafos, explicación del porqué de cada consejo, lenguaje de consejo con matices, infinitivos y gerundios variados, y cierre con ofrecimiento de ayuda", en="Reading and writing: the C1 email of advice to a group — a semi-formal, friendly tone, a clear purpose, advice organised in points or paragraphs, an explanation of why each piece of advice matters, nuanced advice language, varied infinitives and gerunds, and a close offering help",
 cenas=[dict(pt="A associação de idosos", es="La asociación de mayores", en="The senior citizens' association"), dict(pt="O tom certo", es="El tono adecuado", en="The right tone")],
 dlg=[
  ["Patxi", "Tomás, I'm the secretary of the senior citizens' association in Irurtzun. Several members have been targeted by phone and email scams.", "Tomás, sou o secretário da associação de idosos de Irurtzun. Vários sócios foram alvo de golpes por telefone e e-mail.", "Tomás, soy el secretario de la asociación de jubilados de Irurtzun. A varios socios les han intentado estafar por teléfono y por correo."],
  ["Tomás", "That's awful. How can I help?", "Que horrível. Como posso ajudar?", "Qué horror. ¿Cómo puedo ayudar?"],
  ["Patxi", "Could you write an email with some advice we could send to everyone? Some of our English-speaking members would appreciate it in English too.", "Você poderia escrever um e-mail com alguns conselhos para mandarmos para todos? Alguns sócios que falam inglês também apreciariam em inglês.", "¿Podrías escribir un correo con algunos consejos que podamos enviar a todos? Algunos socios angloparlantes también lo agradecerían en inglés."],
  ["Tomás", "Of course. The tone should be friendly, not patronising. Nobody likes being treated as if they knew nothing.", "Claro. O tom deve ser amigável, não condescendente. Ninguém gosta de ser tratado como se não soubesse nada.", "Por supuesto. El tono tiene que ser cercano, no condescendiente. A nadie le gusta que le traten como si no supiera nada."],
  ["Patxi", "Exactly. And keep it practical — five or six clear tips.", "Exatamente. E seja prático — cinco ou seis dicas claras.", "Exacto. Y que sea práctico: cinco o seis consejos claros."],
  ["Tomás", "I'll explain why each tip matters. People are more likely to follow advice if they understand the reason.", "Vou explicar por que cada dica importa. As pessoas têm mais chance de seguir um conselho se entendem o motivo.", "Explicaré por qué importa cada consejo. La gente tiene más probabilidades de seguir un consejo si entiende el motivo."],
  ["Patxi", "And mention that nobody should feel ashamed of having been tricked.", "E mencione que ninguém deve sentir vergonha de ter sido enganado.", "Y menciona que nadie debe avergonzarse de haber sido engañado."],
  ["Tomás", "Absolutely. I'll end by offering to run a free workshop at the association.", "Com certeza. Vou terminar oferecendo uma oficina gratuita na associação.", "Por supuesto. Terminaré ofreciendo un taller gratuito en la asociación."],
 ],
 cena2=[
  ["Patxi", "I read your draft. \"You should never, ever click links\" sounds a bit bossy.", "Li o seu rascunho. \"You should never, ever click links\" soa um pouco mandão.", "He leído tu borrador. \"You should never, ever click links\" suena un poco mandón."],
  ["Tomás", "You're right. How about \"It's worth thinking twice before clicking any link in an unexpected message\"?", "Você tem razão. Que tal \"It's worth thinking twice before clicking any link in an unexpected message\"?", "Tienes razón. ¿Qué tal \"It's worth thinking twice before clicking any link in an unexpected message\"?"],
  ["Patxi", "Much better. Friendly but still clear.", "Muito melhor. Amigável, mas ainda claro.", "Mucho mejor. Cercano pero claro."],
  ["Tomás", "Advice works better as an invitation than as an order.", "Conselho funciona melhor como convite do que como ordem.", "Un consejo funciona mejor como invitación que como orden."],
 ],
 voc=[
  ["secretary", "secretário", "secretario", "a person who organises an association's communications"],
  ["senior citizens' association", "associação de idosos", "asociación de jubilados", "a club for older people"],
  ["be targeted", "ser alvo", "ser blanco", "be chosen as a victim"],
  ["patronising", "condescendente", "condescendiente", "treating people as less intelligent"],
  ["practical", "prático", "práctico", "useful in real situations"],
  ["tip", "dica", "consejo", "a useful piece of advice"],
  ["matter", "importar", "importar", "be important"],
  ["likely to follow", "com chance de seguir", "con probabilidades de seguir", "probably going to obey"],
  ["be ashamed of", "ter vergonha de", "avergonzarse de", "feel embarrassed about"],
  ["be tricked", "ser enganado", "ser engañado", "be deceived"],
  ["run a workshop", "dar uma oficina", "impartir un taller", "lead a practical class"],
  ["bossy", "mandão", "mandón", "always telling people what to do"],
  ["think twice", "pensar duas vezes", "pensárselo dos veces", "consider carefully"],
  ["unexpected", "inesperado", "inesperado", "not expected"],
  ["invitation", "convite", "invitación", "a friendly request"],
  ["order", "ordem", "orden", "an instruction that must be obeyed"],
 ],
 gram=dict(
  pt="<b>Estrutura do e-mail de conselhos</b><br>• <b>Abertura</b>: objetivo e contexto: <i>I'm writing to share a few tips on…</i><br>• <b>Conselhos</b>: 4–6 pontos, cada um com o porquê<br>• <b>Tranquilizar</b>: <i>Nobody should feel ashamed of having been tricked.</i><br>• <b>Encerramento</b>: oferta de ajuda: <i>I'd be happy to…</i>" + HR +
     "<b>Conselho como convite</b><br>• <i>It's worth + -ing · It might be a good idea to… · You may want to… · Try to… · It's best not to…</i><br>• (✘ <i>You must never, ever…</i>)" + HR +
     "<b>Infinitivos e gerúndios da unidade</b><br>• <i>so as not to be tricked · easy to remember · worth thinking twice · avoid being pressured · having been targeted</i>" + HR +
     "<b>Tom semiformal</b><br>• Frases claras, contrações moderadas, sem jargão técnico — ou explique-o",
  es="<b>Estructura del correo de consejos</b><br>• <b>Inicio</b>: objetivo y contexto: <i>I'm writing to share a few tips on…</i><br>• <b>Consejos</b>: 4–6 puntos, cada uno con su porqué<br>• <b>Tranquilizar</b>: <i>Nobody should feel ashamed of having been tricked.</i><br>• <b>Cierre</b>: ofrecimiento de ayuda: <i>I'd be happy to…</i>" + HR +
     "<b>El consejo como invitación</b><br>• <i>It's worth + -ing · It might be a good idea to… · You may want to… · Try to… · It's best not to…</i><br>• (✘ <i>You must never, ever…</i>)" + HR +
     "<b>Infinitivos y gerundios de la unidad</b><br>• <i>so as not to be tricked · easy to remember · worth thinking twice · avoid being pressured · having been targeted</i>" + HR +
     "<b>Tono semiformal</b><br>• Frases claras, contracciones moderadas, sin jerga técnica, o explícala",
  en="Opening (purpose) · 4–6 tips with reasons · reassurance · offer of help" + HR +
     "<i>It's worth + -ing · It might be a good idea to · You may want to · It's best not to</i> (✘ <i>You must never, ever</i>)" + HR +
     "<i>so as not to be tricked · easy to remember · avoid being pressured · having been targeted</i>" + HR +
     "Semi-formal: clear sentences, little jargon",
 ),
 leitura=dict(
  tit="Model email: A few tips for staying safe online",
  texto="Subject: Staying safe online — a few practical tips\nDear members,\nAs some of you know, several people in our association have recently received suspicious phone calls, emails and text messages. I'm writing to share a few simple tips that may help you avoid being tricked.\n1. Think twice before clicking. It's worth pausing before clicking any link in an unexpected message, even if it seems to come from your bank or a delivery company. Scammers are very good at copying logos. If in doubt, close the message and contact the company using the number on your card or the official app.\n2. Never share codes. Your bank will never ask you for your PIN or for the codes it sends you by text message. Anyone who does is almost certainly a scammer, however convincing they may sound.\n3. Don't let yourself be rushed. Fraudsters often try to create panic — \"Your account will be closed today!\" — so as to stop you thinking clearly. A genuine organisation will always give you time to check.\n4. Use different passwords. If one password is stolen, criminals often try it on your other accounts. A password manager can make this easier, and I'd be happy to show you how to set one up.\n5. Turn on two-step verification wherever possible. It adds an extra code when you log in, making it much harder for anyone else to access your accounts.\n6. Talk about it. If you think you may have been targeted, tell a family member or friend, and call your bank immediately. Nobody should feel ashamed of having been tricked: these criminals are professionals, and they target people of all ages.\nFinally, I'd be delighted to run a free workshop at the association on any Thursday afternoon in January. Just let Patxi know if you're interested.\nWarm regards,\nTomás Ribeiro",
  perguntas=[
   ["Why did Tomás write the email?", "Several members had received suspicious messages.", ["Several members had received suspicious messages.", "to sell a product", "to invite people to a party"]],
   ["What should you do if a message seems to come from your bank?", "contact the bank using the official number or app", ["contact the bank using the official number or app", "click the link quickly", "reply with your PIN"]],
   ["Why do fraudsters try to create panic?", "to stop you thinking clearly", ["to stop you thinking clearly", "to help you", "because banks require it"]],
   ["What does two-step verification do?", "adds an extra code when logging in", ["adds an extra code when logging in", "deletes your account", "removes passwords"]],
   ["What does Tomás offer at the end?", "a free workshop", ["a free workshop", "a new phone", "money"]],
  ],
  glossario=[["delivery company", "transportadora", "empresa de mensajería", "a company that delivers parcels"], ["fraudster", "fraudador, golpista", "estafador", "a person who commits fraud"], ["rush", "apressar", "meter prisa", "make someone act quickly"], ["genuine", "genuíno, verdadeiro", "auténtico", "real"], ["warm regards", "um abraço, cordialmente", "un cordial saludo", "a friendly way to end an email"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um e-mail de conselhos C1 (250–290 palavras) para um grupo (colegas de trabalho, vizinhos, estudantes de intercâmbio, pais de uma escola) sobre um tema de tecnologia: privacidade, segurança online, tempo de tela das crianças ou uso de redes sociais. Use tom semiformal, 4–6 conselhos com o porquê e encerramento com oferta de ajuda.",
   es="Escribe un correo de consejos C1 (250–290 palabras) para un grupo (compañeros de trabajo, vecinos, estudiantes de intercambio, padres de un colegio) sobre un tema tecnológico: privacidad, seguridad en internet, tiempo de pantalla de los niños o uso de redes sociales. Usa un tono semiformal, 4–6 consejos con su porqué y un cierre ofreciendo ayuda.",
   en="Write a C1 email of advice (250–290 words) to a group (colleagues, neighbours, exchange students, parents at a school) on a technology topic: privacy, online safety, children's screen time or social media use. Use a semi-formal tone, 4–6 tips with reasons and a close offering help."),
  min=250, usar=["I'm writing to", "It's worth", "so as not to", "It might be a good idea to", "easy to", "avoid being", "I'd be happy to", "regards"],
  modelo="Subject: Screen time — some ideas for families\nDear parents,\nAt last week's meeting, several of you mentioned that you were worried about how much time your children spend on screens. I'm writing to share a few ideas that our family has found useful. None of them are rules, just suggestions to adapt as you see fit.\n1. Agree on limits together. It's worth involving children in setting the rules. They are much more likely to respect limits they have helped to decide.\n2. Create screen-free zones. It might be a good idea to keep devices out of bedrooms and away from the dinner table. This helps everyone sleep better and makes family meals more relaxed.\n3. Use built-in tools. Most phones and tablets now include parental controls and screen time reports. They are easy to set up, and they help children notice their own habits rather than simply being told what to do.\n4. Be a role model. Children copy what we do, not what we say. If we want them to put their phones down, we may need to put ours down first — something I personally find harder than I expected!\n5. Talk about online safety. Encourage children to tell you if something online makes them uncomfortable, and explain why it's important to keep personal information private so as not to be targeted by strangers. Above all, they should never be afraid of being punished for asking for help, so they can avoid being pressured into keeping secrets.\nIf anyone would like help setting up parental controls, I'd be happy to come along to the next meeting a little early and show you how.\nKind regards,\nTomás (Iker's neighbour)",
  dicas=dict(pt="Subject: … · Dear…, At last week's meeting, several of you mentioned… I'm writing to share a few ideas… · 1. … It's worth involving… · 2. … It might be a good idea to… · 3. … They are easy to set up… · 4. Be a role model… · 5. … so as not to be targeted… they should never be afraid of being… · If anyone would like help…, I'd be happy to… · Kind regards,", es="Subject: … · Dear…, At last week's meeting, several of you mentioned… I'm writing to share a few ideas… · 1. … It's worth involving… · 2. … It might be a good idea to… · 3. … They are easy to set up… · 4. Be a role model… · 5. … so as not to be targeted… they should never be afraid of being… · If anyone would like help…, I'd be happy to… · Kind regards,", en="Subject: … · Dear…, At last week's meeting, several of you mentioned… I'm writing to share a few ideas… · 1. … It's worth involving… · 2. … It might be a good idea to… · 3. … They are easy to set up… · 4. Be a role model… · 5. … so as not to be targeted… they should never be afraid of being… · If anyone would like help…, I'd be happy to… · Kind regards,"),
 ),
 ex=[
  ["I'm the ___ of the senior citizens' association.", "secretary", ["secretary", "secret", "secretive"]],
  ["Several members have been ___ by scams.", "targeted", ["targeted", "target", "targeting"]],
  ["Could you write an email with some ___?", "advice", ["advice", "advise", "advices"]],
  ["The tone should be friendly, not ___.", "patronising", ["patronising", "patrolling", "patriotic"]],
  ["Nobody likes ___ treated as if they knew nothing.", "being", ["being", "to be", "be"]],
  ["Keep it practical — five or six clear ___.", "tips", ["tips", "trips", "tops"]],
  ["I'll explain why each tip ___.", "matters", ["matters", "matter", "mattering"]],
  ["People are more likely ___ follow advice if they understand.", "to", ["to", "for", "-ing"]],
  ["Nobody should feel ashamed of having been ___.", "tricked", ["tricked", "trick", "tricking"]],
  ["I'll offer to run a free ___.", "workshop", ["workshop", "worksheet", "workplace"]],
  ["\"You should never, ever click links\" sounds a bit ___.", "bossy", ["bossy", "busy", "bossily"]],
  ["It's worth thinking ___ before clicking.", "twice", ["twice", "two times of", "double"]],
 ],
 ex2=[
  ["…any link in an ___ message.", "unexpected", ["unexpected", "unexpecting", "expected"]],
  ["Advice works better as an ___ than as an order.", "invitation", ["invitation", "invention", "inviting"]],
  ["Don't let yourself ___ rushed.", "be", ["be", "being", "to be"]],
  ["Scammers create panic so as ___ stop you thinking.", "to", ["to", "for", "that"]],
  ["A password manager is easy to ___ up.", "set", ["set", "setting", "sets"]],
  ["Try to avoid ___ pressured into quick decisions.", "being", ["being", "to be", "be"]],
  ["I'd be ___ to show you how.", "happy", ["happy", "happily", "happiness"]],
  ["It might be a good ___ to turn on two-step verification.", "idea", ["idea", "ideal", "ideas"]],
 ],
 falar=[
  ["Several members have been targeted by scams.", "Vários sócios foram alvo de golpes.", "A varios socios les han intentado estafar."],
  ["Could you write an email with some advice?", "Você poderia escrever um e-mail com alguns conselhos?", "¿Podrías escribir un correo con algunos consejos?"],
  ["The tone should be friendly, not patronising.", "O tom deve ser amigável, não condescendente.", "El tono tiene que ser cercano, no condescendiente."],
  ["Nobody likes being treated as if they knew nothing.", "Ninguém gosta de ser tratado como se não soubesse nada.", "A nadie le gusta que le traten como si no supiera nada."],
  ["People are more likely to follow advice if they understand the reason.", "As pessoas têm mais chance de seguir um conselho se entendem o motivo.", "La gente tiene más probabilidades de seguir un consejo si entiende el motivo."],
  ["Nobody should feel ashamed of having been tricked.", "Ninguém deve sentir vergonha de ter sido enganado.", "Nadie debe avergonzarse de haber sido engañado."],
  ["I'll offer to run a free workshop.", "Vou oferecer uma oficina gratuita.", "Ofreceré un taller gratuito."],
  ["That sounds a bit bossy.", "Isso soa um pouco mandão.", "Eso suena un poco mandón."],
  ["It's worth thinking twice before clicking any link.", "Vale a pena pensar duas vezes antes de clicar em qualquer link.", "Merece la pena pensárselo dos veces antes de pinchar en un enlace."],
  ["Advice works better as an invitation than as an order.", "Conselho funciona melhor como convite do que como ordem.", "Un consejo funciona mejor como invitación que como orden."],
 ],
 trans=[
  ["neg", "The first draft sounded friendly.", ["The first draft didn't sound friendly.", "The first draft did not sound friendly."]],
  ["perg", "Tomás will run a free workshop.", ["Will Tomás run a free workshop?"]],
  ["sujeito", "Patxi read the draft.", ["Patxi and the other committee members read the draft."], "Patxi and the other committee members"],
  ["corrigir", "It's worth to think twice before clicking.", ["It's worth thinking twice before clicking."]],
  ["corrigir", "Nobody should feel ashamed of been tricked.", ["Nobody should feel ashamed of having been tricked.", "Nobody should feel ashamed of being tricked."]],
  ["corrigir", "Don't let yourself to be rushed.", ["Don't let yourself be rushed."]],
  ["corrigir", "I'd be happy showing you how.", ["I'd be happy to show you how."]],
  ["completar", "(…a associação de idosos) …the senior citizens' ___", ["association"]],
  ["completar", "(…uma oficina gratuita) …a free ___", ["workshop"]],
  ["completar", "(…uma mensagem inesperada) …an unexpected ___", ["message"]],
 ],
))

L.append(dict(
 id=1360, tit="Unit 136 review: technology and privacy", pt="Revisão da unidade 136: infinitivo perfeito, infinitivo e gerúndio passivos, gerúndio perfeito e orações com particípio perfeito, formas perfeitas passivas, verbos que mudam de sentido com -ing ou to, infinitivos de finalidade e resultado, expressões fixas com infinitivo, adjetivos com infinitivo e -ing, e o e-mail de conselhos", es="Repaso de la unidad 136: infinitivo perfecto, infinitivo y gerundio pasivos, gerundio perfecto y oraciones de participio perfecto, formas perfectas pasivas, verbos que cambian de significado con -ing o to, infinitivos de finalidad y resultado, expresiones fijas con infinitivo, adjetivos con infinitivo y -ing, y el correo de consejos", en="Unit 136 review: the perfect infinitive, passive infinitives and gerunds, the perfect gerund and perfect participle clauses, perfect passive forms, verbs that change meaning with -ing or to, infinitives of purpose and result, fixed infinitive expressions, adjectives with infinitives and -ing, and the email of advice",
 cenas=[dict(pt="A oficina na associação", es="El taller en la asociación", en="The workshop at the association"), dict(pt="O app publicado", es="La app publicada", en="The published app")],
 dlg=[
  ["Patxi", "Tomás, your workshop was a huge success. The members seem to have learned a lot.", "Tomás, a sua oficina foi um enorme sucesso. Os sócios parecem ter aprendido muito.", "Tomás, tu taller fue un éxito enorme. Parece que los socios aprendieron mucho."],
  ["Tomás", "I'm glad. To be honest, I was nervous about being asked difficult questions.", "Fico feliz. Para ser sincero, eu estava nervoso com a ideia de receber perguntas difíceis.", "Me alegro. La verdad, me ponía nervioso que me hicieran preguntas difíciles."],
  ["Patxi", "Mrs Larraona told me she had stopped answering unknown numbers. Having heard your advice, she feels much safer.", "A Sra. Larraona me disse que parou de atender números desconhecidos. Depois de ouvir os seus conselhos, ela se sente muito mais segura.", "La señora Larraona me contó que ha dejado de contestar a números desconocidos. Después de oír tus consejos, se siente mucho más segura."],
  ["Tomás", "That's wonderful. And did everyone remember to turn on two-step verification?", "Que maravilha. E todos se lembraram de ativar a verificação em duas etapas?", "Qué maravilla. ¿Y todo el mundo se acordó de activar la verificación en dos pasos?"],
  ["Patxi", "Most of them. A couple tried to do it, only to find their phones were too old.", "A maioria. Alguns tentaram, só para descobrir que os celulares eram antigos demais.", "La mayoría. Un par lo intentaron y resulta que tenían los móviles demasiado viejos."],
  ["Tomás", "I regret not having brought a spare phone to show them. Next time!", "Me arrependo de não ter trazido um celular reserva para mostrar. Da próxima vez!", "Me arrepiento de no haber traído un móvil de repuesto para enseñárselo. ¡La próxima vez!"],
  ["Patxi", "Needless to say, they want another workshop in spring.", "Nem preciso dizer que eles querem outra oficina na primavera.", "Ni que decir tiene que quieren otro taller en primavera."],
  ["Tomás", "I'd be delighted. It's well worth doing.", "Eu adoraria. Vale muito a pena.", "Encantado. Merece mucho la pena."],
 ],
 cena2=[
  ["Maite", "Your alarm app is live! My grandmother says it's easy to use now.", "O seu app de despertador está no ar! A minha avó diz que agora está fácil de usar.", "¡Tu app de despertador ya está publicada! Mi abuela dice que ahora es fácil de usar."],
  ["Tomás", "Thanks to her feedback. The text is now large enough to read without glasses.", "Graças ao retorno dela. O texto agora é grande o suficiente para ler sem óculos.", "Gracias a sus comentarios. Ahora el texto es lo bastante grande para leerlo sin gafas."],
  ["Maite", "And the privacy policy?", "E a política de privacidade?", "¿Y la política de privacidad?"],
  ["Tomás", "All data is stored on the phone so as not to be shared with anyone. I'd hate my users to be tracked.", "Todos os dados ficam no celular para não serem compartilhados com ninguém. Eu odiaria que os meus usuários fossem rastreados.", "Todos los datos se guardan en el móvil para que no se compartan con nadie. No soportaría que rastrearan a mis usuarios."],
 ],
 voc=[
  ["huge success", "enorme sucesso", "éxito enorme", "a very great success"],
  ["nervous about", "nervoso com", "nervioso por", "worried about"],
  ["unknown number", "número desconhecido", "número desconocido", "a phone number you don't recognise"],
  ["feel safer", "sentir-se mais seguro", "sentirse más seguro", "feel more protected"],
  ["two-step verification", "verificação em duas etapas", "verificación en dos pasos", "an extra security check when logging in"],
  ["a couple", "alguns, um par", "un par", "two or a few"],
  ["spare", "reserva, extra", "de repuesto", "extra, kept for when needed"],
  ["delighted", "encantado", "encantado", "very pleased"],
  ["live (app)", "no ar, publicado", "publicada, disponible", "available to the public"],
  ["thanks to", "graças a", "gracias a", "because of (positive)"],
  ["stored", "armazenado", "guardado", "kept"],
  ["seem to have", "parecer ter", "parecer haber", "appear to have done"],
  ["having heard", "depois de ouvir", "después de oír", "after hearing"],
  ["only to find", "só para descobrir", "y resulta que", "with the surprising result that"],
  ["regret not having", "arrepender-se de não ter", "arrepentirse de no haber", "be sorry you didn't"],
  ["worth doing", "vale a pena", "merece la pena", "useful enough to do"],
 ],
 gram=dict(
  pt="<b>Infinitivos</b><br>• Perfeito: <i>The members seem to have learned a lot.</i><br>• Passivo: <i>I'd hate my users to be tracked.</i> · Perfeito passivo: <i>The data is believed to have been stolen.</i><br>• Finalidade/resultado: <i>so as not to be shared · …, only to find their phones were too old</i>" + HR +
     "<b>Gerúndios</b><br>• Passivo: <i>nervous about being asked difficult questions</i><br>• Perfeito: <i>I regret not having brought a spare phone.</i><br>• Particípio perfeito: <i>Having heard your advice, she feels safer.</i>" + HR +
     "<b>Mudança de sentido</b><br>• <i>She stopped answering unknown numbers. · Did everyone remember to turn it on?</i>" + HR +
     "<b>Expressões e adjetivos</b><br>• <i>To be honest · Needless to say · easy to use · large enough to read · well worth doing</i>",
  es="<b>Infinitivos</b><br>• Perfecto: <i>The members seem to have learned a lot.</i><br>• Pasivo: <i>I'd hate my users to be tracked.</i> · Perfecto pasivo: <i>The data is believed to have been stolen.</i><br>• Finalidad/resultado: <i>so as not to be shared · …, only to find their phones were too old</i>" + HR +
     "<b>Gerundios</b><br>• Pasivo: <i>nervous about being asked difficult questions</i><br>• Perfecto: <i>I regret not having brought a spare phone.</i><br>• Participio perfecto: <i>Having heard your advice, she feels safer.</i>" + HR +
     "<b>Cambio de significado</b><br>• <i>She stopped answering unknown numbers. · Did everyone remember to turn it on?</i>" + HR +
     "<b>Expresiones y adjetivos</b><br>• <i>To be honest · Needless to say · easy to use · large enough to read · well worth doing</i>",
  en="<i>seem to have learned · to be tracked · to have been stolen · so as not to be shared · only to find</i>" + HR +
     "<i>about being asked · regret not having brought · Having heard your advice</i>" + HR +
     "<i>stopped answering · remember to turn on</i>" + HR +
     "<i>To be honest · Needless to say · easy to use · large enough to read · well worth doing</i>",
 ),
 leitura=dict(
  tit="Association newsletter: \"Our digital safety workshop\"",
  texto="On Thursday 14 January, more than thirty members of the Irurtzun Senior Citizens' Association attended a free workshop on staying safe online, run by Tomás Ribeiro, a computer engineering student who has lived in the village for two years.\nTo begin with, Tomás asked how many of us had received a suspicious message in the past month. Strange to say, almost every hand went up. Several members admitted to having clicked links before realising they were fake, and one told us she had been asked to read out a code \"for security reasons\" by someone claiming to be from her bank. Needless to say, it was a scam — fortunately, she hung up before giving the code.\nTomás explained that scammers are very good at creating panic so as to stop people thinking clearly. \"It's always worth stopping to think,\" he said. \"No genuine bank will ever be annoyed at being called back on its official number.\"\nAfter a short coffee break, we practised turning on two-step verification on our phones. Some members tried to do it, only to discover that their devices were too old to receive updates; Tomás regretted not having brought spare phones for demonstration, and promised to do so next time. He also showed us how to make text large enough to read without glasses, a feature many members had not known existed.\nThe workshop ended with an important message: nobody should feel embarrassed about having been targeted. \"These criminals are professionals,\" Tomás reminded us. \"Talking about it is the best way to protect each other.\"\nHaving heard so many positive comments, the committee has decided to organise a second workshop in April. To say the least, it was a morning well spent.",
  perguntas=[
   ["How many members attended the workshop?", "more than thirty", ["more than thirty", "five", "about a hundred"]],
   ["What did almost every member say?", "They had received a suspicious message recently.", ["They had received a suspicious message recently.", "They had never used a phone.", "They had been hacked."]],
   ["What did one member's \"bank\" ask her to do?", "read out a security code", ["read out a security code", "visit the branch", "change her phone"]],
   ["Why couldn't some members turn on two-step verification?", "Their phones were too old.", ["Their phones were too old.", "They had no internet.", "They forgot their glasses."]],
   ["What has the committee decided?", "to organise a second workshop in April", ["to organise a second workshop in April", "to stop using phones", "to cancel all workshops"]],
  ],
  glossario=[["newsletter", "boletim informativo", "boletín", "a regular news publication for members"], ["hang up", "desligar (o telefone)", "colgar", "end a phone call"], ["demonstration", "demonstração", "demostración", "showing how something works"], ["committee", "comitê, diretoria", "junta, comité", "a group that organises an association"], ["well spent", "bem aproveitado", "bien aprovechado", "used in a valuable way"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um texto para um boletim informativo (cerca de 150 palavras) sobre um evento, curso ou oficina de tecnologia a que você foi (real ou imaginado). Use pelo menos dez estruturas da unidade: infinitivos e gerúndios perfeitos e passivos, verbos que mudam de sentido, expressões fixas e adjetivos com infinitivo.",
   es="Escribe un texto para un boletín (unas 150 palabras) sobre un evento, curso o taller de tecnología al que asististe (real o imaginado). Usa al menos diez estructuras de la unidad: infinitivos y gerundios perfectos y pasivos, verbos que cambian de significado, expresiones fijas y adjetivos con infinitivo.",
   en="Write a newsletter text (about 150 words) about a technology event, course or workshop you attended (real or imagined). Use at least ten structures from the unit: perfect and passive infinitives and gerunds, verbs that change meaning, fixed expressions and adjectives with infinitives."),
  min=140, usar=["To begin with", "seemed to have", "having", "being asked", "only to", "so as to", "remember to", "Needless to say", "easy to", "worth"],
  modelo="Last Saturday, the public library in Pamplona hosted a workshop on artificial intelligence for beginners. To begin with, the trainer asked us what we already knew. Most participants seemed to have used chatbots, but few understood how they worked.\nHaving explained the basics, she showed us how to write clear instructions so as to get better answers. Some people were nervous about being asked to try it in front of everyone, but the atmosphere was very relaxed.\nOne participant asked a chatbot for the library's opening hours, only to receive a completely invented answer. It was a useful lesson: always remember to check important information.\nNeedless to say, the session was too short. However, the tools were easy to understand, and I left feeling much more confident.\nIf the library organises another workshop next term, it is definitely well worth attending, even for complete beginners.",
  dicas=dict(pt="Last…, … hosted a workshop on… To begin with, … Most participants seemed to have… · Having explained…, she showed us… so as to… · Some people were nervous about being asked to… · One participant…, only to receive… · …always remember to check… · Needless to say, … However, the tools were easy to… · …it is well worth attending", es="Last…, … hosted a workshop on… To begin with, … Most participants seemed to have… · Having explained…, she showed us… so as to… · Some people were nervous about being asked to… · One participant…, only to receive… · …always remember to check… · Needless to say, … However, the tools were easy to… · …it is well worth attending", en="Last…, … hosted a workshop on… To begin with, … Most participants seemed to have… · Having explained…, she showed us… so as to… · Some people were nervous about being asked to… · One participant…, only to receive… · …always remember to check… · Needless to say, … However, the tools were easy to… · …it is well worth attending"),
 ),
 ex=[
  ["The members seem to ___ learned a lot.", "have", ["have", "has", "had"]],
  ["I was nervous about ___ asked difficult questions.", "being", ["being", "to be", "be"]],
  ["She had stopped ___ unknown numbers.", "answering", ["answering", "to answer", "answer"]],
  ["___ heard your advice, she feels much safer.", "Having", ["Having", "Have", "Had"]],
  ["Did everyone remember ___ turn on two-step verification?", "to", ["to", "-ing", "for"]],
  ["A couple tried to do it, only ___ find their phones were too old.", "to", ["to", "for", "that"]],
  ["I regret not having ___ a spare phone.", "brought", ["brought", "bought", "bring"]],
  ["___ to say, they want another workshop.", "Needless", ["Needless", "Useless", "Pointless"]],
  ["Patxi thinks a second workshop is well worth ___.", "doing", ["doing", "to do", "do"]],
  ["Your alarm app is ___!", "live", ["live", "life", "alive of"]],
  ["The text is now large ___ to read without glasses.", "enough", ["enough", "too", "so"]],
  ["Data is stored on the phone so as ___ to be shared.", "not", ["not", "no", "don't"]],
 ],
 ex2=[
  ["I'd hate my users ___ tracked.", "to be", ["to be", "being", "be"]],
  ["My grandmother says it's easy ___ use now.", "to", ["to", "for", "-ing"]],
  ["Thanks ___ her feedback, the app is better.", "to", ["to", "for", "of"]],
  ["The data is believed to have ___ stolen.", "been", ["been", "be", "being"]],
  ["To be ___, I was nervous.", "honest", ["honest", "honestly", "honesty"]],
  ["It was a morning well spent, to say the ___.", "least", ["least", "less", "last"]],
  ["She hung ___ before giving the code.", "up", ["up", "out", "off"]],
  ["Nobody should feel embarrassed about having been ___.", "targeted", ["targeted", "target", "targeting"]],
 ],
 falar=[
  ["Your workshop was a huge success.", "A sua oficina foi um enorme sucesso.", "Tu taller fue un éxito enorme."],
  ["The members seem to have learned a lot.", "Os sócios parecem ter aprendido muito.", "Parece que los socios aprendieron mucho."],
  ["I was nervous about being asked difficult questions.", "Eu estava nervoso com a ideia de receber perguntas difíceis.", "Me ponía nervioso que me hicieran preguntas difíciles."],
  ["Having heard your advice, she feels much safer.", "Depois de ouvir os seus conselhos, ela se sente muito mais segura.", "Después de oír tus consejos, se siente mucho más segura."],
  ["Did everyone remember to turn on two-step verification?", "Todos se lembraram de ativar a verificação em duas etapas?", "¿Todo el mundo se acordó de activar la verificación en dos pasos?"],
  ["They tried, only to find their phones were too old.", "Eles tentaram, só para descobrir que os celulares eram antigos demais.", "Lo intentaron y resulta que tenían los móviles demasiado viejos."],
  ["I regret not having brought a spare phone.", "Me arrependo de não ter trazido um celular reserva.", "Me arrepiento de no haber traído un móvil de repuesto."],
  ["Needless to say, they want another workshop.", "Nem preciso dizer que eles querem outra oficina.", "Ni que decir tiene que quieren otro taller."],
  ["The text is now large enough to read without glasses.", "O texto agora é grande o suficiente para ler sem óculos.", "Ahora el texto es lo bastante grande para leerlo sin gafas."],
  ["I'd hate my users to be tracked.", "Eu odiaria que os meus usuários fossem rastreados.", "No soportaría que rastrearan a mis usuarios."],
 ],
 trans=[
  ["neg", "Tomás brought a spare phone.", ["Tomás didn't bring a spare phone.", "Tomás did not bring a spare phone."]],
  ["perg", "The app is easy to use now.", ["Is the app easy to use now?"]],
  ["sujeito", "Mrs Larraona feels much safer.", ["Mrs Larraona and her friends feel much safer."], "Mrs Larraona and her friends"],
  ["corrigir", "I regret not to have brought a spare phone.", ["I regret not having brought a spare phone."]],
  ["corrigir", "The members seem to learned a lot.", ["The members seem to have learned a lot."]],
  ["corrigir", "I was nervous about to be asked questions.", ["I was nervous about being asked questions."]],
  ["corrigir", "It's large enough for read without glasses.", ["It's large enough to read without glasses."]],
  ["completar", "(…a verificação em duas etapas) …two-step ___", ["verification"]],
  ["completar", "(…um celular reserva) …a spare ___", ["phone"]],
  ["completar", "(…os números desconhecidos) …unknown ___", ["numbers"]],
 ],
))

ES = {
 "…o reconhecimento facial": "…el reconocimiento facial",
 "…os dados biométricos": "…los datos biométricos",
 "…o projeto-piloto": "…el proyecto piloto",
 "…a fechadura inteligente": "…la cerradura inteligente",
 "…a atualização de firmware": "…la actualización de firmware",
 "…uma chave normal": "…una llave normal",
 "…o tamanho da fonte": "…el tamaño de letra",
 "…o botão de configurações": "…el botón de ajustes",
 "…o app de despertador": "…la app de despertador",
 "…a associação de idosos": "…la asociación de jubilados",
 "…uma oficina gratuita": "…un taller gratuito",
 "…uma mensagem inesperada": "…un mensaje inesperado",
 "…a verificação em duas etapas": "…la verificación en dos pasos",
 "…um celular reserva": "…un móvil de repuesto",
 "…os números desconhecidos": "…los números desconocidos",
}

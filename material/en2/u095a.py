# Evans Languages — inglês v2 · B2 · Unidade 95 "Cultura e artes" · lições 941–945
L = []
HR = '<hr class="gram-sep">'

L.append(dict(
 id=941, tit="Frida Kahlo, whose paintings are world-famous, suffered great pain", pt="Orações relativas explicativas × restritivas (com e sem vírgulas), whose (cujo), e quando that não pode ser usado", es="Oraciones de relativo explicativas × especificativas (con y sin comas), whose (cuyo), y cuándo no se puede usar that", en="Non-defining vs defining relative clauses (with and without commas), whose, and when that can't be used",
 cenas=[dict(pt="No museu", es="En el museo", en="At the museum"), dict(pt="A loja do museu", es="La tienda del museo", en="The museum shop")],
 dlg=[
  ["Guide", "This is a self-portrait by Frida Kahlo, whose paintings are now among the most famous in the world.", "Este é um autorretrato de Frida Kahlo, cujas pinturas estão hoje entre as mais famosas do mundo.", "Este es un autorretrato de Frida Kahlo, cuyos cuadros están hoy entre los más famosos del mundo."],
  ["Lia", "She looks so serious. Was she unhappy?", "Ela parece tão séria. Ela era infeliz?", "Parece muy seria. ¿Era infeliz?"],
  ["Guide", "She suffered great pain. At eighteen, she was in a bus accident, which left her badly injured.", "Ela sofreu muita dor. Aos dezoito anos, ela sofreu um acidente de ônibus, que a deixou gravemente ferida.", "Sufrió mucho dolor. A los dieciocho años tuvo un accidente de autobús, que la dejó gravemente herida."],
  ["Lia", "Is that when she started painting?", "Foi quando ela começou a pintar?", "¿Fue entonces cuando empezó a pintar?"],
  ["Guide", "Yes. Her mother, who wanted to help her, put a mirror above her bed, so she painted herself.", "Sim. A mãe dela, que queria ajudá-la, colocou um espelho acima da cama, então ela pintou a si mesma.", "Sí. Su madre, que quería ayudarla, le puso un espejo encima de la cama, así que se pintó a sí misma."],
  ["Lia", "And the man in the next painting?", "E o homem na próxima pintura?", "¿Y el hombre del cuadro siguiente?"],
  ["Guide", "That's Diego Rivera, the Mexican muralist she married twice.", "É Diego Rivera, o muralista mexicano com quem ela se casou duas vezes.", "Es Diego Rivera, el muralista mexicano con el que se casó dos veces."],
  ["Lia", "Twice? That's a story I'd like to hear!", "Duas vezes? Essa é uma história que eu gostaria de ouvir!", "¿Dos veces? ¡Esa historia me gustaría oírla!"],
 ],
 cena2=[
  ["Lia", "I'd like a print of the painting that has the monkeys in it.", "Eu gostaria de uma reprodução da pintura que tem os macacos.", "Quería una lámina del cuadro en el que salen los monos."],
  ["Clerk", "The one that's on the poster by the door?", "Aquela que está no pôster perto da porta?", "¿El que está en el póster de la puerta?"],
  ["Lia", "Yes. My sister, who's an artist, will love it.", "Sim. A minha irmã, que é artista, vai adorar.", "Sí. A mi hermana, que es artista, le va a encantar."],
  ["Clerk", "We also have a book about artists whose lives inspired their work.", "Também temos um livro sobre artistas cujas vidas inspiraram as suas obras.", "También tenemos un libro sobre artistas cuyas vidas inspiraron su obra."],
 ],
 voc=[
  ["self-portrait", "autorretrato", "autorretrato", "a picture of the artist painted by himself or herself"],
  ["whose", "cujo(a)", "cuyo(a)", "of whom / of which"],
  ["among", "entre", "entre", "included in a group"],
  ["suffer", "sofrer", "sufrir", "feel pain"],
  ["badly injured", "gravemente ferido", "gravemente herido", "seriously hurt"],
  ["mirror", "espelho", "espejo", "a glass in which you see yourself"],
  ["paint oneself", "pintar a si mesmo", "pintarse a sí mismo", "make a portrait of yourself"],
  ["muralist", "muralista", "muralista", "an artist who paints on walls"],
  ["marry", "casar-se com", "casarse con", "become husband or wife of"],
  ["print", "reprodução, gravura", "lámina", "a copy of a painting"],
  ["monkey", "macaco", "mono", "an animal that lives in trees"],
  ["poster", "pôster", "póster", "a large printed picture"],
  ["artist", "artista", "artista", "a person who creates art"],
  ["inspire", "inspirar", "inspirar", "give someone ideas for creating something"],
  ["defining clause", "oração restritiva", "oración especificativa", "a clause that identifies which thing"],
  ["non-defining clause", "oração explicativa", "oración explicativa", "a clause that adds extra information"],
 ],
 gram=dict(
  pt="<b>Restritiva</b> (identifica — sem vírgulas)<br>• <i>the painting <b>that / which</b> has monkeys in it · the man <b>who / that</b> she married</i><br>• Pode omitir o pronome se for objeto: <i>the Mexican muralist (who) she married</i>" + HR +
     "<b>Explicativa</b> (informação extra — com vírgulas)<br>• <i>Her mother, <b>who</b> wanted to help her, put a mirror…</i><br>• <i>…a bus accident, <b>which</b> left her badly injured.</i><br>• ✘ <i>that</i> não pode · ✘ não pode omitir o pronome" + HR +
     "<b>whose</b> = cujo (posse — pessoas e coisas)<br>• <i>Frida Kahlo, <b>whose</b> paintings are world-famous,…</i><br>• <i>artists <b>whose</b> lives inspired their work</i> · ✘ <i>who's</i> (= who is)" + HR +
     "<b>Pontuação muda o sentido</b><br>• <i>My sister <b>who</b> lives in Rome is an artist.</i> (tenho mais irmãs)<br>• <i>My sister, <b>who</b> lives in Rome, is an artist.</i> (só tenho uma)",
  es="<b>Especificativa</b> (identifica — sin comas)<br>• <i>the painting <b>that / which</b> has monkeys in it · the man <b>who / that</b> she married</i><br>• Se puede omitir el pronombre si es objeto: <i>the Mexican muralist (who) she married</i>" + HR +
     "<b>Explicativa</b> (información extra — con comas)<br>• <i>Her mother, <b>who</b> wanted to help her, put a mirror…</i><br>• <i>…a bus accident, <b>which</b> left her badly injured.</i><br>• ✘ no se puede usar <i>that</i> · ✘ no se puede omitir el pronombre" + HR +
     "<b>whose</b> = cuyo (posesión — personas y cosas)<br>• <i>Frida Kahlo, <b>whose</b> paintings are world-famous,…</i><br>• <i>artists <b>whose</b> lives inspired their work</i> · ✘ <i>who's</i> (= who is)" + HR +
     "<b>La puntuación cambia el sentido</b><br>• <i>My sister <b>who</b> lives in Rome is an artist.</i> (tengo más hermanas)<br>• <i>My sister, <b>who</b> lives in Rome, is an artist.</i> (solo tengo una)",
  en="Defining: no commas · <i>that</i> OK · omit object pronoun" + HR +
     "Non-defining: commas · ✘ <i>that</i> · ✘ omission" + HR +
     "<i>whose</i> (✘ <i>who's</i>)" + HR +
     "Commas change meaning",
 ),
 leitura=dict(
  tit="Frida Kahlo: painting pain into art",
  texto="Frida Kahlo, whose face has become one of the most recognisable images in the world, was born in 1907 in Coyoacán, then a small town on the edge of Mexico City. Her father was a German-born photographer, and her mother was of Mexican and indigenous descent — a mixture of cultures that would later shape her art.\nAt the age of six, Kahlo caught polio, which left her right leg thinner than her left. Then, at eighteen, she was travelling on a bus that crashed into a tram. A metal handrail went through her body, breaking her spine, her pelvis and her collarbone. She spent months in bed in a full-body cast, and suffered from pain for the rest of her life.\nIt was during this long recovery that she began to paint seriously. Her mother, who had a special easel made so that she could work lying down, also placed a mirror above the bed. As a result, Kahlo became her own main subject. Of her roughly 200 paintings, around 55 are self-portraits. \"I paint myself because I am so often alone,\" she once said, \"and because I am the subject I know best.\"\nIn 1929, she married the famous muralist Diego Rivera, who was twenty years older. Their relationship was passionate but difficult: they divorced in 1939 and remarried the following year. Kahlo's paintings, which often combine Mexican folk art with surreal and symbolic images, explore pain, identity, love and the female body with unusual honesty.\nDuring her lifetime, Kahlo was better known as Rivera's wife than as an artist. She had only one solo exhibition in Mexico, in 1953, a year before she died. She arrived in an ambulance and received visitors from her bed, which had been carried into the gallery. Since the 1970s, her reputation has grown enormously, and in 2021 one of her self-portraits sold for almost 35 million dollars, a record for a Latin American artist.",
  perguntas=[
   ["Where was Frida Kahlo born?", "in Coyoacán", ["in Coyoacán", "in Germany", "in New York"]],
   ["What happened to her at eighteen?", "She was badly injured in a bus accident.", ["She was badly injured in a bus accident.", "She caught polio.", "She married Diego Rivera."]],
   ["Why did she paint so many self-portraits?", "She was often alone and knew herself best.", ["She was often alone and knew herself best.", "Her teacher asked her to.", "She couldn't afford models."]],
   ["How did her relationship with Rivera develop?", "They married, divorced and remarried.", ["They married, divorced and remarried.", "They never married.", "They were together happily for 50 years."]],
   ["What happened in 2021?", "One of her self-portraits sold for almost 35 million dollars.", ["One of her self-portraits sold for almost 35 million dollars.", "She had her first exhibition.", "Her house was destroyed."]],
  ],
  glossario=[["descent", "ascendência", "ascendencia", "family origin"], ["polio", "poliomielite", "polio", "a disease that can cause paralysis"], ["spine", "coluna vertebral", "columna vertebral", "the bones down the middle of your back"], ["easel", "cavalete", "caballete", "a stand that holds a painting"], ["solo exhibition", "exposição individual", "exposición individual", "an exhibition of one artist's work"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva uma pequena biografia (cerca de 140 palavras) de um artista, músico ou escritor que você admira. Use pelo menos três orações explicativas (com vírgulas), duas restritivas e duas vezes whose.",
   es="Escribe una breve biografía (unas 140 palabras) de un artista, músico o escritor que admires. Usa al menos tres oraciones explicativas (con comas), dos especificativas y dos veces whose.",
   en="Write a short biography (about 140 words) of an artist, musician or writer you admire. Use at least three non-defining relative clauses (with commas), two defining ones and whose twice."),
  min=130, usar=["whose", ", who", ", which", "that", "who"],
  modelo="Tarsila do Amaral, whose painting Abaporu is one of the most famous in Latin America, was born in 1886 on a coffee farm in São Paulo.\nShe studied art in Paris, where she met many of the artists who were changing modern painting. Her teacher Fernand Léger, who encouraged her to find her own style, had a strong influence on her work.\nBack in Brazil, she painted Abaporu in 1928 as a birthday present for her husband, the writer Oswald de Andrade. The painting, which shows a huge figure with enormous feet, inspired the \"Anthropophagic Movement\", whose idea was that Brazil should \"eat\" foreign culture and transform it into something new.\nToday, the works that she painted in the 1920s are worth millions. She's an artist that every Brazilian student learns about at school, and I've loved her colours since I was a child.",
  dicas=dict(pt="…, whose painting… is one of the most famous…, was born in… · She studied… in…, where she met many of the artists who… · Her teacher…, who encouraged her to…, had… · The painting, which shows…, inspired…, whose idea was that… · Today, the works that she painted… are… · She's an artist that…", es="…, whose painting… is one of the most famous…, was born in… · She studied… in…, where she met many of the artists who… · Her teacher…, who encouraged her to…, had… · The painting, which shows…, inspired…, whose idea was that… · Today, the works that she painted… are… · She's an artist that…", en="…, whose painting… is one of the most famous…, was born in… · She studied… in…, where she met many of the artists who… · Her teacher…, who encouraged her to…, had… · The painting, which shows…, inspired…, whose idea was that… · Today, the works that she painted… are… · She's an artist that…"),
 ),
 ex=[
  ["This is a ___ by Frida Kahlo.", "self-portrait", ["self-portrait", "selfie-portrait", "portrait self"]],
  ["Frida Kahlo, ___ paintings are world-famous, suffered great pain.", "whose", ["whose", "who's", "which"]],
  ["Her paintings are ___ the most famous in the world.", "among", ["among", "between", "amongst of"]],
  ["She ___ great pain.", "suffered", ["suffered", "suffering", "offered"]],
  ["She was in a bus accident, ___ left her badly injured.", "which", ["which", "that", "what"]],
  ["Her mother, ___ wanted to help her, put a mirror above her bed.", "who", ["who", "that", "which"]],
  ["She put a ___ above her bed.", "mirror", ["mirror", "minor", "murmur"]],
  ["That's Diego Rivera, the Mexican ___ she married twice.", "muralist", ["muralist", "moralist", "murderer"]],
  ["I'd like a ___ of the painting that has the monkeys in it.", "print", ["print", "prince", "paint of"]],
  ["The painting ___ has the monkeys in it.", "that", ["that", "who", "whose"]],
  ["My sister, ___ an artist, will love it.", "who's", ["who's", "whose", "which is"]],
  ["Artists whose lives ___ their work.", "inspired", ["inspired", "inspiring", "expired"]],
 ],
 ex2=[
  ["Picasso, ___ was born in Málaga, lived most of his life in France.", "who", ["who", "that", "which"]],
  ["The museum, ___ opened in 1997, attracts a million visitors a year.", "which", ["which", "that", "what"]],
  ["I met a man ___ brother plays in a famous band.", "whose", ["whose", "who", "who's"]],
  ["The book ___ I'm reading is about Van Gogh.", "that", ["that", "who", "what"]],
  ["My father, ___ is a painter, taught me to draw.", "who", ["who", "that", "whose"]],
  ["Is this the gallery ___ you told me about?", "that", ["that", "who", "where of"]],
  ["The artist, ___ work was rejected by critics, became famous after his death.", "whose", ["whose", "who", "which"]],
  ["The concert, ___ lasted three hours, was amazing.", "which", ["which", "that", "who"]],
 ],
 falar=[
  ["This is a self-portrait by Frida Kahlo, whose paintings are now among the most famous in the world.", "Este é um autorretrato de Frida Kahlo, cujas pinturas estão hoje entre as mais famosas do mundo.", "Este es un autorretrato de Frida Kahlo, cuyos cuadros están hoy entre los más famosos del mundo."],
  ["She looks so serious. Was she unhappy?", "Ela parece tão séria. Ela era infeliz?", "Parece muy seria. ¿Era infeliz?"],
  ["At eighteen, she was in a bus accident, which left her badly injured.", "Aos dezoito anos, ela sofreu um acidente de ônibus, que a deixou gravemente ferida.", "A los dieciocho años tuvo un accidente de autobús, que la dejó gravemente herida."],
  ["Her mother, who wanted to help her, put a mirror above her bed.", "A mãe dela, que queria ajudá-la, colocou um espelho acima da cama.", "Su madre, que quería ayudarla, le puso un espejo encima de la cama."],
  ["That's Diego Rivera, the Mexican muralist she married twice.", "É Diego Rivera, o muralista mexicano com quem ela se casou duas vezes.", "Es Diego Rivera, el muralista mexicano con el que se casó dos veces."],
  ["Twice? That's a story I'd like to hear!", "Duas vezes? Essa é uma história que eu gostaria de ouvir!", "¿Dos veces? ¡Esa historia me gustaría oírla!"],
  ["I'd like a print of the painting that has the monkeys in it.", "Eu gostaria de uma reprodução da pintura que tem os macacos.", "Quería una lámina del cuadro en el que salen los monos."],
  ["The one that's on the poster by the door?", "Aquela que está no pôster perto da porta?", "¿El que está en el póster de la puerta?"],
  ["My sister, who's an artist, will love it.", "A minha irmã, que é artista, vai adorar.", "A mi hermana, que es artista, le va a encantar."],
  ["We also have a book about artists whose lives inspired their work.", "Também temos um livro sobre artistas cujas vidas inspiraram as suas obras.", "También tenemos un libro sobre artistas cuyas vidas inspiraron su obra."],
 ],
 trans=[
  ["neg", "Her mother wanted to help her.", ["Her mother didn't want to help her.", "Her mother did not want to help her."]],
  ["perg", "She married Diego Rivera twice.", ["Did she marry Diego Rivera twice?"]],
  ["sujeito", "My sister, who's an artist, will love it.", ["My brother, who's an artist, will love it."], "My brother"],
  ["corrigir", "Frida Kahlo, who's paintings are famous, was Mexican.", ["Frida Kahlo, whose paintings are famous, was Mexican."]],
  ["corrigir", "The accident, that happened in 1925, changed her life.", ["The accident, which happened in 1925, changed her life."]],
  ["corrigir", "Her mother, she wanted to help her, put a mirror above the bed.", ["Her mother, who wanted to help her, put a mirror above the bed."]],
  ["corrigir", "I like the painting who has monkeys in it.", ["I like the painting that has monkeys in it.", "I like the painting which has monkeys in it."]],
  ["completar", "(…cujas pinturas…) …___ paintings…", ["whose"]],
  ["completar", "(…um autorretrato…) …a ___…", ["self-portrait"]],
  ["completar", "(…um espelho…) …a ___…", ["mirror"]],
 ],
))

L.append(dict(
 id=942, tit="The gallery in which the painting hangs — the artist to whom it belonged", pt="Preposição + whom / which (formal: the gallery in which…, the artist to whom…) × preposição no final (informal: the gallery it hangs in, the artist it belonged to)", es="Preposición + whom / which (formal: the gallery in which…, the artist to whom…) × preposición al final (informal: the gallery it hangs in, the artist it belonged to)", en="Preposition + whom / which (formal: the gallery in which…, the artist to whom…) vs preposition at the end (informal: the gallery it hangs in, the artist it belonged to)",
 cenas=[dict(pt="A palestra no museu", es="La conferencia en el museo", en="The museum talk"), dict(pt="Depois da palestra", es="Después de la conferencia", en="After the talk")],
 dlg=[
  ["Curator", "Good evening. The room in which you are sitting was once the private library of the palace.", "Boa noite. A sala na qual vocês estão sentados foi antes a biblioteca particular do palácio.", "Buenas noches. La sala en la que están sentados fue en su día la biblioteca privada del palacio."],
  ["Curator", "Tonight I'll talk about Las Meninas, the painting for which Velázquez is best known.", "Hoje vou falar sobre As Meninas, a pintura pela qual Velázquez é mais conhecido.", "Esta noche hablaré de Las Meninas, el cuadro por el que Velázquez es más conocido."],
  ["Curator", "The princess, to whom everyone in the painting is paying attention, was only five years old.", "A princesa, a quem todos na pintura estão dando atenção, tinha só cinco anos.", "La infanta, a quien todos los personajes del cuadro prestan atención, solo tenía cinco años."],
  ["Visitor", "And who are the people in the mirror at the back?", "E quem são as pessoas no espelho ao fundo?", "¿Y quiénes son las figuras del espejo del fondo?"],
  ["Curator", "The king and queen, for whom Velázquez was painting. That's one of the puzzles with which experts still argue.", "O rei e a rainha, para quem Velázquez estava pintando. Esse é um dos enigmas com os quais os especialistas ainda discutem.", "El rey y la reina, para quienes estaba pintando Velázquez. Es uno de los enigmas sobre los que los expertos siguen discutiendo."],
  ["Visitor", "Is the man in the doorway important?", "O homem na porta é importante?", "¿Es importante el hombre de la puerta?"],
  ["Curator", "Very. He was the queen's chamberlain, a man about whom we know surprisingly little.", "Muito. Ele era o camareiro da rainha, um homem sobre quem sabemos surpreendentemente pouco.", "Mucho. Era el aposentador de la reina, un hombre del que sabemos sorprendentemente poco."],
  ["Visitor", "Fascinating. Thank you.", "Fascinante. Obrigado.", "Fascinante. Gracias."],
 ],
 cena2=[
  ["Sam", "That was great. Is that the painting you were telling me about?", "Foi ótimo. É essa a pintura de que você estava me falando?", "Ha estado genial. ¿Es ese el cuadro del que me hablabas?"],
  ["Ana", "Yes! It's the one I wrote my final project on.", "É! É aquela sobre a qual eu escrevi o meu trabalho de conclusão.", "¡Sí! Es el cuadro sobre el que hice el trabajo de fin de carrera."],
  ["Sam", "And the curator — is she the woman you studied with?", "E a curadora — é a mulher com quem você estudou?", "¿Y la conservadora es la mujer con la que estudiaste?"],
  ["Ana", "No, but she's someone I've always looked up to.", "Não, mas ela é alguém que eu sempre admirei.", "No, pero es alguien a quien siempre he admirado."],
 ],
 voc=[
  ["curator", "curador", "conservador, comisario", "a person who manages a museum collection"],
  ["in which", "no qual, em que", "en el que", "where (formal)"],
  ["palace", "palácio", "palacio", "a large house for a king or queen"],
  ["for which", "pelo qual", "por el que", "because of which (formal)"],
  ["be best known for", "ser mais conhecido por", "ser más conocido por", "be most famous for"],
  ["princess", "princesa", "infanta, princesa", "a king's daughter"],
  ["to whom", "a quem", "a quien", "to the person (formal)"],
  ["pay attention to", "prestar atenção a", "prestar atención a", "watch or listen carefully"],
  ["for whom", "para quem", "para quien", "for the person (formal)"],
  ["puzzle", "enigma, quebra-cabeça", "enigma", "a mystery that is difficult to understand"],
  ["argue about", "discutir sobre", "discutir sobre", "disagree about"],
  ["doorway", "porta, vão da porta", "puerta, umbral", "the space where a door opens"],
  ["chamberlain", "camareiro", "aposentador, chambelán", "an official who managed a royal household"],
  ["about whom", "sobre quem", "del que, sobre quien", "about the person (formal)"],
  ["final project", "trabalho de conclusão", "trabajo de fin de carrera", "the last big project at university"],
  ["look up to", "admirar, respeitar", "admirar", "respect and admire"],
 ],
 gram=dict(
  pt="<b>Formal: preposição + whom / which</b><br>• <i>the room <b>in which</b> you are sitting · the painting <b>for which</b> he is known</i><br>• <i>the princess, <b>to whom</b> everyone is paying attention · a man <b>about whom</b> we know little</i><br>• Depois de preposição: ✘ <i>who</i> · ✘ <i>that</i>" + HR +
     "<b>Informal: preposição no final</b><br>• <i>the painting (that) you were telling me <b>about</b> · the woman (who) you studied <b>with</b> · someone I've looked up <b>to</b></i><br>• O pronome geralmente é omitido" + HR +
     "<b>Compare</b><br>• Formal: <i>the artist <b>with whom</b> she worked</i><br>• Informal: <i>the artist she worked <b>with</b></i><br>• ✘ <i>the artist with who she worked</i> · ✘ <i>the artist with that she worked</i>" + HR +
     "<b>Verbos frasais: preposição fica junto ao verbo</b><br>• ✔ <i>someone I've always <b>looked up to</b></i> · ✘ <i>someone up to whom I've looked</i>",
  es="<b>Formal: preposición + whom / which</b><br>• <i>the room <b>in which</b> you are sitting · the painting <b>for which</b> he is known</i><br>• <i>the princess, <b>to whom</b> everyone is paying attention · a man <b>about whom</b> we know little</i><br>• Tras preposición: ✘ <i>who</i> · ✘ <i>that</i>" + HR +
     "<b>Informal: preposición al final</b><br>• <i>the painting (that) you were telling me <b>about</b> · the woman (who) you studied <b>with</b> · someone I've looked up <b>to</b></i><br>• El pronombre suele omitirse" + HR +
     "<b>Compara</b><br>• Formal: <i>the artist <b>with whom</b> she worked</i><br>• Informal: <i>the artist she worked <b>with</b></i><br>• ✘ <i>the artist with who she worked</i> · ✘ <i>the artist with that she worked</i>" + HR +
     "<b>Phrasal verbs: la preposición se queda con el verbo</b><br>• ✔ <i>someone I've always <b>looked up to</b></i> · ✘ <i>someone up to whom I've looked</i>",
  en="Formal: <i>preposition + whom / which</i> (✘ <i>who / that</i>)" + HR +
     "Informal: preposition at the end, pronoun omitted" + HR +
     "<i>with whom she worked</i> = <i>she worked with</i>" + HR +
     "Phrasal verbs keep their particle",
 ),
 leitura=dict(
  tit="Las Meninas: the painting that looks back at you",
  texto="Las Meninas, painted by Diego Velázquez in 1656, is one of the most analysed paintings in the history of Western art. It hangs in the Prado Museum in Madrid, the gallery to which it has belonged since the museum opened in 1819, and it attracts crowds every day.\nAt first sight, the scene seems simple. In a large room in the royal palace, the five-year-old princess Margarita stands in the centre, surrounded by her maids of honour — the \"meninas\" from which the painting takes its name. Around them are a dwarf, a child playing with a dog, a chaperone and a bodyguard. On the left, Velázquez himself stands in front of an enormous canvas, brush in hand, looking directly out at us.\nBut who is he painting? On the back wall hangs a mirror in which we can see the faces of King Philip IV and Queen Mariana. Most experts believe this suggests that the king and queen are standing exactly where we, the viewers, are standing. In other words, we see the scene from the position of the people for whom it was being painted. The canvas on which Velázquez is working may show them — but we can never see it.\nThis clever game with perspective has fascinated artists and philosophers for centuries. The French philosopher Michel Foucault wrote a famous essay on it, and Pablo Picasso, who greatly admired Velázquez, painted 58 versions of Las Meninas in 1957, in a series of works now kept in the Museu Picasso in Barcelona.\nThe painting also tells us something about Velázquez's ambitions. By including himself in a royal scene, wearing the red cross of the noble Order of Santiago — which, according to tradition, was added after he received the honour in 1659 — he was claiming a status that painters at the time rarely had. Velázquez was not just a craftsman, the painting seems to say, but an artist with whom kings shared their private world.",
  perguntas=[
   ["Where does Las Meninas hang?", "in the Prado Museum in Madrid", ["in the Prado Museum in Madrid", "in the Louvre", "in Barcelona"]],
   ["Who stands in the centre of the painting?", "the princess Margarita", ["the princess Margarita", "the king", "Velázquez"]],
   ["What can we see in the mirror on the back wall?", "the king and queen", ["the king and queen", "Velázquez's face", "nothing"]],
   ["How many versions of Las Meninas did Picasso paint?", "58", ["58", "5", "1957"]],
   ["What was Velázquez claiming by including himself in the painting?", "a higher status as an artist", ["a higher status as an artist", "that he was a king", "that he didn't like painting"]],
  ],
  glossario=[["maid of honour", "dama de companhia", "menina, dama de honor", "a young woman who serves a princess"], ["dwarf", "anão", "enano", "a very short person"], ["chaperone", "acompanhante, dama de companhia", "dama de compañía", "an adult who supervises young women"], ["canvas", "tela", "lienzo", "the material artists paint on"], ["craftsman", "artesão", "artesano", "a skilled worker who makes things by hand"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Descreva uma obra de arte, um museu ou um prédio que você conhece (cerca de 140 palavras), num estilo formal, como um guia de museu. Use pelo menos cinco orações com preposição + whom / which (in which, for which, to whom, by whom, with which…) e, no final, reescreva duas delas num estilo informal (preposição no final).",
   es="Describe una obra de arte, un museo o un edificio que conozcas (unas 140 palabras), con un estilo formal, como un guía de museo. Usa al menos cinco oraciones con preposición + whom / which (in which, for which, to whom, by whom, with which…) y, al final, reescribe dos de ellas en estilo informal (preposición al final).",
   en="Describe a work of art, a museum or a building you know (about 140 words) in a formal style, like a museum guide. Use at least five clauses with preposition + whom / which (in which, for which, to whom, by whom, with which…) and, at the end, rewrite two of them in an informal style (preposition at the end)."),
  min=130, usar=["in which", "for which", "to whom", "by whom", "with which", "about"],
  modelo="The Museum of Fine Arts of Navarre, in which some of the region's greatest treasures are kept, is located in a sixteenth-century hospital in the old town of Pamplona.\nThe building, for which the city paid an enormous sum in the 1950s, was carefully restored and opened as a museum in 1956. Its collection includes Roman mosaics, Gothic paintings and a portrait by Goya, to whom the museum dedicates a special room.\nThe most impressive space is the old chapel, in which concerts are sometimes held. Many of the local artists by whom the modern works were painted are still alive today.\nThe skill with which the medieval painters used colour is remarkable.\nIn simpler words: the chapel is a place concerts are held in, and Goya is the painter the special room is dedicated to. It's a museum I'd recommend to anyone visiting Pamplona — and one I always tell my friends about.",
  dicas=dict(pt="The Museum of…, in which… are kept, is located in… · The building, for which…, was… · Its collection includes…, to whom the museum dedicates… · The most impressive space is…, in which… · Many of the… by whom… were painted are… · The skill with which… is remarkable · In simpler words: … is a place… are held in, and… is the painter… is dedicated to · It's a museum… — and one I always tell my friends about", es="The Museum of…, in which… are kept, is located in… · The building, for which…, was… · Its collection includes…, to whom the museum dedicates… · The most impressive space is…, in which… · Many of the… by whom… were painted are… · The skill with which… is remarkable · In simpler words: … is a place… are held in, and… is the painter… is dedicated to · It's a museum… — and one I always tell my friends about", en="The Museum of…, in which… are kept, is located in… · The building, for which…, was… · Its collection includes…, to whom the museum dedicates… · The most impressive space is…, in which… · Many of the… by whom… were painted are… · The skill with which… is remarkable · In simpler words: … is a place… are held in, and… is the painter… is dedicated to · It's a museum… — and one I always tell my friends about"),
 ),
 ex=[
  ["The room in ___ you are sitting was once a library.", "which", ["which", "that", "who"]],
  ["It was the private library of the ___.", "palace", ["palace", "place", "palette"]],
  ["The painting for ___ Velázquez is best known.", "which", ["which", "that", "whom"]],
  ["The princess, to ___ everyone is paying attention, was five.", "whom", ["whom", "who", "which"]],
  ["Everyone is paying ___ to the princess.", "attention", ["attention", "attendance", "intention"]],
  ["The king and queen, for ___ Velázquez was painting.", "whom", ["whom", "who", "that"]],
  ["One of the ___ with which experts still argue.", "puzzles", ["puzzles", "puddles", "pebbles"]],
  ["The man in the ___ is important.", "doorway", ["doorway", "doorstep of", "door's way"]],
  ["A man about ___ we know surprisingly little.", "whom", ["whom", "who", "which"]],
  ["Is that the painting you were telling me ___?", "about", ["about", "of", "on of"]],
  ["Is she the woman you studied ___?", "with", ["with", "to", "by"]],
  ["She's someone I've always looked up ___.", "to", ["to", "at", "for"]],
 ],
 ex2=[
  ["The person to ___ I spoke was very helpful.", "whom", ["whom", "who", "that"]],
  ["The house in ___ Picasso was born is now a museum.", "which", ["which", "that", "where of"]],
  ["Is this the book you were looking ___?", "for", ["for", "after of", "at of"]],
  ["The colleague with ___ I share an office is from Peru.", "whom", ["whom", "who", "that"]],
  ["That's the song I was telling you ___!", "about", ["about", "of", "for"]],
  ["The award, for ___ she had waited ten years, finally arrived.", "which", ["which", "that", "whom"]],
  ["The friends I travelled ___ were all artists.", "with", ["with", "to", "for"]],
  ["The teacher about ___ I wrote my essay died last year.", "whom", ["whom", "who", "which"]],
 ],
 falar=[
  ["The room in which you are sitting was once the private library of the palace.", "A sala na qual vocês estão sentados foi antes a biblioteca particular do palácio.", "La sala en la que están sentados fue en su día la biblioteca privada del palacio."],
  ["Tonight I'll talk about Las Meninas, the painting for which Velázquez is best known.", "Hoje vou falar sobre As Meninas, a pintura pela qual Velázquez é mais conhecido.", "Esta noche hablaré de Las Meninas, el cuadro por el que Velázquez es más conocido."],
  ["The princess, to whom everyone in the painting is paying attention, was only five years old.", "A princesa, a quem todos na pintura estão dando atenção, tinha só cinco anos.", "La infanta, a quien todos los personajes del cuadro prestan atención, solo tenía cinco años."],
  ["And who are the people in the mirror at the back?", "E quem são as pessoas no espelho ao fundo?", "¿Y quiénes son las figuras del espejo del fondo?"],
  ["The king and queen, for whom Velázquez was painting.", "O rei e a rainha, para quem Velázquez estava pintando.", "El rey y la reina, para quienes estaba pintando Velázquez."],
  ["He was the queen's chamberlain, a man about whom we know surprisingly little.", "Ele era o camareiro da rainha, um homem sobre quem sabemos surpreendentemente pouco.", "Era el aposentador de la reina, un hombre del que sabemos sorprendentemente poco."],
  ["Is that the painting you were telling me about?", "É essa a pintura de que você estava me falando?", "¿Es ese el cuadro del que me hablabas?"],
  ["It's the one I wrote my final project on.", "É aquela sobre a qual eu escrevi o meu trabalho de conclusão.", "Es el cuadro sobre el que hice el trabajo de fin de carrera."],
  ["Is she the woman you studied with?", "Ela é a mulher com quem você estudou?", "¿Es la mujer con la que estudiaste?"],
  ["She's someone I've always looked up to.", "Ela é alguém que eu sempre admirei.", "Es alguien a quien siempre he admirado."],
 ],
 trans=[
  ["neg", "We know a lot about him.", ["We don't know much about him.", "We know very little about him."]],
  ["perg", "Velázquez is best known for this painting.", ["Is Velázquez best known for this painting?"]],
  ["sujeito", "She's someone I've always looked up to.", ["He's someone I've always looked up to."], "He"],
  ["corrigir", "The artist with who she worked was Spanish.", ["The artist with whom she worked was Spanish.", "The artist she worked with was Spanish."]],
  ["corrigir", "The room in that you are sitting was a library.", ["The room in which you are sitting was a library.", "The room you are sitting in was a library."]],
  ["corrigir", "That's the painting about I told you.", ["That's the painting I told you about.", "That's the painting about which I told you."]],
  ["corrigir", "She's someone up to whom I've always looked.", ["She's someone I've always looked up to."]],
  ["completar", "(…na qual vocês estão sentados…) …in ___ you are sitting…", ["which"]],
  ["completar", "(…a quem todos…) …to ___ everyone…", ["whom"]],
  ["completar", "(…um curador…) …a ___…", ["curator"]],
 ],
))

L.append(dict(
 id=943, tit="Twelve musicians, most of whom were students, played on stage", pt="Quantificador + of whom / of which (some of whom, most of which, none of whom, both of which, all of whom, one of which, many of whom) em orações explicativas", es="Cuantificador + of whom / of which (some of whom, most of which, none of whom, both of which, all of whom, one of which, many of whom) en oraciones explicativas", en="Quantifier + of whom / of which (some of whom, most of which, none of whom, both of which, all of whom, one of which, many of whom) in non-defining clauses",
 cenas=[dict(pt="O concerto", es="El concierto", en="The concert"), dict(pt="O festival de cinema", es="El festival de cine", en="The film festival")],
 dlg=[
  ["Tom", "How was the concert last night?", "Como foi o concerto ontem à noite?", "¿Qué tal el concierto de anoche?"],
  ["Eva", "Wonderful. There were twelve musicians, most of whom were music students from the conservatory.", "Maravilhoso. Havia doze músicos, a maioria dos quais eram estudantes do conservatório.", "Precioso. Había doce músicos, la mayoría de los cuales eran estudiantes del conservatorio."],
  ["Tom", "What did they play?", "O que eles tocaram?", "¿Qué tocaron?"],
  ["Eva", "Five pieces, two of which were written by a young composer from Bilbao.", "Cinco peças, duas das quais foram escritas por um jovem compositor de Bilbao.", "Cinco piezas, dos de las cuales las había escrito un joven compositor de Bilbao."],
  ["Tom", "Was it full?", "Estava cheio?", "¿Estaba lleno?"],
  ["Eva", "Completely. They'd sold four hundred tickets, all of which went in two days.", "Completamente. Eles tinham vendido quatrocentos ingressos, todos os quais esgotaram em dois dias.", "Hasta la bandera. Habían puesto a la venta cuatrocientas entradas, que se agotaron todas en dos días."],
  ["Tom", "Did you go with your colleagues?", "Você foi com os seus colegas?", "¿Fuiste con tus compañeros?"],
  ["Eva", "I invited six people from work, none of whom had ever been to a classical concert. They loved it!", "Convidei seis pessoas do trabalho, nenhuma das quais tinha ido a um concerto clássico. Elas adoraram!", "Invité a seis personas del trabajo, ninguna de las cuales había ido nunca a un concierto de clásica. ¡Les encantó!"],
 ],
 cena2=[
  ["Eva", "Are you going to the film festival next week?", "Você vai ao festival de cinema semana que vem?", "¿Vas a ir al festival de cine la semana que viene?"],
  ["Tom", "Yes. I've got tickets for three films, one of which is a documentary about street art.", "Vou. Tenho ingressos para três filmes, um dos quais é um documentário sobre arte de rua.", "Sí. Tengo entradas para tres películas, una de las cuales es un documental sobre arte urbano."],
  ["Eva", "I've heard the directors will be there, many of whom are first-time filmmakers.", "Ouvi dizer que os diretores vão estar lá, muitos dos quais são cineastas estreantes.", "He oído que estarán los directores, muchos de los cuales son debutantes."],
  ["Tom", "Great. And the two cinemas, both of which are in the old town, are walking distance from my flat.", "Ótimo. E os dois cinemas, ambos no centro histórico, ficam a uma distância que dá para ir a pé do meu apartamento.", "Genial. Y los dos cines, que están ambos en el casco antiguo, quedan a un paseo de mi piso."],
 ],
 voc=[
  ["musician", "músico", "músico", "a person who plays music"],
  ["most of whom", "a maioria dos quais", "la mayoría de los cuales", "most of these people"],
  ["conservatory", "conservatório", "conservatorio", "a school of music"],
  ["piece", "peça (musical)", "pieza", "a work of music"],
  ["two of which", "duas das quais", "dos de las cuales", "two of these things"],
  ["composer", "compositor", "compositor", "a person who writes music"],
  ["all of which", "todos os quais", "todas las cuales", "every one of these things"],
  ["sell out / go", "esgotar", "agotarse", "be sold completely"],
  ["none of whom", "nenhum dos quais", "ninguno de los cuales", "not one of these people"],
  ["classical concert", "concerto de música clássica", "concierto de clásica", "a performance of classical music"],
  ["film festival", "festival de cinema", "festival de cine", "an event where many films are shown"],
  ["one of which", "um dos quais", "uno de los cuales", "one of these things"],
  ["street art", "arte de rua", "arte urbano", "art painted on walls in public places"],
  ["many of whom", "muitos dos quais", "muchos de los cuales", "many of these people"],
  ["filmmaker", "cineasta", "cineasta", "a person who makes films"],
  ["both of which", "ambos os quais", "ambos", "the two of these things"],
 ],
 gram=dict(
  pt="<b>Quantificador + of whom</b> (pessoas)<br>• <i>twelve musicians, <b>most of whom</b> were students</i><br>• <i>six people, <b>none of whom</b> had been to a concert · directors, <b>many of whom</b> are new</i><br>• ✘ <i>most of who</i> · ✘ <i>most of them</i> (na mesma frase, sem conector)" + HR +
     "<b>Quantificador + of which</b> (coisas)<br>• <i>five pieces, <b>two of which</b> were written by… · 400 tickets, <b>all of which</b> went · two cinemas, <b>both of which</b> are in the old town</i>" + HR +
     "<b>Quantificadores comuns</b><br>• <i>all · most · many · much · some · several · a few · few · none · neither · both · each · half · one · two · the majority</i> + <i>of whom / of which</i>" + HR +
     "<b>Compare</b><br>• Com conector: <i>I invited six people, <b>but none of them</b> came.</i><br>• Relativa: <i>I invited six people, <b>none of whom</b> came.</i><br>• ✘ <i>I invited six people, none of them came.</i> (duas orações sem ligação)",
  es="<b>Cuantificador + of whom</b> (personas)<br>• <i>twelve musicians, <b>most of whom</b> were students</i><br>• <i>six people, <b>none of whom</b> had been to a concert · directors, <b>many of whom</b> are new</i><br>• ✘ <i>most of who</i> · ✘ <i>most of them</i> (en la misma frase, sin conector)" + HR +
     "<b>Cuantificador + of which</b> (cosas)<br>• <i>five pieces, <b>two of which</b> were written by… · 400 tickets, <b>all of which</b> went · two cinemas, <b>both of which</b> are in the old town</i>" + HR +
     "<b>Cuantificadores frecuentes</b><br>• <i>all · most · many · much · some · several · a few · few · none · neither · both · each · half · one · two · the majority</i> + <i>of whom / of which</i>" + HR +
     "<b>Compara</b><br>• Con conector: <i>I invited six people, <b>but none of them</b> came.</i><br>• Relativa: <i>I invited six people, <b>none of whom</b> came.</i><br>• ✘ <i>I invited six people, none of them came.</i> (dos oraciones sin enlace)",
  en="<i>most / many / none / all of whom</i> (people) · ✘ <i>of who</i>" + HR +
     "<i>two / all / both / one of which</i> (things)" + HR +
     "Common quantifiers + <i>of whom / of which</i>" + HR +
     "✘ <i>…, none of them came</i> (comma splice)",
 ),
 leitura=dict(
  tit="El Sistema: changing lives through music",
  texto="In 1975, a Venezuelan economist and musician called José Antonio Abreu gathered eleven young people in a garage in Caracas to play music together. He had a simple but ambitious idea: that playing in an orchestra could teach children discipline, teamwork and self-confidence, and help them escape poverty. That small group, none of whom could have imagined what would happen next, became the beginning of El Sistema, one of the most famous music education programmes in the world.\nOver the following decades, El Sistema grew into a national network of youth orchestras and choirs. Hundreds of thousands of children have taken part, many of whom come from poor neighbourhoods where crime and violence are common. The programme is free, and children often begin playing an instrument as young as two or three. They spend several hours a day, five or six days a week, rehearsing together.\nThe programme's most famous graduate is the conductor Gustavo Dudamel, who joined El Sistema as a child and later became music director of the Los Angeles Philharmonic. Under his direction, the Simón Bolívar Symphony Orchestra, most of whose members grew up in the programme, toured the world and performed at the BBC Proms and Carnegie Hall to great critical acclaim.\nInspired by Venezuela's success, programmes based on El Sistema have been set up in more than sixty countries, several of which, including the United Kingdom, Portugal and the United States, now have national networks.\nEl Sistema is not without its critics. Some researchers argue that its social benefits have been exaggerated, and others have raised concerns about the long hours and strict discipline. The programme has also faced difficulties because of Venezuela's economic and political crisis. Even so, for many former students, the experience of playing in an orchestra remains one of the most important things that ever happened to them.",
  perguntas=[
   ["How did El Sistema begin?", "with eleven young people in a garage in Caracas", ["with eleven young people in a garage in Caracas", "in a large concert hall", "at a university in Los Angeles"]],
   ["What did Abreu believe an orchestra could teach?", "discipline, teamwork and self-confidence", ["discipline, teamwork and self-confidence", "only reading music", "how to become famous"]],
   ["How much does the programme cost for children?", "It's free.", ["It's free.", "It's very expensive.", "It costs a small monthly fee."]],
   ["Who is Gustavo Dudamel?", "a famous conductor who grew up in El Sistema", ["a famous conductor who grew up in El Sistema", "the founder of El Sistema", "a critic of the programme"]],
   ["What is one criticism of El Sistema?", "Its social benefits may have been exaggerated.", ["Its social benefits may have been exaggerated.", "It's too short.", "It only accepts adults."]],
  ],
  glossario=[["gather", "reunir", "reunir", "bring people together"], ["choir", "coral, coro", "coro", "a group of singers"], ["rehearse", "ensaiar", "ensayar", "practise for a performance"], ["conductor", "maestro, regente", "director de orquesta", "a person who leads an orchestra"], ["critical acclaim", "aclamação da crítica", "elogio de la crítica", "praise from critics"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Descreva um evento cultural de que você participou (show, festival, exposição, peça) — cerca de 130 palavras. Use pelo menos seis orações com quantificador + of whom / of which (most of whom, some of which, none of whom, both of which, all of which, one of which…).",
   es="Describe un acontecimiento cultural al que hayas asistido (concierto, festival, exposición, obra de teatro), de unas 130 palabras. Usa al menos seis oraciones con cuantificador + of whom / of which (most of whom, some of which, none of whom, both of which, all of which, one of which…).",
   en="Describe a cultural event you went to (a concert, festival, exhibition, play) — about 130 words. Use at least six clauses with quantifier + of whom / of which (most of whom, some of which, none of whom, both of which, all of which, one of which…)."),
  min=120, usar=["most of whom", "some of which", "none of whom", "both of which", "all of which", "one of which"],
  modelo="Last summer, I went to the Jazz Festival in San Sebastián with four friends from university, none of whom had ever been to a jazz concert before.\nWe saw three concerts, one of which was on the beach at sunset. The musicians, most of whom were from New Orleans, played for almost two hours, and the crowd danced on the sand.\nThe next day we went to two indoor concerts, both of which were in the beautiful Kursaal building by the sea. The tickets, all of which we had bought months in advance, were cheaper than we expected.\nBetween concerts, we tried lots of pintxos, some of which were the best food I've eaten in Spain. My friends, all of whom now want to go back, have already started saving for next year!",
  dicas=dict(pt="Last summer, I went to… with…, none of whom had ever… · We saw three…, one of which was… · The musicians, most of whom were from…, played… · The next day we went to two…, both of which were… · The tickets, all of which we had bought…, were… · Between…, we tried…, some of which were… · My friends, all of whom now want to…, …", es="Last summer, I went to… with…, none of whom had ever… · We saw three…, one of which was… · The musicians, most of whom were from…, played… · The next day we went to two…, both of which were… · The tickets, all of which we had bought…, were… · Between…, we tried…, some of which were… · My friends, all of whom now want to…, …", en="Last summer, I went to… with…, none of whom had ever… · We saw three…, one of which was… · The musicians, most of whom were from…, played… · The next day we went to two…, both of which were… · The tickets, all of which we had bought…, were… · Between…, we tried…, some of which were… · My friends, all of whom now want to…, …"),
 ),
 ex=[
  ["There were twelve ___.", "musicians", ["musicians", "musicals", "magicians"]],
  ["Twelve musicians, most of ___ were students.", "whom", ["whom", "who", "which"]],
  ["…from the ___.", "conservatory", ["conservatory", "conversation", "observatory"]],
  ["Five pieces, two of ___ were written by a young composer.", "which", ["which", "whom", "them"]],
  ["…a young ___ from Bilbao.", "composer", ["composer", "composter", "compositor of"]],
  ["They'd sold four hundred tickets, all of which ___ in two days.", "went", ["went", "gone", "goes"]],
  ["I invited six people, ___ of whom had ever been to a concert.", "none", ["none", "neither", "no"]],
  ["Are you going to the film ___ next week?", "festival", ["festival", "festive", "festivity"]],
  ["Three films, one of which is a ___ about street art.", "documentary", ["documentary", "document", "documentation"]],
  ["…a documentary about ___ art.", "street", ["street", "road", "city of"]],
  ["The directors, many of whom are first-time ___.", "filmmakers", ["filmmakers", "film-making", "filmed"]],
  ["The two cinemas, ___ of which are in the old town.", "both", ["both", "all", "each"]],
 ],
 ex2=[
  ["She has three brothers, all of ___ are doctors.", "whom", ["whom", "who", "them"]],
  ["I bought ten books, ___ of which I've read.", "half", ["half", "halves", "a half"]],
  ["We met many artists, some of ___ were very famous.", "whom", ["whom", "who", "them"]],
  ["He wrote four novels, the first of ___ became a film.", "which", ["which", "whom", "that"]],
  ["The team has two coaches, ___ of whom speaks English. (not one)", "neither", ["neither", "none", "both"]],
  ["There were 200 applicants, the majority of ___ were women.", "whom", ["whom", "who", "which"]],
  ["The museum has 5,000 paintings, ___ of which are on display. (only some)", "a few", ["a few", "few of", "much"]],
  ["I sent three emails, none of ___ were answered.", "which", ["which", "whom", "them"]],
 ],
 falar=[
  ["There were twelve musicians, most of whom were music students from the conservatory.", "Havia doze músicos, a maioria dos quais eram estudantes do conservatório.", "Había doce músicos, la mayoría de los cuales eran estudiantes del conservatorio."],
  ["Five pieces, two of which were written by a young composer from Bilbao.", "Cinco peças, duas das quais foram escritas por um jovem compositor de Bilbao.", "Cinco piezas, dos de las cuales las había escrito un joven compositor de Bilbao."],
  ["They'd sold four hundred tickets, all of which went in two days.", "Eles tinham vendido quatrocentos ingressos, todos os quais esgotaram em dois dias.", "Habían puesto a la venta cuatrocientas entradas, que se agotaron todas en dos días."],
  ["Did you go with your colleagues?", "Você foi com os seus colegas?", "¿Fuiste con tus compañeros?"],
  ["I invited six people from work, none of whom had ever been to a classical concert.", "Convidei seis pessoas do trabalho, nenhuma das quais tinha ido a um concerto clássico.", "Invité a seis personas del trabajo, ninguna de las cuales había ido nunca a un concierto de clásica."],
  ["Are you going to the film festival next week?", "Você vai ao festival de cinema semana que vem?", "¿Vas a ir al festival de cine la semana que viene?"],
  ["I've got tickets for three films, one of which is a documentary about street art.", "Tenho ingressos para três filmes, um dos quais é um documentário sobre arte de rua.", "Tengo entradas para tres películas, una de las cuales es un documental sobre arte urbano."],
  ["The directors will be there, many of whom are first-time filmmakers.", "Os diretores vão estar lá, muitos dos quais são cineastas estreantes.", "Estarán los directores, muchos de los cuales son debutantes."],
  ["The two cinemas, both of which are in the old town, are walking distance from my flat.", "Os dois cinemas, ambos no centro histórico, ficam a uma distância que dá para ir a pé do meu apartamento.", "Los dos cines, que están ambos en el casco antiguo, quedan a un paseo de mi piso."],
  ["They loved it!", "Elas adoraram!", "¡Les encantó!"],
 ],
 trans=[
  ["neg", "Some of my colleagues had been to a classical concert.", ["None of my colleagues had been to a classical concert."]],
  ["perg", "You've got tickets for three films.", ["Have you got tickets for three films?"]],
  ["sujeito", "I invited six people, none of whom had been to a concert.", ["We invited six people, none of whom had been to a concert."], "We"],
  ["corrigir", "Twelve musicians, most of who were students, played.", ["Twelve musicians, most of whom were students, played."]],
  ["corrigir", "I invited six people, none of them had been to a concert.", ["I invited six people, none of whom had been to a concert.", "I invited six people, but none of them had been to a concert."]],
  ["corrigir", "Five pieces, two of whom were new, were played.", ["Five pieces, two of which were new, were played."]],
  ["corrigir", "Two cinemas, both of them are in the old town.", ["Two cinemas, both of which are in the old town."]],
  ["completar", "(…a maioria dos quais…) …most of ___…", ["whom"]],
  ["completar", "(…um compositor…) …a ___…", ["composer"]],
  ["completar", "(…um documentário…) …a ___…", ["documentary"]],
 ],
))

L.append(dict(
 id=944, tit="The singer cancelled, which disappointed everyone — but what surprised me was the replacement", pt="Which referindo-se à oração inteira (…, which annoyed everyone) e what = the thing(s) that (What I loved was…; I didn't understand what she meant)", es="Which referido a toda la oración (…, which annoyed everyone) y what = lo que (What I loved was…; I didn't understand what she meant)", en="Which referring to a whole clause (…, which annoyed everyone) and what = the thing(s) that (What I loved was…; I didn't understand what she meant)",
 cenas=[dict(pt="O show cancelado", es="El concierto cancelado", en="The cancelled show"), dict(pt="O substituto", es="El sustituto", en="The replacement")],
 dlg=[
  ["Max", "Did you hear? The singer cancelled the concert an hour before it started, which made everyone furious.", "Você soube? O cantor cancelou o show uma hora antes de começar, o que deixou todo mundo furioso.", "¿Te has enterado? El cantante canceló el concierto una hora antes de empezar, lo que puso a todo el mundo furioso."],
  ["Joy", "Really? Why?", "Sério? Por quê?", "¿En serio? ¿Por qué?"],
  ["Max", "He said he had a sore throat, which might be true — but nobody believed him.", "Ele disse que estava com dor de garganta, o que pode ser verdade — mas ninguém acreditou.", "Dijo que le dolía la garganta, lo cual puede que sea verdad, pero nadie le creyó."],
  ["Joy", "Did they give people their money back?", "Devolveram o dinheiro do pessoal?", "¿Devolvieron el dinero a la gente?"],
  ["Max", "Yes, which was the least they could do. But what really surprised me was the replacement.", "Sim, o que era o mínimo que podiam fazer. Mas o que realmente me surpreendeu foi o substituto.", "Sí, que era lo mínimo que podían hacer. Pero lo que de verdad me sorprendió fue el sustituto."],
  ["Joy", "Who was it?", "Quem era?", "¿Quién era?"],
  ["Max", "A young local band that nobody had heard of. What they did was incredible — they played for two hours.", "Uma banda local jovem que ninguém conhecia. O que eles fizeram foi incrível — tocaram por duas horas.", "Un grupo local joven del que nadie había oído hablar. Lo que hicieron fue increíble: tocaron dos horas."],
  ["Joy", "That's what I love about live music — you never know what's going to happen!", "É isso que eu adoro na música ao vivo — você nunca sabe o que vai acontecer!", "¡Eso es lo que me encanta de la música en directo: nunca sabes lo que va a pasar!"],
 ],
 cena2=[
  ["Joy", "Did you talk to the band afterwards?", "Você falou com a banda depois?", "¿Hablaste con el grupo después?"],
  ["Max", "Yes. The singer told me they'd only had forty minutes to prepare, which is amazing.", "Sim. A vocalista me disse que eles só tiveram quarenta minutos para se preparar, o que é incrível.", "Sí. La cantante me dijo que solo habían tenido cuarenta minutos para prepararse, lo cual es increíble."],
  ["Joy", "What did she say about the cancellation?", "O que ela disse sobre o cancelamento?", "¿Qué dijo de la cancelación?"],
  ["Max", "She said what happened to the other singer wasn't their business. What mattered was the audience.", "Ela disse que o que aconteceu com o outro cantor não era da conta deles. O que importava era o público.", "Dijo que lo que le pasara al otro cantante no era asunto suyo. Lo que importaba era el público."],
 ],
 voc=[
  ["cancel", "cancelar", "cancelar", "decide that something will not happen"],
  ["which (whole clause)", "o que", "lo que, lo cual", "and this"],
  ["furious", "furioso", "furioso", "very angry"],
  ["sore throat", "dor de garganta", "dolor de garganta", "pain in your throat"],
  ["believe", "acreditar", "creer", "think something is true"],
  ["give money back", "devolver o dinheiro", "devolver el dinero", "refund"],
  ["the least they could do", "o mínimo que podiam fazer", "lo mínimo que podían hacer", "the smallest acceptable thing"],
  ["what (= the thing that)", "o que", "lo que", "the thing which"],
  ["replacement", "substituto", "sustituto", "someone or something that takes the place of another"],
  ["local band", "banda local", "grupo local", "a music group from the area"],
  ["heard of", "ouvido falar de", "oído hablar de", "known about"],
  ["live music", "música ao vivo", "música en directo", "music performed in front of an audience"],
  ["afterwards", "depois", "después", "later"],
  ["cancellation", "cancelamento", "cancelación", "the act of cancelling"],
  ["none of their business", "não é da conta deles", "no es asunto suyo", "not something they should be involved in"],
  ["audience", "público, plateia", "público", "the people watching a performance"],
 ],
 gram=dict(
  pt="<b>, which</b> = e isso (refere-se à frase inteira)<br>• <i>The singer cancelled, <b>which</b> made everyone furious.</i><br>• <i>They gave the money back, <b>which</b> was the least they could do.</i><br>• Sempre com vírgula · ✘ <i>, what made everyone furious</i> · ✘ <i>, that made…</i>" + HR +
     "<b>what</b> = the thing(s) that (sem antecedente)<br>• <i><b>What</b> surprised me was the replacement.</i> · <i>You never know <b>what</b>'s going to happen.</i><br>• ✘ <i>The thing what I loved</i> → ✔ <i>The thing <b>that</b> I loved / <b>What</b> I loved</i>" + HR +
     "<b>what × which × that</b><br>• Com antecedente (substantivo antes): <i>the band <b>that</b> played</i><br>• Sem antecedente: <i><b>what</b> they played</i><br>• Frase inteira: <i>…, <b>which</b> surprised me</i>" + HR +
     "<b>Expressões úteis</b><br>• <i>That's what I love about… · What matters is… · What I mean is… · …, which is amazing / a shame / why…</i>",
  es="<b>, which</b> = lo que, lo cual (se refiere a toda la frase)<br>• <i>The singer cancelled, <b>which</b> made everyone furious.</i><br>• <i>They gave the money back, <b>which</b> was the least they could do.</i><br>• Siempre con coma · ✘ <i>, what made everyone furious</i> · ✘ <i>, that made…</i>" + HR +
     "<b>what</b> = lo que (sin antecedente)<br>• <i><b>What</b> surprised me was the replacement.</i> · <i>You never know <b>what</b>'s going to happen.</i><br>• ✘ <i>The thing what I loved</i> → ✔ <i>The thing <b>that</b> I loved / <b>What</b> I loved</i>" + HR +
     "<b>what × which × that</b><br>• Con antecedente (sustantivo delante): <i>the band <b>that</b> played</i><br>• Sin antecedente: <i><b>what</b> they played</i><br>• Toda la frase: <i>…, <b>which</b> surprised me</i>" + HR +
     "<b>Expresiones útiles</b><br>• <i>That's what I love about… · What matters is… · What I mean is… · …, which is amazing / a shame / why…</i>",
  en="<i>, which</i> = and this (whole clause) · ✘ <i>, what</i> · ✘ <i>, that</i>" + HR +
     "<i>what</i> = the thing that · ✘ <i>the thing what</i>" + HR +
     "<i>that</i> (antecedent) vs <i>what</i> (no antecedent) vs <i>, which</i> (whole clause)" + HR +
     "<i>That's what I love about… · What matters is…</i>",
 ),
 leitura=dict(
  tit="Busking: the world's oldest stage",
  texto="Long before concert halls, streaming platforms and talent shows, musicians performed in streets and squares for whatever coins passers-by would give them. Today, street performance — known as busking — remains one of the most democratic forms of art: anyone can do it, and anyone can watch, which is exactly what many performers love about it.\nWhat makes busking special is its unpredictability. A busker never knows who will stop, how long they will listen or what they will give. In a famous experiment in 2007, the Washington Post asked the world-class violinist Joshua Bell to play in a Washington metro station during the morning rush hour, using a violin worth several million dollars. Of the more than 1,000 people who passed by, only seven stopped to listen for more than a minute, and he earned about 32 dollars, which led to a lot of discussion about how we notice — or fail to notice — beauty in everyday life.\nMany famous musicians started their careers as buskers. Ed Sheeran played on the streets of London as a teenager, Tracy Chapman busked in Harvard Square, and the Canadian singer Justin Bieber was discovered after videos of him singing on the steps of a theatre were posted online. For them, the street was a training ground, where they learnt to win the attention of an audience that hadn't chosen to listen.\nThe rules vary enormously from city to city. In some places, buskers need a licence, which can be difficult to obtain; in others, they must audition or are only allowed in certain areas. London Underground, for example, has an official scheme in which selected performers can book spots at stations. Elsewhere, busking is almost completely unregulated, which sometimes leads to conflicts with residents and shopkeepers over noise.\nWhatever the rules, what buskers offer is something rare in modern life: an unexpected moment of art in the middle of an ordinary day.",
  perguntas=[
   ["What is busking?", "performing in streets and public places for money", ["performing in streets and public places for money", "a type of streaming platform", "a talent show"]],
   ["What did the Joshua Bell experiment show?", "Very few people stopped to listen.", ["Very few people stopped to listen.", "Everyone stopped to listen.", "He earned millions."]],
   ["How much did Joshua Bell earn?", "about 32 dollars", ["about 32 dollars", "several million dollars", "nothing"]],
   ["Which musician busked in Harvard Square?", "Tracy Chapman", ["Tracy Chapman", "Ed Sheeran", "Justin Bieber"]],
   ["What problem can unregulated busking cause?", "conflicts over noise with residents and shopkeepers", ["conflicts over noise with residents and shopkeepers", "too few musicians", "expensive tickets"]],
  ],
  glossario=[["passer-by", "transeunte", "transeúnte", "a person walking past"], ["unpredictability", "imprevisibilidade", "imprevisibilidad", "not knowing what will happen"], ["rush hour", "hora do rush", "hora punta", "the busiest time for traffic"], ["audition", "fazer teste", "hacer una prueba", "perform to be chosen"], ["unregulated", "sem regulamentação", "sin regular", "without official rules"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Conte sobre um evento (show, peça, festa, jogo) em que algo inesperado aconteceu (cerca de 130 palavras). Use pelo menos quatro vezes , which para se referir à oração inteira e pelo menos quatro vezes what (= the thing that), incluindo What I loved / What surprised me / That's what…",
   es="Cuenta un acontecimiento (concierto, obra, fiesta, partido) en el que pasó algo inesperado (unas 130 palabras). Usa al menos cuatro veces , which referido a toda la oración y al menos cuatro veces what (= lo que), incluidos What I loved / What surprised me / That's what…",
   en="Write about an event (a concert, play, party, match) where something unexpected happened (about 130 words). Use , which referring to a whole clause at least four times and what (= the thing that) at least four times, including What I loved / What surprised me / That's what…"),
  min=120, usar=[", which", "What surprised me", "What I loved", "That's what", "what"],
  modelo="Last year, I went to see a play at the Gayarre Theatre in Pamplona. Ten minutes after it started, all the lights went out, which caused a lot of nervous laughter.\nThe actors didn't know what to do at first. Then one of them took out his phone and turned on the torch, which made everyone laugh even more. Soon, half the audience was holding up their phones to light the stage, which looked really beautiful.\nWhat surprised me was how calm the actors were. They continued the whole first act like that, improvising a few jokes about the darkness, which the audience loved.\nWhat I loved most was the feeling that we were all part of the show. That's what makes live theatre special: you never know what's going to happen. It's an evening I'll never forget.",
  dicas=dict(pt="Last…, I went to see… · … minutes after it started, …, which caused… · The actors didn't know what to do at first · Then…, which made everyone… · Soon, …, which looked… · What surprised me was how… · They…, which the audience loved · What I loved most was… · That's what makes… special: you never know what's going to happen", es="Last…, I went to see… · … minutes after it started, …, which caused… · The actors didn't know what to do at first · Then…, which made everyone… · Soon, …, which looked… · What surprised me was how… · They…, which the audience loved · What I loved most was… · That's what makes… special: you never know what's going to happen", en="Last…, I went to see… · … minutes after it started, …, which caused… · The actors didn't know what to do at first · Then…, which made everyone… · Soon, …, which looked… · What surprised me was how… · They…, which the audience loved · What I loved most was… · That's what makes… special: you never know what's going to happen"),
 ),
 ex=[
  ["The singer ___ the concert an hour before it started.", "cancelled", ["cancelled", "cancel", "cancelling"]],
  ["…, ___ made everyone furious.", "which", ["which", "what", "that"]],
  ["He said he had a sore ___.", "throat", ["throat", "threat", "throne"]],
  ["…but nobody ___ him.", "believed", ["believed", "believe", "belief"]],
  ["Yes, which was the ___ they could do.", "least", ["least", "less", "last"]],
  ["___ really surprised me was the replacement.", "What", ["What", "Which", "That"]],
  ["…was the ___.", "replacement", ["replacement", "replace", "placement"]],
  ["A young local band that nobody had heard ___.", "of", ["of", "about of", "from"]],
  ["That's ___ I love about live music.", "what", ["what", "which", "that"]],
  ["You never know what's going to ___!", "happen", ["happen", "happening", "happened"]],
  ["They'd only had forty minutes to prepare, ___ is amazing.", "which", ["which", "what", "that"]],
  ["What mattered was the ___.", "audience", ["audience", "audition", "audio"]],
 ],
 ex2=[
  ["He passed all his exams, ___ surprised his teachers.", "which", ["which", "what", "that"]],
  ["___ I need now is a long holiday.", "What", ["What", "Which", "That"]],
  ["I didn't understand ___ she meant.", "what", ["what", "which", "that"]],
  ["It rained all weekend, ___ was a shame.", "which", ["which", "what", "that"]],
  ["Tell me ___ you saw.", "what", ["what", "which", "that"]],
  ["The thing ___ I loved most was the music.", "that", ["that", "what", "who"]],
  ["She arrived two hours late, ___ is why we missed the start.", "which", ["which", "what", "that"]],
  ["___ matters most is that everyone is safe.", "What", ["What", "Which", "That"]],
 ],
 falar=[
  ["The singer cancelled the concert an hour before it started, which made everyone furious.", "O cantor cancelou o show uma hora antes de começar, o que deixou todo mundo furioso.", "El cantante canceló el concierto una hora antes de empezar, lo que puso a todo el mundo furioso."],
  ["He said he had a sore throat, which might be true — but nobody believed him.", "Ele disse que estava com dor de garganta, o que pode ser verdade — mas ninguém acreditou.", "Dijo que le dolía la garganta, lo cual puede que sea verdad, pero nadie le creyó."],
  ["Did they give people their money back?", "Devolveram o dinheiro do pessoal?", "¿Devolvieron el dinero a la gente?"],
  ["Yes, which was the least they could do.", "Sim, o que era o mínimo que podiam fazer.", "Sí, que era lo mínimo que podían hacer."],
  ["But what really surprised me was the replacement.", "Mas o que realmente me surpreendeu foi o substituto.", "Pero lo que de verdad me sorprendió fue el sustituto."],
  ["A young local band that nobody had heard of.", "Uma banda local jovem que ninguém conhecia.", "Un grupo local joven del que nadie había oído hablar."],
  ["What they did was incredible — they played for two hours.", "O que eles fizeram foi incrível — tocaram por duas horas.", "Lo que hicieron fue increíble: tocaron dos horas."],
  ["That's what I love about live music — you never know what's going to happen!", "É isso que eu adoro na música ao vivo — você nunca sabe o que vai acontecer!", "¡Eso es lo que me encanta de la música en directo: nunca sabes lo que va a pasar!"],
  ["The singer told me they'd only had forty minutes to prepare, which is amazing.", "A vocalista me disse que eles só tiveram quarenta minutos para se preparar, o que é incrível.", "La cantante me dijo que solo habían tenido cuarenta minutos para prepararse, lo cual es increíble."],
  ["What mattered was the audience.", "O que importava era o público.", "Lo que importaba era el público."],
 ],
 trans=[
  ["neg", "The singer cancelled the concert.", ["The singer didn't cancel the concert.", "The singer did not cancel the concert."]],
  ["perg", "They gave people their money back.", ["Did they give people their money back?"]],
  ["sujeito", "What surprised me was the replacement.", ["What surprised us was the replacement."], "Us"],
  ["corrigir", "The singer cancelled, what made everyone furious.", ["The singer cancelled, which made everyone furious."]],
  ["corrigir", "Which surprised me was the replacement.", ["What surprised me was the replacement."]],
  ["corrigir", "That's which I love about live music.", ["That's what I love about live music."]],
  ["corrigir", "The thing what I loved was the music.", ["The thing that I loved was the music.", "What I loved was the music."]],
  ["completar", "(…o que deixou todo mundo furioso) …, ___ made everyone furious", ["which"]],
  ["completar", "(O que me surpreendeu…) ___ surprised me…", ["What"]],
  ["completar", "(…o substituto) …the ___", ["replacement"]],
 ],
))

L.append(dict(
 id=945, tit="The exhibition, which is on display until May, has been critically acclaimed", pt="Vocabulário de artes visuais: exhibition, gallery, sculpture, portrait, landscape, still life, abstract, masterpiece, installation, curator; colocações (hold an exhibition, be on display, critically acclaimed, a work of art, commission a painting)", es="Vocabulario de artes visuales: exhibition, gallery, sculpture, portrait, landscape, still life, abstract, masterpiece, installation, curator; colocaciones (hold an exhibition, be on display, critically acclaimed, a work of art, commission a painting)", en="Visual arts vocabulary: exhibition, gallery, sculpture, portrait, landscape, still life, abstract, masterpiece, installation, curator; collocations (hold an exhibition, be on display, critically acclaimed, a work of art, commission a painting)",
 cenas=[dict(pt="A exposição nova", es="La nueva exposición", en="The new exhibition"), dict(pt="Abstrato ou figurativo?", es="¿Abstracto o figurativo?", en="Abstract or figurative?")],
 dlg=[
  ["Kim", "Have you been to the new exhibition at the Guggenheim? It's been critically acclaimed.", "Você já foi à nova exposição no Guggenheim? Ela foi aclamada pela crítica.", "¿Has ido a la nueva exposición del Guggenheim? Ha recibido muy buenas críticas."],
  ["Leo", "Not yet. What's on display?", "Ainda não. O que está em exposição?", "Todavía no. ¿Qué se expone?"],
  ["Kim", "Mainly sculptures and installations by contemporary artists, but there are a few portraits too.", "Principalmente esculturas e instalações de artistas contemporâneos, mas também tem alguns retratos.", "Sobre todo esculturas e instalaciones de artistas contemporáneos, pero también hay algunos retratos."],
  ["Leo", "Installations? I never know what to think of those.", "Instalações? Eu nunca sei o que pensar delas.", "¿Instalaciones? Nunca sé qué pensar de eso."],
  ["Kim", "One of them is a room full of hanging mirrors. You walk through it and see yourself a thousand times.", "Uma delas é uma sala cheia de espelhos pendurados. Você anda por ela e se vê mil vezes.", "Una de ellas es una sala llena de espejos colgantes. La atraviesas y te ves mil veces."],
  ["Leo", "That sounds more fun than a traditional landscape painting.", "Isso parece mais divertido do que uma pintura de paisagem tradicional.", "Eso suena más divertido que un paisaje tradicional."],
  ["Kim", "The curator chose works that make you participate. It's on until May, so you've got time.", "A curadora escolheu obras que fazem você participar. Está em cartaz até maio, então você tem tempo.", "La comisaria eligió obras que te hacen participar. Está hasta mayo, así que tienes tiempo."],
  ["Leo", "Great. Let's go together next weekend.", "Ótimo. Vamos juntos no próximo fim de semana.", "Genial. Vamos juntos el próximo fin de semana."],
 ],
 cena2=[
  ["Leo", "I prefer figurative art — paintings of real people and places.", "Eu prefiro arte figurativa — pinturas de pessoas e lugares reais.", "Yo prefiero el arte figurativo: cuadros de personas y lugares reales."],
  ["Kim", "I love abstract art. You can see whatever you want in it.", "Eu adoro arte abstrata. Você pode ver o que quiser nela.", "A mí me encanta el arte abstracto. Puedes ver lo que quieras."],
  ["Leo", "My grandmother has a still life of fruit in her kitchen. She says it's a masterpiece!", "A minha avó tem uma natureza-morta de frutas na cozinha. Ela diz que é uma obra-prima!", "Mi abuela tiene un bodegón de frutas en la cocina. ¡Dice que es una obra maestra!"],
  ["Kim", "Ha! Every work of art is a masterpiece to someone.", "Ha! Toda obra de arte é uma obra-prima para alguém.", "¡Ja! Toda obra de arte es una obra maestra para alguien."],
 ],
 voc=[
  ["exhibition", "exposição", "exposición", "a public show of art"],
  ["critically acclaimed", "aclamado pela crítica", "elogiado por la crítica", "praised by critics"],
  ["on display", "em exposição", "expuesto", "being shown publicly"],
  ["sculpture", "escultura", "escultura", "a 3D work of art in stone, metal, etc."],
  ["installation", "instalação", "instalación", "a large artwork that fills a space"],
  ["contemporary", "contemporâneo", "contemporáneo", "of the present time"],
  ["portrait", "retrato", "retrato", "a painting or photo of a person"],
  ["hanging", "pendurado", "colgante", "suspended from above"],
  ["landscape", "paisagem", "paisaje", "a painting of the countryside"],
  ["curator", "curador", "comisario, conservador", "the person who chooses works for an exhibition"],
  ["be on (until)", "estar em cartaz (até)", "estar (hasta)", "be open to the public"],
  ["figurative", "figurativo", "figurativo", "showing real people and things"],
  ["abstract", "abstrato", "abstracto", "using shapes and colours, not real objects"],
  ["still life", "natureza-morta", "bodegón", "a painting of objects like fruit and flowers"],
  ["masterpiece", "obra-prima", "obra maestra", "an extremely good work of art"],
  ["work of art", "obra de arte", "obra de arte", "a painting, sculpture, etc."],
 ],
 gram=dict(
  pt="<b>Tipos de obra</b><br>• <i>a portrait · a self-portrait · a landscape · a seascape · a still life · a sculpture · an installation · a mural · a print · a sketch</i><br>• Estilos: <i>abstract · figurative · realistic · impressionist · contemporary · conceptual</i>" + HR +
     "<b>Colocações</b><br>• <i><b>hold / put on</b> an exhibition · <b>be on display</b> · <b>be on</b> until May · <b>commission</b> a painting (encomendar) · <b>a work of art</b> · <b>a piece of art</b></i><br>• <i><b>critically acclaimed</b> · <b>widely regarded as</b> a masterpiece</i>" + HR +
     "<b>Pessoas e lugares</b><br>• <i>artist · painter · sculptor · curator · critic · collector · gallery · museum · studio · exhibition hall</i>" + HR +
     "<b>Atenção</b><br>• <i>art</i> geralmente incontável: ✘ <i>an art</i> → ✔ <i>a work of art / a piece of art</i><br>• <i>a painting</i> (quadro) · <i>a paint</i> ✘ · <i>paint</i> (tinta, incontável)",
  es="<b>Tipos de obra</b><br>• <i>a portrait · a self-portrait · a landscape · a seascape · a still life · a sculpture · an installation · a mural · a print · a sketch</i><br>• Estilos: <i>abstract · figurative · realistic · impressionist · contemporary · conceptual</i>" + HR +
     "<b>Colocaciones</b><br>• <i><b>hold / put on</b> an exhibition · <b>be on display</b> · <b>be on</b> until May · <b>commission</b> a painting (encargar) · <b>a work of art</b> · <b>a piece of art</b></i><br>• <i><b>critically acclaimed</b> · <b>widely regarded as</b> a masterpiece</i>" + HR +
     "<b>Personas y lugares</b><br>• <i>artist · painter · sculptor · curator · critic · collector · gallery · museum · studio · exhibition hall</i>" + HR +
     "<b>Atención</b><br>• <i>art</i> suele ser incontable: ✘ <i>an art</i> → ✔ <i>a work of art / a piece of art</i><br>• <i>a painting</i> (cuadro) · <i>a paint</i> ✘ · <i>paint</i> (pintura, incontable)",
  en="<i>portrait · landscape · still life · sculpture · installation · mural · sketch</i>" + HR +
     "<i>hold an exhibition · be on display · commission · critically acclaimed</i>" + HR +
     "<i>painter · sculptor · curator · critic · collector</i>" + HR +
     "✘ <i>an art</i> → <i>a work of art</i> · <i>a painting</i> vs <i>paint</i>",
 ),
 leitura=dict(
  tit="Banksy: the artist nobody can see",
  texto="He is one of the most famous artists in the world, yet nobody knows for certain who he is. Banksy, the anonymous street artist from Bristol in England, has been painting walls since the 1990s, and his works now sell for millions.\nBanksy's style is instantly recognisable. Using stencils, which allow him to work quickly and avoid being caught, he creates black-and-white images, often with a touch of colour, that combine humour with sharp political criticism. Common subjects include rats, police officers, children and soldiers. One of his best-known works, Girl with Balloon, shows a little girl reaching for a red heart-shaped balloon that is floating away.\nIn 2018, a framed version of Girl with Balloon was sold at Sotheby's auction house in London for just over one million pounds. Seconds after the sale, an alarm sounded and the picture began to slide down through the frame, cut into strips by a shredder hidden inside it. The audience gasped. Banksy later posted a video showing how he had built the shredder into the frame years earlier \"in case it was ever put up for auction\". The partly destroyed work, renamed Love is in the Bin, was resold in 2021 for over 18 million pounds — one of the most expensive works by a living artist ever sold at auction.\nMany of Banksy's works appear without warning on buildings around the world, from London to New York to the separation wall in the West Bank. Councils sometimes protect them behind glass; at other times they are painted over, stolen or cut out of the wall and sold.\nThis raises interesting questions. Is street art vandalism or a public gift? Who owns a painting on a wall — the artist, the building's owner or the public? And is it possible to criticise the art market while selling works for millions? Banksy, as always, isn't saying.",
  perguntas=[
   ["Where is Banksy from?", "Bristol, England", ["Bristol, England", "New York", "London"]],
   ["Why does Banksy use stencils?", "to work quickly and avoid being caught", ["to work quickly and avoid being caught", "because they are cheaper", "because his teacher used them"]],
   ["What happened at Sotheby's in 2018?", "The painting was shredded just after it was sold.", ["The painting was shredded just after it was sold.", "The painting was stolen.", "Banksy appeared in person."]],
   ["What was the partly destroyed work renamed?", "Love is in the Bin", ["Love is in the Bin", "Girl with Balloon", "The Shredder"]],
   ["What question does the last paragraph raise?", "whether street art is vandalism or a public gift", ["whether street art is vandalism or a public gift", "how much paint costs", "where Banksy lives"]],
  ],
  glossario=[["anonymous", "anônimo", "anónimo", "with an unknown name"], ["stencil", "estêncil", "plantilla", "a cut-out shape used to paint a design"], ["auction", "leilão", "subasta", "a sale where people bid against each other"], ["shredder", "fragmentadora", "trituradora", "a machine that cuts paper into strips"], ["vandalism", "vandalismo", "vandalismo", "deliberately damaging property"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Descreva uma obra de arte de que você gosta (pintura, escultura, mural, instalação, foto) — cerca de 130 palavras. Diga o que é, quem fez, onde está exposta, o que mostra e por que você gosta. Use pelo menos oito palavras e colocações da lição.",
   es="Describe una obra de arte que te guste (cuadro, escultura, mural, instalación, foto), de unas 130 palabras. Di qué es, quién la hizo, dónde se expone, qué muestra y por qué te gusta. Usa al menos ocho palabras y colocaciones de la lección.",
   en="Describe a work of art you like (a painting, sculpture, mural, installation, photo) — about 130 words. Say what it is, who made it, where it's on display, what it shows and why you like it. Use at least eight words and collocations from the lesson."),
  min=120, usar=["work of art", "on display", "landscape", "portrait", "abstract", "masterpiece", "exhibition", "critically acclaimed"],
  modelo="My favourite work of art is The Starry Night by Vincent van Gogh, which has been on display at the Museum of Modern Art in New York since 1941.\nAt first sight, it's a landscape: a small village under a night sky, with a tall dark cypress tree in the foreground. But the sky is what everyone remembers — huge swirling stars and a glowing moon, painted in thick blue and yellow brushstrokes. It's not completely abstract, but it's far from realistic.\nVan Gogh painted it in 1889 from the window of the hospital where he was staying. He didn't think it was particularly good, and he sold very few paintings in his lifetime. Today it's considered a masterpiece.\nI saw a digital exhibition about him in Madrid, which was critically acclaimed. Standing inside his paintings, I felt like I understood him a little better. I also love his self-portraits, but no portrait moves me like that sky.",
  dicas=dict(pt="My favourite work of art is… by…, which has been on display at… since… · At first sight, it's a landscape: … · But … is what everyone remembers — … · It's not completely abstract, but… · … painted it in… from… · He didn't think…, and… · Today it's considered a masterpiece · I saw an exhibition about him…, which was critically acclaimed · I also love his…, but no portrait…", es="My favourite work of art is… by…, which has been on display at… since… · At first sight, it's a landscape: … · But … is what everyone remembers — … · It's not completely abstract, but… · … painted it in… from… · He didn't think…, and… · Today it's considered a masterpiece · I saw an exhibition about him…, which was critically acclaimed · I also love his…, but no portrait…", en="My favourite work of art is… by…, which has been on display at… since… · At first sight, it's a landscape: … · But … is what everyone remembers — … · It's not completely abstract, but… · … painted it in… from… · He didn't think…, and… · Today it's considered a masterpiece · I saw an exhibition about him…, which was critically acclaimed · I also love his…, but no portrait…"),
 ),
 ex=[
  ["Have you been to the new ___ at the Guggenheim?", "exhibition", ["exhibition", "exhibit of", "expedition"]],
  ["It's been ___ acclaimed.", "critically", ["critically", "critical", "criticism"]],
  ["What's on ___?", "display", ["display", "displace", "dismay"]],
  ["Mainly ___ and installations by contemporary artists.", "sculptures", ["sculptures", "sculptors", "scriptures"]],
  ["…by ___ artists.", "contemporary", ["contemporary", "temporary", "contemporaneous of"]],
  ["There are a few ___ too.", "portraits", ["portraits", "portrays", "porters"]],
  ["One of them is a room full of ___ mirrors.", "hanging", ["hanging", "hung", "hanged"]],
  ["…than a traditional ___ painting.", "landscape", ["landscape", "landslide", "landmark"]],
  ["The ___ chose works that make you participate.", "curator", ["curator", "cure", "creator of"]],
  ["I love ___ art.", "abstract", ["abstract", "abstraction", "attract"]],
  ["My grandmother has a still ___ of fruit in her kitchen.", "life", ["life", "live", "living"]],
  ["She says it's a ___!", "masterpiece", ["masterpiece", "master's piece", "mastermind"]],
 ],
 ex2=[
  ["The gallery is ___ an exhibition of young photographers.", "holding", ["holding", "doing", "making"]],
  ["The bishop ___ a portrait of himself from the artist.", "commissioned", ["commissioned", "committed", "commanded"]],
  ["Rodin was a famous French ___.", "sculptor", ["sculptor", "sculpture", "sculpt"]],
  ["The Mona Lisa is widely ___ as a masterpiece.", "regarded", ["regarded", "regard", "regarding"]],
  ["She made a quick ___ of the cathedral in pencil.", "sketch", ["sketch", "sketchy", "stretch"]],
  ["Guernica is one of the most powerful ___ of art of the 20th century.", "works", ["works", "arts", "pieces of"]],
  ["The children painted a huge ___ on the school wall.", "mural", ["mural", "moral", "murmur"]],
  ["My uncle is an art ___ — he owns over 300 paintings.", "collector", ["collector", "collection", "collect"]],
 ],
 falar=[
  ["Have you been to the new exhibition at the Guggenheim? It's been critically acclaimed.", "Você já foi à nova exposição no Guggenheim? Ela foi aclamada pela crítica.", "¿Has ido a la nueva exposición del Guggenheim? Ha recibido muy buenas críticas."],
  ["Not yet. What's on display?", "Ainda não. O que está em exposição?", "Todavía no. ¿Qué se expone?"],
  ["Mainly sculptures and installations by contemporary artists.", "Principalmente esculturas e instalações de artistas contemporâneos.", "Sobre todo esculturas e instalaciones de artistas contemporáneos."],
  ["One of them is a room full of hanging mirrors.", "Uma delas é uma sala cheia de espelhos pendurados.", "Una de ellas es una sala llena de espejos colgantes."],
  ["That sounds more fun than a traditional landscape painting.", "Isso parece mais divertido do que uma pintura de paisagem tradicional.", "Eso suena más divertido que un paisaje tradicional."],
  ["The curator chose works that make you participate. It's on until May.", "A curadora escolheu obras que fazem você participar. Está em cartaz até maio.", "La comisaria eligió obras que te hacen participar. Está hasta mayo."],
  ["I prefer figurative art — paintings of real people and places.", "Eu prefiro arte figurativa — pinturas de pessoas e lugares reais.", "Yo prefiero el arte figurativo: cuadros de personas y lugares reales."],
  ["I love abstract art. You can see whatever you want in it.", "Eu adoro arte abstrata. Você pode ver o que quiser nela.", "A mí me encanta el arte abstracto. Puedes ver lo que quieras."],
  ["My grandmother has a still life of fruit in her kitchen. She says it's a masterpiece!", "A minha avó tem uma natureza-morta de frutas na cozinha. Ela diz que é uma obra-prima!", "Mi abuela tiene un bodegón de frutas en la cocina. ¡Dice que es una obra maestra!"],
  ["Every work of art is a masterpiece to someone.", "Toda obra de arte é uma obra-prima para alguém.", "Toda obra de arte es una obra maestra para alguien."],
 ],
 trans=[
  ["neg", "The exhibition has been critically acclaimed.", ["The exhibition hasn't been critically acclaimed.", "The exhibition has not been critically acclaimed."]],
  ["perg", "The exhibition is on until May.", ["Is the exhibition on until May?"]],
  ["sujeito", "I prefer figurative art.", ["My father prefers figurative art."], "My father"],
  ["corrigir", "She bought an art in Paris.", ["She bought a work of art in Paris.", "She bought a piece of art in Paris."]],
  ["corrigir", "The paintings are in display until May.", ["The paintings are on display until May."]],
  ["corrigir", "He painted a beautiful paint of the sea.", ["He painted a beautiful painting of the sea."]],
  ["corrigir", "The gallery is making an exhibition.", ["The gallery is holding an exhibition.", "The gallery is putting on an exhibition."]],
  ["completar", "(…obra-prima) …a ___", ["masterpiece"]],
  ["completar", "(…natureza-morta…) …a still ___…", ["life"]],
  ["completar", "(…em exposição?) …on ___?", ["display"]],
 ],
))

ES = {
 "…cujas pinturas…": "…cuyos cuadros…",
 "…um autorretrato…": "…un autorretrato…",
 "…um espelho…": "…un espejo…",
 "…na qual vocês estão sentados…": "…en la que están sentados…",
 "…a quem todos…": "…a quien todos…",
 "…um curador…": "…un comisario…",
 "…a maioria dos quais…": "…la mayoría de los cuales…",
 "…um compositor…": "…un compositor…",
 "…um documentário…": "…un documental…",
 "…o que deixou todo mundo furioso": "…lo que puso a todo el mundo furioso",
 "O que me surpreendeu…": "Lo que me sorprendió…",
 "…o substituto": "…el sustituto",
 "…obra-prima": "…obra maestra",
 "…natureza-morta…": "…bodegón…",
 "…em exposição?": "…expuesto?",
}

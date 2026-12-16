# Evans Languages — inglês v2 · B2 · Unidade 107 "Língua e comunicação" · lições 1066–1070
L = []
HR = '<hr class="gram-sep">'

L.append(dict(
 id=1066, tit="You haven't seen my glasses, have you? — Oh, are they lost?", pt="Question tags avançadas (I'm…, aren't I?; Let's…, shall we?; Nobody…, did they?; imperativos: …, will you? / won't you?; There's…, isn't there?) e reply questions para mostrar interesse (— I've been to Japan. — Have you?)", es="Question tags avanzadas (I'm…, aren't I?; Let's…, shall we?; Nobody…, did they?; imperativos: …, will you? / won't you?; There's…, isn't there?) y reply questions para mostrar interés (— I've been to Japan. — Have you?)", en="Advanced question tags (I'm…, aren't I?; Let's…, shall we?; Nobody…, did they?; imperatives: …, will you? / won't you?; There's…, isn't there?) and reply questions to show interest (— I've been to Japan. — Have you?)",
 cenas=[dict(pt="Os óculos perdidos", es="Las gafas perdidas", en="The lost glasses"), dict(pt="A novidade", es="La novedad", en="The news")],
 dlg=[
  ["Grandad", "You haven't seen my glasses, have you?", "Você não viu os meus óculos, viu?", "No habrás visto mis gafas, ¿verdad?"],
  ["Irati", "They're on your head, Grandad!", "Estão na sua cabeça, vô!", "¡Las llevas en la cabeza, abuelo!"],
  ["Grandad", "Oh, so they are. I'm getting old, aren't I?", "Ah, é mesmo. Estou ficando velho, não estou?", "Ah, pues sí. Me estoy haciendo mayor, ¿eh?"],
  ["Irati", "Not at all! Let's go for a walk before lunch, shall we?", "Que nada! Vamos dar uma volta antes do almoço, que tal?", "¡Qué va! Vamos a dar un paseo antes de comer, ¿te parece?"],
  ["Grandad", "Good idea. Pass me my coat, will you?", "Boa ideia. Me passa o casaco, por favor?", "Buena idea. Pásame el abrigo, ¿quieres?"],
  ["Irati", "Here you are. Nobody called while I was out, did they?", "Aqui está. Ninguém ligou enquanto eu estava fora, ligou?", "Toma. No llamó nadie mientras estaba fuera, ¿no?"],
  ["Grandad", "Your mother did. She said there's a problem with the car, isn't there?", "A sua mãe ligou. Disse que tem um problema com o carro, não tem?", "Tu madre. Dijo que hay un problema con el coche, ¿no?"],
  ["Irati", "Yes, it needs a new battery. Don't forget your hat, will you? It's freezing outside.", "Sim, precisa de uma bateria nova. Não esquece o chapéu, viu? Está um gelo lá fora.", "Sí, necesita una batería nueva. No te olvides el gorro, ¿eh? Fuera hace un frío que pela."],
 ],
 cena2=[
  ["Irati", "Guess what? I've been offered a job in Dublin.", "Adivinha? Me ofereceram um emprego em Dublin.", "¿Sabes qué? Me han ofrecido un trabajo en Dublín."],
  ["Grandad", "Have you? That's wonderful! When do you start?", "Sério? Que maravilha! Quando você começa?", "¿Ah, sí? ¡Qué maravilla! ¿Cuándo empiezas?"],
  ["Irati", "In March. But I don't know anyone there.", "Em março. Mas não conheço ninguém lá.", "En marzo. Pero no conozco a nadie allí."],
  ["Grandad", "Don't you? Well, you'll make friends quickly. You always do, don't you?", "Não? Bom, você vai fazer amigos rapidinho. Você sempre faz, não faz?", "¿No? Bueno, harás amigos enseguida. Siempre los haces, ¿a que sí?"],
 ],
 voc=[
  ["glasses", "óculos", "gafas", "lenses you wear to see better"],
  ["so they are", "é mesmo", "pues sí", "you're right (surprised agreement)"],
  ["get old", "ficar velho", "hacerse mayor", "become older"],
  ["go for a walk", "dar uma volta", "dar un paseo", "walk for pleasure"],
  ["pass (v)", "passar, entregar", "pasar", "give something to someone near you"],
  ["coat", "casaco", "abrigo", "a warm piece of outdoor clothing"],
  ["here you are", "aqui está", "toma, aquí tienes", "said when giving something"],
  ["battery", "bateria", "batería", "a device that stores electrical power"],
  ["freezing", "congelante, um gelo", "helador", "extremely cold"],
  ["guess what?", "adivinha?", "¿sabes qué?", "used to introduce surprising news"],
  ["be offered a job", "receber uma oferta de emprego", "ofrecerle a uno un trabajo", "be given the chance to work somewhere"],
  ["wonderful", "maravilhoso", "maravilloso", "very good"],
  ["make friends", "fazer amigos", "hacer amigos", "start friendships"],
  ["question tag", "pergunta de confirmação", "coletilla interrogativa", "a short question at the end of a sentence"],
  ["reply question", "pergunta de reação", "pregunta de reacción", "a short question showing interest"],
  ["hat", "chapéu, gorro", "gorro, sombrero", "something you wear on your head"],
 ],
 gram=dict(
  pt="<b>Casos especiais de question tags</b><br>• <i>I'm getting old, <b>aren't I</b>?</i> (✘ <i>amn't I</i>)<br>• <i>Let's go for a walk, <b>shall we</b>?</i><br>• <i>Nobody / No one called, <b>did they</b>?</i> (sujeito negativo → tag positiva + <i>they</i>)<br>• <i>There's a problem, <b>isn't there</b>?</i> · <i>Everyone's here, <b>aren't they</b>?</i>" + HR +
     "<b>Imperativos</b><br>• Pedido: <i>Pass me my coat, <b>will you</b>? / <b>would you</b>? / <b>can you</b>?</i><br>• Negativo: <i>Don't forget, <b>will you</b>?</i> · Convite: <i>Have a seat, <b>won't you</b>?</i>" + HR +
     "<b>Entonação</b><br>• Descendente ↘: você tem certeza, espera concordância<br>• Ascendente ↗: dúvida real (<i>You haven't seen my glasses, have you↗?</i>)" + HR +
     "<b>Reply questions</b> (mostrar interesse / surpresa)<br>• <i>— I've been offered a job. — <b>Have you</b>? · — I don't know anyone. — <b>Don't you</b>? · — She can speak five languages. — <b>Can she</b>?</i>",
  es="<b>Casos especiales de question tags</b><br>• <i>I'm getting old, <b>aren't I</b>?</i> (✘ <i>amn't I</i>)<br>• <i>Let's go for a walk, <b>shall we</b>?</i><br>• <i>Nobody / No one called, <b>did they</b>?</i> (sujeto negativo → coletilla positiva + <i>they</i>)<br>• <i>There's a problem, <b>isn't there</b>?</i> · <i>Everyone's here, <b>aren't they</b>?</i>" + HR +
     "<b>Imperativos</b><br>• Petición: <i>Pass me my coat, <b>will you</b>? / <b>would you</b>? / <b>can you</b>?</i><br>• Negativo: <i>Don't forget, <b>will you</b>?</i> · Invitación: <i>Have a seat, <b>won't you</b>?</i>" + HR +
     "<b>Entonación</b><br>• Descendente ↘: estás seguro, esperas que te den la razón<br>• Ascendente ↗: duda real (<i>You haven't seen my glasses, have you↗?</i>)" + HR +
     "<b>Reply questions</b> (mostrar interés / sorpresa)<br>• <i>— I've been offered a job. — <b>Have you</b>? · — I don't know anyone. — <b>Don't you</b>? · — She can speak five languages. — <b>Can she</b>?</i>",
  en="<i>I'm…, aren't I? · Let's…, shall we? · Nobody…, did they? · There's…, isn't there?</i>" + HR +
     "Imperatives: <i>…, will you? · Don't…, will you? · Have a seat, won't you?</i>" + HR +
     "Falling intonation = sure · rising = real question" + HR +
     "Reply questions: <i>Have you? · Don't you? · Can she?</i>",
 ),
 leitura=dict(
  tit="Isn't it? Question tags around the English-speaking world",
  texto="Question tags are one of the trickiest parts of English grammar for learners. Many languages use a single fixed tag — Spanish has \"¿no?\" or \"¿verdad?\", Portuguese has \"né?\", French has \"n'est-ce pas?\" — that can be added to almost any sentence. Standard English, by contrast, requires speakers to choose the right auxiliary verb, the right pronoun and the right positive or negative form: \"She's French, isn't she?\", \"They didn't come, did they?\", \"You'll help me, won't you?\"\nPerhaps because the standard system is so complex, many varieties of English have developed simpler alternatives. In parts of England, especially among younger speakers in London and other cities, \"innit\" (from \"isn't it\") is often used as an invariable tag: \"You're coming tomorrow, innit?\" Linguists who study Multicultural London English have described how \"innit\" spread in diverse neighbourhoods, and it has since appeared in films, music and comedy.\nOther varieties have their own solutions. In Indian English and Singapore English, \"isn't it?\" can be used after almost any sentence. In Canada, \"eh?\" is famously common: \"Nice day, eh?\" In Ireland, speakers may use \"is it?\" or other forms in ways that differ from standard British English, and in parts of the United States, \"right?\" plays a similar role.\nTags are not just about grammar; they also manage social relationships. Research on conversation has shown that tags can seek agreement, soften a request, invite the listener to speak or even express sarcasm. \"You've finished, have you?\", said with the right tone, can sound like a criticism rather than a question.\nFor learners, the advice is clear: learn the standard forms, because they are expected in exams and formal situations, but don't be surprised to hear \"innit\", \"eh\" or \"right?\" when you travel. They are not mistakes — they are simply different ways of doing the same job.",
  perguntas=[
   ["How are question tags different in English from Spanish or Portuguese?", "English requires choosing the auxiliary, pronoun and positive/negative form.", ["English requires choosing the auxiliary, pronoun and positive/negative form.", "English has no question tags.", "They are exactly the same."]],
   ["What is \"innit\"?", "an invariable tag from \"isn't it\"", ["an invariable tag from \"isn't it\"", "a type of food", "a Canadian expression"]],
   ["Which tag is famously common in Canada?", "eh?", ["eh?", "innit?", "né?"]],
   ["What social functions can tags have?", "seeking agreement, softening requests, inviting the listener to speak", ["seeking agreement, softening requests, inviting the listener to speak", "only asking for information", "ending conversations"]],
   ["What does the text advise learners to do?", "learn the standard forms but accept other varieties", ["learn the standard forms but accept other varieties", "always use \"innit\"", "avoid question tags completely"]],
  ],
  glossario=[["tricky", "complicado", "complicado", "difficult and needing care"], ["auxiliary verb", "verbo auxiliar", "verbo auxiliar", "a verb like do, be, have"], ["invariable", "invariável", "invariable", "never changing"], ["variety (of a language)", "variedade", "variedad", "a form of a language used in a place"], ["seek", "buscar", "buscar", "try to get"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um diálogo (cerca de 120 palavras) entre duas pessoas que se reencontram depois de muito tempo. Use pelo menos seis question tags (incluindo I'm…, aren't I?; Let's…, shall we?; Nobody…, did they?; There's…, isn't there?; um imperativo) e pelo menos três reply questions.",
   es="Escribe un diálogo (unas 120 palabras) entre dos personas que se reencuentran después de mucho tiempo. Usa al menos seis question tags (incluidos I'm…, aren't I?; Let's…, shall we?; Nobody…, did they?; There's…, isn't there?; un imperativo) y al menos tres reply questions.",
   en="Write a dialogue (about 120 words) between two people who meet again after a long time. Use at least six question tags (including I'm…, aren't I?; Let's…, shall we?; Nobody…, did they?; There's…, isn't there?; an imperative) and at least three reply questions."),
  min=110, usar=["aren't you", "aren't I", "Have you", "did they", "Are you", "isn't there", "shall we", "will you", "Did you"],
  modelo="Maite: Ander? It's you, isn't it? You're Ander from school, aren't you?\nAnder: Maite! I can't believe it. I've changed a lot, haven't I?\nMaite: A bit! I'm older too, aren't I? So, what are you doing now?\nAnder: I've moved to Bilbao. I work as a nurse.\nMaite: Have you? That's great. Nobody from our class told me, did they?\nAnder: I don't think so. I'm getting married in June, actually.\nMaite: Are you? Congratulations! There's a café round the corner, isn't there? Let's have a coffee, shall we?\nAnder: I'd love to. I haven't seen anyone from school for years.\nMaite: Haven't you? Then let's organise a reunion! Give me your number, will you?\nAnder: Of course. Did you know that Iker became a famous chef?\nMaite: Did he? Wow!",
  dicas=dict(pt="A: …? It's you, isn't it? You're… from…, aren't you? · B: … I've changed a lot, haven't I? · A: … I'm older too, aren't I? · B: I've moved to… · A: Have you? … Nobody… told me, did they? · B: … I'm getting married… · A: Are you? … There's a café…, isn't there? Let's…, shall we? · B: I haven't seen… · A: Haven't you? … Give me…, will you? · B: Did you know that…? · A: Did he?", es="A: …? It's you, isn't it? You're… from…, aren't you? · B: … I've changed a lot, haven't I? · A: … I'm older too, aren't I? · B: I've moved to… · A: Have you? … Nobody… told me, did they? · B: … I'm getting married… · A: Are you? … There's a café…, isn't there? Let's…, shall we? · B: I haven't seen… · A: Haven't you? … Give me…, will you? · B: Did you know that…? · A: Did he?", en="A: …? It's you, isn't it? You're… from…, aren't you? · B: … I've changed a lot, haven't I? · A: … I'm older too, aren't I? · B: I've moved to… · A: Have you? … Nobody… told me, did they? · B: … I'm getting married… · A: Are you? … There's a café…, isn't there? Let's…, shall we? · B: I haven't seen… · A: Haven't you? … Give me…, will you? · B: Did you know that…? · A: Did he?"),
 ),
 ex=[
  ["You haven't seen my glasses, ___ you?", "have", ["have", "haven't", "did"]],
  ["I'm getting old, ___ I?", "aren't", ["aren't", "am not", "amn't"]],
  ["Let's go for a walk before lunch, ___ we?", "shall", ["shall", "will", "don't"]],
  ["Pass me my coat, ___ you?", "will", ["will", "do", "don't"]],
  ["Nobody called while I was out, ___ they?", "did", ["did", "didn't", "do"]],
  ["She said there's a problem with the car, ___ there?", "isn't", ["isn't", "is", "wasn't"]],
  ["Don't forget your hat, ___ you?", "will", ["will", "won't", "do"]],
  ["It's ___ outside.", "freezing", ["freezing", "frozen", "freeze"]],
  ["— I've been offered a job in Dublin. — ___ you?", "Have", ["Have", "Did", "Are"]],
  ["— I don't know anyone there. — ___ you?", "Don't", ["Don't", "Do", "Haven't"]],
  ["You always do, ___ you?", "don't", ["don't", "do", "aren't"]],
  ["Guess ___? I've got some news.", "what", ["what", "who", "how"]],
 ],
 ex2=[
  ["Everyone enjoyed the party, ___ they?", "didn't", ["didn't", "did", "weren't"]],
  ["No one has seen the new film, ___ they?", "have", ["have", "haven't", "did"]],
  ["Have a seat, ___ you?", "won't", ["won't", "don't", "aren't"]],
  ["There were a lot of people, ___ there?", "weren't", ["weren't", "were", "wasn't"]],
  ["— She can speak five languages. — ___ she? That's amazing!", "Can", ["Can", "Does", "Is"]],
  ["— I was born in Mexico. — ___ you? I didn't know that.", "Were", ["Were", "Did", "Was"]],
  ["Nothing happened, ___ it?", "did", ["did", "didn't", "does"]],
  ["You'll help me, ___ you?", "won't", ["won't", "will", "don't"]],
 ],
 falar=[
  ["You haven't seen my glasses, have you?", "Você não viu os meus óculos, viu?", "No habrás visto mis gafas, ¿verdad?"],
  ["They're on your head, Grandad!", "Estão na sua cabeça, vô!", "¡Las llevas en la cabeza, abuelo!"],
  ["I'm getting old, aren't I?", "Estou ficando velho, não estou?", "Me estoy haciendo mayor, ¿eh?"],
  ["Let's go for a walk before lunch, shall we?", "Vamos dar uma volta antes do almoço, que tal?", "Vamos a dar un paseo antes de comer, ¿te parece?"],
  ["Pass me my coat, will you?", "Me passa o casaco, por favor?", "Pásame el abrigo, ¿quieres?"],
  ["Nobody called while I was out, did they?", "Ninguém ligou enquanto eu estava fora, ligou?", "No llamó nadie mientras estaba fuera, ¿no?"],
  ["There's a problem with the car, isn't there?", "Tem um problema com o carro, não tem?", "Hay un problema con el coche, ¿no?"],
  ["Don't forget your hat, will you?", "Não esquece o chapéu, viu?", "No te olvides el gorro, ¿eh?"],
  ["Guess what? I've been offered a job in Dublin.", "Adivinha? Me ofereceram um emprego em Dublin.", "¿Sabes qué? Me han ofrecido un trabajo en Dublín."],
  ["Have you? That's wonderful!", "Sério? Que maravilha!", "¿Ah, sí? ¡Qué maravilla!"],
 ],
 trans=[
  ["neg", "Somebody called while I was out.", ["Nobody called while I was out.", "Somebody didn't call while I was out."]],
  ["perg", "You've seen my glasses.", ["Have you seen my glasses?"]],
  ["sujeito", "I've been offered a job in Dublin.", ["My cousin has been offered a job in Dublin."], "My cousin"],
  ["corrigir", "I'm getting old, am not I?", ["I'm getting old, aren't I?"]],
  ["corrigir", "Let's go for a walk, will we?", ["Let's go for a walk, shall we?"]],
  ["corrigir", "Nobody called, didn't they?", ["Nobody called, did they?"]],
  ["corrigir", "There's a problem, isn't it?", ["There's a problem, isn't there?"]],
  ["completar", "(…uma bateria nova) …a new ___", ["battery"]],
  ["completar", "(…os meus óculos) …my ___", ["glasses"]],
  ["completar", "(…fazer amigos) …make ___", ["friends"]],
 ],
))

L.append(dict(
 id=1067, tit="I'm not sure whether to learn Irish or Scottish Gaelic", pt="if × whether: em perguntas indiretas (I wonder if / whether…), whether depois de preposição (about whether), antes de infinitivo (whether to…), no início da frase como sujeito (Whether we like it or not…), whether or not; e regardless of whether", es="if × whether: en preguntas indirectas (I wonder if / whether…), whether tras preposición (about whether), antes de infinitivo (whether to…), al inicio de la frase como sujeto (Whether we like it or not…), whether or not; y regardless of whether", en="if vs whether: in indirect questions (I wonder if / whether…), whether after prepositions (about whether), before infinitives (whether to…), at the start of a sentence as subject (Whether we like it or not…), whether or not; and regardless of whether",
 cenas=[dict(pt="A escolha do curso", es="La elección del curso", en="Choosing the course"), dict(pt="A discussão", es="La discusión", en="The discussion")],
 dlg=[
  ["Aitziber", "I've signed up for a Celtic languages course in Dublin, but I'm not sure whether to learn Irish or Scottish Gaelic.", "Eu me inscrevi num curso de línguas celtas em Dublin, mas não sei se aprendo irlandês ou gaélico escocês.", "Me he apuntado a un curso de lenguas celtas en Dublín, pero no sé si aprender irlandés o gaélico escocés."],
  ["Unai", "Are they very different?", "São muito diferentes?", "¿Son muy distintos?"],
  ["Aitziber", "I wonder if they're like Spanish and Portuguese — similar, but not the same.", "Eu me pergunto se são como o espanhol e o português — parecidos, mas não iguais.", "Me pregunto si son como el castellano y el portugués: parecidos, pero no iguales."],
  ["Unai", "You could ask the teacher whether one is easier for beginners.", "Você poderia perguntar ao professor se um deles é mais fácil para iniciantes.", "Podrías preguntarle al profesor si alguno es más fácil para principiantes."],
  ["Aitziber", "I did. He said it depends on whether I want to live in Ireland or Scotland in the future.", "Perguntei. Ele disse que depende de se eu quero morar na Irlanda ou na Escócia no futuro.", "Ya lo hice. Dijo que depende de si quiero vivir en Irlanda o en Escocia en el futuro."],
  ["Unai", "And do you know whether or not you'll stay after the course?", "E você sabe se vai ficar ou não depois do curso?", "¿Y sabes si te vas a quedar o no después del curso?"],
  ["Aitziber", "Not yet. Whether I stay will depend on finding a job.", "Ainda não. Se vou ficar vai depender de arranjar um emprego.", "Todavía no. Que me quede dependerá de encontrar trabajo."],
  ["Unai", "Well, whether you choose Irish or Gaelic, it'll be an amazing experience.", "Bom, quer você escolha irlandês ou gaélico, vai ser uma experiência incrível.", "Bueno, elijas irlandés o gaélico, será una experiencia increíble."],
 ],
 cena2=[
  ["Unai", "There was a debate in class about whether minority languages should be compulsory at school.", "Houve um debate na aula sobre se as línguas minoritárias deveriam ser obrigatórias na escola.", "En clase hubo un debate sobre si las lenguas minoritarias deberían ser obligatorias en el colegio."],
  ["Aitziber", "That's always a hot topic. What did people think?", "Esse é sempre um assunto polêmico. O que as pessoas acharam?", "Siempre es un tema candente. ¿Qué opinaba la gente?"],
  ["Unai", "Opinions were divided. Some said everyone should learn the local language, regardless of whether they plan to stay.", "As opiniões ficaram divididas. Alguns disseram que todos deveriam aprender a língua local, independentemente de pretenderem ficar.", "Había opiniones para todo. Algunos decían que todo el mundo debería aprender la lengua local, independientemente de si piensa quedarse."],
  ["Aitziber", "Whether we like it or not, it's a question every multilingual region has to face.", "Gostemos ou não, é uma questão que toda região multilíngue tem que enfrentar.", "Nos guste o no, es una cuestión a la que se enfrenta toda región multilingüe."],
 ],
 voc=[
  ["sign up for", "inscrever-se em", "apuntarse a", "register for"],
  ["Celtic", "celta", "celta", "relating to Irish, Scottish Gaelic, Welsh, Breton…"],
  ["whether", "se (dúvida, alternativa)", "si (duda, alternativa)", "if (especially with alternatives)"],
  ["Irish (language)", "irlandês", "irlandés", "the Celtic language of Ireland"],
  ["Scottish Gaelic", "gaélico escocês", "gaélico escocés", "the Celtic language of Scotland"],
  ["I wonder if", "eu me pergunto se", "me pregunto si", "I'd like to know if"],
  ["beginner", "iniciante", "principiante", "a person starting to learn"],
  ["depend on", "depender de", "depender de", "be decided by"],
  ["whether or not", "se… ou não", "si… o no", "if… or if not"],
  ["minority language", "língua minoritária", "lengua minoritaria", "a language spoken by a smaller group"],
  ["compulsory", "obrigatório", "obligatorio", "required by rules"],
  ["hot topic", "assunto polêmico", "tema candente", "a subject that people argue about"],
  ["divided", "dividido", "dividido", "not in agreement"],
  ["regardless of whether", "independentemente de", "independientemente de si", "it doesn't matter if"],
  ["whether we like it or not", "gostemos ou não", "nos guste o no", "even if we don't like it"],
  ["multilingual", "multilíngue", "multilingüe", "using several languages"],
 ],
 gram=dict(
  pt="<b>if = whether</b> em perguntas indiretas<br>• <i>I wonder <b>if / whether</b> they're similar. · Ask the teacher <b>if / whether</b> one is easier.</i>" + HR +
     "<b>Só whether</b><br>• Depois de preposição: <i>It depends <b>on whether</b>… · a debate <b>about whether</b>…</i><br>• Antes de infinitivo: <i>I'm not sure <b>whether to</b> learn Irish or Gaelic.</i><br>• Início da frase (sujeito): <i><b>Whether</b> I stay will depend on…</i><br>• Logo antes de <i>or not</i>: <i>whether or not you'll stay</i> (✘ <i>if or not</i>)" + HR +
     "<b>whether… or… (quer… quer…)</b><br>• <i><b>Whether</b> you choose Irish <b>or</b> Gaelic, it'll be amazing. · <b>Whether</b> we like it <b>or not</b>, …</i>" + HR +
     "<b>regardless of whether</b><br>• <i>…regardless of whether they plan to stay.</i><br>• Lembre: <i>if</i> condicional ≠ <i>whether</i>: <i>Call me <b>if</b> you need help.</i> (✘ whether)",
  es="<b>if = whether</b> en preguntas indirectas<br>• <i>I wonder <b>if / whether</b> they're similar. · Ask the teacher <b>if / whether</b> one is easier.</i>" + HR +
     "<b>Solo whether</b><br>• Tras preposición: <i>It depends <b>on whether</b>… · a debate <b>about whether</b>…</i><br>• Antes de infinitivo: <i>I'm not sure <b>whether to</b> learn Irish or Gaelic.</i><br>• Al inicio de la frase (sujeto): <i><b>Whether</b> I stay will depend on…</i><br>• Justo antes de <i>or not</i>: <i>whether or not you'll stay</i> (✘ <i>if or not</i>)" + HR +
     "<b>whether… or… (ya sea… o…)</b><br>• <i><b>Whether</b> you choose Irish <b>or</b> Gaelic, it'll be amazing. · <b>Whether</b> we like it <b>or not</b>, …</i>" + HR +
     "<b>regardless of whether</b><br>• <i>…regardless of whether they plan to stay.</i><br>• Recuerda: <i>if</i> condicional ≠ <i>whether</i>: <i>Call me <b>if</b> you need help.</i> (✘ whether)",
  en="<i>if = whether</i> in indirect questions" + HR +
     "Only <i>whether</i>: after prepositions · before to-infinitive · as subject · <i>whether or not</i>" + HR +
     "<i>Whether you choose A or B, … · Whether we like it or not, …</i>" + HR +
     "<i>regardless of whether</i> · conditional <i>if</i> ≠ <i>whether</i>",
 ),
 leitura=dict(
  tit="Welsh: a language that came back",
  texto="In the late nineteenth century, many observers believed that the Welsh language was doomed. Children were sometimes punished at school for speaking it, English was the language of business and government, and large numbers of English-speaking workers moved into Wales's industrial areas. Throughout the twentieth century, the proportion of Welsh speakers in Wales fell steadily, from around half of the population in 1891 to under a fifth by the 1980s.\nToday, the picture is more complicated — and more hopeful. Welsh, a Celtic language related to Breton and Cornish, has official status in Wales. The Welsh Language Act of 1993 and later legislation required public bodies to treat Welsh and English equally. Road signs, government documents and many shops are bilingual. The Welsh-language television channel S4C, launched in 1982, broadcasts news, drama and children's programmes, and Welsh-medium schools, where most lessons are taught in Welsh, have become popular even among families who do not speak it at home.\nThe Welsh Government has set an ambitious target: one million Welsh speakers by 2050. Whether this goal can be reached is debated. Census figures in 2021 showed a slight fall in the percentage of people who reported being able to speak Welsh, while other surveys, which ask questions in a different way, suggest higher numbers. Experts also point out that being able to speak a language is not the same as using it every day.\nNevertheless, Welsh is often mentioned alongside Basque, Hebrew and Māori as an example of a language that has avoided decline thanks to deliberate policies and community effort. Its supporters argue that a language is more than a means of communication: it carries history, culture and identity. Whether or not the 2050 target is met, the fact that Welsh is still spoken by hundreds of thousands of people — and learned by many more through apps and evening classes — would have surprised those nineteenth-century observers.",
  perguntas=[
   ["What did many people believe about Welsh in the late 19th century?", "It was doomed.", ["It was doomed.", "It would become the main language of Britain.", "It was easy to learn."]],
   ["Which languages is Welsh related to?", "Breton and Cornish", ["Breton and Cornish", "Basque and Hebrew", "English and German"]],
   ["What did the 1993 Welsh Language Act require?", "public bodies to treat Welsh and English equally", ["public bodies to treat Welsh and English equally", "everyone to speak Welsh", "the closure of English schools"]],
   ["What is the Welsh Government's target?", "one million Welsh speakers by 2050", ["one million Welsh speakers by 2050", "closing S4C", "making English illegal"]],
   ["What do experts point out about speaking a language?", "Being able to speak it isn't the same as using it daily.", ["Being able to speak it isn't the same as using it daily.", "Census figures are always exact.", "Apps can't teach languages."]],
  ],
  glossario=[["doomed", "condenado (a desaparecer)", "condenado (a desaparecer)", "certain to fail or die"], ["steadily", "de forma constante", "de forma constante", "gradually and continuously"], ["public body", "órgão público", "organismo público", "an official organisation"], ["Welsh-medium school", "escola em galês", "escuela en galés", "a school where lessons are taught in Welsh"], ["census", "censo", "censo", "an official count of a population"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um texto (cerca de 130 palavras) sobre uma decisão que você está tomando ou tomou sobre aprender uma língua (qual escolher, se fazer um curso no exterior, se continuar estudando). Use if / whether em perguntas indiretas, whether to, depend on whether, whether or not, Whether… or… e regardless of whether.",
   es="Escribe un texto (unas 130 palabras) sobre una decisión que estás tomando o tomaste sobre aprender un idioma (cuál elegir, si hacer un curso en el extranjero, si seguir estudiando). Usa if / whether en preguntas indirectas, whether to, depend on whether, whether or not, Whether… or… y regardless of whether.",
   en="Write a text (about 130 words) about a decision you are making or made about learning a language (which one to choose, whether to study abroad, whether to continue). Use if / whether in indirect questions, whether to, depend on whether, whether or not, Whether… or… and regardless of whether."),
  min=120, usar=["whether to", "I wonder if", "depends on whether", "whether or not", "Whether", "or", "regardless of whether"],
  modelo="This year I have to decide whether to continue with German or start learning Basque.\nGerman would be useful for my career, because many technology companies have offices in Germany. However, I live in Navarra now, and I wonder if learning Basque would help me feel more at home here.\nMy teacher says it depends on whether I want to stay in Navarra in the long term. To be honest, I don't know whether or not I'll stay — it will depend on my job.\nI've also asked some friends if Basque is very difficult. Most of them say it's challenging but fascinating.\nWhether I choose German or Basque, I want to study seriously, at least three hours a week.\nIn the end, I think I'll learn Basque, regardless of whether I stay here forever. Learning the local language is a way of showing respect.",
  dicas=dict(pt="This year I have to decide whether to… or… · …would be useful for…, because… · However, …, and I wonder if… · My teacher says it depends on whether I want to… · To be honest, I don't know whether or not I'll… · I've also asked some friends if… · Whether I choose… or…, I want to… · In the end, I think I'll…, regardless of whether…", es="This year I have to decide whether to… or… · …would be useful for…, because… · However, …, and I wonder if… · My teacher says it depends on whether I want to… · To be honest, I don't know whether or not I'll… · I've also asked some friends if… · Whether I choose… or…, I want to… · In the end, I think I'll…, regardless of whether…", en="This year I have to decide whether to… or… · …would be useful for…, because… · However, …, and I wonder if… · My teacher says it depends on whether I want to… · To be honest, I don't know whether or not I'll… · I've also asked some friends if… · Whether I choose… or…, I want to… · In the end, I think I'll…, regardless of whether…"),
 ),
 ex=[
  ["I've signed up for a ___ languages course in Dublin.", "Celtic", ["Celtic", "Celsius", "Cellular"]],
  ["I'm not sure ___ to learn Irish or Scottish Gaelic.", "whether", ["whether", "if", "weather"]],
  ["I wonder ___ they're like Spanish and Portuguese.", "if", ["if", "that", "what"]],
  ["You could ask the teacher whether one is easier for ___.", "beginners", ["beginners", "beginnings", "begins"]],
  ["It depends ___ whether I want to live in Ireland.", "on", ["on", "of", "from"]],
  ["Do you know whether or ___ you'll stay?", "not", ["not", "no", "don't"]],
  ["___ I stay will depend on finding a job.", "Whether", ["Whether", "If", "That if"]],
  ["Whether you choose Irish ___ Gaelic, it'll be amazing.", "or", ["or", "and", "nor"]],
  ["…about whether minority languages should be ___.", "compulsory", ["compulsory", "compulsive", "competitive"]],
  ["That's always a hot ___.", "topic", ["topic", "tropic", "toxic"]],
  ["Opinions were ___.", "divided", ["divided", "divorced", "devised"]],
  ["…regardless ___ whether they plan to stay.", "of", ["of", "to", "for"]],
 ],
 ex2=[
  ["Whether we like it ___ not, prices are rising.", "or", ["or", "nor", "and"]],
  ["Call me ___ you need any help.", "if", ["if", "whether", "whether or not"]],
  ["We had a long discussion about ___ to move house.", "whether", ["whether", "if", "weather"]],
  ["The ___ was terrible, so we stayed at home.", "weather", ["weather", "whether", "wether"]],
  ["She asked me ___ I could help her with her homework.", "if", ["if", "that", "what"]],
  ["Barcelona is a ___ city — you hear many languages.", "multilingual", ["multilingual", "multiple", "multilevel"]],
  ["I can't decide whether ___ accept the job.", "to", ["to", "for", "if"]],
  ["Basque is a ___ language in Spain.", "minority", ["minority", "minor of", "minimal"]],
 ],
 falar=[
  ["I'm not sure whether to learn Irish or Scottish Gaelic.", "Não sei se aprendo irlandês ou gaélico escocês.", "No sé si aprender irlandés o gaélico escocés."],
  ["I wonder if they're like Spanish and Portuguese.", "Eu me pergunto se são como o espanhol e o português.", "Me pregunto si son como el castellano y el portugués."],
  ["You could ask the teacher whether one is easier for beginners.", "Você poderia perguntar ao professor se um deles é mais fácil para iniciantes.", "Podrías preguntarle al profesor si alguno es más fácil para principiantes."],
  ["It depends on whether I want to live in Ireland or Scotland.", "Depende de se eu quero morar na Irlanda ou na Escócia.", "Depende de si quiero vivir en Irlanda o en Escocia."],
  ["Do you know whether or not you'll stay after the course?", "Você sabe se vai ficar ou não depois do curso?", "¿Sabes si te vas a quedar o no después del curso?"],
  ["Whether I stay will depend on finding a job.", "Se vou ficar vai depender de arranjar um emprego.", "Que me quede dependerá de encontrar trabajo."],
  ["Whether you choose Irish or Gaelic, it'll be an amazing experience.", "Quer você escolha irlandês ou gaélico, vai ser uma experiência incrível.", "Elijas irlandés o gaélico, será una experiencia increíble."],
  ["There was a debate about whether minority languages should be compulsory.", "Houve um debate sobre se as línguas minoritárias deveriam ser obrigatórias.", "Hubo un debate sobre si las lenguas minoritarias deberían ser obligatorias."],
  ["Opinions were divided.", "As opiniões ficaram divididas.", "Había opiniones para todo."],
  ["Whether we like it or not, it's a question every multilingual region has to face.", "Gostemos ou não, é uma questão que toda região multilíngue tem que enfrentar.", "Nos guste o no, es una cuestión a la que se enfrenta toda región multilingüe."],
 ],
 trans=[
  ["neg", "I know whether I'll stay.", ["I don't know whether I'll stay.", "I do not know whether I'll stay."]],
  ["perg", "The teacher said one is easier.", ["Did the teacher say one is easier?"]],
  ["sujeito", "I'm not sure whether to learn Irish.", ["My friend isn't sure whether to learn Irish."], "My friend"],
  ["corrigir", "I'm not sure if to learn Irish or Gaelic.", ["I'm not sure whether to learn Irish or Gaelic."]],
  ["corrigir", "It depends on if I find a job.", ["It depends on whether I find a job."]],
  ["corrigir", "I don't know if or not I'll stay.", ["I don't know whether or not I'll stay.", "I don't know whether I'll stay or not."]],
  ["corrigir", "If I stay will depend on my job.", ["Whether I stay will depend on my job."]],
  ["completar", "(…iniciantes) …___", ["beginners"]],
  ["completar", "(…um assunto polêmico) …a hot ___", ["topic"]],
  ["completar", "(…línguas minoritárias) …minority ___", ["languages"]],
 ],
))

L.append(dict(
 id=1068, tit="I was so embarrassed — I said I was 'constipated'!", pt="Falsos cognatos para falantes de português e espanhol: actually, eventually, embarrassed, constipated, pretend, attend, assist, sensible, sympathetic, library, carpet, exit, push, realise, parents, discuss", es="Falsos amigos para hablantes de portugués y español: actually, eventually, embarrassed, constipated, pretend, attend, assist, sensible, sympathetic, library, carpet, exit, push, realise, parents, discuss", en="False friends for Portuguese and Spanish speakers: actually, eventually, embarrassed, constipated, pretend, attend, assist, sensible, sympathetic, library, carpet, exit, push, realise, parents, discuss",
 cenas=[dict(pt="Na farmácia", es="En la farmacia", en="At the chemist's"), dict(pt="Na biblioteca", es="En la biblioteca", en="At the library")],
 dlg=[
  ["Paula", "I had the most embarrassing moment in London. I went to the chemist's with a cold and said I was \"constipated\".", "Passei o momento mais constrangedor em Londres. Fui à farmácia com um resfriado e disse que estava \"constipated\".", "Tuve el momento más vergonzoso en Londres. Fui a la farmacia con un resfriado y dije que estaba \"constipated\"."],
  ["Liam", "Oh no! In English that means you can't go to the toilet!", "Ah, não! Em inglês isso significa que você não consegue ir ao banheiro!", "¡Ay, no! ¡En inglés eso significa que no puedes ir al baño!"],
  ["Paula", "I know — now! The pharmacist gave me a very strange look and offered me some pills for my stomach.", "Agora eu sei! A farmacêutica me olhou de um jeito muito estranho e me ofereceu uns comprimidos para o estômago.", "¡Ahora lo sé! La farmacéutica me miró muy raro y me ofreció unas pastillas para el estómago."],
  ["Liam", "And you also told me you were \"embarazada\" the other day…", "E você também me disse que estava \"embarazada\" outro dia…", "Y el otro día también me dijiste que estabas \"embarrassed\"…"],
  ["Paula", "That's different! In English, \"embarrassed\" means you feel silly or ashamed, not pregnant. False friends are everywhere!", "Isso é diferente! Em inglês, \"embarrassed\" significa que você se sente sem graça ou envergonhado, não grávida. Os falsos cognatos estão por toda parte!", "¡Eso es distinto! En inglés, \"embarrassed\" significa que te da vergüenza, no que estás embarazada. ¡Los falsos amigos están por todas partes!"],
  ["Liam", "What other ones have you found?", "Que outros você já encontrou?", "¿Qué otros has encontrado?"],
  ["Paula", "\"Actually\" doesn't mean \"currently\", \"eventually\" means \"in the end\", and \"pretend\" means to act as if something is true, not to intend.", "\"Actually\" não significa \"atualmente\", \"eventually\" significa \"no fim\", e \"pretend\" significa fingir, não pretender.", "\"Actually\" no significa \"actualmente\", \"eventually\" significa \"al final\" y \"pretend\" significa fingir, no pretender."],
  ["Liam", "And \"sensible\" means practical and reasonable — not sensitive. I'll make you a list!", "E \"sensible\" significa prático e sensato — não sensível. Vou fazer uma lista para você!", "Y \"sensible\" significa sensato y práctico, no sensible. ¡Te hago una lista!"],
 ],
 cena2=[
  ["Paula", "Excuse me, I'm looking for the library. I want to buy a book.", "Com licença, estou procurando a \"library\". Quero comprar um livro.", "Perdone, busco la \"library\". Quiero comprar un libro."],
  ["Local", "Ah, you mean a bookshop! A library is where you borrow books for free.", "Ah, você quer dizer uma livraria! \"Library\" é onde você pega livros emprestados de graça.", "¡Ah, quiere decir una librería! Una \"library\" es donde se toman libros prestados gratis."],
  ["Paula", "Oh! Thank you. My parents — I mean, my relatives — always told me English was easy!", "Ah! Obrigada. Os meus \"parents\" — quer dizer, os meus parentes — sempre me disseram que inglês era fácil!", "¡Ah! Gracias. Mis \"parents\"… o sea, mis familiares, ¡siempre me dijeron que el inglés era fácil!"],
  ["Local", "Ha! Don't worry. Even native speakers get confused sometimes.", "Ha! Não se preocupe. Até os nativos se confundem às vezes.", "¡Ja! No se preocupe. Hasta los nativos se lían a veces."],
 ],
 voc=[
  ["embarrassing", "constrangedor", "vergonzoso", "making you feel silly"],
  ["chemist's", "farmácia", "farmacia", "a shop selling medicine (UK)"],
  ["constipated", "com prisão de ventre", "estreñido", "unable to empty your bowels easily (NOT having a cold)"],
  ["pharmacist", "farmacêutico", "farmacéutico", "a person who prepares medicine"],
  ["pill", "comprimido", "pastilla", "a small tablet of medicine"],
  ["embarrassed", "envergonhado, sem graça", "avergonzado", "feeling silly (NOT pregnant)"],
  ["ashamed", "envergonhado (culpa)", "avergonzado (culpa)", "feeling guilty about something wrong"],
  ["false friend", "falso cognato", "falso amigo", "a word that looks similar but has a different meaning"],
  ["eventually", "finalmente, no fim", "al final, finalmente", "in the end (NOT 'possibly')"],
  ["pretend", "fingir", "fingir", "act as if something is true (NOT 'intend')"],
  ["sensible", "sensato", "sensato", "practical and reasonable (NOT 'sensitive')"],
  ["library", "biblioteca", "biblioteca", "where you borrow books (NOT 'bookshop')"],
  ["bookshop", "livraria", "librería", "a shop that sells books"],
  ["parents", "pais (pai e mãe)", "padres", "mother and father (NOT 'relatives')"],
  ["relatives", "parentes", "parientes, familiares", "members of your family"],
  ["get confused", "se confundir", "liarse, confundirse", "be unable to understand"],
 ],
 gram=dict(
  pt="<b>Falsos cognatos comuns</b><br>• <i>actually</i> = na verdade (atualmente = <i>currently</i>)<br>• <i>eventually</i> = finalmente (eventualmente = <i>possibly / occasionally</i>)<br>• <i>pretend</i> = fingir (pretender = <i>intend</i>)<br>• <i>embarrassed</i> = envergonhado (grávida = <i>pregnant</i>)<br>• <i>constipated</i> = com prisão de ventre (resfriado = <i>have a cold</i>)" + HR +
     "<b>Mais falsos cognatos</b><br>• <i>sensible</i> = sensato (sensível = <i>sensitive</i>)<br>• <i>library</i> = biblioteca (livraria = <i>bookshop</i>)<br>• <i>parents</i> = pais (parentes = <i>relatives</i>)<br>• <i>attend</i> = frequentar (atender = <i>answer / serve</i>) · <i>assist</i> = ajudar (assistir = <i>watch</i>)" + HR +
     "<b>Ainda mais</b><br>• <i>push</i> = empurrar (puxar = <i>pull</i>) · <i>exit</i> = saída (sucesso = <i>success</i>) · <i>carpet</i> = tapete (carpete) · <i>realise</i> = perceber (realizar = <i>carry out / achieve</i>) · <i>discuss</i> = debater (discutir/brigar = <i>argue</i>) · <i>sympathetic</i> = compreensivo (simpático = <i>friendly / nice</i>)" + HR +
     "<b>Dica</b>: na dúvida, consulte um dicionário monolíngue ou procure exemplos de uso",
  es="<b>Falsos amigos comunes</b><br>• <i>actually</i> = en realidad (actualmente = <i>currently</i>)<br>• <i>eventually</i> = al final (eventualmente = <i>possibly / occasionally</i>)<br>• <i>pretend</i> = fingir (pretender = <i>intend</i>)<br>• <i>embarrassed</i> = avergonzado (embarazada = <i>pregnant</i>)<br>• <i>constipated</i> = estreñido (constipado = <i>have a cold</i>)" + HR +
     "<b>Más falsos amigos</b><br>• <i>sensible</i> = sensato (sensible = <i>sensitive</i>)<br>• <i>library</i> = biblioteca (librería = <i>bookshop</i>)<br>• <i>parents</i> = padres (parientes = <i>relatives</i>)<br>• <i>attend</i> = asistir a (atender = <i>answer / serve</i>) · <i>assist</i> = ayudar (asistir a = <i>attend</i>)" + HR +
     "<b>Aún más</b><br>• <i>push</i> = empujar (pulsar / tirar = <i>press / pull</i>) · <i>exit</i> = salida (éxito = <i>success</i>) · <i>carpet</i> = alfombra (carpeta = <i>folder</i>) · <i>realise</i> = darse cuenta (realizar = <i>carry out</i>) · <i>discuss</i> = hablar de (discutir/pelear = <i>argue</i>) · <i>sympathetic</i> = comprensivo (simpático = <i>friendly / nice</i>)" + HR +
     "<b>Consejo</b>: en caso de duda, consulta un diccionario monolingüe o busca ejemplos de uso",
  en="<i>actually · eventually · pretend · embarrassed · constipated</i>" + HR +
     "<i>sensible · library · parents · attend · assist</i>" + HR +
     "<i>push · exit · carpet · realise · discuss · sympathetic</i>" + HR +
     "Check a monolingual dictionary",
 ),
 leitura=dict(
  tit="Faux amis: when words lie",
  texto="When Spanish or Portuguese speakers start learning English, they often feel encouraged by the large number of familiar words. \"Hospital\", \"animal\", \"natural\", \"important\", \"information\" — thousands of English words come from Latin, often through French, and look very similar in Romance languages. Linguists call these related words \"cognates\", and they can be a great help to learners.\nUnfortunately, not all similar-looking words mean the same thing. Some have the same origin but developed different meanings over the centuries; others look alike purely by coincidence. These are known as \"false friends\", from the French \"faux amis\", a term popularised by a 1928 book by the French authors Maxime Koessler and Jules Derocquigny.\nSome false friends are simply confusing. A Spanish speaker who says \"I'm going to assist the conference\" means \"attend\", but an English speaker will understand \"help\". A Portuguese speaker who says \"I pretend to study medicine\" means \"intend\", but sounds as if they are planning to fake it. Others can be genuinely embarrassing, like the famous confusion between \"embarazada\" and \"embarrassed\", or \"constipado\" and \"constipated\".\nThere are also \"partial\" false friends, which share one meaning but not others. \"Education\" in English refers mainly to teaching and learning, whereas \"educación\" in Spanish and \"educação\" in Portuguese can also mean good manners. So saying that someone \"has no education\" in English suggests they didn't go to school, not that they are rude.\nThe risk works both ways. English speakers learning Spanish often order \"una carpeta\" in a shop when they want a carpet, or describe someone \"sensible\" when they mean sensible.\nThe best defence is awareness. Many textbooks now include lists of the most common false friends for speakers of particular languages. Reading widely, noticing words in context and checking a good monolingual dictionary when something seems strange can save learners a lot of embarrassment — and give them some very good stories to tell.",
  perguntas=[
   ["What are cognates?", "related words that look similar in different languages", ["related words that look similar in different languages", "words with no meaning", "words that rhyme"]],
   ["Where does the term \"false friends\" come from?", "the French \"faux amis\"", ["the French \"faux amis\"", "an English dictionary", "a Spanish poem"]],
   ["What does an English speaker understand by \"assist the conference\"?", "help the conference", ["help the conference", "attend the conference", "cancel the conference"]],
   ["What is a \"partial\" false friend?", "a word that shares one meaning but not others", ["a word that shares one meaning but not others", "a word that is half English", "a word with no translation"]],
   ["What is the best defence against false friends?", "awareness, reading widely and checking a monolingual dictionary", ["awareness, reading widely and checking a monolingual dictionary", "never using similar words", "speaking only in your own language"]],
  ],
  glossario=[["cognate", "cognato", "cognado", "a word with the same origin as another"], ["Romance languages", "línguas românicas", "lenguas romances", "languages from Latin: Spanish, Portuguese, French…"], ["coincidence", "coincidência", "coincidencia", "a chance occurrence"], ["fake (v)", "fingir, falsificar", "fingir, falsificar", "pretend; make something false"], ["awareness", "consciência", "conciencia", "knowing about something"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva uma história curta e divertida (cerca de 120 palavras) sobre um mal-entendido causado por falsos cognatos (real ou inventado). Use pelo menos seis falsos cognatos da lição corretamente e explique pelo menos dois erros.",
   es="Escribe una historia corta y divertida (unas 120 palabras) sobre un malentendido causado por falsos amigos (real o inventado). Usa correctamente al menos seis falsos amigos de la lección y explica al menos dos errores.",
   en="Write a short, funny story (about 120 words) about a misunderstanding caused by false friends (real or invented). Use at least six false friends from the lesson correctly and explain at least two mistakes."),
  min=110, usar=["actually", "pretend", "intend", "embarrassed", "attend", "sensible", "eventually", "library", "realised"],
  modelo="When my cousin Lucas arrived in Dublin, he went to a job interview at a hotel. The manager asked about his plans, and Lucas proudly said, \"I pretend to stay in Ireland for five years.\" The manager looked confused — he thought Lucas was going to fake it! Actually, Lucas meant \"intend\".\nThen Lucas said he had \"assisted\" a hotel management course in Brazil. The manager asked who he had helped. Lucas was so embarrassed! He had meant that he attended the course.\nLuckily, the manager was very sympathetic and sensible. He explained the mistakes and laughed. Eventually, Lucas got the job.\nThe next day, he went to the library to borrow an English grammar book. He realised that false friends can be dangerous!",
  dicas=dict(pt="When my… arrived in…, he… · The manager asked…, and… proudly said, \"I pretend to…\" · The manager looked confused — he thought… · Actually, … meant \"intend\" · Then… said he had \"assisted\"… · … was so embarrassed! He had meant that he attended… · Luckily, the manager was very sympathetic and sensible · Eventually, … got the job · …went to the library to… · He realised that…", es="When my… arrived in…, he… · The manager asked…, and… proudly said, \"I pretend to…\" · The manager looked confused — he thought… · Actually, … meant \"intend\" · Then… said he had \"assisted\"… · … was so embarrassed! He had meant that he attended… · Luckily, the manager was very sympathetic and sensible · Eventually, … got the job · …went to the library to… · He realised that…", en="When my… arrived in…, he… · The manager asked…, and… proudly said, \"I pretend to…\" · The manager looked confused — he thought… · Actually, … meant \"intend\" · Then… said he had \"assisted\"… · … was so embarrassed! He had meant that he attended… · Luckily, the manager was very sympathetic and sensible · Eventually, … got the job · …went to the library to… · He realised that…"),
 ),
 ex=[
  ["I had the most ___ moment in London.", "embarrassing", ["embarrassing", "pregnant", "embraced"]],
  ["I went to the ___ with a cold.", "chemist's", ["chemist's", "chemistry", "chemical"]],
  ["In English, \"___\" means you can't go to the toilet.", "constipated", ["constipated", "cold", "flu"]],
  ["The ___ gave me a very strange look.", "pharmacist", ["pharmacist", "pharmacy", "farmer"]],
  ["She offered me some ___ for my stomach.", "pills", ["pills", "piles", "peels"]],
  ["\"Embarrassed\" means you feel silly, not ___.", "pregnant", ["pregnant", "embarrassed", "ashamed"]],
  ["False ___ are everywhere!", "friends", ["friends", "cognates of", "fiends"]],
  ["\"___\" means \"in the end\".", "Eventually", ["Eventually", "Possibly", "Actually"]],
  ["\"___\" means to act as if something is true.", "Pretend", ["Pretend", "Intend", "Attend"]],
  ["\"___\" means practical and reasonable.", "Sensible", ["Sensible", "Sensitive", "Sensual"]],
  ["A ___ is where you borrow books for free.", "library", ["library", "bookshop", "librarian"]],
  ["You mean a ___ — where you buy books!", "bookshop", ["bookshop", "library", "bookcase"]],
 ],
 ex2=[
  ["My ___ — my mother and father — live in Brazil.", "parents", ["parents", "relatives", "relations of"]],
  ["I have lots of ___: aunts, uncles and cousins.", "relatives", ["relatives", "parents", "relationships"]],
  ["More than 200 people ___ the conference.", "attended", ["attended", "assisted", "attempted"]],
  ["I didn't ___ I'd left my keys at home until I got to the door.", "realise", ["realise", "realize of", "carry out"]],
  ["___ the door to open it — don't pull!", "Push", ["Push", "Pull", "Press of"]],
  ["We need to ___ the problem calmly. (= talk about)", "discuss", ["discuss", "argue", "fight"]],
  ["She was very ___ when I told her about my problems.", "sympathetic", ["sympathetic", "nice of", "friendly of"]],
  ["Please leave the building by the nearest ___.", "exit", ["exit", "success", "exist"]],
 ],
 falar=[
  ["I had the most embarrassing moment in London.", "Passei o momento mais constrangedor em Londres.", "Tuve el momento más vergonzoso en Londres."],
  ["In English, constipated means you can't go to the toilet!", "Em inglês, constipated significa que você não consegue ir ao banheiro!", "¡En inglés, constipated significa que no puedes ir al baño!"],
  ["The pharmacist gave me a very strange look.", "A farmacêutica me olhou de um jeito muito estranho.", "La farmacéutica me miró muy raro."],
  ["Embarrassed means you feel silly or ashamed, not pregnant.", "Embarrassed significa que você se sente sem graça ou envergonhado, não grávida.", "Embarrassed significa que te da vergüenza, no que estás embarazada."],
  ["False friends are everywhere!", "Os falsos cognatos estão por toda parte!", "¡Los falsos amigos están por todas partes!"],
  ["Actually doesn't mean currently.", "Actually não significa atualmente.", "Actually no significa actualmente."],
  ["Pretend means to act as if something is true, not to intend.", "Pretend significa fingir, não pretender.", "Pretend significa fingir, no pretender."],
  ["Sensible means practical and reasonable — not sensitive.", "Sensible significa prático e sensato — não sensível.", "Sensible significa sensato y práctico, no sensible."],
  ["A library is where you borrow books for free.", "Library é onde você pega livros emprestados de graça.", "Una library es donde se toman libros prestados gratis."],
  ["Even native speakers get confused sometimes.", "Até os nativos se confundem às vezes.", "Hasta los nativos se lían a veces."],
 ],
 trans=[
  ["neg", "Embarrassed means pregnant.", ["Embarrassed doesn't mean pregnant.", "Embarrassed does not mean pregnant."]],
  ["perg", "You went to the chemist's.", ["Did you go to the chemist's?"]],
  ["sujeito", "I said I was constipated.", ["My friend said she was constipated."], "My friend"],
  ["corrigir", "I'm constipated — I've got a runny nose. (= a cold)", ["I've got a cold — I've got a runny nose."]],
  ["corrigir", "I pretend to study medicine next year. (= intend)", ["I intend to study medicine next year."]],
  ["corrigir", "I assisted the conference in Madrid. (= went to)", ["I attended the conference in Madrid."]],
  ["corrigir", "I bought this book at the library.", ["I bought this book at the bookshop.", "I borrowed this book from the library."]],
  ["completar", "(…falsos cognatos) …false ___", ["friends"]],
  ["completar", "(…a farmacêutica) …the ___", ["pharmacist"]],
  ["completar", "(…os meus parentes) …my ___", ["relatives"]],
 ],
))

L.append(dict(
 id=1069, tit="Reading and writing: an informal email giving advice", pt="Leitura e escrita: e-mail informal com conselhos (aprender uma língua) — abertura amigável, reagir à notícia, conselhos com If I were you…, You could…, Why don't you…?, It's worth…, Make sure you…, phrasal verbs e expressões informais, encerramento caloroso", es="Lectura y escritura: correo informal con consejos (aprender un idioma) — saludo amistoso, reaccionar a la noticia, consejos con If I were you…, You could…, Why don't you…?, It's worth…, Make sure you…, phrasal verbs y expresiones informales, despedida cálida", en="Reading and writing: an informal email giving advice (learning a language) — friendly opening, reacting to news, advice with If I were you…, You could…, Why don't you…?, It's worth…, Make sure you…, phrasal verbs and informal expressions, warm closing",
 cenas=[dict(pt="O e-mail do primo", es="El correo del primo", en="The cousin's email"), dict(pt="Revisando a resposta", es="Revisando la respuesta", en="Checking the reply")],
 dlg=[
  ["Haizea", "My cousin Tiago has emailed me. He's moving to Toronto next year and wants advice on improving his English quickly.", "O meu primo Tiago me mandou um e-mail. Ele vai se mudar para Toronto no ano que vem e quer conselhos para melhorar o inglês rapidamente.", "Mi primo Tiago me ha escrito un correo. Se muda a Toronto el año que viene y quiere consejos para mejorar su inglés rápido."],
  ["Ibai", "Lucky him! What's his level?", "Que sorte! Qual é o nível dele?", "¡Qué suerte! ¿Qué nivel tiene?"],
  ["Haizea", "About B1, I think. He can get by, but he's worried about understanding people at work.", "Uns B1, acho. Ele se vira, mas está preocupado em entender as pessoas no trabalho.", "Un B1, creo. Se defiende, pero le preocupa entender a la gente en el trabajo."],
  ["Ibai", "Since he's family, you can write in an informal style — contractions, phrasal verbs, a few jokes.", "Como ele é da família, você pode escrever num estilo informal — contrações, phrasal verbs, algumas piadas.", "Como es familia, puedes escribir en estilo informal: contracciones, phrasal verbs, alguna broma."],
  ["Haizea", "Good. I'll start by congratulating him, then give him my top tips.", "Ótimo. Vou começar dando os parabéns, depois passo as minhas melhores dicas.", "Bien. Empezaré felicitándole y luego le daré mis mejores consejos."],
  ["Ibai", "Organise them in paragraphs. And use different structures: \"If I were you…\", \"Why don't you…?\", \"It's worth…\".", "Organize em parágrafos. E use estruturas diferentes: \"If I were you…\", \"Why don't you…?\", \"It's worth…\".", "Organízalos en párrafos. Y usa estructuras distintas: \"If I were you…\", \"Why don't you…?\", \"It's worth…\"."],
  ["Haizea", "My first tip is to watch Canadian TV series with English subtitles.", "A minha primeira dica é assistir a séries canadenses com legendas em inglês.", "Mi primer consejo es ver series canadienses con subtítulos en inglés."],
  ["Ibai", "Great idea. And finish with something warm, like \"Let me know how it goes!\"", "Ótima ideia. E termine com algo caloroso, como \"Me conta como vai ser!\"", "Muy buena idea. Y termina con algo cariñoso, como \"¡Ya me contarás qué tal!\""],
 ],
 cena2=[
  ["Haizea", "Does this sound too formal? \"I would recommend that you obtain a library card.\"", "Isso soa formal demais? \"I would recommend that you obtain a library card.\"", "¿Esto suena demasiado formal? \"I would recommend that you obtain a library card\"."],
  ["Ibai", "A bit! Try \"You should get a library card.\"", "Um pouco! Tente \"You should get a library card.\"", "¡Un poco! Prueba con \"You should get a library card\"."],
  ["Haizea", "Much better. And I'll sign off with \"Lots of love\" instead of \"Yours sincerely\".", "Muito melhor. E vou terminar com \"Lots of love\" em vez de \"Yours sincerely\".", "Mucho mejor. Y me despido con \"Lots of love\" en lugar de \"Yours sincerely\"."],
  ["Ibai", "Perfect. He'll love it.", "Perfeito. Ele vai adorar.", "Perfecto. Le va a encantar."],
 ],
 voc=[
  ["email (v)", "mandar e-mail", "escribir un correo", "send an email"],
  ["advice", "conselho(s)", "consejo(s)", "suggestions about what to do"],
  ["lucky him", "que sorte a dele", "qué suerte tiene", "he is fortunate"],
  ["get by", "se virar", "defenderse", "manage with basic language"],
  ["informal style", "estilo informal", "estilo informal", "relaxed, friendly language"],
  ["contraction", "contração", "contracción", "a short form like I'm or don't"],
  ["congratulate", "parabenizar", "felicitar", "say well done"],
  ["top tips", "melhores dicas", "mejores consejos", "most useful pieces of advice"],
  ["If I were you", "se eu fosse você", "yo que tú", "giving advice"],
  ["It's worth + -ing", "vale a pena", "vale la pena", "it's useful to"],
  ["subtitles", "legendas", "subtítulos", "words on screen showing what is said"],
  ["warm", "caloroso", "cariñoso, cálido", "friendly and kind"],
  ["Let me know how it goes", "me conta como vai ser", "ya me contarás qué tal", "a friendly closing"],
  ["obtain", "obter (formal)", "obtener (formal)", "get (formal)"],
  ["library card", "carteirinha da biblioteca", "carné de biblioteca", "a card that lets you borrow books"],
  ["sign off", "despedir-se (no final)", "despedirse (al final)", "end a letter or email"],
 ],
 gram=dict(
  pt="<b>Estrutura do e-mail informal</b><br>• <b>Abertura</b>: <i>Hi Tiago! · Great to hear from you!</i><br>• <b>Reagir à notícia</b>: <i>Congratulations on… · I'm so happy for you!</i><br>• <b>Conselhos</b> (um por parágrafo)<br>• <b>Fechamento</b>: <i>Let me know how it goes! · Good luck! · Lots of love / Take care / Speak soon</i>" + HR +
     "<b>Dar conselhos</b><br>• <i>If I were you, I'd… · You could / should… · Why don't you…? · It's worth + -ing · Make sure you… · Don't forget to… · Try + -ing</i>" + HR +
     "<b>Estilo informal</b><br>• Contrações: <i>I'm, you'll, don't</i> · Phrasal verbs: <i>pick up, brush up on, get by, sign up for</i><br>• Palavras simples: <i>get</i> (não <i>obtain</i>), <i>help</i> (não <i>assist</i>), <i>tell</i> (não <i>inform</i>)" + HR +
     "<b>Evite</b><br>• ✘ <i>Dear Sir · Yours faithfully · I would recommend that you obtain…</i> num e-mail para família/amigos",
  es="<b>Estructura del correo informal</b><br>• <b>Saludo</b>: <i>Hi Tiago! · Great to hear from you!</i><br>• <b>Reaccionar a la noticia</b>: <i>Congratulations on… · I'm so happy for you!</i><br>• <b>Consejos</b> (uno por párrafo)<br>• <b>Despedida</b>: <i>Let me know how it goes! · Good luck! · Lots of love / Take care / Speak soon</i>" + HR +
     "<b>Dar consejos</b><br>• <i>If I were you, I'd… · You could / should… · Why don't you…? · It's worth + -ing · Make sure you… · Don't forget to… · Try + -ing</i>" + HR +
     "<b>Estilo informal</b><br>• Contracciones: <i>I'm, you'll, don't</i> · Phrasal verbs: <i>pick up, brush up on, get by, sign up for</i><br>• Palabras sencillas: <i>get</i> (no <i>obtain</i>), <i>help</i> (no <i>assist</i>), <i>tell</i> (no <i>inform</i>)" + HR +
     "<b>Evita</b><br>• ✘ <i>Dear Sir · Yours faithfully · I would recommend that you obtain…</i> en un correo a familia/amigos",
  en="<i>Hi…! · Congratulations on… · Let me know how it goes! · Lots of love</i>" + HR +
     "<i>If I were you… · You could… · Why don't you…? · It's worth + -ing · Make sure you…</i>" + HR +
     "Contractions · phrasal verbs · simple words" + HR +
     "✘ <i>Dear Sir · Yours faithfully</i> for friends",
 ),
 leitura=dict(
  tit="Model email: \"Tips for Toronto\"",
  texto="Hi Tiago!\nGreat to hear from you — and congratulations on the job in Toronto! I'm so happy for you. Your mum must be really proud (and a bit sad, of course).\nYou asked for some tips on improving your English before you go, so here are my favourites.\nFirst, if I were you, I'd start watching Canadian TV series and YouTube channels right now. Put the subtitles in English, not Portuguese — it's hard at first, but you'll pick up the accent and everyday expressions much faster. \"Schitt's Creek\" is a good one to start with, and it's really funny.\nSecond, why don't you find a language exchange partner online? There are loads of apps where you can chat with Canadians who want to learn Portuguese. You help them, they help you, and you might even make a friend before you arrive.\nThird, it's worth learning some work vocabulary now. Make sure you know how to talk about your job, introduce yourself in meetings and write short emails. Your future colleagues will be impressed!\nAlso, don't worry too much about mistakes. Canadians are famously polite, and they'll be happy you're making an effort. The important thing is to keep talking.\nFinally, when you get there, sign up for a local activity — a sports team, a choir, a volunteering group. It's the fastest way to make friends and practise without even noticing.\nThat's all for now. Let me know how it goes, and send me some photos of the snow!\nLots of love,\nHaizea\nP.S. Don't forget to buy a really warm coat. Toronto winters are no joke!",
  perguntas=[
   ["Why is Tiago going to Toronto?", "for a job", ["for a job", "on holiday", "to study medicine"]],
   ["What does Haizea suggest about subtitles?", "Use English subtitles, not Portuguese.", ["Use English subtitles, not Portuguese.", "Never use subtitles.", "Use Portuguese subtitles only."]],
   ["What is a language exchange partner?", "someone you help with their language while they help you", ["someone you help with their language while they help you", "a paid teacher", "a translation app"]],
   ["Why shouldn't Tiago worry about mistakes?", "Canadians are polite and will appreciate the effort.", ["Canadians are polite and will appreciate the effort.", "Mistakes don't exist in English.", "Nobody will talk to him."]],
   ["What does Haizea say in the P.S.?", "buy a really warm coat", ["buy a really warm coat", "learn French", "send her money"]],
  ],
  glossario=[["proud", "orgulhoso", "orgulloso", "pleased about someone's achievement"], ["language exchange", "intercâmbio de idiomas", "intercambio de idiomas", "practising languages with a partner"], ["loads of", "um monte de", "un montón de", "a lot of"], ["choir", "coral", "coro", "a group of singers"], ["P.S.", "P.S.", "P.D.", "something added at the end of a letter"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Responda (cerca de 170 palavras) a um amigo ou parente que vai morar fora e pediu dicas para melhorar o inglês (ou outra língua). Use um estilo informal, organize em parágrafos e use If I were you, Why don't you…?, It's worth + -ing, Make sure you…, You could…, Don't forget to… e alguns phrasal verbs.",
   es="Responde (unas 170 palabras) a un amigo o familiar que se va a vivir fuera y te ha pedido consejos para mejorar su inglés (u otro idioma). Usa un estilo informal, organiza en párrafos y usa If I were you, Why don't you…?, It's worth + -ing, Make sure you…, You could…, Don't forget to… y algunos phrasal verbs.",
   en="Reply (about 170 words) to a friend or relative who is moving abroad and has asked for tips on improving their English (or another language). Use an informal style, organise into paragraphs and use If I were you, Why don't you…?, It's worth + -ing, Make sure you…, You could…, Don't forget to… and some phrasal verbs."),
  min=160, usar=["Great to hear from you", "Congratulations", "If I were you", "Why don't you", "It's worth", "Make sure you", "You could", "Don't forget to", "pick up", "Let me know how it goes"],
  modelo="Hi Leire!\nGreat to hear from you! Congratulations on getting a place at the university in Manchester — that's brilliant news.\nYou asked how to prepare your English, so here are a few ideas.\nIf I were you, I'd start listening to British podcasts every day. Try ones about topics you love, like football or cooking. You'll pick up the accent and lots of everyday expressions without even trying.\nWhy don't you join an online conversation group? There are some free ones on weekday evenings, and the people are really friendly.\nIt's worth reading the news in English too. Just one article a day will help you brush up on your vocabulary before your classes start.\nMake sure you practise writing short academic texts, because you'll have a lot of essays. You could ask your English teacher to correct a few.\nAnd don't forget to relax! Everyone makes mistakes at the beginning, and the best way to learn is to talk to as many people as possible.\nLet me know how it goes, and send me photos of the city!\nLots of love,\nAmaia",
  dicas=dict(pt="Hi…! · Great to hear from you! Congratulations on… · You asked how to…, so here are a few ideas · If I were you, I'd… · You'll pick up… · Why don't you join…? · It's worth reading… · …help you brush up on… · Make sure you practise… · You could ask… · And don't forget to… · Let me know how it goes… · Lots of love,", es="Hi…! · Great to hear from you! Congratulations on… · You asked how to…, so here are a few ideas · If I were you, I'd… · You'll pick up… · Why don't you join…? · It's worth reading… · …help you brush up on… · Make sure you practise… · You could ask… · And don't forget to… · Let me know how it goes… · Lots of love,", en="Hi…! · Great to hear from you! Congratulations on… · You asked how to…, so here are a few ideas · If I were you, I'd… · You'll pick up… · Why don't you join…? · It's worth reading… · …help you brush up on… · Make sure you practise… · You could ask… · And don't forget to… · Let me know how it goes… · Lots of love,"),
 ),
 ex=[
  ["My cousin Tiago has ___ me.", "emailed", ["emailed", "mailed of", "emailing"]],
  ["He wants ___ on improving his English quickly.", "advice", ["advice", "advise", "advices"]],
  ["Lucky ___! What's his level?", "him", ["him", "he", "his"]],
  ["He can get ___, but he's worried about work.", "by", ["by", "on", "up"]],
  ["You can write in an informal ___.", "style", ["style", "stile", "stall"]],
  ["I'll start by ___ him.", "congratulating", ["congratulating", "congratulate", "congratulation"]],
  ["…then give him my top ___.", "tips", ["tips", "tops", "taps"]],
  ["\"If I ___ you, I'd…\"", "were", ["were", "am", "will be"]],
  ["\"It's ___ learning some work vocabulary.\"", "worth", ["worth", "worthy", "worse"]],
  ["Watch Canadian TV series with English ___.", "subtitles", ["subtitles", "subjects", "titles"]],
  ["Finish with something ___, like \"Let me know how it goes!\"", "warm", ["warm", "worm", "warn"]],
  ["I'll sign ___ with \"Lots of love\".", "off", ["off", "out", "up"]],
 ],
 ex2=[
  ["Why ___ you find a language exchange partner?", "don't", ["don't", "not", "won't"]],
  ["Make ___ you know how to introduce yourself.", "sure", ["sure", "certain of", "safe"]],
  ["It's worth ___ some vocabulary before you go.", "learning", ["learning", "to learn", "learn"]],
  ["Don't forget ___ buy a warm coat!", "to", ["to", "for", "of"]],
  ["There are ___ of apps for practising English.", "loads", ["loads", "load", "loading"]],
  ["You should ___ a library card. (informal)", "get", ["get", "obtain", "acquire of"]],
  ["Her parents must be very ___ of her.", "proud", ["proud", "pride", "proudly"]],
  ["She sings in a ___ every Thursday.", "choir", ["choir", "chair", "chore"]],
 ],
 falar=[
  ["He's moving to Toronto next year and wants advice on improving his English.", "Ele vai se mudar para Toronto no ano que vem e quer conselhos para melhorar o inglês.", "Se muda a Toronto el año que viene y quiere consejos para mejorar su inglés."],
  ["He can get by, but he's worried about understanding people at work.", "Ele se vira, mas está preocupado em entender as pessoas no trabalho.", "Se defiende, pero le preocupa entender a la gente en el trabajo."],
  ["You can write in an informal style.", "Você pode escrever num estilo informal.", "Puedes escribir en estilo informal."],
  ["I'll start by congratulating him, then give him my top tips.", "Vou começar dando os parabéns, depois passo as minhas melhores dicas.", "Empezaré felicitándole y luego le daré mis mejores consejos."],
  ["Organise them in paragraphs.", "Organize em parágrafos.", "Organízalos en párrafos."],
  ["My first tip is to watch Canadian TV series with English subtitles.", "A minha primeira dica é assistir a séries canadenses com legendas em inglês.", "Mi primer consejo es ver series canadienses con subtítulos en inglés."],
  ["Finish with something warm, like \"Let me know how it goes!\"", "Termine com algo caloroso, como \"Me conta como vai ser!\"", "Termina con algo cariñoso, como \"¡Ya me contarás qué tal!\""],
  ["Does this sound too formal?", "Isso soa formal demais?", "¿Esto suena demasiado formal?"],
  ["Try \"You should get a library card.\"", "Tente \"You should get a library card.\"", "Prueba con \"You should get a library card\"."],
  ["I'll sign off with \"Lots of love\".", "Vou terminar com \"Lots of love\".", "Me despido con \"Lots of love\"."],
 ],
 trans=[
  ["neg", "This sounds too formal.", ["This doesn't sound too formal.", "This does not sound too formal."]],
  ["perg", "He can get by in English.", ["Can he get by in English?"]],
  ["sujeito", "I'll sign off with \"Lots of love\".", ["My sister will sign off with \"Lots of love\"."], "My sister"],
  ["corrigir", "If I was you, I'd watch films in English. (formal advice form)", ["If I were you, I'd watch films in English."]],
  ["corrigir", "It's worth to learn some vocabulary.", ["It's worth learning some vocabulary."]],
  ["corrigir", "He asked me for some advices.", ["He asked me for some advice."]],
  ["corrigir", "Why you don't join a conversation group?", ["Why don't you join a conversation group?"]],
  ["completar", "(…as minhas melhores dicas) …my top ___", ["tips"]],
  ["completar", "(…carteirinha da biblioteca) …a library ___", ["card"]],
  ["completar", "(…intercâmbio de idiomas) …a language ___", ["exchange"]],
 ],
))

L.append(dict(
 id=1070, tit="Review: language and communication", pt="Revisão da unidade 107", es="Repaso de la unidad 107", en="Unit 107 review",
 cenas=[dict(pt="O primeiro dia em Dublin", es="El primer día en Dublín", en="The first day in Dublin"), dict(pt="O mal-entendido", es="El malentendido", en="The misunderstanding")],
 dlg=[
  ["Amaia", "So, how was your first day at the Dublin office? You survived, didn't you?", "E aí, como foi o seu primeiro dia no escritório de Dublin? Você sobreviveu, não foi?", "¿Qué tal tu primer día en la oficina de Dublín? Has sobrevivido, ¿no?"],
  ["Oier", "Just about! Actually, the work was fine. Mind you, the accents were a challenge.", "Por pouco! Na verdade, o trabalho foi tranquilo. Porém, os sotaques foram um desafio.", "¡Por los pelos! La verdad es que el trabajo bien. Eso sí, los acentos fueron todo un reto."],
  ["Amaia", "I bet. Did you put your foot in it at all?", "Aposto. Você deu alguma bola fora?", "Me lo imagino. ¿Metiste la pata en algo?"],
  ["Oier", "Only once. I told my manager I'd \"assist\" the training session, and she thought I wanted to run it!", "Só uma vez. Eu disse à minha gerente que ia \"assist\" a sessão de treinamento, e ela achou que eu queria conduzi-la!", "Solo una vez. Le dije a mi jefa que iba a \"assist\" la sesión de formación, ¡y pensó que quería dirigirla!"],
  ["Amaia", "False friends again! Did you manage to explain?", "Falsos cognatos de novo! Você conseguiu explicar?", "¡Otra vez los falsos amigos! ¿Conseguiste explicarte?"],
  ["Oier", "Yes. I said, \"That's not what I meant — what I meant was that I'd attend it.\" We both laughed.", "Sim. Eu disse: \"Não foi isso que eu quis dizer — o que eu quis dizer foi que eu ia participar.\" Nós dois rimos.", "Sí. Le dije: \"No quería decir eso; lo que quería decir es que iba a asistir\". Nos reímos los dos."],
  ["Amaia", "Anyway, are you going to take Irish lessons while you're there?", "Enfim, você vai fazer aulas de irlandês enquanto estiver aí?", "Bueno, ¿vas a dar clases de irlandés mientras estés allí?"],
  ["Oier", "I'm not sure whether to start now or wait until I've settled in. At the end of the day, English comes first!", "Não sei se começo agora ou espero até me adaptar. No fim das contas, o inglês vem primeiro!", "No sé si empezar ya o esperar a instalarme. Al fin y al cabo, ¡el inglés va primero!"],
 ],
 cena2=[
  ["Amaia", "By the way, your mum says you haven't called her yet.", "Aliás, a sua mãe disse que você ainda não ligou para ela.", "Por cierto, tu madre dice que todavía no la has llamado."],
  ["Oier", "Hasn't she got my message? I sent one last night.", "Ela não recebeu a minha mensagem? Mandei uma ontem à noite.", "¿No le ha llegado mi mensaje? Le mandé uno anoche."],
  ["Amaia", "She did, but she said it sounded a bit short. I think she took it the wrong way.", "Recebeu, mas disse que pareceu um pouco seca. Acho que ela entendeu mal.", "Sí, pero dice que le pareció un poco seco. Creo que se lo tomó mal."],
  ["Oier", "Oh no. I'll call her tonight and make it clear I'm just exhausted, not upset.", "Ah, não. Vou ligar para ela hoje à noite e deixar claro que só estou exausto, não chateado.", "Vaya. La llamo esta noche y le dejo claro que solo estoy agotado, no enfadado."],
 ],
 voc=[
  ["just about", "por pouco, mais ou menos", "por los pelos", "only just"],
  ["actually", "na verdade", "en realidad", "in fact"],
  ["mind you", "porém", "eso sí", "however (adding a contrast)"],
  ["I bet", "aposto", "me lo imagino", "I'm sure"],
  ["put your foot in it", "dar uma bola fora", "meter la pata", "say something embarrassing"],
  ["assist", "ajudar, auxiliar", "ayudar", "help (NOT 'attend')"],
  ["run (a session)", "conduzir, dirigir", "dirigir, impartir", "lead or organise"],
  ["false friend", "falso cognato", "falso amigo", "a misleading similar word"],
  ["That's not what I meant", "não foi isso que eu quis dizer", "no quería decir eso", "correcting a misunderstanding"],
  ["attend", "participar de, frequentar", "asistir a", "go to an event"],
  ["anyway", "enfim", "bueno, en fin", "returning to the topic"],
  ["whether to", "se (devo)", "si (debo)", "if I should"],
  ["settle in", "se adaptar, se instalar", "instalarse, adaptarse", "become comfortable in a new place"],
  ["at the end of the day", "no fim das contas", "al fin y al cabo", "when everything is considered"],
  ["take sth the wrong way", "entender mal", "tomarse algo mal", "be offended by a misunderstanding"],
  ["make it clear", "deixar claro", "dejarlo claro", "explain so there is no doubt"],
 ],
 gram=dict(
  pt="<b>Marcadores do discurso</b><br>• <i>actually · mind you · by the way · anyway · as I was saying · I mean · basically · at the end of the day · on second thoughts</i>" + HR +
     "<b>Question tags e reply questions</b><br>• <i>You survived, didn't you? · I'm…, aren't I? · Let's…, shall we? · Nobody…, did they?</i><br>• <i>— I sent a message. — Did you? · — She hasn't called. — Hasn't she?</i>" + HR +
     "<b>if / whether</b><br>• <i>I'm not sure whether to… · It depends on whether… · whether or not · Whether we like it or not…</i>" + HR +
     "<b>Esclarecer e expressões</b><br>• <i>That's not what I meant · What I meant was… · take it the wrong way · make it clear · imply / infer</i><br>• <i>put your foot in it · get to the point · speak up · bring up · get across</i><br>• Falsos cognatos: <i>assist ≠ attend · actually ≠ currently · pretend ≠ intend</i>",
  es="<b>Marcadores del discurso</b><br>• <i>actually · mind you · by the way · anyway · as I was saying · I mean · basically · at the end of the day · on second thoughts</i>" + HR +
     "<b>Question tags y reply questions</b><br>• <i>You survived, didn't you? · I'm…, aren't I? · Let's…, shall we? · Nobody…, did they?</i><br>• <i>— I sent a message. — Did you? · — She hasn't called. — Hasn't she?</i>" + HR +
     "<b>if / whether</b><br>• <i>I'm not sure whether to… · It depends on whether… · whether or not · Whether we like it or not…</i>" + HR +
     "<b>Aclarar y expresiones</b><br>• <i>That's not what I meant · What I meant was… · take it the wrong way · make it clear · imply / infer</i><br>• <i>put your foot in it · get to the point · speak up · bring up · get across</i><br>• Falsos amigos: <i>assist ≠ attend · actually ≠ currently · pretend ≠ intend</i>",
  en="Discourse markers: <i>actually · mind you · by the way · anyway…</i>" + HR +
     "Tags and reply questions" + HR +
     "<i>whether to · depends on whether · whether or not</i>" + HR +
     "Clarifying · idioms · phrasal verbs · false friends",
 ),
 leitura=dict(
  tit="Globish: is simple English the future?",
  texto="English is now spoken by more non-native speakers than native ones. Estimates vary, but most experts agree that people who use English as a second or foreign language far outnumber those who grew up speaking it. In international business, science, tourism and diplomacy, a conversation in English very often takes place without a single native speaker present: a German engineer talking to a Brazilian client, a Japanese researcher emailing a Spanish colleague.\nIn the early 2000s, a retired French IBM executive, Jean-Paul Nerrière, noticed that non-native speakers often understood each other better than they understood native speakers. He proposed \"Globish\", a simplified version of English based on about 1,500 words and basic grammar, designed for international communication. Nerrière argued that native speakers often caused problems by speaking too fast, using idioms and cultural references, and assuming that everyone shared their background.\nGlobish was never an official language, and many linguists questioned whether such a limited vocabulary could really work in complex situations. But the idea behind it — that international English should be clear rather than clever — has been influential. Research on \"English as a Lingua Franca\" (ELF), led by scholars such as Jennifer Jenkins and Barbara Seidlhofer, has studied how non-native speakers successfully communicate in English, often prioritising mutual understanding over native-like correctness.\nInterestingly, this research suggests that native speakers may need training too. In some international meetings, native speakers are the hardest to understand: they use idioms like \"beat around the bush\" or \"get the wrong end of the stick\", speak with strong regional accents and rarely check whether they have been understood. Some companies now offer courses to help native English speakers adapt their language for global teams — slowing down, avoiding idioms and rephrasing when necessary.\nFor learners, the message is encouraging. The goal is not to sound exactly like a native speaker, but to communicate clearly and confidently with people from all over the world.",
  perguntas=[
   ["Who uses English more: native or non-native speakers?", "non-native speakers", ["non-native speakers", "native speakers", "the numbers are exactly equal"]],
   ["What was Globish?", "a simplified English of about 1,500 words for international use", ["a simplified English of about 1,500 words for international use", "an official UN language", "a type of computer code"]],
   ["What problems did Nerrière say native speakers caused?", "speaking fast, using idioms and cultural references", ["speaking fast, using idioms and cultural references", "speaking too slowly", "refusing to speak English"]],
   ["What does ELF research prioritise?", "mutual understanding over native-like correctness", ["mutual understanding over native-like correctness", "perfect British accents", "using as many idioms as possible"]],
   ["What is the encouraging message for learners?", "The goal is to communicate clearly, not sound native.", ["The goal is to communicate clearly, not sound native.", "Only natives can communicate well.", "Grammar doesn't matter at all."]],
  ],
  glossario=[["outnumber", "superar em número", "superar en número", "be more in number than"], ["executive", "executivo", "ejecutivo", "a senior manager"], ["lingua franca", "língua franca", "lengua franca", "a common language between speakers of different languages"], ["scholar", "estudioso, acadêmico", "académico, investigador", "a person who studies a subject in depth"], ["mutual", "mútuo", "mutuo", "shared by both sides"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um post de blog (cerca de 170 palavras) sobre a sua experiência aprendendo e usando inglês (ou outra língua). Use: três marcadores do discurso, duas question tags ou reply questions, whether, uma expressão para esclarecer mal-entendidos, duas expressões idiomáticas ou phrasal verbs de conversa e um falso cognato explicado.",
   es="Escribe una entrada de blog (unas 170 palabras) sobre tu experiencia aprendiendo y usando el inglés (u otro idioma). Usa: tres marcadores del discurso, dos question tags o reply questions, whether, una expresión para aclarar malentendidos, dos expresiones idiomáticas o phrasal verbs de conversación y un falso amigo explicado.",
   en="Write a blog post (about 170 words) about your experience learning and using English (or another language). Use: three discourse markers, two question tags or reply questions, whether, one expression for clarifying misunderstandings, two idioms or conversation phrasal verbs and one explained false friend."),
  min=160, usar=["Actually", "Mind you", "Anyway", "aren't I", "whether", "That's not what I meant", "put my foot in it", "speak up", "get my ideas across", "actually"],
  modelo="MY ENGLISH JOURNEY\nWhen I started learning English, I thought I'd never be able to have a real conversation. Actually, it took me less time than I expected. Mind you, I made some terrible mistakes along the way.\nThe worst was at my first job interview in English. I said I \"actually\" worked in a hospital, meaning that I currently worked there. The interviewer asked, \"So you don't work there any more?\" I had to say, \"That's not what I meant!\" I really put my foot in it.\nAt first, I was also too shy to speak up in meetings. I wasn't sure whether my English was good enough. Now I can get my ideas across clearly, and nobody laughs at my accent — well, not much!\nAnyway, the most important lesson I've learned is that communication matters more than perfection. I'm a much more confident speaker now, aren't I?\nIf you're learning a language, don't be afraid of mistakes. They make the best stories!",
  dicas=dict(pt="MY… JOURNEY · When I started learning…, I thought… · Actually, it took me… Mind you, I made… · The worst was… I said… meaning that… · The interviewer asked, \"…?\" I had to say, \"That's not what I meant!\" I really put my foot in it · At first, I was also too shy to speak up… I wasn't sure whether… · Now I can get my ideas across… · Anyway, the most important lesson… · I'm a much more confident speaker now, aren't I?", es="MY… JOURNEY · When I started learning…, I thought… · Actually, it took me… Mind you, I made… · The worst was… I said… meaning that… · The interviewer asked, \"…?\" I had to say, \"That's not what I meant!\" I really put my foot in it · At first, I was also too shy to speak up… I wasn't sure whether… · Now I can get my ideas across… · Anyway, the most important lesson… · I'm a much more confident speaker now, aren't I?", en="MY… JOURNEY · When I started learning…, I thought… · Actually, it took me… Mind you, I made… · The worst was… I said… meaning that… · The interviewer asked, \"…?\" I had to say, \"That's not what I meant!\" I really put my foot in it · At first, I was also too shy to speak up… I wasn't sure whether… · Now I can get my ideas across… · Anyway, the most important lesson… · I'm a much more confident speaker now, aren't I?"),
 ),
 ex=[
  ["You survived, ___ you?", "didn't", ["didn't", "did", "haven't"]],
  ["___, the work was fine. (= in fact)", "Actually", ["Actually", "Currently", "Eventually"]],
  ["___ you, the accents were a challenge.", "Mind", ["Mind", "Remind", "Mine"]],
  ["Did you put your ___ in it at all?", "foot", ["foot", "feet", "hand"]],
  ["I told my manager I'd \"___\" the training, and she thought I wanted to run it!", "assist", ["assist", "attend", "attain"]],
  ["False ___ again!", "friends", ["friends", "fiends", "friendships"]],
  ["That's not what I ___.", "meant", ["meant", "mean", "meaning"]],
  ["What I meant was that I'd ___ it.", "attend", ["attend", "assist", "attempt"]],
  ["I'm not sure ___ to start now or wait.", "whether", ["whether", "if", "weather"]],
  ["…or wait until I've settled ___.", "in", ["in", "on", "down of"]],
  ["At the ___ of the day, English comes first!", "end", ["end", "finish", "last"]],
  ["I think she took it the wrong ___.", "way", ["way", "side", "road"]],
 ],
 ex2=[
  ["— I've been offered a job in Cork. — ___ you? Congratulations!", "Have", ["Have", "Did", "Are"]],
  ["Nobody from the Dublin office called, ___ they?", "did", ["did", "didn't", "do"]],
  ["Stop beating around the ___ and tell me!", "bush", ["bush", "tree", "brush"]],
  ["Could you speak ___? I can't hear you.", "up", ["up", "out", "loud"]],
  ["She found it hard to get her ideas ___.", "across", ["across", "around", "over of"]],
  ["From his tone, I ___ he was angry.", "inferred", ["inferred", "implied", "infected"]],
  ["By the ___, have you seen my keys?", "way", ["way", "road", "time"]],
  ["Whether you like it ___ not, you have to go.", "or", ["or", "nor", "and"]],
 ],
 falar=[
  ["How was your first day? You survived, didn't you?", "Como foi o seu primeiro dia? Você sobreviveu, não foi?", "¿Qué tal tu primer día? Has sobrevivido, ¿no?"],
  ["Actually, the work was fine. Mind you, the accents were a challenge.", "Na verdade, o trabalho foi tranquilo. Porém, os sotaques foram um desafio.", "La verdad es que el trabajo bien. Eso sí, los acentos fueron todo un reto."],
  ["Did you put your foot in it at all?", "Você deu alguma bola fora?", "¿Metiste la pata en algo?"],
  ["False friends again!", "Falsos cognatos de novo!", "¡Otra vez los falsos amigos!"],
  ["That's not what I meant — what I meant was that I'd attend it.", "Não foi isso que eu quis dizer — o que eu quis dizer foi que eu ia participar.", "No quería decir eso; lo que quería decir es que iba a asistir."],
  ["I'm not sure whether to start now or wait until I've settled in.", "Não sei se começo agora ou espero até me adaptar.", "No sé si empezar ya o esperar a instalarme."],
  ["At the end of the day, English comes first!", "No fim das contas, o inglês vem primeiro!", "Al fin y al cabo, ¡el inglés va primero!"],
  ["By the way, your mum says you haven't called her yet.", "Aliás, a sua mãe disse que você ainda não ligou para ela.", "Por cierto, tu madre dice que todavía no la has llamado."],
  ["I think she took it the wrong way.", "Acho que ela entendeu mal.", "Creo que se lo tomó mal."],
  ["I'll make it clear I'm just exhausted, not upset.", "Vou deixar claro que só estou exausto, não chateado.", "Le dejo claro que solo estoy agotado, no enfadado."],
 ],
 trans=[
  ["neg", "My mum got my message.", ["My mum didn't get my message.", "My mum did not get my message."]],
  ["perg", "You'll take Irish lessons.", ["Will you take Irish lessons?"]],
  ["sujeito", "I'm not sure whether to start now.", ["My colleague isn't sure whether to start now."], "My colleague"],
  ["corrigir", "I'll assist the training session tomorrow. (= go to)", ["I'll attend the training session tomorrow."]],
  ["corrigir", "You survived, haven't you?", ["You survived, didn't you?"]],
  ["corrigir", "I'm not sure if to start now.", ["I'm not sure whether to start now."]],
  ["corrigir", "That's not what I wanted to say about the training. (more natural)", ["That's not what I meant about the training."]],
  ["completar", "(…sessão de treinamento) …the training ___", ["session"]],
  ["completar", "(…se adaptar) …settle ___", ["in"]],
  ["completar", "(…exausto) …___", ["exhausted"]],
 ],
))

ES = {
 "…uma bateria nova": "…una batería nueva",
 "…os meus óculos": "…mis gafas",
 "…fazer amigos": "…hacer amigos",
 "…iniciantes": "…principiantes",
 "…um assunto polêmico": "…un tema candente",
 "…línguas minoritárias": "…lenguas minoritarias",
 "…falsos cognatos": "…falsos amigos",
 "…a farmacêutica": "…la farmacéutica",
 "…os meus parentes": "…mis familiares",
 "…as minhas melhores dicas": "…mis mejores consejos",
 "…carteirinha da biblioteca": "…carné de biblioteca",
 "…intercâmbio de idiomas": "…intercambio de idiomas",
 "…sessão de treinamento": "…sesión de formación",
 "…se adaptar": "…instalarse",
 "…exausto": "…agotado",
}

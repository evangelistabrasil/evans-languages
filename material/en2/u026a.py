# Evans Languages — inglês v2 · A2 · Unidade 26 "Health and advice: should" · lições 251–255
L = []
HR = '<hr class="gram-sep">'

L.append(dict(
 id=251, tit="What's the matter?", pt="O corpo e os sintomas", es="El cuerpo y los síntomas", en="The body and symptoms",
 cenas=[dict(pt="No escritório", es="En la oficina", en="At the office"), dict(pt="Na escola", es="En el colegio", en="At school")],
 dlg=[
  ["Jess", "Are you OK, Tom? You look terrible. What's the matter?", "Você está bem, Tom? Você está com uma cara péssima. O que foi?", "¿Estás bien, Tom? Tienes muy mala cara. ¿Qué te pasa?"],
  ["Tom", "I don't feel well. I've got a headache and a sore throat.", "Não estou me sentindo bem. Estou com dor de cabeça e dor de garganta.", "No me encuentro bien. Me duele la cabeza y tengo dolor de garganta."],
  ["Jess", "Oh no. Have you got a temperature?", "Ah, não. Você está com febre?", "Oh, no. ¿Tienes fiebre?"],
  ["Tom", "I think so. I feel hot, and my whole body hurts.", "Acho que sim. Estou com calor, e o meu corpo todo dói.", "Creo que sí. Tengo calor y me duele todo el cuerpo."],
  ["Jess", "It sounds like flu. Lots of people have got it this week.", "Parece gripe. Muita gente pegou esta semana.", "Parece gripe. Mucha gente la tiene esta semana."],
  ["Tom", "And I've got a cough. Listen…", "E estou com tosse. Escuta…", "Y tengo tos. Escucha…"],
  ["Jess", "Please don't cough near me! Go home and go to bed.", "Por favor, não tosse perto de mim! Vai para casa e deita.", "¡Por favor, no tosas cerca de mí! Vete a casa y métete en la cama."],
  ["Tom", "You're right. I'll tell the boss and go home.", "Você tem razão. Vou avisar o chefe e ir para casa.", "Tienes razón. Se lo diré al jefe y me iré a casa."],
 ],
 cena2=[
  ["Teacher", "Leo, why aren't you eating your lunch?", "Leo, por que você não está comendo o seu lanche?", "Leo, ¿por qué no te comes la comida?"],
  ["Leo", "I've got a stomach ache, Miss.", "Estou com dor de barriga, professora.", "Me duele la tripa, señorita."],
  ["Teacher", "Oh dear. Have you got a pain anywhere else?", "Ai, coitado. Está doendo em mais algum lugar?", "Vaya. ¿Te duele algo más?"],
  ["Leo", "No, just my stomach. I ate too many sweets this morning.", "Não, só a barriga. Comi doce demais hoje de manhã.", "No, solo la tripa. Esta mañana comí demasiados caramelos."],
 ],
 voc=[
  ["What's the matter?", "O que foi? / O que você tem?", "¿Qué te pasa?", "what's wrong with you?"],
  ["You look terrible.", "Você está com uma cara péssima.", "Tienes muy mala cara.", "you look ill"],
  ["I don't feel well.", "Não estou me sentindo bem.", "No me encuentro bien.", "I feel ill"],
  ["headache", "dor de cabeça", "dolor de cabeza", "a pain in your head"],
  ["sore throat", "dor de garganta", "dolor de garganta", "a pain when you swallow"],
  ["temperature", "febre", "fiebre", "when your body is too hot"],
  ["hurt → hurts", "doer → dói", "doler → duele", "give pain"],
  ["whole body", "corpo todo", "todo el cuerpo", "all your body"],
  ["flu", "gripe", "gripe", "an illness with fever, pain and a cough"],
  ["cough", "tosse, tossir", "tos, toser", "a noise from your throat when you're ill"],
  ["go to bed", "deitar, ir para a cama", "meterse en la cama", "lie down to sleep or rest"],
  ["You're right.", "Você tem razão.", "Tienes razón.", "what you say is correct"],
  ["stomach ache", "dor de barriga", "dolor de tripa", "a pain in your stomach"],
  ["pain", "dor", "dolor", "a feeling that hurts"],
  ["anywhere else", "em mais algum lugar", "en algún otro sitio", "in another place"],
  ["too many sweets", "doce demais", "demasiados caramelos", "more sweets than is good"],
 ],
 gram=dict(
  pt="<b>Falar de sintomas</b><br>• <b>I've got</b> + doença/dor: <i>I've got <b>a</b> headache / <b>a</b> sore throat / <b>a</b> cough / <b>a</b> temperature / <b>a</b> cold / flu.</i><br>• <b>-ache</b>: <i>headache · stomach ache · toothache · backache · earache</i>" + HR +
     "<b>hurt</b> = doer<br>• <i>My head <b>hurts</b>. · My legs <b>hurt</b>. · My whole body <b>hurts</b>.</i><br>• Em inglês, a parte do corpo é o sujeito, com <b>my</b>: <i>My back hurts</i> (não <i>Hurts me the back</i>)" + HR +
     "<b>Perguntar</b><br>• <i>What's the matter? · What's wrong? · Are you OK? · Have you got a temperature? · Where does it hurt?</i>" + HR +
     "<b>feel</b><br>• <i>I don't feel well. · I feel sick.</i> (enjoado) <i>· I feel hot / cold / tired.</i>",
  es="<b>Hablar de síntomas</b><br>• <b>I've got</b> + enfermedad/dolor: <i>I've got <b>a</b> headache / <b>a</b> sore throat / <b>a</b> cough / <b>a</b> temperature / <b>a</b> cold / flu.</i><br>• <b>-ache</b>: <i>headache · stomach ache · toothache · backache · earache</i>" + HR +
     "<b>hurt</b> = doler<br>• <i>My head <b>hurts</b>. · My legs <b>hurt</b>. · My whole body <b>hurts</b>.</i><br>• En inglés, la parte del cuerpo es el sujeto, con <b>my</b>: <i>My back hurts</i> (no <i>Hurts me the back</i>)" + HR +
     "<b>Preguntar</b><br>• <i>What's the matter? · What's wrong? · Are you OK? · Have you got a temperature? · Where does it hurt?</i>" + HR +
     "<b>feel</b><br>• <i>I don't feel well. · I feel sick.</i> (mareado) <i>· I feel hot / cold / tired.</i>",
  en="<b>Symptoms</b>: <i>I've got a headache / a sore throat / a cough / a temperature / a cold / flu.</i> · <b>-ache</b>: <i>headache · stomach ache · toothache · backache</i>" + HR +
     "<b>hurt</b>: <i>My head hurts. · My whole body hurts.</i>" + HR +
     "<b>Asking</b>: <i>What's the matter? · What's wrong? · Where does it hurt?</i>" + HR +
     "<b>feel</b>: <i>I don't feel well. · I feel sick / hot / tired.</i>",
 ),
 leitura=dict(
  tit="Cold or flu?",
  texto="Every winter millions of people catch a cold or the flu. But how do you know which one you've got?\nA cold usually starts slowly. First you've got a sore throat, then a runny nose and a cough. You feel tired, but you can usually go to work or school. After about a week, you feel better.\nFlu is different. It starts very quickly — in a few hours. You've got a high temperature, a bad headache and your whole body hurts. You feel too tired to get out of bed. Flu can last two weeks, and old people and babies can get very ill.\nThe best way to stop both? Wash your hands often, don't touch your eyes and nose, and stay at home when you're ill. Your colleagues will thank you!",
  perguntas=[
   ["How does a cold usually start?", "slowly", ["slowly", "very quickly", "with a high temperature"]],
   ["How long does a cold usually last?", "about a week", ["about a week", "two weeks", "a few hours"]],
   ["Which illness starts in a few hours?", "flu", ["flu", "a cold", "both"]],
   ["Who can get very ill with flu?", "old people and babies", ["old people and babies", "teenagers", "nobody"]],
   ["What is one way to stop a cold or flu?", "wash your hands often", ["wash your hands often", "go to work", "touch your eyes"]],
  ],
  glossario=[["catch", "pegar (uma doença)", "coger, pillar", "get an illness"], ["runny nose", "nariz escorrendo", "nariz que moquea", "a nose with water coming out"], ["last", "durar", "durar", "continue for a time"], ["both", "os dois", "los dos", "the two"], ["colleagues", "colegas de trabalho", "compañeros de trabajo", "people you work with"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva uma mensagem para o seu chefe ou professor dizendo que você não vai trabalhar ou ir à aula hoje porque está doente (cerca de 70 palavras). Descreva os seus sintomas.",
   es="Escribe un mensaje a tu jefe o profesor diciendo que hoy no vas a trabajar o a clase porque estás enfermo (unas 70 palabras). Describe tus síntomas.",
   en="Write a message to your boss or teacher saying you won't go to work or class today because you're ill (about 70 words). Describe your symptoms."),
  min=60, usar=["I don't feel well", "I've got", "hurts", "I'll"],
  modelo="Dear Mrs Lopes, I'm sorry, but I can't come to work today. I don't feel well at all. I've got a high temperature and a very sore throat, and my whole body hurts. I think it's flu, because my sister had the same symptoms last week. I'm going to stay in bed and drink lots of water. I'll check my emails this afternoon, and I'll call you tomorrow morning. Thank you for understanding. Best wishes, Ana",
  dicas=dict(pt="I don't feel well; I've got a…; My … hurts; I'll + o que vai fazer; fecho educado.", es="I don't feel well; I've got a…; My … hurts; I'll + lo que vas a hacer; despedida educada.", en="I don't feel well; I've got a…; My … hurts; I'll + what you'll do; a polite ending."),
 ),
 ex=[
  ["You look terrible. What's the ___?", "matter", ["matter", "problem's", "wrong"]],
  ["I don't feel ___.", "well", ["well", "good", "fine's"]],
  ["I've got a headache and a sore ___.", "throat", ["throat", "threat", "thought"]],
  ["Have you got a ___?", "temperature", ["temperature", "temper", "temperate"]],
  ["My whole body ___.", "hurts", ["hurts", "hurt", "pains"]],
  ["It sounds ___ flu.", "like", ["like", "as", "how"]],
  ["And I've got a ___.", "cough", ["cough", "cought", "coff"]],
  ["Go home and go to ___.", "bed", ["bed", "the bed", "bedroom"]],
  ["You're ___. I'll tell the boss.", "right", ["right", "reason", "true"]],
  ["I've got a stomach ___, Miss.", "ache", ["ache", "pain's", "hurt"]],
  ["Have you got a pain anywhere ___?", "else", ["else", "other", "more"]],
  ["I ate too ___ sweets this morning.", "many", ["many", "much", "lot"]],
 ],
 ex2=[
  ["I've got ___ headache.", "a", ["a", "—", "the"]],
  ["My legs ___.", "hurt", ["hurt", "hurts", "pain"]],
  ["tooth + ache = ___", "toothache", ["toothache", "teethache", "tooth pain's"]],
  ["Where does it ___?", "hurt", ["hurt", "hurts", "pain"]],
  ["I feel ___. (enjoado)", "sick", ["sick", "sickness", "ill-ed"]],
  ["She's got ___. (gripe)", "flu", ["flu", "a flu's", "flue"]],
  ["What's ___? (O que há de errado?)", "wrong", ["wrong", "bad", "matter"]],
  ["My back ___. (dói)", "hurts", ["hurts", "hurt", "is hurting me"]],
 ],
 falar=[
  ["Are you OK? You look terrible.", "Você está bem? Você está com uma cara péssima.", "¿Estás bien? Tienes muy mala cara."],
  ["What's the matter?", "O que foi?", "¿Qué te pasa?"],
  ["I don't feel well.", "Não estou me sentindo bem.", "No me encuentro bien."],
  ["I've got a headache and a sore throat.", "Estou com dor de cabeça e dor de garganta.", "Me duele la cabeza y tengo dolor de garganta."],
  ["Have you got a temperature?", "Você está com febre?", "¿Tienes fiebre?"],
  ["My whole body hurts.", "O meu corpo todo dói.", "Me duele todo el cuerpo."],
  ["It sounds like flu.", "Parece gripe.", "Parece gripe."],
  ["Go home and go to bed.", "Vai para casa e deita.", "Vete a casa y métete en la cama."],
  ["I've got a stomach ache.", "Estou com dor de barriga.", "Me duele la tripa."],
  ["Have you got a pain anywhere else?", "Está doendo em mais algum lugar?", "¿Te duele algo más?"],
 ],
 trans=[
  ["perg", "You've got a temperature.", ["Have you got a temperature?"]],
  ["neg", "I've got a cough.", ["I haven't got a cough.", "I have not got a cough."]],
  ["sujeito", "I've got a headache.", ["She's got a headache.", "She has got a headache."], "She"],
  ["corrigir", "I've got headache.", ["I've got a headache.", "I have got a headache."]],
  ["corrigir", "My head hurt.", ["My head hurts."]],
  ["corrigir", "I don't feel good well.", ["I don't feel well.", "I don't feel good."]],
  ["corrigir", "What's the matter with you? — I've got a pain of stomach.", ["I've got a stomach ache.", "I have got a stomach ache.", "I've got a stomachache."]],
  ["completar", "(Estou com dor de garganta) ___.", ["I've got a sore throat.", "I have got a sore throat.", "I have a sore throat."]],
  ["completar", "(As minhas costas doem) ___.", ["My back hurts.", "My back is hurting."]],
  ["completar", "(Onde dói?) ___?", ["Where does it hurt?"]],
 ],
))

L.append(dict(
 id=252, tit="You should see a doctor", pt="Conselhos com should e shouldn't", es="Consejos con should y shouldn't", en="Advice with should and shouldn't",
 cenas=[dict(pt="As costas do pai", es="La espalda de papá", en="Dad's back"), dict(pt="O dente", es="La muela", en="The tooth")],
 dlg=[
  ["Dad", "Ow! My back really hurts today.", "Ai! As minhas costas estão doendo muito hoje.", "¡Ay! Hoy me duele mucho la espalda."],
  ["Nora", "Again? You should see a doctor, Dad.", "De novo? Você devia ir ao médico, pai.", "¿Otra vez? Deberías ir al médico, papá."],
  ["Dad", "It's nothing. I carried some heavy boxes yesterday.", "Não é nada. Carreguei umas caixas pesadas ontem.", "No es nada. Ayer cargué unas cajas pesadas."],
  ["Nora", "Then you shouldn't carry heavy things. You're not twenty anymore!", "Então você não devia carregar coisas pesadas. Você não tem mais vinte anos!", "¡Pues no deberías cargar cosas pesadas! ¡Ya no tienes veinte años!"],
  ["Dad", "Very funny. What should I do, then?", "Muito engraçado. O que eu devo fazer, então?", "Muy graciosa. ¿Y qué debería hacer, entonces?"],
  ["Nora", "You should rest today, and you should put something hot on it.", "Você devia descansar hoje, e devia colocar alguma coisa quente nas costas.", "Deberías descansar hoy y ponerte algo caliente."],
  ["Dad", "Should I take a painkiller?", "Devo tomar um analgésico?", "¿Debería tomar un analgésico?"],
  ["Nora", "Yes, but you shouldn't take more than two. And no gardening this weekend!", "Sim, mas não devia tomar mais de dois. E nada de jardinagem neste fim de semana!", "Sí, pero no deberías tomar más de dos. ¡Y nada de jardín este fin de semana!"],
 ],
 cena2=[
  ["Ben", "I've had toothache for three days.", "Estou com dor de dente há três dias.", "Llevo tres días con dolor de muelas."],
  ["Kim", "Three days! You should go to the dentist today.", "Três dias! Você devia ir ao dentista hoje.", "¡Tres días! Deberías ir al dentista hoy."],
  ["Ben", "I know, but I'm scared of dentists.", "Eu sei, mas eu tenho medo de dentista.", "Lo sé, pero me dan miedo los dentistas."],
  ["Kim", "You shouldn't wait. It'll only get worse!", "Você não devia esperar. Só vai piorar!", "No deberías esperar. ¡Solo irá a peor!"],
 ],
 voc=[
  ["should", "devia, deveria", "debería", "used to give advice"],
  ["shouldn't (= should not)", "não devia", "no debería", "negative advice"],
  ["back", "costas", "espalda", "the back part of your body"],
  ["Again?", "De novo?", "¿Otra vez?", "one more time?"],
  ["see a doctor", "ir ao médico", "ir al médico", "visit a doctor"],
  ["It's nothing.", "Não é nada.", "No es nada.", "it's not important"],
  ["carry → carried", "carregar → carregou", "cargar → cargó", "take something heavy in your arms"],
  ["not … anymore", "não … mais", "ya no", "it was true before, not now"],
  ["Very funny.", "Muito engraçado. (irônico)", "Muy gracioso. (irónico)", "said when something isn't funny"],
  ["What should I do?", "O que eu devo fazer?", "¿Qué debería hacer?", "asking for advice"],
  ["rest", "descansar", "descansar", "relax and do nothing"],
  ["painkiller", "analgésico", "analgésico", "a medicine for pain"],
  ["gardening", "jardinagem", "jardinería", "working in the garden"],
  ["toothache", "dor de dente", "dolor de muelas", "a pain in your tooth"],
  ["dentist", "dentista", "dentista", "a doctor for teeth"],
  ["get worse", "piorar", "ir a peor", "become more bad"],
 ],
 gram=dict(
  pt="<b>should — dar conselhos</b><br>• <b>should + verbo</b> (igual para todas as pessoas): <i>You <b>should see</b> a doctor. · She <b>should rest</b>.</i><br>• Negativa: <b>shouldn't</b>: <i>You <b>shouldn't carry</b> heavy things. · You <b>shouldn't wait</b>.</i>" + HR +
     "<b>Pedir conselho</b><br>• <i><b>What should</b> I <b>do</b>? · <b>Should</b> I <b>take</b> a painkiller?</i><br>• Resposta curta: <i>Yes, you <b>should</b>. / No, you <b>shouldn't</b>.</i>" + HR +
     "<b>Cuidado</b><br>• Sem <i>to</i>: <i>You should <b>to</b> rest</i> ✘ → <i>You should rest</i> ✔<br>• Sem -s: <i>He should rests</i> ✘ → <i>He should rest</i> ✔" + HR +
     "<b>Suavizar</b><br>• <i>I think you should… · Maybe you should… · I don't think you should…</i>",
  es="<b>should — dar consejos</b><br>• <b>should + verbo</b> (igual para todas las personas): <i>You <b>should see</b> a doctor. · She <b>should rest</b>.</i><br>• Negativa: <b>shouldn't</b>: <i>You <b>shouldn't carry</b> heavy things. · You <b>shouldn't wait</b>.</i>" + HR +
     "<b>Pedir consejo</b><br>• <i><b>What should</b> I <b>do</b>? · <b>Should</b> I <b>take</b> a painkiller?</i><br>• Respuesta corta: <i>Yes, you <b>should</b>. / No, you <b>shouldn't</b>.</i>" + HR +
     "<b>Cuidado</b><br>• Sin <i>to</i>: <i>You should <b>to</b> rest</i> ✘ → <i>You should rest</i> ✔<br>• Sin -s: <i>He should rests</i> ✘ → <i>He should rest</i> ✔" + HR +
     "<b>Suavizar</b><br>• <i>I think you should… · Maybe you should… · I don't think you should…</i>",
  en="<b>should — advice</b>: <i>You should see a doctor. · You shouldn't carry heavy things.</i>" + HR +
     "<b>Asking for advice</b>: <i>What should I do? · Should I take a painkiller? — Yes, you should. / No, you shouldn't.</i>" + HR +
     "No <i>to</i>, no <i>-s</i>: <i>He should rest.</i>" + HR +
     "<b>Softer</b>: <i>I think you should… · Maybe you should… · I don't think you should…</i>",
 ),
 leitura=dict(
  tit="Ask Dr Kate",
  texto="Dear Dr Kate,\nI work in an office and I sit at my computer for nine hours a day. In the evenings my back and neck hurt, and I often have headaches. What should I do? — Paulo, 31\n\nDear Paulo,\nYou're not alone — this is very common. Here's my advice.\nFirst, you should check your chair. Your feet should be flat on the floor, and the top of your screen should be at the same height as your eyes.\nSecond, you shouldn't sit for hours without a break. Stand up and walk around for five minutes every hour. You should also look away from the screen often to rest your eyes.\nThird, you should exercise. Swimming and yoga are excellent for your back.\nFinally, you shouldn't look at your phone in bed. Your eyes need a rest too!\nIf the pain doesn't get better in two weeks, you should see a doctor.\n— Dr Kate",
  perguntas=[
   ["How many hours a day does Paulo sit at his computer?", "nine", ["nine", "five", "two"]],
   ["Where should the top of the screen be?", "at the same height as his eyes", ["at the same height as his eyes", "below his chin", "very high"]],
   ["How often should he stand up and walk?", "every hour", ["every hour", "every five minutes", "twice a day"]],
   ["Which exercises are good for the back?", "swimming and yoga", ["swimming and yoga", "running and football", "lifting weights"]],
   ["When should he see a doctor?", "if the pain doesn't get better in two weeks", ["if the pain doesn't get better in two weeks", "tomorrow", "never"]],
  ],
  glossario=[["neck", "pescoço", "cuello", "the part between your head and body"], ["common", "comum", "común", "happens a lot"], ["flat", "plano, apoiado", "plano, apoyado", "completely on the floor"], ["height", "altura", "altura", "how high something is"], ["break", "pausa", "descanso", "a short time to rest"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Um amigo escreveu: \"Estou sempre cansado e com dor de cabeça.\" Responda com conselhos (cerca de 80 palavras). Use should, shouldn't e I think you should.",
   es="Un amigo te escribió: \"Siempre estoy cansado y con dolor de cabeza.\" Responde con consejos (unas 80 palabras). Usa should, shouldn't e I think you should.",
   en="A friend wrote: \"I'm always tired and I've always got a headache.\" Reply with advice (about 80 words). Use should, shouldn't and I think you should."),
  min=70, usar=["You should", "you shouldn't", "I think you should", "What"],
  modelo="Hi Lucas, I'm sorry you feel bad. Here's my advice. You should go to bed earlier. You go to bed after one every night! You shouldn't drink coffee after six o'clock, and you shouldn't play games on your phone in bed. You should also drink more water and eat breakfast every morning. What about exercise? You should walk to work, because it's only twenty minutes. And if the headaches don't stop, I think you should see a doctor. Get better soon!",
  dicas=dict(pt="You should / you shouldn't + verbo; I think you should…; sem to depois de should.", es="You should / you shouldn't + verbo; I think you should…; sin to después de should.", en="You should / you shouldn't + verb; I think you should…; no to after should."),
 ),
 ex=[
  ["My ___ really hurts today.", "back", ["back", "bag", "black"]],
  ["Again? You ___ see a doctor, Dad.", "should", ["should", "should to", "shall"]],
  ["It's ___. I carried some heavy boxes.", "nothing", ["nothing", "anything", "something"]],
  ["Then you ___ carry heavy things.", "shouldn't", ["shouldn't", "don't should", "should not to"]],
  ["You're not twenty ___!", "anymore", ["anymore", "already", "yet"]],
  ["Very ___. What should I do, then?", "funny", ["funny", "fun", "funnily"]],
  ["You should ___ today.", "rest", ["rest", "resting", "to rest"]],
  ["Should I take a ___?", "painkiller", ["painkiller", "pain killer's", "pain"]],
  ["And no ___ this weekend!", "gardening", ["gardening", "garden", "gardener"]],
  ["I've had ___ for three days.", "toothache", ["toothache", "tooth's ache", "teethache"]],
  ["I'm ___ of dentists.", "scared", ["scared", "scary", "scare"]],
  ["You shouldn't wait. It'll only get ___!", "worse", ["worse", "worst", "badder"]],
 ],
 ex2=[
  ["She ___ go to bed early. (devia)", "should", ["should", "shoulds", "should to"]],
  ["You shouldn't ___ so much coffee.", "drink", ["drink", "drinks", "to drink"]],
  ["___ I call the doctor?", "Should", ["Should", "Do", "Am"]],
  ["Should I go? — Yes, you ___.", "should", ["should", "do", "go"]],
  ["What should I ___?", "do", ["do", "to do", "doing"]],
  ["He ___ eat so many sweets. (não devia)", "shouldn't", ["shouldn't", "doesn't should", "not should"]],
  ["I think you ___ rest.", "should", ["should", "should to", "must to"]],
  ["Should I take two? — No, you ___.", "shouldn't", ["shouldn't", "don't", "should"]],
 ],
 falar=[
  ["My back really hurts today.", "As minhas costas estão doendo muito hoje.", "Hoy me duele mucho la espalda."],
  ["You should see a doctor.", "Você devia ir ao médico.", "Deberías ir al médico."],
  ["You shouldn't carry heavy things.", "Você não devia carregar coisas pesadas.", "No deberías cargar cosas pesadas."],
  ["You're not twenty anymore!", "Você não tem mais vinte anos!", "¡Ya no tienes veinte años!"],
  ["What should I do, then?", "O que eu devo fazer, então?", "¿Y qué debería hacer, entonces?"],
  ["You should rest today.", "Você devia descansar hoje.", "Deberías descansar hoy."],
  ["Should I take a painkiller?", "Devo tomar um analgésico?", "¿Debería tomar un analgésico?"],
  ["You should go to the dentist today.", "Você devia ir ao dentista hoje.", "Deberías ir al dentista hoy."],
  ["I'm scared of dentists.", "Tenho medo de dentista.", "Me dan miedo los dentistas."],
  ["You shouldn't wait. It'll only get worse!", "Você não devia esperar. Só vai piorar!", "No deberías esperar. ¡Solo irá a peor!"],
 ],
 trans=[
  ["neg", "You should carry heavy boxes.", ["You shouldn't carry heavy boxes.", "You should not carry heavy boxes."]],
  ["perg", "I should take a painkiller.", ["Should I take a painkiller?"]],
  ["sujeito", "You should see a doctor.", ["He should see a doctor."], "He"],
  ["sim", "Should I go to the dentist?", ["Yes, you should."]],
  ["corrigir", "You should to rest.", ["You should rest."]],
  ["corrigir", "She should goes to bed.", ["She should go to bed."]],
  ["corrigir", "You don't should wait.", ["You shouldn't wait.", "You should not wait."]],
  ["completar", "(Você devia beber mais água) ___.", ["You should drink more water."]],
  ["completar", "(Ele não devia trabalhar hoje) ___.", ["He shouldn't work today.", "He should not work today."]],
  ["completar", "(O que eu devo fazer?) ___?", ["What should I do?"]],
 ],
))

L.append(dict(
 id=253, tit="At the doctor's", pt="Na consulta médica", es="En la consulta del médico", en="At the doctor's",
 cenas=[dict(pt="Marcando a consulta", es="Pidiendo cita", en="Making an appointment"), dict(pt="Na consulta", es="En la consulta", en="In the surgery")],
 dlg=[
  ["Receptionist", "Good morning, Green Street Surgery. How can I help?", "Bom dia, Clínica Green Street. Em que posso ajudar?", "Buenos días, Centro de Salud Green Street. ¿En qué puedo ayudarle?"],
  ["Mr Diaz", "Hello. I'd like to make an appointment with a doctor, please.", "Olá. Eu gostaria de marcar uma consulta com um médico, por favor.", "Hola. Quería pedir cita con un médico, por favor."],
  ["Receptionist", "Is it urgent?", "É urgente?", "¿Es urgente?"],
  ["Mr Diaz", "Not really, but I've had a bad cough for two weeks.", "Não muito, mas estou com uma tosse forte há duas semanas.", "No mucho, pero llevo dos semanas con una tos fuerte."],
  ["Receptionist", "OK. Dr Patel can see you on Thursday at ten past four.", "Tá. A Dra. Patel pode atender o senhor na quinta às quatro e dez.", "Vale. La doctora Patel puede verle el jueves a las cuatro y diez."],
  ["Mr Diaz", "Is there anything earlier?", "Tem algum horário antes?", "¿Hay algo antes?"],
  ["Receptionist", "Tomorrow at nine, with Dr Wood. Should I book it?", "Amanhã às nove, com o Dr. Wood. Posso marcar?", "Mañana a las nueve, con el doctor Wood. ¿Se la reservo?"],
  ["Mr Diaz", "Yes, please. That's perfect.", "Sim, por favor. Está perfeito.", "Sí, por favor. Perfecto."],
 ],
 cena2=[
  ["Dr Wood", "So, how long have you had this cough?", "Então, há quanto tempo o senhor está com essa tosse?", "Bueno, ¿desde cuándo tiene esta tos?"],
  ["Mr Diaz", "For about two weeks. It's worse at night.", "Há umas duas semanas. É pior à noite.", "Unas dos semanas. Es peor por la noche."],
  ["Dr Wood", "Let me listen to your chest. Breathe in… and out. Do you smoke?", "Deixa eu escutar o seu peito. Inspire… e expire. O senhor fuma?", "Déjeme escuchar el pecho. Inspire… y espire. ¿Fuma?"],
  ["Mr Diaz", "Not anymore. I stopped last year.", "Não mais. Parei no ano passado.", "Ya no. Lo dejé el año pasado."],
 ],
 voc=[
  ["surgery", "consultório, clínica", "consulta, centro de salud", "the place where a family doctor works (UK)"],
  ["make an appointment", "marcar uma consulta", "pedir cita", "arrange a time to see someone"],
  ["urgent", "urgente", "urgente", "you need it very soon"],
  ["Not really.", "Não muito.", "No mucho.", "not exactly"],
  ["bad cough", "tosse forte", "tos fuerte", "a strong cough"],
  ["ten past four", "quatro e dez", "las cuatro y diez", "4:10"],
  ["anything earlier", "algum horário antes", "algo antes", "an earlier time"],
  ["Should I book it?", "Posso marcar?", "¿Se la reservo?", "do you want me to book it?"],
  ["worse at night", "pior à noite", "peor por la noche", "more bad when it's dark"],
  ["Let me…", "Deixa eu…", "Déjeme…", "allow me to"],
  ["chest", "peito", "pecho", "the front part of your body, above your stomach"],
  ["breathe in / out", "inspirar / expirar", "inspirar / espirar", "take air in / let air out"],
  ["smoke", "fumar", "fumar", "use cigarettes"],
  ["prescription", "receita (médica)", "receta (médica)", "a paper from the doctor for medicine"],
  ["patient", "paciente", "paciente", "a person who sees a doctor"],
  ["How can I help?", "Em que posso ajudar?", "¿En qué puedo ayudarle?", "what do you need?"],
 ],
 gram=dict(
  pt="<b>Marcar uma consulta</b><br>• <i>I'd like to <b>make an appointment</b> with a doctor, please.</i><br>• <i>Is there anything <b>earlier</b> / <b>later</b>? · Can I come <b>tomorrow</b>?</i>" + HR +
     "<b>Perguntas do médico</b><br>• <i>What seems to be the problem? · <b>How long have you had</b> this cough? — For two weeks. / Since Monday.</i> (revisão da Unidade 23)<br>• <i>Where does it hurt? · Do you smoke? · Are you taking any medicine?</i>" + HR +
     "<b>Should I…? = oferecer</b><br>• <i><b>Should I</b> book it?</i> = Quer que eu marque? (como <i>Shall I…?</i>)" + HR +
     "<b>Instruções do médico (imperativo)</b><br>• <i>Breathe in. · Breathe out. · Open your mouth. · Lie down here.</i>",
  es="<b>Pedir cita</b><br>• <i>I'd like to <b>make an appointment</b> with a doctor, please.</i><br>• <i>Is there anything <b>earlier</b> / <b>later</b>? · Can I come <b>tomorrow</b>?</i>" + HR +
     "<b>Preguntas del médico</b><br>• <i>What seems to be the problem? · <b>How long have you had</b> this cough? — For two weeks. / Since Monday.</i> (repaso de la Unidad 23)<br>• <i>Where does it hurt? · Do you smoke? · Are you taking any medicine?</i>" + HR +
     "<b>Should I…? = ofrecer</b><br>• <i><b>Should I</b> book it?</i> = ¿Se la reservo? (como <i>Shall I…?</i>)" + HR +
     "<b>Instrucciones del médico (imperativo)</b><br>• <i>Breathe in. · Breathe out. · Open your mouth. · Lie down here.</i>",
  en="<b>Appointments</b>: <i>I'd like to make an appointment with a doctor, please. · Is there anything earlier?</i>" + HR +
     "<b>Doctor's questions</b>: <i>How long have you had this cough? · Where does it hurt? · Do you smoke?</i>" + HR +
     "<b>Should I…?</b> = an offer: <i>Should I book it?</i>" + HR +
     "<b>Instructions</b>: <i>Breathe in. · Breathe out. · Open your mouth.</i>",
 ),
 leitura=dict(
  tit="How to get the most from your appointment",
  texto="Most doctors' appointments in the UK last only ten minutes. Here's how to use that time well.\nBefore you go, you should write down your symptoms. When did they start? Are they worse in the morning or at night? What makes them better or worse?\nYou should also make a list of any medicine you're taking, even vitamins. Doctors need to know everything.\nIn the appointment, you shouldn't be shy. Doctors have heard everything before! If you don't understand a word, you should ask the doctor to explain it again.\nYou shouldn't talk about five different problems in one appointment. Choose the most important one, and make another appointment for the others.\nFinally, before you leave, you should check what to do next. Do you need a prescription? Should you come back? Should you have a blood test?",
  perguntas=[
   ["How long do most appointments in the UK last?", "ten minutes", ["ten minutes", "thirty minutes", "an hour"]],
   ["What should you write down before you go?", "your symptoms", ["your symptoms", "the doctor's name", "your address"]],
   ["What should you include in your list of medicine?", "vitamins too", ["vitamins too", "only antibiotics", "nothing"]],
   ["What should you do if you don't understand a word?", "ask the doctor to explain it", ["ask the doctor to explain it", "look it up later", "say nothing"]],
   ["How many problems should you talk about in one appointment?", "the most important one", ["the most important one", "five", "all of them"]],
  ],
  glossario=[["last", "duram", "duran", "continue for"], ["write down", "anotar", "apuntar", "put on paper"], ["shy", "tímido", "tímido", "nervous with other people"], ["blood test", "exame de sangue", "análisis de sangre", "a check of your blood"], ["symptoms", "sintomas", "síntomas", "signs that you are ill"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um diálogo entre um paciente e um médico (cerca de 90 palavras). O paciente explica o problema e há quanto tempo tem; o médico faz perguntas e dá conselhos com should.",
   es="Escribe un diálogo entre un paciente y un médico (unas 90 palabras). El paciente explica el problema y desde cuándo lo tiene; el médico hace preguntas y da consejos con should.",
   en="Write a dialogue between a patient and a doctor (about 90 words). The patient explains the problem and how long they've had it; the doctor asks questions and gives advice with should."),
  min=80, usar=["How long have you had", "for", "You should", "Should I"],
  modelo="Doctor: Good morning. What's the problem? Patient: I've got a pain in my knee. Doctor: How long have you had it? Patient: For about a week. I fell when I was running. Doctor: Does it hurt when you walk? Patient: Yes, especially on the stairs. Doctor: OK. You should rest for a few days, and you should put ice on it twice a day. You shouldn't run for two weeks. Patient: Should I take a painkiller? Doctor: Yes, if it hurts at night. Come back if it doesn't get better.",
  dicas=dict(pt="How long have you had…? For / Since…; You should / shouldn't…; Should I…?", es="How long have you had…? For / Since…; You should / shouldn't…; Should I…?", en="How long have you had…? For / Since…; You should / shouldn't…; Should I…?"),
 ),
 ex=[
  ["Good morning, Green Street ___.", "Surgery", ["Surgery", "Surgeon", "Surge"]],
  ["I'd like to make an ___ with a doctor.", "appointment", ["appointment", "appoint", "apartment"]],
  ["The receptionist asked: \"Is it ___?\" — No, it can wait.", "urgent", ["urgent", "urgently", "urge"]],
  ["Not ___, but I've had a bad cough.", "really", ["really", "real", "much of"]],
  ["Dr Patel can see you on Thursday at ten ___ four.", "past", ["past", "after", "passed"]],
  ["Is there anything ___?", "earlier", ["earlier", "early", "more early"]],
  ["Tomorrow at nine. Should I ___ it?", "book", ["book", "booking", "books"]],
  ["How long have you ___ this cough?", "had", ["had", "have", "has"]],
  ["It's ___ at night.", "worse", ["worse", "worst", "more bad"]],
  ["Let me listen to your ___.", "chest", ["chest", "chess", "cheese"]],
  ["___ in… and out.", "Breathe", ["Breathe", "Breath", "Bread"]],
  ["Do you smoke? — Not ___. I stopped last year.", "anymore", ["anymore", "already", "yet"]],
 ],
 ex2=[
  ["Can I ___ an appointment for tomorrow?", "make", ["make", "do", "take"]],
  ["How long have you had it? — ___ Monday.", "Since", ["Since", "For", "From"]],
  ["___ does it hurt? (onde)", "Where", ["Where", "What", "When"]],
  ["Open your ___, please. (boca)", "mouth", ["mouth", "month", "mouse"]],
  ["Should I book it? = Do you want me ___ book it?", "to", ["to", "—", "for"]],
  ["The doctor gave me a ___ for antibiotics.", "prescription", ["prescription", "recipe", "receipt"]],
  ["Have you got anything ___? (mais tarde)", "later", ["later", "latter", "lately"]],
  ["Breathe ___. (expire)", "out", ["out", "off", "away"]],
 ],
 falar=[
  ["I'd like to make an appointment with a doctor, please.", "Eu gostaria de marcar uma consulta com um médico, por favor.", "Quería pedir cita con un médico, por favor."],
  ["Is it urgent?", "É urgente?", "¿Es urgente?"],
  ["I've had a bad cough for two weeks.", "Estou com uma tosse forte há duas semanas.", "Llevo dos semanas con una tos fuerte."],
  ["Is there anything earlier?", "Tem algum horário antes?", "¿Hay algo antes?"],
  ["Should I book it?", "Posso marcar?", "¿Se la reservo?"],
  ["How long have you had this cough?", "Há quanto tempo você está com essa tosse?", "¿Desde cuándo tiene esta tos?"],
  ["It's worse at night.", "É pior à noite.", "Es peor por la noche."],
  ["Let me listen to your chest.", "Deixa eu escutar o seu peito.", "Déjeme escuchar el pecho."],
  ["Breathe in… and out.", "Inspire… e expire.", "Inspire… y espire."],
  ["Not anymore. I stopped last year.", "Não mais. Parei no ano passado.", "Ya no. Lo dejé el año pasado."],
 ],
 trans=[
  ["perg", "You've had this cough for two weeks.", ["How long have you had this cough?", "Have you had this cough for two weeks?"]],
  ["neg", "It's urgent.", ["It isn't urgent.", "It's not urgent.", "It is not urgent."]],
  ["perg", "I book it.", ["Should I book it?", "Shall I book it?"]],
  ["corrigir", "Can I do an appointment with Dr Wood?", ["Can I make an appointment with Dr Wood?"]],
  ["corrigir", "How long do you have this cough?", ["How long have you had this cough?"]],
  ["corrigir", "I have this pain since Monday.", ["I've had this pain since Monday.", "I have had this pain since Monday."]],
  ["corrigir", "It's more bad at night.", ["It's worse at night.", "It is worse at night."]],
  ["completar", "(Gostaria de marcar uma consulta) ___.", ["I'd like to make an appointment.", "I would like to make an appointment."]],
  ["completar", "(Tem algum horário amanhã?) ___?", ["Is there anything tomorrow?", "Have you got anything tomorrow?", "Is there anything for tomorrow?"]],
  ["completar", "(Onde dói?) ___?", ["Where does it hurt?"]],
 ],
))

L.append(dict(
 id=254, tit="At the chemist's", pt="Na farmácia: remédios e instruções", es="En la farmacia: medicinas e instrucciones", en="At the chemist's: medicine and instructions",
 cenas=[dict(pt="No balcão", es="En el mostrador", en="At the counter"), dict(pt="Lendo a caixa", es="Leyendo la caja", en="Reading the box")],
 dlg=[
  ["Pharmacist", "Hello. Can I help you?", "Olá. Em que posso ajudar?", "Hola. ¿En qué puedo ayudarle?"],
  ["Sara", "Yes. I've got a cold, and my nose is blocked. What should I take?", "Sim. Estou resfriada e com o nariz entupido. O que eu devo tomar?", "Sí. Estoy resfriada y tengo la nariz tapada. ¿Qué debería tomar?"],
  ["Pharmacist", "These tablets are good for colds. You should take two every four hours.", "Estes comprimidos são bons para resfriado. Você deve tomar dois a cada quatro horas.", "Estas pastillas van bien para el resfriado. Debería tomar dos cada cuatro horas."],
  ["Sara", "Can I take them with food?", "Posso tomar com comida?", "¿Puedo tomarlas con comida?"],
  ["Pharmacist", "Yes, you should take them after meals. But you shouldn't drive — they can make you sleepy.", "Sim, você deve tomar depois das refeições. Mas não deve dirigir — eles podem dar sono.", "Sí, debería tomarlas después de comer. Pero no debería conducir: pueden dar sueño."],
  ["Sara", "OK. And is there anything for a sore throat?", "Tá. E tem alguma coisa para dor de garganta?", "Vale. ¿Y hay algo para el dolor de garganta?"],
  ["Pharmacist", "Try these honey and lemon sweets. And you should drink lots of hot drinks.", "Experimente estas pastilhas de mel e limão. E você deve beber muitas bebidas quentes.", "Pruebe estos caramelos de miel y limón. Y debería beber muchas bebidas calientes."],
  ["Sara", "Thank you. How much is that altogether?", "Obrigada. Quanto dá tudo?", "Gracias. ¿Cuánto es todo?"],
 ],
 cena2=[
  ["Max", "What does it say on the box?", "O que diz na caixa?", "¿Qué pone en la caja?"],
  ["Sara", "\"Take one tablet three times a day. Do not take more than six tablets in 24 hours.\"", "\"Tome um comprimido três vezes por dia. Não tome mais de seis comprimidos em 24 horas.\"", "\"Tome una pastilla tres veces al día. No tome más de seis pastillas en 24 horas.\""],
  ["Max", "And for children?", "E para crianças?", "¿Y para niños?"],
  ["Sara", "\"Not suitable for children under twelve. Ask a doctor.\"", "\"Não indicado para crianças com menos de doze anos. Consulte um médico.\"", "\"No apto para menores de doce años. Consulte a un médico.\""],
 ],
 voc=[
  ["chemist's (UK) / pharmacy", "farmácia", "farmacia", "a shop that sells medicine"],
  ["pharmacist", "farmacêutico", "farmacéutico", "a person who works in a pharmacy"],
  ["blocked nose", "nariz entupido", "nariz tapada", "you can't breathe through your nose"],
  ["tablet", "comprimido", "pastilla", "a small round medicine"],
  ["every four hours", "a cada quatro horas", "cada cuatro horas", "at 8, 12, 4…"],
  ["after meals", "depois das refeições", "después de comer", "after breakfast, lunch or dinner"],
  ["sleepy", "com sono", "con sueño", "wanting to sleep"],
  ["make you sleepy", "dar sono", "dar sueño", "cause you to feel sleepy"],
  ["honey", "mel", "miel", "sweet food made by bees"],
  ["hot drinks", "bebidas quentes", "bebidas calientes", "tea, coffee, soup…"],
  ["altogether", "no total", "en total", "everything together"],
  ["box", "caixa", "caja", "a container"],
  ["three times a day", "três vezes por dia", "tres veces al día", "morning, afternoon and night"],
  ["Do not take more than…", "Não tome mais de…", "No tome más de…", "the maximum"],
  ["suitable for", "indicado para", "apto para", "right or good for"],
  ["under twelve", "com menos de doze anos", "menores de doce años", "younger than twelve"],
 ],
 gram=dict(
  pt="<b>Na farmácia</b><br>• Pedir: <i>What should I take for a cold? · Is there anything for a sore throat? · Have you got anything for a headache?</i><br>• Conselho: <i>You <b>should take</b> two every four hours. · You <b>shouldn't drive</b>.</i>" + HR +
     "<b>Frequência</b><br>• <i>once a day · <b>twice</b> a day · <b>three times</b> a day · every four hours</i><br>• Quando: <i>before meals · after meals · with food · at night</i>" + HR +
     "<b>Instruções na caixa (imperativo)</b><br>• <i>Take one tablet… · <b>Do not</b> take more than… · Keep out of reach of children. · Ask a doctor.</i>" + HR +
     "<b>Can I…? × Should I…?</b><br>• <i><b>Can I</b> take them with food?</i> = É permitido?<br>• <i><b>Should I</b> take them with food?</i> = É o melhor?",
  es="<b>En la farmacia</b><br>• Pedir: <i>What should I take for a cold? · Is there anything for a sore throat? · Have you got anything for a headache?</i><br>• Consejo: <i>You <b>should take</b> two every four hours. · You <b>shouldn't drive</b>.</i>" + HR +
     "<b>Frecuencia</b><br>• <i>once a day · <b>twice</b> a day · <b>three times</b> a day · every four hours</i><br>• Cuándo: <i>before meals · after meals · with food · at night</i>" + HR +
     "<b>Instrucciones en la caja (imperativo)</b><br>• <i>Take one tablet… · <b>Do not</b> take more than… · Keep out of reach of children. · Ask a doctor.</i>" + HR +
     "<b>Can I…? × Should I…?</b><br>• <i><b>Can I</b> take them with food?</i> = ¿Está permitido?<br>• <i><b>Should I</b> take them with food?</i> = ¿Es lo mejor?",
  en="<b>At the chemist's</b>: <i>What should I take for a cold? · Is there anything for a sore throat? · You should take two every four hours.</i>" + HR +
     "<b>Frequency</b>: <i>once / twice / three times a day · every four hours · before / after meals</i>" + HR +
     "<b>Instructions</b>: <i>Take one tablet… · Do not take more than… · Ask a doctor.</i>" + HR +
     "<b>Can I…?</b> (permission) × <b>Should I…?</b> (advice)",
 ),
 leitura=dict(
  tit="Your pharmacist can help",
  texto="Many people go to the doctor for small health problems, but often the pharmacist can help you faster.\nPharmacists study for five years at university. They know a lot about medicine, and you don't need an appointment to talk to them.\nFor colds, sore throats, headaches, small cuts and insect bites, you should ask your pharmacist first. They'll tell you which medicine to take, how often you should take it, and what you shouldn't do — for example, drink alcohol or drive.\nYou should always tell the pharmacist if you're taking other medicine, if you're pregnant, or if you have allergies. Some medicines don't mix well.\nBut pharmacists can't help with everything. If you have chest pain, a very high temperature or problems breathing, you shouldn't wait — you should call an ambulance immediately.",
  perguntas=[
   ["How long do pharmacists study?", "five years", ["five years", "two years", "ten years"]],
   ["Do you need an appointment to talk to a pharmacist?", "No, you don't.", ["No, you don't.", "Yes, always.", "Only in the morning."]],
   ["Which problems can a pharmacist help with?", "colds, sore throats and small cuts", ["colds, sore throats and small cuts", "chest pain", "broken legs"]],
   ["What should you always tell the pharmacist?", "if you're taking other medicine", ["if you're taking other medicine", "your address", "your job"]],
   ["What should you do if you have chest pain?", "call an ambulance immediately", ["call an ambulance immediately", "go to the pharmacy", "wait and see"]],
  ],
  glossario=[["cuts", "cortes", "cortes", "small injuries from a knife or paper"], ["insect bites", "picadas de inseto", "picaduras de insecto", "when an insect bites you"], ["allergies", "alergias", "alergias", "when your body reacts badly to something"], ["mix", "misturar", "mezclarse", "go together"], ["ambulance", "ambulância", "ambulancia", "a vehicle that takes ill people to hospital"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva instruções simples para um amigo que vai cuidar de alguém doente da sua família (cerca de 80 palavras): que remédio dar, quantas vezes por dia, quando, e o que a pessoa deve e não deve fazer.",
   es="Escribe instrucciones sencillas para un amigo que va a cuidar a alguien enfermo de tu familia (unas 80 palabras): qué medicina dar, cuántas veces al día, cuándo, y qué debe y no debe hacer esa persona.",
   en="Write simple instructions for a friend who will look after an ill person in your family (about 80 words): what medicine to give, how many times a day, when, and what the person should and shouldn't do."),
  min=70, usar=["twice a day", "after", "should", "shouldn't"],
  modelo="Thanks for looking after Grandma today. She's got a bad cold. Please give her one tablet twice a day, after breakfast and after dinner. The tablets are in the kitchen, next to the fridge. She should drink lots of hot tea with honey, and she should stay in bed. She shouldn't go out, because it's very cold. She also shouldn't watch TV until midnight! If her temperature goes above thirty-eight, you should call me or the doctor. The number is on the fridge.",
  dicas=dict(pt="once / twice / three times a day; before / after meals; should / shouldn't; imperativo.", es="once / twice / three times a day; before / after meals; should / shouldn't; imperativo.", en="once / twice / three times a day; before / after meals; should / shouldn't; imperatives."),
 ),
 ex=[
  ["I've got a cold, and my nose is ___.", "blocked", ["blocked", "block", "closed's"]],
  ["What should I ___?", "take", ["take", "taking", "to take"]],
  ["These ___ are good for colds.", "tablets", ["tablets", "tables", "tablet's"]],
  ["You should take two every four ___.", "hours", ["hours", "hour", "ours"]],
  ["You should take them after ___.", "meals", ["meals", "meal's", "meats"]],
  ["They can make you ___.", "sleepy", ["sleepy", "sleep", "sleeping"]],
  ["Is there anything ___ a sore throat?", "for", ["for", "to", "of"]],
  ["Try these ___ and lemon sweets.", "honey", ["honey", "money", "hony"]],
  ["How much is that ___?", "altogether", ["altogether", "all together's", "total"]],
  ["What does it ___ on the box?", "say", ["say", "tell", "speak"]],
  ["Take one tablet three ___ a day.", "times", ["times", "time", "once"]],
  ["Not ___ for children under twelve.", "suitable", ["suitable", "suit", "suited"]],
 ],
 ex2=[
  ["two times a day = ___ a day", "twice", ["twice", "two", "second"]],
  ["one time a day = ___ a day", "once", ["once", "one", "first"]],
  ["___ I take them with food? (É permitido?)", "Can", ["Can", "Should", "Will"]],
  ["You ___ drink alcohol with this medicine.", "shouldn't", ["shouldn't", "don't should", "not should"]],
  ["Have you got anything ___ a headache?", "for", ["for", "to", "against of"]],
  ["___ not take more than six tablets.", "Do", ["Do", "Don't", "Does"]],
  ["Take it ___ meals. (antes)", "before", ["before", "ago", "after of"]],
  ["Not suitable for children ___ twelve.", "under", ["under", "below of", "less"]],
 ],
 falar=[
  ["I've got a cold, and my nose is blocked.", "Estou resfriada e com o nariz entupido.", "Estoy resfriada y tengo la nariz tapada."],
  ["What should I take?", "O que eu devo tomar?", "¿Qué debería tomar?"],
  ["You should take two every four hours.", "Você deve tomar dois a cada quatro horas.", "Debería tomar dos cada cuatro horas."],
  ["Can I take them with food?", "Posso tomar com comida?", "¿Puedo tomarlas con comida?"],
  ["You shouldn't drive — they can make you sleepy.", "Você não deve dirigir — eles podem dar sono.", "No debería conducir: pueden dar sueño."],
  ["Is there anything for a sore throat?", "Tem alguma coisa para dor de garganta?", "¿Hay algo para el dolor de garganta?"],
  ["You should drink lots of hot drinks.", "Você deve beber muitas bebidas quentes.", "Debería beber muchas bebidas calientes."],
  ["How much is that altogether?", "Quanto dá tudo?", "¿Cuánto es todo?"],
  ["Take one tablet three times a day.", "Tome um comprimido três vezes por dia.", "Tome una pastilla tres veces al día."],
  ["Not suitable for children under twelve.", "Não indicado para crianças com menos de doze anos.", "No apto para menores de doce años."],
 ],
 trans=[
  ["perg", "I should take them after meals.", ["Should I take them after meals?"]],
  ["neg", "You should drive.", ["You shouldn't drive.", "You should not drive."]],
  ["sujeito", "You should take two every four hours.", ["She should take two every four hours."], "She"],
  ["corrigir", "Take one tablet two times a day.", ["Take one tablet twice a day."]],
  ["corrigir", "Is there anything to a sore throat?", ["Is there anything for a sore throat?"]],
  ["corrigir", "You should taking them with food.", ["You should take them with food."]],
  ["corrigir", "They can make you sleep.", ["They can make you sleepy."]],
  ["completar", "(Tome um comprimido duas vezes por dia) ___.", ["Take one tablet twice a day.", "Take a tablet twice a day."]],
  ["completar", "(Você tem alguma coisa para tosse?) ___?", ["Have you got anything for a cough?", "Do you have anything for a cough?", "Is there anything for a cough?"]],
  ["completar", "(Quanto dá tudo?) ___?", ["How much is that altogether?", "How much is it altogether?"]],
 ],
))

L.append(dict(
 id=255, tit="Healthy habits", pt="Hábitos saudáveis: should + frequência", es="Hábitos saludables: should + frecuencia", en="Healthy habits: should + frequency",
 cenas=[dict(pt="O check-up", es="La revisión", en="The check-up"), dict(pt="A academia", es="El gimnasio", en="The gym")],
 dlg=[
  ["Nurse", "So, Mr Reed, let's talk about your habits. How often do you exercise?", "Então, Sr. Reed, vamos falar dos seus hábitos. Com que frequência o senhor faz exercício?", "Bueno, señor Reed, hablemos de sus hábitos. ¿Con qué frecuencia hace ejercicio?"],
  ["Mr Reed", "Hardly ever. I drive to work and sit at a desk all day.", "Quase nunca. Vou de carro para o trabalho e fico sentado o dia todo.", "Casi nunca. Voy en coche al trabajo y estoy sentado todo el día."],
  ["Nurse", "You should do some exercise at least three times a week. Even a thirty-minute walk.", "O senhor devia fazer exercício pelo menos três vezes por semana. Nem que seja uma caminhada de trinta minutos.", "Debería hacer ejercicio por lo menos tres veces por semana. Aunque sea un paseo de treinta minutos."],
  ["Mr Reed", "OK. What about food?", "Tá. E a alimentação?", "Vale. ¿Y la comida?"],
  ["Nurse", "How many portions of fruit and vegetables do you eat a day?", "Quantas porções de frutas e verduras o senhor come por dia?", "¿Cuántas raciones de fruta y verdura come al día?"],
  ["Mr Reed", "One or two. And I usually have a burger for lunch.", "Uma ou duas. E normalmente como um hambúrguer no almoço.", "Una o dos. Y normalmente como una hamburguesa a mediodía."],
  ["Nurse", "You should eat five portions a day, and you shouldn't eat fast food so often.", "O senhor devia comer cinco porções por dia, e não devia comer fast food com tanta frequência.", "Debería comer cinco raciones al día y no debería comer comida rápida tan a menudo."],
  ["Mr Reed", "Five a day… OK. I'll try. I promise!", "Cinco por dia… Tá. Vou tentar. Prometo!", "Cinco al día… Vale. Lo intentaré. ¡Lo prometo!"],
 ],
 cena2=[
  ["Trainer", "How often do you come to the gym?", "Com que frequência você vem à academia?", "¿Cada cuánto vienes al gimnasio?"],
  ["Lucy", "Every day. Sometimes twice a day!", "Todo dia. Às vezes duas vezes por dia!", "Todos los días. ¡A veces dos veces al día!"],
  ["Trainer", "That's too much. You should rest at least one day a week.", "É demais. Você devia descansar pelo menos um dia por semana.", "Es demasiado. Deberías descansar por lo menos un día a la semana."],
  ["Lucy", "Really? I thought more was always better!", "Sério? Eu achava que mais era sempre melhor!", "¿En serio? ¡Pensaba que más siempre era mejor!"],
 ],
 voc=[
  ["habit", "hábito", "hábito", "something you do regularly"],
  ["How often…?", "Com que frequência…?", "¿Con qué frecuencia…?", "asks about frequency"],
  ["exercise", "exercício, fazer exercício", "ejercicio, hacer ejercicio", "physical activity"],
  ["hardly ever", "quase nunca", "casi nunca", "almost never"],
  ["sit at a desk", "ficar sentado à mesa", "estar sentado en una mesa", "work in an office"],
  ["at least", "pelo menos", "por lo menos", "not less than"],
  ["three times a week", "três vezes por semana", "tres veces por semana", "three days every week"],
  ["even", "nem que seja, mesmo", "aunque sea, incluso", "used to show something is small but OK"],
  ["portion", "porção", "ración", "an amount of food for one person"],
  ["vegetables", "verduras, legumes", "verduras", "carrots, broccoli, beans…"],
  ["burger", "hambúrguer", "hamburguesa", "meat in a round bread"],
  ["fast food", "fast food", "comida rápida", "quick food like burgers and chips"],
  ["so often", "com tanta frequência", "tan a menudo", "so many times"],
  ["gym", "academia", "gimnasio", "a place for exercise"],
  ["too much", "demais", "demasiado", "more than is good"],
  ["I thought…", "Eu achava…", "Pensaba…", "I believed (but I was wrong)"],
 ],
 gram=dict(
  pt="<b>How often…? — frequência</b><br>• <i><b>How often</b> do you exercise? — Every day. / Three times a week. / Hardly ever.</i>" + HR +
     "<b>Advérbios de frequência</b> (antes do verbo principal)<br>• <i>always · usually · often · sometimes · <b>hardly ever</b> · never</i><br>• <i>I <b>hardly ever</b> exercise. · I <b>usually</b> have a burger.</i>" + HR +
     "<b>Expressões de frequência</b> (no fim)<br>• <i>once a day · twice a week · three times a month · every day · at least three times a week</i>" + HR +
     "<b>should + frequência</b><br>• <i>You <b>should</b> exercise <b>three times a week</b>. · You <b>shouldn't</b> eat fast food <b>so often</b>.</i><br>• <i>You should eat <b>more</b> vegetables and <b>less</b> sugar.</i>",
  es="<b>How often…? — frecuencia</b><br>• <i><b>How often</b> do you exercise? — Every day. / Three times a week. / Hardly ever.</i>" + HR +
     "<b>Adverbios de frecuencia</b> (antes del verbo principal)<br>• <i>always · usually · often · sometimes · <b>hardly ever</b> · never</i><br>• <i>I <b>hardly ever</b> exercise. · I <b>usually</b> have a burger.</i>" + HR +
     "<b>Expresiones de frecuencia</b> (al final)<br>• <i>once a day · twice a week · three times a month · every day · at least three times a week</i>" + HR +
     "<b>should + frecuencia</b><br>• <i>You <b>should</b> exercise <b>three times a week</b>. · You <b>shouldn't</b> eat fast food <b>so often</b>.</i><br>• <i>You should eat <b>more</b> vegetables and <b>less</b> sugar.</i>",
  en="<b>How often…?</b>: <i>Every day. / Three times a week. / Hardly ever.</i>" + HR +
     "<b>Adverbs</b> (before the main verb): <i>always · usually · often · sometimes · hardly ever · never</i>" + HR +
     "<b>Expressions</b> (at the end): <i>once a day · twice a week · at least three times a week</i>" + HR +
     "<i>You should exercise three times a week. · You shouldn't eat fast food so often. · more vegetables, less sugar</i>",
 ),
 leitura=dict(
  tit="Eight habits for a long life",
  texto="Scientists have studied the oldest people in the world, in places like Okinawa in Japan and Sardinia in Italy. What do they have in common? Here are eight simple habits.\n1. They walk every day. They hardly ever sit for long.\n2. They eat lots of vegetables, beans and fish, and they hardly ever eat meat.\n3. They stop eating when they're eighty per cent full.\n4. They sleep seven or eight hours a night.\n5. They see their friends and family often — usually every day.\n6. They have a reason to get up in the morning: a garden, grandchildren, a job.\n7. They drink lots of water and green tea.\n8. They laugh a lot!\nSo what should we do? You don't have to move to Okinawa. But you should walk more, eat more plants, and call your friends tonight.",
  perguntas=[
   ["Where do some of the oldest people in the world live?", "Okinawa and Sardinia", ["Okinawa and Sardinia", "London and Paris", "New York"]],
   ["What do they hardly ever eat?", "meat", ["meat", "vegetables", "fish"]],
   ["When do they stop eating?", "when they're eighty per cent full", ["when they're eighty per cent full", "when the food is finished", "after one hour"]],
   ["How often do they usually see friends and family?", "every day", ["every day", "once a month", "hardly ever"]],
   ["What does the article say we should do?", "walk more and eat more plants", ["walk more and eat more plants", "move to Okinawa", "stop drinking water"]],
  ],
  glossario=[["in common", "em comum", "en común", "shared by both"], ["beans", "feijões", "legumbres, judías", "small seeds you cook and eat"], ["full", "cheio, satisfeito", "lleno", "you can't eat more"], ["reason", "motivo", "motivo", "why you do something"], ["plants", "plantas, vegetais", "plantas, vegetales", "food that grows: fruit, vegetables…"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Descreva os seus hábitos de saúde (cerca de 90 palavras): com que frequência você faz exercício, come frutas e verduras, dorme bem, bebe água. Depois diga o que você deveria e não deveria fazer.",
   es="Describe tus hábitos de salud (unas 90 palabras): con qué frecuencia haces ejercicio, comes fruta y verdura, duermes bien, bebes agua. Luego di qué deberías y qué no deberías hacer.",
   en="Describe your health habits (about 90 words): how often you exercise, eat fruit and vegetables, sleep well and drink water. Then say what you should and shouldn't do."),
  min=80, usar=["How often", "hardly ever", "times a week", "I should", "I shouldn't"],
  modelo="How often do I exercise? Not very often. I go cycling about twice a month, and I hardly ever go to the gym. I usually eat fruit for breakfast, but I only eat vegetables three times a week. I sleep about six hours a night, because I study late. I drink coffee five times a day, but I hardly ever drink water! I think I should exercise at least three times a week, and I should go to bed earlier. I shouldn't drink so much coffee, and I should drink more water.",
  dicas=dict(pt="How often…?; always / usually / hardly ever; twice a month / three times a week; I should / I shouldn't.", es="How often…?; always / usually / hardly ever; twice a month / three times a week; I should / I shouldn't.", en="How often…?; always / usually / hardly ever; twice a month / three times a week; I should / I shouldn't."),
 ),
 ex=[
  ["Let's talk about your ___.", "habits", ["habits", "habit's", "habitants"]],
  ["How ___ do you exercise?", "often", ["often", "much", "many"]],
  ["How often do you exercise? — Hardly ___. I drive everywhere.", "ever", ["ever", "never", "always"]],
  ["You should do some exercise at ___ three times a week.", "least", ["least", "last", "less"]],
  ["___ a thirty-minute walk.", "Even", ["Even", "Ever", "Every"]],
  ["How many ___ of fruit and vegetables do you eat?", "portions", ["portions", "potions", "parts's"]],
  ["I usually have a ___ for lunch.", "burger", ["burger", "burglar", "bugger"]],
  ["You shouldn't eat fast food so ___.", "often", ["often", "much", "lot"]],
  ["Five a day… OK. I'll ___.", "try", ["try", "tried", "trying"]],
  ["How often do you come to the ___?", "gym", ["gym", "jim", "game"]],
  ["That's too ___.", "much", ["much", "many", "more"]],
  ["I ___ more was always better!", "thought", ["thought", "think", "through"]],
 ],
 ex2=[
  ["I ___ go to the gym. (quase nunca)", "hardly ever", ["hardly ever", "ever hardly", "hard ever"]],
  ["She exercises three ___ a week.", "times", ["times", "time", "once"]],
  ["___ often do you eat fish?", "How", ["How", "What", "When"]],
  ["You should eat ___ sugar. (menos)", "less", ["less", "fewer", "little"]],
  ["You should eat ___ vegetables. (mais)", "more", ["more", "most", "much"]],
  ["I ___ have a burger for lunch. (normalmente)", "usually", ["usually", "usual", "use to"]],
  ["once a week = one ___ a week", "time", ["time", "times", "hour"]],
  ["Where does 'usually' go? ___ the main verb.", "Before", ["Before", "After", "At the end of"]],
 ],
 falar=[
  ["How often do you exercise?", "Com que frequência você faz exercício?", "¿Con qué frecuencia haces ejercicio?"],
  ["Hardly ever.", "Quase nunca.", "Casi nunca."],
  ["You should exercise at least three times a week.", "Você devia fazer exercício pelo menos três vezes por semana.", "Deberías hacer ejercicio por lo menos tres veces por semana."],
  ["Even a thirty-minute walk.", "Nem que seja uma caminhada de trinta minutos.", "Aunque sea un paseo de treinta minutos."],
  ["What about food?", "E a alimentação?", "¿Y la comida?"],
  ["I usually have a burger for lunch.", "Normalmente como um hambúrguer no almoço.", "Normalmente como una hamburguesa a mediodía."],
  ["You shouldn't eat fast food so often.", "Você não devia comer fast food com tanta frequência.", "No deberías comer comida rápida tan a menudo."],
  ["I'll try. I promise!", "Vou tentar. Prometo!", "Lo intentaré. ¡Lo prometo!"],
  ["That's too much.", "É demais.", "Es demasiado."],
  ["You should rest at least one day a week.", "Você devia descansar pelo menos um dia por semana.", "Deberías descansar por lo menos un día a la semana."],
 ],
 trans=[
  ["perg", "You exercise three times a week.", ["How often do you exercise?", "Do you exercise three times a week?"]],
  ["neg", "I usually eat fast food.", ["I don't usually eat fast food.", "I do not usually eat fast food."]],
  ["sujeito", "I hardly ever exercise.", ["He hardly ever exercises."], "He"],
  ["corrigir", "I exercise two times a week.", ["I exercise twice a week."]],
  ["corrigir", "I eat usually a burger for lunch.", ["I usually eat a burger for lunch.", "I usually have a burger for lunch."]],
  ["corrigir", "You should eat less vegetables and more sugar.", ["You should eat more vegetables and less sugar."]],
  ["corrigir", "How much often do you go to the gym?", ["How often do you go to the gym?"]],
  ["completar", "(Eu quase nunca bebo café) ___.", ["I hardly ever drink coffee."]],
  ["completar", "(Você devia dormir oito horas por noite) ___.", ["You should sleep eight hours a night.", "You should sleep for eight hours a night."]],
  ["completar", "(Com que frequência você come peixe?) ___?", ["How often do you eat fish?"]],
 ],
))

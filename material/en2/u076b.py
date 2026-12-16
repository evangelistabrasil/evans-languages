# Evans Languages — inglês v2 · B1 · Unidade 76 "Saúde e estilo de vida" · lições 756–760
L = []
HR = '<hr class="gram-sep">'

L.append(dict(
 id=756, tit="I eat too much sugar and not enough fibre", pt="Alimentação: too much / too many, not enough, a lot of, plenty of, (a) few / (a) little", es="Alimentación: too much / too many, not enough, a lot of, plenty of, (a) few / (a) little", en="Diet: too much / too many, not enough, a lot of, plenty of, (a) few / (a) little",
 cenas=[dict(pt="Com a nutricionista", es="Con la nutricionista", en="With the nutritionist"), dict(pt="No supermercado", es="En el supermercado", en="At the supermarket")],
 dlg=[
  ["Nutritionist", "I've looked at your food diary. Can we talk about it?", "Dei uma olhada no seu diário alimentar. Podemos conversar sobre ele?", "He mirado tu diario de comidas. ¿Podemos hablar de él?"],
  ["Ryan", "Sure. Is it bad?", "Claro. Está ruim?", "Claro. ¿Está mal?"],
  ["Nutritionist", "Not bad, but you're eating too much sugar. There's a lot of it in those energy drinks.", "Não está ruim, mas você está comendo açúcar demais. Tem muito naquelas bebidas energéticas.", "No está mal, pero tomas demasiado azúcar. Hay mucho en esas bebidas energéticas."],
  ["Ryan", "I know. I drink too many of them when I'm studying.", "Eu sei. Tomo muitas delas quando estou estudando.", "Lo sé. Me tomo demasiadas cuando estudio."],
  ["Nutritionist", "Also, you aren't eating enough fibre. Very few vegetables, and little fruit.", "Além disso, você não está comendo fibras suficientes. Pouquíssimas verduras e pouca fruta.", "Además, no tomas suficiente fibra. Muy poca verdura y poca fruta."],
  ["Ryan", "I eat a few apples a week…", "Eu como algumas maçãs por semana…", "Me como unas cuantas manzanas a la semana…"],
  ["Nutritionist", "That's a start! Try to have plenty of vegetables with every meal, and drink more water.", "Já é um começo! Tente comer bastante verdura em todas as refeições e beber mais água.", "¡Algo es algo! Intenta tomar mucha verdura en cada comida y beber más agua."],
  ["Ryan", "OK. I'll have a little less sugar and a lot more green stuff!", "Tá. Vou comer um pouco menos de açúcar e muito mais coisa verde!", "Vale. ¡Tomaré un poco menos de azúcar y mucho más de cosas verdes!"],
 ],
 cena2=[
  ["Ryan", "How much sugar is in this yoghurt?", "Quanto açúcar tem neste iogurte?", "¿Cuánto azúcar tiene este yogur?"],
  ["Mia", "Twelve grams. That's too much for a small pot.", "Doze gramas. É demais para um potinho.", "Doce gramos. Es demasiado para un yogur tan pequeño."],
  ["Ryan", "And how many calories are in these crisps?", "E quantas calorias têm essas batatinhas?", "¿Y cuántas calorías tienen estas patatas fritas?"],
  ["Mia", "Not many, but there's a lot of salt. Let's buy some nuts instead.", "Não muitas, mas tem muito sal. Vamos comprar castanhas em vez disso.", "No muchas, pero llevan mucha sal. Compremos frutos secos en su lugar."],
 ],
 voc=[
  ["food diary", "diário alimentar", "diario de comidas", "a record of what you eat"],
  ["too much (+ incontável)", "demais", "demasiado", "more than is good"],
  ["sugar", "açúcar", "azúcar", "a sweet substance"],
  ["energy drink", "bebida energética", "bebida energética", "a drink with caffeine and sugar"],
  ["too many (+ contável)", "demais", "demasiados", "a number that is too large"],
  ["not enough", "não… o suficiente", "no… suficiente", "less than you need"],
  ["fibre", "fibra", "fibra", "a part of plants that helps digestion"],
  ["very few", "pouquíssimos", "muy pocos", "a very small number of"],
  ["little (+ incontável)", "pouco", "poco", "not much"],
  ["a few", "alguns", "unos cuantos", "a small number of"],
  ["plenty of", "bastante, muito", "mucho, de sobra", "a lot of, enough or more"],
  ["meal", "refeição", "comida", "breakfast, lunch or dinner"],
  ["a little less", "um pouco menos", "un poco menos", "slightly less"],
  ["calorie", "caloria", "caloría", "a unit of energy in food"],
  ["crisps", "batatinhas (de pacote)", "patatas fritas (de bolsa)", "thin fried potato slices (UK)"],
  ["nuts", "castanhas, oleaginosas", "frutos secos", "hard-shelled seeds you eat"],
 ],
 gram=dict(
  pt="<b>Contável × incontável</b><br>• Contáveis: <i>apples · vegetables · calories · energy drinks</i><br>• Incontáveis: <i>sugar · salt · water · fruit · fibre · bread</i><br>• Pergunta: <i><b>How many</b> calories? · <b>How much</b> sugar?</i>" + HR +
     "<b>Demais / suficiente</b><br>• <i><b>too much</b> sugar</i> (incontável) · <i><b>too many</b> drinks</i> (contável)<br>• <i>You aren't eating <b>enough</b> fibre.</i> · <i>There isn't <b>enough</b> time.</i><br>• Adjetivo + enough: <i>I'm not fit <b>enough</b>.</i>" + HR +
     "<b>Quantidade</b><br>• <i><b>a lot of / lots of / plenty of</b></i> (ambos)<br>• <i><b>a few</b> apples</i> (alguns — positivo) × <i><b>few</b> vegetables</i> (poucos — negativo)<br>• <i><b>a little</b> sugar</i> (um pouco) × <i><b>little</b> fruit</i> (pouca)" + HR +
     "<b>Cuidado</b><br>• ✘ <i>too much drinks</i> → ✔ <i>too many drinks</i><br>• ✘ <i>enough fit</i> → ✔ <i>fit enough</i> · ✘ <i>a fruit</i> (geralmente incontável) → ✔ <i>a piece of fruit</i>",
  es="<b>Contable × incontable</b><br>• Contables: <i>apples · vegetables · calories · energy drinks</i><br>• Incontables: <i>sugar · salt · water · fruit · fibre · bread</i><br>• Pregunta: <i><b>How many</b> calories? · <b>How much</b> sugar?</i>" + HR +
     "<b>Demasiado / suficiente</b><br>• <i><b>too much</b> sugar</i> (incontable) · <i><b>too many</b> drinks</i> (contable)<br>• <i>You aren't eating <b>enough</b> fibre.</i> · <i>There isn't <b>enough</b> time.</i><br>• Adjetivo + enough: <i>I'm not fit <b>enough</b>.</i>" + HR +
     "<b>Cantidad</b><br>• <i><b>a lot of / lots of / plenty of</b></i> (ambos)<br>• <i><b>a few</b> apples</i> (unas cuantas — positivo) × <i><b>few</b> vegetables</i> (pocas — negativo)<br>• <i><b>a little</b> sugar</i> (un poco) × <i><b>little</b> fruit</i> (poca)" + HR +
     "<b>¡Ojo!</b><br>• ✘ <i>too much drinks</i> → ✔ <i>too many drinks</i><br>• ✘ <i>enough fit</i> → ✔ <i>fit enough</i> · ✘ <i>a fruit</i> (normalmente incontable) → ✔ <i>a piece of fruit</i>",
  en="Countable (<i>how many</i>) × uncountable (<i>how much</i>)" + HR +
     "<i>too much + U · too many + C · not enough + noun · adj + enough</i>" + HR +
     "<i>a lot of · plenty of · a few × few · a little × little</i>" + HR +
     "✘ <i>too much drinks</i> · ✘ <i>enough fit</i> · <i>a piece of fruit</i>",
 ),
 leitura=dict(
  tit="Hidden sugar: where is it?",
  texto="Most people know that sweets, cakes and fizzy drinks contain a lot of sugar. But many are surprised to discover how much sugar is hidden in foods that don't taste sweet at all.\nThe World Health Organization recommends that adults have no more than about 25 grams of \"free sugars\" a day — roughly six teaspoons. Free sugars are those added to food, plus the sugar in honey, syrups and fruit juice. However, the average European eats far more than that, and teenagers often eat twice the recommended amount.\nWhere does it all come from? A can of cola has around 35 grams — already more than the daily limit. But there are also surprising amounts in bread, pasta sauces, tomato ketchup, breakfast cereals and \"healthy\" products such as flavoured yoghurts and cereal bars. Even some salad dressings contain a few spoonfuls.\nFruit juice is another trap. Although it comes from fruit, a glass of orange juice can contain as much sugar as a can of soft drink, and it has very little of the fibre that whole fruit contains. Nutritionists say that eating an orange is a much better choice than drinking its juice.\nSo what can you do? Experts suggest reading food labels carefully: ingredients are listed in order of quantity, so if sugar is near the top, there's a lot of it. Look out for other names too, such as glucose, fructose and corn syrup. Finally, cooking more meals at home is one of the easiest ways to know exactly what you're eating.",
  perguntas=[
   ["How much free sugar does the WHO recommend per day for adults?", "about 25 grams", ["about 25 grams", "about 100 grams", "about 5 grams"]],
   ["How much sugar is in a can of cola?", "around 35 grams", ["around 35 grams", "around 5 grams", "around 100 grams"]],
   ["Which food is mentioned as a surprising source of sugar?", "pasta sauce", ["pasta sauce", "boiled eggs", "fresh fish"]],
   ["Why is eating an orange better than drinking orange juice?", "Whole fruit has more fibre.", ["Whole fruit has more fibre.", "Juice has no sugar.", "Oranges are cheaper."]],
   ["What does it mean if sugar is near the top of the ingredients list?", "There's a lot of it.", ["There's a lot of it.", "There's very little.", "It's natural sugar."]],
  ],
  glossario=[["hidden", "escondido", "oculto", "not easy to see"], ["teaspoon", "colher de chá", "cucharadita", "a small spoon"], ["syrup", "xarope", "sirope", "a thick sweet liquid"], ["trap", "armadilha", "trampa", "something that tricks you"], ["label", "rótulo", "etiqueta", "a piece of paper with information on a product"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Descreva a sua alimentação numa semana normal (cerca de 100 palavras): o que você come demais, o que não come o suficiente e o que quer mudar. Use too much, too many, not enough, a lot of / plenty of, a few e a little.",
   es="Describe tu alimentación en una semana normal (unas 100 palabras): qué comes demasiado, qué no comes lo suficiente y qué quieres cambiar. Usa too much, too many, not enough, a lot of / plenty of, a few y a little.",
   en="Describe your diet in a normal week (about 100 words): what you eat too much of, what you don't eat enough of and what you want to change. Use too much, too many, not enough, a lot of / plenty of, a few and a little."),
  min=90, usar=["too much", "too many", "enough", "plenty of", "a few", "a little"],
  modelo="My diet isn't terrible, but it could definitely be better. I eat plenty of fruit, especially bananas and oranges, and I cook pasta with vegetables a few times a week. The problem is that I drink too much coffee — usually four or five cups a day — and I eat too many biscuits at work. I also don't drink enough water, especially in winter. At weekends I often eat a lot of takeaway food. I'd like to change a few things. First, I'm going to have a little less coffee and more water. I'd also like to bring fruit to the office instead of biscuits.",
  dicas=dict(pt="My diet isn't…, but… · I eat plenty of…, especially… · I… a few times a week · The problem is that I drink too much… and I eat too many… · I also don't… enough… · At weekends I often eat a lot of… · I'd like to change a few things · I'm going to have a little less… and more…", es="My diet isn't…, but… · I eat plenty of…, especially… · I… a few times a week · The problem is that I drink too much… and I eat too many… · I also don't… enough… · At weekends I often eat a lot of… · I'd like to change a few things · I'm going to have a little less… and more…", en="My diet isn't…, but… · I eat plenty of…, especially… · I… a few times a week · The problem is that I drink too much… and I eat too many… · I also don't… enough… · At weekends I often eat a lot of… · I'd like to change a few things · I'm going to have a little less… and more…"),
 ),
 ex=[
  ["I've looked at your food ___.", "diary", ["diary", "dairy", "daily"]],
  ["You're eating too ___ sugar.", "much", ["much", "many", "lot"]],
  ["There's a lot ___ it in those energy drinks.", "of", ["of", "from", "in"]],
  ["I drink too ___ of them when I'm studying.", "many", ["many", "much", "lot"]],
  ["You aren't eating ___ fibre.", "enough", ["enough", "too", "plenty"]],
  ["Very ___ vegetables.", "few", ["few", "little", "less"]],
  ["… and ___ fruit.", "little", ["little", "few", "a few of"]],
  ["I eat a ___ apples a week.", "few", ["few", "little", "lot"]],
  ["Try to have ___ of vegetables with every meal.", "plenty", ["plenty", "enough", "much"]],
  ["I'll have a ___ less sugar.", "little", ["little", "few", "lot"]],
  ["How ___ sugar is in this yoghurt?", "much", ["much", "many", "lot"]],
  ["How ___ calories are in these crisps?", "many", ["many", "much", "lot"]],
 ],
 ex2=[
  ["There aren't ___ chairs for everyone.", "enough", ["enough", "much", "little"]],
  ["I'm not fit ___ to run a marathon.", "enough", ["enough", "too", "plenty"]],
  ["There's too ___ salt in this soup.", "much", ["much", "many", "few"]],
  ["Few people ___ how much sugar is in juice.", "know", ["know", "knows", "knowing"]],
  ["Could I have a ___ milk in my tea, please?", "little", ["little", "few", "many"]],
  ["I've got ___ friends who are vegetarian — about four.", "a few", ["a few", "a little", "much"]],
  ["Have you got a ___ of fruit for the journey?", "piece", ["piece", "slice of", "fruit"]],
  ["Don't worry, we've got ___ of time.", "plenty", ["plenty", "many", "enough of"]],
 ],
 falar=[
  ["I've looked at your food diary. Can we talk about it?", "Dei uma olhada no seu diário alimentar. Podemos conversar sobre ele?", "He mirado tu diario de comidas. ¿Podemos hablar de él?"],
  ["Not bad, but you're eating too much sugar.", "Não está ruim, mas você está comendo açúcar demais.", "No está mal, pero tomas demasiado azúcar."],
  ["I drink too many of them when I'm studying.", "Tomo muitas delas quando estou estudando.", "Me tomo demasiadas cuando estudio."],
  ["You aren't eating enough fibre.", "Você não está comendo fibras suficientes.", "No tomas suficiente fibra."],
  ["Very few vegetables, and little fruit.", "Pouquíssimas verduras e pouca fruta.", "Muy poca verdura y poca fruta."],
  ["Try to have plenty of vegetables with every meal, and drink more water.", "Tente comer bastante verdura em todas as refeições e beber mais água.", "Intenta tomar mucha verdura en cada comida y beber más agua."],
  ["I'll have a little less sugar and a lot more green stuff!", "Vou comer um pouco menos de açúcar e muito mais coisa verde!", "¡Tomaré un poco menos de azúcar y mucho más de cosas verdes!"],
  ["How much sugar is in this yoghurt?", "Quanto açúcar tem neste iogurte?", "¿Cuánto azúcar tiene este yogur?"],
  ["Twelve grams. That's too much for a small pot.", "Doze gramas. É demais para um potinho.", "Doce gramos. Es demasiado para un yogur tan pequeño."],
  ["Not many, but there's a lot of salt. Let's buy some nuts instead.", "Não muitas, mas tem muito sal. Vamos comprar castanhas em vez disso.", "No muchas, pero llevan mucha sal. Compremos frutos secos en su lugar."],
 ],
 trans=[
  ["neg", "You're eating enough fibre.", ["You aren't eating enough fibre.", "You're not eating enough fibre.", "You are not eating enough fibre."]],
  ["perg", "There's a lot of sugar in this yoghurt.", ["Is there a lot of sugar in this yoghurt?"]],
  ["sujeito", "I drink too many energy drinks.", ["He drinks too many energy drinks."], "He"],
  ["corrigir", "I drink too much energy drinks.", ["I drink too many energy drinks."]],
  ["corrigir", "How many sugar is in this cereal?", ["How much sugar is in this cereal?"]],
  ["corrigir", "I'm not enough fit to run 10K.", ["I'm not fit enough to run 10K."]],
  ["corrigir", "I eat a fruit every morning.", ["I eat a piece of fruit every morning."]],
  ["completar", "(…açúcar demais) …too ___ sugar", ["much"]],
  ["completar", "(…fibras suficientes) …___ fibre", ["enough"]],
  ["completar", "(…bastante verdura) …___ of vegetables", ["plenty", "lots", "a lot"]],
 ],
))

L.append(dict(
 id=757, tit="Take one tablet twice a day unless you feel worse", pt="Na farmácia: instruções, unless, as long as, in case, avoid + -ing", es="En la farmacia: instrucciones, unless, as long as, in case, avoid + -ing", en="At the pharmacy: instructions, unless, as long as, in case, avoid + -ing",
 cenas=[dict(pt="No balcão da farmácia", es="En el mostrador de la farmacia", en="At the pharmacy counter"), dict(pt="Lendo a bula", es="Leyendo el prospecto", en="Reading the leaflet")],
 dlg=[
  ["Pharmacist", "Hello. How can I help?", "Olá. Como posso ajudar?", "Hola. ¿En qué puedo ayudarle?"],
  ["Nora", "I've got a really sore throat and a blocked nose. Can you recommend something?", "Estou com a garganta muito inflamada e o nariz entupido. Pode recomendar alguma coisa?", "Tengo la garganta muy irritada y la nariz taponada. ¿Me puede recomendar algo?"],
  ["Pharmacist", "Are you taking any other medicine at the moment?", "Está tomando algum outro medicamento no momento?", "¿Está tomando algún otro medicamento ahora mismo?"],
  ["Nora", "No, nothing.", "Não, nada.", "No, nada."],
  ["Pharmacist", "Then try these throat sweets. Take one every three hours, but no more than eight a day.", "Então experimente estas pastilhas para a garganta. Tome uma a cada três horas, mas não mais de oito por dia.", "Entonces pruebe estas pastillas para la garganta. Tome una cada tres horas, pero no más de ocho al día."],
  ["Nora", "And for my nose?", "E para o nariz?", "¿Y para la nariz?"],
  ["Pharmacist", "This spray is fine as long as you don't use it for more than five days.", "Este spray está bem, desde que você não use por mais de cinco dias.", "Este espray está bien siempre que no lo use más de cinco días."],
  ["Pharmacist", "Drink plenty of liquids, and see a doctor if you aren't better in a week.", "Beba bastante líquido e procure um médico se não melhorar em uma semana.", "Beba mucho líquido y vaya al médico si no está mejor en una semana."],
 ],
 cena2=[
  ["Nora", "It says here: \"Avoid driving after taking this medicine.\"", "Aqui diz: \"Evite dirigir depois de tomar este medicamento.\"", "Aquí dice: \"Evite conducir después de tomar este medicamento\"."],
  ["Liam", "Then don't take it unless you're staying at home.", "Então não tome a não ser que vá ficar em casa.", "Entonces no te lo tomes a menos que te quedes en casa."],
  ["Nora", "I'll keep some in my bag in case I need it at work, then.", "Então vou deixar um pouco na bolsa caso eu precise no trabalho.", "Pues llevaré un poco en el bolso por si lo necesito en el trabajo."],
  ["Liam", "Good idea. And keep it away from the kids.", "Boa ideia. E mantenha longe das crianças.", "Buena idea. Y mantenlo lejos de los niños."],
 ],
 voc=[
  ["pharmacist", "farmacêutico", "farmacéutico", "a person who prepares and sells medicine"],
  ["sore throat", "dor de garganta", "dolor de garganta", "pain in your throat"],
  ["blocked nose", "nariz entupido", "nariz taponada", "a nose you can't breathe through"],
  ["medicine", "remédio, medicamento", "medicamento", "something you take to get better"],
  ["throat sweets", "pastilhas para a garganta", "pastillas para la garganta", "sweets that help a sore throat"],
  ["every three hours", "a cada três horas", "cada tres horas", "at 3-hour intervals"],
  ["no more than", "não mais de", "no más de", "a maximum of"],
  ["spray", "spray", "espray", "liquid that comes out in small drops"],
  ["as long as", "desde que", "siempre que", "only if"],
  ["liquids", "líquidos", "líquidos", "water, juice, tea etc."],
  ["avoid + -ing", "evitar", "evitar", "keep away from doing"],
  ["unless", "a não ser que", "a menos que", "except if"],
  ["in case", "caso, para o caso de", "por si", "because it might happen"],
  ["keep away from", "manter longe de", "mantener lejos de", "not let near"],
  ["tablet", "comprimido", "pastilla, comprimido", "a small solid piece of medicine"],
  ["leaflet", "bula, folheto", "prospecto", "a paper with information"],
 ],
 gram=dict(
  pt="<b>Instruções</b> (imperativo)<br>• <i><b>Take</b> one tablet twice a day. · <b>Don't take</b> more than eight.</i><br>• <i>every three hours · twice a day · with food · before meals</i><br>• <i><b>Avoid driving</b> after taking this medicine.</i> (avoid + -ing)" + HR +
     "<b>unless</b> = if… not<br>• <i>Don't take it <b>unless</b> you're staying at home.</i> = …if you aren't staying at home.<br>• ✘ <i>unless you aren't</i> (dupla negativa)" + HR +
     "<b>as long as</b> = desde que / só se<br>• <i>It's fine <b>as long as</b> you don't use it for more than five days.</i>" + HR +
     "<b>in case</b> = por precaução (algo <i>pode</i> acontecer)<br>• <i>I'll keep some in my bag <b>in case</b> I need it.</i><br>• Diferente de <i>if</i>: <i>Take an umbrella <b>in case</b> it rains</i> (leve agora) × <i>Take an umbrella <b>if</b> it rains</i> (só se chover)<br>• ✘ <i>in case I will need it</i> → presente",
  es="<b>Instrucciones</b> (imperativo)<br>• <i><b>Take</b> one tablet twice a day. · <b>Don't take</b> more than eight.</i><br>• <i>every three hours · twice a day · with food · before meals</i><br>• <i><b>Avoid driving</b> after taking this medicine.</i> (avoid + -ing)" + HR +
     "<b>unless</b> = if… not<br>• <i>Don't take it <b>unless</b> you're staying at home.</i> = …if you aren't staying at home.<br>• ✘ <i>unless you aren't</i> (doble negación)" + HR +
     "<b>as long as</b> = siempre que / solo si<br>• <i>It's fine <b>as long as</b> you don't use it for more than five days.</i>" + HR +
     "<b>in case</b> = por si acaso (algo <i>puede</i> pasar)<br>• <i>I'll keep some in my bag <b>in case</b> I need it.</i><br>• Distinto de <i>if</i>: <i>Take an umbrella <b>in case</b> it rains</i> (llévalo ya) × <i>Take an umbrella <b>if</b> it rains</i> (solo si llueve)<br>• ✘ <i>in case I will need it</i> → presente",
  en="<i>Take · Don't take · every three hours · twice a day · Avoid + -ing</i>" + HR +
     "<i>unless</i> = if… not ✘ <i>unless you aren't</i>" + HR +
     "<i>as long as</i> = only if" + HR +
     "<i>in case</i> = as a precaution × <i>if</i> · present tense after <i>in case</i>",
 ),
 leitura=dict(
  tit="Your local pharmacist: more than just medicine",
  texto="When we feel unwell, many of us immediately try to book an appointment with a doctor. But for many minor health problems, there is often a faster option: the local pharmacy.\nPharmacists study for at least five years and are experts in medicines. They can give advice on common problems such as colds, coughs, sore throats, headaches, allergies, insect bites and minor skin problems. In many European countries, you don't need an appointment — you can simply walk in and ask to speak to the pharmacist, often in a private room.\nPharmacists can also check that different medicines are safe to take together. This is especially important for older people, who often take several medicines at the same time. \"Many people don't realise that some common painkillers shouldn't be taken with certain other medicines,\" explains Ana Ruiz, a pharmacist in Valencia. \"Unless you check, you might not know.\"\nThey also give important instructions. For example, some antibiotics must be taken with food, while others work better on an empty stomach. Some medicines make you sleepy, so you should avoid driving. And many people stop taking their medicine as soon as they feel better, even though they should finish the whole course.\nOf course, pharmacists know when a problem is too serious for them. If your symptoms are severe or don't improve, they will tell you to see a doctor. But as long as the problem is minor, a quick visit to the pharmacy can save you — and your doctor — a lot of time.",
  perguntas=[
   ["How long do pharmacists study?", "at least five years", ["at least five years", "one year", "six months"]],
   ["Which problem can a pharmacist help with?", "insect bites", ["insect bites", "broken legs", "heart surgery"]],
   ["Why is checking medicines especially important for older people?", "They often take several medicines at the same time.", ["They often take several medicines at the same time.", "They never read instructions.", "They can't visit doctors."]],
   ["What mistake do many people make?", "stopping their medicine as soon as they feel better", ["stopping their medicine as soon as they feel better", "taking medicine with water", "asking too many questions"]],
   ["What will a pharmacist do if your symptoms are severe?", "tell you to see a doctor", ["tell you to see a doctor", "give you stronger medicine", "ignore them"]],
  ],
  glossario=[["minor", "pequeno, leve", "leve, menor", "not serious"], ["insect bite", "picada de inseto", "picadura de insecto", "a small wound from an insect"], ["painkiller", "analgésico", "analgésico", "medicine that stops pain"], ["on an empty stomach", "em jejum", "en ayunas", "without eating first"], ["course", "tratamento completo", "tratamiento completo", "the full number of doses"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Um amigo vai ficar alguns dias cuidando da casa e do gato de vocês. Escreva um bilhete com instruções (cerca de 90 palavras) sobre o gato e um remédio que ele toma. Use imperativos, twice a day / every…, unless, as long as, in case e avoid + -ing.",
   es="Un amigo se va a quedar unos días cuidando de la casa y del gato. Escribe una nota con instrucciones (unas 90 palabras) sobre el gato y una medicina que toma. Usa imperativos, twice a day / every…, unless, as long as, in case y avoid + -ing.",
   en="A friend is going to look after your flat and your cat for a few days. Write a note with instructions (about 90 words) about the cat and a medicine it takes. Use imperatives, twice a day / every…, unless, as long as, in case and avoid + -ing."),
  min=80, usar=["twice a day", "unless", "as long as", "in case", "Avoid"],
  modelo="Hi Pedro,\nThanks so much for looking after Tiger! Here are a few instructions. Give him one small bowl of dry food twice a day, at about 8 a.m. and 7 p.m. He also needs half a tablet every morning for his kidneys — hide it in a piece of cheese. Don't give him milk, unless it's the special cat milk in the fridge. He can go out on the balcony as long as you stay with him. Avoid leaving the windows open, because he likes to escape! I've left the vet's number on the fridge in case there's a problem.\nSee you on Sunday,\nClara",
  dicas=dict(pt="Hi…, · Thanks so much for looking after…! · Give him… twice a day, at… · He also needs… every morning · Don't give him…, unless… · He can… as long as you… · Avoid + -ing…, because… · I've left… in case… · See you on…,", es="Hi…, · Thanks so much for looking after…! · Give him… twice a day, at… · He also needs… every morning · Don't give him…, unless… · He can… as long as you… · Avoid + -ing…, because… · I've left… in case… · See you on…,", en="Hi…, · Thanks so much for looking after…! · Give him… twice a day, at… · He also needs… every morning · Don't give him…, unless… · He can… as long as you… · Avoid + -ing…, because… · I've left… in case… · See you on…,"),
 ),
 ex=[
  ["I've got a really ___ throat.", "sore", ["sore", "sour", "sure"]],
  ["… and a ___ nose.", "blocked", ["blocked", "blocking", "block"]],
  ["Are you taking any other ___ at the moment?", "medicine", ["medicine", "medical", "medic"]],
  ["Take one every three ___.", "hours", ["hours", "hour", "times"]],
  ["… but no more ___ eight a day.", "than", ["than", "that", "of"]],
  ["This spray is fine as ___ as you don't use it for more than five days.", "long", ["long", "far", "soon"]],
  ["Drink plenty of ___.", "liquids", ["liquids", "liquid of", "liquors"]],
  ["See a doctor if you aren't ___ in a week.", "better", ["better", "good", "best"]],
  ["Avoid ___ after taking this medicine.", "driving", ["driving", "to drive", "drive"]],
  ["Don't take it ___ you're staying at home.", "unless", ["unless", "if", "in case"]],
  ["I'll keep some in my bag in ___ I need it at work.", "case", ["case", "cause", "course"]],
  ["Keep it ___ from the kids.", "away", ["away", "far of", "out"]],
 ],
 ex2=[
  ["Take this medicine ___ a day, morning and evening.", "twice", ["twice", "two", "second"]],
  ["Take some snacks in case you ___ hungry on the train.", "get", ["get", "will get", "got"]],
  ["You can borrow my car as long as you ___ careful.", "are", ["are", "will be", "were"]],
  ["I won't go ___ you come with me.", "unless", ["unless", "if", "in case"]],
  ["Avoid ___ heavy things for a few days.", "lifting", ["lifting", "to lift", "lift"]],
  ["Take the tablets ___ food, not on an empty stomach.", "with", ["with", "for", "by"]],
  ["Please read the ___ before taking this medicine.", "leaflet", ["leaflet", "leaf", "letter"]],
  ["Don't ___ more than the recommended dose.", "take", ["take", "taking", "took"]],
 ],
 falar=[
  ["I've got a really sore throat and a blocked nose.", "Estou com a garganta muito inflamada e o nariz entupido.", "Tengo la garganta muy irritada y la nariz taponada."],
  ["Are you taking any other medicine at the moment?", "Está tomando algum outro medicamento no momento?", "¿Está tomando algún otro medicamento ahora mismo?"],
  ["Take one every three hours, but no more than eight a day.", "Tome uma a cada três horas, mas não mais de oito por dia.", "Tome una cada tres horas, pero no más de ocho al día."],
  ["This spray is fine as long as you don't use it for more than five days.", "Este spray está bem, desde que você não use por mais de cinco dias.", "Este espray está bien siempre que no lo use más de cinco días."],
  ["Drink plenty of liquids, and see a doctor if you aren't better in a week.", "Beba bastante líquido e procure um médico se não melhorar em uma semana.", "Beba mucho líquido y vaya al médico si no está mejor en una semana."],
  ["It says here: \"Avoid driving after taking this medicine.\"", "Aqui diz: \"Evite dirigir depois de tomar este medicamento.\"", "Aquí dice: \"Evite conducir después de tomar este medicamento\"."],
  ["Then don't take it unless you're staying at home.", "Então não tome a não ser que vá ficar em casa.", "Entonces no te lo tomes a menos que te quedes en casa."],
  ["I'll keep some in my bag in case I need it at work.", "Vou deixar um pouco na bolsa caso eu precise no trabalho.", "Llevaré un poco en el bolso por si lo necesito en el trabajo."],
  ["Good idea. And keep it away from the kids.", "Boa ideia. E mantenha longe das crianças.", "Buena idea. Y mantenlo lejos de los niños."],
  ["Can you recommend something for a sore throat?", "Pode recomendar alguma coisa para dor de garganta?", "¿Me puede recomendar algo para el dolor de garganta?"],
 ],
 trans=[
  ["neg", "I'm taking other medicine at the moment.", ["I'm not taking other medicine at the moment.", "I am not taking other medicine at the moment.", "I'm not taking any other medicine at the moment."]],
  ["perg", "You're taking other medicine.", ["Are you taking other medicine?", "Are you taking any other medicine?"]],
  ["sujeito", "I'll keep some in my bag in case I need it.", ["She'll keep some in her bag in case she needs it.", "She will keep some in her bag in case she needs it."], "She"],
  ["corrigir", "Avoid to drive after taking this medicine.", ["Avoid driving after taking this medicine."]],
  ["corrigir", "Don't take it unless you aren't staying at home.", ["Don't take it unless you're staying at home.", "Don't take it if you aren't staying at home."]],
  ["corrigir", "Take some water in case you will get thirsty.", ["Take some water in case you get thirsty."]],
  ["corrigir", "Take one tablet two times for day.", ["Take one tablet twice a day.", "Take one tablet two times a day."]],
  ["completar", "(…a não ser que vá ficar em casa) …___ you're staying at home", ["unless"]],
  ["completar", "(…desde que não use…) …as ___ as you don't use it", ["long"]],
  ["completar", "(…caso eu precise) …in ___ I need it", ["case"]],
 ],
))

L.append(dict(
 id=758, tit="I wish I had more free time", pt="Equilíbrio entre trabalho e vida: I wish + passado, I wish I could, If only…", es="Equilibrio entre trabajo y vida: I wish + pasado, I wish I could, If only…", en="Work-life balance: I wish + past simple, I wish I could, If only…",
 cenas=[dict(pt="O desabafo", es="El desahogo", en="Letting off steam"), dict(pt="Planejando mudanças", es="Planeando cambios", en="Planning changes")],
 dlg=[
  ["Eva", "You look stressed. Long day?", "Você está com cara de estressado. Dia longo?", "Pareces estresado. ¿Día largo?"],
  ["Sam", "Long week. I wish I didn't have to work every Saturday.", "Semana longa. Queria não ter que trabalhar todo sábado.", "Semana larga. Ojalá no tuviera que trabajar todos los sábados."],
  ["Eva", "That's tough. You hardly ever see your family.", "Que difícil. Você quase nunca vê a sua família.", "Qué duro. Casi nunca ves a tu familia."],
  ["Sam", "I know. I wish I could spend more time with my kids.", "Eu sei. Queria poder passar mais tempo com os meus filhos.", "Lo sé. Ojalá pudiera pasar más tiempo con mis hijos."],
  ["Eva", "Have you talked to your boss?", "Já falou com o seu chefe?", "¿Has hablado con tu jefe?"],
  ["Sam", "Not yet. If only she were more flexible!", "Ainda não. Se ao menos ela fosse mais flexível!", "Todavía no. ¡Si al menos fuera más flexible!"],
  ["Eva", "You never know. Lots of companies offer part-time contracts now.", "Nunca se sabe. Muitas empresas oferecem contratos de meio período agora.", "Nunca se sabe. Ahora muchas empresas ofrecen contratos a media jornada."],
  ["Sam", "True. I wish I knew how to ask without sounding lazy.", "É verdade. Queria saber como pedir sem parecer preguiçoso.", "Es verdad. Ojalá supiera cómo pedirlo sin parecer vago."],
 ],
 cena2=[
  ["Eva", "So, what would you change if you could?", "E aí, o que você mudaria se pudesse?", "Bueno, ¿qué cambiarías si pudieras?"],
  ["Sam", "I'd work four days a week and have Saturdays free.", "Eu trabalharia quatro dias por semana e teria os sábados livres.", "Trabajaría cuatro días a la semana y tendría los sábados libres."],
  ["Eva", "Then write it down and take it to your boss on Monday.", "Então escreva isso e leve para a sua chefe na segunda.", "Entonces escríbelo y llévaselo a tu jefa el lunes."],
  ["Sam", "You're right. I'll stop wishing and start doing!", "Você tem razão. Vou parar de desejar e começar a fazer!", "Tienes razón. ¡Dejaré de desear y empezaré a hacer!"],
 ],
 voc=[
  ["Long day?", "Dia longo?", "¿Día largo?", "was your day tiring?"],
  ["I wish I didn't have to…", "Queria não ter que…", "Ojalá no tuviera que…", "I'm sorry that I must…"],
  ["That's tough.", "Que difícil.", "Qué duro.", "that's hard"],
  ["hardly ever", "quase nunca", "casi nunca", "almost never"],
  ["I wish I could…", "Queria poder…", "Ojalá pudiera…", "I'd like to be able to…"],
  ["spend time with", "passar tempo com", "pasar tiempo con", "be together with"],
  ["boss", "chefe", "jefe", "the person in charge at work"],
  ["If only…!", "Se ao menos…!", "¡Si al menos…!", "a strong wish"],
  ["flexible", "flexível", "flexible", "able to change easily"],
  ["You never know.", "Nunca se sabe.", "Nunca se sabe.", "it's possible"],
  ["part-time", "meio período", "a media jornada", "working fewer hours than full-time"],
  ["contract", "contrato", "contrato", "a written work agreement"],
  ["sound lazy", "parecer preguiçoso", "parecer vago", "seem not to want to work"],
  ["work-life balance", "equilíbrio entre trabalho e vida", "conciliación", "time for work and for life"],
  ["write it down", "anotar", "apuntarlo", "put it on paper"],
  ["four-day week", "semana de quatro dias", "semana de cuatro días", "working Monday to Thursday, for example"],
 ],
 gram=dict(
  pt="<b>wish + passado simples</b> (desejo sobre o presente, irreal)<br>• <i>I wish I <b>had</b> more free time.</i> (não tenho)<br>• <i>I wish I <b>didn't have to</b> work on Saturdays.</i> (tenho que trabalhar)<br>• <i>I wish I <b>knew</b> how to ask.</i> (não sei)" + HR +
     "<b>wish + could</b> (habilidade / possibilidade)<br>• <i>I wish I <b>could</b> spend more time with my kids.</i><br>• <i>I wish I could speak Japanese.</i>" + HR +
     "<b>wish + were</b><br>• <i>I wish she <b>were</b> more flexible.</i> (formal; <i>was</i> é comum na fala)<br>• <i><b>If only</b> she were more flexible!</i> = desejo forte" + HR +
     "<b>Cuidado</b><br>• ✘ <i>I wish I have more time</i> → ✔ <i>I wish I <b>had</b></i><br>• ✘ <i>I wish I can</i> → ✔ <i>I wish I <b>could</b></i><br>• Para o futuro real use <i>hope</i>: <i>I <b>hope</b> my boss agrees.</i>",
  es="<b>wish + pasado simple</b> (deseo sobre el presente, irreal)<br>• <i>I wish I <b>had</b> more free time.</i> (no tengo)<br>• <i>I wish I <b>didn't have to</b> work on Saturdays.</i> (tengo que trabajar)<br>• <i>I wish I <b>knew</b> how to ask.</i> (no sé)" + HR +
     "<b>wish + could</b> (capacidad / posibilidad)<br>• <i>I wish I <b>could</b> spend more time with my kids.</i><br>• <i>I wish I could speak Japanese.</i>" + HR +
     "<b>wish + were</b><br>• <i>I wish she <b>were</b> more flexible.</i> (formal; <i>was</i> es frecuente al hablar)<br>• <i><b>If only</b> she were more flexible!</i> = deseo fuerte" + HR +
     "<b>¡Ojo!</b><br>• ✘ <i>I wish I have more time</i> → ✔ <i>I wish I <b>had</b></i><br>• ✘ <i>I wish I can</i> → ✔ <i>I wish I <b>could</b></i><br>• Para el futuro real usa <i>hope</i>: <i>I <b>hope</b> my boss agrees.</i>",
  en="<i>I wish I had · I wish I didn't have to · I wish I knew</i> (present, unreal)" + HR +
     "<i>I wish I could…</i>" + HR +
     "<i>I wish she were · If only…!</i>" + HR +
     "✘ <i>wish I have</i> · ✘ <i>wish I can</i> · real future → <i>hope</i>",
 ),
 leitura=dict(
  tit="The four-day week: a dream or the future?",
  texto="\"I wish I had more time.\" It's one of the most common complaints of modern life. Between long working hours, commuting, housework and family responsibilities, many people feel they never have time for themselves. But a growing number of companies are trying a radical solution: the four-day working week.\nIn 2022, around 60 companies in the UK took part in the world's largest trial. For six months, employees worked four days a week instead of five, for the same salary. The idea was simple: if people were less tired and stressed, they would work more efficiently and get the same amount done in less time.\nThe results surprised many people. Most companies reported that productivity stayed the same or even improved. Staff took fewer sick days, and far fewer people left their jobs. Employees said they slept better, did more exercise and spent more time with their families. At the end of the trial, the vast majority of companies decided to continue with the four-day week.\nHowever, the model doesn't work for everyone. Hospitals, schools and shops need people every day, so it can be difficult to organise. Some employees also found that their four days were more intense, with fewer breaks and shorter lunches.\nStill, the idea is spreading. Countries such as Spain, Belgium and Iceland have also experimented with shorter working weeks. As one employee from the UK trial said: \"Before, I wished I could see my children more. Now I pick them up from school every Friday. I can't imagine going back.\"",
  perguntas=[
   ["How many companies took part in the UK trial?", "around 60", ["around 60", "around 6", "around 600"]],
   ["Did employees' salaries change during the trial?", "No, they stayed the same.", ["No, they stayed the same.", "Yes, they went down.", "Yes, they went up."]],
   ["What happened to productivity in most companies?", "It stayed the same or improved.", ["It stayed the same or improved.", "It fell sharply.", "Nobody measured it."]],
   ["Why is the model difficult for hospitals and schools?", "They need people every day.", ["They need people every day.", "They are too small.", "Their staff don't want it."]],
   ["What does the employee do now on Fridays?", "picks up the children from school", ["picks up the children from school", "works longer hours", "goes to the office"]],
  ],
  glossario=[["commuting", "deslocamento diário (casa-trabalho)", "desplazamiento al trabajo", "travelling to and from work"], ["trial", "teste, experiência", "prueba", "a test of something new"], ["efficiently", "de forma eficiente", "de forma eficiente", "without wasting time"], ["productivity", "produtividade", "productividad", "how much work is done"], ["intense", "intenso", "intenso", "very busy and demanding"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um post (cerca de 100 palavras) sobre o seu equilíbrio entre trabalho (ou estudo) e vida pessoal. O que você gostaria que fosse diferente? Use I wish + passado (pelo menos três vezes), I wish I could, If only… e termine com um plano realista com hope ou going to.",
   es="Escribe un post (unas 100 palabras) sobre tu equilibrio entre trabajo (o estudios) y vida personal. ¿Qué te gustaría que fuera distinto? Usa I wish + pasado (al menos tres veces), I wish I could, If only… y termina con un plan realista con hope o going to.",
   en="Write a post (about 100 words) about your work (or study)-life balance. What would you like to be different? Use I wish + past (at least three times), I wish I could, If only… and finish with a realistic plan with hope or going to."),
  min=90, usar=["I wish I had", "I wish I didn't", "I wish I could", "If only", "hope"],
  modelo="My life at the moment is busy, to say the least. I'm studying engineering and working twenty hours a week in a café. I wish I had more time to sleep — I'm usually in bed after midnight and up at six. I wish I didn't live so far from the university, too, because I spend two hours a day on buses. I wish I could go home to see my parents more often, but the tickets are expensive. If only the week had eight days! Next term I'm going to reduce my hours at the café, and I hope I'll find a room closer to the campus.",
  dicas=dict(pt="My life at the moment is… · I'm studying… and working… · I wish I had more time to… · I wish I didn't…, because… · I wish I could…, but… · If only…! · Next… I'm going to…, and I hope…", es="My life at the moment is… · I'm studying… and working… · I wish I had more time to… · I wish I didn't…, because… · I wish I could…, but… · If only…! · Next… I'm going to…, and I hope…", en="My life at the moment is… · I'm studying… and working… · I wish I had more time to… · I wish I didn't…, because… · I wish I could…, but… · If only…! · Next… I'm going to…, and I hope…"),
 ),
 ex=[
  ["You look stressed. Long ___?", "day", ["day", "days of", "daily"]],
  ["I wish I didn't ___ to work every Saturday.", "have", ["have", "had", "having"]],
  ["That's ___.", "tough", ["tough", "though", "thought"]],
  ["You ___ ever see your family.", "hardly", ["hardly", "hard", "hardy"]],
  ["I wish I ___ spend more time with my kids.", "could", ["could", "can", "will"]],
  ["Have you talked to your ___?", "boss", ["boss", "bass", "bossy"]],
  ["If ___ she were more flexible!", "only", ["only", "just", "ever"]],
  ["You never ___.", "know", ["know", "knew", "known"]],
  ["Lots of companies offer ___ contracts now.", "part-time", ["part-time", "half-day of", "part-timer"]],
  ["I wish I ___ how to ask without sounding lazy.", "knew", ["knew", "know", "known"]],
  ["What would you change if you ___?", "could", ["could", "can", "will"]],
  ["Then write it ___ and take it to your boss.", "down", ["down", "up", "on"]],
 ],
 ex2=[
  ["I wish I ___ a car. I hate waiting for buses.", "had", ["had", "have", "will have"]],
  ["I wish this office ___ so noisy.", "wasn't", ["wasn't", "isn't", "won't be"]],
  ["I ___ you have a great time on holiday!", "hope", ["hope", "wish", "want"]],
  ["She wishes she ___ in the city centre.", "lived", ["lived", "lives", "living"]],
  ["If only I ___ swim! Then I'd go to the beach.", "could", ["could", "can", "will"]],
  ["I wish my brother ___ so noisy.", "weren't", ["weren't", "isn't", "not be"]],
  ["They wish they ___ more money to travel.", "had", ["had", "have", "has"]],
  ["Getting a good work-life ___ isn't easy.", "balance", ["balance", "balanced", "bounce"]],
 ],
 falar=[
  ["You look stressed. Long day?", "Você está com cara de estressado. Dia longo?", "Pareces estresado. ¿Día largo?"],
  ["Long week. I wish I didn't have to work every Saturday.", "Semana longa. Queria não ter que trabalhar todo sábado.", "Semana larga. Ojalá no tuviera que trabajar todos los sábados."],
  ["That's tough. You hardly ever see your family.", "Que difícil. Você quase nunca vê a sua família.", "Qué duro. Casi nunca ves a tu familia."],
  ["I wish I could spend more time with my kids.", "Queria poder passar mais tempo com os meus filhos.", "Ojalá pudiera pasar más tiempo con mis hijos."],
  ["Not yet. If only she were more flexible!", "Ainda não. Se ao menos ela fosse mais flexível!", "Todavía no. ¡Si al menos fuera más flexible!"],
  ["Lots of companies offer part-time contracts now.", "Muitas empresas oferecem contratos de meio período agora.", "Ahora muchas empresas ofrecen contratos a media jornada."],
  ["I wish I knew how to ask without sounding lazy.", "Queria saber como pedir sem parecer preguiçoso.", "Ojalá supiera cómo pedirlo sin parecer vago."],
  ["So, what would you change if you could?", "E aí, o que você mudaria se pudesse?", "Bueno, ¿qué cambiarías si pudieras?"],
  ["I'd work four days a week and have Saturdays free.", "Eu trabalharia quatro dias por semana e teria os sábados livres.", "Trabajaría cuatro días a la semana y tendría los sábados libres."],
  ["You're right. I'll stop wishing and start doing!", "Você tem razão. Vou parar de desejar e começar a fazer!", "Tienes razón. ¡Dejaré de desear y empezaré a hacer!"],
 ],
 trans=[
  ["neg", "I wish I had to work on Saturdays.", ["I wish I didn't have to work on Saturdays."]],
  ["perg", "You'd work four days a week.", ["Would you work four days a week?"]],
  ["sujeito", "I wish I could spend more time with my kids.", ["She wishes she could spend more time with her kids."], "She"],
  ["corrigir", "I wish I have more free time.", ["I wish I had more free time."]],
  ["corrigir", "I wish I can speak Japanese.", ["I wish I could speak Japanese."]],
  ["corrigir", "I wish you have a good trip.", ["I hope you have a good trip."]],
  ["corrigir", "I wish I know the answer.", ["I wish I knew the answer."]],
  ["completar", "(Queria ter mais tempo livre.) I wish I ___ more free time.", ["had"]],
  ["completar", "(Queria poder…) I wish I ___ …", ["could"]],
  ["completar", "(Se ao menos ela fosse mais flexível!) If ___ she were more flexible!", ["only"]],
 ],
))

L.append(dict(
 id=759, tit="Reading and writing: an article with health tips", pt="Leitura e escrita: artigo com dicas de saúde para estudantes", es="Lectura y escritura: artículo con consejos de salud para estudiantes", en="Reading and writing: an article with health tips for students",
 cenas=[dict(pt="A revista da faculdade", es="La revista de la universidad", en="The university magazine"), dict(pt="Revisando o rascunho", es="Revisando el borrador", en="Checking the draft")],
 dlg=[
  ["Editor", "We need an article for the student magazine: \"Staying healthy during exams\".", "Precisamos de um artigo para a revista dos alunos: \"Mantendo a saúde durante as provas\".", "Necesitamos un artículo para la revista de estudiantes: \"Cuidarse durante los exámenes\"."],
  ["Gabi", "I'd love to write it. Who are the readers?", "Eu adoraria escrever. Quem são os leitores?", "Me encantaría escribirlo. ¿Quiénes son los lectores?"],
  ["Editor", "Students, aged eighteen to twenty-five. So keep it friendly and practical.", "Estudantes, de dezoito a vinte e cinco anos. Então deixe simpático e prático.", "Estudiantes de dieciocho a veinticinco años. Así que hazlo cercano y práctico."],
  ["Gabi", "Should it have a catchy title?", "Deve ter um título chamativo?", "¿Debería tener un título llamativo?"],
  ["Editor", "Definitely. And start with a question to get the reader's attention.", "Com certeza. E comece com uma pergunta para chamar a atenção do leitor.", "Sin duda. Y empieza con una pregunta para captar la atención del lector."],
  ["Gabi", "Like \"Do you survive exam season on coffee and crisps?\"", "Tipo \"Você sobrevive à época de provas à base de café e batatinha?\"", "¿Algo como \"¿Sobrevives a los exámenes a base de café y patatas fritas?\"?"],
  ["Editor", "Perfect! Then give three or four tips, each in its own paragraph.", "Perfeito! Depois dê três ou quatro dicas, cada uma no seu parágrafo.", "¡Perfecto! Luego da tres o cuatro consejos, cada uno en su párrafo."],
  ["Gabi", "And finish with a short, encouraging message.", "E termine com uma mensagem curta e motivadora.", "Y termino con un mensaje breve y alentador."],
 ],
 cena2=[
  ["Editor", "I've read your draft. It's great, but you used \"should\" eight times.", "Li o seu rascunho. Está ótimo, mas você usou \"should\" oito vezes.", "He leído tu borrador. Está genial, pero has usado \"should\" ocho veces."],
  ["Gabi", "Oops! What else can I use?", "Ops! O que mais posso usar?", "¡Uy! ¿Qué otra cosa puedo usar?"],
  ["Editor", "Try \"Why not…?\", \"It's a good idea to…\" or just the imperative.", "Experimente \"Why not…?\", \"It's a good idea to…\" ou só o imperativo.", "Prueba \"Why not…?\", \"It's a good idea to…\" o simplemente el imperativo."],
  ["Gabi", "Good tip. I'll change it tonight.", "Boa dica. Vou mudar hoje à noite.", "Buen consejo. Lo cambio esta noche."],
 ],
 voc=[
  ["student magazine", "revista dos alunos", "revista de estudiantes", "a magazine written by students"],
  ["stay healthy", "manter a saúde", "mantenerse sano", "continue to be well"],
  ["exam season", "época de provas", "época de exámenes", "the period when exams happen"],
  ["reader", "leitor", "lector", "a person who reads"],
  ["aged", "com idade de", "de… años", "having the age of"],
  ["friendly", "simpático, informal", "cercano", "warm and informal"],
  ["practical", "prático", "práctico", "useful in real life"],
  ["catchy", "chamativo", "llamativo", "easy to remember and attractive"],
  ["get attention", "chamar a atenção", "captar la atención", "make people notice"],
  ["survive on", "sobreviver à base de", "sobrevivir a base de", "live with only"],
  ["tip", "dica", "consejo", "a useful piece of advice"],
  ["paragraph", "parágrafo", "párrafo", "a section of a text"],
  ["encouraging", "motivador", "alentador", "giving hope and confidence"],
  ["draft", "rascunho", "borrador", "a first version"],
  ["Why not…?", "Por que não…?", "¿Por qué no…?", "a way to suggest"],
  ["imperative", "imperativo", "imperativo", "the verb form for instructions (Do it!)"],
 ],
 gram=dict(
  pt="<b>Estrutura de um artigo</b><br>• <b>Título chamativo</b>: <i>Survive exam season (and stay healthy!)</i><br>• <b>Introdução</b> com pergunta ao leitor: <i>Do you…? Have you ever…?</i><br>• <b>3–4 parágrafos</b>, um por dica, com frase-tópico clara<br>• <b>Conclusão</b> curta e motivadora: <i>Good luck — you've got this!</i>" + HR +
     "<b>Variar os conselhos</b><br>• <i>You should… · Try to… · Try + -ing · Why not…? · It's a good idea to… · Don't forget to… · Make sure you…</i><br>• Imperativo: <i><b>Drink</b> plenty of water. <b>Don't skip</b> breakfast.</i>" + HR +
     "<b>Falar com o leitor</b><br>• Use <i>you</i>, perguntas e um tom informal<br>• <i>We all know that… · Let's be honest:… · Believe it or not,…</i>" + HR +
     "<b>Ligar ideias</b><br>• <i>First of all · Another tip is to… · Last but not least · Finally</i><br>• <i>because · so · as a result · instead of + -ing</i>",
  es="<b>Estructura de un artículo</b><br>• <b>Título llamativo</b>: <i>Survive exam season (and stay healthy!)</i><br>• <b>Introducción</b> con pregunta al lector: <i>Do you…? Have you ever…?</i><br>• <b>3–4 párrafos</b>, uno por consejo, con frase temática clara<br>• <b>Conclusión</b> breve y alentadora: <i>Good luck — you've got this!</i>" + HR +
     "<b>Variar los consejos</b><br>• <i>You should… · Try to… · Try + -ing · Why not…? · It's a good idea to… · Don't forget to… · Make sure you…</i><br>• Imperativo: <i><b>Drink</b> plenty of water. <b>Don't skip</b> breakfast.</i>" + HR +
     "<b>Hablar al lector</b><br>• Usa <i>you</i>, preguntas y un tono informal<br>• <i>We all know that… · Let's be honest:… · Believe it or not,…</i>" + HR +
     "<b>Conectar ideas</b><br>• <i>First of all · Another tip is to… · Last but not least · Finally</i><br>• <i>because · so · as a result · instead of + -ing</i>",
  en="Catchy title → question intro → one tip per paragraph → encouraging ending" + HR +
     "<i>should · Try + -ing · Why not…? · It's a good idea to… · Make sure you… · imperative</i>" + HR +
     "Talk to the reader: <i>you · questions · Let's be honest · Believe it or not</i>" + HR +
     "<i>First of all · Another tip · Last but not least · Finally</i>",
 ),
 leitura=dict(
  tit="Survive exam season (and stay healthy!)",
  texto="Do you survive exam season on coffee, crisps and four hours of sleep? You're not alone. But believe it or not, looking after yourself is one of the best ways to get better marks. Here are four simple tips.\n1 Sleep is not a waste of time\nLet's be honest: we've all stayed up all night before an exam. The problem is that your brain stores new information while you sleep. So if you cut your sleep, you forget more of what you've studied. Try to get at least seven hours, and make sure you stop studying an hour before bed.\n2 Feed your brain\nWhen you're stressed, it's easy to live on biscuits and energy drinks. Instead, why not prepare some healthy snacks in advance? Nuts, fruit and yoghurt give you energy that lasts much longer. And don't skip breakfast — your brain needs fuel in the morning, especially on exam day.\n3 Move!\nSitting at a desk for ten hours isn't good for your body or your concentration. It's a good idea to take a short break every hour: stretch, walk around the block or dance to your favourite song. Even ten minutes of exercise can improve your memory and your mood.\n4 Talk to someone\nExams can make anyone feel anxious. Instead of keeping your worries to yourself, talk to a friend, a family member or the university's support service. You'll probably discover that other people feel exactly the same.\nLast but not least, remember that exams are important, but they aren't everything. Look after yourself, do your best — and good luck!",
  perguntas=[
   ["Why is sleep important before an exam?", "The brain stores new information while you sleep.", ["The brain stores new information while you sleep.", "It makes you hungry.", "It's not important."]],
   ["What snacks does the article suggest?", "nuts, fruit and yoghurt", ["nuts, fruit and yoghurt", "biscuits and energy drinks", "crisps and coffee"]],
   ["How often should you take a short break?", "every hour", ["every hour", "every ten hours", "once a day"]],
   ["What can ten minutes of exercise improve?", "your memory and your mood", ["your memory and your mood", "your handwriting", "your eyesight"]],
   ["What is the message of the conclusion?", "Exams are important, but they aren't everything.", ["Exams are important, but they aren't everything.", "Exams don't matter at all.", "You should study all night."]],
  ],
  glossario=[["marks", "notas", "notas", "scores in an exam (UK)"], ["stay up", "ficar acordado", "quedarse despierto", "not go to bed"], ["in advance", "com antecedência", "con antelación", "before you need it"], ["skip", "pular", "saltarse", "not do or not have"], ["anxious", "ansioso", "ansioso", "worried and nervous"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um artigo (cerca de 170 palavras) para uma revista on-line com o título \"How to stay healthy when you work from home\" (ou outro tema de saúde). Use um título chamativo, uma pergunta na introdução, três dicas em parágrafos separados, formas variadas de conselho e uma conclusão motivadora.",
   es="Escribe un artículo (unas 170 palabras) para una revista online con el título \"How to stay healthy when you work from home\" (u otro tema de salud). Usa un título llamativo, una pregunta en la introducción, tres consejos en párrafos separados, formas variadas de dar consejos y una conclusión alentadora.",
   en="Write an article (about 170 words) for an online magazine called \"How to stay healthy when you work from home\" (or another health topic). Use a catchy title, a question in the introduction, three tips in separate paragraphs, a variety of ways to give advice and an encouraging conclusion."),
  min=160, usar=["Do you", "Try", "Why not", "It's a good idea to", "Make sure", "Finally"],
  modelo="Home, sweet (healthy) home\nDo you work from home and find that you never leave the sofa? Working from home has lots of advantages, but it can be bad for your health if you're not careful. Here are three tips to help you.\nCreate a real workspace\nTry not to work in bed or on the sofa. It's a good idea to have a table and a proper chair, ideally near a window. Your back will thank you, and you'll find it easier to switch off at the end of the day.\nKeep moving\nWhen your office is next to your kitchen, it's easy to sit for hours without moving. Why not go for a walk at lunchtime, or do some stretching between meetings? Make sure you get some daylight every day.\nStay connected\nWorking alone can feel lonely. Call a colleague instead of sending an email, or meet a friend for coffee after work.\nFinally, remember that small changes make a big difference. Start with one tip this week and see how you feel!",
  dicas=dict(pt="Título chamativo · Do you…? · … has lots of advantages, but… · Here are three tips · Subtítulo 1 · Try not to… · It's a good idea to… · Subtítulo 2 · Why not…? · Make sure you… · Subtítulo 3 · … instead of + -ing · Finally, remember that…", es="Título llamativo · Do you…? · … has lots of advantages, but… · Here are three tips · Apartado 1 · Try not to… · It's a good idea to… · Apartado 2 · Why not…? · Make sure you… · Apartado 3 · … instead of + -ing · Finally, remember that…", en="Catchy title · Do you…? · … has lots of advantages, but… · Here are three tips · Heading 1 · Try not to… · It's a good idea to… · Heading 2 · Why not…? · Make sure you… · Heading 3 · … instead of + -ing · Finally, remember that…"),
 ),
 ex=[
  ["We need an article for the student ___.", "magazine", ["magazine", "magazines of", "magnet"]],
  ["\"Staying ___ during exams\"", "healthy", ["healthy", "health", "healthily"]],
  ["Who are the ___?", "readers", ["readers", "reading", "readings"]],
  ["Students, ___ eighteen to twenty-five.", "aged", ["aged", "age", "ages"]],
  ["Keep it friendly and ___.", "practical", ["practical", "practice", "practise"]],
  ["Should it have a ___ title?", "catchy", ["catchy", "catching", "catch"]],
  ["Start with a question to get the reader's ___.", "attention", ["attention", "attend", "attentive"]],
  ["Do you survive exam season ___ coffee and crisps?", "on", ["on", "with of", "by"]],
  ["Give three or four ___, each in its own paragraph.", "tips", ["tips", "tops", "trips"]],
  ["Finish with a short, ___ message.", "encouraging", ["encouraging", "encouraged", "courage"]],
  ["I've read your ___.", "draft", ["draft", "drift", "graft"]],
  ["Try \"Why not…?\" or just the ___.", "imperative", ["imperative", "impressive", "imperfect"]],
 ],
 ex2=[
  ["Make ___ you drink enough water.", "sure", ["sure", "certain of", "safe"]],
  ["Why not ___ a walk at lunchtime?", "take", ["take", "taking", "to take"]],
  ["Don't ___ breakfast on exam day.", "skip", ["skip", "skipping", "skipped"]],
  ["___ or not, sleep helps you remember.", "Believe it", ["Believe it", "Belief", "Believing"]],
  ["Last but not ___, look after yourself.", "least", ["least", "less", "last"]],
  ["Prepare healthy snacks ___ advance.", "in", ["in", "on", "at"]],
  ["I stayed ___ all night studying.", "up", ["up", "on", "out"]],
  ["She got excellent ___ in her exams.", "marks", ["marks", "notes", "points of"]],
 ],
 falar=[
  ["We need an article for the student magazine: \"Staying healthy during exams\".", "Precisamos de um artigo para a revista dos alunos: \"Mantendo a saúde durante as provas\".", "Necesitamos un artículo para la revista de estudiantes: \"Cuidarse durante los exámenes\"."],
  ["I'd love to write it. Who are the readers?", "Eu adoraria escrever. Quem são os leitores?", "Me encantaría escribirlo. ¿Quiénes son los lectores?"],
  ["Students, aged eighteen to twenty-five. So keep it friendly and practical.", "Estudantes, de dezoito a vinte e cinco anos. Então deixe simpático e prático.", "Estudiantes de dieciocho a veinticinco años. Así que hazlo cercano y práctico."],
  ["Should it have a catchy title?", "Deve ter um título chamativo?", "¿Debería tener un título llamativo?"],
  ["Start with a question to get the reader's attention.", "Comece com uma pergunta para chamar a atenção do leitor.", "Empieza con una pregunta para captar la atención del lector."],
  ["Then give three or four tips, each in its own paragraph.", "Depois dê três ou quatro dicas, cada uma no seu parágrafo.", "Luego da tres o cuatro consejos, cada uno en su párrafo."],
  ["And finish with a short, encouraging message.", "E termine com uma mensagem curta e motivadora.", "Y termino con un mensaje breve y alentador."],
  ["It's great, but you used \"should\" eight times.", "Está ótimo, mas você usou \"should\" oito vezes.", "Está genial, pero has usado \"should\" ocho veces."],
  ["Oops! What else can I use?", "Ops! O que mais posso usar?", "¡Uy! ¿Qué otra cosa puedo usar?"],
  ["Good tip. I'll change it tonight.", "Boa dica. Vou mudar hoje à noite.", "Buen consejo. Lo cambio esta noche."],
 ],
 trans=[
  ["neg", "The article has a catchy title.", ["The article doesn't have a catchy title.", "The article does not have a catchy title."]],
  ["perg", "You used \"should\" eight times.", ["Did you use \"should\" eight times?"]],
  ["sujeito", "I'd love to write the article.", ["She'd love to write the article.", "She would love to write the article."], "She"],
  ["corrigir", "Why not to prepare some healthy snacks?", ["Why not prepare some healthy snacks?"]],
  ["corrigir", "Make sure you don't skipping breakfast.", ["Make sure you don't skip breakfast."]],
  ["corrigir", "It's a good idea take a break every hour.", ["It's a good idea to take a break every hour."]],
  ["corrigir", "Last but not less, good luck!", ["Last but not least, good luck!"]],
  ["completar", "(Por que não fazer uma caminhada?) Why not ___ a walk?", ["take", "go for"]],
  ["completar", "(Certifique-se de beber água.) Make ___ you drink water.", ["sure"]],
  ["completar", "(…para chamar a atenção do leitor) …to get the reader's ___", ["attention"]],
 ],
))

L.append(dict(
 id=760, tit="Review: health and lifestyle", pt="Revisão da unidade 76", es="Repaso de la unidad 76", en="Unit 76 review",
 cenas=[dict(pt="Um ano depois", es="Un año después", en="One year later"), dict(pt="O conselho final", es="El consejo final", en="The final advice")],
 dlg=[
  ["Doctor", "Hello again, Marco. It's been a year! How have you been feeling?", "Olá de novo, Marco. Já faz um ano! Como você tem se sentido?", "Hola de nuevo, Marco. ¡Ha pasado un año! ¿Cómo se ha sentido?"],
  ["Marco", "Much better, thanks. I've been sleeping well for months now.", "Muito melhor, obrigado. Tenho dormido bem há meses.", "Mucho mejor, gracias. Llevo meses durmiendo bien."],
  ["Doctor", "That's great. What changed?", "Que ótimo. O que mudou?", "Estupendo. ¿Qué ha cambiado?"],
  ["Marco", "I took your advice. I cut down on my hours and stopped checking emails at night.", "Segui o seu conselho. Reduzi as minhas horas e parei de checar e-mails à noite.", "Seguí su consejo. Reduje mis horas y dejé de mirar el correo por la noche."],
  ["Doctor", "And exercise?", "E exercício?", "¿Y el ejercicio?"],
  ["Marco", "I took up cycling. The more I cycle, the better I feel.", "Comecei a pedalar. Quanto mais eu pedalo, melhor me sinto.", "Empecé a montar en bici. Cuanto más pedaleo, mejor me siento."],
  ["Doctor", "Excellent. Just make sure you don't overdo it, and drink plenty of water.", "Excelente. Só tome cuidado para não exagerar e beba bastante água.", "Excelente. Solo asegúrese de no pasarse y beba mucha agua."],
  ["Marco", "I will. Thanks for all your help, Doctor!", "Pode deixar. Obrigado por toda a ajuda, doutor!", "Lo haré. ¡Gracias por toda su ayuda, doctor!"],
 ],
 cena2=[
  ["Julia", "So you're a new man! Any advice for me? I'm always tired.", "Então você é um novo homem! Algum conselho para mim? Estou sempre cansada.", "¡Así que eres un hombre nuevo! ¿Algún consejo para mí? Siempre estoy cansada."],
  ["Marco", "If I were you, I'd start with sleep. Stop using your phone in bed.", "Se eu fosse você, começaria pelo sono. Pare de usar o celular na cama.", "Yo que tú empezaría por el sueño. Deja de usar el móvil en la cama."],
  ["Julia", "That's hard. I wish I didn't love my phone so much!", "Isso é difícil. Queria não gostar tanto do meu celular!", "Eso es difícil. ¡Ojalá no me gustara tanto el móvil!"],
  ["Marco", "Try leaving it in the kitchen. It works, trust me!", "Tente deixá-lo na cozinha. Funciona, confie em mim!", "Prueba a dejarlo en la cocina. ¡Funciona, créeme!"],
 ],
 voc=[
  ["It's been a year.", "Já faz um ano.", "Ha pasado un año.", "one year has passed"],
  ["How have you been feeling?", "Como tem se sentido?", "¿Cómo se ha sentido?", "how is your health recently?"],
  ["take someone's advice", "seguir o conselho de alguém", "seguir el consejo de alguien", "do what someone recommends"],
  ["cut down on", "reduzir", "reducir", "have or do less of"],
  ["stop + -ing", "parar de", "dejar de", "not do any more"],
  ["take up", "começar (atividade)", "empezar (actividad)", "start a new hobby"],
  ["cycling", "ciclismo, pedalar", "ciclismo, montar en bici", "riding a bike"],
  ["the more…, the better…", "quanto mais…, melhor…", "cuanto más…, mejor…", "one thing increases with another"],
  ["make sure", "garantir, tomar cuidado para", "asegurarse de", "check that something happens"],
  ["overdo it", "exagerar", "pasarse", "do too much"],
  ["plenty of", "bastante", "mucho", "a lot of"],
  ["sooner", "antes, mais cedo", "antes", "earlier"],
  ["a new man", "um novo homem", "un hombre nuevo", "completely changed (in a good way)"],
  ["If I were you,…", "Se eu fosse você,…", "Yo que tú,…", "a way to give advice"],
  ["I wish I didn't…", "Queria não…", "Ojalá no…", "I'm sorry that I…"],
  ["trust me", "confie em mim", "créeme", "believe me"],
 ],
 gram=dict(
  pt="<b>Sintomas e tempo</b><br>• <i>I've been feeling tired <b>for</b> two weeks / <b>since</b> Monday.</i> · <i>I keep getting headaches.</i>" + HR +
     "<b>Conselhos</b><br>• <i>should · ought to · 'd better (not) · If I were you, I'd… · Why don't you…? · Try + -ing</i>" + HR +
     "<b>Hábitos</b><br>• <i>give up · cut down on · cut out · take up · work out · get into · keep up</i> · <i>gave it up</i><br>• <i>stop drinking × stop to drink · try reading × try to sleep · remember feeling × remember to switch off</i>" + HR +
     "<b>Comparar e quantificar</b><br>• <i>The more…, the better… · much / far fitter · slightly harder · getting fitter</i><br>• <i>too much sugar · too many drinks · not enough fibre · a few × a little</i>" + HR +
     "<b>Instruções e desejos</b><br>• <i>Take twice a day · unless · as long as · in case · avoid + -ing</i><br>• <i>I wish I had / could / didn't have to · If only… · hope</i> (futuro real)",
  es="<b>Síntomas y tiempo</b><br>• <i>I've been feeling tired <b>for</b> two weeks / <b>since</b> Monday.</i> · <i>I keep getting headaches.</i>" + HR +
     "<b>Consejos</b><br>• <i>should · ought to · 'd better (not) · If I were you, I'd… · Why don't you…? · Try + -ing</i>" + HR +
     "<b>Hábitos</b><br>• <i>give up · cut down on · cut out · take up · work out · get into · keep up</i> · <i>gave it up</i><br>• <i>stop drinking × stop to drink · try reading × try to sleep · remember feeling × remember to switch off</i>" + HR +
     "<b>Comparar y cuantificar</b><br>• <i>The more…, the better… · much / far fitter · slightly harder · getting fitter</i><br>• <i>too much sugar · too many drinks · not enough fibre · a few × a little</i>" + HR +
     "<b>Instrucciones y deseos</b><br>• <i>Take twice a day · unless · as long as · in case · avoid + -ing</i><br>• <i>I wish I had / could / didn't have to · If only… · hope</i> (futuro real)",
  en="<i>I've been feeling… for / since · I keep + -ing</i>" + HR +
     "<i>should · ought to · 'd better · If I were you · Why don't you…?</i>" + HR +
     "Phrasal verbs · <i>stop / try / remember + -ing / to</i>" + HR +
     "<i>The more…, the better · much / slightly + comparative · too much / many · enough</i>" + HR +
     "<i>unless · as long as · in case · avoid + -ing · I wish I had / could</i>",
 ),
 leitura=dict(
  tit="Blue Zones: the secrets of a long life",
  texto="In a few places around the world, people live much longer than average. Many of them reach 90 or even 100, and they stay active and healthy into old age. Researchers call these places \"Blue Zones\". They include Okinawa in Japan, Sardinia in Italy, Ikaria in Greece, Nicoya in Costa Rica and Loma Linda in California.\nWhat do these communities have in common? Surprisingly, very few people in Blue Zones go to the gym. Instead, they move naturally all day: they walk to the shops, work in their gardens and climb hills to visit their neighbours. The more they move, the stronger their bodies stay.\nTheir diet is also similar. They eat plenty of vegetables, beans and whole grains, and only a little meat — often just a few times a month. In Okinawa, people traditionally stop eating when they feel about 80 per cent full, an old rule they call \"hara hachi bu\".\nBut lifestyle isn't only about food and exercise. People in Blue Zones have strong family and community connections. Older people usually live with or near their children, and friends meet regularly to talk, eat and laugh. Many also have a clear sense of purpose — a reason to get up in the morning.\nFinally, they know how to slow down. Whether it's an afternoon nap in Ikaria or a daily moment of prayer or reflection, they take time to rest and reduce stress.\nOf course, we can't all move to a Greek island. But as one researcher says: \"If I were you, I'd start with one small change. Walk more, cook more, and call a friend.\"",
  perguntas=[
   ["What are \"Blue Zones\"?", "places where people live much longer than average", ["places where people live much longer than average", "very cold countries", "areas near the sea with lots of tourists"]],
   ["How do people in Blue Zones usually get exercise?", "by moving naturally during the day", ["by moving naturally during the day", "by going to the gym", "by running marathons"]],
   ["What is \"hara hachi bu\"?", "stopping eating when you are about 80 per cent full", ["stopping eating when you are about 80 per cent full", "a type of exercise", "a traditional dish"]],
   ["What is true about families in Blue Zones?", "Older people usually live with or near their children.", ["Older people usually live with or near their children.", "Families rarely meet.", "Children move far away."]],
   ["What does the researcher suggest?", "starting with one small change", ["starting with one small change", "moving to a Greek island", "changing everything at once"]],
  ],
  glossario=[["average", "média", "media", "the usual amount"], ["beans", "feijões", "legumbres, alubias", "seeds you cook and eat"], ["whole grains", "grãos integrais", "cereales integrales", "unrefined cereals like brown rice"], ["sense of purpose", "senso de propósito", "sentido de propósito", "a feeling that your life has a reason"], ["nap", "cochilo", "siesta", "a short sleep during the day"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um texto (cerca de 140 palavras) com o título \"My healthy year\": como estava a sua saúde há um ano, o que você mudou e o que ainda quer mudar. Use o present perfect continuous, dois phrasal verbs, stop / try + -ing, the more…, the better…, too much / not enough e I wish…",
   es="Escribe un texto (unas 140 palabras) con el título \"My healthy year\": cómo estaba tu salud hace un año, qué cambiaste y qué quieres cambiar todavía. Usa el present perfect continuous, dos phrasal verbs, stop / try + -ing, the more…, the better…, too much / not enough y I wish…",
   en="Write a text (about 140 words) called \"My healthy year\": how your health was a year ago, what you changed and what you still want to change. Use the present perfect continuous, two phrasal verbs, stop / try + -ing, the more…, the better…, too much / not enough and I wish…"),
  min=130, usar=["I've been", "gave up", "took up", "stopped", "The more", "too much", "enough", "I wish"],
  modelo="My healthy year\nA year ago, I was always tired. I ate too much fast food, I didn't get enough sleep and I never did any exercise. I knew something had to change.\nFirst, I gave up fizzy drinks and started drinking water instead. Then I stopped eating in front of the TV, which really helped me eat less. In March, I took up yoga with a friend from work. At first I couldn't touch my toes, but the more I practised, the better I felt. I've been going to classes twice a week for nine months now, and my back pain has almost disappeared.\nThere are still some things I want to change. I wish I didn't spend so much time on my phone at night, and I wish I could cook more at home. Next, I'm going to try going to bed half an hour earlier. Small steps, but they work!",
  dicas=dict(pt="A year ago, I was… · I ate too much… and I didn't get enough… · First, I gave up… · Then I stopped + -ing… · In…, I took up… · the more I…, the better I felt · I've been… for… now · I wish I didn't… · I wish I could… · Next, I'm going to try + -ing…", es="A year ago, I was… · I ate too much… and I didn't get enough… · First, I gave up… · Then I stopped + -ing… · In…, I took up… · the more I…, the better I felt · I've been… for… now · I wish I didn't… · I wish I could… · Next, I'm going to try + -ing…", en="A year ago, I was… · I ate too much… and I didn't get enough… · First, I gave up… · Then I stopped + -ing… · In…, I took up… · the more I…, the better I felt · I've been… for… now · I wish I didn't… · I wish I could… · Next, I'm going to try + -ing…"),
 ),
 ex=[
  ["It's ___ a year!", "been", ["been", "be", "being"]],
  ["How have you been ___ since we last met?", "feeling", ["feeling", "felt", "feel"]],
  ["I've been sleeping well ___ months now.", "for", ["for", "since", "during"]],
  ["I took your ___.", "advice", ["advice", "advise", "advices"]],
  ["I cut ___ on my hours.", "down", ["down", "up", "off"]],
  ["… and stopped ___ emails at night.", "checking", ["checking", "to check", "check"]],
  ["I took ___ cycling.", "up", ["up", "on", "off"]],
  ["The more I cycle, the ___ I feel.", "better", ["better", "good", "best"]],
  ["Make sure you don't ___ it.", "overdo", ["overdo", "overdone", "overdoing"]],
  ["If I ___ you, I'd start with sleep.", "were", ["were", "am", "be"]],
  ["I wish I ___ love my phone so much!", "didn't", ["didn't", "don't", "won't"]],
  ["Try ___ it in the kitchen.", "leaving", ["leaving", "to leaving", "leave of"]],
 ],
 ex2=[
  ["I keep ___ my glasses everywhere.", "forgetting", ["forgetting", "to forget", "forget"]],
  ["You'd better ___ that cough checked.", "get", ["get", "to get", "getting"]],
  ["There's too ___ salt in these crisps.", "much", ["much", "many", "few"]],
  ["Take the tablets ___ you feel better — then stop.", "until", ["until", "unless", "in case"]],
  ["Bring a jacket ___ it gets cold later.", "in case", ["in case", "unless", "as long as"]],
  ["I wish I ___ ski. It looks so much fun!", "could", ["could", "can", "will"]],
  ["She's ___ fitter than she was last year.", "much", ["much", "very", "more"]],
  ["Remember ___ your vitamins every morning.", "to take", ["to take", "taking", "take"]],
 ],
 falar=[
  ["Hello again, Marco. It's been a year! How have you been feeling?", "Olá de novo, Marco. Já faz um ano! Como você tem se sentido?", "Hola de nuevo, Marco. ¡Ha pasado un año! ¿Cómo se ha sentido?"],
  ["Much better, thanks. I've been sleeping well for months now.", "Muito melhor, obrigado. Tenho dormido bem há meses.", "Mucho mejor, gracias. Llevo meses durmiendo bien."],
  ["I cut down on my hours and stopped checking emails at night.", "Reduzi as minhas horas e parei de checar e-mails à noite.", "Reduje mis horas y dejé de mirar el correo por la noche."],
  ["I took up cycling. The more I cycle, the better I feel.", "Comecei a pedalar. Quanto mais eu pedalo, melhor me sinto.", "Empecé a montar en bici. Cuanto más pedaleo, mejor me siento."],
  ["Just make sure you don't overdo it, and drink plenty of water.", "Só tome cuidado para não exagerar e beba bastante água.", "Solo asegúrese de no pasarse y beba mucha agua."],
  ["So you're a new man! Any advice for me?", "Então você é um novo homem! Algum conselho para mim?", "¡Así que eres un hombre nuevo! ¿Algún consejo para mí?"],
  ["If I were you, I'd start with sleep.", "Se eu fosse você, começaria pelo sono.", "Yo que tú empezaría por el sueño."],
  ["Stop using your phone in bed.", "Pare de usar o celular na cama.", "Deja de usar el móvil en la cama."],
  ["That's hard. I wish I didn't love my phone so much!", "Isso é difícil. Queria não gostar tanto do meu celular!", "Eso es difícil. ¡Ojalá no me gustara tanto el móvil!"],
  ["Try leaving it in the kitchen. It works, trust me!", "Tente deixá-lo na cozinha. Funciona, confie em mim!", "Prueba a dejarlo en la cocina. ¡Funciona, créeme!"],
 ],
 trans=[
  ["neg", "I've been sleeping well for months.", ["I haven't been sleeping well for months.", "I have not been sleeping well for months."]],
  ["perg", "You took up cycling.", ["Did you take up cycling?"]],
  ["sujeito", "I wish I didn't love my phone so much.", ["She wishes she didn't love her phone so much."], "She"],
  ["corrigir", "I'm sleeping well since January.", ["I've been sleeping well since January."]],
  ["corrigir", "I stopped to check emails at night, so I sleep better.", ["I stopped checking emails at night, so I sleep better."]],
  ["corrigir", "More I cycle, better I feel.", ["The more I cycle, the better I feel."]],
  ["corrigir", "I wish I don't love my phone so much.", ["I wish I didn't love my phone so much."]],
  ["completar", "(Segui o seu conselho.) I took your ___.", ["advice"]],
  ["completar", "(…não exagerar) …don't ___ it", ["overdo"]],
  ["completar", "(Tente deixá-lo na cozinha.) Try ___ it in the kitchen.", ["leaving"]],
 ],
))

ES = {
 "…açúcar demais": "…demasiado azúcar",
 "…fibras suficientes": "…suficiente fibra",
 "…bastante verdura": "…mucha verdura",
 "…a não ser que vá ficar em casa": "…a menos que te quedes en casa",
 "…desde que não use…": "…siempre que no lo uses…",
 "…caso eu precise": "…por si lo necesito",
 "Queria ter mais tempo livre.": "Ojalá tuviera más tiempo libre.",
 "Queria poder…": "Ojalá pudiera…",
 "Se ao menos ela fosse mais flexível!": "¡Si al menos fuera más flexible!",
 "Por que não fazer uma caminhada?": "¿Por qué no dar un paseo?",
 "Certifique-se de beber água.": "Asegúrate de beber agua.",
 "…para chamar a atenção do leitor": "…para captar la atención del lector",
 "Segui o seu conselho.": "Seguí su consejo.",
 "…não exagerar": "…no pasarse",
 "Tente deixá-lo na cozinha.": "Prueba a dejarlo en la cocina.",
}

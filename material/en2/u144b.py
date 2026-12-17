# Evans Languages — inglês v2 · C1 · Unidade 144 "Risco e decisão" · lições 1436–1440
L = []
HR = '<hr class="gram-sep">'

L.append(dict(
 id=1436, tit="It doubles the risk — from one in a million to two: talking about statistics", pt="Linguagem de estatística e risco: one in a million / one in five, a 20% chance, the odds of… are…, likelihood, probability, risk factor, margin of error, on average, risco relativo × absoluto (It doubles the risk, but the absolute risk remains tiny), increase / reduce the risk of, be at (high) risk of, e verbos de tendência (rise, fall, double, halve)", es="Lenguaje de estadística y riesgo: one in a million / one in five, a 20% chance, the odds of… are…, likelihood, probability, risk factor, margin of error, on average, riesgo relativo × absoluto (It doubles the risk, but the absolute risk remains tiny), increase / reduce the risk of, be at (high) risk of, y verbos de tendencia (rise, fall, double, halve)", en="The language of statistics and risk: one in a million / one in five, a 20% chance, the odds of… are…, likelihood, probability, risk factor, margin of error, on average, relative vs absolute risk (It doubles the risk, but the absolute risk remains tiny), increase / reduce the risk of, be at (high) risk of, and trend verbs (rise, fall, double, halve)",
 cenas=[dict(pt="A manchete assustadora", es="El titular alarmante", en="The scary headline"), dict(pt="A pesquisa eleitoral", es="La encuesta electoral", en="The opinion poll")],
 dlg=[
  ["Nekane", "Look at this headline: \"Eating bacon every day increases cancer risk by eighteen per cent.\" I'm never eating bacon again!", "Olha esta manchete: \"Comer bacon todo dia aumenta o risco de câncer em dezoito por cento.\" Nunca mais como bacon!", "Mira este titular: \"Comer beicon a diario aumenta el riesgo de cáncer un dieciocho por ciento.\" ¡No vuelvo a comer beicon!"],
  ["Tomás", "Wait — eighteen per cent of what? That's the relative risk. What's the absolute risk?", "Espera — dezoito por cento de quê? Esse é o risco relativo. Qual é o risco absoluto?", "Espera: ¿un dieciocho por ciento de qué? Ese es el riesgo relativo. ¿Cuál es el riesgo absoluto?"],
  ["Nekane", "It says that, on average, about six in a hundred people get that type of cancer.", "Diz que, em média, cerca de seis em cada cem pessoas têm esse tipo de câncer.", "Dice que, de media, unas seis de cada cien personas tienen ese tipo de cáncer."],
  ["Tomás", "So eating bacon every day raises the risk from six in a hundred to about seven. It's a risk factor, but not exactly a death sentence.", "Então comer bacon todo dia aumenta o risco de seis em cem para mais ou menos sete. É um fator de risco, mas não exatamente uma sentença de morte.", "O sea, que comer beicon a diario sube el riesgo de seis de cada cien a unas siete. Es un factor de riesgo, pero no precisamente una condena a muerte."],
  ["Nekane", "Put like that, it sounds much less scary.", "Colocado assim, parece bem menos assustador.", "Dicho así, suena mucho menos alarmante."],
  ["Tomás", "Headlines love relative risk. \"It doubles the risk!\" sounds terrible, even if the risk goes from one in a million to two in a million.", "As manchetes adoram o risco relativo. \"Dobra o risco!\" parece terrível, mesmo que o risco vá de um em um milhão para dois em um milhão.", "A los titulares les encanta el riesgo relativo. \"¡Duplica el riesgo!\" suena fatal, aunque el riesgo pase de uno entre un millón a dos entre un millón."],
  ["Nekane", "So who is really at high risk?", "Então quem está realmente em alto risco?", "Entonces, ¿quién está realmente en alto riesgo?"],
  ["Tomás", "People with several risk factors — smoking, no exercise, family history. Reducing those makes a much bigger difference.", "Pessoas com vários fatores de risco — fumar, não fazer exercício, histórico familiar. Reduzir esses faz uma diferença muito maior.", "Personas con varios factores de riesgo: fumar, no hacer ejercicio, antecedentes familiares. Reducirlos marca mucha más diferencia."],
 ],
 cena2=[
  ["Iratxe", "The new poll says forty-eight per cent support the new bypass and forty-five per cent oppose it.", "A nova pesquisa diz que quarenta e oito por cento apoiam o novo anel viário e quarenta e cinco por cento são contra.", "La nueva encuesta dice que el cuarenta y ocho por ciento apoya la nueva variante y el cuarenta y cinco se opone."],
  ["Tomás", "What's the margin of error?", "Qual é a margem de erro?", "¿Cuál es el margen de error?"],
  ["Iratxe", "Plus or minus four per cent.", "Mais ou menos quatro por cento.", "Más o menos un cuatro por ciento."],
  ["Tomás", "Then it's too close to call. The odds of either side winning are roughly the same.", "Então está indefinido demais para prever. As chances de qualquer um dos lados vencer são mais ou menos iguais.", "Entonces está demasiado reñido. Las probabilidades de que gane cualquiera de los dos son más o menos las mismas."],
 ],
 voc=[
  ["headline", "manchete", "titular", "the title of a news article"],
  ["increase the risk of", "aumentar o risco de", "aumentar el riesgo de", "make something more likely"],
  ["relative risk", "risco relativo", "riesgo relativo", "the change in risk compared with another group"],
  ["absolute risk", "risco absoluto", "riesgo absoluto", "the actual chance of something happening"],
  ["on average", "em média", "de media", "typically"],
  ["six in a hundred", "seis em cada cem", "seis de cada cien", "six per cent"],
  ["risk factor", "fator de risco", "factor de riesgo", "something that increases risk"],
  ["death sentence", "sentença de morte", "condena a muerte", "certain death"],
  ["put like that", "colocado assim", "dicho así", "explained in that way"],
  ["double", "dobrar", "duplicar", "become twice as much"],
  ["be at high risk", "estar em alto risco", "estar en alto riesgo", "be very likely to be affected"],
  ["family history", "histórico familiar", "antecedentes familiares", "illnesses in your family"],
  ["poll", "pesquisa de opinião", "encuesta", "a survey of opinions"],
  ["margin of error", "margem de erro", "margen de error", "the possible inaccuracy of a result"],
  ["too close to call", "indefinido demais para prever", "demasiado reñido", "impossible to predict"],
  ["the odds of", "as chances de", "las probabilidades de", "the probability of"],
 ],
 gram=dict(
  pt="<b>Expressar probabilidade com números</b><br>• <i>one in a million · six in a hundred · a 20% chance · the odds of winning are 1 in 50 · a likelihood of…</i>" + HR +
     "<b>Risco</b><br>• <i>increase / raise / reduce / lower the risk of + substantivo / -ing · be at (high / low) risk of · a risk factor</i>" + HR +
     "<b>Relativo × absoluto</b><br>• <i>It increases the risk by 18%</i> (relativo) · <i>from 6 in 100 to 7 in 100</i> (absoluto)<br>• <i>It doubles the risk, but the absolute risk remains tiny.</i>" + HR +
     "<b>Tendências</b><br>• <i>rise / increase · fall / decrease · double · halve · triple</i> · <i>by</i> (diferença) × <i>to</i> (valor final): <i>rose by 5% to 48%</i>",
  es="<b>Expresar probabilidad con números</b><br>• <i>one in a million · six in a hundred · a 20% chance · the odds of winning are 1 in 50 · a likelihood of…</i>" + HR +
     "<b>Riesgo</b><br>• <i>increase / raise / reduce / lower the risk of + sustantivo / -ing · be at (high / low) risk of · a risk factor</i>" + HR +
     "<b>Relativo × absoluto</b><br>• <i>It increases the risk by 18%</i> (relativo) · <i>from 6 in 100 to 7 in 100</i> (absoluto)<br>• <i>It doubles the risk, but the absolute risk remains tiny.</i>" + HR +
     "<b>Tendencias</b><br>• <i>rise / increase · fall / decrease · double · halve · triple</i> · <i>by</i> (diferencia) × <i>to</i> (valor final): <i>rose by 5% to 48%</i>",
  en="<i>one in a million · six in a hundred · a 20% chance · the odds of… are…</i>" + HR +
     "<i>increase / reduce the risk of · be at high risk of · a risk factor</i>" + HR +
     "Relative <i>(by 18%)</i> × absolute <i>(from 6 in 100 to 7)</i>" + HR +
     "<i>rise · fall · double · halve · by</i> × <i>to</i>",
 ),
 leitura=dict(
  tit="How to read a scary headline",
  texto="\"New study: coffee linked to 50% higher risk of heart problems.\" \"Mobile phones double the risk of rare brain tumour.\" Headlines like these appear almost every week, and they are designed to grab attention. Yet many of them, while technically accurate, give readers a misleading impression of how worried they should be.\nThe key problem is the difference between relative and absolute risk. Relative risk compares one group with another: people who drink a lot of coffee, for example, with people who drink none. Absolute risk tells us the actual chance of something happening to an individual. If a disease affects two people in ten thousand, and a habit increases this to three in ten thousand, the relative risk has risen by fifty per cent — but the absolute risk has increased by just one in ten thousand. Both numbers are true; only one of them sounds alarming.\nA second issue is the confusion between correlation and causation. Many studies are observational: they find that two things tend to occur together, but cannot prove that one causes the other. People who drink a lot of coffee may also sleep less, smoke more or work longer hours, and any of these factors could explain the result.\nThird, readers should consider the size and quality of the study. A survey of two hundred people carries a much larger margin of error than one involving two hundred thousand. Findings from a single study, particularly a small one, may not be confirmed when other researchers repeat the work.\nNone of this means that health research should be ignored. Some risks are real and important, and responsible journalists increasingly provide absolute figures alongside relative ones. But the next time a headline claims that something \"doubles the risk\", it is worth asking a simple question: doubles it from what, to what?",
  perguntas=[
   ["Why are many health headlines misleading?", "They give a misleading impression of how worried to be.", ["They give a misleading impression of how worried to be.", "They are always false.", "They use too many numbers."]],
   ["What does absolute risk tell us?", "the actual chance of something happening to an individual", ["the actual chance of something happening to an individual", "a comparison between two groups", "the margin of error"]],
   ["If risk rises from two to three in ten thousand, what is the relative increase?", "fifty per cent", ["fifty per cent", "one per cent", "three per cent"]],
   ["What is the problem with observational studies?", "They cannot prove causation.", ["They cannot prove causation.", "They are too large.", "They are always wrong."]],
   ["What question does the writer suggest asking?", "\"Doubles it from what, to what?\"", ["\"Doubles it from what, to what?\"", "\"Who wrote the headline?\"", "\"How much did the study cost?\""]],
  ],
  glossario=[["grab attention", "chamar a atenção", "captar la atención", "attract interest quickly"], ["tumour", "tumor", "tumor", "an abnormal growth in the body"], ["alarming", "alarmante", "alarmante", "causing worry"], ["observational study", "estudo observacional", "estudio observacional", "research that observes without intervening"], ["alongside", "junto com", "junto a", "together with"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva uma mensagem (cerca de 130 palavras) para um amigo que ficou assustado com uma manchete sobre um risco (saúde, viagem, tecnologia). Explique a diferença entre risco relativo e absoluto e use pelo menos oito expressões de estatística e risco da lição.",
   es="Escribe un mensaje (unas 130 palabras) a un amigo que se ha asustado con un titular sobre un riesgo (salud, viajes, tecnología). Explica la diferencia entre riesgo relativo y absoluto y usa al menos ocho expresiones de estadística y riesgo de la lección.",
   en="Write a message (about 130 words) to a friend who was frightened by a headline about a risk (health, travel, technology). Explain the difference between relative and absolute risk and use at least eight statistics and risk expressions from the lesson."),
  min=120, usar=["relative risk", "absolute risk", "doubles the risk", "in a million", "on average", "risk factor", "at high risk", "reduce the risk", "margin of error"],
  modelo="Hi Nekane,\nDon't panic about that article! The headline says that sleeping with your phone next to the bed doubles the risk of a rare type of headache. That sounds frightening, but it's the relative risk.\nThe absolute risk is tiny. On average, this headache affects about one in a million people, so even if the risk doubles, it's still only two in a million. You're far more likely to be hit by lightning!\nAlso, the study only included three hundred people, so the margin of error must be huge.\nIf you're worried about your health, focus on the real risk factors: stress, lack of sleep and too much screen time. People who sleep less than six hours a night are at high risk of all sorts of problems.\nSo keep the phone in another room if you like — it might reduce the risk of insomnia!\nTomás",
  dicas=dict(pt="Hi…, Don't panic about that article! The headline says that… doubles the risk of… That sounds…, but it's the relative risk · The absolute risk is tiny. On average, … affects about one in a million…, so even if the risk doubles, … · Also, the study only included…, so the margin of error… · If you're worried…, focus on the real risk factors: … People who… are at high risk of… · …it might reduce the risk of…", es="Hi…, Don't panic about that article! The headline says that… doubles the risk of… That sounds…, but it's the relative risk · The absolute risk is tiny. On average, … affects about one in a million…, so even if the risk doubles, … · Also, the study only included…, so the margin of error… · If you're worried…, focus on the real risk factors: … People who… are at high risk of… · …it might reduce the risk of…", en="Hi…, Don't panic about that article! The headline says that… doubles the risk of… That sounds…, but it's the relative risk · The absolute risk is tiny. On average, … affects about one in a million…, so even if the risk doubles, … · Also, the study only included…, so the margin of error… · If you're worried…, focus on the real risk factors: … People who… are at high risk of… · …it might reduce the risk of…"),
 ),
 ex=[
  ["Eating bacon every day increases cancer risk ___ eighteen per cent.", "by", ["by", "to", "of"]],
  ["That's the ___ risk.", "relative", ["relative", "relation", "relatively"]],
  ["What's the ___ risk?", "absolute", ["absolute", "absolutely", "obsolete"]],
  ["On ___, about six in a hundred people get that cancer.", "average", ["average", "avenue", "advantage"]],
  ["About six ___ a hundred people get it.", "in", ["in", "of", "on"]],
  ["It's a risk ___, but not a death sentence.", "factor", ["factor", "fact", "feature"]],
  ["Put like ___, it sounds much less scary.", "that", ["that", "this of", "so"]],
  ["\"It ___ the risk!\" sounds terrible.", "doubles", ["doubles", "doubts", "double of"]],
  ["…from one in a ___ to two in a million.", "million", ["million", "millions", "milion"]],
  ["Who is really at high ___?", "risk", ["risk", "risky", "risks of"]],
  ["Reducing those makes a much bigger ___.", "difference", ["difference", "different", "deference"]],
  ["The new ___ says forty-eight per cent support the bypass.", "poll", ["poll", "pole", "pool"]],
 ],
 ex2=[
  ["What's the margin of ___?", "error", ["error", "errors of", "terror"]],
  ["It's too close to ___.", "call", ["call", "tell of", "say"]],
  ["The ___ of either side winning are roughly the same.", "odds", ["odds", "ends", "orders"]],
  ["Exercise can ___ the risk of heart disease.", "reduce", ["reduce", "produce", "induce"]],
  ["Unemployment fell ___ 8% last year.", "to", ["to", "of", "at"]],
  ["The price of flats has ___ in ten years — from 100,000 to 200,000.", "doubled", ["doubled", "halved", "tripled"]],
  ["The number of accidents has ___ — from 40 to 20.", "halved", ["halved", "doubled", "halfed"]],
  ["Smoking is a major risk ___ for heart disease.", "factor", ["factor", "fact", "facture"]],
 ],
 falar=[
  ["Eating bacon every day increases cancer risk by eighteen per cent.", "Comer bacon todo dia aumenta o risco de câncer em dezoito por cento.", "Comer beicon a diario aumenta el riesgo de cáncer un dieciocho por ciento."],
  ["That's the relative risk. What's the absolute risk?", "Esse é o risco relativo. Qual é o risco absoluto?", "Ese es el riesgo relativo. ¿Cuál es el riesgo absoluto?"],
  ["On average, about six in a hundred people get that type of cancer.", "Em média, cerca de seis em cada cem pessoas têm esse tipo de câncer.", "De media, unas seis de cada cien personas tienen ese tipo de cáncer."],
  ["It's a risk factor, but not exactly a death sentence.", "É um fator de risco, mas não exatamente uma sentença de morte.", "Es un factor de riesgo, pero no precisamente una condena a muerte."],
  ["Put like that, it sounds much less scary.", "Colocado assim, parece bem menos assustador.", "Dicho así, suena mucho menos alarmante."],
  ["It doubles the risk, but only from one in a million to two.", "Dobra o risco, mas só de um em um milhão para dois.", "Duplica el riesgo, pero solo de uno entre un millón a dos."],
  ["Who is really at high risk?", "Quem está realmente em alto risco?", "¿Quién está realmente en alto riesgo?"],
  ["What's the margin of error?", "Qual é a margem de erro?", "¿Cuál es el margen de error?"],
  ["It's too close to call.", "Está indefinido demais para prever.", "Está demasiado reñido."],
  ["The odds of either side winning are roughly the same.", "As chances de qualquer lado vencer são mais ou menos iguais.", "Las probabilidades de que gane cualquiera son más o menos las mismas."],
 ],
 trans=[
  ["neg", "Nekane is at high risk.", ["Nekane isn't at high risk.", "Nekane is not at high risk."]],
  ["perg", "The headline gives the absolute risk.", ["Does the headline give the absolute risk?"]],
  ["sujeito", "Nekane reads health headlines.", ["Nekane and Iratxe read health headlines."], "Nekane and Iratxe"],
  ["corrigir", "It increases the risk with eighteen per cent.", ["It increases the risk by eighteen per cent."]],
  ["corrigir", "About six of a hundred people get it.", ["About six in a hundred people get it.", "About six out of a hundred people get it."]],
  ["corrigir", "He is at high risk to heart disease.", ["He is at high risk of heart disease."]],
  ["corrigir", "What's the margin of mistake?", ["What's the margin of error?"]],
  ["completar", "(…a manchete assustadora) …the scary ___", ["headline"]],
  ["completar", "(…a pesquisa de opinião) …the opinion ___", ["poll"]],
  ["completar", "(…um fator de risco) …a risk ___", ["factor"]],
 ],
))

L.append(dict(
 id=1437, tit="We've come this far, so we can't stop now: cognitive biases in decision-making", pt="Vieses cognitivos nas decisões: falácia do custo afundado (sunk cost fallacy), viés de otimismo, viés de confirmação, viés retrospectivo (hindsight bias: I knew it all along), excesso de confiança, efeito manada, ancoragem, e a linguagem para falar deles (fall prey to, be prone to, be swayed by, cloud your judgement, cut your losses)", es="Sesgos cognitivos en las decisiones: falacia del coste hundido (sunk cost fallacy), sesgo optimista, sesgo de confirmación, sesgo retrospectivo (hindsight bias: I knew it all along), exceso de confianza, efecto rebaño, anclaje, y el lenguaje para hablar de ellos (fall prey to, be prone to, be swayed by, cloud your judgement, cut your losses)", en="Cognitive biases in decision-making: the sunk cost fallacy, optimism bias, confirmation bias, hindsight bias (I knew it all along), overconfidence, herd behaviour, anchoring, and the language to talk about them (fall prey to, be prone to, be swayed by, cloud your judgement, cut your losses)",
 cenas=[dict(pt="O carro velho de Patxi", es="El coche viejo de Patxi", en="Patxi's old car"), dict(pt="Eu já sabia!", es="¡Ya lo sabía!", en="I knew it all along!")],
 dlg=[
  ["Patxi", "The mechanic says my old car needs another eight hundred euros of repairs.", "O mecânico diz que o meu carro velho precisa de mais oitocentos euros de conserto.", "El mecánico dice que mi coche viejo necesita otros ochocientos euros de reparaciones."],
  ["Tomás", "Another? You spent two thousand on it last year!", "Mais? Você gastou dois mil nele no ano passado!", "¿Otros? ¡El año pasado te gastaste dos mil!"],
  ["Patxi", "Exactly. I've spent so much already that I can't stop now.", "Exatamente. Já gastei tanto que não posso parar agora.", "Exacto. Ya me he gastado tanto que no puedo parar ahora."],
  ["Tomás", "That's the sunk cost fallacy, Patxi. The money you've already spent is gone. The question is whether the next eight hundred is worth it.", "Isso é a falácia do custo afundado, Patxi. O dinheiro que você já gastou se foi. A pergunta é se os próximos oitocentos valem a pena.", "Eso es la falacia del coste hundido, Patxi. El dinero que ya has gastado está perdido. La cuestión es si merecen la pena los próximos ochocientos."],
  ["Patxi", "But I'm sure it will run perfectly after this repair.", "Mas tenho certeza de que ele vai funcionar perfeitamente depois desse conserto.", "Pero seguro que después de esta reparación irá perfecto."],
  ["Tomás", "That sounds like optimism bias. You said exactly the same thing last year.", "Isso parece viés de otimismo. Você disse exatamente a mesma coisa no ano passado.", "Eso suena a sesgo optimista. Dijiste exactamente lo mismo el año pasado."],
  ["Patxi", "And I read online that cars of this model last for thirty years!", "E eu li na internet que carros desse modelo duram trinta anos!", "¡Y he leído en internet que los coches de este modelo duran treinta años!"],
  ["Tomás", "Did you look for any articles that said the opposite? Or only the ones that agreed with you? Sometimes it's better to cut your losses.", "Você procurou algum artigo que dissesse o contrário? Ou só os que concordavam com você? Às vezes é melhor aceitar o prejuízo.", "¿Buscaste algún artículo que dijera lo contrario? ¿O solo los que te daban la razón? A veces es mejor cortar por lo sano."],
 ],
 cena2=[
  ["Patxi", "The car broke down again on the motorway. I bought a new one in the end.", "O carro quebrou de novo na autoestrada. No fim, comprei um novo.", "El coche volvió a averiarse en la autovía. Al final me compré uno nuevo."],
  ["Maite", "I knew it all along! It was obvious that car was finished.", "Eu sabia desde o começo! Era óbvio que aquele carro estava acabado.", "¡Ya lo sabía yo! Era evidente que ese coche estaba acabado."],
  ["Tomás", "Hindsight bias, Maite! Last month you told Patxi the car looked fine.", "Viés retrospectivo, Maite! No mês passado você disse ao Patxi que o carro parecia bem.", "¡Sesgo retrospectivo, Maite! El mes pasado le dijiste a Patxi que el coche parecía estar bien."],
  ["Maite", "Did I? Well, we're all prone to these biases, I suppose.", "Disse? Bom, acho que todos nós somos propensos a esses vieses.", "¿Ah, sí? Bueno, supongo que todos somos propensos a estos sesgos."],
 ],
 voc=[
  ["mechanic", "mecânico", "mecánico", "a person who repairs vehicles"],
  ["repairs", "conserto, reparos", "reparaciones", "work to fix something"],
  ["sunk cost fallacy", "falácia do custo afundado", "falacia del coste hundido", "continuing because of money already spent"],
  ["be worth it", "valer a pena", "merecer la pena", "be a good use of money or effort"],
  ["run perfectly", "funcionar perfeitamente", "ir perfecto", "work without problems"],
  ["optimism bias", "viés de otimismo", "sesgo optimista", "believing things will turn out better than they will"],
  ["confirmation bias", "viés de confirmação", "sesgo de confirmación", "seeking information that supports your beliefs"],
  ["cut your losses", "aceitar o prejuízo", "cortar por lo sano", "stop before losing more"],
  ["break down", "quebrar (veículo)", "averiarse", "stop working"],
  ["in the end", "no fim", "al final", "finally"],
  ["I knew it all along", "eu sabia desde o começo", "ya lo sabía yo", "I always knew (claimed after the event)"],
  ["hindsight bias", "viés retrospectivo", "sesgo retrospectivo", "believing after an event that you predicted it"],
  ["be prone to", "ser propenso a", "ser propenso a", "be likely to suffer from"],
  ["fall prey to", "ser vítima de", "caer víctima de", "be affected by something harmful"],
  ["cloud your judgement", "turvar o julgamento", "nublar el juicio", "make it hard to think clearly"],
  ["herd behaviour", "efeito manada", "efecto rebaño", "following what others do"],
 ],
 gram=dict(
  pt="<b>Vieses comuns</b><br>• <b>Sunk cost fallacy</b>: <i>I've spent so much already that I can't stop now.</i><br>• <b>Optimism bias</b>: <i>It'll be fine this time.</i> · <b>Confirmation bias</b>: só buscar o que concorda com você<br>• <b>Hindsight bias</b>: <i>I knew it all along!</i> · <b>Anchoring</b>: o primeiro número influencia · <b>Herd behaviour</b>: seguir a maioria" + HR +
     "<b>Falar dos vieses</b><br>• <i>fall prey to a bias · be prone to · be swayed by · cloud your judgement · be blind to</i>" + HR +
     "<b>Estrutura so… that</b><br>• <i>I've spent so much already that I can't stop now. · It was so obvious that…</i>" + HR +
     "<b>Conselhos</b><br>• <i>cut your losses · look at the evidence on both sides · think about the future, not the past</i>",
  es="<b>Sesgos comunes</b><br>• <b>Sunk cost fallacy</b>: <i>I've spent so much already that I can't stop now.</i><br>• <b>Optimism bias</b>: <i>It'll be fine this time.</i> · <b>Confirmation bias</b>: buscar solo lo que te da la razón<br>• <b>Hindsight bias</b>: <i>I knew it all along!</i> · <b>Anchoring</b>: la primera cifra influye · <b>Herd behaviour</b>: seguir a la mayoría" + HR +
     "<b>Hablar de los sesgos</b><br>• <i>fall prey to a bias · be prone to · be swayed by · cloud your judgement · be blind to</i>" + HR +
     "<b>Estructura so… that</b><br>• <i>I've spent so much already that I can't stop now. · It was so obvious that…</i>" + HR +
     "<b>Consejos</b><br>• <i>cut your losses · look at the evidence on both sides · think about the future, not the past</i>",
  en="Sunk cost · optimism bias · confirmation bias · hindsight bias · anchoring · herd behaviour" + HR +
     "<i>fall prey to · be prone to · be swayed by · cloud your judgement</i>" + HR +
     "<i>I've spent so much already that I can't stop now</i>" + HR +
     "<i>cut your losses</i> · think about the future, not the past",
 ),
 leitura=dict(
  tit="Why smart people make bad decisions",
  texto="It is tempting to believe that bad decisions are made by careless or unintelligent people. Decades of research in psychology and behavioural economics suggest otherwise. Even highly educated, experienced professionals regularly fall prey to predictable errors in thinking, known as cognitive biases.\nOne of the most costly is the sunk cost fallacy: the tendency to continue investing in something because of what has already been spent, rather than because of its future value. Governments continue funding failing projects because \"we've come this far\"; individuals sit through boring films because they have paid for the ticket. Rationally, past costs that cannot be recovered should be irrelevant. Psychologically, abandoning them feels like admitting a mistake.\nOptimism bias leads people to believe that they are less likely than others to experience negative events, such as illness, divorce or business failure. While a degree of optimism can be healthy, it can also cause people to underestimate risks and overestimate the time and money a project will require. Large construction projects, from bridges to Olympic stadiums, notoriously run over budget for this reason.\nConfirmation bias describes our tendency to seek out and remember information that supports what we already believe, while ignoring evidence that contradicts it. In the age of personalised news feeds, this bias may be stronger than ever.\nHindsight bias, finally, distorts our view of the past. Once we know how events turned out, we convince ourselves that the outcome was obvious all along. This makes it harder to learn from experience, because we underestimate how uncertain things really were.\nThe good news is that awareness helps. Organisations that encourage people to consider opposing evidence, to imagine how a plan might fail and to judge decisions by the information available at the time tend to make better choices. Smart people make mistakes; wise people build systems to catch them.",
  perguntas=[
   ["What does research suggest about bad decisions?", "Even experts regularly make predictable errors.", ["Even experts regularly make predictable errors.", "Only careless people make them.", "They are completely random."]],
   ["Why is abandoning sunk costs difficult psychologically?", "It feels like admitting a mistake.", ["It feels like admitting a mistake.", "It is illegal.", "It costs more money."]],
   ["Why do large construction projects often run over budget?", "because of optimism bias", ["because of optimism bias", "because of hindsight bias", "because workers are lazy"]],
   ["Why might confirmation bias be stronger today?", "because of personalised news feeds", ["because of personalised news feeds", "because people read more books", "because of better education"]],
   ["How can organisations make better choices?", "by encouraging people to consider opposing evidence", ["by encouraging people to consider opposing evidence", "by ignoring the past", "by trusting their first idea"]],
  ],
  glossario=[["costly", "custoso, caro", "costoso", "expensive or causing damage"], ["sit through", "aguentar até o fim", "aguantar hasta el final", "stay until the end of something boring"], ["irrelevant", "irrelevante", "irrelevante", "not important"], ["run over budget", "estourar o orçamento", "salirse del presupuesto", "cost more than planned"], ["distort", "distorcer", "distorsionar", "change so that it is false"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um parágrafo (cerca de 130 palavras) sobre uma decisão (sua ou de alguém) que foi influenciada por vieses cognitivos. Identifique pelo menos quatro vieses, use a estrutura so… that e pelo menos três expressões para falar dos vieses (fall prey to, be prone to, cloud your judgement, cut your losses).",
   es="Escribe un párrafo (unas 130 palabras) sobre una decisión (tuya o de otra persona) influida por sesgos cognitivos. Identifica al menos cuatro sesgos, usa la estructura so… that y al menos tres expresiones para hablar de los sesgos (fall prey to, be prone to, cloud your judgement, cut your losses).",
   en="Write a paragraph (about 130 words) about a decision (yours or someone else's) that was influenced by cognitive biases. Identify at least four biases, use the structure so… that and at least three expressions for talking about biases (fall prey to, be prone to, cloud your judgement, cut your losses)."),
  min=120, usar=["sunk cost fallacy", "optimism bias", "confirmation bias", "hindsight bias", "so", "that", "fell prey to", "cut my losses", "clouded my judgement"],
  modelo="Two years ago, I signed up for an expensive online programming course that turned out to be terrible. I had paid so much for it that I refused to give up, even though I was learning almost nothing. That was a classic example of the sunk cost fallacy.\nI also fell prey to optimism bias: every week I told myself that the next module would be better. Confirmation bias didn't help either. I only read the positive reviews on the course website and ignored the complaints on independent forums.\nMy desire to get value for my money clearly clouded my judgement. After six months, I finally cut my losses and switched to a free university course, which was far better.\nNow, of course, I'm tempted to say that I knew it would be a disaster from the start — but that's just hindsight bias.",
  dicas=dict(pt="Two years ago, I… that turned out to be… I had paid so much… that I… That was a classic example of the sunk cost fallacy · I also fell prey to optimism bias: … Confirmation bias didn't help either… · My desire… clearly clouded my judgement. After…, I finally cut my losses and… · Now, of course, I'm tempted to say that I knew… — but that's just hindsight bias", es="Two years ago, I… that turned out to be… I had paid so much… that I… That was a classic example of the sunk cost fallacy · I also fell prey to optimism bias: … Confirmation bias didn't help either… · My desire… clearly clouded my judgement. After…, I finally cut my losses and… · Now, of course, I'm tempted to say that I knew… — but that's just hindsight bias", en="Two years ago, I… that turned out to be… I had paid so much… that I… That was a classic example of the sunk cost fallacy · I also fell prey to optimism bias: … Confirmation bias didn't help either… · My desire… clearly clouded my judgement. After…, I finally cut my losses and… · Now, of course, I'm tempted to say that I knew… — but that's just hindsight bias"),
 ),
 ex=[
  ["The ___ says my car needs more repairs.", "mechanic", ["mechanic", "mechanism", "mechanical"]],
  ["…another eight hundred euros of ___.", "repairs", ["repairs", "prepares", "repays"]],
  ["I've spent ___ much already that I can't stop now.", "so", ["so", "such", "too"]],
  ["That's the sunk ___ fallacy.", "cost", ["cost", "coast", "cast"]],
  ["The question is whether the next eight hundred is ___ it.", "worth", ["worth", "worthy", "worse"]],
  ["I'm sure it will ___ perfectly after this repair.", "run", ["run", "ran", "running"]],
  ["That sounds like optimism ___.", "bias", ["bias", "basis", "base"]],
  ["Did you look for any articles that said the ___?", "opposite", ["opposite", "opposition", "oppose"]],
  ["Sometimes it's better to cut your ___.", "losses", ["losses", "loses", "lost"]],
  ["The car broke ___ again on the motorway.", "down", ["down", "up", "out"]],
  ["I knew it all ___!", "along", ["along", "alone", "long"]],
  ["___ bias, Maite!", "Hindsight", ["Hindsight", "Insight", "Eyesight"]],
 ],
 ex2=[
  ["We're all ___ to these biases.", "prone", ["prone", "proven", "prune"]],
  ["Iker fell ___ to confirmation bias.", "prey", ["prey", "pray", "play"]],
  ["Anger can ___ your judgement.", "cloud", ["cloud", "crowd", "clout"]],
  ["Following what everyone else does is called ___ behaviour.", "herd", ["herd", "heard", "hard"]],
  ["Looking only for evidence that agrees with you is ___ bias.", "confirmation", ["confirmation", "conformation", "confirm"]],
  ["The bridge ran ___ budget by two million euros.", "over", ["over", "out", "above of"]],
  ["Leire refused to be ___ by the sales assistant's opinion.", "swayed", ["swayed", "swept", "sweated"]],
  ["Patxi sat ___ the whole boring film because he had paid for it.", "through", ["through", "thorough", "though"]],
 ],
 falar=[
  ["The mechanic says my old car needs another eight hundred euros of repairs.", "O mecânico diz que o meu carro velho precisa de mais oitocentos euros de conserto.", "El mecánico dice que mi coche viejo necesita otros ochocientos euros de reparaciones."],
  ["I've spent so much already that I can't stop now.", "Já gastei tanto que não posso parar agora.", "Ya me he gastado tanto que no puedo parar ahora."],
  ["Patxi's car is a perfect example of the sunk cost fallacy.", "O carro do Patxi é um exemplo perfeito da falácia do custo afundado.", "El coche de Patxi es un ejemplo perfecto de la falacia del coste hundido."],
  ["The question is whether the next eight hundred is worth it.", "A pergunta é se os próximos oitocentos valem a pena.", "La cuestión es si merecen la pena los próximos ochocientos."],
  ["That sounds like optimism bias.", "Isso parece viés de otimismo.", "Eso suena a sesgo optimista."],
  ["Did you only read the articles that agreed with you?", "Você só leu os artigos que concordavam com você?", "¿Solo leíste los artículos que te daban la razón?"],
  ["Sometimes it's better to cut your losses.", "Às vezes é melhor aceitar o prejuízo.", "A veces es mejor cortar por lo sano."],
  ["I knew it all along!", "Eu sabia desde o começo!", "¡Ya lo sabía yo!"],
  ["Hindsight bias, Maite!", "Viés retrospectivo, Maite!", "¡Sesgo retrospectivo, Maite!"],
  ["We're all prone to these biases, I suppose.", "Acho que todos nós somos propensos a esses vieses.", "Supongo que todos somos propensos a estos sesgos."],
 ],
 trans=[
  ["neg", "Patxi cut his losses immediately.", ["Patxi didn't cut his losses immediately.", "Patxi did not cut his losses immediately."]],
  ["perg", "The car broke down on the motorway.", ["Did the car break down on the motorway?"]],
  ["sujeito", "Patxi is prone to optimism bias.", ["Patxi and Maite are prone to optimism bias."], "Patxi and Maite"],
  ["corrigir", "I've spent such much already that I can't stop.", ["I've spent so much already that I can't stop."]],
  ["corrigir", "Is the next repair worthy it?", ["Is the next repair worth it?"]],
  ["corrigir", "Sometimes it's better to cut your loses.", ["Sometimes it's better to cut your losses."]],
  ["corrigir", "We're all prone of these biases.", ["We're all prone to these biases."]],
  ["completar", "(…o carro velho de Patxi) …Patxi's old ___", ["car"]],
  ["completar", "(…o conserto de oitocentos euros) …the eight-hundred-euro ___", ["repair"]],
  ["completar", "(…o viés de confirmação) …confirmation ___", ["bias"]],
 ],
))

L.append(dict(
 id=1438, tit="Whatever you do, don't sign anything yet: giving advice and warnings", pt="Dar conselhos e avisos no C1: You'd better (not)…, If I were you, I'd…, I wouldn't… if I were you, It might be worth + -ing, You might want to…, Have you thought about + -ing?, Whatever you do, don't…, Be careful not to…, Mind you don't…, Make sure you…, It's not worth + -ing, e graus de força (sugestão suave × aviso forte)", es="Dar consejos y advertencias en el C1: You'd better (not)…, If I were you, I'd…, I wouldn't… if I were you, It might be worth + -ing, You might want to…, Have you thought about + -ing?, Whatever you do, don't…, Be careful not to…, Mind you don't…, Make sure you…, It's not worth + -ing, y grados de fuerza (sugerencia suave × advertencia fuerte)", en="Giving advice and warnings at C1: You'd better (not)…, If I were you, I'd…, I wouldn't… if I were you, It might be worth + -ing, You might want to…, Have you thought about + -ing?, Whatever you do, don't…, Be careful not to…, Mind you don't…, Make sure you…, It's not worth + -ing, and degrees of strength (gentle suggestion vs strong warning)",
 cenas=[dict(pt="O apartamento em Barcelona", es="El piso en Barcelona", en="The flat in Barcelona"), dict(pt="O contrato", es="El contrato", en="The contract")],
 dlg=[
  ["Leire", "I've found a flat in Barcelona online. The landlord wants a deposit of two thousand euros before I've even seen it.", "Encontrei um apartamento em Barcelona na internet. O proprietário quer um depósito de dois mil euros antes mesmo de eu ver o lugar.", "He encontrado un piso en Barcelona en internet. El casero quiere una fianza de dos mil euros antes de que lo vea siquiera."],
  ["Tomás", "Whatever you do, don't send any money yet. That's a classic scam.", "Faça o que fizer, não mande dinheiro ainda. Esse é um golpe clássico.", "Hagas lo que hagas, no envíes dinero todavía. Es una estafa clásica."],
  ["Leire", "But the photos look amazing, and it's really cheap.", "Mas as fotos são incríveis, e é muito barato.", "Pero las fotos son increíbles y es muy barato."],
  ["Tomás", "If something looks too good to be true, it usually is. If I were you, I'd ask to see it in person first.", "Se algo parece bom demais para ser verdade, geralmente não é. Se eu fosse você, pediria para ver pessoalmente primeiro.", "Si algo parece demasiado bueno para ser verdad, normalmente no lo es. Yo que tú pediría verlo en persona primero."],
  ["Leire", "I can't travel to Barcelona until next month.", "Não posso ir a Barcelona antes do mês que vem.", "No puedo ir a Barcelona hasta el mes que viene."],
  ["Tomás", "Then it might be worth asking a friend there to visit it for you. Have you thought about using an official agency?", "Então pode valer a pena pedir para um amigo de lá visitar para você. Você já pensou em usar uma imobiliária oficial?", "Entonces quizá valga la pena pedirle a un amigo de allí que lo visite por ti. ¿Has pensado en usar una agencia oficial?"],
  ["Leire", "Agencies charge a fee, though.", "Mas as imobiliárias cobram uma taxa.", "Aunque las agencias cobran comisión."],
  ["Tomás", "It's not worth risking two thousand euros to save a few hundred. You'd better be careful.", "Não vale a pena arriscar dois mil euros para economizar algumas centenas. É melhor você ter cuidado.", "No merece la pena arriesgar dos mil euros para ahorrarte unos cientos. Más te vale tener cuidado."],
 ],
 cena2=[
  ["Leire", "My friend visited the flat — it's real! Now they've sent me the contract.", "A minha amiga visitou o apartamento — é real! Agora me mandaram o contrato.", "Mi amiga ha visitado el piso: ¡es real! Ahora me han enviado el contrato."],
  ["Tomás", "Great. You might want to show it to a lawyer before you sign. And make sure you get a receipt for the deposit.", "Ótimo. Talvez você queira mostrar a um advogado antes de assinar. E garanta que você receba um recibo do depósito.", "Genial. Quizá quieras enseñárselo a un abogado antes de firmar. Y asegúrate de que te den un recibo de la fianza."],
  ["Leire", "Anything else?", "Mais alguma coisa?", "¿Algo más?"],
  ["Tomás", "Be careful not to agree to any extra fees. And mind you don't lose the keys — Barcelona locksmiths are expensive!", "Cuidado para não concordar com nenhuma taxa extra. E tome cuidado para não perder as chaves — os chaveiros de Barcelona são caros!", "Ten cuidado de no aceptar ningún gasto extra. ¡Y ojo con no perder las llaves, que los cerrajeros de Barcelona son caros!"],
 ],
 voc=[
  ["deposit", "depósito, caução", "fianza", "money paid in advance as security"],
  ["whatever you do, don't", "faça o que fizer, não", "hagas lo que hagas, no", "a strong warning"],
  ["scam", "golpe", "estafa", "a dishonest trick to get money"],
  ["too good to be true", "bom demais para ser verdade", "demasiado bueno para ser verdad", "so good that it is probably false"],
  ["if I were you, I'd", "se eu fosse você, eu", "yo que tú", "giving advice"],
  ["in person", "pessoalmente", "en persona", "physically present"],
  ["it might be worth + -ing", "pode valer a pena", "quizá valga la pena", "a gentle suggestion"],
  ["have you thought about + -ing?", "você já pensou em…?", "¿has pensado en…?", "a polite suggestion"],
  ["agency", "imobiliária, agência", "agencia", "a business that provides a service"],
  ["charge a fee", "cobrar uma taxa", "cobrar comisión", "ask for payment for a service"],
  ["it's not worth + -ing", "não vale a pena", "no merece la pena", "it is not a good idea"],
  ["you'd better", "é melhor você", "más te vale", "a strong recommendation"],
  ["you might want to", "talvez você queira", "quizá quieras", "a very polite suggestion"],
  ["make sure you", "garanta que você", "asegúrate de", "check that you do"],
  ["receipt", "recibo", "recibo", "a document proving payment"],
  ["mind you don't", "tome cuidado para não", "ojo con no", "be careful not to"],
 ],
 gram=dict(
  pt="<b>Sugestões suaves</b><br>• <i>You might want to show it to a lawyer. · It might be worth asking a friend. · Have you thought about using an agency?</i>" + HR +
     "<b>Conselho direto</b><br>• <i>If I were you, I'd… · I wouldn't… if I were you. · Make sure you…</i>" + HR +
     "<b>Avisos fortes</b><br>• <i>You'd better be careful. / You'd better not…</i> (+ infinitivo sem to)<br>• <i>Whatever you do, don't… · Be careful not to… · Mind you don't…</i>" + HR +
     "<b>Valor</b><br>• <i>It's (not) worth + -ing</i>: <i>It's not worth risking two thousand euros.</i><br>• Atenção: ✘ <i>You'd better to…</i> · ✘ <i>It's worth to ask</i>",
  es="<b>Sugerencias suaves</b><br>• <i>You might want to show it to a lawyer. · It might be worth asking a friend. · Have you thought about using an agency?</i>" + HR +
     "<b>Consejo directo</b><br>• <i>If I were you, I'd… · I wouldn't… if I were you. · Make sure you…</i>" + HR +
     "<b>Advertencias fuertes</b><br>• <i>You'd better be careful. / You'd better not…</i> (+ infinitivo sin to)<br>• <i>Whatever you do, don't… · Be careful not to… · Mind you don't…</i>" + HR +
     "<b>Valor</b><br>• <i>It's (not) worth + -ing</i>: <i>It's not worth risking two thousand euros.</i><br>• Ojo: ✘ <i>You'd better to…</i> · ✘ <i>It's worth to ask</i>",
  en="Gentle: <i>You might want to · It might be worth + -ing · Have you thought about + -ing?</i>" + HR +
     "Direct: <i>If I were you, I'd · I wouldn't… if I were you · Make sure you</i>" + HR +
     "Strong: <i>You'd better (not) · Whatever you do, don't · Be careful not to · Mind you don't</i>" + HR +
     "<i>It's not worth + -ing</i> · ✘ <i>You'd better to</i>",
 ),
 leitura=dict(
  tit="Rental scams: how to protect yourself",
  texto="Every year, thousands of people looking for accommodation in popular cities lose money to rental scams. Students, young professionals and newcomers from abroad are particularly at risk, because they often search online from a distance and under time pressure.\nThe typical scam follows a familiar pattern. An advertisement appears on a property website or social media, showing an attractive flat at a price well below the local average. When the victim makes contact, the \"landlord\" explains that they are currently abroad and cannot show the property in person. They ask for a deposit, sometimes along with the first month's rent, to be transferred before keys are sent by post. Once the money is paid, the landlord disappears.\nConsumer organisations offer clear advice. Whatever you do, never transfer money for a property you have not seen, either in person or through someone you trust. If you can't visit yourself, it might be worth asking a friend or using an established agency, even if it charges a fee. Be suspicious of landlords who refuse video calls, pressure you to decide quickly or ask for payment through untraceable methods.\nIt is also worth checking whether the photos appear elsewhere online. Scammers frequently copy images from holiday rental sites or old advertisements, and a simple reverse image search can reveal this in seconds.\nIf you do decide to rent, make sure you receive a written contract and a receipt for any payment. Experts also recommend reading the contract carefully, or having it checked, before signing.\nAbove all, trust your instincts. As one consumer adviser put it: \"If you find yourself thinking that this is the best deal you've ever seen, you'd better stop and ask why.\"",
  perguntas=[
   ["Who is particularly at risk of rental scams?", "students, young professionals and newcomers from abroad", ["students, young professionals and newcomers from abroad", "only elderly people", "landlords"]],
   ["What does the fake landlord typically say?", "that they are abroad and cannot show the property", ["that they are abroad and cannot show the property", "that the flat is very expensive", "that they want to meet immediately"]],
   ["What should you never do, according to consumer organisations?", "transfer money for a property you haven't seen", ["transfer money for a property you haven't seen", "ask for a contract", "use an agency"]],
   ["How can a reverse image search help?", "It can reveal copied photos.", ["It can reveal copied photos.", "It finds cheaper flats.", "It contacts the landlord."]],
   ["What should you do if a deal seems the best you've ever seen?", "stop and ask why", ["stop and ask why", "pay immediately", "tell all your friends"]],
  ],
  glossario=[["accommodation", "acomodação, moradia", "alojamiento", "a place to live or stay"], ["victim", "vítima", "víctima", "a person harmed by a crime"], ["untraceable", "impossível de rastrear", "imposible de rastrear", "impossible to follow or find"], ["reverse image search", "busca reversa de imagem", "búsqueda inversa de imágenes", "searching the internet using a picture"], ["deal", "negócio, oferta", "oferta, trato", "an arrangement to buy or rent"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva uma mensagem (cerca de 130 palavras) com conselhos e avisos para um amigo que vai fazer algo arriscado (comprar um carro usado, alugar um apartamento, investir dinheiro, aceitar um emprego no exterior). Use pelo menos oito estruturas diferentes da lição, de sugestões suaves a avisos fortes.",
   es="Escribe un mensaje (unas 130 palabras) con consejos y advertencias para un amigo que va a hacer algo arriesgado (comprar un coche de segunda mano, alquilar un piso, invertir dinero, aceptar un trabajo en el extranjero). Usa al menos ocho estructuras distintas de la lección, desde sugerencias suaves hasta advertencias fuertes.",
   en="Write a message (about 130 words) with advice and warnings for a friend who is going to do something risky (buy a used car, rent a flat, invest money, accept a job abroad). Use at least eight different structures from the lesson, from gentle suggestions to strong warnings."),
  min=120, usar=["You might want to", "It might be worth", "Have you thought about", "If I were you", "I wouldn't", "Make sure you", "You'd better", "Whatever you do", "Be careful not to", "It's not worth"],
  modelo="Hi Iker,\nI heard you're buying a second-hand car from someone online. Here's some advice from someone who learned the hard way!\nYou might want to check the car's history online first — it only costs a few euros. It might be worth taking a mechanic with you when you see it, too. Have you thought about asking for the service records?\nIf I were you, I'd test-drive it on the motorway as well as in town. And I wouldn't accept the first price they offer.\nMake sure you get all the documents and a signed receipt.\nYou'd better not pay in cash, either — a bank transfer is safer.\nWhatever you do, don't hand over any money before you've seen the car in person. Be careful not to be rushed by the seller.\nAnd remember: it's not worth saving five hundred euros if the car breaks down next month!\nTomás",
  dicas=dict(pt="Hi…, I heard you're… Here's some advice… · You might want to… It might be worth… Have you thought about…? · If I were you, I'd… And I wouldn't… · Make sure you… · You'd better not… · Whatever you do, don't… Be careful not to… · And remember: it's not worth…", es="Hi…, I heard you're… Here's some advice… · You might want to… It might be worth… Have you thought about…? · If I were you, I'd… And I wouldn't… · Make sure you… · You'd better not… · Whatever you do, don't… Be careful not to… · And remember: it's not worth…", en="Hi…, I heard you're… Here's some advice… · You might want to… It might be worth… Have you thought about…? · If I were you, I'd… And I wouldn't… · Make sure you… · You'd better not… · Whatever you do, don't… Be careful not to… · And remember: it's not worth…"),
 ),
 ex=[
  ["The landlord wants a ___ of two thousand euros.", "deposit", ["deposit", "despot", "depot"]],
  ["___ you do, don't send any money yet.", "Whatever", ["Whatever", "However", "Whoever"]],
  ["That's a classic ___.", "scam", ["scam", "scan", "scum"]],
  ["If something looks too good to be ___, it usually is.", "true", ["true", "truth", "truly"]],
  ["If I ___ you, I'd ask to see it in person.", "were", ["were", "am", "would be"]],
  ["…ask to see it in ___ first.", "person", ["person", "personal", "people"]],
  ["It might be worth ___ a friend to visit it.", "asking", ["asking", "to ask", "ask"]],
  ["Have you thought about ___ an official agency?", "using", ["using", "to use", "use"]],
  ["Agencies charge a ___, though.", "fee", ["fee", "free", "few"]],
  ["It's not worth ___ two thousand euros.", "risking", ["risking", "to risk", "risk"]],
  ["You'd better ___ careful.", "be", ["be", "to be", "being"]],
  ["You might want ___ show it to a lawyer.", "to", ["to", "for", "that"]],
 ],
 ex2=[
  ["Make sure you get a ___ for the deposit.", "receipt", ["receipt", "recipe", "receive"]],
  ["Be careful not ___ agree to any extra fees.", "to", ["to", "for", "of"]],
  ["Mind you ___ lose the keys!", "don't", ["don't", "not", "won't"]],
  ["Barcelona ___ are expensive!", "locksmiths", ["locksmiths", "blacksmiths", "lockers"]],
  ["I wouldn't sign it if I ___ you.", "were", ["were", "am", "had been of"]],
  ["You'd better ___ tell anyone your password.", "not", ["not", "don't", "no"]],
  ["Patxi was the ___ of an online scam.", "victim", ["victim", "victory", "vision"]],
  ["Leire found a flat through an established ___.", "agency", ["agency", "agenda", "agent of"]],
 ],
 falar=[
  ["The landlord wants a deposit before I've even seen it.", "O proprietário quer um depósito antes mesmo de eu ver o lugar.", "El casero quiere una fianza antes de que lo vea siquiera."],
  ["Whatever you do, don't send any money yet.", "Faça o que fizer, não mande dinheiro ainda.", "Hagas lo que hagas, no envíes dinero todavía."],
  ["That's a classic scam.", "Esse é um golpe clássico.", "Es una estafa clásica."],
  ["If something looks too good to be true, it usually is.", "Se algo parece bom demais para ser verdade, geralmente não é.", "Si algo parece demasiado bueno para ser verdad, normalmente no lo es."],
  ["If I were you, I'd ask to see it in person first.", "Se eu fosse você, pediria para ver pessoalmente primeiro.", "Yo que tú pediría verlo en persona primero."],
  ["It might be worth asking a friend to visit it for you.", "Pode valer a pena pedir para um amigo visitar para você.", "Quizá valga la pena pedirle a un amigo que lo visite por ti."],
  ["It's not worth risking two thousand euros.", "Não vale a pena arriscar dois mil euros.", "No merece la pena arriesgar dos mil euros."],
  ["You might want to show it to a lawyer before you sign.", "Talvez você queira mostrar a um advogado antes de assinar.", "Quizá quieras enseñárselo a un abogado antes de firmar."],
  ["Make sure you get a receipt for the deposit.", "Garanta que você receba um recibo do depósito.", "Asegúrate de que te den un recibo de la fianza."],
  ["Mind you don't lose the keys!", "Tome cuidado para não perder as chaves!", "¡Ojo con no perder las llaves!"],
 ],
 trans=[
  ["neg", "Leire sent the money.", ["Leire didn't send the money.", "Leire did not send the money."]],
  ["perg", "Leire's friend visited the flat.", ["Did Leire's friend visit the flat?"]],
  ["sujeito", "Leire needs a receipt.", ["Leire and her flatmate need a receipt."], "Leire and her flatmate"],
  ["corrigir", "You'd better to be careful.", ["You'd better be careful."]],
  ["corrigir", "It's not worth to risk two thousand euros.", ["It's not worth risking two thousand euros."]],
  ["corrigir", "If I was you, I'd ask to see it first. (formal advice)", ["If I were you, I'd ask to see it first."]],
  ["corrigir", "Have you thought about use an agency?", ["Have you thought about using an agency?"]],
  ["completar", "(…o apartamento em Barcelona) …the flat in ___", ["Barcelona"]],
  ["completar", "(…um golpe clássico) …a classic ___", ["scam"]],
  ["completar", "(…o recibo do depósito) …the receipt for the ___", ["deposit"]],
 ],
))

L.append(dict(
 id=1439, tit="Reading and writing: the C1 discursive essay — should young people take more risks?", pt="Leitura e escrita: o ensaio discursivo C1 sobre uma questão aberta (Should young people be encouraged to take more risks?) — introdução que define termos e apresenta a questão, parágrafos equilibrados com os dois lados, exemplos e dados, linguagem de probabilidade e risco, concessão, hedging e uma conclusão com posição clara e matizada", es="Lectura y escritura: el ensayo discursivo C1 sobre una cuestión abierta (Should young people be encouraged to take more risks?) — introducción que define términos y plantea la cuestión, párrafos equilibrados con ambos lados, ejemplos y datos, lenguaje de probabilidad y riesgo, concesión, hedging y una conclusión con una postura clara y matizada", en="Reading and writing: the C1 discursive essay on an open question (Should young people be encouraged to take more risks?) — an introduction that defines terms and presents the question, balanced paragraphs on both sides, examples and data, the language of probability and risk, concession, hedging and a conclusion with a clear but nuanced position",
 cenas=[dict(pt="A tarefa do ensaio", es="La tarea del ensayo", en="The essay task"), dict(pt="Definindo risco", es="Definiendo el riesgo", en="Defining risk")],
 dlg=[
  ["Ms Okafor", "This week's essay question is: \"Should young people be encouraged to take more risks?\" Two hundred and fifty to three hundred words.", "A pergunta da redação desta semana é: \"Os jovens deveriam ser incentivados a correr mais riscos?\" De duzentas e cinquenta a trezentas palavras.", "La pregunta del ensayo de esta semana es: \"¿Debería animarse a los jóvenes a asumir más riesgos?\" De doscientas cincuenta a trescientas palabras."],
  ["Tomás", "It depends what kind of risk. Climbing without a rope is very different from starting a business.", "Depende do tipo de risco. Escalar sem corda é muito diferente de abrir um negócio.", "Depende del tipo de riesgo. Escalar sin cuerda es muy distinto de montar un negocio."],
  ["Ms Okafor", "Exactly — so define your terms in the introduction. A discursive essay explores the question rather than shouting an answer.", "Exatamente — então defina os seus termos na introdução. Um ensaio discursivo explora a questão em vez de gritar uma resposta.", "Exacto: define tus términos en la introducción. Un ensayo discursivo explora la cuestión en lugar de imponer una respuesta."],
  ["Leire", "Do we have to take a side?", "A gente tem que escolher um lado?", "¿Tenemos que posicionarnos?"],
  ["Ms Okafor", "Yes, but not until the conclusion. First, present both sides fairly, with evidence.", "Sim, mas só na conclusão. Primeiro, apresentem os dois lados com justiça, com evidências.", "Sí, pero no hasta la conclusión. Primero, presentad ambos lados con justicia y con pruebas."],
  ["Tomás", "Can I use the research about entrepreneurs who kept their day jobs?", "Posso usar a pesquisa sobre os empreendedores que mantiveram o emprego?", "¿Puedo usar el estudio sobre los emprendedores que conservaron su empleo?"],
  ["Ms Okafor", "Perfect. It shows that calculated risks tend to pay off more than reckless ones.", "Perfeito. Mostra que riscos calculados tendem a dar mais certo do que os imprudentes.", "Perfecto. Demuestra que los riesgos calculados suelen salir mejor que los temerarios."],
  ["Leire", "And I'll mention the statistics on accidents among young drivers.", "E vou mencionar as estatísticas de acidentes entre jovens motoristas.", "Y yo mencionaré las estadísticas de accidentes entre conductores jóvenes."],
 ],
 cena2=[
  ["Leire", "My conclusion says: \"Young people should take risks, but only safe ones.\" Is that a contradiction?", "A minha conclusão diz: \"Os jovens deveriam correr riscos, mas só os seguros.\" Isso é uma contradição?", "Mi conclusión dice: \"Los jóvenes deberían arriesgarse, pero solo de forma segura.\" ¿Es una contradicción?"],
  ["Tomás", "A bit! Try \"calculated risks with a limited downside\" instead.", "Um pouco! Tente \"riscos calculados com um lado ruim limitado\" no lugar.", "¡Un poco! Prueba \"riesgos calculados con consecuencias negativas limitadas\"."],
  ["Leire", "Much better. And I'll distinguish between physical and personal risks.", "Muito melhor. E vou distinguir entre riscos físicos e pessoais.", "Mucho mejor. Y distinguiré entre riesgos físicos y personales."],
  ["Tomás", "Great — that's exactly the kind of nuance examiners look for.", "Ótimo — é exatamente o tipo de nuance que os examinadores procuram.", "Genial: es justo el tipo de matiz que buscan los examinadores."],
 ],
 voc=[
  ["essay question", "pergunta da redação", "pregunta del ensayo", "the question an essay must answer"],
  ["be encouraged to", "ser incentivado a", "ser animado a", "be given support to do something"],
  ["rope", "corda", "cuerda", "a thick string used for climbing"],
  ["define your terms", "definir os seus termos", "definir los términos", "explain what key words mean"],
  ["discursive essay", "ensaio discursivo", "ensayo discursivo", "an essay that discusses different views"],
  ["take a side", "escolher um lado", "posicionarse", "support one opinion"],
  ["present both sides fairly", "apresentar os dois lados com justiça", "presentar ambos lados con justicia", "describe both views in a balanced way"],
  ["day job", "emprego (fixo)", "empleo, trabajo fijo", "a regular job"],
  ["reckless", "imprudente", "temerario", "careless about danger"],
  ["young drivers", "jovens motoristas", "conductores jóvenes", "drivers who are young or inexperienced"],
  ["contradiction", "contradição", "contradicción", "two ideas that cannot both be true"],
  ["limited downside", "lado ruim limitado", "consecuencias negativas limitadas", "a small possible loss"],
  ["distinguish between", "distinguir entre", "distinguir entre", "recognise the difference"],
  ["physical risk", "risco físico", "riesgo físico", "danger to the body"],
  ["nuance", "nuance, matiz", "matiz", "a subtle difference"],
  ["examiner", "examinador", "examinador", "a person who marks exams"],
 ],
 gram=dict(
  pt="<b>Estrutura do ensaio discursivo</b><br>• <b>Introdução</b>: contexto + definição dos termos + a questão (sem tomar partido ainda)<br>• <b>Parágrafo 1</b>: argumentos a favor, com exemplos e dados<br>• <b>Parágrafo 2</b>: argumentos contra, com exemplos e dados<br>• <b>Parágrafo 3</b> (opcional): distinções e nuances<br>• <b>Conclusão</b>: posição clara e matizada" + HR +
     "<b>Linguagem da unidade</b><br>• Probabilidade: <i>chances are · be more likely to · the odds of</i> · Risco: <i>a calculated risk · pay off · backfire · the downside</i>" + HR +
     "<b>Equilíbrio</b><br>• <i>On the one hand… On the other hand… · Granted… Nonetheless… · It could be argued that… · There is no question that…</i>" + HR +
     "<b>Conclusão matizada</b><br>• <i>On balance, … provided that… · The answer depends less on… than on… · Rather than…, we should…</i>",
  es="<b>Estructura del ensayo discursivo</b><br>• <b>Introducción</b>: contexto + definición de términos + la cuestión (sin posicionarse aún)<br>• <b>Párrafo 1</b>: argumentos a favor, con ejemplos y datos<br>• <b>Párrafo 2</b>: argumentos en contra, con ejemplos y datos<br>• <b>Párrafo 3</b> (opcional): distinciones y matices<br>• <b>Conclusión</b>: postura clara y matizada" + HR +
     "<b>Lenguaje de la unidad</b><br>• Probabilidad: <i>chances are · be more likely to · the odds of</i> · Riesgo: <i>a calculated risk · pay off · backfire · the downside</i>" + HR +
     "<b>Equilibrio</b><br>• <i>On the one hand… On the other hand… · Granted… Nonetheless… · It could be argued that… · There is no question that…</i>" + HR +
     "<b>Conclusión matizada</b><br>• <i>On balance, … provided that… · The answer depends less on… than on… · Rather than…, we should…</i>",
  en="Introduction (define terms) · for · against · nuance · nuanced conclusion" + HR +
     "<i>chances are · more likely to · a calculated risk · pay off · backfire · downside</i>" + HR +
     "<i>On the one hand… · Granted… Nonetheless… · It could be argued that…</i>" + HR +
     "<i>On balance, … provided that… · depends less on… than on…</i>",
 ),
 leitura=dict(
  tit="Model essay: \"Should young people be encouraged to take more risks?\"",
  texto="Adults have always worried about young people's appetite for danger. Yet today, some psychologists argue that the opposite problem has emerged: a generation raised to avoid risk at all costs may be less prepared for an uncertain world. Before answering whether young people should be encouraged to take more risks, however, it is essential to distinguish between different kinds of risk.\nOn the one hand, there is a strong case for encouraging certain risks. Studying abroad, starting a small business, changing career or speaking in public all involve the possibility of failure, but they are also among the most important sources of personal growth. Research on entrepreneurs suggests that calculated risks, taken with a safety net, are far more likely to pay off than reckless ones. Moreover, young people who never experience failure may find it harder to cope with setbacks later in life. It could be argued, therefore, that a degree of risk is not a danger to development but a condition for it.\nOn the other hand, some risks carry consequences that cannot be reversed. Statistics consistently show that young drivers are significantly more likely to be involved in serious accidents than older ones, and the brain's capacity to weigh long-term consequences continues to develop until the mid-twenties. Encouraging physical risk-taking in such circumstances would be irresponsible. Granted, adventure sports and travel can be valuable; nonetheless, they require training and preparation rather than simple encouragement.\nOn balance, the answer depends less on the amount of risk than on its nature. Young people should be encouraged to take personal, social and intellectual risks — those with a limited downside and a potentially large upside. At the same time, they should be taught to recognise dangers whose costs are permanent. Rather than telling the next generation to be either fearless or cautious, we should help them learn the difference.",
  perguntas=[
   ["What problem do some psychologists say has emerged?", "a generation raised to avoid risk at all costs", ["a generation raised to avoid risk at all costs", "too many young drivers", "a lack of schools"]],
   ["What does the writer say is essential before answering?", "distinguishing between kinds of risk", ["distinguishing between kinds of risk", "asking parents", "reading statistics only"]],
   ["Which risks does the first paragraph support?", "studying abroad, starting a business, changing career", ["studying abroad, starting a business, changing career", "driving fast", "climbing without ropes"]],
   ["What do statistics show about young drivers?", "They are more likely to be in serious accidents.", ["They are more likely to be in serious accidents.", "They are the safest drivers.", "They rarely drive."]],
   ["What is the writer's conclusion?", "Encourage risks with a limited downside; teach young people to recognise permanent dangers.", ["Encourage risks with a limited downside; teach young people to recognise permanent dangers.", "Young people should avoid all risks.", "Young people should take every risk."]],
  ],
  glossario=[["appetite for", "apetite por", "gusto por", "desire for"], ["emerge", "surgir", "surgir", "appear"], ["cope with", "lidar com", "afrontar", "deal successfully with"], ["reverse", "reverter", "revertir", "change back"], ["irresponsible", "irresponsável", "irresponsable", "not acting carefully"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um ensaio discursivo C1 (250–300 palavras) respondendo a uma destas perguntas: \"Should young people be encouraged to take more risks?\" ou \"Is it better to play it safe or follow your dreams?\". Defina os termos, apresente os dois lados com evidências, use linguagem de probabilidade e risco, concessão e hedging, e termine com uma conclusão clara e matizada.",
   es="Escribe un ensayo discursivo C1 (250–300 palabras) respondiendo a una de estas preguntas: \"Should young people be encouraged to take more risks?\" o \"Is it better to play it safe or follow your dreams?\". Define los términos, presenta ambos lados con pruebas, usa lenguaje de probabilidad y riesgo, concesión y hedging, y termina con una conclusión clara y matizada.",
   en="Write a C1 discursive essay (250–300 words) answering one of these questions: \"Should young people be encouraged to take more risks?\" or \"Is it better to play it safe or follow your dreams?\". Define your terms, present both sides with evidence, use the language of probability and risk, concession and hedging, and finish with a clear but nuanced conclusion."),
  min=250, usar=["On the one hand", "On the other hand", "calculated risk", "more likely to", "pay off", "It could be argued that", "Granted", "nonetheless", "On balance", "downside"],
  modelo="Is it better to play it safe or follow your dreams?\nFrom an early age, many of us are told to \"follow our dreams\". At the same time, parents, teachers and banks often advise us to choose a stable career and avoid unnecessary risks. Before deciding which advice is wiser, it is worth clarifying what \"following your dreams\" really means: not abandoning all security, but pursuing a goal that is personally meaningful despite the possibility of failure.\nOn the one hand, playing it safe has obvious advantages. A secure job provides a regular income, protects people from financial hardship and allows them to support a family. Statistics show that most new businesses close within five years, and many artists and athletes never earn a living from their passion. For those with responsibilities, the downside of failure can be severe.\nOn the other hand, people who never take risks may pay a different price. Studies of older adults suggest that they are more likely to regret the opportunities they missed than the mistakes they made. Moreover, many successful careers began as a calculated risk: a musician who kept a part-time job while recording, or a programmer who developed an app in the evenings before leaving the office. It could be argued that such strategies show that the choice is not as stark as it first appears.\nGranted, not every dream will come true. Nonetheless, pursuing a goal can bring valuable skills, experiences and relationships even when the final result is disappointing.\nOn balance, the wisest approach is neither reckless ambition nor permanent caution. People should follow their dreams, but in a way that limits the downside — with savings, a plan B and realistic expectations. That way, the risk is far more likely to pay off, and even if it does not, life will have been richer for trying.",
  dicas=dict(pt="Título · From an early age… At the same time… Before deciding…, it is worth clarifying what \"…\" really means: … · On the one hand, playing it safe has obvious advantages… Statistics show that… the downside… · On the other hand, … more likely to… Moreover, … a calculated risk… It could be argued that… · Granted, … Nonetheless, … · On balance, the wisest approach is neither… nor… …far more likely to pay off…", es="Título · From an early age… At the same time… Before deciding…, it is worth clarifying what \"…\" really means: … · On the one hand, playing it safe has obvious advantages… Statistics show that… the downside… · On the other hand, … more likely to… Moreover, … a calculated risk… It could be argued that… · Granted, … Nonetheless, … · On balance, the wisest approach is neither… nor… …far more likely to pay off…", en="Title · From an early age… At the same time… Before deciding…, it is worth clarifying what \"…\" really means: … · On the one hand, playing it safe has obvious advantages… Statistics show that… the downside… · On the other hand, … more likely to… Moreover, … a calculated risk… It could be argued that… · Granted, … Nonetheless, … · On balance, the wisest approach is neither… nor… …far more likely to pay off…"),
 ),
 ex=[
  ["This week's essay ___ is about risk.", "question", ["question", "quest", "questionnaire"]],
  ["Should young people be ___ to take more risks?", "encouraged", ["encouraged", "encouraging", "courage"]],
  ["Climbing without a ___ is very different.", "rope", ["rope", "robe", "role"]],
  ["Define your ___ in the introduction.", "terms", ["terms", "teams", "terminals"]],
  ["A ___ essay explores the question.", "discursive", ["discursive", "discourse", "decisive"]],
  ["Do we have to take a ___?", "side", ["side", "site", "sight"]],
  ["Present both sides ___, with evidence.", "fairly", ["fairly", "fair", "fairness"]],
  ["…entrepreneurs who kept their ___ jobs.", "day", ["day", "daily", "days"]],
  ["Calculated risks tend to pay off more than ___ ones.", "reckless", ["reckless", "wreckless", "restless"]],
  ["…the statistics on accidents among young ___.", "drivers", ["drivers", "divers", "drives"]],
  ["Is that a ___?", "contradiction", ["contradiction", "contribution", "contraction"]],
  ["Try \"calculated risks with a limited ___\".", "downside", ["downside", "downfall", "downtown"]],
 ],
 ex2=[
  ["I'll ___ between physical and personal risks.", "distinguish", ["distinguish", "extinguish", "distinct"]],
  ["That's the kind of ___ examiners look for.", "nuance", ["nuance", "nuisance", "nuclear"]],
  ["Young drivers are more ___ to have accidents.", "likely", ["likely", "like", "likeness"]],
  ["On ___, the wisest approach is a calculated risk.", "balance", ["balance", "balanced", "bounce"]],
  ["___, not every dream will come true.", "Granted", ["Granted", "Granting", "Grants"]],
  ["The brain continues to ___ until the mid-twenties.", "develop", ["develop", "envelope", "developing"]],
  ["Failure can help young people ___ with setbacks.", "cope", ["cope", "copy", "cap"]],
  ["Ms Okafor will mark the essays as the ___.", "examiner", ["examiner", "examinee", "example"]],
 ],
 falar=[
  ["Should young people be encouraged to take more risks?", "Os jovens deveriam ser incentivados a correr mais riscos?", "¿Debería animarse a los jóvenes a asumir más riesgos?"],
  ["It depends what kind of risk.", "Depende do tipo de risco.", "Depende del tipo de riesgo."],
  ["Define your terms in the introduction.", "Defina os seus termos na introdução.", "Define tus términos en la introducción."],
  ["A discursive essay explores the question rather than shouting an answer.", "Um ensaio discursivo explora a questão em vez de gritar uma resposta.", "Un ensayo discursivo explora la cuestión en lugar de imponer una respuesta."],
  ["First, present both sides fairly, with evidence.", "Primeiro, apresente os dois lados com justiça, com evidências.", "Primero, presenta ambos lados con justicia y con pruebas."],
  ["Calculated risks tend to pay off more than reckless ones.", "Riscos calculados tendem a dar mais certo do que os imprudentes.", "Los riesgos calculados suelen salir mejor que los temerarios."],
  ["Is that a contradiction?", "Isso é uma contradição?", "¿Es una contradicción?"],
  ["Try \"calculated risks with a limited downside\" instead.", "Tente \"riscos calculados com um lado ruim limitado\" no lugar.", "Prueba \"riesgos calculados con consecuencias negativas limitadas\"."],
  ["I'll distinguish between physical and personal risks.", "Vou distinguir entre riscos físicos e pessoais.", "Distinguiré entre riesgos físicos y personales."],
  ["That's exactly the kind of nuance examiners look for.", "É exatamente o tipo de nuance que os examinadores procuram.", "Es justo el tipo de matiz que buscan los examinadores."],
 ],
 trans=[
  ["neg", "Leire's conclusion is a contradiction.", ["Leire's conclusion isn't a contradiction.", "Leire's conclusion is not a contradiction."]],
  ["perg", "Tomás will use the research about entrepreneurs.", ["Will Tomás use the research about entrepreneurs?"]],
  ["sujeito", "Leire is writing a discursive essay.", ["Leire and Tomás are writing a discursive essay."], "Leire and Tomás"],
  ["corrigir", "Young people should be encouraged taking more risks.", ["Young people should be encouraged to take more risks."]],
  ["corrigir", "Calculated risks tend to pay out more.", ["Calculated risks tend to pay off more."]],
  ["corrigir", "I'll distinguish among physical and personal risks. (two types)", ["I'll distinguish between physical and personal risks."]],
  ["corrigir", "Young drivers are more likely having accidents.", ["Young drivers are more likely to have accidents."]],
  ["completar", "(…o ensaio discursivo) …the discursive ___", ["essay"]],
  ["completar", "(…os jovens motoristas) …young ___", ["drivers"]],
  ["completar", "(…os riscos físicos) …physical ___", ["risks"]],
 ],
))

L.append(dict(
 id=1440, tit="Unit 144 review: risk and decision", pt="Revisão da unidade 144: expressões de probabilidade, possibilidades não realizadas no passado, vocabulário de risco, expressões para decidir, precaução e condição (in case, unless, provided), estatística e risco relativo / absoluto, vieses cognitivos, conselhos e avisos, e o ensaio discursivo", es="Repaso de la unidad 144: expresiones de probabilidad, posibilidades no realizadas en el pasado, vocabulario del riesgo, expresiones para decidir, precaución y condición (in case, unless, provided), estadística y riesgo relativo / absoluto, sesgos cognitivos, consejos y advertencias, y el ensayo discursivo", en="Unit 144 review: probability expressions, unrealised past possibilities, risk vocabulary, decision-making idioms, precaution and condition (in case, unless, provided), statistics and relative / absolute risk, cognitive biases, advice and warnings, and the discursive essay",
 cenas=[dict(pt="A resposta de Edimburgo", es="La respuesta de Edimburgo", en="The reply from Edinburgh"), dict(pt="A decisão final", es="La decisión final", en="The final decision")],
 dlg=[
  ["Tomás", "Ms Okafor! I've got an interview for the Edinburgh scholarship!", "Ms Okafor! Consegui uma entrevista para a bolsa de Edimburgo!", "¡Señora Okafor! ¡Me han dado una entrevista para la beca de Edimburgo!"],
  ["Ms Okafor", "Wonderful! I told you there was a fair chance.", "Maravilhoso! Eu disse que havia uma boa chance.", "¡Maravilloso! Te dije que tenías bastantes posibilidades."],
  ["Tomás", "I almost didn't apply. I thought it was such a long shot that it wasn't worth trying.", "Eu quase não me candidatei. Achei que era uma aposta tão difícil que não valia a pena tentar.", "Casi no lo solicito. Creía que era tan difícil que no merecía la pena intentarlo."],
  ["Ms Okafor", "And you could have missed a great opportunity. Now, whatever you do, prepare thoroughly.", "E você poderia ter perdido uma grande oportunidade. Agora, faça o que fizer, prepare-se bem.", "Y podrías haber perdido una gran oportunidad. Ahora, hagas lo que hagas, prepárate a fondo."],
  ["Tomás", "If I get it, I'll have to leave Navarra for two years. I'm already having second thoughts.", "Se eu conseguir, vou ter que deixar Navarra por dois anos. Já estou tendo dúvidas.", "Si me la dan, tendré que dejar Navarra dos años. Ya me lo estoy repensando."],
  ["Ms Okafor", "We'll cross that bridge when we come to it. First, the interview.", "Vamos resolver isso quando chegar a hora. Primeiro, a entrevista.", "Ya cruzaremos ese puente cuando lleguemos. Primero, la entrevista."],
  ["Tomás", "You're right. I'll take my notes on the plane in case I have time to revise.", "A senhora tem razão. Vou levar as minhas anotações no avião caso eu tenha tempo de revisar.", "Tienes razón. Me llevaré los apuntes al avión por si tengo tiempo de repasar."],
  ["Ms Okafor", "And make sure you sleep well the night before. That might make all the difference.", "E garanta que você durma bem na noite anterior. Isso pode fazer toda a diferença.", "Y asegúrate de dormir bien la noche anterior. Eso puede marcar la diferencia."],
 ],
 cena2=[
  ["Leire", "So, after all that, will you accept if they offer it?", "Então, depois de tudo isso, você vai aceitar se oferecerem?", "Entonces, después de todo, ¿aceptarás si te la ofrecen?"],
  ["Tomás", "I've weighed up the pros and cons. It's a calculated risk: I can keep my flat and come back in the holidays.", "Pesei os prós e os contras. É um risco calculado: posso manter o meu apartamento e voltar nas férias.", "He sopesado los pros y los contras. Es un riesgo calculado: puedo conservar mi piso y volver en vacaciones."],
  ["Leire", "And if it backfires?", "E se der errado?", "¿Y si sale mal?"],
  ["Tomás", "Then I'll come home with a lot of experience. The downside is small; the upside is huge. It's a no-brainer!", "Então volto para casa com muita experiência. O lado ruim é pequeno; o lado bom é enorme. É uma decisão óbvia!", "Entonces volveré a casa con mucha experiencia. Lo malo es poco; lo bueno, enorme. ¡Está clarísimo!"],
 ],
 voc=[
  ["interview", "entrevista", "entrevista", "a formal meeting to assess a candidate"],
  ["a fair chance", "uma boa chance", "bastantes posibilidades", "a reasonable possibility"],
  ["a long shot", "uma aposta difícil", "algo muy difícil", "something unlikely to succeed"],
  ["it wasn't worth trying", "não valia a pena tentar", "no merecía la pena intentarlo", "it was not a good idea to try"],
  ["you could have missed", "você poderia ter perdido", "podrías haber perdido", "an unrealised past possibility"],
  ["prepare thoroughly", "preparar-se bem", "prepararse a fondo", "prepare very carefully"],
  ["have second thoughts", "ter dúvidas", "repensárselo", "doubt a decision"],
  ["cross that bridge when we come to it", "resolver quando chegar a hora", "cruzar ese puente cuando lleguemos", "deal with it later"],
  ["in case", "caso", "por si", "as a precaution"],
  ["make all the difference", "fazer toda a diferença", "marcar la diferencia", "be very important"],
  ["weigh up the pros and cons", "pesar os prós e os contras", "sopesar los pros y los contras", "consider advantages and disadvantages"],
  ["calculated risk", "risco calculado", "riesgo calculado", "a risk taken after careful thought"],
  ["backfire", "sair pela culatra", "salir mal", "have the opposite effect"],
  ["upside / downside", "lado bom / lado ruim", "lo bueno / lo malo", "advantage / disadvantage"],
  ["a no-brainer", "uma decisão óbvia", "algo clarísimo", "an easy decision"],
  ["holidays", "férias", "vacaciones", "time off work or study"],
 ],
 gram=dict(
  pt="<b>Probabilidade e passado irreal</b><br>• <i>a fair chance · a long shot · You could have missed a great opportunity.</i>" + HR +
     "<b>Decidir e avisar</b><br>• <i>weigh up the pros and cons · have second thoughts · cross that bridge… · a no-brainer</i><br>• <i>Whatever you do, … · Make sure you… · It wasn't worth trying.</i>" + HR +
     "<b>Precaução</b><br>• <i>I'll take my notes in case I have time to revise.</i>" + HR +
     "<b>Risco</b><br>• <i>a calculated risk · backfire · the downside is small; the upside is huge</i><br>• <i>such… that</i>: <i>It was such a long shot that…</i>",
  es="<b>Probabilidad y pasado irreal</b><br>• <i>a fair chance · a long shot · You could have missed a great opportunity.</i>" + HR +
     "<b>Decidir y advertir</b><br>• <i>weigh up the pros and cons · have second thoughts · cross that bridge… · a no-brainer</i><br>• <i>Whatever you do, … · Make sure you… · It wasn't worth trying.</i>" + HR +
     "<b>Precaución</b><br>• <i>I'll take my notes in case I have time to revise.</i>" + HR +
     "<b>Riesgo</b><br>• <i>a calculated risk · backfire · the downside is small; the upside is huge</i><br>• <i>such… that</i>: <i>It was such a long shot that…</i>",
  en="<i>a fair chance · a long shot · You could have missed…</i>" + HR +
     "<i>weigh up · second thoughts · cross that bridge · a no-brainer · Whatever you do · Make sure you</i>" + HR +
     "<i>in case I have time</i>" + HR +
     "<i>a calculated risk · backfire · upside / downside · such a long shot that</i>",
 ),
 leitura=dict(
  tit="Tomás's blog: \"Why I almost didn't apply\"",
  texto="Three months ago, I came very close to not applying for the research scholarship that, as of this week, I have been offered. The application asked for a project proposal, two references and an essay. With more than four hundred candidates for six places, I told myself that the odds were stacked against me and that it simply wasn't worth the effort.\nLooking back, I can see that my reasoning was full of the biases I had been studying in my English classes. I fell prey to a kind of pessimism bias, assuming that other applicants were all better qualified than me. I also focused on the relative numbers — four hundred to six — without thinking about the absolute picture: many of those applicants, as it turned out, had applied to dozens of programmes without much preparation.\nIt was my teacher who changed my mind. Instead of telling me that I would definitely succeed, she helped me assess my chances realistically. Chances were, she said, that few candidates would have published research, and I had. If I didn't apply, the downside was certain: I would never know. If I did, the worst that could happen was a polite rejection email.\nSo I applied. I prepared thoroughly, took my notes on the plane in case I had time to revise, and, on my teacher's advice, made sure I slept well before the interview. It went better than I could have hoped.\nWhatever happens next, I've learned something valuable. Decisions are rarely as risky as fear makes them feel, and the opportunities we miss are often more costly than the mistakes we make. If you're sitting on the fence about an application, a move or a new project, my advice is simple: weigh up the evidence, limit the downside — and then take the leap.",
  perguntas=[
   ["What did the application ask for?", "a project proposal, two references and an essay", ["a project proposal, two references and an essay", "only a CV", "a video"]],
   ["What bias did Tomás fall prey to?", "a kind of pessimism bias", ["a kind of pessimism bias", "the sunk cost fallacy", "herd behaviour"]],
   ["What was true about many of the other applicants?", "They applied to dozens of programmes without much preparation.", ["They applied to dozens of programmes without much preparation.", "They had all published research.", "They were all professors."]],
   ["What did his teacher help him do?", "assess his chances realistically", ["assess his chances realistically", "write his essay for him", "avoid the interview"]],
   ["What is Tomás's final advice?", "weigh up the evidence, limit the downside and take the leap", ["weigh up the evidence, limit the downside and take the leap", "never take risks", "always follow your gut"]],
  ],
  glossario=[["as of", "a partir de", "a partir de", "from a particular time"], ["proposal", "proposta", "propuesta", "a formal plan"], ["pessimism", "pessimismo", "pesimismo", "expecting bad results"], ["rejection", "rejeição, recusa", "rechazo", "a refusal"], ["take the leap", "dar o salto", "dar el salto", "do something bold"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um post de blog (cerca de 150 palavras) sobre uma decisão arriscada que você tomou ou quase não tomou. Use pelo menos dez estruturas diferentes da unidade: probabilidade, passado irreal, vocabulário de risco, expressões de decisão, in case / unless, vieses e conselhos.",
   es="Escribe una entrada de blog (unas 150 palabras) sobre una decisión arriesgada que tomaste o que casi no tomas. Usa al menos diez estructuras distintas de la unidad: probabilidad, pasado irreal, vocabulario del riesgo, expresiones para decidir, in case / unless, sesgos y consejos.",
   en="Write a blog post (about 150 words) about a risky decision you took or almost didn't take. Use at least ten different structures from the unit: probability, unrealised past, risk vocabulary, decision idioms, in case / unless, biases and advice."),
  min=140, usar=["the odds were", "a long shot", "could have", "weighed up", "calculated risk", "in case", "paid off", "fell prey to", "sitting on the fence", "Whatever you do"],
  modelo="Last year I almost turned down the chance to give a talk at a technology conference in Madrid. There were famous speakers on the programme, and the odds were that nobody would come to listen to an unknown student. It seemed like a long shot.\nI also fell prey to optimism's opposite: I imagined every possible disaster, from forgetting my words to the projector failing.\nIn the end, I weighed up the pros and cons. The downside was a few embarrassing minutes; the upside could be new contacts and valuable experience. It was a calculated risk.\nI practised every evening, printed my slides in case the technology failed, and arrived early.\nThe gamble paid off. Forty people attended, and two companies contacted me afterwards. I could have missed all of that because of fear.\nSo, if you're sitting on the fence about a similar opportunity, my advice is this: whatever you do, don't let fear make the decision for you.",
  dicas=dict(pt="Last year I almost turned down… · …the odds were that… It seemed like a long shot · I also fell prey to… · In the end, I weighed up the pros and cons. The downside was…; the upside… It was a calculated risk · I…, … in case… · The gamble paid off… I could have missed… · So, if you're sitting on the fence about…, my advice is this: whatever you do, …", es="Last year I almost turned down… · …the odds were that… It seemed like a long shot · I also fell prey to… · In the end, I weighed up the pros and cons. The downside was…; the upside… It was a calculated risk · I…, … in case… · The gamble paid off… I could have missed… · So, if you're sitting on the fence about…, my advice is this: whatever you do, …", en="Last year I almost turned down… · …the odds were that… It seemed like a long shot · I also fell prey to… · In the end, I weighed up the pros and cons. The downside was…; the upside… It was a calculated risk · I…, … in case… · The gamble paid off… I could have missed… · So, if you're sitting on the fence about…, my advice is this: whatever you do, …"),
 ),
 ex=[
  ["I've got an ___ for the Edinburgh scholarship!", "interview", ["interview", "interval", "internet"]],
  ["I told you there was a ___ chance.", "fair", ["fair", "fare", "fear"]],
  ["I thought it was such a long ___.", "shot", ["shot", "short", "shut"]],
  ["…that it wasn't worth ___.", "trying", ["trying", "to try", "try"]],
  ["You could have ___ a great opportunity.", "missed", ["missed", "miss", "missing"]],
  ["Whatever you do, prepare ___.", "thoroughly", ["thoroughly", "through", "thorough of"]],
  ["I'm already having second ___.", "thoughts", ["thoughts", "thought of", "thinks"]],
  ["Ms Okafor told Tomás they would cross that ___ when they came to it.", "bridge", ["bridge", "bride", "ridge"]],
  ["I'll take my notes ___ I have time to revise.", "in case", ["in case", "unless", "otherwise"]],
  ["Make ___ you sleep well the night before.", "sure", ["sure", "certain of", "safe"]],
  ["That might make all the ___.", "difference", ["difference", "different", "deference"]],
  ["I've weighed ___ the pros and cons.", "up", ["up", "out", "in"]],
 ],
 ex2=[
  ["It's a ___ risk.", "calculated", ["calculated", "calculating", "calculation"]],
  ["And if it ___?", "backfires", ["backfires", "backs off", "fires back"]],
  ["The downside is small; the ___ is huge.", "upside", ["upside", "upset", "upstairs"]],
  ["It's a no-___!", "brainer", ["brainer", "brain", "brainy"]],
  ["Tomás fell ___ to pessimism.", "prey", ["prey", "pray", "pry"]],
  ["The worst that could happen was a polite ___ email.", "rejection", ["rejection", "reflection", "injection"]],
  ["Weigh up the evidence and then take the ___.", "leap", ["leap", "leaf", "lap"]],
  ["Leire was sitting on the ___ about the job.", "fence", ["fence", "face", "fan"]],
 ],
 falar=[
  ["I've got an interview for the Edinburgh scholarship!", "Consegui uma entrevista para a bolsa de Edimburgo!", "¡Me han dado una entrevista para la beca de Edimburgo!"],
  ["I told you there was a fair chance.", "Eu disse que havia uma boa chance.", "Te dije que tenías bastantes posibilidades."],
  ["I thought it was such a long shot that it wasn't worth trying.", "Achei que era uma aposta tão difícil que não valia a pena tentar.", "Creía que era tan difícil que no merecía la pena intentarlo."],
  ["You could have missed a great opportunity.", "Você poderia ter perdido uma grande oportunidade.", "Podrías haber perdido una gran oportunidad."],
  ["Whatever you do, prepare thoroughly.", "Faça o que fizer, prepare-se bem.", "Hagas lo que hagas, prepárate a fondo."],
  ["I'll take my notes on the plane in case I have time to revise.", "Vou levar as minhas anotações no avião caso eu tenha tempo de revisar.", "Me llevaré los apuntes al avión por si tengo tiempo de repasar."],
  ["Make sure you sleep well the night before.", "Garanta que você durma bem na noite anterior.", "Asegúrate de dormir bien la noche anterior."],
  ["I've weighed up the pros and cons.", "Pesei os prós e os contras.", "He sopesado los pros y los contras."],
  ["The downside is small; the upside is huge.", "O lado ruim é pequeno; o lado bom é enorme.", "Lo malo es poco; lo bueno, enorme."],
  ["It's a no-brainer!", "É uma decisão óbvia!", "¡Está clarísimo!"],
 ],
 trans=[
  ["neg", "Tomás missed the opportunity.", ["Tomás didn't miss the opportunity.", "Tomás did not miss the opportunity."]],
  ["perg", "Tomás got an interview.", ["Did Tomás get an interview?"]],
  ["sujeito", "Tomás is having second thoughts.", ["Tomás and his sister are having second thoughts."], "Tomás and his sister"],
  ["corrigir", "It was such long shot that I almost didn't apply.", ["It was such a long shot that I almost didn't apply."]],
  ["corrigir", "You could have miss a great opportunity.", ["You could have missed a great opportunity."]],
  ["corrigir", "I'll take my notes in case I will have time.", ["I'll take my notes in case I have time."]],
  ["corrigir", "The upside is small; the downside is huge. (good decision)", ["The downside is small; the upside is huge."]],
  ["completar", "(…a bolsa de Edimburgo) …the Edinburgh ___", ["scholarship"]],
  ["completar", "(…a entrevista de amanhã) …tomorrow's ___", ["interview"]],
  ["completar", "(…o post de Tomás) …Tomás's blog ___", ["post"]],
 ],
))

ES = {
 "…a manchete assustadora": "…el titular alarmante",
 "…a pesquisa de opinião": "…la encuesta de opinión",
 "…um fator de risco": "…un factor de riesgo",
 "…o carro velho de Patxi": "…el coche viejo de Patxi",
 "…o conserto de oitocentos euros": "…la reparación de ochocientos euros",
 "…o viés de confirmação": "…el sesgo de confirmación",
 "…o apartamento em Barcelona": "…el piso en Barcelona",
 "…um golpe clássico": "…una estafa clásica",
 "…o recibo do depósito": "…el recibo de la fianza",
 "…o ensaio discursivo": "…el ensayo discursivo",
 "…os jovens motoristas": "…los conductores jóvenes",
 "…os riscos físicos": "…los riesgos físicos",
 "…a bolsa de Edimburgo": "…la beca de Edimburgo",
 "…a entrevista de amanhã": "…la entrevista de mañana",
 "…o post de Tomás": "…la entrada del blog de Tomás",
}

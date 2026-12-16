# Evans Languages — inglês v2 · B1 · Unidade 77 "Dinheiro e consumo" · lições 761–765
L = []
HR = '<hr class="gram-sep">'

L.append(dict(
 id=761, tit="I'd like a refund, please", pt="Devoluções na loja: refund, exchange, receipt, faulty, It doesn't fit, I'm afraid…", es="Devoluciones en la tienda: refund, exchange, receipt, faulty, It doesn't fit, I'm afraid…", en="Returning things in a shop: refund, exchange, receipt, faulty, It doesn't fit, I'm afraid…",
 cenas=[dict(pt="No balcão de devoluções", es="En el mostrador de devoluciones", en="At the returns desk"), dict(pt="A camisa errada", es="La camisa equivocada", en="The wrong shirt")],
 dlg=[
  ["Assistant", "Good morning. Can I help you?", "Bom dia. Posso ajudar?", "Buenos días. ¿En qué puedo ayudarle?"],
  ["Tom", "Yes, I bought these headphones here last week, but they're faulty. The left side doesn't work.", "Sim, comprei estes fones aqui semana passada, mas estão com defeito. O lado esquerdo não funciona.", "Sí, compré estos auriculares aquí la semana pasada, pero están defectuosos. El lado izquierdo no funciona."],
  ["Assistant", "I'm sorry about that. Have you got the receipt?", "Sinto muito. Está com a nota fiscal?", "Lo siento mucho. ¿Tiene el tique de compra?"],
  ["Tom", "Yes, here it is. I'd like a refund, please.", "Sim, aqui está. Gostaria de um reembolso, por favor.", "Sí, aquí lo tiene. Quería que me devolvieran el dinero, por favor."],
  ["Assistant", "Of course. Or would you prefer to exchange them for a new pair?", "Claro. Ou prefere trocar por um par novo?", "Por supuesto. ¿O prefiere cambiarlos por otros nuevos?"],
  ["Tom", "No, thanks. I'd rather have my money back.", "Não, obrigado. Prefiro o meu dinheiro de volta.", "No, gracias. Prefiero que me devuelvan el dinero."],
  ["Assistant", "No problem. The money will go back onto your card in three to five days.", "Sem problema. O dinheiro vai voltar para o seu cartão em três a cinco dias.", "No hay problema. El dinero volverá a su tarjeta en un plazo de tres a cinco días."],
  ["Tom", "Great. Thanks for your help.", "Ótimo. Obrigado pela ajuda.", "Estupendo. Gracias por su ayuda."],
 ],
 cena2=[
  ["Ana", "Hi. My aunt gave me this shirt, but it doesn't fit. It's too tight.", "Oi. A minha tia me deu esta camisa, mas não serve. Está apertada demais.", "Hola. Mi tía me regaló esta camisa, pero no me queda bien. Me está demasiado estrecha."],
  ["Assistant", "Have you got a gift receipt?", "Você tem a nota de presente?", "¿Tiene el tique regalo?"],
  ["Ana", "I'm afraid not. Can I still change it for a bigger size?", "Infelizmente não. Ainda posso trocar por um tamanho maior?", "Me temo que no. ¿Puedo cambiarla de todos modos por una talla más grande?"],
  ["Assistant", "Yes, but without a receipt we can only give you a credit note, not cash.", "Pode, mas sem nota só podemos dar um vale-compra, não dinheiro.", "Sí, pero sin tique solo podemos darle un vale, no dinero en efectivo."],
 ],
 voc=[
  ["assistant", "atendente, vendedor", "dependiente", "a person who serves in a shop"],
  ["headphones", "fones de ouvido", "auriculares", "you wear them to listen to music"],
  ["faulty", "com defeito", "defectuoso", "not working properly"],
  ["receipt", "nota fiscal, recibo", "tique, recibo", "a paper that shows you paid"],
  ["refund", "reembolso", "reembolso", "money given back"],
  ["exchange", "trocar", "cambiar", "give one thing and get another"],
  ["a new pair", "um par novo", "unos nuevos", "two things used together, new"],
  ["I'd rather…", "Prefiro…", "Prefiero…", "I would prefer…"],
  ["get your money back", "receber o dinheiro de volta", "recuperar el dinero", "be given back what you paid"],
  ["go back onto your card", "voltar para o cartão", "volver a la tarjeta", "return to your bank card"],
  ["fit", "servir (roupa)", "quedar bien (talla)", "be the right size"],
  ["tight", "apertado", "estrecho", "too small for your body"],
  ["gift receipt", "nota de presente", "tique regalo", "a receipt without the price, for presents"],
  ["I'm afraid not.", "Infelizmente não.", "Me temo que no.", "polite way to say no"],
  ["size", "tamanho", "talla", "how big clothes are"],
  ["credit note", "vale-compra", "vale", "a paper you can use to buy something in the same shop"],
 ],
 gram=dict(
  pt="<b>Explicar o problema</b><br>• <i>It's <b>faulty</b>. · It <b>doesn't work</b>. · It's <b>broken</b>. · It's <b>damaged</b>.</i><br>• Roupa: <i>It <b>doesn't fit</b>. · It's too tight / too big. · It doesn't suit me.</i><br>• <i><b>fit</b></i> = tamanho · <i><b>suit</b></i> = combina com você" + HR +
     "<b>Pedir o que quer</b><br>• <i>I'd like a <b>refund</b>, please. · Can I <b>exchange</b> it <b>for</b> a bigger size?</i><br>• <i>I'd rather have my money back.</i> (<i>I'd rather</i> + verbo sem <i>to</i>)<br>• <i>Could I speak to the manager, please?</i>" + HR +
     "<b>Respostas do atendente</b><br>• <i>Have you got the receipt? · Would you prefer a refund or an exchange?</i><br>• <i>I'm afraid we can only give you a credit note.</i> (<i>I'm afraid</i> = infelizmente, educado)" + HR +
     "<b>Cuidado</b><br>• ✘ <i>change it to a bigger size</i> → ✔ <i>change / exchange it <b>for</b></i><br>• ✘ <i>I'd rather to have</i> → ✔ <i>I'd rather have</i><br>• ✘ <i>The shirt doesn't serve</i> → ✔ <i>doesn't fit</i>",
  es="<b>Explicar el problema</b><br>• <i>It's <b>faulty</b>. · It <b>doesn't work</b>. · It's <b>broken</b>. · It's <b>damaged</b>.</i><br>• Ropa: <i>It <b>doesn't fit</b>. · It's too tight / too big. · It doesn't suit me.</i><br>• <i><b>fit</b></i> = talla · <i><b>suit</b></i> = te favorece" + HR +
     "<b>Pedir lo que quieres</b><br>• <i>I'd like a <b>refund</b>, please. · Can I <b>exchange</b> it <b>for</b> a bigger size?</i><br>• <i>I'd rather have my money back.</i> (<i>I'd rather</i> + verbo sin <i>to</i>)<br>• <i>Could I speak to the manager, please?</i>" + HR +
     "<b>Respuestas del dependiente</b><br>• <i>Have you got the receipt? · Would you prefer a refund or an exchange?</i><br>• <i>I'm afraid we can only give you a credit note.</i> (<i>I'm afraid</i> = me temo, educado)" + HR +
     "<b>¡Ojo!</b><br>• ✘ <i>change it to a bigger size</i> → ✔ <i>change / exchange it <b>for</b></i><br>• ✘ <i>I'd rather to have</i> → ✔ <i>I'd rather have</i><br>• ✘ <i>The shirt doesn't serve</i> → ✔ <i>doesn't fit</i>",
  en="<i>faulty · doesn't work · broken · doesn't fit × doesn't suit</i>" + HR +
     "<i>I'd like a refund · exchange it for · I'd rather have</i>" + HR +
     "<i>Have you got the receipt? · I'm afraid… · credit note</i>" + HR +
     "✘ <i>change it to</i> · ✘ <i>I'd rather to</i> · ✘ <i>doesn't serve</i>",
 ),
 leitura=dict(
  tit="Know your rights when you shop",
  texto="Have you ever bought something that broke after a few days? Or ordered clothes online that didn't fit? Many shoppers don't know their rights, and as a result they lose money. Here are the basics for shoppers in the UK and the EU.\nIf a product is faulty, you have strong rights. In the UK, if you return it within 30 days, the shop must give you a full refund. After 30 days, the shop can offer to repair or replace it first. In the EU, you have a legal guarantee of at least two years on most products, so if your new washing machine stops working after eighteen months, the seller still has to deal with the problem.\nBut what if there's nothing wrong with the product — you simply don't like it, or it doesn't fit? In a physical shop, you don't have an automatic right to a refund. Many shops offer one anyway, but it's their policy, not the law. That's why it's important to check the returns policy before you buy, especially in the sales.\nOnline shopping is different. When you buy something online, you normally have fourteen days to change your mind and send it back, even if it isn't faulty. This is because you couldn't see or try the product before you bought it. However, you may have to pay for the return postage.\nWhatever you buy, always keep your receipt or order confirmation. And if a shop refuses to help when you know you're right, stay calm, ask to speak to the manager and, if necessary, contact a consumer organisation.",
  perguntas=[
   ["In the UK, what must a shop do if you return a faulty product within 30 days?", "give you a full refund", ["give you a full refund", "repair it", "nothing"]],
   ["How long is the legal guarantee in the EU?", "at least two years", ["at least two years", "30 days", "six months"]],
   ["Do you have an automatic right to a refund in a physical shop if you just don't like the product?", "No, it depends on the shop's policy.", ["No, it depends on the shop's policy.", "Yes, always.", "Only in the sales."]],
   ["How long do you normally have to change your mind about an online purchase?", "fourteen days", ["fourteen days", "two years", "one day"]],
   ["What should you always keep?", "your receipt or order confirmation", ["your receipt or order confirmation", "the shop assistant's phone number", "the bag"]],
  ],
  glossario=[["rights", "direitos", "derechos", "what the law says you can have"], ["replace", "substituir", "sustituir", "give a new one instead"], ["guarantee", "garantia", "garantía", "a promise that a product will work"], ["policy", "política, regra", "política", "a rule a company follows"], ["postage", "frete, postagem", "gastos de envío", "the cost of sending something by post"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva o diálogo (cerca de 100 palavras) entre você e um atendente ao devolver um produto com defeito ou uma roupa que não serve. Use faulty ou doesn't fit, receipt, refund ou exchange… for, I'd rather e I'm afraid.",
   es="Escribe el diálogo (unas 100 palabras) entre tú y un dependiente al devolver un producto defectuoso o una prenda que no te queda bien. Usa faulty o doesn't fit, receipt, refund o exchange… for, I'd rather e I'm afraid.",
   en="Write the dialogue (about 100 words) between you and a shop assistant when you return a faulty product or clothes that don't fit. Use faulty or doesn't fit, receipt, refund or exchange… for, I'd rather and I'm afraid."),
  min=90, usar=["faulty", "receipt", "refund", "exchange", "I'd rather", "I'm afraid"],
  modelo="Assistant: Hello, can I help you?\nMe: Yes, please. I bought this kettle here on Saturday, but it's faulty. It turns itself off after a few seconds.\nAssistant: Oh dear, I'm sorry. Have you got the receipt?\nMe: Yes, it's here, with the box.\nAssistant: Thank you. Would you like to exchange it for a new one?\nMe: I'd rather have a refund, if possible. I think I'll buy a different model.\nAssistant: That's fine. I'm afraid the refund will take a few days to reach your account.\nMe: No problem. Thanks very much.",
  dicas=dict(pt="Assistant: Hello, can I help you? · Me: I bought this… here on…, but it's faulty. It… · Assistant: Have you got the receipt? · Me: Yes,… · Assistant: Would you like to exchange it for…? · Me: I'd rather have a refund, if possible · Assistant: I'm afraid… · Me: No problem. Thanks…", es="Assistant: Hello, can I help you? · Me: I bought this… here on…, but it's faulty. It… · Assistant: Have you got the receipt? · Me: Yes,… · Assistant: Would you like to exchange it for…? · Me: I'd rather have a refund, if possible · Assistant: I'm afraid… · Me: No problem. Thanks…", en="Assistant: Hello, can I help you? · Me: I bought this… here on…, but it's faulty. It… · Assistant: Have you got the receipt? · Me: Yes,… · Assistant: Would you like to exchange it for…? · Me: I'd rather have a refund, if possible · Assistant: I'm afraid… · Me: No problem. Thanks…"),
 ),
 ex=[
  ["I bought these ___ here last week.", "headphones", ["headphones", "headlines", "headaches"]],
  ["… but they're ___. The left side doesn't work.", "faulty", ["faulty", "fault", "failing of"]],
  ["Do you still have the ___ for the headphones?", "receipt", ["receipt", "recipe", "reception"]],
  ["I'd like a ___, please.", "refund", ["refund", "refill", "return of"]],
  ["Would you prefer to ___ them for a new pair?", "exchange", ["exchange", "change to", "excuse"]],
  ["I'd ___ have my money back.", "rather", ["rather", "prefer", "better"]],
  ["The money will go back ___ your card.", "onto", ["onto", "into of", "at"]],
  ["My aunt gave me this shirt, but it doesn't ___.", "fit", ["fit", "suit of", "serve"]],
  ["It's too ___.", "tight", ["tight", "tide", "night"]],
  ["Have you got a ___ receipt?", "gift", ["gift", "present of", "give"]],
  ["Can I still change it for a bigger ___?", "size", ["size", "seize", "side"]],
  ["We can only give you a ___ note, not cash.", "credit", ["credit", "credible", "cash"]],
 ],
 ex2=[
  ["That colour doesn't ___ you. Try the blue one.", "suit", ["suit", "fit", "match of"]],
  ["Could I exchange this jumper ___ a smaller one?", "for", ["for", "to", "by"]],
  ["___ we don't accept returns without a receipt.", "I'm afraid", ["I'm afraid", "I'm scared", "I fear of"]],
  ["The screen arrived ___. It had a crack in it.", "damaged", ["damaged", "damage", "damaging"]],
  ["I'd rather ___ by card, if that's OK.", "pay", ["pay", "to pay", "paying"]],
  ["Could I speak to the ___, please?", "manager", ["manager", "management", "manage"]],
  ["Keep the ___ in case you need to return it.", "receipt", ["receipt", "recipe", "receiver"]],
  ["They gave me a full ___ without any questions.", "refund", ["refund", "fund", "refuse"]],
 ],
 falar=[
  ["I bought these headphones here last week, but they're faulty.", "Comprei estes fones aqui semana passada, mas estão com defeito.", "Compré estos auriculares aquí la semana pasada, pero están defectuosos."],
  ["The left side doesn't work.", "O lado esquerdo não funciona.", "El lado izquierdo no funciona."],
  ["I'm sorry about that. Have you got the receipt?", "Sinto muito. Está com a nota fiscal?", "Lo siento mucho. ¿Tiene el tique de compra?"],
  ["Yes, here it is. I'd like a refund, please.", "Sim, aqui está. Gostaria de um reembolso, por favor.", "Sí, aquí lo tiene. Quería que me devolvieran el dinero, por favor."],
  ["Or would you prefer to exchange them for a new pair?", "Ou prefere trocar por um par novo?", "¿O prefiere cambiarlos por otros nuevos?"],
  ["No, thanks. I'd rather have my money back.", "Não, obrigado. Prefiro o meu dinheiro de volta.", "No, gracias. Prefiero que me devuelvan el dinero."],
  ["The money will go back onto your card in three to five days.", "O dinheiro vai voltar para o seu cartão em três a cinco dias.", "El dinero volverá a su tarjeta en un plazo de tres a cinco días."],
  ["My aunt gave me this shirt, but it doesn't fit. It's too tight.", "A minha tia me deu esta camisa, mas não serve. Está apertada demais.", "Mi tía me regaló esta camisa, pero no me queda bien. Me está demasiado estrecha."],
  ["I'm afraid not. Can I still change it for a bigger size?", "Infelizmente não. Ainda posso trocar por um tamanho maior?", "Me temo que no. ¿Puedo cambiarla de todos modos por una talla más grande?"],
  ["Without a receipt we can only give you a credit note, not cash.", "Sem nota só podemos dar um vale-compra, não dinheiro.", "Sin tique solo podemos darle un vale, no dinero en efectivo."],
 ],
 trans=[
  ["neg", "The headphones work.", ["The headphones don't work.", "The headphones do not work."]],
  ["perg", "You've got the receipt.", ["Have you got the receipt?"]],
  ["sujeito", "I'd like a refund, please.", ["She'd like a refund, please.", "She would like a refund, please."], "She"],
  ["corrigir", "This shirt doesn't serve me. It's too tight.", ["This shirt doesn't fit me. It's too tight."]],
  ["corrigir", "Can I change it to a bigger size?", ["Can I change it for a bigger size?", "Can I exchange it for a bigger size?"]],
  ["corrigir", "I'd rather to have my money back.", ["I'd rather have my money back."]],
  ["corrigir", "These headphones are faulted.", ["These headphones are faulty."]],
  ["completar", "(Gostaria de um reembolso.) I'd like a ___.", ["refund"]],
  ["completar", "(Está com a nota fiscal?) Have you got the ___?", ["receipt"]],
  ["completar", "(Prefiro o meu dinheiro de volta.) I'd ___ have my money back.", ["rather"]],
 ],
))

L.append(dict(
 id=762, tit="Can you lend me twenty euros?", pt="Verbos de dinheiro: lend / borrow, owe, afford, spend on, waste on, save, pay for, cost", es="Verbos de dinero: lend / borrow, owe, afford, spend on, waste on, save, pay for, cost", en="Money verbs: lend / borrow, owe, afford, spend on, waste on, save, pay for, cost",
 cenas=[dict(pt="O empréstimo entre irmãos", es="El préstamo entre hermanos", en="A loan between brothers"), dict(pt="Para onde foi o dinheiro?", es="¿Adónde fue el dinero?", en="Where did the money go?")],
 dlg=[
  ["Josh", "Dan, could you lend me twenty euros until Friday?", "Dan, você poderia me emprestar vinte euros até sexta?", "Dan, ¿me podrías prestar veinte euros hasta el viernes?"],
  ["Dan", "Again? You already owe me fifty from last month!", "De novo? Você já me deve cinquenta do mês passado!", "¿Otra vez? ¡Ya me debes cincuenta del mes pasado!"],
  ["Josh", "I know, I know. I'll pay you back everything on Friday, I promise.", "Eu sei, eu sei. Te devolvo tudo na sexta, prometo.", "Lo sé, lo sé. Te lo devuelvo todo el viernes, te lo prometo."],
  ["Dan", "Why do you always need to borrow money?", "Por que você sempre precisa pegar dinheiro emprestado?", "¿Por qué siempre necesitas que te presten dinero?"],
  ["Josh", "Well, my new phone cost a lot, and I've spent a fortune on concert tickets.", "Bom, o meu celular novo custou caro, e gastei uma fortuna com ingressos de shows.", "Bueno, mi móvil nuevo me costó mucho y me he gastado una fortuna en entradas de conciertos."],
  ["Dan", "You can't afford all that on a part-time salary.", "Você não tem condições de pagar tudo isso com um salário de meio período.", "No te puedes permitir todo eso con un sueldo de media jornada."],
  ["Josh", "You're right. I should start saving.", "Você tem razão. Eu deveria começar a economizar.", "Tienes razón. Debería empezar a ahorrar."],
  ["Dan", "OK, here's twenty. But this is the last time!", "Tá, aqui estão vinte. Mas é a última vez!", "Vale, aquí tienes veinte. ¡Pero es la última vez!"],
 ],
 cena2=[
  ["Josh", "I can't believe it. I've wasted so much money on things I never use.", "Não acredito. Desperdicei muito dinheiro com coisas que nunca uso.", "No me lo puedo creer. He malgastado muchísimo dinero en cosas que nunca uso."],
  ["Dan", "Like what?", "Tipo o quê?", "¿Como qué?"],
  ["Josh", "Three gym memberships, two streaming apps and a coffee machine!", "Três planos de academia, dois aplicativos de streaming e uma máquina de café!", "¡Tres cuotas de gimnasio, dos apps de streaming y una cafetera!"],
  ["Dan", "Cancel them today. You'll save at least sixty euros a month.", "Cancele hoje. Você vai economizar pelo menos sessenta euros por mês.", "Cancélalas hoy. Te ahorrarás al menos sesenta euros al mes."],
 ],
 voc=[
  ["lend (lent)", "emprestar (dar)", "prestar", "give money that must be returned"],
  ["until Friday", "até sexta", "hasta el viernes", "up to Friday"],
  ["owe", "dever", "deber", "need to pay back"],
  ["pay back", "devolver (dinheiro)", "devolver", "return borrowed money"],
  ["I promise.", "Prometo.", "Te lo prometo.", "I really will"],
  ["borrow", "pegar emprestado", "pedir prestado", "take money that you must return"],
  ["cost (cost)", "custar", "costar", "have a price of"],
  ["spend on", "gastar com", "gastarse en", "use money for"],
  ["a fortune", "uma fortuna", "una fortuna", "a lot of money"],
  ["afford", "ter condições de pagar", "permitirse", "have enough money for"],
  ["salary", "salário", "sueldo", "money you get for working"],
  ["save", "economizar", "ahorrar", "keep money for later"],
  ["the last time", "a última vez", "la última vez", "never again"],
  ["waste on", "desperdiçar com", "malgastar en", "use badly"],
  ["membership", "plano, assinatura", "cuota, suscripción", "paying to belong to a club"],
  ["cancel", "cancelar", "cancelar", "stop something"],
 ],
 gram=dict(
  pt="<b>lend × borrow</b><br>• <b>lend</b> = emprestar (dar): <i>Could you <b>lend me</b> twenty euros?</i><br>• <b>borrow</b> = pegar emprestado: <i>Can I <b>borrow</b> twenty euros <b>from</b> you?</i><br>• ✘ <i>Can you borrow me…?</i> → ✔ <i>Can you lend me…?</i>" + HR +
     "<b>Preposições</b><br>• <i><b>spend</b> money <b>on</b> · <b>waste</b> money <b>on</b> · <b>pay for</b> something · <b>owe</b> someone money · <b>pay</b> someone <b>back</b></i><br>• <i>I've spent a fortune <b>on</b> tickets.</i> · ✘ <i>spent in tickets</i>" + HR +
     "<b>afford</b><br>• <i>I can't <b>afford</b> a new car.</i> · <i>I can't afford <b>to go</b> on holiday.</i><br>• Quase sempre com <i>can / can't / could</i>" + HR +
     "<b>Irregulares</b><br>• <i>lend – lent – lent · spend – spent – spent · cost – cost – cost · pay – paid – paid</i><br>• <i>The phone <b>cost</b> me 600 euros.</i> (passado = presente)",
  es="<b>lend × borrow</b><br>• <b>lend</b> = prestar (dar): <i>Could you <b>lend me</b> twenty euros?</i><br>• <b>borrow</b> = pedir prestado: <i>Can I <b>borrow</b> twenty euros <b>from</b> you?</i><br>• ✘ <i>Can you borrow me…?</i> → ✔ <i>Can you lend me…?</i>" + HR +
     "<b>Preposiciones</b><br>• <i><b>spend</b> money <b>on</b> · <b>waste</b> money <b>on</b> · <b>pay for</b> something · <b>owe</b> someone money · <b>pay</b> someone <b>back</b></i><br>• <i>I've spent a fortune <b>on</b> tickets.</i> · ✘ <i>spent in tickets</i>" + HR +
     "<b>afford</b><br>• <i>I can't <b>afford</b> a new car.</i> · <i>I can't afford <b>to go</b> on holiday.</i><br>• Casi siempre con <i>can / can't / could</i>" + HR +
     "<b>Irregulares</b><br>• <i>lend – lent – lent · spend – spent – spent · cost – cost – cost · pay – paid – paid</i><br>• <i>The phone <b>cost</b> me 600 euros.</i> (pasado = presente)",
  en="<i>lend sb sth</i> × <i>borrow sth from sb</i>" + HR +
     "<i>spend / waste on · pay for · owe sb · pay sb back</i>" + HR +
     "<i>can't afford sth / to do</i>" + HR +
     "<i>lent · spent · cost · paid</i>",
 ),
 leitura=dict(
  tit="Should you lend money to friends?",
  texto="It's a situation most of us have experienced. A friend or family member asks: \"Could you lend me some money? I'll pay you back next week.\" It seems rude to say no. But according to a recent survey, almost half of people who lend money to friends never get all of it back — and around one in five say the loan damaged or even ended the friendship.\nSo what should you do? Financial experts suggest a few simple rules. Firstly, never lend more than you can afford to lose. If losing the money would cause you serious problems, it's better to say no politely. \"I'm sorry, I can't afford it at the moment\" is a perfectly good answer.\nSecondly, be clear from the start. Agree how much you are lending and when it will be paid back. Some people even write it down or send a message, so nobody forgets. It may feel awkward, but it can prevent arguments later.\nThirdly, think about why your friend needs the money. If they need it for an emergency, such as an unexpected bill, helping them can be a kind thing to do. But if they regularly borrow money because they spend too much on clothes or nights out, lending more may not really help them.\nFinally, some people prefer to give rather than lend. If you give a friend a small amount as a gift, there's no debt between you — and no reason to feel uncomfortable if they can't pay it back.\nAs the old saying goes: \"Before borrowing money from a friend, decide which you need more.\"",
  perguntas=[
   ["What percentage of people who lend money to friends never get all of it back?", "almost half", ["almost half", "almost none", "about ten per cent"]],
   ["What is the first rule?", "Never lend more than you can afford to lose.", ["Never lend more than you can afford to lose.", "Always lend money.", "Lend only to family."]],
   ["Why do some people write down the loan?", "so nobody forgets", ["so nobody forgets", "to sell it", "to show the bank"]],
   ["When might lending money not really help?", "when a friend regularly spends too much", ["when a friend regularly spends too much", "when there is an emergency", "when the bill is unexpected"]],
   ["What is the advantage of giving instead of lending?", "There's no debt between you.", ["There's no debt between you.", "It's cheaper.", "Your friend will pay you more."]],
  ],
  glossario=[["loan", "empréstimo", "préstamo", "money that is lent"], ["damage", "prejudicar", "dañar", "harm"], ["awkward", "constrangedor", "incómodo", "embarrassing"], ["unexpected bill", "conta inesperada", "factura inesperada", "a payment you didn't plan for"], ["debt", "dívida", "deuda", "money you owe"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva uma mensagem (cerca de 90 palavras) para um amigo a quem você deve dinheiro: explique por que ainda não pagou, quando vai devolver e o que você vai mudar nos seus gastos. Use owe, borrow ou lend, pay back, spend… on, can't afford e save.",
   es="Escribe un mensaje (unas 90 palabras) a un amigo al que le debes dinero: explica por qué no le has pagado todavía, cuándo se lo devolverás y qué vas a cambiar en tus gastos. Usa owe, borrow o lend, pay back, spend… on, can't afford y save.",
   en="Write a message (about 90 words) to a friend you owe money to: explain why you haven't paid yet, when you'll pay it back and what you'll change about your spending. Use owe, borrow or lend, pay back, spend… on, can't afford and save."),
  min=80, usar=["owe", "lent", "pay you back", "spent", "can't afford", "save"],
  modelo="Hi Marta,\nI'm really sorry — I know I still owe you the hundred euros you lent me in October. I wanted to pay you back last week, but my car broke down and I spent almost everything on the repairs. I can't afford to pay it all right now, but I'll send you fifty euros on Friday and the rest at the end of the month, I promise. I've realised I spend too much on eating out, so I'm going to cook at home and try to save a bit every week.\nThanks for being so patient!\nJoão",
  dicas=dict(pt="Hi…, · I'm really sorry — I know I still owe you… you lent me in… · I wanted to pay you back…, but… and I spent… on… · I can't afford to… right now, but I'll… · I've realised I spend too much on… · I'm going to… and try to save… · Thanks for…!", es="Hi…, · I'm really sorry — I know I still owe you… you lent me in… · I wanted to pay you back…, but… and I spent… on… · I can't afford to… right now, but I'll… · I've realised I spend too much on… · I'm going to… and try to save… · Thanks for…!", en="Hi…, · I'm really sorry — I know I still owe you… you lent me in… · I wanted to pay you back…, but… and I spent… on… · I can't afford to… right now, but I'll… · I've realised I spend too much on… · I'm going to… and try to save… · Thanks for…!"),
 ),
 ex=[
  ["Could you ___ me twenty euros until Friday?", "lend", ["lend", "borrow", "owe"]],
  ["You already ___ me fifty from last month!", "owe", ["owe", "own", "lend"]],
  ["I'll pay you ___ everything on Friday.", "back", ["back", "off", "again of"]],
  ["Why do you always need to ___ money?", "borrow", ["borrow", "lend", "owe"]],
  ["My new phone ___ a lot.", "cost", ["cost", "costed", "costs of"]],
  ["I've spent a fortune ___ concert tickets.", "on", ["on", "in", "for"]],
  ["You can't ___ all that on a part-time salary.", "afford", ["afford", "effort", "offer"]],
  ["I should start ___.", "saving", ["saving", "to saving", "save of"]],
  ["But this is the ___ time!", "last", ["last", "latest", "least"]],
  ["I've ___ so much money on things I never use.", "wasted", ["wasted", "waisted", "west"]],
  ["Three gym ___!", "memberships", ["memberships", "members", "remembers"]],
  ["___ them today.", "Cancel", ["Cancel", "Council", "Cancer"]],
 ],
 ex2=[
  ["Can I ___ your pen for a moment?", "borrow", ["borrow", "lend", "owe"]],
  ["She ___ me her car for the weekend.", "lent", ["lent", "lend", "lended"]],
  ["How much do I ___ you for the tickets?", "owe", ["owe", "own", "lend"]],
  ["Who's going to pay ___ dinner tonight?", "for", ["for", "on", "to"]],
  ["We can't afford ___ on holiday this year.", "to go", ["to go", "going", "go"]],
  ["How much did you ___ on that jacket?", "spend", ["spend", "pay on", "cost"]],
  ["The tickets ___ us 80 euros each.", "cost", ["cost", "paid", "spent"]],
  ["I'm ___ up for a new laptop.", "saving", ["saving", "safe", "saved of"]],
 ],
 falar=[
  ["Could you lend me twenty euros until Friday?", "Você poderia me emprestar vinte euros até sexta?", "¿Me podrías prestar veinte euros hasta el viernes?"],
  ["Again? You already owe me fifty from last month!", "De novo? Você já me deve cinquenta do mês passado!", "¿Otra vez? ¡Ya me debes cincuenta del mes pasado!"],
  ["I'll pay you back everything on Friday, I promise.", "Te devolvo tudo na sexta, prometo.", "Te lo devuelvo todo el viernes, te lo prometo."],
  ["Why do you always need to borrow money?", "Por que você sempre precisa pegar dinheiro emprestado?", "¿Por qué siempre necesitas que te presten dinero?"],
  ["My new phone cost a lot, and I've spent a fortune on concert tickets.", "O meu celular novo custou caro, e gastei uma fortuna com ingressos de shows.", "Mi móvil nuevo me costó mucho y me he gastado una fortuna en entradas de conciertos."],
  ["You can't afford all that on a part-time salary.", "Você não tem condições de pagar tudo isso com um salário de meio período.", "No te puedes permitir todo eso con un sueldo de media jornada."],
  ["You're right. I should start saving.", "Você tem razão. Eu deveria começar a economizar.", "Tienes razón. Debería empezar a ahorrar."],
  ["OK, here's twenty. But this is the last time!", "Tá, aqui estão vinte. Mas é a última vez!", "Vale, aquí tienes veinte. ¡Pero es la última vez!"],
  ["I've wasted so much money on things I never use.", "Desperdicei muito dinheiro com coisas que nunca uso.", "He malgastado muchísimo dinero en cosas que nunca uso."],
  ["Cancel them today. You'll save at least sixty euros a month.", "Cancele hoje. Você vai economizar pelo menos sessenta euros por mês.", "Cancélalas hoy. Te ahorrarás al menos sesenta euros al mes."],
 ],
 trans=[
  ["neg", "I can afford a new car.", ["I can't afford a new car.", "I cannot afford a new car."]],
  ["perg", "You owe me fifty euros.", ["Do you owe me fifty euros?"]],
  ["sujeito", "I've spent a fortune on concert tickets.", ["He's spent a fortune on concert tickets.", "He has spent a fortune on concert tickets."], "He"],
  ["corrigir", "Can you borrow me twenty euros?", ["Can you lend me twenty euros?"]],
  ["corrigir", "I spent a fortune in concert tickets.", ["I spent a fortune on concert tickets."]],
  ["corrigir", "My phone costed 600 euros.", ["My phone cost 600 euros."]],
  ["corrigir", "I can't afford going on holiday.", ["I can't afford to go on holiday."]],
  ["completar", "(Você poderia me emprestar…?) Could you ___ me…?", ["lend"]],
  ["completar", "(Você já me deve cinquenta.) You already ___ me fifty.", ["owe"]],
  ["completar", "(…não tem condições de pagar…) You can't ___ …", ["afford"]],
 ],
))

L.append(dict(
 id=763, tit="I've run out of money again", pt="Phrasal verbs de dinheiro: run out of, save up, put aside, pay off, splash out, take out a loan, get by", es="Phrasal verbs de dinero: run out of, save up, put aside, pay off, splash out, take out a loan, get by", en="Money phrasal verbs: run out of, save up, put aside, pay off, splash out, take out a loan, get by",
 cenas=[dict(pt="Fim do mês", es="Fin de mes", en="The end of the month"), dict(pt="O carro novo", es="El coche nuevo", en="The new car")],
 dlg=[
  ["Lily", "It's only the 20th and I've run out of money again!", "Ainda é dia 20 e o meu dinheiro acabou de novo!", "¡Solo estamos a 20 y ya me he vuelto a quedar sin dinero!"],
  ["Omar", "Again? How do you get by until payday?", "De novo? Como você se vira até o dia do pagamento?", "¿Otra vez? ¿Cómo te las arreglas hasta el día de cobro?"],
  ["Lily", "Pasta and rice, mostly. I splashed out on a new coat last week.", "Macarrão e arroz, basicamente. Gastei muito num casaco novo semana passada.", "Pasta y arroz, sobre todo. La semana pasada me di el capricho de un abrigo nuevo."],
  ["Omar", "Why don't you put some money aside at the start of each month?", "Por que você não separa um dinheiro no começo de cada mês?", "¿Por qué no apartas algo de dinero a principios de cada mes?"],
  ["Lily", "I tried, but I always end up spending it.", "Eu tentei, mas sempre acabo gastando.", "Lo intenté, pero siempre acabo gastándolo."],
  ["Omar", "Open a separate savings account. Then you won't see it.", "Abra uma conta poupança separada. Aí você não vai ver o dinheiro.", "Abre una cuenta de ahorro aparte. Así no lo verás."],
  ["Lily", "Good idea. I'm saving up for a trip to Japan next year.", "Boa ideia. Estou juntando dinheiro para uma viagem ao Japão no ano que vem.", "Buena idea. Estoy ahorrando para un viaje a Japón el año que viene."],
  ["Omar", "Then no more expensive coats!", "Então nada de casacos caros!", "¡Entonces se acabaron los abrigos caros!"],
 ],
 cena2=[
  ["Lily", "How did you pay for your new car?", "Como você pagou o seu carro novo?", "¿Cómo pagaste tu coche nuevo?"],
  ["Omar", "I took out a loan from the bank.", "Peguei um empréstimo no banco.", "Pedí un préstamo al banco."],
  ["Lily", "How long will it take you to pay it off?", "Quanto tempo vai levar para quitar?", "¿Cuánto tardarás en liquidarlo?"],
  ["Omar", "Four years. But I'll be free of debt before I'm thirty!", "Quatro anos. Mas vou estar livre de dívidas antes dos trinta!", "Cuatro años. ¡Pero no tendré deudas antes de los treinta!"],
 ],
 voc=[
  ["run out of", "ficar sem, acabar", "quedarse sin", "have none left"],
  ["get by", "virar-se, sobreviver", "arreglárselas", "manage with little money"],
  ["payday", "dia do pagamento", "día de cobro", "the day you get your salary"],
  ["mostly", "basicamente", "sobre todo", "mainly"],
  ["splash out on", "gastar muito com, se dar um luxo", "darse el capricho de", "spend a lot on something nice"],
  ["put aside", "separar, guardar", "apartar", "keep for later"],
  ["end up + -ing", "acabar (fazendo)", "acabar (haciendo)", "finally do, without planning"],
  ["separate", "separado", "aparte", "not together"],
  ["savings account", "conta poupança", "cuenta de ahorro", "a bank account for saving"],
  ["save up for", "juntar dinheiro para", "ahorrar para", "save money to buy something"],
  ["no more…", "nada de… mais", "se acabó…", "stop having…"],
  ["take out a loan", "pegar um empréstimo", "pedir un préstamo", "borrow money from a bank"],
  ["pay off", "quitar", "liquidar", "pay all of a debt"],
  ["How long will it take?", "Quanto tempo vai levar?", "¿Cuánto tardarás?", "how much time is needed?"],
  ["free of debt", "livre de dívidas", "sin deudas", "not owing money"],
  ["bank", "banco", "banco", "a business that keeps money"],
 ],
 gram=dict(
  pt="<b>Phrasal verbs de dinheiro</b><br>• <i><b>run out of</b> money</i> = ficar sem · <i><b>get by</b></i> = se virar<br>• <i><b>save up for</b> a trip</i> = juntar dinheiro para · <i><b>put</b> money <b>aside</b></i> = separar<br>• <i><b>splash out on</b> a coat</i> = gastar muito (num luxo)<br>• <i><b>take out</b> a loan</i> = pegar empréstimo · <i><b>pay off</b> a loan</i> = quitar" + HR +
     "<b>Separáveis × inseparáveis</b><br>• Separáveis: <i>put it aside · pay it off · take it out</i><br>• Inseparáveis (3 partes): <i>run out <b>of</b> it · save up <b>for</b> it · splash out <b>on</b> it</i><br>• Sem objeto: <i>get by · save up</i>" + HR +
     "<b>end up + -ing</b><br>• <i>I always <b>end up spending</b> it.</i> = acabo gastando<br>• <i>We ended up <b>staying</b> at home.</i>" + HR +
     "<b>Cuidado</b><br>• ✘ <i>I've run out money</i> → ✔ <i>I've run out <b>of</b> money</i><br>• ✘ <i>I'm saving for a trip</i> também é correto, mas <i>save up for</i> enfatiza o objetivo",
  es="<b>Phrasal verbs de dinero</b><br>• <i><b>run out of</b> money</i> = quedarse sin · <i><b>get by</b></i> = arreglárselas<br>• <i><b>save up for</b> a trip</i> = ahorrar para · <i><b>put</b> money <b>aside</b></i> = apartar<br>• <i><b>splash out on</b> a coat</i> = darse un capricho caro<br>• <i><b>take out</b> a loan</i> = pedir un préstamo · <i><b>pay off</b> a loan</i> = liquidar" + HR +
     "<b>Separables × inseparables</b><br>• Separables: <i>put it aside · pay it off · take it out</i><br>• Inseparables (3 partes): <i>run out <b>of</b> it · save up <b>for</b> it · splash out <b>on</b> it</i><br>• Sin objeto: <i>get by · save up</i>" + HR +
     "<b>end up + -ing</b><br>• <i>I always <b>end up spending</b> it.</i> = acabo gastándolo<br>• <i>We ended up <b>staying</b> at home.</i>" + HR +
     "<b>¡Ojo!</b><br>• ✘ <i>I've run out money</i> → ✔ <i>I've run out <b>of</b> money</i><br>• <i>I'm saving for a trip</i> también es correcto, pero <i>save up for</i> resalta el objetivo",
  en="<i>run out of · get by · save up for · put aside · splash out on · take out · pay off</i>" + HR +
     "Separable: <i>put it aside · pay it off</i> · three-part: <i>run out of it</i>" + HR +
     "<i>end up + -ing</i>" + HR +
     "✘ <i>run out money</i>",
 ),
 leitura=dict(
  tit="The 50/30/20 rule: a simple budget",
  texto="Do you often run out of money before the end of the month? Do you have no idea where your salary goes? If so, you might find the \"50/30/20 rule\" useful. It was made popular by the American politician and law professor Elizabeth Warren, and it's one of the simplest ways to organise your money.\nThe idea is to divide your income after tax into three parts. Fifty per cent goes on needs — things you can't live without, such as rent, bills, food, transport and minimum loan payments. Thirty per cent goes on wants — things that make life more enjoyable but aren't essential, like eating out, clothes, hobbies, holidays and streaming services. And the final twenty per cent is for savings and paying off debts.\nFor example, if you earn 1,600 euros a month, you would spend about 800 on needs, 480 on wants and put aside 320. That 320 could go into an emergency fund, or you could use it to pay off a credit card faster or save up for something bigger, like a car or a deposit for a flat.\nOf course, the rule isn't perfect. In expensive cities, rent alone can be more than half of someone's salary, so many people have to adapt the percentages. Students and young people may also find it hard to save twenty per cent.\nBut experts say the most important thing isn't the exact numbers — it's being aware of where your money goes. As one financial adviser puts it: \"You can't control what you don't measure.\"",
  perguntas=[
   ["Who made the 50/30/20 rule popular?", "Elizabeth Warren", ["Elizabeth Warren", "a bank", "a famous chef"]],
   ["What does the 50 per cent go on?", "needs", ["needs", "wants", "savings"]],
   ["Which of these is a \"want\"?", "eating out", ["eating out", "rent", "bills"]],
   ["If you earn 1,600 euros a month, how much would you put aside?", "320 euros", ["320 euros", "800 euros", "480 euros"]],
   ["According to experts, what is the most important thing?", "being aware of where your money goes", ["being aware of where your money goes", "the exact numbers", "earning more"]],
  ],
  glossario=[["budget", "orçamento", "presupuesto", "a plan for spending money"], ["income after tax", "renda líquida", "ingresos netos", "money you earn minus tax"], ["essential", "essencial", "imprescindible", "absolutely necessary"], ["emergency fund", "reserva de emergência", "fondo de emergencia", "money saved for unexpected problems"], ["deposit", "entrada", "entrada", "the first payment for a flat or house"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um texto (cerca de 100 palavras) sobre como você administra (ou quer administrar) o seu dinheiro. Use pelo menos cinco phrasal verbs da lição (run out of, get by, put aside, save up for, splash out on, take out, pay off) e end up + -ing.",
   es="Escribe un texto (unas 100 palabras) sobre cómo gestionas (o quieres gestionar) tu dinero. Usa al menos cinco phrasal verbs de la lección (run out of, get by, put aside, save up for, splash out on, take out, pay off) y end up + -ing.",
   en="Write a text (about 100 words) about how you manage (or want to manage) your money. Use at least five phrasal verbs from the lesson (run out of, get by, put aside, save up for, splash out on, take out, pay off) and end up + -ing."),
  min=90, usar=["run out of", "put aside", "saving up for", "splash out", "pay off", "ended up"],
  modelo="When I started university, I used to run out of money every month. I didn't plan anything, and I often ended up borrowing from my parents. Now things are different. On payday, I put aside a hundred euros in a savings account before I spend anything. At the moment I'm saving up for a new laptop for my engineering course. I still splash out sometimes — last month I bought concert tickets — but I don't feel guilty because I've already saved. I've never taken out a loan, and I hope I won't need one. My parents are still trying to pay off their mortgage, so I know how stressful debt can be.",
  dicas=dict(pt="When I started…, I used to run out of… · I often ended up + -ing… · Now things are different · On payday, I put aside… · At the moment I'm saving up for… · I still splash out sometimes —… · I've never taken out a loan… · … are still trying to pay off…", es="When I started…, I used to run out of… · I often ended up + -ing… · Now things are different · On payday, I put aside… · At the moment I'm saving up for… · I still splash out sometimes —… · I've never taken out a loan… · … are still trying to pay off…", en="When I started…, I used to run out of… · I often ended up + -ing… · Now things are different · On payday, I put aside… · At the moment I'm saving up for… · I still splash out sometimes —… · I've never taken out a loan… · … are still trying to pay off…"),
 ),
 ex=[
  ["It's only the 20th and I've run ___ of money again!", "out", ["out", "off", "away"]],
  ["How do you get ___ until payday?", "by", ["by", "on", "up"]],
  ["Pasta and rice, ___.", "mostly", ["mostly", "most", "almost"]],
  ["I splashed out ___ a new coat last week.", "on", ["on", "in", "for"]],
  ["Why don't you put some money ___?", "aside", ["aside", "beside", "away of"]],
  ["I always end up ___ it.", "spending", ["spending", "to spend", "spend"]],
  ["Open a separate ___ account.", "savings", ["savings", "saving of", "safe"]],
  ["I'm saving up ___ a trip to Japan.", "for", ["for", "to", "on"]],
  ["Then no ___ expensive coats!", "more", ["more", "much", "most"]],
  ["I took ___ a loan from the bank.", "out", ["out", "off", "up"]],
  ["How long will it take you to pay it ___?", "off", ["off", "out", "away"]],
  ["I'll be free of ___ before I'm thirty!", "debt", ["debt", "debit", "depth"]],
 ],
 ex2=[
  ["We've run out ___ milk. Can you buy some?", "of", ["of", "from", "off"]],
  ["Students often find it hard to get ___ on so little money.", "by", ["by", "up", "over"]],
  ["She put the money ___ for her children's education.", "aside", ["aside", "away of", "beside"]],
  ["They want to pay ___ their mortgage early.", "off", ["off", "out", "back of"]],
  ["We ended up ___ a taxi because it was raining.", "taking", ["taking", "to take", "take"]],
  ["He took ___ a loan to start his business.", "out", ["out", "off", "away"]],
  ["Let's splash ___ and go to a nice restaurant tonight!", "out", ["out", "off", "up"]],
  ["I'm saving ___ to buy a motorbike.", "up", ["up", "out", "off"]],
 ],
 falar=[
  ["It's only the 20th and I've run out of money again!", "Ainda é dia 20 e o meu dinheiro acabou de novo!", "¡Solo estamos a 20 y ya me he vuelto a quedar sin dinero!"],
  ["Again? How do you get by until payday?", "De novo? Como você se vira até o dia do pagamento?", "¿Otra vez? ¿Cómo te las arreglas hasta el día de cobro?"],
  ["I splashed out on a new coat last week.", "Gastei muito num casaco novo semana passada.", "La semana pasada me di el capricho de un abrigo nuevo."],
  ["Why don't you put some money aside at the start of each month?", "Por que você não separa um dinheiro no começo de cada mês?", "¿Por qué no apartas algo de dinero a principios de cada mes?"],
  ["I tried, but I always end up spending it.", "Eu tentei, mas sempre acabo gastando.", "Lo intenté, pero siempre acabo gastándolo."],
  ["Open a separate savings account. Then you won't see it.", "Abra uma conta poupança separada. Aí você não vai ver o dinheiro.", "Abre una cuenta de ahorro aparte. Así no lo verás."],
  ["I'm saving up for a trip to Japan next year.", "Estou juntando dinheiro para uma viagem ao Japão no ano que vem.", "Estoy ahorrando para un viaje a Japón el año que viene."],
  ["I took out a loan from the bank.", "Peguei um empréstimo no banco.", "Pedí un préstamo al banco."],
  ["How long will it take you to pay it off?", "Quanto tempo vai levar para quitar?", "¿Cuánto tardarás en liquidarlo?"],
  ["Four years. But I'll be free of debt before I'm thirty!", "Quatro anos. Mas vou estar livre de dívidas antes dos trinta!", "Cuatro años. ¡Pero no tendré deudas antes de los treinta!"],
 ],
 trans=[
  ["neg", "I've run out of money.", ["I haven't run out of money.", "I have not run out of money."]],
  ["perg", "You're saving up for a trip.", ["Are you saving up for a trip?"]],
  ["sujeito", "I took out a loan from the bank.", ["They took out a loan from the bank."], "They"],
  ["corrigir", "I've run out money again.", ["I've run out of money again."]],
  ["corrigir", "I always end up to spend it.", ["I always end up spending it."]],
  ["corrigir", "I put aside it every month.", ["I put it aside every month."]],
  ["corrigir", "It will take four years to pay out the loan.", ["It will take four years to pay off the loan."]],
  ["completar", "(Fiquei sem dinheiro.) I've run ___ of money.", ["out"]],
  ["completar", "(Estou juntando dinheiro para…) I'm saving ___ for…", ["up"]],
  ["completar", "(…quitar o empréstimo) …pay ___ the loan", ["off"]],
 ],
))

L.append(dict(
 id=764, tit="It's twice as expensive as the other one", pt="Comparar preços e ofertas: (not) as… as, twice as… as, the cheapest, bargain, discount, a good deal", es="Comparar precios y ofertas: (not) as… as, twice as… as, the cheapest, bargain, discount, a good deal", en="Comparing prices and deals: (not) as… as, twice as… as, the cheapest, bargain, discount, a good deal",
 cenas=[dict(pt="Escolhendo uma TV", es="Eligiendo una tele", en="Choosing a TV"), dict(pt="Na feira", es="En el mercadillo", en="At the market")],
 dlg=[
  ["Rosa", "Which TV do you prefer, the Samsung or the other one?", "Qual TV você prefere, a Samsung ou a outra?", "¿Qué tele prefieres, la Samsung o la otra?"],
  ["Luke", "The Samsung's got a better picture, but it's twice as expensive as the other one.", "A Samsung tem imagem melhor, mas é duas vezes mais cara que a outra.", "La Samsung tiene mejor imagen, pero es el doble de cara que la otra."],
  ["Rosa", "Is the cheaper one as big as the Samsung?", "A mais barata é tão grande quanto a Samsung?", "¿La más barata es tan grande como la Samsung?"],
  ["Luke", "Almost. It's not as thin, but the screen is the same size.", "Quase. Não é tão fina, mas a tela é do mesmo tamanho.", "Casi. No es tan delgada, pero la pantalla es del mismo tamaño."],
  ["Rosa", "And it's got a 20 per cent discount this week. That's a good deal.", "E está com 20 por cento de desconto esta semana. É uma boa oferta.", "Y tiene un 20 por ciento de descuento esta semana. Es una buena oferta."],
  ["Luke", "True. Let's check online first, though. It might be even cheaper there.", "É verdade. Mas vamos ver na internet antes. Pode ser ainda mais barata lá.", "Es verdad. Pero miremos antes en internet. Puede que allí sea aún más barata."],
  ["Rosa", "Here — this website has it for 349. That's the cheapest I've seen.", "Olha — este site tem por 349. É o mais barato que já vi.", "Mira, esta web la tiene a 349. Es lo más barato que he visto."],
  ["Luke", "What a bargain! Let's order it.", "Que pechincha! Vamos encomendar.", "¡Qué chollo! Vamos a pedirla."],
 ],
 cena2=[
  ["Luke", "How much are the strawberries?", "Quanto custam os morangos?", "¿A cuánto están las fresas?"],
  ["Seller", "Three euros a box, or two boxes for five.", "Três euros a caixa, ou duas caixas por cinco.", "Tres euros la caja, o dos cajas por cinco."],
  ["Luke", "They're not as cheap as in the supermarket.", "Não estão tão baratos quanto no supermercado.", "No están tan baratas como en el supermercado."],
  ["Seller", "Maybe not, but they're much fresher. Picked this morning!", "Talvez não, mas são muito mais frescos. Colhidos hoje de manhã!", "Puede que no, pero están mucho más frescas. ¡Recogidas esta mañana!"],
 ],
 voc=[
  ["picture", "imagem", "imagen", "what you see on a TV screen"],
  ["twice as… as", "duas vezes mais… que", "el doble de… que", "two times more"],
  ["as big as", "tão grande quanto", "tan grande como", "the same size as"],
  ["thin", "fino", "delgado", "not thick"],
  ["the same size", "do mesmo tamanho", "del mismo tamaño", "equally big"],
  ["discount", "desconto", "descuento", "a lower price"],
  ["a good deal", "uma boa oferta", "una buena oferta", "a good price"],
  ["even cheaper", "ainda mais barato", "aún más barato", "cheaper still"],
  ["the cheapest", "o mais barato", "el más barato", "lowest price of all"],
  ["bargain", "pechincha", "chollo, ganga", "something cheap and good"],
  ["order", "encomendar, pedir", "pedir", "ask to buy"],
  ["How much are…?", "Quanto custam…?", "¿A cuánto están…?", "what's the price of…?"],
  ["two for five", "dois por cinco", "dos por cinco", "a special price for two"],
  ["fresh", "fresco", "fresco", "recently picked or made"],
  ["picked", "colhido", "recogido", "taken from a plant"],
  ["seller", "vendedor", "vendedor", "a person who sells"],
 ],
 gram=dict(
  pt="<b>as… as</b> (igualdade)<br>• <i>Is the cheaper one <b>as big as</b> the Samsung?</i><br>• Negativo: <i>It's <b>not as thin as</b>… · They're <b>not as cheap as</b> in the supermarket.</i><br>• <i>not as… as</i> = menos… que" + HR +
     "<b>Multiplicar</b><br>• <i>It's <b>twice as expensive as</b> the other one.</i><br>• <i><b>three times as</b> big as · <b>half as</b> expensive as</i><br>• ✘ <i>two times more expensive than</i> (evite) → ✔ <i>twice as expensive as</i>" + HR +
     "<b>Superlativo + present perfect</b><br>• <i>That's <b>the cheapest</b> I've <b>ever seen</b>.</i><br>• <i>It's the best deal I've found.</i>" + HR +
     "<b>Reforçar</b><br>• <i><b>even</b> cheaper · <b>much</b> fresher · <b>the same</b> size <b>as</b></i><br>• ✘ <i>the same size than</i> → ✔ <i>the same size <b>as</b></i>",
  es="<b>as… as</b> (igualdad)<br>• <i>Is the cheaper one <b>as big as</b> the Samsung?</i><br>• Negativo: <i>It's <b>not as thin as</b>… · They're <b>not as cheap as</b> in the supermarket.</i><br>• <i>not as… as</i> = menos… que" + HR +
     "<b>Multiplicar</b><br>• <i>It's <b>twice as expensive as</b> the other one.</i><br>• <i><b>three times as</b> big as · <b>half as</b> expensive as</i><br>• ✘ <i>two times more expensive than</i> (evítalo) → ✔ <i>twice as expensive as</i>" + HR +
     "<b>Superlativo + present perfect</b><br>• <i>That's <b>the cheapest</b> I've <b>ever seen</b>.</i><br>• <i>It's the best deal I've found.</i>" + HR +
     "<b>Reforzar</b><br>• <i><b>even</b> cheaper · <b>much</b> fresher · <b>the same</b> size <b>as</b></i><br>• ✘ <i>the same size than</i> → ✔ <i>the same size <b>as</b></i>",
  en="<i>as big as · not as cheap as</i>" + HR +
     "<i>twice as expensive as · three times as · half as</i>" + HR +
     "<i>the cheapest I've ever seen</i>" + HR +
     "<i>even cheaper · much fresher · the same size as</i> ✘ <i>than</i>",
 ),
 leitura=dict(
  tit="Is it really a bargain?",
  texto="\"70% OFF! Today only!\" Signs like these are everywhere, especially during the sales and on Black Friday. But are these discounts as good as they look? Consumer organisations say that's not always the case.\nOne common trick is the \"fake original price\". A shop might advertise a jacket as \"was €120, now €60\". But if the jacket was only on sale at €120 for a few days — or never sold at that price at all — the discount isn't real. A study by a European consumer group found that many products advertised on Black Friday were the same price, or even cheaper, a few weeks earlier.\nAnother trick is the multi-buy offer. \"Three for the price of two\" sounds like a good deal, but only if you actually need three. If you end up throwing away food or never using the extra items, you've spent more money, not less.\nThen there's the \"decoy\" price. Imagine a café that sells a small coffee for €2.50, a medium for €3.80 and a large for €4. The medium is there mainly to make the large look like a bargain — it's only slightly more expensive, but almost twice as big as the small one. Most customers choose the large.\nSo how can you be a smarter shopper? Use price comparison websites, which show how prices have changed over time. Make a list before you go shopping and stick to it. And always ask yourself one simple question: \"Would I buy this if it weren't on sale?\" If the answer is no, it's not a bargain — it's just a purchase.",
  perguntas=[
   ["What is the \"fake original price\" trick?", "advertising a discount from a price that wasn't real", ["advertising a discount from a price that wasn't real", "selling things for free", "changing the size of products"]],
   ["What did a European consumer group find?", "Many Black Friday products were the same price or cheaper earlier.", ["Many Black Friday products were the same price or cheaper earlier.", "All Black Friday deals are real.", "Prices always go up after Black Friday."]],
   ["When is \"three for the price of two\" not a good deal?", "when you don't need three", ["when you don't need three", "when you need three", "when it's on Friday"]],
   ["Why does the café sell a medium coffee for €3.80?", "to make the large one look like a bargain", ["to make the large one look like a bargain", "because it's the most popular", "because it's the cheapest"]],
   ["What question should you ask yourself?", "Would I buy this if it weren't on sale?", ["Would I buy this if it weren't on sale?", "How many can I carry?", "Is it the most expensive?"]],
  ],
  glossario=[["the sales", "liquidação", "las rebajas", "a time when shops reduce prices"], ["trick", "truque", "truco", "a way of deceiving people"], ["advertise", "anunciar", "anunciar", "tell people about a product to sell it"], ["decoy", "isca", "señuelo", "something used to attract attention"], ["stick to", "seguir à risca", "ceñirse a", "not change"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Você está escolhendo entre dois produtos (dois celulares, duas bicicletas, dois planos de academia). Escreva uma mensagem para um amigo (cerca de 100 palavras) comparando os dois e dizendo qual vai comprar. Use as… as, not as… as, twice as… as, the cheapest / the best… I've ever…, even + comparativo e a good deal ou a bargain.",
   es="Estás eligiendo entre dos productos (dos móviles, dos bicis, dos cuotas de gimnasio). Escribe un mensaje a un amigo (unas 100 palabras) comparándolos y diciendo cuál vas a comprar. Usa as… as, not as… as, twice as… as, the cheapest / the best… I've ever…, even + comparativo y a good deal o a bargain.",
   en="You're choosing between two products (two phones, two bikes, two gym memberships). Write a message to a friend (about 100 words) comparing them and saying which one you'll buy. Use as… as, not as… as, twice as… as, the cheapest / the best… I've ever…, even + comparative and a good deal or a bargain."),
  min=90, usar=["as good as", "not as", "twice as", "I've ever", "even", "a good deal"],
  modelo="Hi Lucas,\nI need your opinion! I'm choosing between two bikes for getting to work. The first one is a city bike for 250 euros. It's comfortable and has a basket, but it's heavy and not as fast as the other one. The second one is a lighter hybrid bike, but it's twice as expensive. The shop assistant said the cheaper one is almost as good as the hybrid for short trips. Then I found the city bike online with a discount — it's even cheaper there, only 199 euros! That's the best price I've ever seen for that model, so I think it's a good deal. What do you think?\nMaya",
  dicas=dict(pt="Hi…, · I need your opinion! · I'm choosing between… · The first one is… for… It's… but it's not as… as… · The second one is…, but it's twice as… · … is almost as good as… · Then I found… online — it's even cheaper there · That's the best price I've ever seen… · I think it's a good deal · What do you think?", es="Hi…, · I need your opinion! · I'm choosing between… · The first one is… for… It's… but it's not as… as… · The second one is…, but it's twice as… · … is almost as good as… · Then I found… online — it's even cheaper there · That's the best price I've ever seen… · I think it's a good deal · What do you think?", en="Hi…, · I need your opinion! · I'm choosing between… · The first one is… for… It's… but it's not as… as… · The second one is…, but it's twice as… · … is almost as good as… · Then I found… online — it's even cheaper there · That's the best price I've ever seen… · I think it's a good deal · What do you think?"),
 ),
 ex=[
  ["The Samsung's got a better ___.", "picture", ["picture", "painting", "pitcher"]],
  ["… but it's ___ as expensive as the other one.", "twice", ["twice", "two", "double of"]],
  ["Is the cheaper one as big ___ the Samsung?", "as", ["as", "than", "like"]],
  ["It's not as ___, but the screen is the same size.", "thin", ["thin", "thing", "think"]],
  ["… the screen is the same size ___ the other one.", "as", ["as", "than", "that"]],
  ["It's got a 20 per cent ___ this week.", "discount", ["discount", "account", "count"]],
  ["Twenty per cent off is a really good ___.", "deal", ["deal", "dial", "deed"]],
  ["It might be ___ cheaper there.", "even", ["even", "very", "ever"]],
  ["That's the ___ I've seen.", "cheapest", ["cheapest", "cheaper", "most cheap"]],
  ["What a ___! Let's order it.", "bargain", ["bargain", "bargaining", "barging"]],
  ["Three euros a box, or two boxes ___ five.", "for", ["for", "by", "to"]],
  ["They're not as cheap ___ in the supermarket.", "as", ["as", "than", "like of"]],
 ],
 ex2=[
  ["This flat is three times as big ___ my old one.", "as", ["as", "than", "like"]],
  ["The new model isn't ___ reliable as the old one.", "as", ["as", "so of", "more"]],
  ["It's the best pizza I've ___ eaten.", "ever", ["ever", "never", "even"]],
  ["The bus is half as expensive ___ the train.", "as", ["as", "than", "of"]],
  ["These shoes are much ___ than the ones I had.", "comfier", ["comfier", "comfy", "comfiest"]],
  ["Prices are ___ higher in the city centre.", "even", ["even", "ever", "every"]],
  ["Everything in the shop is 30% ___ today.", "off", ["off", "of", "out"]],
  ["We bought the sofa in the ___ — it was half price.", "sales", ["sales", "sails", "sells"]],
 ],
 falar=[
  ["Which TV do you prefer, the Samsung or the other one?", "Qual TV você prefere, a Samsung ou a outra?", "¿Qué tele prefieres, la Samsung o la otra?"],
  ["It's twice as expensive as the other one.", "É duas vezes mais cara que a outra.", "Es el doble de cara que la otra."],
  ["Is the cheaper one as big as the Samsung?", "A mais barata é tão grande quanto a Samsung?", "¿La más barata es tan grande como la Samsung?"],
  ["Almost. It's not as thin, but the screen is the same size.", "Quase. Não é tão fina, mas a tela é do mesmo tamanho.", "Casi. No es tan delgada, pero la pantalla es del mismo tamaño."],
  ["And it's got a 20 per cent discount this week. That's a good deal.", "E está com 20 por cento de desconto esta semana. É uma boa oferta.", "Y tiene un 20 por ciento de descuento esta semana. Es una buena oferta."],
  ["Let's check online first, though. It might be even cheaper there.", "Mas vamos ver na internet antes. Pode ser ainda mais barata lá.", "Pero miremos antes en internet. Puede que allí sea aún más barata."],
  ["That's the cheapest I've seen.", "É o mais barato que já vi.", "Es lo más barato que he visto."],
  ["What a bargain! Let's order it.", "Que pechincha! Vamos encomendar.", "¡Qué chollo! Vamos a pedirla."],
  ["They're not as cheap as in the supermarket.", "Não estão tão baratos quanto no supermercado.", "No están tan baratas como en el supermercado."],
  ["Maybe not, but they're much fresher. Picked this morning!", "Talvez não, mas são muito mais frescos. Colhidos hoje de manhã!", "Puede que no, pero están mucho más frescas. ¡Recogidas esta mañana!"],
 ],
 trans=[
  ["neg", "The cheaper one is as big as the Samsung.", ["The cheaper one isn't as big as the Samsung.", "The cheaper one is not as big as the Samsung."]],
  ["perg", "It's a good deal.", ["Is it a good deal?"]],
  ["sujeito", "I've found the cheapest TV online.", ["We've found the cheapest TV online.", "We have found the cheapest TV online."], "We"],
  ["corrigir", "It's two times more expensive than the other one.", ["It's twice as expensive as the other one."]],
  ["corrigir", "The screen is the same size than the other one.", ["The screen is the same size as the other one."]],
  ["corrigir", "It's not as thin than the Samsung.", ["It's not as thin as the Samsung."]],
  ["corrigir", "That's the most cheap I've ever seen.", ["That's the cheapest I've ever seen."]],
  ["completar", "(…duas vezes mais cara que…) …___ as expensive as…", ["twice"]],
  ["completar", "(Que pechincha!) What a ___!", ["bargain"]],
  ["completar", "(…ainda mais barata) …___ cheaper", ["even"]],
 ],
))

L.append(dict(
 id=765, tit="It's made in Portugal and sold all over Europe", pt="Publicidade e produtos: passiva no presente e no passado (is made, are sold, was designed), by + agente", es="Publicidad y productos: pasiva en presente y en pasado (is made, are sold, was designed), by + agente", en="Advertising and products: the passive in the present and past (is made, are sold, was designed), by + agent",
 cenas=[dict(pt="A apresentação do produto", es="La presentación del producto", en="The product pitch"), dict(pt="O anúncio", es="El anuncio", en="The advert")],
 dlg=[
  ["Manager", "OK, Inês, tell us about the new product.", "Tá, Inês, fale sobre o produto novo.", "Vale, Inês, háblanos del producto nuevo."],
  ["Inês", "This is our new backpack. It's made in Portugal from recycled plastic bottles.", "Esta é a nossa mochila nova. É feita em Portugal com garrafas plásticas recicladas.", "Esta es nuestra nueva mochila. Está fabricada en Portugal con botellas de plástico recicladas."],
  ["Manager", "Interesting. Who designed it?", "Interessante. Quem desenhou?", "Interesante. ¿Quién la diseñó?"],
  ["Inês", "It was designed by a young team from Porto. It was tested by hundreds of students.", "Foi desenhada por uma equipe jovem do Porto. Foi testada por centenas de estudantes.", "La diseñó un equipo joven de Oporto. La probaron cientos de estudiantes."],
  ["Manager", "And where will it be sold?", "E onde vai ser vendida?", "¿Y dónde se va a vender?"],
  ["Inês", "It's sold online at the moment, but it will be sold in shops all over Europe next year.", "No momento é vendida on-line, mas vai ser vendida em lojas em toda a Europa no ano que vem.", "De momento se vende por internet, pero el año que viene se venderá en tiendas de toda Europa."],
  ["Manager", "What's the price?", "Qual é o preço?", "¿Cuál es el precio?"],
  ["Inês", "Fifty-nine euros. And every backpack comes with a lifetime guarantee.", "Cinquenta e nove euros. E toda mochila vem com garantia vitalícia.", "Cincuenta y nueve euros. Y cada mochila viene con garantía de por vida."],
 ],
 cena2=[
  ["Ben", "Did you see that advert? \"Loved by millions\"!", "Você viu aquele anúncio? \"Amado por milhões\"!", "¿Has visto ese anuncio? \"¡Amado por millones!\""],
  ["Inês", "Hmm. Who are those millions? Adverts are often exaggerated.", "Hmm. Quem são esses milhões? Anúncios costumam ser exagerados.", "Mmm. ¿Quiénes son esos millones? Los anuncios suelen exagerar."],
  ["Ben", "And \"recommended by experts\" — which experts?", "E \"recomendado por especialistas\" — que especialistas?", "Y \"recomendado por expertos\": ¿qué expertos?"],
  ["Inês", "Exactly! Always read the small print.", "Exatamente! Sempre leia as letras miúdas.", "¡Exacto! Lee siempre la letra pequeña."],
 ],
 voc=[
  ["product", "produto", "producto", "something that is made to be sold"],
  ["backpack", "mochila", "mochila", "a bag you carry on your back"],
  ["be made in / from", "ser feito em / de", "estar fabricado en / con", "be produced in a place / with a material"],
  ["recycled", "reciclado", "reciclado", "used again to make something new"],
  ["design", "desenhar, projetar", "diseñar", "plan how something looks and works"],
  ["test", "testar", "probar", "try to see if it works"],
  ["hundreds of", "centenas de", "cientos de", "many hundreds"],
  ["be sold", "ser vendido", "venderse", "be bought by customers"],
  ["all over Europe", "em toda a Europa", "en toda Europa", "everywhere in Europe"],
  ["come with", "vir com", "venir con", "include"],
  ["lifetime guarantee", "garantia vitalícia", "garantía de por vida", "a promise that lasts forever"],
  ["advert", "anúncio", "anuncio", "an advertisement (UK)"],
  ["exaggerated", "exagerado", "exagerado", "made to seem better or bigger"],
  ["expert", "especialista", "experto", "a person who knows a lot"],
  ["the small print", "as letras miúdas", "la letra pequeña", "the details in small writing"],
  ["millions", "milhões", "millones", "many millions of people"],
 ],
 gram=dict(
  pt="<b>Passiva</b> = <i>be</i> + particípio<br>• Presente: <i>It <b>is made</b> in Portugal. · They <b>are sold</b> online.</i><br>• Passado: <i>It <b>was designed</b> by a young team. · They <b>were tested</b> by students.</i><br>• Futuro: <i>It <b>will be sold</b> in shops next year.</i>" + HR +
     "<b>Quando usar</b><br>• O produto / a ação é mais importante que quem faz<br>• Quem faz é desconhecido ou óbvio: <i>Coffee <b>is grown</b> in Brazil.</i><br>• Muito comum em anúncios, descrições de produtos e notícias" + HR +
     "<b>by + agente</b><br>• <i>It was designed <b>by</b> a young team.</i> · <i>Loved <b>by</b> millions.</i><br>• Só use <i>by</i> quando o agente é importante" + HR +
     "<b>made in / made from / made of</b><br>• <i>made <b>in</b></i> + lugar · <i>made <b>from</b></i> + material transformado (<i>recycled bottles</i>)<br>• <i>made <b>of</b></i> + material visível (<i>made of wood</i>)<br>• ✘ <i>It's made by Portugal</i> → ✔ <i>made in Portugal</i>",
  es="<b>Pasiva</b> = <i>be</i> + participio<br>• Presente: <i>It <b>is made</b> in Portugal. · They <b>are sold</b> online.</i><br>• Pasado: <i>It <b>was designed</b> by a young team. · They <b>were tested</b> by students.</i><br>• Futuro: <i>It <b>will be sold</b> in shops next year.</i>" + HR +
     "<b>Cuándo usarla</b><br>• El producto / la acción importa más que quién lo hace<br>• Quien lo hace es desconocido u obvio: <i>Coffee <b>is grown</b> in Brazil.</i><br>• Muy frecuente en anuncios, descripciones de productos y noticias<br>• En español a menudo se traduce con <i>se</i>: <i>se vende, se fabrica</i>" + HR +
     "<b>by + agente</b><br>• <i>It was designed <b>by</b> a young team.</i> · <i>Loved <b>by</b> millions.</i><br>• Solo usa <i>by</i> cuando el agente importa" + HR +
     "<b>made in / made from / made of</b><br>• <i>made <b>in</b></i> + lugar · <i>made <b>from</b></i> + material transformado (<i>recycled bottles</i>)<br>• <i>made <b>of</b></i> + material visible (<i>made of wood</i>)<br>• ✘ <i>It's made by Portugal</i> → ✔ <i>made in Portugal</i>",
  en="<i>is made · are sold · was designed · were tested · will be sold</i>" + HR +
     "Use it when the action / product matters more than the doer" + HR +
     "<i>by</i> + agent only when important" + HR +
     "<i>made in</i> (place) · <i>made from</i> (changed material) · <i>made of</i> (visible material)",
 ),
 leitura=dict(
  tit="The story behind a famous trainer",
  texto="Every year, millions of pairs of white trainers are sold around the world. One of the most famous models was first produced in France in the 1970s, but its story is more surprising than you might think.\nThe original shoe was designed as a tennis shoe and was named after a famous French player. For years it was worn mainly by sportspeople. But in the 2000s, the brand was relaunched as a fashion item. It was photographed on the feet of celebrities, and suddenly it was being worn by teenagers, office workers and grandparents alike.\nToday, the trainers are made in factories in several countries. The rubber soles are produced in one factory, the leather tops are cut and stitched in another, and the final shoes are packed and sent to shops in more than 100 countries. A single pair can travel thousands of kilometres before it is bought.\nIn recent years, the company has been criticised for its environmental impact. As a result, a new version was launched in 2021. It is made from recycled materials, including plastic bottles and old rubber, and the boxes are made of recycled cardboard. The company says that by 2030, all its products will be made in a more sustainable way.\nNot everyone is convinced. Environmental groups say that the best way to reduce waste is simply to buy fewer products. But for now, those white trainers are still loved by millions — and they show how a simple product can be changed by fashion, technology and public opinion.",
  perguntas=[
   ["Where was the original trainer first produced?", "in France", ["in France", "in Portugal", "in the USA"]],
   ["What was the shoe originally designed for?", "tennis", ["tennis", "running", "football"]],
   ["What happened in the 2000s?", "It was relaunched as a fashion item.", ["It was relaunched as a fashion item.", "It stopped being made.", "It became a football boot."]],
   ["What is the 2021 version made from?", "recycled materials", ["recycled materials", "new leather only", "wood"]],
   ["What do environmental groups say?", "The best way to reduce waste is to buy fewer products.", ["The best way to reduce waste is to buy fewer products.", "Everyone should buy the new version.", "Trainers are not a problem."]],
  ],
  glossario=[["relaunch", "relançar", "relanzar", "start selling again in a new way"], ["celebrity", "celebridade", "famoso", "a famous person"], ["sole", "sola", "suela", "the bottom part of a shoe"], ["stitch", "costurar", "coser", "join with a needle and thread"], ["sustainable", "sustentável", "sostenible", "not harming the environment"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva a descrição de um produto (cerca de 90 palavras) para uma loja on-line — pode ser real ou inventado. Diga onde é feito, de que material, quem o desenhou, onde é vendido e o que vem com ele. Use pelo menos cinco passivas (presente, passado e futuro) e by.",
   es="Escribe la descripción de un producto (unas 90 palabras) para una tienda online, real o inventado. Di dónde se fabrica, de qué material, quién lo diseñó, dónde se vende y qué incluye. Usa al menos cinco pasivas (presente, pasado y futuro) y by.",
   en="Write a product description (about 90 words) for an online shop — it can be real or invented. Say where it is made, what it is made from, who designed it, where it is sold and what it comes with. Use at least five passives (present, past and future) and by."),
  min=80, usar=["is made in", "made from", "was designed by", "is sold", "will be", "comes with"],
  modelo="The EcoMug\nOur EcoMug is the perfect cup for coffee lovers on the move. It is made in Spain, in a small factory near Valencia, and it is made from bamboo and recycled plastic. It was designed by two engineering students who were tired of throwing away paper cups. The mug was tested by baristas in ten cafés before it was launched. At the moment it is sold only on our website, but next year it will be sold in shops in Spain and Portugal. Every mug comes with a cleaning brush and a two-year guarantee.",
  dicas=dict(pt="The… · Our… is the perfect… for… · It is made in…, and it is made from… · It was designed by… who… · It was tested by… before it was launched · At the moment it is sold…, but next year it will be sold… · Every… comes with…", es="The… · Our… is the perfect… for… · It is made in…, and it is made from… · It was designed by… who… · It was tested by… before it was launched · At the moment it is sold…, but next year it will be sold… · Every… comes with…", en="The… · Our… is the perfect… for… · It is made in…, and it is made from… · It was designed by… who… · It was tested by… before it was launched · At the moment it is sold…, but next year it will be sold… · Every… comes with…"),
 ),
 ex=[
  ["Tell us about the new ___.", "product", ["product", "production", "produce of"]],
  ["It's ___ in Portugal.", "made", ["made", "make", "making"]],
  ["… from ___ plastic bottles.", "recycled", ["recycled", "recycle", "recycling of"]],
  ["Who ___ it?", "designed", ["designed", "was designed", "design of"]],
  ["It was designed ___ a young team from Porto.", "by", ["by", "from", "of"]],
  ["It was ___ by hundreds of students.", "tested", ["tested", "test", "testing"]],
  ["And where will it ___ sold?", "be", ["be", "been", "being"]],
  ["It's sold online at the ___.", "moment", ["moment", "minute of", "memory"]],
  ["Every backpack comes ___ a lifetime guarantee.", "with", ["with", "by", "for"]],
  ["Did you see that ___?", "advert", ["advert", "advice", "adverb"]],
  ["Adverts are often ___.", "exaggerated", ["exaggerated", "exaggerate", "exaggerating"]],
  ["Always read the small ___.", "print", ["print", "paint", "point"]],
 ],
 ex2=[
  ["Coffee ___ grown in Colombia and Brazil.", "is", ["is", "are", "has"]],
  ["These phones are made ___ China.", "in", ["in", "by", "from"]],
  ["Most glass is made ___ sand.", "from", ["from", "in", "by"]],
  ["This table is made ___ solid oak.", "of", ["of", "in", "by"]],
  ["The first iPhone ___ launched in 2007.", "was", ["was", "is", "were"]],
  ["Thousands of tickets ___ sold in the first hour.", "were", ["were", "was", "are being of"]],
  ["The new store will ___ opened next month.", "be", ["be", "been", "is"]],
  ["The song was ___ by millions of people.", "downloaded", ["downloaded", "download", "downloading"]],
 ],
 falar=[
  ["OK, Inês, tell us about the new product.", "Tá, Inês, fale sobre o produto novo.", "Vale, Inês, háblanos del producto nuevo."],
  ["This is our new backpack. It's made in Portugal from recycled plastic bottles.", "Esta é a nossa mochila nova. É feita em Portugal com garrafas plásticas recicladas.", "Esta es nuestra nueva mochila. Está fabricada en Portugal con botellas de plástico recicladas."],
  ["It was designed by a young team from Porto.", "Foi desenhada por uma equipe jovem do Porto.", "La diseñó un equipo joven de Oporto."],
  ["It was tested by hundreds of students.", "Foi testada por centenas de estudantes.", "La probaron cientos de estudiantes."],
  ["And where will it be sold?", "E onde vai ser vendida?", "¿Y dónde se va a vender?"],
  ["It will be sold in shops all over Europe next year.", "Vai ser vendida em lojas em toda a Europa no ano que vem.", "El año que viene se venderá en tiendas de toda Europa."],
  ["Every backpack comes with a lifetime guarantee.", "Toda mochila vem com garantia vitalícia.", "Cada mochila viene con garantía de por vida."],
  ["Did you see that advert? \"Loved by millions\"!", "Você viu aquele anúncio? \"Amado por milhões\"!", "¿Has visto ese anuncio? \"¡Amado por millones!\""],
  ["Hmm. Who are those millions? Adverts are often exaggerated.", "Hmm. Quem são esses milhões? Anúncios costumam ser exagerados.", "Mmm. ¿Quiénes son esos millones? Los anuncios suelen exagerar."],
  ["Exactly! Always read the small print.", "Exatamente! Sempre leia as letras miúdas.", "¡Exacto! Lee siempre la letra pequeña."],
 ],
 trans=[
  ["neg", "The backpack is made in China.", ["The backpack isn't made in China.", "The backpack is not made in China."]],
  ["perg", "It was designed by a young team.", ["Was it designed by a young team?"]],
  ["sujeito", "The backpack is sold online.", ["The backpacks are sold online."], "The backpacks"],
  ["corrigir", "It's made by Portugal.", ["It's made in Portugal."]],
  ["corrigir", "The backpack was design by a young team.", ["The backpack was designed by a young team."]],
  ["corrigir", "It will sold in shops next year.", ["It will be sold in shops next year."]],
  ["corrigir", "These trainers is made from recycled plastic.", ["These trainers are made from recycled plastic."]],
  ["completar", "(É feita em Portugal.) It's ___ in Portugal.", ["made"]],
  ["completar", "(Foi desenhada por…) It was designed ___ …", ["by"]],
  ["completar", "(Vai ser vendida…) It will ___ sold…", ["be"]],
 ],
))

ES = {
 "Gostaria de um reembolso.": "Me gustaría un reembolso.",
 "Está com a nota fiscal?": "¿Tiene el tique de compra?",
 "Prefiro o meu dinheiro de volta.": "Prefiero que me devuelvan el dinero.",
 "Você poderia me emprestar…?": "¿Me podrías prestar…?",
 "Você já me deve cinquenta.": "Ya me debes cincuenta.",
 "…não tem condições de pagar…": "…no te puedes permitir…",
 "Fiquei sem dinheiro.": "Me he quedado sin dinero.",
 "Estou juntando dinheiro para…": "Estoy ahorrando para…",
 "…quitar o empréstimo": "…liquidar el préstamo",
 "…duas vezes mais cara que…": "…el doble de cara que…",
 "Que pechincha!": "¡Qué chollo!",
 "…ainda mais barata": "…aún más barata",
 "É feita em Portugal.": "Está fabricada en Portugal.",
 "Foi desenhada por…": "La diseñó…",
 "Vai ser vendida…": "Se venderá…",
}

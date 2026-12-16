# Evans Languages — inglês v2 · B1 · Unidade 77 "Dinheiro e consumo" · lições 766–770
L = []
HR = '<hr class="gram-sep">'

L.append(dict(
 id=766, tit="If it doesn't arrive by Friday, I'll ask for my money back", pt="Compras on-line: primeiro condicional, unless, as soon as, when + presente; delivery, track, out of stock", es="Compras online: primer condicional, unless, as soon as, when + presente; delivery, track, out of stock", en="Online shopping: first conditional, unless, as soon as, when + present; delivery, track, out of stock",
 cenas=[dict(pt="Esperando a encomenda", es="Esperando el pedido", en="Waiting for the parcel"), dict(pt="No chat da loja", es="En el chat de la tienda", en="On the shop's chat")],
 dlg=[
  ["Mia", "My trainers still haven't arrived. I ordered them ten days ago!", "O meu tênis ainda não chegou. Encomendei há dez dias!", "¡Mis zapatillas todavía no han llegado! ¡Las pedí hace diez días!"],
  ["Noah", "Have you tracked the parcel?", "Você rastreou a encomenda?", "¿Has hecho el seguimiento del paquete?"],
  ["Mia", "Yes. It says \"out for delivery\", but it said that yesterday too.", "Sim. Diz \"saiu para entrega\", mas ontem dizia a mesma coisa.", "Sí. Pone \"en reparto\", pero ayer ponía lo mismo."],
  ["Noah", "If it doesn't arrive by Friday, you should contact the shop.", "Se não chegar até sexta, você deveria contatar a loja.", "Si no llega antes del viernes, deberías contactar con la tienda."],
  ["Mia", "I will. And if they can't find it, I'll ask for my money back.", "Vou. E se não encontrarem, vou pedir o meu dinheiro de volta.", "Lo haré. Y si no lo encuentran, pediré que me devuelvan el dinero."],
  ["Noah", "Did you pay extra for express delivery?", "Você pagou a mais pela entrega expressa?", "¿Pagaste más por el envío urgente?"],
  ["Mia", "Unfortunately, yes. Five euros for nothing!", "Infelizmente, sim. Cinco euros por nada!", "Por desgracia, sí. ¡Cinco euros para nada!"],
  ["Noah", "Don't worry. As soon as it arrives, you'll forget all about it.", "Não se preocupe. Assim que chegar, você vai esquecer tudo isso.", "No te preocupes. En cuanto llegue, te olvidarás de todo."],
 ],
 cena2=[
  ["Agent", "Hi Mia, I'm sorry about the delay. Your parcel was sent to the wrong address.", "Oi Mia, sinto muito pelo atraso. A sua encomenda foi enviada para o endereço errado.", "Hola Mia, siento el retraso. Su paquete se envió a una dirección equivocada."],
  ["Mia", "Oh no! Can you send another pair?", "Ah não! Vocês podem mandar outro par?", "¡Vaya! ¿Pueden enviar otro par?"],
  ["Agent", "I'm afraid that size is out of stock. When it's back in stock, we'll send it immediately.", "Infelizmente esse tamanho está esgotado. Quando voltar ao estoque, mandaremos imediatamente.", "Me temo que esa talla está agotada. Cuando vuelva a haber existencias, se la enviaremos enseguida."],
  ["Mia", "OK, but I won't wait more than a week unless you refund the delivery cost.", "Tá, mas não vou esperar mais de uma semana a não ser que vocês reembolsem o frete.", "Vale, pero no esperaré más de una semana a menos que me devuelvan los gastos de envío."],
 ],
 voc=[
  ["order", "encomendar, pedir", "pedir", "ask to buy online"],
  ["track", "rastrear", "hacer el seguimiento", "follow where a parcel is"],
  ["parcel", "encomenda, pacote", "paquete", "a package sent by post"],
  ["out for delivery", "saiu para entrega", "en reparto", "on the way to your home today"],
  ["by Friday", "até sexta", "antes del viernes", "not later than Friday"],
  ["contact", "contatar", "contactar con", "get in touch with"],
  ["ask for your money back", "pedir o dinheiro de volta", "pedir que te devuelvan el dinero", "ask for a refund"],
  ["pay extra", "pagar a mais", "pagar de más", "pay an additional amount"],
  ["express delivery", "entrega expressa", "envío urgente", "fast delivery"],
  ["as soon as", "assim que", "en cuanto", "immediately when"],
  ["delay", "atraso", "retraso", "when something is late"],
  ["the wrong address", "o endereço errado", "la dirección equivocada", "not the correct address"],
  ["out of stock", "esgotado", "agotado", "not available now"],
  ["back in stock", "de volta ao estoque", "de nuevo disponible", "available again"],
  ["immediately", "imediatamente", "enseguida", "at once"],
  ["delivery cost", "frete", "gastos de envío", "the price of sending"],
 ],
 gram=dict(
  pt="<b>Primeiro condicional</b> (possibilidade real no futuro)<br>• <i><b>If</b> it <b>doesn't arrive</b> by Friday, I<b>'ll ask</b> for my money back.</i><br>• <i>If</i> + presente, <i>will</i> + verbo<br>• ✘ <i>If it won't arrive…</i> → ✔ <i>If it doesn't arrive…</i>" + HR +
     "<b>Outras conjunções com presente</b><br>• <i><b>As soon as</b> it <b>arrives</b>, you'll forget all about it.</i><br>• <i><b>When</b> it's back in stock, we'll send it.</i><br>• <i>I won't wait <b>unless</b> you refund the cost.</i> (<i>unless</i> = if… not)<br>• ✘ <i>As soon as it will arrive</i>" + HR +
     "<b>Também possível na oração principal</b><br>• <i>If it doesn't arrive, you <b>should</b> contact the shop.</i><br>• <i>If it's out of stock, they <b>might</b> send a different colour.</i><br>• Imperativo: <i>If it arrives damaged, <b>send</b> a photo.</i>" + HR +
     "<b>by × until</b><br>• <i>by Friday</i> = no máximo até sexta (prazo)<br>• <i>until Friday</i> = continuamente até sexta: <i>I'll wait until Friday.</i>",
  es="<b>Primer condicional</b> (posibilidad real en el futuro)<br>• <i><b>If</b> it <b>doesn't arrive</b> by Friday, I<b>'ll ask</b> for my money back.</i><br>• <i>If</i> + presente, <i>will</i> + verbo<br>• ✘ <i>If it won't arrive…</i> → ✔ <i>If it doesn't arrive…</i>" + HR +
     "<b>Otras conjunciones con presente</b><br>• <i><b>As soon as</b> it <b>arrives</b>, you'll forget all about it.</i><br>• <i><b>When</b> it's back in stock, we'll send it.</i><br>• <i>I won't wait <b>unless</b> you refund the cost.</i> (<i>unless</i> = if… not)<br>• ✘ <i>As soon as it will arrive</i>" + HR +
     "<b>También posible en la oración principal</b><br>• <i>If it doesn't arrive, you <b>should</b> contact the shop.</i><br>• <i>If it's out of stock, they <b>might</b> send a different colour.</i><br>• Imperativo: <i>If it arrives damaged, <b>send</b> a photo.</i>" + HR +
     "<b>by × until</b><br>• <i>by Friday</i> = como muy tarde el viernes (plazo)<br>• <i>until Friday</i> = de forma continua hasta el viernes: <i>I'll wait until Friday.</i>",
  en="<i>If it doesn't arrive by Friday, I'll ask…</i> (if + present, will)" + HR +
     "<i>as soon as · when · unless</i> + present ✘ <i>as soon as it will</i>" + HR +
     "Main clause: <i>will · should · might · imperative</i>" + HR +
     "<i>by</i> (deadline) × <i>until</i> (continuous)",
 ),
 leitura=dict(
  tit="The hidden cost of free returns",
  texto="For many online shoppers, free returns have changed the way they buy. Instead of choosing one pair of jeans, they order three sizes, try them on at home and send back the ones that don't fit. In some countries, up to half of all clothes bought online are returned.\nIt sounds convenient — but it comes at a price. Every returned parcel has to be collected, transported, checked, cleaned and repackaged. That costs companies a lot of money, and the cost is often passed on to customers through higher prices. It's also bad for the environment: returns produce millions of tonnes of carbon dioxide every year, and a surprising number of returned items are never sold again. Some are sent to landfill because it's cheaper than checking and repackaging them.\nAs a result, several big fashion companies have started charging for returns. If you send something back, you'll pay a small fee — usually between one and four euros — unless you return it to a physical shop. Some customers are angry about this, but others say it's fair.\nSo what can shoppers do? Experts recommend checking size guides and reviews carefully before you order. If a website offers a \"virtual fitting\" tool, try it. And if you're not sure about a product, wait a day before you buy it. Many of us order things when we're bored or stressed and regret it as soon as the parcel arrives.\nAs one sustainability expert says: \"The greenest parcel is the one that's never sent.\"",
  perguntas=[
   ["Why do some shoppers order three sizes of the same jeans?", "to try them on at home and return the others", ["to try them on at home and return the others", "to give them to friends", "because they are cheaper"]],
   ["How are the costs of returns often passed on to customers?", "through higher prices", ["through higher prices", "through free gifts", "through faster delivery"]],
   ["What happens to some returned items?", "They are sent to landfill.", ["They are sent to landfill.", "They are given back to the customer.", "They are always sold again."]],
   ["When can you avoid paying the return fee?", "if you return it to a physical shop", ["if you return it to a physical shop", "if you order more", "if you pay by card"]],
   ["What do experts recommend if you're not sure about a product?", "waiting a day before you buy it", ["waiting a day before you buy it", "buying two", "ordering express delivery"]],
  ],
  glossario=[["convenient", "conveniente, prático", "cómodo", "easy and useful"], ["repackage", "reembalar", "reembalar", "put into a new package"], ["landfill", "aterro sanitário", "vertedero", "a place where rubbish is buried"], ["fee", "taxa", "tarifa", "money you pay for a service"], ["regret", "arrepender-se", "arrepentirse", "feel sorry you did something"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="A sua encomenda on-line está atrasada. Escreva uma mensagem para o atendimento da loja (cerca de 90 palavras). Explique o problema e diga o que vai acontecer se não for resolvido. Use o primeiro condicional (pelo menos duas vezes), unless, as soon as, by + dia e track.",
   es="Tu pedido online se ha retrasado. Escribe un mensaje al servicio de atención al cliente de la tienda (unas 90 palabras). Explica el problema y di qué pasará si no se resuelve. Usa el primer condicional (al menos dos veces), unless, as soon as, by + día y track.",
   en="Your online order is late. Write a message to the shop's customer service (about 90 words). Explain the problem and say what will happen if it isn't solved. Use the first conditional (at least twice), unless, as soon as, by + day and track."),
  min=80, usar=["If", "I'll", "unless", "as soon as", "by", "tracked"],
  modelo="Dear Customer Service,\nI ordered a desk lamp from your website on 3 March (order number 48271), but it still hasn't arrived. I paid for express delivery, which promised delivery in two days. I've tracked the parcel, but the website has said \"in transit\" for over a week. Could you please find out what has happened? If the lamp doesn't arrive by Friday, I'll need to cancel the order. I'd also like the delivery cost refunded, unless the lamp arrives this week. Please contact me as soon as you have any information.\nKind regards,\nPaulo Mendes",
  dicas=dict(pt="Dear Customer Service, · I ordered… from your website on… (order number…), but it still hasn't arrived · I paid for… · I've tracked the parcel, but… · Could you please find out…? · If… doesn't arrive by…, I'll… · I'd also like…, unless… · Please contact me as soon as… · Kind regards,", es="Dear Customer Service, · I ordered… from your website on… (order number…), but it still hasn't arrived · I paid for… · I've tracked the parcel, but… · Could you please find out…? · If… doesn't arrive by…, I'll… · I'd also like…, unless… · Please contact me as soon as… · Kind regards,", en="Dear Customer Service, · I ordered… from your website on… (order number…), but it still hasn't arrived · I paid for… · I've tracked the parcel, but… · Could you please find out…? · If… doesn't arrive by…, I'll… · I'd also like…, unless… · Please contact me as soon as… · Kind regards,"),
 ),
 ex=[
  ["My trainers still haven't ___.", "arrived", ["arrived", "arrive", "arriving"]],
  ["Have you ___ the parcel?", "tracked", ["tracked", "tracking", "track of"]],
  ["It says \"out for ___\".", "delivery", ["delivery", "deliver", "delivered"]],
  ["If it doesn't arrive ___ Friday, you should contact the shop.", "by", ["by", "until", "since"]],
  ["If they can't find it, I'___ ask for my money back.", "ll", ["ll", "d", "m"]],
  ["Did you pay ___ for express delivery?", "extra", ["extra", "more of", "excess"]],
  ["As soon as it ___, you'll forget all about it.", "arrives", ["arrives", "will arrive", "arrived"]],
  ["I'm sorry about the ___.", "delay", ["delay", "relay", "display"]],
  ["Your parcel was sent to the wrong ___.", "address", ["address", "addressee", "dress"]],
  ["I'm afraid that size is out of ___.", "stock", ["stock", "stuck", "store"]],
  ["When it's back in stock, we'll send it ___.", "immediately", ["immediately", "immediate", "immediacy"]],
  ["I won't wait more than a week ___ you refund the delivery cost.", "unless", ["unless", "if", "as soon as"]],
 ],
 ex2=[
  ["If you ___ before midnight, it'll arrive tomorrow.", "order", ["order", "will order", "ordered"]],
  ["If it arrives damaged, ___ us a photo.", "send", ["send", "sending", "sent"]],
  ["I'll call you when I ___ home.", "get", ["get", "will get", "got"]],
  ["They won't deliver ___ someone is at home to sign.", "unless", ["unless", "if", "when"]],
  ["We'll wait ___ six o'clock, then we'll leave.", "until", ["until", "by", "since"]],
  ["Please return the book ___ Monday at the latest.", "by", ["by", "until", "since"]],
  ["If it's out of stock, they ___ offer a different colour.", "might", ["might", "mighty", "may to"]],
  ["You can ___ your order on our website.", "track", ["track", "truck", "trick"]],
 ],
 falar=[
  ["My trainers still haven't arrived. I ordered them ten days ago!", "O meu tênis ainda não chegou. Encomendei há dez dias!", "¡Mis zapatillas todavía no han llegado! ¡Las pedí hace diez días!"],
  ["Have you tracked the parcel?", "Você rastreou a encomenda?", "¿Has hecho el seguimiento del paquete?"],
  ["If it doesn't arrive by Friday, you should contact the shop.", "Se não chegar até sexta, você deveria contatar a loja.", "Si no llega antes del viernes, deberías contactar con la tienda."],
  ["If they can't find it, I'll ask for my money back.", "Se não encontrarem, vou pedir o meu dinheiro de volta.", "Si no lo encuentran, pediré que me devuelvan el dinero."],
  ["Did you pay extra for express delivery?", "Você pagou a mais pela entrega expressa?", "¿Pagaste más por el envío urgente?"],
  ["As soon as it arrives, you'll forget all about it.", "Assim que chegar, você vai esquecer tudo isso.", "En cuanto llegue, te olvidarás de todo."],
  ["I'm sorry about the delay. Your parcel was sent to the wrong address.", "Sinto muito pelo atraso. A sua encomenda foi enviada para o endereço errado.", "Siento el retraso. Su paquete se envió a una dirección equivocada."],
  ["I'm afraid that size is out of stock.", "Infelizmente esse tamanho está esgotado.", "Me temo que esa talla está agotada."],
  ["When it's back in stock, we'll send it immediately.", "Quando voltar ao estoque, mandaremos imediatamente.", "Cuando vuelva a haber existencias, se la enviaremos enseguida."],
  ["I won't wait more than a week unless you refund the delivery cost.", "Não vou esperar mais de uma semana a não ser que vocês reembolsem o frete.", "No esperaré más de una semana a menos que me devuelvan los gastos de envío."],
 ],
 trans=[
  ["neg", "The parcel has arrived.", ["The parcel hasn't arrived.", "The parcel has not arrived."]],
  ["perg", "You paid extra for express delivery.", ["Did you pay extra for express delivery?"]],
  ["sujeito", "If it doesn't arrive by Friday, I'll contact the shop.", ["If it doesn't arrive by Friday, she'll contact the shop.", "If it doesn't arrive by Friday, she will contact the shop."], "she"],
  ["corrigir", "If it won't arrive by Friday, I'll ask for a refund.", ["If it doesn't arrive by Friday, I'll ask for a refund."]],
  ["corrigir", "As soon as it will arrive, I'll call you.", ["As soon as it arrives, I'll call you."]],
  ["corrigir", "I'll wait by six o'clock.", ["I'll wait until six o'clock."]],
  ["corrigir", "That size is out of store.", ["That size is out of stock."]],
  ["completar", "(…até sexta, no máximo) …___ Friday", ["by"]],
  ["completar", "(Assim que chegar,…) As ___ as it arrives, …", ["soon"]],
  ["completar", "(…esgotado) …out of ___", ["stock"]],
 ],
))

L.append(dict(
 id=767, tit="I shouldn't have bought it", pt="Arrependimentos com dinheiro: should have / shouldn't have + particípio, impulse buy, regret", es="Arrepentimientos con el dinero: should have / shouldn't have + participio, impulse buy, regret", en="Money regrets: should have / shouldn't have + past participle, impulse buy, regret",
 cenas=[dict(pt="A compra por impulso", es="La compra por impulso", en="The impulse buy"), dict(pt="As férias caras", es="Las vacaciones caras", en="The expensive holiday")],
 dlg=[
  ["Zoe", "What's that enormous box?", "O que é essa caixa enorme?", "¿Qué es esa caja enorme?"],
  ["Ivan", "A coffee machine. It was on special offer, so I bought it.", "Uma máquina de café. Estava em promoção, então comprei.", "Una cafetera. Estaba de oferta, así que la compré."],
  ["Zoe", "But you don't even drink coffee!", "Mas você nem toma café!", "¡Pero si tú ni siquiera tomas café!"],
  ["Ivan", "I know. It was an impulse buy. I shouldn't have bought it.", "Eu sei. Foi uma compra por impulso. Eu não deveria ter comprado.", "Lo sé. Fue una compra por impulso. No debería haberla comprado."],
  ["Zoe", "How much did it cost?", "Quanto custou?", "¿Cuánto costó?"],
  ["Ivan", "Three hundred euros. I should have thought about it first.", "Trezentos euros. Eu deveria ter pensado antes.", "Trescientos euros. Debería haberlo pensado antes."],
  ["Zoe", "Can you send it back?", "Dá para devolver?", "¿Puedes devolverla?"],
  ["Ivan", "Yes, I've got fourteen days. I'll do it tomorrow — I really regret buying it.", "Sim, tenho catorze dias. Vou devolver amanhã — me arrependo muito de ter comprado.", "Sí, tengo catorce días. Lo haré mañana: me arrepiento mucho de haberla comprado."],
 ],
 cena2=[
  ["Zoe", "How was your holiday in Ibiza?", "Como foram as férias em Ibiza?", "¿Qué tal tus vacaciones en Ibiza?"],
  ["Ivan", "Amazing, but so expensive! We should have booked the flights earlier.", "Incríveis, mas muito caras! A gente deveria ter reservado os voos antes.", "¡Increíbles, pero carísimas! Deberíamos haber reservado los vuelos antes."],
  ["Zoe", "And the hotel?", "E o hotel?", "¿Y el hotel?"],
  ["Ivan", "We shouldn't have stayed by the beach. Everything there costs double!", "A gente não deveria ter ficado perto da praia. Tudo lá custa o dobro!", "No deberíamos habernos alojado junto a la playa. ¡Allí todo cuesta el doble!"],
 ],
 voc=[
  ["enormous", "enorme", "enorme", "very big"],
  ["on special offer", "em promoção", "de oferta", "cheaper than usual for a short time"],
  ["not even", "nem", "ni siquiera", "used for surprise"],
  ["impulse buy", "compra por impulso", "compra por impulso", "something bought without thinking"],
  ["shouldn't have bought", "não deveria ter comprado", "no debería haber comprado", "it was a mistake to buy"],
  ["should have thought", "deveria ter pensado", "debería haberlo pensado", "it would have been better to think"],
  ["first", "antes", "antes", "before doing something"],
  ["send back", "devolver", "devolver", "return by post"],
  ["regret + -ing", "arrepender-se de", "arrepentirse de", "feel sorry about doing"],
  ["so expensive", "muito caro", "carísimo", "very expensive"],
  ["book", "reservar", "reservar", "arrange in advance"],
  ["earlier", "antes, mais cedo", "antes", "at an earlier time"],
  ["by the beach", "perto da praia", "junto a la playa", "next to the beach"],
  ["cost double", "custar o dobro", "costar el doble", "be twice the price"],
  ["mistake", "erro", "error", "something done wrong"],
  ["think twice", "pensar duas vezes", "pensárselo dos veces", "think carefully before doing"],
 ],
 gram=dict(
  pt="<b>should have + particípio</b> = deveria ter (não fez → erro)<br>• <i>I <b>should have thought</b> about it first.</i> (não pensei)<br>• <i>We <b>should have booked</b> the flights earlier.</i> (não reservamos)" + HR +
     "<b>shouldn't have + particípio</b> = não deveria ter (fez → erro)<br>• <i>I <b>shouldn't have bought</b> it.</i> (comprei)<br>• <i>We <b>shouldn't have stayed</b> by the beach.</i>" + HR +
     "<b>Pronúncia e forma</b><br>• Fala: <i>should've</i> /ˈʃʊdəv/ · <i>shouldn't've</i><br>• ✘ <i>should of bought</i> (erro comum de escrita!) → ✔ <i>should have bought</i><br>• ✘ <i>should have buy</i> → ✔ <i>should have <b>bought</b></i>" + HR +
     "<b>regret</b><br>• <i>I regret <b>buying</b> it.</i> = me arrependo de ter comprado<br>• <i>I regret <b>not saving</b> more.</i> = me arrependo de não ter economizado",
  es="<b>should have + participio</b> = debería haber (no lo hizo → error)<br>• <i>I <b>should have thought</b> about it first.</i> (no lo pensé)<br>• <i>We <b>should have booked</b> the flights earlier.</i> (no reservamos)" + HR +
     "<b>shouldn't have + participio</b> = no debería haber (lo hizo → error)<br>• <i>I <b>shouldn't have bought</b> it.</i> (lo compré)<br>• <i>We <b>shouldn't have stayed</b> by the beach.</i>" + HR +
     "<b>Pronunciación y forma</b><br>• Al hablar: <i>should've</i> /ˈʃʊdəv/ · <i>shouldn't've</i><br>• ✘ <i>should of bought</i> (¡error típico al escribir!) → ✔ <i>should have bought</i><br>• ✘ <i>should have buy</i> → ✔ <i>should have <b>bought</b></i>" + HR +
     "<b>regret</b><br>• <i>I regret <b>buying</b> it.</i> = me arrepiento de haberlo comprado<br>• <i>I regret <b>not saving</b> more.</i> = me arrepiento de no haber ahorrado",
  en="<i>should have + pp</i> = you didn't, it was a mistake" + HR +
     "<i>shouldn't have + pp</i> = you did, it was a mistake" + HR +
     "<i>should've</i> · ✘ <i>should of</i> · ✘ <i>should have buy</i>" + HR +
     "<i>regret + -ing · regret not + -ing</i>",
 ),
 leitura=dict(
  tit="My biggest money mistakes",
  texto="We asked readers to tell us about the worst financial decisions they have ever made — and what they learnt from them.\n\"When I got my first job, I signed up for a car loan without reading the contract properly. The interest rate was huge, and I ended up paying almost twice the price of the car. I should have compared offers from different banks. Now I never sign anything without reading the small print.\" — Ricardo, 31\n\"I spent most of my twenties renting expensive flats in the city centre because I wanted to be near the bars and restaurants. I don't regret having fun, but I should have saved at least a little every month. Friends who did are now buying their own homes.\" — Hannah, 38\n\"I bought shares in a company because everyone on social media was talking about it. Two months later, they had lost 80 per cent of their value. I shouldn't have invested money I couldn't afford to lose, and I definitely shouldn't have trusted strangers on the internet!\" — Tom, 26\n\"My mistake was a small one, but it happened every day. I bought a coffee and a pastry on my way to work for five years. One day I calculated it: more than 6,000 euros! I'm not saying people shouldn't treat themselves, but I should have made coffee at home most days.\" — Lucía, 34\nThe good news? All of our readers said that their mistakes taught them valuable lessons. As Hannah put it: \"It's never too late to start doing the right thing.\"",
  perguntas=[
   ["What was Ricardo's mistake?", "He signed a car loan without reading the contract.", ["He signed a car loan without reading the contract.", "He bought shares.", "He rented an expensive flat."]],
   ["What does Hannah regret?", "not saving a little every month", ["not saving a little every month", "having fun", "buying a house"]],
   ["Why did Tom buy shares?", "Everyone on social media was talking about the company.", ["Everyone on social media was talking about the company.", "His bank recommended them.", "His father worked there."]],
   ["How much did Lucía spend on coffee and pastries in five years?", "more than 6,000 euros", ["more than 6,000 euros", "about 600 euros", "about 60 euros"]],
   ["What did all the readers say?", "Their mistakes taught them valuable lessons.", ["Their mistakes taught them valuable lessons.", "They have no regrets.", "They will never spend money again."]],
  ],
  glossario=[["interest rate", "taxa de juros", "tipo de interés", "the extra percentage you pay on a loan"], ["share", "ação (de empresa)", "acción", "a part of a company that you can buy"], ["value", "valor", "valor", "how much something is worth"], ["pastry", "doce, folhado", "bollo", "a small cake"], ["treat yourself", "se dar um agrado", "darse un capricho", "buy something nice for yourself"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva sobre um erro com dinheiro que você (ou alguém que você conhece) cometeu (cerca de 100 palavras). O que aconteceu? O que deveria ou não deveria ter feito? O que aprendeu? Use should have, shouldn't have (pelo menos duas vezes cada), regret + -ing e impulse buy ou on special offer.",
   es="Escribe sobre un error con el dinero que cometiste tú (o alguien que conoces) (unas 100 palabras). ¿Qué pasó? ¿Qué debería o no debería haber hecho? ¿Qué aprendiste? Usa should have, shouldn't have (al menos dos veces cada uno), regret + -ing e impulse buy u on special offer.",
   en="Write about a money mistake you (or someone you know) made (about 100 words). What happened? What should or shouldn't you have done? What did you learn? Use should have, shouldn't have (at least twice each), regret + -ing and impulse buy or on special offer."),
  min=90, usar=["should have", "shouldn't have", "regret", "on special offer"],
  modelo="Last year I bought a very expensive gaming laptop. It was on special offer for one day only, so I didn't think twice. I shouldn't have bought it so quickly. I should have checked the reviews first, because the battery only lasted two hours. I also shouldn't have paid with my credit card, because I couldn't pay it all back that month. I should have waited and saved up for a few months instead. Now I regret spending so much on something I only use at home. The lesson? When something is \"today only\", I wait until tomorrow!",
  dicas=dict(pt="Last year I bought… · It was on special offer…, so I didn't think twice · I shouldn't have… so quickly · I should have… first, because… · I also shouldn't have…, because… · I should have… instead · Now I regret + -ing… · The lesson? …", es="Last year I bought… · It was on special offer…, so I didn't think twice · I shouldn't have… so quickly · I should have… first, because… · I also shouldn't have…, because… · I should have… instead · Now I regret + -ing… · The lesson? …", en="Last year I bought… · It was on special offer…, so I didn't think twice · I shouldn't have… so quickly · I should have… first, because… · I also shouldn't have…, because… · I should have… instead · Now I regret + -ing… · The lesson? …"),
 ),
 ex=[
  ["What's that ___ box?", "enormous", ["enormous", "enormity", "enormously"]],
  ["It was on special ___, so I bought it.", "offer", ["offer", "office", "officer"]],
  ["But you don't ___ drink coffee!", "even", ["even", "ever", "every"]],
  ["It was an ___ buy.", "impulse", ["impulse", "impulsive of", "impose"]],
  ["I shouldn't have ___ it.", "bought", ["bought", "buy", "brought"]],
  ["I should have ___ about it first.", "thought", ["thought", "think", "taught"]],
  ["Can you send it ___?", "back", ["back", "off", "again of"]],
  ["I really regret ___ it.", "buying", ["buying", "to buy", "buy"]],
  ["We should have ___ the flights earlier.", "booked", ["booked", "book", "booking"]],
  ["We shouldn't have ___ by the beach.", "stayed", ["stayed", "stay", "staying"]],
  ["Everything there costs ___!", "double", ["double", "twice of", "doubled"]],
  ["Amazing, but ___ expensive!", "so", ["so", "such", "too much"]],
 ],
 ex2=[
  ["You ___ have told me! I would have helped you.", "should", ["should", "shouldn't", "must"]],
  ["I'm so tired. I ___ have gone to bed so late.", "shouldn't", ["shouldn't", "should", "mustn't of"]],
  ["She should have ___ the bus. Now she's late.", "taken", ["taken", "took", "take"]],
  ["They regret not ___ more when they were young.", "saving", ["saving", "to save", "save"]],
  ["We should ___ left earlier. We missed the start.", "have", ["have", "of", "had"]],
  ["You shouldn't have ___ so much. You'll feel sick.", "eaten", ["eaten", "ate", "eat"]],
  ["Before you sign anything, think ___.", "twice", ["twice", "double", "two"]],
  ["Buying that car was a big ___.", "mistake", ["mistake", "mistaken", "mist"]],
 ],
 falar=[
  ["What's that enormous box?", "O que é essa caixa enorme?", "¿Qué es esa caja enorme?"],
  ["A coffee machine. It was on special offer, so I bought it.", "Uma máquina de café. Estava em promoção, então comprei.", "Una cafetera. Estaba de oferta, así que la compré."],
  ["But you don't even drink coffee!", "Mas você nem toma café!", "¡Pero si tú ni siquiera tomas café!"],
  ["It was an impulse buy. I shouldn't have bought it.", "Foi uma compra por impulso. Eu não deveria ter comprado.", "Fue una compra por impulso. No debería haberla comprado."],
  ["Three hundred euros. I should have thought about it first.", "Trezentos euros. Eu deveria ter pensado antes.", "Trescientos euros. Debería haberlo pensado antes."],
  ["I've got fourteen days. I really regret buying it.", "Tenho catorze dias. Me arrependo muito de ter comprado.", "Tengo catorce días. Me arrepiento mucho de haberla comprado."],
  ["How was your holiday in Ibiza?", "Como foram as férias em Ibiza?", "¿Qué tal tus vacaciones en Ibiza?"],
  ["Amazing, but so expensive! We should have booked the flights earlier.", "Incríveis, mas muito caras! A gente deveria ter reservado os voos antes.", "¡Increíbles, pero carísimas! Deberíamos haber reservado los vuelos antes."],
  ["We shouldn't have stayed by the beach.", "A gente não deveria ter ficado perto da praia.", "No deberíamos habernos alojado junto a la playa."],
  ["Everything there costs double!", "Tudo lá custa o dobro!", "¡Allí todo cuesta el doble!"],
 ],
 trans=[
  ["neg", "I should have bought it.", ["I shouldn't have bought it.", "I should not have bought it."]],
  ["perg", "We should have booked the flights earlier.", ["Should we have booked the flights earlier?"]],
  ["sujeito", "I regret buying the coffee machine.", ["He regrets buying the coffee machine."], "He"],
  ["corrigir", "I should of thought about it first.", ["I should have thought about it first.", "I should've thought about it first."]],
  ["corrigir", "We shouldn't have stay by the beach.", ["We shouldn't have stayed by the beach."]],
  ["corrigir", "I regret to buy that coffee machine.", ["I regret buying that coffee machine."]],
  ["corrigir", "You should have tell me.", ["You should have told me."]],
  ["completar", "(Eu não deveria ter comprado.) I ___ have bought it.", ["shouldn't"]],
  ["completar", "(Deveria ter pensado antes.) I should have ___ about it first.", ["thought"]],
  ["completar", "(Me arrependo de ter comprado.) I regret ___ it.", ["buying"]],
 ],
))

L.append(dict(
 id=768, tit="If I didn't buy so much, I'd save a fortune", pt="Consumo consciente: segundo condicional, there's no point + -ing, second-hand, instead of", es="Consumo consciente: segundo condicional, there's no point + -ing, second-hand, instead of", en="Mindful shopping: second conditional, there's no point + -ing, second-hand, instead of",
 cenas=[dict(pt="O armário lotado", es="El armario lleno", en="The full wardrobe"), dict(pt="O desafio", es="El reto", en="The challenge")],
 dlg=[
  ["Clara", "Look at my wardrobe! I've got nothing to wear.", "Olha o meu guarda-roupa! Não tenho nada para vestir.", "¡Mira mi armario! No tengo nada que ponerme."],
  ["Ruth", "Nothing to wear? It's full! Half these clothes still have labels on them.", "Nada para vestir? Está lotado! Metade dessas roupas ainda está com etiqueta.", "¿Nada que ponerte? ¡Está lleno! La mitad de esta ropa todavía lleva la etiqueta."],
  ["Clara", "I know. If I didn't buy so many clothes, I'd save a fortune.", "Eu sei. Se eu não comprasse tanta roupa, economizaria uma fortuna.", "Lo sé. Si no comprara tanta ropa, ahorraría una fortuna."],
  ["Ruth", "There's no point buying things you never wear.", "Não adianta comprar coisas que você nunca usa.", "No tiene sentido comprar cosas que nunca te pones."],
  ["Clara", "What would you do if you were me?", "O que você faria se fosse eu?", "¿Qué harías tú en mi lugar?"],
  ["Ruth", "I'd sell the new ones online and give the rest to a charity shop.", "Eu venderia as novas on-line e daria o resto para um brechó beneficente.", "Vendería las nuevas por internet y daría el resto a una tienda solidaria."],
  ["Clara", "And then?", "E depois?", "¿Y luego?"],
  ["Ruth", "Then buy second-hand instead of new. It's cheaper and better for the planet.", "Depois compre de segunda mão em vez de novo. É mais barato e melhor para o planeta.", "Luego compra de segunda mano en lugar de nuevo. Es más barato y mejor para el planeta."],
 ],
 cena2=[
  ["Ruth", "Let's do a challenge: no new clothes for three months.", "Vamos fazer um desafio: nada de roupa nova por três meses.", "Hagamos un reto: nada de ropa nueva durante tres meses."],
  ["Clara", "Three months? If I tried that, I'd go crazy!", "Três meses? Se eu tentasse isso, ficaria louca!", "¿Tres meses? ¡Si lo intentara, me volvería loca!"],
  ["Ruth", "You wouldn't! And if you really needed something, you could borrow it from me.", "Não ficaria! E se você realmente precisasse de algo, poderia pegar emprestado comigo.", "¡Qué va! Y si de verdad necesitaras algo, podrías pedírmelo prestado."],
  ["Clara", "OK, deal. But you're not allowed to buy any shoes!", "Tá, combinado. Mas você não pode comprar nenhum sapato!", "Vale, trato hecho. ¡Pero tú no puedes comprarte zapatos!"],
 ],
 voc=[
  ["wardrobe", "guarda-roupa", "armario", "a cupboard for clothes"],
  ["nothing to wear", "nada para vestir", "nada que ponerse", "no suitable clothes"],
  ["label", "etiqueta", "etiqueta", "a small piece of paper with the price"],
  ["save a fortune", "economizar uma fortuna", "ahorrar una fortuna", "save a lot of money"],
  ["there's no point + -ing", "não adianta", "no tiene sentido", "it's useless to"],
  ["If you were me", "Se você fosse eu", "En mi lugar", "imagining you are me"],
  ["sell online", "vender on-line", "vender por internet", "sell on a website"],
  ["charity shop", "brechó beneficente", "tienda solidaria", "a shop that sells used things for charity"],
  ["second-hand", "de segunda mão", "de segunda mano", "used before"],
  ["instead of", "em vez de", "en lugar de", "in place of"],
  ["the planet", "o planeta", "el planeta", "the Earth"],
  ["challenge", "desafio", "reto", "a difficult task"],
  ["go crazy", "ficar louco", "volverse loco", "become mad"],
  ["You wouldn't!", "Não ficaria!", "¡Qué va!", "that wouldn't happen"],
  ["Deal.", "Combinado.", "Trato hecho.", "I agree"],
  ["not allowed to", "não pode", "no poder", "not have permission to"],
 ],
 gram=dict(
  pt="<b>Segundo condicional</b> (situação imaginária ou improvável)<br>• <i><b>If</b> I <b>didn't buy</b> so much, I<b>'d save</b> a fortune.</i><br>• <i>If</i> + passado simples, <i>would / could</i> + verbo<br>• <i>If I tried that, I'd go crazy! · If you needed something, you <b>could</b> borrow it.</i>" + HR +
     "<b>Perguntas e conselhos</b><br>• <i>What <b>would</b> you do if you <b>were</b> me?</i><br>• <i>If I were you, I'd sell them online.</i><br>• ✘ <i>If I would buy less, I would…</i> → ✔ <i>If I bought less, I would…</i>" + HR +
     "<b>1º × 2º condicional</b><br>• <i>If I <b>save</b> 100 euros, I<b>'ll buy</b> it.</i> (real, possível)<br>• <i>If I <b>won</b> the lottery, I<b>'d buy</b> a house.</i> (imaginário)" + HR +
     "<b>there's no point / instead of + -ing</b><br>• <i>There's no point <b>buying</b> things you never wear.</i><br>• <i>Buy second-hand <b>instead of</b> new. · …instead of <b>buying</b> new.</i>",
  es="<b>Segundo condicional</b> (situación imaginaria o poco probable)<br>• <i><b>If</b> I <b>didn't buy</b> so much, I<b>'d save</b> a fortune.</i><br>• <i>If</i> + pasado simple, <i>would / could</i> + verbo<br>• <i>If I tried that, I'd go crazy! · If you needed something, you <b>could</b> borrow it.</i>" + HR +
     "<b>Preguntas y consejos</b><br>• <i>What <b>would</b> you do if you <b>were</b> me?</i><br>• <i>If I were you, I'd sell them online.</i><br>• ✘ <i>If I would buy less, I would…</i> → ✔ <i>If I bought less, I would…</i>" + HR +
     "<b>1.º × 2.º condicional</b><br>• <i>If I <b>save</b> 100 euros, I<b>'ll buy</b> it.</i> (real, posible)<br>• <i>If I <b>won</b> the lottery, I<b>'d buy</b> a house.</i> (imaginario)" + HR +
     "<b>there's no point / instead of + -ing</b><br>• <i>There's no point <b>buying</b> things you never wear.</i><br>• <i>Buy second-hand <b>instead of</b> new. · …instead of <b>buying</b> new.</i>",
  en="<i>If I didn't buy so much, I'd save…</i> (if + past, would / could)" + HR +
     "<i>What would you do if you were me?</i> ✘ <i>If I would…</i>" + HR +
     "1st (real) × 2nd (imaginary)" + HR +
     "<i>There's no point + -ing · instead of + -ing</i>",
 ),
 leitura=dict(
  tit="A year without buying new clothes",
  texto="Two years ago, Sofia Marques, a 29-year-old teacher from Lisbon, looked at her bank statement and was shocked. She had spent more than 2,000 euros on clothes in twelve months — and she couldn't remember buying half of them. \"My wardrobe was full, but I always felt I had nothing to wear,\" she says. So she set herself a challenge: one whole year without buying any new clothes.\nThe rules were simple. She could buy second-hand clothes, swap with friends or repair what she already had, but nothing new from a shop or website.\nThe first two months were the hardest. \"I unsubscribed from all the fashion newsletters and deleted the shopping apps from my phone,\" she explains. \"There was no point making it difficult for myself.\" Instead of shopping at weekends, she started going to swap events, where people bring clothes they no longer wear and exchange them.\nBy the middle of the year, something had changed. \"I started to really look at what I owned. I found clothes I'd forgotten about and learnt to combine them in new ways. I also learnt to sew, so I could fix small holes instead of throwing things away.\"\nAt the end of the year, Sofia had saved over 1,500 euros. But she says the biggest change was in her attitude. \"Before, if I felt bored or sad, I'd go shopping. Now I go for a walk or call a friend.\"\nWould she do it again? \"I don't need to,\" she laughs. \"If I bought something new now, I'd think about it for weeks first!\"",
  perguntas=[
   ["Why was Sofia shocked when she looked at her bank statement?", "She had spent over 2,000 euros on clothes.", ["She had spent over 2,000 euros on clothes.", "She had no money left.", "Someone had stolen from her."]],
   ["What was she allowed to do during the challenge?", "buy second-hand clothes", ["buy second-hand clothes", "buy new clothes online", "buy one new item a month"]],
   ["What happens at swap events?", "People exchange clothes they no longer wear.", ["People exchange clothes they no longer wear.", "People sell new clothes.", "People learn to sew."]],
   ["How much did Sofia save?", "over 1,500 euros", ["over 1,500 euros", "about 200 euros", "nothing"]],
   ["What does she do now when she feels bored or sad?", "goes for a walk or calls a friend", ["goes for a walk or calls a friend", "goes shopping", "watches fashion videos"]],
  ],
  glossario=[["bank statement", "extrato bancário", "extracto bancario", "a list of payments from your account"], ["swap", "trocar", "intercambiar", "exchange one thing for another"], ["unsubscribe", "cancelar a inscrição", "darse de baja", "stop receiving emails"], ["sew", "costurar", "coser", "join cloth with a needle"], ["attitude", "atitude", "actitud", "the way you think and feel"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Responda à pergunta de um fórum (cerca de 100 palavras): \"If you had to stop buying one thing for a year, what would it be and why?\" Use o segundo condicional (pelo menos três vezes), there's no point + -ing e instead of + -ing.",
   es="Responde a la pregunta de un foro (unas 100 palabras): \"If you had to stop buying one thing for a year, what would it be and why?\" Usa el segundo condicional (al menos tres veces), there's no point + -ing e instead of + -ing.",
   en="Answer this forum question (about 100 words): \"If you had to stop buying one thing for a year, what would it be and why?\" Use the second conditional (at least three times), there's no point + -ing and instead of + -ing."),
  min=90, usar=["If I", "I'd", "would", "There's no point", "instead of"],
  modelo="If I had to stop buying one thing for a year, it would be takeaway food. At the moment I order dinner at least three times a week because I'm too tired to cook. If I cooked at home instead, I'd save about a hundred euros a month. I would probably eat more healthily, too. There's no point spending so much money on food that arrives cold anyway! If I had more time at weekends, I'd prepare meals for the week. I could also invite friends round instead of going out to restaurants. Honestly, I think it would be a really good challenge for me.",
  dicas=dict(pt="If I had to stop buying… for a year, it would be… · At the moment I… · If I… instead, I'd save… · I would probably… · There's no point + -ing… · If I had more…, I'd… · I could also… instead of + -ing… · I think it would be…", es="If I had to stop buying… for a year, it would be… · At the moment I… · If I… instead, I'd save… · I would probably… · There's no point + -ing… · If I had more…, I'd… · I could also… instead of + -ing… · I think it would be…", en="If I had to stop buying… for a year, it would be… · At the moment I… · If I… instead, I'd save… · I would probably… · There's no point + -ing… · If I had more…, I'd… · I could also… instead of + -ing… · I think it would be…"),
 ),
 ex=[
  ["Look at my ___!", "wardrobe", ["wardrobe", "warehouse", "wardrobes of"]],
  ["I've got nothing to ___.", "wear", ["wear", "where", "ware"]],
  ["Half these clothes still have ___ on them.", "labels", ["labels", "tables", "levels"]],
  ["If I didn't buy so many clothes, I'd ___ a fortune.", "save", ["save", "saved", "saving"]],
  ["There's no point ___ things you never wear.", "buying", ["buying", "to buy", "buy"]],
  ["Honestly, what would you do if you ___ in my position?", "were", ["were", "are", "would be"]],
  ["I'd sell the new ones online and give the rest to a ___ shop.", "charity", ["charity", "charter", "cherry"]],
  ["Buy second-hand ___ of new.", "instead", ["instead", "rather", "despite"]],
  ["Let's do a ___: no new clothes for three months.", "challenge", ["challenge", "change", "chance"]],
  ["If I ___ that, I'd go crazy!", "tried", ["tried", "try", "would try"]],
  ["If you really needed something, you ___ borrow it from me.", "could", ["could", "can", "will"]],
  ["You're not ___ to buy any shoes!", "allowed", ["allowed", "aloud", "allow"]],
 ],
 ex2=[
  ["If I ___ the lottery, I'd travel round the world.", "won", ["won", "win", "would win"]],
  ["If she had more money, she ___ buy a flat.", "would", ["would", "will", "is"]],
  ["What ___ you do with a million euros?", "would", ["would", "will", "did"]],
  ["If we ___ near the sea, we'd go swimming every day.", "lived", ["lived", "live", "would live"]],
  ["There's no point ___ about it now. It's too late.", "worrying", ["worrying", "to worry", "worry"]],
  ["I walk to work instead of ___ the bus.", "taking", ["taking", "to take", "take"]],
  ["This jacket is ___. My sister wore it before me.", "second-hand", ["second-hand", "secondary", "second of"]],
  ["If I ___ you, I'd return it.", "were", ["were", "am", "be"]],
 ],
 falar=[
  ["Look at my wardrobe! I've got nothing to wear.", "Olha o meu guarda-roupa! Não tenho nada para vestir.", "¡Mira mi armario! No tengo nada que ponerme."],
  ["Half these clothes still have labels on them.", "Metade dessas roupas ainda está com etiqueta.", "La mitad de esta ropa todavía lleva la etiqueta."],
  ["If I didn't buy so many clothes, I'd save a fortune.", "Se eu não comprasse tanta roupa, economizaria uma fortuna.", "Si no comprara tanta ropa, ahorraría una fortuna."],
  ["There's no point buying things you never wear.", "Não adianta comprar coisas que você nunca usa.", "No tiene sentido comprar cosas que nunca te pones."],
  ["What would you do if you were me?", "O que você faria se fosse eu?", "¿Qué harías tú en mi lugar?"],
  ["I'd sell the new ones online and give the rest to a charity shop.", "Eu venderia as novas on-line e daria o resto para um brechó beneficente.", "Vendería las nuevas por internet y daría el resto a una tienda solidaria."],
  ["Buy second-hand instead of new. It's cheaper and better for the planet.", "Compre de segunda mão em vez de novo. É mais barato e melhor para o planeta.", "Compra de segunda mano en lugar de nuevo. Es más barato y mejor para el planeta."],
  ["Let's do a challenge: no new clothes for three months.", "Vamos fazer um desafio: nada de roupa nova por três meses.", "Hagamos un reto: nada de ropa nueva durante tres meses."],
  ["Three months? If I tried that, I'd go crazy!", "Três meses? Se eu tentasse isso, ficaria louca!", "¿Tres meses? ¡Si lo intentara, me volvería loca!"],
  ["If you really needed something, you could borrow it from me.", "Se você realmente precisasse de algo, poderia pegar emprestado comigo.", "Si de verdad necesitaras algo, podrías pedírmelo prestado."],
 ],
 trans=[
  ["neg", "I'd save a fortune.", ["I wouldn't save a fortune.", "I would not save a fortune."]],
  ["perg", "You would sell them online.", ["Would you sell them online?"]],
  ["sujeito", "If I didn't buy so many clothes, I'd save a fortune.", ["If she didn't buy so many clothes, she'd save a fortune.", "If she didn't buy so many clothes, she would save a fortune."], "she"],
  ["corrigir", "If I would buy less, I would save money.", ["If I bought less, I would save money.", "If I bought less, I'd save money."]],
  ["corrigir", "There's no point to buy things you never wear.", ["There's no point buying things you never wear."]],
  ["corrigir", "Buy second-hand instead of buy new.", ["Buy second-hand instead of buying new."]],
  ["corrigir", "If I am you, I'd sell them.", ["If I were you, I'd sell them."]],
  ["completar", "(Não adianta comprar…) There's no ___ buying…", ["point"]],
  ["completar", "(…em vez de novo) …___ of new", ["instead"]],
  ["completar", "(O que você faria se fosse eu?) What would you do if you ___ me?", ["were"]],
 ],
))

L.append(dict(
 id=769, tit="Reading and writing: money-saving tips for a friend", pt="Leitura e escrita: e-mail informal com dicas para economizar numa cidade nova", es="Lectura y escritura: correo informal con consejos para ahorrar en una ciudad nueva", en="Reading and writing: an informal email with money-saving tips for a new city",
 cenas=[dict(pt="A mudança para Londres", es="La mudanza a Londres", en="Moving to London"), dict(pt="Planejando o e-mail", es="Planeando el correo", en="Planning the email")],
 dlg=[
  ["Kim", "Guess what? I've got a place at a university in London!", "Adivinha? Consegui uma vaga numa universidade em Londres!", "¿Sabes qué? ¡Me han dado plaza en una universidad de Londres!"],
  ["Dev", "Congratulations! But London's really expensive. How will you manage?", "Parabéns! Mas Londres é caríssima. Como você vai se virar?", "¡Enhorabuena! Pero Londres es carísimo. ¿Cómo te las vas a arreglar?"],
  ["Kim", "I'm a bit worried, to be honest. You lived there for two years, didn't you?", "Estou um pouco preocupada, para ser sincera. Você morou lá por dois anos, não foi?", "Estoy un poco preocupada, la verdad. Tú viviste allí dos años, ¿no?"],
  ["Dev", "Yes. I learnt lots of ways to save money. I'll send you an email with some tips.", "Sim. Aprendi várias formas de economizar. Vou te mandar um e-mail com algumas dicas.", "Sí. Aprendí muchas formas de ahorrar. Te mandaré un correo con algunos consejos."],
  ["Kim", "That would be amazing. Especially about transport and food.", "Seria incrível. Principalmente sobre transporte e comida.", "Sería genial. Sobre todo sobre transporte y comida."],
  ["Dev", "Sure. And accommodation — that's where most students spend too much.", "Claro. E moradia — é onde a maioria dos estudantes gasta demais.", "Claro. Y alojamiento: ahí es donde más gastan la mayoría de los estudiantes."],
  ["Kim", "Thanks! When you write, keep it simple. My English isn't perfect yet.", "Obrigada! Quando escrever, escreva de forma simples. O meu inglês ainda não é perfeito.", "¡Gracias! Cuando escribas, hazlo sencillo. Mi inglés todavía no es perfecto."],
  ["Dev", "Don't worry. If you've got questions, just ask.", "Não se preocupe. Se tiver dúvidas, é só perguntar.", "No te preocupes. Si tienes dudas, pregúntame."],
 ],
 cena2=[
  ["Dev", "How should I organise the email?", "Como devo organizar o e-mail?", "¿Cómo organizo el correo?"],
  ["Teacher", "Start with a friendly opening, then give one topic per paragraph.", "Comece com uma abertura simpática, depois dê um tema por parágrafo.", "Empieza con un saludo cercano y luego un tema por párrafo."],
  ["Dev", "Can I use contractions and phrasal verbs?", "Posso usar contrações e phrasal verbs?", "¿Puedo usar contracciones y phrasal verbs?"],
  ["Teacher", "Of course. It's to a friend, so informal is perfect.", "Claro. É para uma amiga, então informal é perfeito.", "Claro. Es para una amiga, así que lo informal es perfecto."],
 ],
 voc=[
  ["Guess what?", "Adivinha?", "¿Sabes qué?", "used before surprising news"],
  ["get a place at", "conseguir uma vaga em", "conseguir plaza en", "be accepted by (a university)"],
  ["manage", "se virar", "arreglárselas", "be able to deal with a difficult situation"],
  ["worried", "preocupado", "preocupado", "anxious"],
  ["tips", "dicas", "consejos", "useful advice"],
  ["transport", "transporte", "transporte", "buses, trains etc."],
  ["accommodation", "moradia, acomodação", "alojamiento", "a place to live"],
  ["keep it simple", "escrever de forma simples", "hacerlo sencillo", "don't make it complicated"],
  ["just ask", "é só perguntar", "pregúntame", "don't hesitate to ask"],
  ["organise", "organizar", "organizar", "put in order"],
  ["opening", "abertura", "saludo, inicio", "the first part"],
  ["topic", "tema", "tema", "subject"],
  ["contraction", "contração", "contracción", "a short form like I'm"],
  ["informal", "informal", "informal", "relaxed, not official"],
  ["student discount", "desconto de estudante", "descuento de estudiante", "a lower price for students"],
  ["flatshare", "apartamento dividido", "piso compartido", "a flat you share with others"],
 ],
 gram=dict(
  pt="<b>E-mail informal com dicas</b><br>• Abertura: <i>Hi Kim, · Great to hear from you! · Congratulations again!</i><br>• Apresentar o tema: <i>You asked me about… so here are some tips.</i><br>• Um parágrafo por tema: <i>Accommodation · Transport · Food</i><br>• Fecho: <i>Hope this helps! · Let me know if you've got any questions. · Good luck! · Love / Take care / Speak soon</i>" + HR +
     "<b>Dar conselhos de forma variada</b><br>• <i>Definitely… · Don't… · Make sure you… · It's worth + -ing · I'd recommend + -ing · If I were you, I'd… · Why not…?</i>" + HR +
     "<b>Condicionais nas dicas</b><br>• 1º: <i>If you <b>get</b> a student card, you<b>'ll save</b> 30%.</i><br>• 2º: <i>If I <b>did</b> it again, I<b>'d live</b> further out.</i><br>• Imperativo: <i>If you're hungry after 8 p.m., <b>go</b> to the supermarket — everything's reduced.</i>" + HR +
     "<b>Estilo informal</b><br>• Contrações: <i>you'll · it's · don't</i> · phrasal verbs: <i>pick up · eat out · run out of</i><br>• Travessões e exclamações: <i>— trust me! · It's a lifesaver!</i>",
  es="<b>Correo informal con consejos</b><br>• Inicio: <i>Hi Kim, · Great to hear from you! · Congratulations again!</i><br>• Presentar el tema: <i>You asked me about… so here are some tips.</i><br>• Un párrafo por tema: <i>Accommodation · Transport · Food</i><br>• Cierre: <i>Hope this helps! · Let me know if you've got any questions. · Good luck! · Love / Take care / Speak soon</i>" + HR +
     "<b>Dar consejos de forma variada</b><br>• <i>Definitely… · Don't… · Make sure you… · It's worth + -ing · I'd recommend + -ing · If I were you, I'd… · Why not…?</i>" + HR +
     "<b>Condicionales en los consejos</b><br>• 1.º: <i>If you <b>get</b> a student card, you<b>'ll save</b> 30%.</i><br>• 2.º: <i>If I <b>did</b> it again, I<b>'d live</b> further out.</i><br>• Imperativo: <i>If you're hungry after 8 p.m., <b>go</b> to the supermarket — everything's reduced.</i>" + HR +
     "<b>Estilo informal</b><br>• Contracciones: <i>you'll · it's · don't</i> · phrasal verbs: <i>pick up · eat out · run out of</i><br>• Guiones y exclamaciones: <i>— trust me! · It's a lifesaver!</i>",
  en="<i>Hi… · Great to hear from you! · here are some tips · one topic per paragraph · Hope this helps! · Take care</i>" + HR +
     "<i>Definitely · Make sure you · It's worth + -ing · I'd recommend + -ing · If I were you · Why not…?</i>" + HR +
     "1st / 2nd conditional · imperative" + HR +
     "Contractions · phrasal verbs · <i>— trust me!</i>",
 ),
 leitura=dict(
  tit="Email: surviving London on a student budget",
  texto="Hi Kim,\nCongratulations again on your place at university — I'm so happy for you! You asked me how to survive in London without spending a fortune, so here are my top tips.\nAccommodation\nThis is the big one. Rent in central London is crazy, so if I were you, I'd look for a flatshare a bit further out, in zones 3 or 4. You'll spend more time on the train, but you'll save hundreds of pounds a month. Make sure you check the bills — sometimes they're included, sometimes they're not.\nTransport\nDefinitely get a student Oyster card as soon as you arrive. It gives you 30% off travel passes. Buses are cheaper than the Tube, and if you're not in a hurry, they're a great way to see the city. Also, London is more walkable than people think — I often walked between nearby stations instead of paying.\nFood\nDon't eat out every day — it adds up really quickly! Cook in big batches at the weekend and take lunch to uni. And here's my favourite secret: if you go to a supermarket after 8 p.m., lots of fresh food is reduced. It's a lifesaver! There are also apps where cafés sell leftover food cheaply at the end of the day.\nFun\nLondon has loads of free things to do. Most big museums are free, and there are free concerts and events every week. It's worth signing up to a few student newsletters.\nHope this helps! If you've got any questions, just send me a message.\nTake care, and see you in September!\nDev",
  perguntas=[
   ["Where does Dev suggest looking for a flatshare?", "a bit further out, in zones 3 or 4", ["a bit further out, in zones 3 or 4", "in central London", "near the university only"]],
   ["What discount does a student Oyster card give?", "30% off travel passes", ["30% off travel passes", "free travel", "50% off food"]],
   ["Why does Dev like buses?", "They're cheaper and a good way to see the city.", ["They're cheaper and a good way to see the city.", "They're faster than the Tube.", "They're always empty."]],
   ["What is Dev's \"favourite secret\"?", "Fresh food is reduced in supermarkets after 8 p.m.", ["Fresh food is reduced in supermarkets after 8 p.m.", "Restaurants are free on Mondays.", "The Tube is free at night."]],
   ["What does he say about most big museums?", "They're free.", ["They're free.", "They're very expensive.", "They're closed to students."]],
  ],
  glossario=[["zone", "zona", "zona", "an area of London's transport map"], ["the Tube", "o metrô de Londres", "el metro de Londres", "the London Underground"], ["batch", "porção, leva", "tanda", "a large amount made at one time"], ["reduced", "com desconto", "rebajado", "sold at a lower price"], ["leftover", "que sobrou", "sobrante", "not used or eaten"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Um amigo vai se mudar para a sua cidade (ou uma cidade que você conhece bem). Escreva um e-mail informal (cerca de 170 palavras) com dicas para economizar. Use subtítulos ou parágrafos por tema (moradia, transporte, comida, lazer), pelo menos quatro formas diferentes de dar conselho, um primeiro condicional e um segundo condicional.",
   es="Un amigo se va a mudar a tu ciudad (o a una ciudad que conoces bien). Escribe un correo informal (unas 170 palabras) con consejos para ahorrar. Usa apartados o párrafos por tema (alojamiento, transporte, comida, ocio), al menos cuatro formas distintas de dar consejos, un primer condicional y un segundo condicional.",
   en="A friend is moving to your city (or a city you know well). Write an informal email (about 170 words) with money-saving tips. Use headings or paragraphs by topic (accommodation, transport, food, fun), at least four different ways of giving advice, one first conditional and one second conditional."),
  min=160, usar=["Hi", "here are", "If I were you", "Make sure", "worth", "Hope this helps"],
  modelo="Hi Lena,\nGreat news that you're moving to Pamplona! You asked how to live here without spending too much, so here are a few tips.\nAccommodation\nThe old town is beautiful but expensive. If I were you, I'd look for a room in Iturrama or San Juan. They're only fifteen minutes' walk from the centre, and rents are much lower. Make sure you ask if heating is included — winters here are cold!\nTransport\nYou won't need a car. The city is small, and if you buy a transport card, you'll pay half the normal bus fare. It's also worth renting a bike in spring.\nFood\nDon't buy everything in the supermarket. Go to the market on Saturday mornings — the fruit and vegetables are cheaper and much fresher. And definitely try the pintxos on Thursday evenings, when lots of bars have special offers.\nFun\nThe parks and the river walk are free and lovely.\nHope this helps! Let me know if you've got any questions.\nTake care,\nMarta",
  dicas=dict(pt="Hi…, · Great news that you're…! · You asked…, so here are a few tips · Accommodation · If I were you, I'd… · Make sure you… · Transport · You won't need… · if you buy…, you'll… · It's also worth + -ing… · Food · Don't… · And definitely… · Fun · Hope this helps! Let me know if… · Take care,", es="Hi…, · Great news that you're…! · You asked…, so here are a few tips · Accommodation · If I were you, I'd… · Make sure you… · Transport · You won't need… · if you buy…, you'll… · It's also worth + -ing… · Food · Don't… · And definitely… · Fun · Hope this helps! Let me know if… · Take care,", en="Hi…, · Great news that you're…! · You asked…, so here are a few tips · Accommodation · If I were you, I'd… · Make sure you… · Transport · You won't need… · if you buy…, you'll… · It's also worth + -ing… · Food · Don't… · And definitely… · Fun · Hope this helps! Let me know if… · Take care,"),
 ),
 ex=[
  ["___ what? I've got a place at a university in London!", "Guess", ["Guess", "Guest", "Get"]],
  ["London's really expensive. How will you ___?", "manage", ["manage", "manager", "management"]],
  ["I'm a bit ___, to be honest.", "worried", ["worried", "worrying", "worry"]],
  ["You lived there for two years, ___ you?", "didn't", ["didn't", "did", "haven't"]],
  ["I'll send you an email with some ___.", "tips", ["tips", "trips", "tops"]],
  ["Especially about transport and ___.", "food", ["food", "foot", "feed"]],
  ["And ___ — that's where most students spend too much.", "accommodation", ["accommodation", "accommodate", "commodity"]],
  ["When you write, keep it ___.", "simple", ["simple", "simply", "simplify"]],
  ["If you've got questions, just ___.", "ask", ["ask", "asking", "to ask"]],
  ["Start with a friendly ___.", "opening", ["opening", "open", "opener of"]],
  ["Then give one ___ per paragraph.", "topic", ["topic", "tropic", "type"]],
  ["It's to a friend, so ___ is perfect.", "informal", ["informal", "formal", "information"]],
 ],
 ex2=[
  ["Make ___ you check the bills before you sign.", "sure", ["sure", "certain of", "safe"]],
  ["It's worth ___ up to student newsletters.", "signing", ["signing", "to sign", "sign"]],
  ["I'd recommend ___ a flatshare.", "finding", ["finding", "to find", "find"]],
  ["If you buy a student card, you ___ save money.", "will", ["will", "would", "are"]],
  ["If I did it again, I ___ live further out.", "would", ["would", "will", "am"]],
  ["Eating out every day really ___ up!", "adds", ["adds", "puts", "makes"]],
  ["Hope this ___! Speak soon.", "helps", ["helps", "help", "helping"]],
  ["Let me ___ if you've got any questions.", "know", ["know", "knowing", "to know"]],
 ],
 falar=[
  ["Guess what? I've got a place at a university in London!", "Adivinha? Consegui uma vaga numa universidade em Londres!", "¿Sabes qué? ¡Me han dado plaza en una universidad de Londres!"],
  ["Congratulations! But London's really expensive. How will you manage?", "Parabéns! Mas Londres é caríssima. Como você vai se virar?", "¡Enhorabuena! Pero Londres es carísimo. ¿Cómo te las vas a arreglar?"],
  ["I'm a bit worried, to be honest.", "Estou um pouco preocupada, para ser sincera.", "Estoy un poco preocupada, la verdad."],
  ["I learnt lots of ways to save money. I'll send you an email with some tips.", "Aprendi várias formas de economizar. Vou te mandar um e-mail com algumas dicas.", "Aprendí muchas formas de ahorrar. Te mandaré un correo con algunos consejos."],
  ["And accommodation — that's where most students spend too much.", "E moradia — é onde a maioria dos estudantes gasta demais.", "Y alojamiento: ahí es donde más gastan la mayoría de los estudiantes."],
  ["When you write, keep it simple. My English isn't perfect yet.", "Quando escrever, escreva de forma simples. O meu inglês ainda não é perfeito.", "Cuando escribas, hazlo sencillo. Mi inglés todavía no es perfecto."],
  ["Don't worry. If you've got questions, just ask.", "Não se preocupe. Se tiver dúvidas, é só perguntar.", "No te preocupes. Si tienes dudas, pregúntame."],
  ["How should I organise the email?", "Como devo organizar o e-mail?", "¿Cómo organizo el correo?"],
  ["Start with a friendly opening, then give one topic per paragraph.", "Comece com uma abertura simpática, depois dê um tema por parágrafo.", "Empieza con un saludo cercano y luego un tema por párrafo."],
  ["It's to a friend, so informal is perfect.", "É para uma amiga, então informal é perfeito.", "Es para una amiga, así que lo informal es perfecto."],
 ],
 trans=[
  ["neg", "London is cheap.", ["London isn't cheap.", "London is not cheap."]],
  ["perg", "You lived in London for two years.", ["Did you live in London for two years?"]],
  ["sujeito", "I'll send you an email with some tips.", ["He'll send you an email with some tips.", "He will send you an email with some tips."], "He"],
  ["corrigir", "If you will get a student card, you'll save 30%.", ["If you get a student card, you'll save 30%."]],
  ["corrigir", "It's worth to sign up to newsletters.", ["It's worth signing up to newsletters."]],
  ["corrigir", "If I were you, I'll look for a flatshare.", ["If I were you, I'd look for a flatshare."]],
  ["corrigir", "Make sure you checking the bills.", ["Make sure you check the bills."]],
  ["completar", "(Adivinha?) ___ what?", ["Guess"]],
  ["completar", "(Como você vai se virar?) How will you ___?", ["manage"]],
  ["completar", "(Espero que ajude!) Hope this ___!", ["helps"]],
 ],
))

L.append(dict(
 id=770, tit="Review: money and shopping", pt="Revisão da unidade 77", es="Repaso de la unidad 77", en="Unit 77 review",
 cenas=[dict(pt="O balanço do mês", es="El balance del mes", en="The monthly budget"), dict(pt="A compra do sofá", es="La compra del sofá", en="Buying a sofa")],
 dlg=[
  ["Ivan", "OK, let's look at this month's spending. I think we've run out of money again.", "Tá, vamos ver os gastos do mês. Acho que ficamos sem dinheiro de novo.", "Vale, miremos los gastos del mes. Creo que nos hemos vuelto a quedar sin dinero."],
  ["Zoe", "We spent three hundred euros on takeaways. We shouldn't have ordered so much.", "Gastamos trezentos euros com comida para viagem. A gente não deveria ter pedido tanto.", "Nos hemos gastado trescientos euros en comida a domicilio. No deberíamos haber pedido tanto."],
  ["Ivan", "And I splashed out on those headphones. I regret buying them now.", "E eu gastei muito naqueles fones. Agora me arrependo de ter comprado.", "Y yo me di el capricho de esos auriculares. Ahora me arrepiento de haberlos comprado."],
  ["Zoe", "Can you return them?", "Dá para devolver?", "¿Puedes devolverlos?"],
  ["Ivan", "If I send them back by Friday, I'll get a full refund.", "Se eu devolver até sexta, recebo o reembolso total.", "Si los devuelvo antes del viernes, me devolverán todo el dinero."],
  ["Zoe", "Good. And if we cooked more, we'd save at least two hundred a month.", "Ótimo. E se a gente cozinhasse mais, economizaria pelo menos duzentos por mês.", "Bien. Y si cocináramos más, ahorraríamos al menos doscientos al mes."],
  ["Ivan", "Agreed. Let's put that money aside for our holiday.", "Concordo. Vamos separar esse dinheiro para as nossas férias.", "De acuerdo. Apartemos ese dinero para las vacaciones."],
  ["Zoe", "Deal. No more impulse buys!", "Combinado. Nada de compras por impulso!", "Trato hecho. ¡Se acabaron las compras por impulso!"],
 ],
 cena2=[
  ["Zoe", "This sofa is lovely, but it's twice as expensive as the one online.", "Este sofá é lindo, mas é duas vezes mais caro que o da internet.", "Este sofá es precioso, pero es el doble de caro que el de internet."],
  ["Ivan", "Is the online one as comfortable?", "O da internet é tão confortável quanto?", "¿El de internet es igual de cómodo?"],
  ["Zoe", "The reviews say it's not as soft, but it's made in Portugal and comes with a ten-year guarantee.", "As avaliações dizem que não é tão macio, mas é feito em Portugal e vem com garantia de dez anos.", "Las reseñas dicen que no es tan blando, pero está fabricado en Portugal y viene con diez años de garantía."],
  ["Ivan", "Then let's order that one. If we don't like it, we can send it back.", "Então vamos encomendar esse. Se não gostarmos, podemos devolver.", "Entonces pidamos ese. Si no nos gusta, podemos devolverlo."],
 ],
 voc=[
  ["spending", "gastos", "gastos", "money you spend"],
  ["run out of", "ficar sem", "quedarse sin", "have none left"],
  ["takeaway", "comida para viagem", "comida para llevar / a domicilio", "food you buy cooked to eat at home"],
  ["shouldn't have", "não deveria ter", "no debería haber", "it was a mistake"],
  ["splash out on", "gastar muito com", "darse el capricho de", "spend a lot on something nice"],
  ["regret + -ing", "arrepender-se de", "arrepentirse de", "feel sorry about"],
  ["send back", "devolver", "devolver", "return by post"],
  ["full refund", "reembolso total", "reembolso completo", "all your money back"],
  ["put aside", "separar", "apartar", "keep for later"],
  ["impulse buy", "compra por impulso", "compra por impulso", "something bought without thinking"],
  ["twice as… as", "duas vezes mais… que", "el doble de… que", "two times more"],
  ["as comfortable as", "tão confortável quanto", "tan cómodo como", "equally comfortable"],
  ["soft", "macio", "blando", "not hard"],
  ["be made in", "ser feito em", "estar fabricado en", "be produced in a place"],
  ["come with", "vir com", "venir con", "include"],
  ["Deal.", "Combinado.", "Trato hecho.", "I agree"],
 ],
 gram=dict(
  pt="<b>Na loja e on-line</b><br>• <i>faulty · doesn't fit · receipt · refund · exchange it for · I'd rather · I'm afraid…</i><br>• <i>If it doesn't arrive by Friday, I'll… · as soon as it arrives · unless · out of stock</i>" + HR +
     "<b>Dinheiro</b><br>• <i>lend × borrow · owe · afford · spend / waste on · pay for · cost</i><br>• <i>run out of · get by · save up for · put aside · splash out on · take out · pay off · end up + -ing</i>" + HR +
     "<b>Comparar e descrever</b><br>• <i>as… as · not as… as · twice as… as · the cheapest I've ever… · even cheaper · bargain · a good deal</i><br>• Passiva: <i>is made in · was designed by · will be sold · made from / of</i>" + HR +
     "<b>Arrependimentos e hipóteses</b><br>• <i>should have / shouldn't have + particípio · regret + -ing</i><br>• <i>If I didn't buy so much, I'd save… · What would you do if you were me? · There's no point + -ing · instead of + -ing</i>",
  es="<b>En la tienda y online</b><br>• <i>faulty · doesn't fit · receipt · refund · exchange it for · I'd rather · I'm afraid…</i><br>• <i>If it doesn't arrive by Friday, I'll… · as soon as it arrives · unless · out of stock</i>" + HR +
     "<b>Dinero</b><br>• <i>lend × borrow · owe · afford · spend / waste on · pay for · cost</i><br>• <i>run out of · get by · save up for · put aside · splash out on · take out · pay off · end up + -ing</i>" + HR +
     "<b>Comparar y describir</b><br>• <i>as… as · not as… as · twice as… as · the cheapest I've ever… · even cheaper · bargain · a good deal</i><br>• Pasiva: <i>is made in · was designed by · will be sold · made from / of</i>" + HR +
     "<b>Arrepentimientos e hipótesis</b><br>• <i>should have / shouldn't have + participio · regret + -ing</i><br>• <i>If I didn't buy so much, I'd save… · What would you do if you were me? · There's no point + -ing · instead of + -ing</i>",
  en="<i>faulty · refund · exchange for · I'd rather</i> · 1st conditional · <i>as soon as · unless</i>" + HR +
     "<i>lend / borrow · owe · afford · spend on</i> · money phrasal verbs" + HR +
     "<i>as… as · twice as · even cheaper</i> · passive" + HR +
     "<i>should(n't) have + pp · regret + -ing</i> · 2nd conditional · <i>no point + -ing</i>",
 ),
 leitura=dict(
  tit="Cash, card or phone?",
  texto="Not long ago, most people paid for almost everything in cash. Today, in many European cities, it's possible to go for weeks without touching a coin. In Sweden, fewer than one in ten purchases are paid in cash, and some shops, cafés and even public toilets no longer accept it at all.\nThe advantages of paying by card or phone are clear. It's fast and convenient, you don't need to carry a heavy wallet, and if your card is lost or stolen, you can block it immediately. Your bank app also shows exactly where your money goes, which makes it easier to budget.\nHowever, many experts are worried about a completely cashless society. Firstly, not everyone has a bank account or a smartphone — especially older people and those on very low incomes. If cash disappeared, these people would find it much harder to take part in everyday life. Secondly, digital systems can fail. In 2018, a technical problem stopped card payments across the UK for several hours, and thousands of people couldn't pay for food or petrol.\nThere's also a psychological effect. Studies show that people tend to spend more when they pay by card than when they use cash. Handing over real notes feels like losing something, but tapping a card doesn't. That's why some money advisers recommend using cash for things like eating out and entertainment: when the money in your wallet runs out, you stop spending.\nSo, will cash disappear? Probably not completely — at least not yet. Several countries, including Spain and Norway, have introduced laws to protect people's right to pay in cash. As one economist says: \"Cash is like a spare tyre. You might not use it often, but you're very glad it's there when you need it.\"",
  perguntas=[
   ["What is true about Sweden?", "Fewer than one in ten purchases are paid in cash.", ["Fewer than one in ten purchases are paid in cash.", "Cash is the most popular way to pay.", "Cards are not accepted."]],
   ["What is one advantage of paying by card?", "You can block it immediately if it's lost.", ["You can block it immediately if it's lost.", "It's always cheaper.", "You don't need a bank."]],
   ["Who would find life harder without cash?", "people without a bank account or a smartphone", ["people without a bank account or a smartphone", "young people", "bank employees"]],
   ["What happened in the UK in 2018?", "A technical problem stopped card payments for several hours.", ["A technical problem stopped card payments for several hours.", "Cash was banned.", "All banks closed."]],
   ["Why do some advisers recommend using cash for eating out?", "When the cash runs out, you stop spending.", ["When the cash runs out, you stop spending.", "Restaurants don't accept cards.", "It's faster."]],
  ],
  glossario=[["cashless", "sem dinheiro vivo", "sin efectivo", "without notes and coins"], ["wallet", "carteira", "cartera", "a small case for money and cards"], ["block", "bloquear", "bloquear", "stop something working"], ["tap", "aproximar (cartão)", "acercar (la tarjeta)", "touch lightly"], ["spare tyre", "estepe", "rueda de repuesto", "an extra wheel in a car"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um texto (cerca de 140 palavras) sobre você e o dinheiro: como você costuma pagar (dinheiro, cartão, celular), um erro que cometeu, o que faria diferente e um objetivo de economia. Use pelo menos dois phrasal verbs de dinheiro, should have / shouldn't have, um segundo condicional, um primeiro condicional e as… as ou twice as… as.",
   es="Escribe un texto (unas 140 palabras) sobre ti y el dinero: cómo sueles pagar (efectivo, tarjeta, móvil), un error que cometiste, qué harías distinto y un objetivo de ahorro. Usa al menos dos phrasal verbs de dinero, should have / shouldn't have, un segundo condicional, un primer condicional y as… as o twice as… as.",
   en="Write a text (about 140 words) about you and money: how you usually pay (cash, card, phone), a mistake you made, what you'd do differently and a savings goal. Use at least two money phrasal verbs, should have / shouldn't have, a second conditional, a first conditional and as… as or twice as… as."),
  min=130, usar=["by card", "shouldn't have", "should have", "If I", "I'd", "saving up for", "twice as"],
  modelo="I almost never use cash now. I pay for nearly everything by card or with my phone, because it's quick and easy. The problem is that I don't notice how much I'm spending. Last summer, I splashed out on a new phone that was twice as expensive as my old one. I shouldn't have bought it, because my old phone was still fine. I should have waited for the new model to come down in price. If I paid in cash more often, I'd probably spend less, so I'm going to try it for eating out and going to the cinema. At the moment I'm saving up for a trip to Iceland next year. I put aside fifty euros every week. If I keep it up until June, I'll have enough for the flights and the hotel!",
  dicas=dict(pt="I almost never… / I usually pay… · The problem is that… · Last…, I splashed out on… that was twice as… as… · I shouldn't have…, because… · I should have… · If I…, I'd probably… · At the moment I'm saving up for… · I put aside… · If I keep it up until…, I'll…", es="I almost never… / I usually pay… · The problem is that… · Last…, I splashed out on… that was twice as… as… · I shouldn't have…, because… · I should have… · If I…, I'd probably… · At the moment I'm saving up for… · I put aside… · If I keep it up until…, I'll…", en="I almost never… / I usually pay… · The problem is that… · Last…, I splashed out on… that was twice as… as… · I shouldn't have…, because… · I should have… · If I…, I'd probably… · At the moment I'm saving up for… · I put aside… · If I keep it up until…, I'll…"),
 ),
 ex=[
  ["Let's look at this month's ___.", "spending", ["spending", "spend", "spent"]],
  ["I think we've run ___ of money again.", "out", ["out", "off", "away"]],
  ["We spent three hundred euros ___ takeaways.", "on", ["on", "in", "for"]],
  ["We ___ have ordered so much.", "shouldn't", ["shouldn't", "should", "mustn't"]],
  ["I splashed ___ on those headphones.", "out", ["out", "up", "off"]],
  ["I regret ___ them now.", "buying", ["buying", "to buy", "buy"]],
  ["If I send them back by Friday, I'___ get a full refund.", "ll", ["ll", "d", "m"]],
  ["If we cooked more, we'___ save at least two hundred a month.", "d", ["d", "ll", "re"]],
  ["Let's put that money ___ for our holiday.", "aside", ["aside", "beside", "away of"]],
  ["No more ___ buys!", "impulse", ["impulse", "impulsive of", "impose"]],
  ["It's twice as expensive ___ the one online.", "as", ["as", "than", "like"]],
  ["It comes ___ a ten-year guarantee.", "with", ["with", "by", "for"]],
 ],
 ex2=[
  ["Could you ___ me your charger?", "lend", ["lend", "borrow", "owe"]],
  ["I can't ___ a new car this year.", "afford", ["afford", "effort", "offer"]],
  ["These jeans don't ___. They're too long.", "fit", ["fit", "suit", "match"]],
  ["The watch was ___ in Switzerland.", "made", ["made", "make", "making"]],
  ["If we ___ a bigger flat, we'd invite more friends.", "had", ["had", "have", "would have"]],
  ["You should ___ checked the price first.", "have", ["have", "had", "of"]],
  ["There's no point ___ a car if you live in the centre.", "buying", ["buying", "to buy", "buy"]],
  ["It's the best bargain I've ___ found.", "ever", ["ever", "never", "even"]],
 ],
 falar=[
  ["Let's look at this month's spending. I think we've run out of money again.", "Vamos ver os gastos do mês. Acho que ficamos sem dinheiro de novo.", "Miremos los gastos del mes. Creo que nos hemos vuelto a quedar sin dinero."],
  ["We spent three hundred euros on takeaways. We shouldn't have ordered so much.", "Gastamos trezentos euros com comida para viagem. A gente não deveria ter pedido tanto.", "Nos hemos gastado trescientos euros en comida a domicilio. No deberíamos haber pedido tanto."],
  ["I splashed out on those headphones. I regret buying them now.", "Gastei muito naqueles fones. Agora me arrependo de ter comprado.", "Me di el capricho de esos auriculares. Ahora me arrepiento de haberlos comprado."],
  ["If I send them back by Friday, I'll get a full refund.", "Se eu devolver até sexta, recebo o reembolso total.", "Si los devuelvo antes del viernes, me devolverán todo el dinero."],
  ["If we cooked more, we'd save at least two hundred a month.", "Se a gente cozinhasse mais, economizaria pelo menos duzentos por mês.", "Si cocináramos más, ahorraríamos al menos doscientos al mes."],
  ["Let's put that money aside for our holiday.", "Vamos separar esse dinheiro para as nossas férias.", "Apartemos ese dinero para las vacaciones."],
  ["Deal. No more impulse buys!", "Combinado. Nada de compras por impulso!", "Trato hecho. ¡Se acabaron las compras por impulso!"],
  ["This sofa is lovely, but it's twice as expensive as the one online.", "Este sofá é lindo, mas é duas vezes mais caro que o da internet.", "Este sofá es precioso, pero es el doble de caro que el de internet."],
  ["Is the online one as comfortable?", "O da internet é tão confortável quanto?", "¿El de internet es igual de cómodo?"],
  ["Then let's order that one. If we don't like it, we can send it back.", "Então vamos encomendar esse. Se não gostarmos, podemos devolver.", "Entonces pidamos ese. Si no nos gusta, podemos devolverlo."],
 ],
 trans=[
  ["neg", "We've run out of money.", ["We haven't run out of money.", "We have not run out of money."]],
  ["perg", "The online sofa is as comfortable.", ["Is the online sofa as comfortable?"]],
  ["sujeito", "I regret buying those headphones.", ["She regrets buying those headphones."], "She"],
  ["corrigir", "We should of cooked more.", ["We should have cooked more.", "We should've cooked more."]],
  ["corrigir", "If we would cook more, we'd save money.", ["If we cooked more, we'd save money."]],
  ["corrigir", "It's two times more expensive than the other sofa.", ["It's twice as expensive as the other sofa."]],
  ["corrigir", "If I will send them back by Friday, I'll get a refund.", ["If I send them back by Friday, I'll get a refund."]],
  ["completar", "(…ficamos sem dinheiro) …we've run ___ of money", ["out"]],
  ["completar", "(…separar esse dinheiro) …put that money ___", ["aside"]],
  ["completar", "(…vem com garantia de dez anos) …comes ___ a ten-year guarantee", ["with"]],
 ],
))

ES = {
 "…até sexta, no máximo": "…antes del viernes, como muy tarde",
 "Assim que chegar,…": "En cuanto llegue,…",
 "…esgotado": "…agotado",
 "Eu não deveria ter comprado.": "No debería haberlo comprado.",
 "Deveria ter pensado antes.": "Debería haberlo pensado antes.",
 "Me arrependo de ter comprado.": "Me arrepiento de haberlo comprado.",
 "Não adianta comprar…": "No tiene sentido comprar…",
 "…em vez de novo": "…en lugar de nuevo",
 "O que você faria se fosse eu?": "¿Qué harías tú en mi lugar?",
 "Adivinha?": "¿Sabes qué?",
 "Como você vai se virar?": "¿Cómo te las vas a arreglar?",
 "Espero que ajude!": "¡Espero que te sirva!",
 "…ficamos sem dinheiro": "…nos hemos quedado sin dinero",
 "…separar esse dinheiro": "…apartar ese dinero",
 "…vem com garantia de dez anos": "…viene con diez años de garantía",
}

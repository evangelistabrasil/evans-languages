# Evans Languages — inglês v2 · C1 · Unidade 155 "Negócios internacionais" · lições 1541–1545
L = []
HR = '<hr class="gram-sep">'

L.append(dict(
 id=1541, tit="Should you require any further information: formal business correspondence", pt="Correspondência comercial formal no C1: abrir (Further to our conversation, With reference to your order, I am writing to confirm), informar (I am pleased to inform you that, Please find attached, We regret to inform you that), pedir (I would be grateful if you could, at your earliest convenience), a inversão formal Should you require / Should you have any questions e fechar (Do not hesitate to contact me, I look forward to hearing from you, Kind regards / Yours sincerely)", es="Correspondencia comercial formal en el C1: abrir (Further to our conversation, With reference to your order, I am writing to confirm), informar (I am pleased to inform you that, Please find attached, We regret to inform you that), pedir (I would be grateful if you could, at your earliest convenience), la inversión formal Should you require / Should you have any questions y cerrar (Do not hesitate to contact me, I look forward to hearing from you, Kind regards / Yours sincerely)", en="Formal business correspondence at C1: opening (Further to our conversation, With reference to your order, I am writing to confirm), informing (I am pleased to inform you that, Please find attached, We regret to inform you that), requesting (I would be grateful if you could, at your earliest convenience), the formal inversion Should you require / Should you have any questions and closing (Do not hesitate to contact me, I look forward to hearing from you, Kind regards / Yours sincerely)",
 cenas=[dict(pt="O estágio na Basoa Foods", es="Las prácticas en Basoa Foods", en="The internship at Basoa Foods"), dict(pt="O e-mail para Edimburgo", es="El correo a Edimburgo", en="The email to Edinburgh")],
 dlg=[
  ["Mikel", "Welcome to Basoa Foods, Tomás. We export Navarre asparagus, peppers and cheese to eleven countries, and our English emails need help.", "Bem-vindo à Basoa Foods, Tomás. Exportamos aspargos, pimentões e queijo de Navarra para onze países, e os nossos e-mails em inglês precisam de ajuda.", "Bienvenido a Basoa Foods, Tomás. Exportamos espárragos, pimientos y queso de Navarra a once países, y nuestros correos en inglés necesitan ayuda."],
  ["Tomás", "Happy to help. What's the first one?", "Com prazer. Qual é o primeiro?", "Encantado. ¿Cuál es el primero?"],
  ["Mikel", "A reply to Ms Fraser, a buyer in Edinburgh. I wrote: \"Hi Fiona, here is the price list, tell me if you want more stuff.\"", "Uma resposta para a Sra. Fraser, uma compradora em Edimburgo. Eu escrevi: \"Oi Fiona, aqui está a lista de preços, me diga se quiser mais coisas.\"", "Una respuesta a la señora Fraser, una compradora de Edimburgo. Escribí: \"Hola Fiona, aquí tienes la lista de precios, dime si quieres más cosas.\""],
  ["Tomás", "It's a bit too casual for a first contact. Let's start with \"Dear Ms Fraser, further to our telephone conversation on Monday…\"", "Está um pouco informal demais para um primeiro contato. Vamos começar com \"Dear Ms Fraser, further to our telephone conversation on Monday…\"", "Es demasiado informal para un primer contacto. Empecemos con \"Dear Ms Fraser, further to our telephone conversation on Monday…\""],
  ["Mikel", "And then?", "E depois?", "¿Y luego?"],
  ["Tomás", "\"Please find attached our current price list.\" Not \"here is\" — in a formal email, the attachment is \"found\".", "\"Segue em anexo a nossa lista de preços atual.\" Não \"here is\" — num e-mail formal, o anexo \"segue\".", "\"Le adjunto nuestra lista de precios actual.\" No \"here is\": en un correo formal, el adjunto \"se encuentra\"."],
  ["Mikel", "And instead of \"tell me if you want more stuff\"?", "E em vez de \"me diga se quiser mais coisas\"?", "¿Y en lugar de \"dime si quieres más cosas\"?"],
  ["Tomás", "\"Should you require any further information, please do not hesitate to contact me.\"", "\"Caso precise de mais informações, não hesite em entrar em contato comigo.\"", "\"Si necesita más información, no dude en ponerse en contacto conmigo.\""],
 ],
 cena2=[
  ["Mikel", "\"Should you require\" — that sounds like a question.", "\"Should you require\" — isso parece uma pergunta.", "\"Should you require\" suena a pregunta."],
  ["Tomás", "It's a formal way of saying \"if you require\". It's very common in business letters.", "É uma forma formal de dizer \"if you require\". É muito comum em cartas comerciais.", "Es una forma formal de decir \"if you require\". Es muy común en cartas comerciales."],
  ["Mikel", "And how do I finish? \"Bye\"?", "E como eu termino? \"Tchau\"?", "¿Y cómo termino? ¿\"Adiós\"?"],
  ["Tomás", "\"I look forward to hearing from you. Kind regards, Mikel Etxarri, Export Manager.\"", "\"Aguardo o seu retorno. Atenciosamente, Mikel Etxarri, Gerente de Exportação.\"", "\"Quedo a la espera de su respuesta. Un cordial saludo, Mikel Etxarri, Director de Exportación.\""],
 ],
 voc=[
  ["export", "exportar", "exportar", "sell goods to another country"],
  ["asparagus", "aspargo", "espárrago", "a green or white vegetable with long stems"],
  ["buyer", "comprador", "comprador", "a person who buys goods for a company"],
  ["price list", "lista de preços", "lista de precios", "a document showing prices"],
  ["first contact", "primeiro contato", "primer contacto", "the first time you communicate"],
  ["further to", "em relação a, dando seguimento a", "en relación con, tras", "following"],
  ["please find attached", "segue em anexo", "le adjunto", "the document is included with this email"],
  ["current", "atual", "actual, vigente", "of the present time"],
  ["attachment", "anexo", "archivo adjunto", "a file sent with an email"],
  ["should you require", "caso precise", "si necesita", "if you need (formal)"],
  ["further information", "mais informações", "más información", "additional details"],
  ["do not hesitate to", "não hesite em", "no dude en", "please feel free to"],
  ["I look forward to hearing from you", "aguardo o seu retorno", "quedo a la espera de su respuesta", "a formal closing phrase"],
  ["kind regards", "atenciosamente", "un cordial saludo", "a polite way to end an email"],
  ["export manager", "gerente de exportação", "director de exportación", "the person in charge of sales abroad"],
  ["at your earliest convenience", "assim que possível", "a la mayor brevedad", "as soon as you can (formal)"],
 ],
 gram=dict(
  pt="<b>Abrir</b><br>• <i>Dear Ms Fraser, · Further to our conversation on Monday, … · With reference to your order of 3 May, … · I am writing to confirm / enquire about…</i>" + HR +
     "<b>Informar e anexar</b><br>• <i>I am pleased to inform you that… · We regret to inform you that… · Please find attached… · I have attached…</i>" + HR +
     "<b>Pedir</b><br>• <i>I would be grateful if you could… · Could you please confirm…? · at your earliest convenience</i><br>• Inversão: <i>Should you require any further information, …</i> (= If you require…) · <i>Should you have any questions, …</i>" + HR +
     "<b>Fechar</b><br>• <i>Please do not hesitate to contact me. · I look forward to hearing from you</i> (+ -ing!)<br>• <i>Kind regards / Best regards</i> (e-mail) · <i>Yours sincerely</i> (nome conhecido) · <i>Yours faithfully</i> (Dear Sir or Madam)",
  es="<b>Abrir</b><br>• <i>Dear Ms Fraser, · Further to our conversation on Monday, … · With reference to your order of 3 May, … · I am writing to confirm / enquire about…</i>" + HR +
     "<b>Informar y adjuntar</b><br>• <i>I am pleased to inform you that… · We regret to inform you that… · Please find attached… · I have attached…</i>" + HR +
     "<b>Pedir</b><br>• <i>I would be grateful if you could… · Could you please confirm…? · at your earliest convenience</i><br>• Inversión: <i>Should you require any further information, …</i> (= If you require…) · <i>Should you have any questions, …</i>" + HR +
     "<b>Cerrar</b><br>• <i>Please do not hesitate to contact me. · I look forward to hearing from you</i> (¡+ -ing!)<br>• <i>Kind regards / Best regards</i> (correo) · <i>Yours sincerely</i> (nombre conocido) · <i>Yours faithfully</i> (Dear Sir or Madam)",
  en="<i>Further to… · With reference to… · I am writing to confirm…</i>" + HR +
     "<i>I am pleased to inform you that… · We regret to inform you that… · Please find attached…</i>" + HR +
     "<i>I would be grateful if you could… · Should you require any further information, …</i>" + HR +
     "<i>I look forward to hearing from you · Kind regards · Yours sincerely / faithfully</i>",
 ),
 leitura=dict(
  tit="The email that cost a contract",
  texto="Email is now the main channel of communication in international business, yet many professionals receive little or no training in writing it. The consequences can be surprisingly serious. A message that seems friendly and efficient to the sender may strike the reader as rude, careless or even unprofessional.\nOne common problem is register. Writers who use their first language every day for informal messages often carry the same tone into English business correspondence. Opening with \"Hi\" and closing with \"Cheers\" may be perfectly acceptable between colleagues who know each other well, but it can create a poor first impression on a new client, particularly in cultures where formality signals respect.\nThe opposite problem also exists. Some writers, anxious to sound professional, produce long, complicated sentences full of outdated expressions such as \"herewith\" and \"aforementioned\". Such emails are difficult to read and may appear cold or bureaucratic. Modern business English generally favours a style that is polite but direct.\nStructure matters as much as tone. Readers are busy, and an email whose purpose is buried in the third paragraph may never be acted upon. Effective writers state their purpose early, use short paragraphs and make any request clear and specific, including a deadline where appropriate.\nFinally, there is the question of care. Spelling mistakes, the wrong name or an attachment that was promised but never attached all suggest a lack of attention. One sales manager interviewed for a business magazine admitted that her company had lost a contract partly because a proposal had been sent with a competitor's name in the greeting. As she put it, the client simply concluded that if they could not get the email right, they could not be trusted with the order.",
  perguntas=[
   ["What is the main channel of communication in international business?", "email", ["email", "the telephone", "letters"]],
   ["What can informal openings and closings do with a new client?", "create a poor first impression", ["create a poor first impression", "save time", "show respect"]],
   ["What is wrong with expressions like \"herewith\" and \"aforementioned\"?", "They are outdated and make emails hard to read.", ["They are outdated and make emails hard to read.", "They are too informal.", "They are spelling mistakes."]],
   ["What do effective writers do?", "state their purpose early", ["state their purpose early", "write very long paragraphs", "avoid deadlines"]],
   ["Why did one company lose a contract?", "A proposal had a competitor's name in the greeting.", ["A proposal had a competitor's name in the greeting.", "The price was too high.", "The email was too short."]],
  ],
  glossario=[["strike (someone) as", "parecer (a alguém)", "parecerle (a alguien)", "give a particular impression"], ["register", "registro (nível de formalidade)", "registro", "the level of formality of language"], ["outdated", "ultrapassado", "anticuado", "no longer modern"], ["bureaucratic", "burocrático", "burocrático", "too formal and complicated"], ["be acted upon", "ser levado em conta, ter resposta", "ser atendido", "receive a response or action"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um e-mail comercial formal (cerca de 130 palavras) para um cliente estrangeiro, depois de um primeiro contato por telefone: confirme o que foi combinado, envie um anexo, faça um pedido e feche de forma profissional. Use pelo menos oito expressões da lição.",
   es="Escribe un correo comercial formal (unas 130 palabras) a un cliente extranjero tras un primer contacto telefónico: confirma lo acordado, envía un adjunto, haz una petición y cierra de forma profesional. Usa al menos ocho expresiones de la lección.",
   en="Write a formal business email (about 130 words) to a foreign client after a first phone call: confirm what was agreed, send an attachment, make a request and close professionally. Use at least eight expressions from the lesson."),
  min=120, usar=["Dear Ms Fraser", "Further to", "I am pleased to inform you that", "Please find attached", "I would be grateful if you could", "at your earliest convenience", "Should you require", "I look forward to hearing from you"],
  modelo="Subject: Price list and samples — Basoa Foods\n\nDear Ms Fraser,\nFurther to our telephone conversation on Monday, I am writing to confirm the details we discussed.\nI am pleased to inform you that we are able to supply white asparagus and piquillo peppers from March to June, in the quantities you mentioned.\nPlease find attached our current price list, together with the technical sheets for both products. The prices include delivery to Edinburgh.\nAs agreed, we will send a box of samples next week. I would be grateful if you could confirm the delivery address at your earliest convenience.\nShould you require any further information about our products or certifications, please do not hesitate to contact me directly.\nI look forward to hearing from you.\nKind regards,\nMikel Etxarri\nExport Manager, Basoa Foods",
  dicas=dict(pt="Subject: … · Dear Ms Fraser, · Further to our telephone conversation on…, I am writing to confirm… · I am pleased to inform you that… · Please find attached… · As agreed, … · I would be grateful if you could… at your earliest convenience · Should you require…, please do not hesitate to… · I look forward to hearing from you · Kind regards,", es="Subject: … · Dear Ms Fraser, · Further to our telephone conversation on…, I am writing to confirm… · I am pleased to inform you that… · Please find attached… · As agreed, … · I would be grateful if you could… at your earliest convenience · Should you require…, please do not hesitate to… · I look forward to hearing from you · Kind regards,", en="Subject: … · Dear Ms Fraser, · Further to our telephone conversation on…, I am writing to confirm… · I am pleased to inform you that… · Please find attached… · As agreed, … · I would be grateful if you could… at your earliest convenience · Should you require…, please do not hesitate to… · I look forward to hearing from you · Kind regards,"),
 ),
 ex=[
  ["Basoa Foods ___ Navarre asparagus to eleven countries.", "exports", ["exports", "imports", "expires"]],
  ["Ms Fraser is a ___ in Edinburgh.", "buyer", ["buyer", "byer", "buying"]],
  ["Mikel's email was too casual for a first ___.", "contact", ["contact", "contract", "context"]],
  ["___ to our telephone conversation on Monday, …", "Further", ["Further", "Farther", "Furthermore"]],
  ["Please find ___ our current price list.", "attached", ["attached", "attaching", "attach"]],
  ["Please find attached our ___ price list.", "current", ["current", "currant", "currency"]],
  ["In a formal email, the ___ is \"found\".", "attachment", ["attachment", "attachments'", "detachment"]],
  ["___ you require any further information about our peppers, please contact me.", "Should", ["Should", "Would", "Shall"]],
  ["Mikel tells the buyer not to ___ to call him about the samples.", "hesitate", ["hesitate", "hesitating", "hesitation"]],
  ["Mikel told Ms Fraser that he looked forward to ___ from her.", "hearing", ["hearing", "hear", "be hearing"]],
  ["Kind ___, Mikel Etxarri.", "regards", ["regards", "regard", "regarding"]],
  ["Mikel is the Export ___ at Basoa Foods.", "Manager", ["Manager", "Management", "Managing"]],
 ],
 ex2=[
  ["I would be grateful if you ___ confirm the address.", "could", ["could", "can", "will"]],
  ["Please reply at your earliest ___.", "convenience", ["convenience", "convenient", "conveniently"]],
  ["We ___ to inform you that the order will be delayed.", "regret", ["regret", "regretting", "sorry"]],
  ["I am ___ to inform you that your order has been shipped.", "pleased", ["pleased", "pleasing", "pleasure"]],
  ["With ___ to your order of 3 May, …", "reference", ["reference", "regard's", "referral"]],
  ["\"Dear Sir or Madam\" ends with \"Yours ___\".", "faithfully", ["faithfully", "sincerely", "regards"]],
  ["Should you ___ any questions, please call me.", "have", ["have", "had", "having"]],
  ["Mikel is writing to ___ the details of the order.", "confirm", ["confirm", "conform", "confine"]],
 ],
 falar=[
  ["We export Navarre asparagus, peppers and cheese to eleven countries.", "Exportamos aspargos, pimentões e queijo de Navarra para onze países.", "Exportamos espárragos, pimientos y queso de Navarra a once países."],
  ["It's a bit too casual for a first contact.", "Está um pouco informal demais para um primeiro contato.", "Es demasiado informal para un primer contacto."],
  ["Further to our telephone conversation on Monday, …", "Dando seguimento à nossa conversa por telefone na segunda-feira, …", "En relación con nuestra conversación telefónica del lunes, …"],
  ["Please find attached our current price list.", "Segue em anexo a nossa lista de preços atual.", "Le adjunto nuestra lista de precios actual."],
  ["Should you require any further information, please do not hesitate to contact me.", "Caso precise de mais informações, não hesite em entrar em contato comigo.", "Si necesita más información, no dude en ponerse en contacto conmigo."],
  ["It's a formal way of saying \"if you require\".", "É uma forma formal de dizer \"if you require\".", "Es una forma formal de decir \"if you require\"."],
  ["Mikel looks forward to hearing from Ms Fraser in Edinburgh.", "O Mikel aguarda o retorno da Sra. Fraser em Edimburgo.", "Mikel queda a la espera de la respuesta de la señora Fraser desde Edimburgo."],
  ["I am pleased to inform you that we are able to supply white asparagus.", "Tenho o prazer de informar que podemos fornecer aspargos brancos.", "Me complace informarle de que podemos suministrar espárragos blancos."],
  ["I would be grateful if you could confirm the delivery address.", "Eu agradeceria se a senhora pudesse confirmar o endereço de entrega.", "Le agradecería que me confirmara la dirección de entrega."],
  ["Please reply at your earliest convenience.", "Por favor, responda assim que possível.", "Le ruego que responda a la mayor brevedad."],
 ],
 trans=[
  ["neg", "Mikel's first email was formal enough.", ["Mikel's first email wasn't formal enough.", "Mikel's first email was not formal enough."]],
  ["perg", "Ms Fraser received the price list.", ["Did Ms Fraser receive the price list?"]],
  ["sujeito", "The buyer requires further information.", ["The buyers require further information."], "The buyers"],
  ["corrigir", "Mikel looks forward to hear from the buyer in Edinburgh.", ["Mikel looks forward to hearing from the buyer in Edinburgh."]],
  ["corrigir", "Please find attach our current price list.", ["Please find attached our current price list."]],
  ["corrigir", "Should you will require further information, please contact me.", ["Should you require further information, please contact me."]],
  ["corrigir", "Please don't hesitate contacting me.", ["Please don't hesitate to contact me.", "Please do not hesitate to contact me."]],
  ["completar", "(…a lista de preços da Basoa Foods) …the Basoa Foods price ___", ["list"]],
  ["completar", "(…a compradora de Edimburgo) …the ___ in Edinburgh", ["buyer"]],
  ["completar", "(…o gerente de exportação) …the export ___", ["manager"]],
 ],
))

L.append(dict(
 id=1542, tit="Tariffs, customs and supply chains: the vocabulary of international trade", pt="Vocabulário do comércio internacional no C1: importar e exportar (goods, shipment, freight, consignment), alfândega e impostos (customs, duties, tariffs, customs clearance, paperwork), logística (supply chain, lead time, warehouse, in stock, out of stock, backlog), pagamentos (invoice, quote, payment terms, exchange rate) e collocations (place an order, ship goods, clear customs, impose tariffs)", es="Vocabulario del comercio internacional en el C1: importar y exportar (goods, shipment, freight, consignment), aduanas e impuestos (customs, duties, tariffs, customs clearance, paperwork), logística (supply chain, lead time, warehouse, in stock, out of stock, backlog), pagos (invoice, quote, payment terms, exchange rate) y colocaciones (place an order, ship goods, clear customs, impose tariffs)", en="International trade vocabulary at C1: importing and exporting (goods, shipment, freight, consignment), customs and taxes (customs, duties, tariffs, customs clearance, paperwork), logistics (supply chain, lead time, warehouse, in stock, out of stock, backlog), payments (invoice, quote, payment terms, exchange rate) and collocations (place an order, ship goods, clear customs, impose tariffs)",
 cenas=[dict(pt="O pedido do Brasil", es="El pedido de Brasil", en="The order from Brazil"), dict(pt="O carregamento parado", es="El envío retenido", en="The stuck shipment")],
 dlg=[
  ["Mikel", "Good news, Tomás: a supermarket chain in São Paulo has placed an order for two thousand jars of piquillo peppers.", "Boa notícia, Tomás: uma rede de supermercados de São Paulo fez um pedido de dois mil potes de pimentão piquillo.", "Buenas noticias, Tomás: una cadena de supermercados de São Paulo ha hecho un pedido de dos mil botes de pimientos del piquillo."],
  ["Tomás", "Fantastic! Are they in stock?", "Fantástico! Eles estão em estoque?", "¡Fantástico! ¿Los tenemos en stock?"],
  ["Mikel", "Most of them. The rest are in the warehouse in Tudela. The lead time is about three weeks.", "A maioria. O resto está no armazém em Tudela. O prazo de entrega é de umas três semanas.", "La mayoría. El resto está en el almacén de Tudela. El plazo de entrega es de unas tres semanas."],
  ["Tomás", "How will you ship the goods — by air or by sea?", "Como vocês vão enviar as mercadorias — por avião ou por navio?", "¿Cómo vais a enviar la mercancía, por avión o por barco?"],
  ["Mikel", "By sea, from Bilbao to Santos. Air freight is far too expensive for glass jars.", "Por navio, de Bilbao a Santos. O frete aéreo é caro demais para potes de vidro.", "Por barco, de Bilbao a Santos. El transporte aéreo es demasiado caro para botes de cristal."],
  ["Tomás", "What about customs? Brazil imposes quite high tariffs on some imported food.", "E a alfândega? O Brasil impõe tarifas bem altas sobre alguns alimentos importados.", "¿Y la aduana? Brasil impone aranceles bastante altos a algunos alimentos importados."],
  ["Mikel", "That's why I need you. The importer has sent me the paperwork in Portuguese, and I don't understand a word.", "É por isso que eu preciso de você. O importador me mandou a papelada em português, e eu não entendo uma palavra.", "Por eso te necesito. El importador me ha mandado los papeles en portugués y no entiendo ni una palabra."],
  ["Tomás", "Let me have a look. This is the import licence, and this is the list of duties they'll pay when the goods clear customs.", "Deixa eu dar uma olhada. Esta é a licença de importação, e esta é a lista de impostos que eles vão pagar quando as mercadorias forem liberadas na alfândega.", "Déjame ver. Esta es la licencia de importación, y esta es la lista de aranceles que pagarán cuando la mercancía pase la aduana."],
 ],
 cena2=[
  ["Mikel", "Tomás, the shipment is stuck in Santos. Customs say the invoice doesn't match the packing list.", "Tomás, o carregamento está parado em Santos. A alfândega diz que a nota fiscal não bate com a lista de embalagem.", "Tomás, el envío está retenido en Santos. La aduana dice que la factura no coincide con la lista de embarque."],
  ["Tomás", "Let's compare them. Ah — the invoice says two thousand jars, but the packing list says one thousand nine hundred and eighty.", "Vamos comparar. Ah — a nota fiscal diz dois mil potes, mas a lista de embalagem diz mil novecentos e oitenta.", "Comparémoslas. Ah, la factura dice dos mil botes, pero la lista de embarque dice mil novecientos ochenta."],
  ["Mikel", "Twenty jars broke in the warehouse. Someone forgot to update the invoice.", "Vinte potes quebraram no armazém. Alguém esqueceu de atualizar a nota fiscal.", "Se rompieron veinte botes en el almacén. Alguien se olvidó de actualizar la factura."],
  ["Tomás", "Then send a corrected invoice today. Every day in port means storage fees and a backlog at their end.", "Então mande uma nota fiscal corrigida hoje. Cada dia no porto significa taxas de armazenagem e atraso do lado deles.", "Entonces manda hoy una factura corregida. Cada día en el puerto supone gastos de almacenaje y retrasos en su lado."],
 ],
 voc=[
  ["place an order", "fazer um pedido", "hacer un pedido", "ask a company to supply goods"],
  ["jar", "pote", "bote, tarro", "a glass container with a lid"],
  ["in stock", "em estoque", "en stock, en existencias", "available to sell now"],
  ["warehouse", "armazém", "almacén", "a large building for storing goods"],
  ["lead time", "prazo de entrega", "plazo de entrega", "the time between an order and delivery"],
  ["ship", "enviar, despachar", "enviar", "send goods"],
  ["goods", "mercadorias", "mercancía", "things that are produced to be sold"],
  ["freight", "frete, carga", "transporte de mercancías, flete", "goods transported, or the cost of transporting them"],
  ["customs", "alfândega", "aduana", "the office that checks goods entering a country"],
  ["impose tariffs", "impor tarifas", "imponer aranceles", "add taxes to imported goods"],
  ["importer", "importador", "importador", "a company that brings goods into a country"],
  ["paperwork", "papelada", "papeleo, documentación", "official documents"],
  ["duties", "impostos de importação", "aranceles, derechos de aduana", "taxes paid on imported goods"],
  ["clear customs", "ser liberado na alfândega", "pasar la aduana", "be officially allowed into a country"],
  ["invoice", "fatura, nota fiscal", "factura", "a document asking for payment"],
  ["shipment", "carregamento, remessa", "envío, cargamento", "a quantity of goods sent together"],
 ],
 gram=dict(
  pt="<b>Pedidos e estoque</b><br>• <i>place an order for · a quote · in stock / out of stock · a warehouse · a backlog of orders · lead time</i>" + HR +
     "<b>Transporte</b><br>• <i>ship goods by sea / by air / by road · freight · a shipment / consignment · a port</i><br>• <i>goods</i> é sempre plural: <i>The goods are in the warehouse.</i>" + HR +
     "<b>Alfândega e impostos</b><br>• <i>impose / lift tariffs on · pay duties · clear customs · customs clearance · paperwork</i> (incontável)" + HR +
     "<b>Pagamentos</b><br>• <i>issue / send an invoice · payment terms (30 days) · the exchange rate · a supply chain</i><br>• Cuidado: <i>customs</i> (alfândega) × <i>custom</i> (costume)",
  es="<b>Pedidos y existencias</b><br>• <i>place an order for · a quote · in stock / out of stock · a warehouse · a backlog of orders · lead time</i>" + HR +
     "<b>Transporte</b><br>• <i>ship goods by sea / by air / by road · freight · a shipment / consignment · a port</i><br>• <i>goods</i> siempre es plural: <i>The goods are in the warehouse.</i>" + HR +
     "<b>Aduana e impuestos</b><br>• <i>impose / lift tariffs on · pay duties · clear customs · customs clearance · paperwork</i> (incontable)" + HR +
     "<b>Pagos</b><br>• <i>issue / send an invoice · payment terms (30 days) · the exchange rate · a supply chain</i><br>• Cuidado: <i>customs</i> (aduana) × <i>custom</i> (costumbre)",
  en="<i>place an order · in stock / out of stock · warehouse · backlog · lead time</i>" + HR +
     "<i>ship goods by sea / air · freight · shipment · goods</i> (plural)" + HR +
     "<i>impose tariffs · pay duties · clear customs · paperwork</i> (uncountable)" + HR +
     "<i>invoice · payment terms · exchange rate · supply chain</i> · <i>customs</i> × <i>custom</i>",
 ),
 leitura=dict(
  tit="The long journey of a jar of peppers",
  texto="When a shopper in São Paulo picks up a jar of Spanish peppers from a supermarket shelf, they rarely think about the complex chain of people, documents and decisions that brought it there. Yet behind almost every imported product lies a global supply chain that has become both remarkably efficient and surprisingly fragile.\nThe journey begins long before the goods leave the factory. Exporters must agree prices and payment terms with importers, often negotiating in a second language and in a different currency. A small change in the exchange rate between the euro and the Brazilian real can turn a profitable deal into a loss, which is why many companies use financial contracts to protect themselves against currency movements.\nOnce an order has been placed, the paperwork multiplies. A typical shipment requires an invoice, a packing list, a certificate of origin, food safety certificates and transport documents. Every figure must match exactly. A single inconsistency, such as a number of boxes that differs between two documents, can leave a container stuck in port for days, generating storage fees and frustrating customers.\nTransport itself involves difficult choices. Air freight is fast but expensive and is generally used only for high-value or perishable goods. Most food products travel by sea, in refrigerated or standard containers, a journey that can take several weeks.\nIn recent years, events such as the pandemic, blocked shipping routes and new tariffs have exposed the risks of long supply chains. Some companies have responded by keeping more goods in stock, finding alternative suppliers closer to home or diversifying their markets. For small exporters, however, the greatest asset remains careful preparation and good relationships with reliable partners on the other side of the world.",
  perguntas=[
   ["How does the text describe global supply chains?", "efficient but fragile", ["efficient but fragile", "slow and cheap", "simple and safe"]],
   ["What can a change in the exchange rate do?", "turn a profitable deal into a loss", ["turn a profitable deal into a loss", "speed up delivery", "remove tariffs"]],
   ["What can a single inconsistency in documents cause?", "a container stuck in port", ["a container stuck in port", "a lower price", "faster delivery"]],
   ["When is air freight generally used?", "for high-value or perishable goods", ["for high-value or perishable goods", "for all food", "for heavy goods"]],
   ["How have some companies responded to supply chain risks?", "keeping more stock and finding closer suppliers", ["keeping more stock and finding closer suppliers", "stopping all exports", "raising prices only"]],
  ],
  glossario=[["fragile", "frágil", "frágil", "easily broken or damaged"], ["currency", "moeda", "moneda, divisa", "the money used in a country"], ["certificate of origin", "certificado de origem", "certificado de origen", "a document stating where goods were made"], ["perishable", "perecível", "perecedero", "likely to go bad quickly"], ["asset", "trunfo, ativo", "activo, baza", "something useful or valuable"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um parágrafo (cerca de 130 palavras) explicando a um cliente estrangeiro por que o pedido dele vai atrasar e o que vocês estão fazendo para resolver. Use pelo menos oito palavras do vocabulário do comércio internacional.",
   es="Escribe un párrafo (unas 130 palabras) explicando a un cliente extranjero por qué su pedido se va a retrasar y qué estáis haciendo para resolverlo. Usa al menos ocho palabras del vocabulario del comercio internacional.",
   en="Write a paragraph (about 130 words) explaining to a foreign client why their order will be delayed and what you are doing to solve the problem. Use at least eight words from international trade vocabulary."),
  min=120, usar=["order", "in stock", "warehouse", "shipment", "customs", "invoice", "paperwork", "lead time"],
  modelo="Dear Mr Carvalho,\nThank you for your patience regarding your recent order of two thousand jars of piquillo peppers.\nUnfortunately, the shipment has been held at customs in Santos because the invoice did not match the packing list. Twenty jars were damaged in our warehouse, and the figure was not updated on all the paperwork.\nWe have now issued a corrected invoice and sent it to your customs agent, who expects the goods to be released within two days.\nIn the meantime, we have checked that the replacement jars are in stock and will include them, free of charge, in your next order.\nTo avoid similar problems, we have introduced a final document check before every shipment, although this may add one day to the usual lead time.\nPlease accept our apologies for the inconvenience.\nKind regards,\nMikel Etxarri",
  dicas=dict(pt="Thank you for your patience regarding… · Unfortunately, the shipment has been held at customs… · …the invoice did not match… · …damaged in our warehouse… · …on all the paperwork · We have now issued a corrected invoice… · …in stock… · …add one day to the usual lead time · Please accept our apologies for the inconvenience", es="Thank you for your patience regarding… · Unfortunately, the shipment has been held at customs… · …the invoice did not match… · …damaged in our warehouse… · …on all the paperwork · We have now issued a corrected invoice… · …in stock… · …add one day to the usual lead time · Please accept our apologies for the inconvenience", en="Thank you for your patience regarding… · Unfortunately, the shipment has been held at customs… · …the invoice did not match… · …damaged in our warehouse… · …on all the paperwork · We have now issued a corrected invoice… · …in stock… · …add one day to the usual lead time · Please accept our apologies for the inconvenience"),
 ),
 ex=[
  ["A supermarket chain has ___ an order for two thousand jars.", "placed", ["placed", "put", "made up"]],
  ["Two thousand ___ of piquillo peppers.", "jars", ["jars", "jaws", "jams"]],
  ["Are the peppers in ___?", "stock", ["stock", "stack", "stuck"]],
  ["The rest are in the ___ in Tudela.", "warehouse", ["warehouse", "wardrobe", "workhouse"]],
  ["The lead ___ is about three weeks.", "time", ["time", "term", "line"]],
  ["How will you ship the ___?", "goods", ["goods", "good", "goodness"]],
  ["Air ___ is too expensive for glass jars.", "freight", ["freight", "fright", "flight"]],
  ["Brazil ___ high tariffs on some imported food.", "imposes", ["imposes", "imports", "exposes"]],
  ["The importer sent the ___ in Portuguese.", "paperwork", ["paperwork", "papers work", "paperworks"]],
  ["…the list of ___ they'll pay.", "duties", ["duties", "duty's", "dues"]],
  ["…when the goods clear ___.", "customs", ["customs", "custom", "costumes"]],
  ["The ___ is stuck in Santos.", "shipment", ["shipment", "shipping's", "shipyard"]],
 ],
 ex2=[
  ["The ___ doesn't match the packing list.", "invoice", ["invoice", "invoices'", "voice"]],
  ["…the ___ list.", "packing", ["packing", "packed", "parking"]],
  ["Someone forgot to ___ the invoice.", "update", ["update", "upgrade", "upload"]],
  ["Every day in port means storage ___.", "fees", ["fees", "feeds", "fears"]],
  ["The delay will create a ___ of orders.", "backlog", ["backlog", "blackout", "logbook"]],
  ["The euro–real exchange ___ changed last week.", "rate", ["rate", "race", "ratio"]],
  ["The importer's payment ___ are thirty days.", "terms", ["terms", "times", "turns"]],
  ["The peppers are now out of ___ until March.", "stock", ["stock", "store", "storage"]],
 ],
 falar=[
  ["A supermarket chain in São Paulo has placed an order.", "Uma rede de supermercados de São Paulo fez um pedido.", "Una cadena de supermercados de São Paulo ha hecho un pedido."],
  ["Are they in stock?", "Eles estão em estoque?", "¿Los tenemos en stock?"],
  ["The lead time is about three weeks.", "O prazo de entrega é de umas três semanas.", "El plazo de entrega es de unas tres semanas."],
  ["How will you ship the goods — by air or by sea?", "Como vocês vão enviar as mercadorias — por avião ou por navio?", "¿Cómo vais a enviar la mercancía, por avión o por barco?"],
  ["Air freight is far too expensive for glass jars.", "O frete aéreo é caro demais para potes de vidro.", "El transporte aéreo es demasiado caro para botes de cristal."],
  ["Brazil imposes quite high tariffs on some imported food.", "O Brasil impõe tarifas bem altas sobre alguns alimentos importados.", "Brasil impone aranceles bastante altos a algunos alimentos importados."],
  ["The importer has sent me the paperwork in Portuguese.", "O importador me mandou a papelada em português.", "El importador me ha mandado los papeles en portugués."],
  ["The shipment is stuck in Santos.", "O carregamento está parado em Santos.", "El envío está retenido en Santos."],
  ["Customs say the invoice doesn't match the packing list.", "A alfândega diz que a nota fiscal não bate com a lista de embalagem.", "La aduana dice que la factura no coincide con la lista de embarque."],
  ["Send a corrected invoice today.", "Mande uma nota fiscal corrigida hoje.", "Manda hoy una factura corregida."],
 ],
 trans=[
  ["neg", "The goods have cleared customs.", ["The goods haven't cleared customs.", "The goods have not cleared customs."]],
  ["perg", "The peppers are in stock.", ["Are the peppers in stock?"]],
  ["sujeito", "The jar broke in the warehouse.", ["Twenty jars broke in the warehouse."], "Twenty jars"],
  ["corrigir", "The goods is in the warehouse.", ["The goods are in the warehouse."]],
  ["corrigir", "The supermarket made an order for two thousand jars.", ["The supermarket placed an order for two thousand jars."]],
  ["corrigir", "The importer sent many paperworks.", ["The importer sent a lot of paperwork."]],
  ["corrigir", "The shipment is stuck in the custom.", ["The shipment is stuck in customs.", "The shipment is stuck at customs."]],
  ["completar", "(…o armazém de Tudela) …the ___ in Tudela", ["warehouse"]],
  ["completar", "(…a nota fiscal corrigida) …the corrected ___", ["invoice"]],
  ["completar", "(…o porto de Santos) …the ___ of Santos", ["port"]],
 ],
))

L.append(dict(
 id=1543, tit="The deal fell through, so we drew up a new one: business phrasal verbs", pt="Phrasal verbs de negócios no C1: draw up (redigir), follow up (dar seguimento), fall through (não dar certo), call off (cancelar), bring forward / put back (adiantar / adiar), turn down (recusar), take on (contratar, assumir), carry out (realizar), go ahead (seguir em frente), back out (desistir), close down (fechar), take over (assumir o controle) e set aside (reservar)", es="Phrasal verbs de negocios en el C1: draw up (redactar), follow up (hacer seguimiento), fall through (no salir adelante), call off (cancelar), bring forward / put back (adelantar / aplazar), turn down (rechazar), take on (contratar, asumir), carry out (realizar), go ahead (seguir adelante), back out (echarse atrás), close down (cerrar), take over (hacerse con el control) y set aside (reservar)", en="Business phrasal verbs at C1: draw up, follow up, fall through, call off, bring forward / put back, turn down, take on, carry out, go ahead, back out, close down, take over and set aside",
 cenas=[dict(pt="O acordo com a rede britânica", es="El acuerdo con la cadena británica", en="The deal with the British chain"), dict(pt="Uma nova oportunidade", es="Una nueva oportunidad", en="A new opportunity")],
 dlg=[
  ["Mikel", "Bad news, Tomás. The deal with the British supermarket chain has fallen through.", "Má notícia, Tomás. O acordo com a rede de supermercados britânica não deu certo.", "Malas noticias, Tomás. El acuerdo con la cadena de supermercados británica se ha venido abajo."],
  ["Tomás", "What? We'd already drawn up the contract!", "O quê? Já tínhamos redigido o contrato!", "¿Qué? ¡Si ya habíamos redactado el contrato!"],
  ["Mikel", "They've been taken over by a larger group, and the new owners want to use their own suppliers.", "Eles foram comprados por um grupo maior, e os novos donos querem usar os próprios fornecedores.", "Los ha absorbido un grupo más grande, y los nuevos dueños quieren usar sus propios proveedores."],
  ["Tomás", "So they've backed out completely?", "Então eles desistiram completamente?", "¿Así que se han echado atrás del todo?"],
  ["Mikel", "Yes. They've called off next month's visit to the factory as well.", "Sim. Também cancelaram a visita à fábrica do mês que vem.", "Sí. También han cancelado la visita a la fábrica del mes que viene."],
  ["Tomás", "What a shame. Had we taken on extra staff for the order?", "Que pena. Tínhamos contratado mais funcionários para o pedido?", "Qué pena. ¿Habíamos contratado personal extra para el pedido?"],
  ["Mikel", "Fortunately not. Ms Etxeberria turned down my request to hire two more packers until the contract was signed.", "Felizmente não. A Sra. Etxeberria recusou o meu pedido de contratar mais dois embaladores até o contrato ser assinado.", "Por suerte no. La señora Etxeberria rechazó mi petición de contratar a dos empaquetadores más hasta que se firmara el contrato."],
  ["Tomás", "She was right. So what do we do now?", "Ela estava certa. E agora, o que fazemos?", "Tenía razón. ¿Y ahora qué hacemos?"],
 ],
 cena2=[
  ["Mikel", "We follow up the lead from Edinburgh. Ms Fraser wants to go ahead with a trial order.", "Damos seguimento ao contato de Edimburgo. A Sra. Fraser quer seguir em frente com um pedido de teste.", "Hacemos seguimiento del contacto de Edimburgo. La señora Fraser quiere seguir adelante con un pedido de prueba."],
  ["Tomás", "Great. When does she want it?", "Ótimo. Para quando ela quer?", "Genial. ¿Para cuándo lo quiere?"],
  ["Mikel", "She's asked us to bring the delivery forward to April, because a Spanish food festival has been put back to then.", "Ela pediu para adiantarmos a entrega para abril, porque um festival de comida espanhola foi adiado para essa data.", "Nos ha pedido que adelantemos la entrega a abril, porque han aplazado a esas fechas un festival de comida española."],
  ["Tomás", "Then let's set aside two hundred jars for her now, before the Brazilian order uses them all up.", "Então vamos reservar duzentos potes para ela agora, antes que o pedido brasileiro acabe com todos.", "Entonces apartemos ya doscientos botes para ella, antes de que el pedido brasileño los agote."],
 ],
 voc=[
  ["fall through", "não dar certo, fracassar", "venirse abajo, fracasar", "fail to happen"],
  ["draw up", "redigir, elaborar", "redactar, elaborar", "prepare a document"],
  ["take over", "assumir o controle, comprar", "absorber, hacerse con", "gain control of a company"],
  ["supplier", "fornecedor", "proveedor", "a company that provides goods"],
  ["back out", "desistir", "echarse atrás", "decide not to do something you agreed to"],
  ["call off", "cancelar", "cancelar, suspender", "cancel"],
  ["take on", "contratar", "contratar", "employ new staff"],
  ["turn down", "recusar", "rechazar", "refuse"],
  ["hire", "contratar", "contratar", "employ someone"],
  ["packer", "embalador", "empaquetador", "a person who packs goods"],
  ["follow up", "dar seguimento a", "hacer seguimiento de", "take further action on something"],
  ["lead", "contato promissor, pista", "contacto, posible cliente", "a possible customer"],
  ["go ahead with", "seguir em frente com", "seguir adelante con", "start or continue a plan"],
  ["trial order", "pedido de teste", "pedido de prueba", "a small first order to test a product"],
  ["bring forward", "adiantar", "adelantar", "move to an earlier date"],
  ["set aside", "reservar, separar", "apartar, reservar", "keep for a special purpose"],
 ],
 gram=dict(
  pt="<b>Acordos e documentos</b><br>• <i>draw up a contract · go ahead with a deal · the deal fell through · back out of a deal</i>" + HR +
     "<b>Datas e reuniões</b><br>• <i>bring a meeting forward</i> (adiantar) × <i>put it back / put it off</i> (adiar) · <i>call off</i> (cancelar)" + HR +
     "<b>Pessoas e empresas</b><br>• <i>take on staff · turn down a request · take over a company · close down a factory</i><br>• <i>follow up a lead · carry out a survey · set aside stock</i>" + HR +
     "<b>Separáveis e inseparáveis</b><br>• separáveis: <i>draw it up · call it off · turn it down · bring it forward · set them aside</i><br>• intransitivos: <i>fall through · back out · go ahead</i> (sem objeto)",
  es="<b>Acuerdos y documentos</b><br>• <i>draw up a contract · go ahead with a deal · the deal fell through · back out of a deal</i>" + HR +
     "<b>Fechas y reuniones</b><br>• <i>bring a meeting forward</i> (adelantar) × <i>put it back / put it off</i> (aplazar) · <i>call off</i> (cancelar)" + HR +
     "<b>Personas y empresas</b><br>• <i>take on staff · turn down a request · take over a company · close down a factory</i><br>• <i>follow up a lead · carry out a survey · set aside stock</i>" + HR +
     "<b>Separables e inseparables</b><br>• separables: <i>draw it up · call it off · turn it down · bring it forward · set them aside</i><br>• intransitivos: <i>fall through · back out · go ahead</i> (sin objeto)",
  en="<i>draw up · go ahead with · fall through · back out of</i>" + HR +
     "<i>bring forward</i> × <i>put back / put off · call off</i>" + HR +
     "<i>take on · turn down · take over · close down · follow up · carry out · set aside</i>" + HR +
     "Separable: <i>call it off</i> · intransitive: <i>fall through, back out</i>",
 ),
 leitura=dict(
  tit="When a takeover changes everything",
  texto="For small suppliers, a contract with a large retailer can be life-changing. It can mean higher volumes, a more stable income and the chance to grow. But it can also create dangerous dependence, as many small food producers discovered when the companies they supplied were taken over.\nTakeovers are a normal part of business life. A larger group buys a smaller company, often to gain market share, enter a new region or acquire a well-known brand. From the outside, little may seem to change: the shops keep the same name and the same staff. Behind the scenes, however, the new owners usually carry out a review of costs, contracts and suppliers.\nFor suppliers, this review can be decisive. New owners often prefer to work with suppliers they already know, or to centralise purchasing in order to negotiate lower prices. Contracts that were about to be signed may fall through, and existing agreements may not be renewed. Producers who had taken on extra staff or invested in new machinery to meet expected demand can suddenly find themselves in serious difficulty.\nBusiness advisers therefore recommend that small exporters avoid depending too heavily on a single customer. A common rule of thumb is that no client should represent more than a quarter of a company's sales. Advisers also suggest delaying major investments until contracts are signed, setting aside reserves for difficult periods and continuing to follow up new leads even when business is going well.\nNone of this makes takeovers less painful when they happen. But companies that have spread their risks are far more likely to survive the loss of an important client and, in some cases, to turn the setback into an opportunity to find new markets.",
  perguntas=[
   ["What danger can a contract with a large retailer create?", "dangerous dependence", ["dangerous dependence", "lower volumes", "less income"]],
   ["Why do larger groups take over smaller companies?", "to gain market share, enter a region or acquire a brand", ["to gain market share, enter a region or acquire a brand", "to close all shops", "to lower their own prices"]],
   ["What do new owners usually do behind the scenes?", "review costs, contracts and suppliers", ["review costs, contracts and suppliers", "change the shop names", "hire all new staff"]],
   ["What is the rule of thumb about clients?", "No client should represent more than a quarter of sales.", ["No client should represent more than a quarter of sales.", "One big client is best.", "Clients should pay in advance."]],
   ["What do advisers suggest about major investments?", "delay them until contracts are signed", ["delay them until contracts are signed", "make them as early as possible", "avoid them forever"]],
  ],
  glossario=[["retailer", "varejista", "minorista", "a company that sells to the public"], ["market share", "participação de mercado", "cuota de mercado", "a company's percentage of total sales"], ["centralise", "centralizar", "centralizar", "control from one place"], ["rule of thumb", "regra prática", "regla general", "a practical guideline"], ["setback", "revés", "revés, contratiempo", "a problem that delays progress"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um parágrafo (cerca de 130 palavras) contando um projeto, viagem ou acordo que não deu certo e o que aconteceu depois. Use pelo menos oito phrasal verbs de negócios.",
   es="Escribe un párrafo (unas 130 palabras) contando un proyecto, viaje o acuerdo que no salió adelante y qué pasó después. Usa al menos ocho phrasal verbs de negocios.",
   en="Write a paragraph (about 130 words) describing a project, trip or deal that fell through and what happened afterwards. Use at least eight business phrasal verbs."),
  min=120, usar=["drawn up", "fell through", "taken over", "backed out", "called off", "turned down", "follow up", "go ahead"],
  modelo="Last spring, my uncle's small software company in Curitiba was about to sign its biggest contract ever, with a chain of private schools. The lawyers had already drawn up the agreement, and my uncle was planning to take on three new programmers.\nThen, just two days before the signing, the deal fell through. The schools had been taken over by an international education group, which already had its own software. The new managers backed out of the agreement and called off the final meeting.\nFortunately, my uncle had turned down a bank loan for new offices until the contract was signed.\nInstead of giving up, he decided to follow up some old contacts in Paraná. Three months later, two universities agreed to go ahead with a pilot project, and the company is now bigger than ever.",
  dicas=dict(pt="…was about to sign… · The lawyers had already drawn up… · …planning to take on… · …the deal fell through · …had been taken over by… · The new managers backed out of… and called off… · …had turned down… · …decided to follow up… · …agreed to go ahead with…", es="…was about to sign… · The lawyers had already drawn up… · …planning to take on… · …the deal fell through · …had been taken over by… · The new managers backed out of… and called off… · …had turned down… · …decided to follow up… · …agreed to go ahead with…", en="…was about to sign… · The lawyers had already drawn up… · …planning to take on… · …the deal fell through · …had been taken over by… · The new managers backed out of… and called off… · …had turned down… · …decided to follow up… · …agreed to go ahead with…"),
 ),
 ex=[
  ["The deal with the British chain has fallen ___.", "through", ["through", "down", "off"]],
  ["We'd already drawn ___ the contract!", "up", ["up", "out", "on"]],
  ["The chain has been taken ___ by a larger group.", "over", ["over", "on", "off"]],
  ["The new owners want to use their own ___.", "suppliers", ["suppliers", "supplies", "supporters"]],
  ["Have they backed ___ completely?", "out", ["out", "off", "down"]],
  ["They've called ___ next month's visit.", "off", ["off", "out", "up"]],
  ["Had Basoa Foods taken ___ extra staff?", "on", ["on", "over", "up"]],
  ["Ms Etxeberria turned ___ Mikel's request.", "down", ["down", "over", "off"]],
  ["Mikel wanted to hire two more ___.", "packers", ["packers", "packets", "pickers"]],
  ["We follow ___ the lead from Edinburgh.", "up", ["up", "on", "out"]],
  ["Ms Fraser wants to go ___ with a trial order.", "ahead", ["ahead", "forward", "over"]],
  ["Ms Fraser wants a ___ order.", "trial", ["trial", "trail", "trivial"]],
 ],
 ex2=[
  ["Ms Fraser asked them to bring the delivery ___ to April.", "forward", ["forward", "ahead", "back"]],
  ["The festival has been put ___ to April.", "back", ["back", "forward", "ahead"]],
  ["Let's set ___ two hundred jars for her.", "aside", ["aside", "apart's", "away"]],
  ["The new owners carried ___ a review of all suppliers.", "out", ["out", "on", "over"]],
  ["The old canning factory in Lodosa closed ___ in 2019.", "down", ["down", "off", "out"]],
  ["Mikel will follow up the ___ from Edinburgh.", "lead", ["lead", "led", "load"]],
  ["Ms Etxeberria turned it ___ politely.", "down", ["down", "off", "over"]],
  ["The lawyers drew ___ the contract in English.", "up", ["up", "on", "out"]],
 ],
 falar=[
  ["The deal with the British supermarket chain has fallen through.", "O acordo com a rede de supermercados britânica não deu certo.", "El acuerdo con la cadena de supermercados británica se ha venido abajo."],
  ["We'd already drawn up the contract!", "Já tínhamos redigido o contrato!", "¡Si ya habíamos redactado el contrato!"],
  ["They've been taken over by a larger group.", "Eles foram comprados por um grupo maior.", "Los ha absorbido un grupo más grande."],
  ["So they've backed out completely?", "Então eles desistiram completamente?", "¿Así que se han echado atrás del todo?"],
  ["They've called off next month's visit to the factory as well.", "Também cancelaram a visita à fábrica do mês que vem.", "También han cancelado la visita a la fábrica del mes que viene."],
  ["Ms Etxeberria turned down my request to hire two more packers.", "A Sra. Etxeberria recusou o meu pedido de contratar mais dois embaladores.", "La señora Etxeberria rechazó mi petición de contratar a dos empaquetadores más."],
  ["We follow up the lead from Edinburgh.", "Damos seguimento ao contato de Edimburgo.", "Hacemos seguimiento del contacto de Edimburgo."],
  ["Ms Fraser wants to go ahead with a trial order.", "A Sra. Fraser quer seguir em frente com um pedido de teste.", "La señora Fraser quiere seguir adelante con un pedido de prueba."],
  ["She's asked us to bring the delivery forward to April.", "Ela pediu para adiantarmos a entrega para abril.", "Nos ha pedido que adelantemos la entrega a abril."],
  ["Let's set aside two hundred jars for her now.", "Vamos reservar duzentos potes para ela agora.", "Apartemos ya doscientos botes para ella."],
 ],
 trans=[
  ["neg", "The British chain went ahead with the deal.", ["The British chain didn't go ahead with the deal.", "The British chain did not go ahead with the deal."]],
  ["perg", "Basoa Foods took on extra staff.", ["Did Basoa Foods take on extra staff?"]],
  ["sujeito", "The buyer backed out of the deal.", ["The new owners backed out of the deal."], "The new owners"],
  ["corrigir", "The deal fell down at the last minute.", ["The deal fell through at the last minute."]],
  ["corrigir", "Ms Etxeberria turned off Mikel's request.", ["Ms Etxeberria turned down Mikel's request."]],
  ["corrigir", "They called out the visit to the factory.", ["They called off the visit to the factory."]],
  ["corrigir", "The festival was brought back to April, so it is later now.", ["The festival was put back to April, so it is later now."]],
  ["completar", "(…o pedido de teste da Sra. Fraser) …Ms Fraser's trial ___", ["order"]],
  ["completar", "(…os novos donos da rede) …the chain's new ___", ["owners"]],
  ["completar", "(…a visita à fábrica) …the visit to the ___", ["factory"]],
 ],
))

L.append(dict(
 id=1544, tit="Break even, gain market share and cut costs: business collocations", pt="Collocations de negócios no C1: lucro e prejuízo (make a profit / a loss, break even, turn a profit, go bankrupt / go out of business), mercado (gain / lose market share, enter a market, launch a product, a niche market), custos (cut / reduce costs, keep costs down, a tight budget, overheads) e metas (meet a target / a deadline, miss a deadline, exceed expectations)", es="Colocaciones de negocios en el C1: beneficios y pérdidas (make a profit / a loss, break even, turn a profit, go bankrupt / go out of business), mercado (gain / lose market share, enter a market, launch a product, a niche market), costes (cut / reduce costs, keep costs down, a tight budget, overheads) y objetivos (meet a target / a deadline, miss a deadline, exceed expectations)", en="Business collocations at C1: profit and loss (make a profit / a loss, break even, turn a profit, go bankrupt / go out of business), markets (gain / lose market share, enter a market, launch a product, a niche market), costs (cut / reduce costs, keep costs down, a tight budget, overheads) and targets (meet a target / a deadline, miss a deadline, exceed expectations)",
 cenas=[dict(pt="A reunião de resultados", es="La reunión de resultados", en="The results meeting"), dict(pt="O novo produto", es="El nuevo producto", en="The new product")],
 dlg=[
  ["Ms Etxeberria", "Let's look at this year's figures. The good news is that the export division has finally turned a profit.", "Vamos ver os números deste ano. A boa notícia é que a divisão de exportação finalmente deu lucro.", "Veamos las cifras de este año. La buena noticia es que la división de exportación por fin ha dado beneficios."],
  ["Mikel", "After three years of making a loss, that's quite an achievement.", "Depois de três anos dando prejuízo, isso é uma grande conquista.", "Después de tres años con pérdidas, es todo un logro."],
  ["Ms Etxeberria", "Last year we only just broke even. This year we've exceeded expectations, mainly thanks to Brazil.", "No ano passado só empatamos. Este ano superamos as expectativas, principalmente graças ao Brasil.", "El año pasado apenas cubrimos gastos. Este año hemos superado las expectativas, sobre todo gracias a Brasil."],
  ["Tomás", "Have we gained market share in the UK as well?", "Ganhamos participação de mercado no Reino Unido também?", "¿Hemos ganado cuota de mercado en el Reino Unido también?"],
  ["Ms Etxeberria", "A little. But we lost the supermarket deal, so we didn't meet our sales target there.", "Um pouco. Mas perdemos o acordo com o supermercado, então não batemos a nossa meta de vendas lá.", "Un poco. Pero perdimos el acuerdo con el supermercado, así que allí no alcanzamos el objetivo de ventas."],
  ["Mikel", "And costs? Transport prices went up a lot.", "E os custos? Os preços do transporte subiram muito.", "¿Y los costes? Los precios del transporte subieron mucho."],
  ["Ms Etxeberria", "We managed to keep costs down by sharing containers with two other producers. Our overheads are lower too, now that we've moved to a smaller office.", "Conseguimos manter os custos baixos dividindo contêineres com outros dois produtores. As nossas despesas fixas também estão menores, agora que mudamos para um escritório menor.", "Conseguimos contener los costes compartiendo contenedores con otros dos productores. Los gastos generales también son menores desde que nos mudamos a una oficina más pequeña."],
  ["Tomás", "That's impressive, especially on such a tight budget.", "Isso é impressionante, ainda mais com um orçamento tão apertado.", "Es impresionante, sobre todo con un presupuesto tan ajustado."],
 ],
 cena2=[
  ["Ms Etxeberria", "Next year, I'd like to launch a new product: a premium asparagus soup for the gourmet market.", "No ano que vem, eu gostaria de lançar um produto novo: uma sopa de aspargos premium para o mercado gourmet.", "El año que viene me gustaría lanzar un producto nuevo: una crema de espárragos prémium para el mercado gourmet."],
  ["Mikel", "It's a niche market, but the margins are good.", "É um mercado de nicho, mas as margens são boas.", "Es un mercado de nicho, pero los márgenes son buenos."],
  ["Tomás", "Could we enter the Brazilian market with it? Gourmet food is growing fast in São Paulo.", "Poderíamos entrar no mercado brasileiro com ela? A comida gourmet está crescendo rápido em São Paulo.", "¿Podríamos entrar en el mercado brasileño con ella? La comida gourmet crece rápido en São Paulo."],
  ["Ms Etxeberria", "Possibly. But first we need to meet the deadline for the Edinburgh festival. Let's not miss that one!", "Talvez. Mas primeiro precisamos cumprir o prazo do festival de Edimburgo. Não vamos perder esse!", "Puede. Pero primero tenemos que cumplir el plazo del festival de Edimburgo. ¡Que no se nos pase!"],
 ],
 voc=[
  ["figures", "números, cifras", "cifras", "numbers, especially financial results"],
  ["turn a profit", "dar lucro", "dar beneficios", "start making money"],
  ["make a loss", "dar prejuízo", "tener pérdidas", "lose money"],
  ["achievement", "conquista", "logro", "something done successfully"],
  ["break even", "empatar (sem lucro nem prejuízo)", "cubrir gastos, alcanzar el punto de equilibrio", "make neither a profit nor a loss"],
  ["exceed expectations", "superar as expectativas", "superar las expectativas", "be better than expected"],
  ["gain market share", "ganhar participação de mercado", "ganar cuota de mercado", "increase your percentage of a market"],
  ["meet a target", "bater uma meta", "alcanzar un objetivo", "achieve a goal"],
  ["keep costs down", "manter os custos baixos", "contener los costes", "prevent costs from rising"],
  ["container", "contêiner", "contenedor", "a large metal box for transporting goods"],
  ["overheads", "despesas fixas", "gastos generales", "regular business costs such as rent"],
  ["tight budget", "orçamento apertado", "presupuesto ajustado", "a small amount of money to spend"],
  ["launch a product", "lançar um produto", "lanzar un producto", "make a new product available"],
  ["niche market", "mercado de nicho", "mercado de nicho", "a small, specialised market"],
  ["enter a market", "entrar num mercado", "entrar en un mercado", "start selling in a new market"],
  ["meet a deadline", "cumprir um prazo", "cumplir un plazo", "finish something on time"],
 ],
 gram=dict(
  pt="<b>Lucro e prejuízo</b><br>• <i>make a profit / a loss · turn a profit · break even · go bankrupt · go out of business</i><br>• Não: <i>win a profit</i> ✗" + HR +
     "<b>Mercado</b><br>• <i>gain / lose market share · enter / break into a market · launch a product · a niche market · a gap in the market</i>" + HR +
     "<b>Custos</b><br>• <i>cut / reduce / keep down costs · overheads · a tight budget · go over budget</i>" + HR +
     "<b>Metas e prazos</b><br>• <i>meet / hit a target · meet a deadline · miss a deadline · exceed expectations · fall short of a target</i>",
  es="<b>Beneficios y pérdidas</b><br>• <i>make a profit / a loss · turn a profit · break even · go bankrupt · go out of business</i><br>• No: <i>win a profit</i> ✗" + HR +
     "<b>Mercado</b><br>• <i>gain / lose market share · enter / break into a market · launch a product · a niche market · a gap in the market</i>" + HR +
     "<b>Costes</b><br>• <i>cut / reduce / keep down costs · overheads · a tight budget · go over budget</i>" + HR +
     "<b>Objetivos y plazos</b><br>• <i>meet / hit a target · meet a deadline · miss a deadline · exceed expectations · fall short of a target</i>",
  en="<i>make a profit / loss · turn a profit · break even · go bankrupt</i>" + HR +
     "<i>gain market share · enter a market · launch a product · niche market</i>" + HR +
     "<i>cut costs · keep costs down · overheads · tight budget</i>" + HR +
     "<i>meet a target / deadline · miss a deadline · exceed expectations</i>",
 ),
 leitura=dict(
  tit="Small company, global ambitions",
  texto="It is often assumed that international trade is the territory of large corporations. In reality, small and medium-sized enterprises account for a significant share of exports in many European countries, and their number has grown thanks to digital tools that make it easier to find customers abroad.\nFor a small company, entering a foreign market is a major decision. It requires time, money and patience, and the first years are frequently loss-making. Market research must be carried out, products may need to be adapted to local tastes or regulations, and new partners must be found. Many companies only break even after three or four years, and some never manage to turn a profit abroad at all.\nSuccessful small exporters tend to share several characteristics. First, they focus on a niche market rather than trying to compete with large companies on price. A cheese producer is unlikely to beat a multinational in mass-market supermarkets, but may do very well in delicatessens and restaurants where quality and origin matter more than cost.\nSecond, they keep costs down creatively. Sharing transport with other producers, using online marketplaces and attending trade fairs as part of regional groups can significantly reduce overheads.\nThird, they set realistic targets. Rather than aiming to gain large market share quickly, they measure success in terms of steady growth and long-term relationships with reliable customers.\nFinally, they are prepared for setbacks. Currency changes, new tariffs or the loss of a key customer can undo months of work. Those who survive are usually those who have diversified their markets and kept enough money in reserve to wait for better times. For such companies, exporting is not a quick route to profit, but a long-term investment in growth.",
  perguntas=[
   ["What has helped small companies to export more?", "digital tools", ["digital tools", "lower taxes", "larger factories"]],
   ["When do many small exporters break even?", "after three or four years", ["after three or four years", "in the first month", "never"]],
   ["Why should small companies focus on niche markets?", "They can't compete with large companies on price.", ["They can't compete with large companies on price.", "Niche markets are bigger.", "Supermarkets prefer them."]],
   ["How do small exporters keep costs down?", "sharing transport and attending fairs in groups", ["sharing transport and attending fairs in groups", "paying lower salaries", "avoiding marketing"]],
   ["How do successful small exporters measure success?", "steady growth and long-term relationships", ["steady growth and long-term relationships", "rapid market share", "the number of employees"]],
  ],
  glossario=[["enterprise", "empresa", "empresa", "a business or company"], ["loss-making", "deficitário", "con pérdidas", "losing money"], ["delicatessen", "delicatéssen", "tienda gourmet", "a shop selling high-quality foods"], ["trade fair", "feira comercial", "feria comercial", "an event where companies show their products"], ["undo", "desfazer", "deshacer", "destroy the effect of something"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um parágrafo (cerca de 130 palavras) resumindo o ano de uma empresa, projeto ou loja (real ou inventada): resultados, custos, mercado, metas e planos. Use pelo menos oito collocations de negócios.",
   es="Escribe un párrafo (unas 130 palabras) resumiendo el año de una empresa, proyecto o tienda (real o inventada): resultados, costes, mercado, objetivos y planes. Usa al menos ocho colocaciones de negocios.",
   en="Write a paragraph (about 130 words) summarising the year of a company, project or shop (real or invented): results, costs, market, targets and plans. Use at least eight business collocations."),
  min=120, usar=["made a loss", "broke even", "turned a profit", "exceeded expectations", "market share", "keep costs down", "met our target", "launch"],
  modelo="It has been a remarkable year for our small coffee roastery in Curitiba. When we opened in 2023, we made a loss for the first eighteen months, and last year we only just broke even.\nThis year, however, we finally turned a profit. Sales of our specialty beans exceeded expectations, especially online, and we have gained market share among independent cafés in the south of Brazil.\nWe managed to keep costs down by buying directly from three family farms and sharing a delivery van with a local bakery. Our overheads also fell after we moved production to a cheaper unit outside the city.\nWe met our target of supplying fifty cafés, although we missed one important deadline in December.\nNext year, we plan to launch a range of decaffeinated coffees for a growing niche market.",
  dicas=dict(pt="It has been a remarkable year for… · …we made a loss for the first… · …we only just broke even · …we finally turned a profit · Sales… exceeded expectations · …we have gained market share among… · We managed to keep costs down by… · Our overheads also fell… · We met our target of… · …we missed one important deadline · …we plan to launch…", es="It has been a remarkable year for… · …we made a loss for the first… · …we only just broke even · …we finally turned a profit · Sales… exceeded expectations · …we have gained market share among… · We managed to keep costs down by… · Our overheads also fell… · We met our target of… · …we missed one important deadline · …we plan to launch…", en="It has been a remarkable year for… · …we made a loss for the first… · …we only just broke even · …we finally turned a profit · Sales… exceeded expectations · …we have gained market share among… · We managed to keep costs down by… · Our overheads also fell… · We met our target of… · …we missed one important deadline · …we plan to launch…"),
 ),
 ex=[
  ["Let's look at this year's ___.", "figures", ["figures", "figure's", "fingers"]],
  ["The export division has finally turned a ___.", "profit", ["profit", "prophet", "profile"]],
  ["After three years of making a ___, …", "loss", ["loss", "lose", "lost"]],
  ["That's quite an ___.", "achievement", ["achievement", "achieve", "achiever"]],
  ["Last year Basoa Foods only just broke ___.", "even", ["even", "event", "evenly"]],
  ["This year Basoa Foods has ___ expectations.", "exceeded", ["exceeded", "accepted", "excused"]],
  ["Has Basoa Foods gained market ___ in the UK?", "share", ["share", "shore", "sharing"]],
  ["Basoa Foods didn't meet its sales ___ in the UK.", "target", ["target", "targets'", "tariff"]],
  ["Basoa Foods managed to keep costs ___.", "down", ["down", "low's", "off"]],
  ["…by sharing ___ with two other producers.", "containers", ["containers", "contents", "contracts"]],
  ["Basoa Foods' ___ are lower now.", "overheads", ["overheads", "overhead's", "headlines"]],
  ["…on such a ___ budget.", "tight", ["tight", "tide", "light"]],
 ],
 ex2=[
  ["Ms Etxeberria would like to ___ a new product.", "launch", ["launch", "lunch", "lunge"]],
  ["It's a ___ market, but the margins are good.", "niche", ["niche", "nice", "nitch's"]],
  ["Could Basoa Foods ___ the Brazilian market with the soup?", "enter", ["enter", "entry", "into"]],
  ["Basoa Foods needs to meet the ___ for the Edinburgh festival.", "deadline", ["deadline", "headline", "dateline"]],
  ["Let's not ___ that deadline!", "miss", ["miss", "lose's", "loss"]],
  ["The old cannery went ___ in 2009.", "bankrupt", ["bankrupt", "bankruptcy", "broken"]],
  ["Many small shops in the Old Town have gone out of ___.", "business", ["business", "busy", "businesses'"]],
  ["The soup project went over ___.", "budget", ["budget", "budge", "badge"]],
 ],
 falar=[
  ["The export division has finally turned a profit.", "A divisão de exportação finalmente deu lucro.", "La división de exportación por fin ha dado beneficios."],
  ["After three years of making a loss, that's quite an achievement.", "Depois de três anos dando prejuízo, isso é uma grande conquista.", "Después de tres años con pérdidas, es todo un logro."],
  ["Last year we only just broke even.", "No ano passado só empatamos.", "El año pasado apenas cubrimos gastos."],
  ["This year we've exceeded expectations.", "Este ano superamos as expectativas.", "Este año hemos superado las expectativas."],
  ["Have we gained market share in the UK as well?", "Ganhamos participação de mercado no Reino Unido também?", "¿Hemos ganado cuota de mercado en el Reino Unido también?"],
  ["We didn't meet our sales target there.", "Não batemos a nossa meta de vendas lá.", "Allí no alcanzamos el objetivo de ventas."],
  ["We managed to keep costs down by sharing containers.", "Conseguimos manter os custos baixos dividindo contêineres.", "Conseguimos contener los costes compartiendo contenedores."],
  ["That's impressive, especially on such a tight budget.", "Isso é impressionante, ainda mais com um orçamento tão apertado.", "Es impresionante, sobre todo con un presupuesto tan ajustado."],
  ["I'd like to launch a new product for the gourmet market.", "Eu gostaria de lançar um produto novo para o mercado gourmet.", "Me gustaría lanzar un producto nuevo para el mercado gourmet."],
  ["First we need to meet the deadline for the Edinburgh festival.", "Primeiro precisamos cumprir o prazo do festival de Edimburgo.", "Primero tenemos que cumplir el plazo del festival de Edimburgo."],
 ],
 trans=[
  ["neg", "Basoa Foods met its sales target in the UK.", ["Basoa Foods didn't meet its sales target in the UK.", "Basoa Foods did not meet its sales target in the UK."]],
  ["perg", "The export division has turned a profit.", ["Has the export division turned a profit?"]],
  ["sujeito", "The producer shared containers with Basoa Foods.", ["Two other producers shared containers with Basoa Foods."], "Two other producers"],
  ["corrigir", "The export division won a profit this year.", ["The export division made a profit this year.", "The export division turned a profit this year."]],
  ["corrigir", "Basoa Foods only just broke equal last year.", ["Basoa Foods only just broke even last year."]],
  ["corrigir", "Basoa Foods must reach the deadline for the festival.", ["Basoa Foods must meet the deadline for the festival."]],
  ["corrigir", "Basoa Foods earned market share in the UK.", ["Basoa Foods gained market share in the UK."]],
  ["completar", "(…a divisão de exportação) …the export ___", ["division"]],
  ["completar", "(…a sopa de aspargos premium) …the premium asparagus ___", ["soup"]],
  ["completar", "(…o mercado gourmet de São Paulo) …the São Paulo gourmet ___", ["market"]],
 ],
))

L.append(dict(
 id=1545, tit="A piece of advice and some useful feedback: countable and uncountable nouns in business", pt="Substantivos contáveis e incontáveis no inglês de negócios no C1: incontáveis comuns (advice, information, feedback, equipment, research, luggage, furniture, progress, knowledge, evidence), como contá-los (a piece of advice, an item of equipment, a great deal of, a little, much) e palavras com dois sentidos (business / a business, experience / an experience, work / a work, paper / a paper, room / a room)", es="Sustantivos contables e incontables en el inglés de negocios en el C1: incontables comunes (advice, information, feedback, equipment, research, luggage, furniture, progress, knowledge, evidence), cómo contarlos (a piece of advice, an item of equipment, a great deal of, a little, much) y palabras con dos sentidos (business / a business, experience / an experience, work / a work, paper / a paper, room / a room)", en="Countable and uncountable nouns in business English at C1: common uncountables (advice, information, feedback, equipment, research, luggage, furniture, progress, knowledge, evidence), how to count them (a piece of advice, an item of equipment, a great deal of, a little, much) and words with two meanings (business / a business, experience / an experience, work / a work, paper / a paper, room / a room)",
 cenas=[dict(pt="Preparando a feira de Edimburgo", es="Preparando la feria de Edimburgo", en="Preparing for the Edinburgh fair"), dict(pt="Depois da feira", es="Después de la feria", en="After the fair")],
 dlg=[
  ["Mikel", "Tomás, I've written the email to the festival organisers. Can you check it? I asked them for \"some informations about the stand\".", "Tomás, escrevi o e-mail para os organizadores do festival. Você pode revisar? Pedi a eles \"some informations about the stand\".", "Tomás, he escrito el correo a los organizadores del festival. ¿Lo revisas? Les pido \"some informations about the stand\"."],
  ["Tomás", "Almost perfect. Just one thing: \"information\" is uncountable in English. No \"s\" — \"some information\".", "Quase perfeito. Só uma coisa: \"information\" é incontável em inglês. Sem \"s\" — \"some information\".", "Casi perfecto. Solo una cosa: \"information\" es incontable en inglés. Sin \"s\": \"some information\"."],
  ["Mikel", "But in Spanish we say \"informaciones\".", "Mas em espanhol a gente diz \"informaciones\".", "Pero en español decimos \"informaciones\"."],
  ["Tomás", "In Portuguese too. And it's the same with \"advice\", \"equipment\" and \"feedback\".", "Em português também. E é a mesma coisa com \"advice\", \"equipment\" e \"feedback\".", "En portugués también. Y pasa lo mismo con \"advice\", \"equipment\" y \"feedback\"."],
  ["Mikel", "So how do I ask for one?", "Então como eu peço um?", "¿Y cómo pido uno?"],
  ["Tomás", "\"A piece of advice\", \"an item of equipment\". Or just \"some advice\".", "\"A piece of advice\", \"an item of equipment\". Ou só \"some advice\".", "\"A piece of advice\", \"an item of equipment\". O simplemente \"some advice\"."],
  ["Mikel", "And I wrote \"We'll bring many equipments for the tasting.\"", "E eu escrevi \"We'll bring many equipments for the tasting.\"", "Y he escrito \"We'll bring many equipments for the tasting.\""],
  ["Tomás", "\"We'll bring a lot of equipment\" — or \"several items of equipment\", if you want to sound more precise.", "\"We'll bring a lot of equipment\" — ou \"several items of equipment\", se quiser soar mais preciso.", "\"We'll bring a lot of equipment\", o \"several items of equipment\" si quieres sonar más preciso."],
 ],
 cena2=[
  ["Mikel", "The fair was a great success. We got a great deal of useful feedback, and three shops want to do business with us.", "A feira foi um grande sucesso. Recebemos muitos comentários úteis, e três lojas querem fazer negócio conosco.", "La feria fue un gran éxito. Recibimos muchísimos comentarios útiles, y tres tiendas quieren hacer negocios con nosotros."],
  ["Tomás", "And the woman who runs a business in Glasgow?", "E a mulher que tem uma empresa em Glasgow?", "¿Y la mujer que tiene un negocio en Glasgow?"],
  ["Mikel", "She said it had been an experience to try our soup. I hope that's good!", "Ela disse que provar a nossa sopa tinha sido uma experiência. Espero que isso seja bom!", "Dijo que probar nuestra crema había sido toda una experiencia. ¡Espero que sea bueno!"],
  ["Tomás", "It is! And she has years of experience in gourmet food, so her opinion counts.", "É, sim! E ela tem anos de experiência em comida gourmet, então a opinião dela conta.", "¡Lo es! Y tiene años de experiencia en comida gourmet, así que su opinión cuenta."],
 ],
 voc=[
  ["organiser", "organizador", "organizador", "a person who plans an event"],
  ["information", "informação, informações", "información", "facts about something (uncountable)"],
  ["stand", "estande", "stand, puesto", "a small area where a company shows products at a fair"],
  ["uncountable", "incontável", "incontable", "a noun that has no plural form"],
  ["advice", "conselho(s)", "consejo(s)", "opinions about what someone should do (uncountable)"],
  ["equipment", "equipamento(s)", "equipo, material", "tools and machines (uncountable)"],
  ["feedback", "comentários, retorno", "comentarios, valoración", "opinions about how good something is (uncountable)"],
  ["a piece of advice", "um conselho", "un consejo", "one suggestion"],
  ["an item of equipment", "um equipamento", "un aparato, un elemento del equipo", "one tool or machine"],
  ["tasting", "degustação", "degustación", "an event where people try food or drink"],
  ["precise", "preciso", "preciso", "exact"],
  ["a great deal of", "muito(a)", "muchísimo", "a large amount of (uncountable)"],
  ["do business with", "fazer negócio com", "hacer negocios con", "buy and sell with someone"],
  ["run a business", "ter uma empresa", "llevar un negocio", "manage a company"],
  ["an experience", "uma experiência (vivência)", "una experiencia (vivencia)", "something that happens to you"],
  ["experience", "experiência (conhecimento)", "experiencia (conocimiento)", "knowledge gained over time (uncountable)"],
 ],
 gram=dict(
  pt="<b>Incontáveis (sem plural, sem a/an)</b><br>• <i>information · advice · feedback · equipment · research · evidence · progress · knowledge · luggage · furniture · news · paperwork</i><br>• <i>The information <b>is</b> correct.</i> (verbo no singular)" + HR +
     "<b>Como contar</b><br>• <i>a piece of advice / information / evidence · an item of equipment / news</i><br>• <i>much · a little · a great deal of · a lot of</i> (+ incontável) × <i>many · a few · a number of</i> (+ contável)" + HR +
     "<b>Dois sentidos</b><br>• <i>business</i> (negócios) / <i>a business</i> (uma empresa) · <i>experience</i> (experiência) / <i>an experience</i> (uma vivência)<br>• <i>work</i> (trabalho) / <i>a work</i> (uma obra) · <i>paper</i> (papel) / <i>a paper</i> (um artigo, um jornal) · <i>room</i> (espaço) / <i>a room</i> (um cômodo)" + HR +
     "<b>Erros típicos</b><br>• <i>informations ✗ · advices ✗ · equipments ✗ · researches ✗ · an advice ✗</i>",
  es="<b>Incontables (sin plural, sin a/an)</b><br>• <i>information · advice · feedback · equipment · research · evidence · progress · knowledge · luggage · furniture · news · paperwork</i><br>• <i>The information <b>is</b> correct.</i> (verbo en singular)" + HR +
     "<b>Cómo contar</b><br>• <i>a piece of advice / information / evidence · an item of equipment / news</i><br>• <i>much · a little · a great deal of · a lot of</i> (+ incontable) × <i>many · a few · a number of</i> (+ contable)" + HR +
     "<b>Dos sentidos</b><br>• <i>business</i> (negocios) / <i>a business</i> (una empresa) · <i>experience</i> (experiencia) / <i>an experience</i> (una vivencia)<br>• <i>work</i> (trabajo) / <i>a work</i> (una obra) · <i>paper</i> (papel) / <i>a paper</i> (un artículo, un periódico) · <i>room</i> (espacio) / <i>a room</i> (una habitación)" + HR +
     "<b>Errores típicos</b><br>• <i>informations ✗ · advices ✗ · equipments ✗ · researches ✗ · an advice ✗</i>",
  en="<i>information · advice · feedback · equipment · research · evidence · progress · news</i> — no plural" + HR +
     "<i>a piece of advice · an item of equipment · much · a great deal of</i>" + HR +
     "<i>business / a business · experience / an experience · work / a work · room / a room</i>" + HR +
     "Not: <i>informations, advices, equipments, an advice</i>",
 ),
 leitura=dict(
  tit="Why trade fairs still matter",
  texto="In an age of video calls and online marketplaces, it might seem surprising that companies still spend considerable sums travelling to trade fairs. Stands are expensive, equipment must be transported, and staff may spend several days away from the office. Yet for many exporters, especially in the food sector, fairs remain one of the most effective ways to find new customers.\nThe main reason is trust. Buyers who are considering a new supplier want evidence of quality, and there is no better evidence than tasting the product, meeting the people who make it and asking questions face to face. A brief conversation at a stand can achieve more progress than weeks of emails.\nFairs also provide a great deal of market information. Exhibitors can observe what competitors are offering, which products attract the most attention and how prices compare. Many companies return home with useful feedback from visitors, ranging from comments on packaging to suggestions for new flavours.\nFor smaller companies, preparation is essential. Experienced exhibitors offer several pieces of advice: decide in advance which buyers you want to meet and contact them before the fair; train staff to speak confidently about the product, ideally in the local language; prepare clear information sheets and price lists; and above all, follow up every promising contact within a few days. A business card left in a drawer is a wasted opportunity.\nThe research on trade fairs is not entirely conclusive. Some studies suggest that their value is declining as more purchasing moves online. But many exporters argue that, in business as in life, nothing replaces a handshake and a shared experience. A buyer who has tasted your cheese at a crowded stand in Edinburgh is far more likely to remember it than one who has only seen a photograph.",
  perguntas=[
   ["Why do companies still go to trade fairs?", "to build trust and find new customers", ["to build trust and find new customers", "because they are cheap", "to avoid emails"]],
   ["What is the best evidence of quality for buyers?", "tasting the product and meeting the makers", ["tasting the product and meeting the makers", "a website", "a low price"]],
   ["What kind of information can exhibitors gain?", "what competitors offer and how prices compare", ["what competitors offer and how prices compare", "customers' home addresses", "tax rules"]],
   ["What is the most important piece of advice?", "follow up every promising contact within a few days", ["follow up every promising contact within a few days", "bring as much equipment as possible", "avoid local languages"]],
   ["What do some studies suggest?", "The value of fairs is declining.", ["The value of fairs is declining.", "Fairs are becoming more important.", "Fairs have never been useful."]],
  ],
  glossario=[["considerable", "considerável", "considerable", "large"], ["exhibitor", "expositor", "expositor", "a company showing products at a fair"], ["packaging", "embalagem", "envase, embalaje", "the materials used to wrap a product"], ["conclusive", "conclusivo", "concluyente", "proving something clearly"], ["handshake", "aperto de mão", "apretón de manos", "the act of shaking hands"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um parágrafo (cerca de 130 palavras) dando conselhos a uma empresa pequena que vai participar da primeira feira comercial. Use pelo menos oito substantivos incontáveis ou expressões para contá-los, sem erros de plural.",
   es="Escribe un párrafo (unas 130 palabras) dando consejos a una pequeña empresa que va a participar en su primera feria comercial. Usa al menos ocho sustantivos incontables o expresiones para contarlos, sin errores de plural.",
   en="Write a paragraph (about 130 words) giving advice to a small company that is going to its first trade fair. Use at least eight uncountable nouns or expressions for counting them, with no plural mistakes."),
  min=120, usar=["pieces of advice", "information", "equipment", "item of equipment", "feedback", "research", "a great deal of", "experience"],
  modelo="If your company is going to its first trade fair, here are a few pieces of advice from someone who has made every possible mistake.\nFirst, do some research on the visitors and exhibitors before you go, and contact the buyers you most want to meet.\nSecond, prepare clear information about your products in the local language. One short leaflet is better than ten pages that nobody reads.\nThird, check your equipment carefully. At my first fair, a single missing item of equipment, a cable for the fridge, almost ruined the whole tasting.\nDuring the fair, ask visitors for feedback and write it down. You will receive a great deal of useful feedback, but you will forget most of them by the evening.\nFinally, remember that experience matters more than perfection: every fair teaches you something new.",
  dicas=dict(pt="…here are a few pieces of advice… · …do some research on… · …prepare clear information about… · …check your equipment carefully · …a single missing item of equipment… · …ask visitors for feedback… · …a great deal of… · …experience matters more than…", es="…here are a few pieces of advice… · …do some research on… · …prepare clear information about… · …check your equipment carefully · …a single missing item of equipment… · …ask visitors for feedback… · …a great deal of… · …experience matters more than…", en="…here are a few pieces of advice… · …do some research on… · …prepare clear information about… · …check your equipment carefully · …a single missing item of equipment… · …ask visitors for feedback… · …a great deal of… · …experience matters more than…"),
 ),
 ex=[
  ["Mikel wrote to the festival ___.", "organisers", ["organisers", "organs", "organisations'"]],
  ["Mikel asked for some ___ about the stand.", "information", ["information", "informations", "an information"]],
  ["\"Information\" is ___ in English.", "uncountable", ["uncountable", "uncounted", "countless's"]],
  ["Mikel needs some ___ about the stand.", "advice", ["advice", "advices", "an advice"]],
  ["Can you give me a ___ of advice?", "piece", ["piece", "peace", "pace"]],
  ["Basoa Foods will bring a lot of ___ for the tasting.", "equipment", ["equipment", "equipments", "an equipment"]],
  ["Several ___ of equipment.", "items", ["items", "item", "itemes"]],
  ["Mikel wants to sound more ___.", "precise", ["precise", "precious", "precisely"]],
  ["Basoa Foods got a great ___ of useful feedback.", "deal", ["deal", "lot's", "many"]],
  ["Basoa Foods got a lot of useful ___ at the fair.", "feedback", ["feedback", "feedbacks", "a feedback"]],
  ["Three shops want to do ___ with Basoa Foods.", "business", ["business", "businesses", "a business"]],
  ["The woman from Glasgow runs a ___ there.", "business", ["business", "busy", "businesses"]],
 ],
 ex2=[
  ["She said it had been ___ experience to try the soup.", "an", ["an", "a", "the's"]],
  ["She has years of ___ in gourmet food.", "experience", ["experience", "experiences", "an experience"]],
  ["The fair ___ was very positive.", "news", ["news", "new", "newses"]],
  ["The news about the fair ___ excellent.", "was", ["was", "were", "are"]],
  ["Basoa Foods has made a lot of ___ this year.", "progress", ["progress", "progresses", "a progress"]],
  ["The Glasgow buyer has done a lot of ___ on Spanish food.", "research", ["research", "researches", "a research"]],
  ["Is there ___ room on the stand for a fridge?", "enough", ["enough", "many", "a few"]],
  ["How ___ luggage did Mikel take to Edinburgh?", "much", ["much", "many", "a lot"]],
 ],
 falar=[
  ["I asked them for some information about the stand.", "Pedi a eles algumas informações sobre o estande.", "Les pedí información sobre el stand."],
  ["\"Information\" is uncountable in English.", "\"Information\" é incontável em inglês.", "\"Information\" es incontable en inglés."],
  ["It's the same with \"advice\", \"equipment\" and \"feedback\".", "É a mesma coisa com \"advice\", \"equipment\" e \"feedback\".", "Pasa lo mismo con \"advice\", \"equipment\" y \"feedback\"."],
  ["Could you give me a piece of advice?", "Você poderia me dar um conselho?", "¿Me podrías dar un consejo?"],
  ["We'll bring a lot of equipment for the tasting.", "Vamos levar muito equipamento para a degustação.", "Llevaremos mucho material para la degustación."],
  ["We got a great deal of useful feedback.", "Recebemos muitos comentários úteis.", "Recibimos muchísimos comentarios útiles."],
  ["Three shops want to do business with us.", "Três lojas querem fazer negócio conosco.", "Tres tiendas quieren hacer negocios con nosotros."],
  ["She runs a business in Glasgow.", "Ela tem uma empresa em Glasgow.", "Tiene un negocio en Glasgow."],
  ["She said it had been an experience to try our soup.", "Ela disse que provar a nossa sopa tinha sido uma experiência.", "Dijo que probar nuestra crema había sido toda una experiencia."],
  ["She has years of experience in gourmet food.", "Ela tem anos de experiência em comida gourmet.", "Tiene años de experiencia en comida gourmet."],
 ],
 trans=[
  ["neg", "The organisers sent much information.", ["The organisers didn't send much information.", "The organisers did not send much information."]],
  ["perg", "The fair gave Basoa Foods useful feedback.", ["Did the fair give Basoa Foods useful feedback?"]],
  ["sujeito", "The shop wants to do business with Basoa Foods.", ["Three shops want to do business with Basoa Foods."], "Three shops"],
  ["corrigir", "Mikel asked for some informations about the stand.", ["Mikel asked for some information about the stand."]],
  ["corrigir", "Tomás gave Mikel an advice about the email.", ["Tomás gave Mikel a piece of advice about the email.", "Tomás gave Mikel some advice about the email."]],
  ["corrigir", "Basoa Foods brought many equipments to Edinburgh.", ["Basoa Foods brought a lot of equipment to Edinburgh."]],
  ["corrigir", "The feedback from the visitors were very positive.", ["The feedback from the visitors was very positive."]],
  ["completar", "(…o estande da Basoa Foods) …the Basoa Foods ___", ["stand"]],
  ["completar", "(…a degustação de queijos) …the cheese ___", ["tasting"]],
  ["completar", "(…os organizadores da feira) …the fair ___", ["organisers"]],
 ],
))

ES = {
 "…a lista de preços da Basoa Foods": "…la lista de precios de Basoa Foods",
 "…a compradora de Edimburgo": "…la compradora de Edimburgo",
 "…o gerente de exportação": "…el director de exportación",
 "…o armazém de Tudela": "…el almacén de Tudela",
 "…a nota fiscal corrigida": "…la factura corregida",
 "…o porto de Santos": "…el puerto de Santos",
 "…o pedido de teste da Sra. Fraser": "…el pedido de prueba de la señora Fraser",
 "…os novos donos da rede": "…los nuevos dueños de la cadena",
 "…a visita à fábrica": "…la visita a la fábrica",
 "…a divisão de exportação": "…la división de exportación",
 "…a sopa de aspargos premium": "…la crema de espárragos prémium",
 "…o mercado gourmet de São Paulo": "…el mercado gourmet de São Paulo",
 "…o estande da Basoa Foods": "…el stand de Basoa Foods",
 "…a degustação de queijos": "…la degustación de quesos",
 "…os organizadores da feira": "…los organizadores de la feria",
}

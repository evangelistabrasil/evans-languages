# Evans Languages — inglês v2 · C1 · Unidade 135 "Leis e direitos" · lições 1341–1345
L = []
HR = '<hr class="gram-sep">'

L.append(dict(
 id=1341, tit="Tenants are entitled to a written contract: formal vocabulary and modal passives", pt="Vocabulário formal de direitos e deveres (be entitled to, be obliged to, comply with, in accordance with, be exempt from, be liable for, prohibit, terminate) e a voz passiva com verbos modais (must be signed, may be required, should not be withheld, can be terminated), sobre contratos de aluguel", es="Vocabulario formal de derechos y deberes (be entitled to, be obliged to, comply with, in accordance with, be exempt from, be liable for, prohibit, terminate) y la voz pasiva con verbos modales (must be signed, may be required, should not be withheld, can be terminated), sobre contratos de alquiler", en="Formal vocabulary of rights and duties (be entitled to, be obliged to, comply with, in accordance with, be exempt from, be liable for, prohibit, terminate) and the passive with modal verbs (must be signed, may be required, should not be withheld, can be terminated), about rental contracts",
 cenas=[dict(pt="O novo apartamento", es="El piso nuevo", en="The new flat"), dict(pt="As letras miúdas", es="La letra pequeña", en="The small print")],
 dlg=[
  ["Tomás", "I'm signing the rental contract for my new flat tomorrow. Could you look at it with me, Amaia?", "Vou assinar o contrato de aluguel do meu novo apartamento amanhã. Você poderia olhar comigo, Amaia?", "Mañana firmo el contrato de alquiler de mi piso nuevo. ¿Me lo miras conmigo, Amaia?"],
  ["Amaia", "Of course. First of all, under Spanish law you're entitled to a written contract, so that's good.", "Claro. Primeiro, pela lei espanhola você tem direito a um contrato por escrito, então isso é bom.", "Claro. Para empezar, según la ley española tienes derecho a un contrato por escrito, así que eso está bien."],
  ["Tomás", "It says: \"A deposit of one month's rent must be paid on signing.\"", "Diz: \"Um depósito de um mês de aluguel deve ser pago na assinatura.\"", "Dice: \"Se deberá abonar una fianza de una mensualidad a la firma.\""],
  ["Amaia", "That's standard. And the deposit should be returned within a month of you leaving, provided the flat is in good condition.", "Isso é padrão. E o depósito deve ser devolvido em até um mês depois que você sair, desde que o apartamento esteja em boas condições.", "Es lo normal. Y la fianza se te debe devolver en el plazo de un mes desde que te vayas, siempre que el piso esté en buen estado."],
  ["Tomás", "What about this clause: \"The tenant is obliged to comply with the rules of the building\"?", "E esta cláusula: \"O inquilino é obrigado a cumprir as regras do prédio\"?", "¿Y esta cláusula: \"El inquilino está obligado a cumplir las normas del edificio\"?"],
  ["Amaia", "Normal too. But look here: \"Pets are prohibited.\" Is that a problem?", "Normal também. Mas olha aqui: \"É proibido ter animais de estimação.\" Isso é um problema?", "También es normal. Pero mira aquí: \"Se prohíben las mascotas.\" ¿Es un problema?"],
  ["Tomás", "No pets, fine. And it says the contract can be terminated by either party with thirty days' notice.", "Sem animais, tudo bem. E diz que o contrato pode ser rescindido por qualquer uma das partes com trinta dias de aviso prévio.", "Sin mascotas, vale. Y dice que cualquiera de las partes puede rescindir el contrato con treinta días de preaviso."],
  ["Amaia", "Actually, by law you may be required to stay at least six months. Let's check that it's in accordance with the current regulations.", "Na verdade, por lei talvez você tenha que ficar pelo menos seis meses. Vamos verificar se está de acordo com as normas atuais.", "En realidad, por ley te pueden exigir quedarte al menos seis meses. Comprobemos que está conforme a la normativa vigente."],
 ],
 cena2=[
  ["Tomás", "And who pays if the boiler breaks down?", "E quem paga se o aquecedor quebrar?", "¿Y quién paga si se estropea la caldera?"],
  ["Amaia", "The landlord is liable for major repairs. Small ones, like a light bulb, are your responsibility.", "O proprietário é responsável pelos reparos grandes. Os pequenos, como uma lâmpada, são responsabilidade sua.", "El casero es responsable de las reparaciones importantes. Las pequeñas, como una bombilla, te tocan a ti."],
  ["Tomás", "Am I exempt from paying the community fees?", "Estou isento de pagar a taxa de condomínio?", "¿Estoy exento de pagar los gastos de comunidad?"],
  ["Amaia", "According to this clause, yes — they're included in the rent. But read the small print carefully before anything is signed.", "Segundo esta cláusula, sim — estão incluídas no aluguel. Mas leia as letras miúdas com cuidado antes de qualquer coisa ser assinada.", "Según esta cláusula, sí: están incluidos en el alquiler. Pero lee la letra pequeña con cuidado antes de firmar nada."],
 ],
 voc=[
  ["rental contract", "contrato de aluguel", "contrato de alquiler", "an agreement to rent a property"],
  ["be entitled to", "ter direito a", "tener derecho a", "have the right to"],
  ["deposit", "depósito, caução", "fianza", "money paid as security"],
  ["on signing", "na assinatura", "a la firma", "at the moment of signing"],
  ["in good condition", "em boas condições", "en buen estado", "not damaged"],
  ["clause", "cláusula", "cláusula", "a section of a legal document"],
  ["tenant", "inquilino", "inquilino", "a person who rents a property"],
  ["be obliged to", "ser obrigado a", "estar obligado a", "have a legal duty to"],
  ["comply with", "cumprir", "cumplir", "obey a rule or law"],
  ["prohibit", "proibir", "prohibir", "officially forbid"],
  ["terminate", "rescindir", "rescindir", "end officially"],
  ["notice", "aviso prévio", "preaviso", "a warning that something will end"],
  ["in accordance with", "de acordo com", "conforme a", "following (a rule)"],
  ["landlord", "proprietário, senhorio", "casero, arrendador", "the owner of a rented property"],
  ["be liable for", "ser responsável por", "ser responsable de", "be legally responsible for"],
  ["be exempt from", "estar isento de", "estar exento de", "not have to do or pay"],
 ],
 gram=dict(
  pt="<b>Passiva com modais</b><br>• modal + <i>be</i> + particípio<br>• <i>A deposit must be paid. · The contract can be terminated. · You may be required to stay. · The deposit should be returned.</i>" + HR +
     "<b>Negativa</b><br>• <i>The deposit should not be withheld. · Pets must not be kept.</i>" + HR +
     "<b>Vocabulário de direitos e deveres</b><br>• <i>be entitled to + substantivo / infinitivo · be obliged to + infinitivo · be liable for · be exempt from</i><br>• <i>comply with · in accordance with · prohibit · terminate</i>" + HR +
     "<b>Registro</b><br>• Informal: <i>You have to pay.</i> → Formal: <i>Payment must be made. / The tenant is obliged to pay.</i>",
  es="<b>Pasiva con modales</b><br>• modal + <i>be</i> + participio<br>• <i>A deposit must be paid. · The contract can be terminated. · You may be required to stay. · The deposit should be returned.</i>" + HR +
     "<b>Negativa</b><br>• <i>The deposit should not be withheld. · Pets must not be kept.</i>" + HR +
     "<b>Vocabulario de derechos y deberes</b><br>• <i>be entitled to + sustantivo / infinitivo · be obliged to + infinitivo · be liable for · be exempt from</i><br>• <i>comply with · in accordance with · prohibit · terminate</i>" + HR +
     "<b>Registro</b><br>• Informal: <i>You have to pay.</i> → Formal: <i>Payment must be made. / The tenant is obliged to pay.</i>",
  en="modal + <i>be</i> + past participle: <i>must be paid · can be terminated · may be required · should be returned</i>" + HR +
     "<i>should not be withheld · must not be kept</i>" + HR +
     "<i>be entitled to · be obliged to · be liable for · be exempt from · comply with · in accordance with</i>" + HR +
     "<i>You have to pay</i> → <i>Payment must be made</i>",
 ),
 leitura=dict(
  tit="Renting in Spain: what tenants should know",
  texto="Renting a flat in a foreign country can be confusing, particularly when contracts are written in formal legal language. In Spain, the relationship between tenants and landlords is governed mainly by the Urban Leases Act, which sets out the rights and obligations of both parties.\nFirst, tenants are entitled to a written contract that clearly states the rent, the duration of the lease and the conditions of the property. A deposit, usually equivalent to one month's rent for a residential property, must be paid when the contract is signed. This deposit is held as security and should be returned when the tenant leaves, provided that no damage has been caused beyond normal wear and tear. Deductions may be made for unpaid bills or repairs, but these must be justified.\nSecond, the law offers tenants a certain degree of stability. In most cases, a tenant may extend the contract annually up to a minimum period set by law, even if the original agreement was for a shorter time. However, tenants may be required to remain in the property for at least six months before they can terminate the contract, and notice must normally be given in advance.\nThird, responsibilities for maintenance are divided. The landlord is generally liable for repairs needed to keep the property in a habitable condition, such as problems with the roof, plumbing or boiler. The tenant, by contrast, is obliged to take care of the property and pay for minor repairs resulting from everyday use.\nRules change from time to time, and some regions have introduced additional measures. Tenants are therefore advised to check that any contract complies with current legislation before it is signed — and never to sign anything they do not fully understand.",
  perguntas=[
   ["What law mainly governs renting in Spain?", "the Urban Leases Act", ["the Urban Leases Act", "the Consumer Code", "the Constitution only"]],
   ["When must the deposit be paid?", "when the contract is signed", ["when the contract is signed", "when the tenant leaves", "every month"]],
   ["When can deductions be made from the deposit?", "for unpaid bills or repairs, if justified", ["for unpaid bills or repairs, if justified", "never", "for normal wear and tear"]],
   ["Who is generally liable for repairs to the roof or boiler?", "the landlord", ["the landlord", "the tenant", "the neighbours"]],
   ["What are tenants advised to do?", "check the contract complies with current law", ["check the contract complies with current law", "never rent in Spain", "sign quickly"]],
  ],
  glossario=[["lease", "contrato de locação", "arrendamiento", "a legal agreement to rent"], ["security", "garantia", "garantía", "something given to protect against loss"], ["wear and tear", "desgaste natural", "desgaste normal", "damage from normal use"], ["habitable", "habitável", "habitable", "suitable to live in"], ["plumbing", "encanamento", "fontanería", "the system of water pipes"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva as regras (cerca de 120 palavras) para um quarto compartilhado ou um apartamento que você aluga, em linguagem formal. Use pelo menos seis passivas com modais e cinco expressões formais de direitos e deveres.",
   es="Escribe las normas (unas 120 palabras) de una habitación compartida o un piso que alquilas, en lenguaje formal. Usa al menos seis pasivas con modales y cinco expresiones formales de derechos y deberes.",
   en="Write the rules (about 120 words) for a shared room or a flat you rent out, in formal language. Use at least six modal passives and five formal expressions of rights and duties."),
  min=110, usar=["must be paid", "should be returned", "can be terminated", "may be required", "are prohibited", "is entitled to", "is obliged to", "comply with", "liable for"],
  modelo="Conditions of rental — Room 2, Calle Mayor 14, Irurtzun\n1. The rent must be paid by bank transfer before the fifth day of each month.\n2. A deposit of one month's rent is required on signing. It should be returned within thirty days of the end of the contract, provided that the room is left in good condition.\n3. The tenant is entitled to use the kitchen, the living room and the garden.\n4. The tenant is obliged to keep shared areas clean and to comply with the rules of the building.\n5. Smoking and pets are prohibited inside the house.\n6. The tenant will be liable for any damage caused by negligence.\n7. The contract can be terminated by either party with one month's notice. In some cases, the tenant may be required to pay an additional month's rent.",
  dicas=dict(pt="Conditions of rental — … · 1. The rent must be paid… · 2. A deposit… is required on signing. It should be returned…, provided that… · 3. The tenant is entitled to… · 4. The tenant is obliged to… and to comply with… · 5. … are prohibited… · 6. The tenant will be liable for… · 7. The contract can be terminated… may be required to…", es="Conditions of rental — … · 1. The rent must be paid… · 2. A deposit… is required on signing. It should be returned…, provided that… · 3. The tenant is entitled to… · 4. The tenant is obliged to… and to comply with… · 5. … are prohibited… · 6. The tenant will be liable for… · 7. The contract can be terminated… may be required to…", en="Conditions of rental — … · 1. The rent must be paid… · 2. A deposit… is required on signing. It should be returned…, provided that… · 3. The tenant is entitled to… · 4. The tenant is obliged to… and to comply with… · 5. … are prohibited… · 6. The tenant will be liable for… · 7. The contract can be terminated… may be required to…"),
 ),
 ex=[
  ["I'm signing the ___ contract tomorrow.", "rental", ["rental", "rent of", "renting of"]],
  ["You're ___ to a written contract.", "entitled", ["entitled", "titled", "intitled"]],
  ["A ___ of one month's rent must be paid on signing.", "deposit", ["deposit", "despot", "deposition"]],
  ["A deposit must ___ paid on signing.", "be", ["be", "been", "being"]],
  ["The deposit should be ___ within a month.", "returned", ["returned", "returning", "return"]],
  ["The ___ is obliged to comply with the rules.", "tenant", ["tenant", "tenet", "talent"]],
  ["…obliged to comply ___ the rules of the building.", "with", ["with", "to", "by"]],
  ["\"Pets are ___.\"", "prohibited", ["prohibited", "prohibiting", "prohibit"]],
  ["The contract can be ___ by either party.", "terminated", ["terminated", "terminal", "terminating"]],
  ["…with thirty days' ___.", "notice", ["notice", "notion", "notes"]],
  ["You may be ___ to stay at least six months.", "required", ["required", "require", "requiring"]],
  ["…in ___ with the current regulations.", "accordance", ["accordance", "according", "accord of"]],
 ],
 ex2=[
  ["The ___ is liable for major repairs.", "landlord", ["landlord", "landlady of", "landmark"]],
  ["The landlord is liable ___ major repairs.", "for", ["for", "of", "to"]],
  ["Am I exempt ___ paying the community fees?", "from", ["from", "of", "to"]],
  ["Amaia told Tomás to read the small ___ of the rental contract.", "print", ["print", "prints of", "point"]],
  ["Smoking must not ___ allowed in the flat.", "be", ["be", "been", "being"]],
  ["Tomás is ___ to give a month's notice.", "obliged", ["obliged", "obligated of", "obligation"]],
  ["Each ___ of the contract was explained.", "clause", ["clause", "cause", "claws"]],
  ["The flat must be left in good ___.", "condition", ["condition", "conditions of", "conduct"]],
 ],
 falar=[
  ["Under Spanish law you're entitled to a written contract.", "Pela lei espanhola você tem direito a um contrato por escrito.", "Según la ley española tienes derecho a un contrato por escrito."],
  ["A deposit of one month's rent must be paid on signing.", "Um depósito de um mês de aluguel deve ser pago na assinatura.", "Se deberá abonar una fianza de una mensualidad a la firma."],
  ["The deposit should be returned within a month.", "O depósito deve ser devolvido em até um mês.", "La fianza se debe devolver en el plazo de un mes."],
  ["The tenant is obliged to comply with the rules of the building.", "O inquilino é obrigado a cumprir as regras do prédio.", "El inquilino está obligado a cumplir las normas del edificio."],
  ["Pets are prohibited.", "É proibido ter animais de estimação.", "Se prohíben las mascotas."],
  ["The contract can be terminated with thirty days' notice.", "O contrato pode ser rescindido com trinta dias de aviso prévio.", "El contrato se puede rescindir con treinta días de preaviso."],
  ["You may be required to stay at least six months.", "Talvez você tenha que ficar pelo menos seis meses.", "Te pueden exigir quedarte al menos seis meses."],
  ["The landlord is liable for major repairs.", "O proprietário é responsável pelos reparos grandes.", "El casero es responsable de las reparaciones importantes."],
  ["Am I exempt from paying the community fees?", "Estou isento de pagar a taxa de condomínio?", "¿Estoy exento de pagar los gastos de comunidad?"],
  ["Read the small print carefully.", "Leia as letras miúdas com cuidado.", "Lee la letra pequeña con cuidado."],
 ],
 trans=[
  ["neg", "Pets are allowed in the flat.", ["Pets aren't allowed in the flat.", "Pets are not allowed in the flat."]],
  ["perg", "The deposit must be paid on signing.", ["Must the deposit be paid on signing?"]],
  ["sujeito", "The tenant is obliged to keep the flat clean.", ["Both tenants are obliged to keep the flat clean."], "Both tenants"],
  ["corrigir", "A deposit must paid on signing.", ["A deposit must be paid on signing."]],
  ["corrigir", "The contract can be terminate by either party.", ["The contract can be terminated by either party."]],
  ["corrigir", "You are entitled of a written contract.", ["You are entitled to a written contract."]],
  ["corrigir", "The tenant must comply the rules.", ["The tenant must comply with the rules."]],
  ["completar", "(…o contrato de aluguel) …the rental ___", ["contract"]],
  ["completar", "(…as letras miúdas do contrato) …the contract's small ___", ["print"]],
  ["completar", "(…a taxa de condomínio) …the community ___", ["fees"]],
 ],
))

L.append(dict(
 id=1342, tit="The company is alleged to have misled customers: impersonal passive reporting structures", pt="Estruturas passivas impessoais para relatar informações sem confirmar: It is alleged / reported / believed that…, The company is said / thought / alleged to + infinitivo (presente, contínuo e perfeito: to be, to be doing, to have done), There is thought to be…, e vocabulário de casos de consumidores e regulação (fine, regulator, misleading advertising, investigation, breach)", es="Estructuras pasivas impersonales para transmitir información sin confirmarla: It is alleged / reported / believed that…, The company is said / thought / alleged to + infinitivo (presente, continuo y perfecto: to be, to be doing, to have done), There is thought to be…, y vocabulario de casos de consumo y regulación (fine, regulator, misleading advertising, investigation, breach)", en="Impersonal passive structures to report information without confirming it: It is alleged / reported / believed that…, The company is said / thought / alleged to + infinitive (simple, continuous and perfect: to be, to be doing, to have done), There is thought to be…, and vocabulary of consumer cases and regulation (fine, regulator, misleading advertising, investigation, breach)",
 cenas=[dict(pt="A notícia", es="La noticia", en="The news story"), dict(pt="O rádio", es="La radio", en="The radio")],
 dlg=[
  ["Leire", "Have you seen this? The energy company I'm with is alleged to have overcharged thousands of customers.", "Você viu isso? A empresa de energia que eu uso é acusada de ter cobrado a mais de milhares de clientes.", "¿Has visto esto? Se acusa a la compañía de energía que tengo de haber cobrado de más a miles de clientes."],
  ["Tomás", "Really? What does the article say exactly?", "Sério? O que o artigo diz exatamente?", "¿En serio? ¿Qué dice exactamente el artículo?"],
  ["Leire", "It is reported that bills included charges for services nobody had asked for.", "Informa-se que as contas incluíam cobranças por serviços que ninguém tinha pedido.", "Se informa de que las facturas incluían cargos por servicios que nadie había pedido."],
  ["Tomás", "And is anyone investigating?", "E alguém está investigando?", "¿Y alguien lo está investigando?"],
  ["Leire", "The consumer regulator is said to be looking into it. The company is thought to face a large fine.", "Diz-se que o órgão regulador de consumo está analisando o caso. Acredita-se que a empresa enfrente uma multa alta.", "Se dice que el organismo regulador de consumo lo está investigando. Se cree que la empresa se enfrenta a una multa elevada."],
  ["Tomás", "How many customers are affected?", "Quantos clientes foram afetados?", "¿Cuántos clientes están afectados?"],
  ["Leire", "There are believed to be over fifty thousand in Navarra alone.", "Acredita-se que sejam mais de cinquenta mil só em Navarra.", "Se cree que hay más de cincuenta mil solo en Navarra."],
  ["Tomás", "Remember, though: these are only allegations. Nothing has been proven yet.", "Mas lembre-se: são só acusações. Nada foi provado ainda.", "Pero recuerda: son solo acusaciones. Todavía no se ha demostrado nada."],
 ],
 cena2=[
  ["Radio", "In other news, a well-known mobile phone brand is reported to have been using misleading advertising about battery life.", "Em outras notícias, uma marca conhecida de celulares teria usado publicidade enganosa sobre a duração da bateria.", "En otras noticias, se informa de que una conocida marca de móviles habría usado publicidad engañosa sobre la duración de la batería."],
  ["Tomás", "My phone! It's supposed to last two days and it barely lasts one.", "O meu celular! Supostamente dura dois dias e mal dura um.", "¡Mi móvil! Se supone que dura dos días y apenas aguanta uno."],
  ["Radio", "The company is understood to be cooperating with the investigation and denies any breach of consumer law.", "Entende-se que a empresa está cooperando com a investigação e nega qualquer violação da lei do consumidor.", "Se entiende que la empresa está colaborando con la investigación y niega haber infringido la ley de consumo."],
  ["Leire", "Typical. They're never \"guilty\" — just \"cooperating\".", "Típico. Eles nunca são \"culpados\" — só \"cooperando\".", "Típico. Nunca son \"culpables\": solo \"colaboran\"."],
 ],
 voc=[
  ["energy company", "empresa de energia", "compañía de energía", "a company that supplies electricity or gas"],
  ["be alleged to", "ser acusado de, supostamente", "presuntamente", "be said (without proof) to"],
  ["overcharge", "cobrar a mais", "cobrar de más", "charge too much"],
  ["charge", "cobrança", "cargo", "an amount of money asked for"],
  ["investigate", "investigar", "investigar", "examine to find the truth"],
  ["regulator", "órgão regulador", "organismo regulador", "an official body that controls an industry"],
  ["look into", "analisar, investigar", "investigar, estudiar", "examine"],
  ["face a fine", "enfrentar uma multa", "enfrentarse a una multa", "probably have to pay a penalty"],
  ["affected", "afetado", "afectado", "influenced or harmed by something"],
  ["allegation", "acusação, alegação", "acusación", "a claim without proof"],
  ["prove", "provar", "demostrar", "show to be true"],
  ["misleading advertising", "publicidade enganosa", "publicidad engañosa", "ads that give a false impression"],
  ["battery life", "duração da bateria", "duración de la batería", "how long a battery lasts"],
  ["cooperate with", "cooperar com", "colaborar con", "work together with"],
  ["breach", "violação", "infracción", "breaking a law or agreement"],
  ["deny", "negar", "negar", "say something is not true"],
 ],
 gram=dict(
  pt="<b>It + passiva + that</b><br>• <i>It is reported / alleged / believed / thought / said that bills included extra charges.</i>" + HR +
     "<b>Sujeito + passiva + infinitivo</b><br>• Presente: <i>The company is thought to face a fine.</i><br>• Contínuo: <i>The regulator is said to be looking into it.</i><br>• Perfeito (passado): <i>The company is alleged to have overcharged customers.</i><br>• Perfeito contínuo: <i>…is reported to have been using misleading ads.</i>" + HR +
     "<b>There + passiva + to be</b><br>• <i>There are believed to be over fifty thousand affected customers.</i>" + HR +
     "<b>Uso</b><br>• Jornalismo e textos formais: distância e cautela — a informação não está confirmada",
  es="<b>It + pasiva + that</b><br>• <i>It is reported / alleged / believed / thought / said that bills included extra charges.</i>" + HR +
     "<b>Sujeto + pasiva + infinitivo</b><br>• Presente: <i>The company is thought to face a fine.</i><br>• Continuo: <i>The regulator is said to be looking into it.</i><br>• Perfecto (pasado): <i>The company is alleged to have overcharged customers.</i><br>• Perfecto continuo: <i>…is reported to have been using misleading ads.</i>" + HR +
     "<b>There + pasiva + to be</b><br>• <i>There are believed to be over fifty thousand affected customers.</i>" + HR +
     "<b>Uso</b><br>• Periodismo y textos formales: distancia y cautela; la información no está confirmada",
  en="<i>It is reported / alleged / believed that…</i>" + HR +
     "<i>is thought to face · is said to be looking into · is alleged to have overcharged · is reported to have been using</i>" + HR +
     "<i>There are believed to be…</i>" + HR +
     "Journalism and formal texts: distance and caution",
 ),
 leitura=dict(
  tit="Regulator investigates phone maker over battery claims",
  texto="Spain's consumer authority has opened an investigation into one of the country's best-selling smartphone brands, which is alleged to have exaggerated the battery life of several of its models in advertising campaigns.\nAccording to a statement released on Monday, the company is believed to have claimed that certain phones could last \"up to two full days\" on a single charge. Independent tests, however, are reported to have found that under normal use most devices lasted considerably less. It is thought that the advertisements may have breached consumer protection rules, which prohibit misleading information about the main characteristics of a product.\nThe investigation was opened following a large number of complaints from customers. There are said to be several thousand formal complaints, many of them submitted through consumer associations. One association is understood to be preparing a collective claim on behalf of affected buyers.\nThe company is reported to be cooperating fully with the authorities. In a brief statement, it denied any intentional wrongdoing, saying that battery performance \"may vary depending on usage, settings and network conditions\" and that this was explained in the small print of its advertisements.\nIf the allegations are proven, the company could face a significant fine and may be required to compensate customers. Legal experts point out, however, that such investigations often take many months to complete.\nThe case is the latest in a series of actions by European regulators against technology companies. Several firms are known to have been fined in recent years for practices such as hiding fees, making it difficult to cancel subscriptions or slowing down older devices without informing users.",
  perguntas=[
   ["What is the phone brand alleged to have done?", "exaggerated the battery life of its phones", ["exaggerated the battery life of its phones", "stolen customer data", "raised prices illegally"]],
   ["What did independent tests reportedly find?", "Most devices lasted considerably less than claimed.", ["Most devices lasted considerably less than claimed.", "The batteries lasted longer than advertised.", "The phones were perfect."]],
   ["Why was the investigation opened?", "following many customer complaints", ["following many customer complaints", "because the company asked for it", "after a fire"]],
   ["How did the company respond?", "It denied intentional wrongdoing.", ["It denied intentional wrongdoing.", "It admitted everything.", "It closed its shops."]],
   ["What could happen if the allegations are proven?", "a significant fine and compensation for customers", ["a significant fine and compensation for customers", "nothing at all", "the company would be closed immediately"]],
  ],
  glossario=[["consumer authority", "autoridade de defesa do consumidor", "autoridad de consumo", "a government body protecting consumers"], ["statement", "comunicado", "comunicado", "an official announcement"], ["collective claim", "ação coletiva", "demanda colectiva", "a legal claim made by a group"], ["on behalf of", "em nome de", "en nombre de", "representing"], ["wrongdoing", "irregularidade", "irregularidad, infracción", "illegal or dishonest behaviour"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva uma notícia curta (cerca de 120 palavras) sobre uma empresa (imaginária) acusada de enganar consumidores. Use pelo menos sete estruturas passivas impessoais diferentes, incluindo infinitivos contínuo e perfeito.",
   es="Escribe una noticia breve (unas 120 palabras) sobre una empresa (imaginaria) acusada de engañar a los consumidores. Usa al menos siete estructuras pasivas impersonales distintas, incluidos infinitivos continuos y perfectos.",
   en="Write a short news story (about 120 words) about an (imaginary) company accused of misleading consumers. Use at least seven different impersonal passive structures, including continuous and perfect infinitives."),
  min=110, usar=["is alleged to have", "It is reported that", "is said to be", "is thought to", "There are believed to be", "is understood to be", "regulator"],
  modelo="A popular online supermarket based in Pamplona is alleged to have charged customers for products that were never delivered.\nIt is reported that the problem began last spring, when the company introduced a new ordering system. The firm is said to be reviewing thousands of orders, and it is thought to have refunded some customers already.\nThere are believed to be more than eight thousand people affected across Navarra and La Rioja. The regional consumer regulator is understood to be examining the case and is expected to publish its findings in March.\nThe company is reported to have blamed a technical error rather than any deliberate attempt to mislead. If the allegations are confirmed, however, it could face a substantial fine and be required to compensate its customers.",
  dicas=dict(pt="A… based in… is alleged to have… · It is reported that… · The firm is said to be…, and it is thought to have… · There are believed to be… · The… regulator is understood to be… and is expected to… · The company is reported to have… · If the allegations are confirmed, …", es="A… based in… is alleged to have… · It is reported that… · The firm is said to be…, and it is thought to have… · There are believed to be… · The… regulator is understood to be… and is expected to… · The company is reported to have… · If the allegations are confirmed, …", en="A… based in… is alleged to have… · It is reported that… · The firm is said to be…, and it is thought to have… · There are believed to be… · The… regulator is understood to be… and is expected to… · The company is reported to have… · If the allegations are confirmed, …"),
 ),
 ex=[
  ["The energy company is alleged to have ___ thousands of customers.", "overcharged", ["overcharged", "overcharge", "overcharging"]],
  ["The company is alleged ___ have overcharged customers.", "to", ["to", "that", "for"]],
  ["It is ___ that bills included extra charges.", "reported", ["reported", "reporting", "report"]],
  ["…charges for services nobody had asked ___.", "for", ["for", "to", "about"]],
  ["The consumer ___ is said to be looking into it.", "regulator", ["regulator", "regulation", "regular"]],
  ["The regulator is said to be ___ into it.", "looking", ["looking", "look", "looked"]],
  ["The company is thought to ___ a large fine.", "face", ["face", "faced", "facing"]],
  ["There are believed to ___ over fifty thousand.", "be", ["be", "being", "been"]],
  ["These are only ___.", "allegations", ["allegations", "alligators", "allocations"]],
  ["Nothing has been ___ yet.", "proven", ["proven", "proved of", "proof"]],
  ["…reported to have been using ___ advertising.", "misleading", ["misleading", "mislead", "misled"]],
  ["The brand is reported to have been ___ misleading ads.", "using", ["using", "use", "used"]],
 ],
 ex2=[
  ["It's supposed to last two days; the battery ___ is terrible.", "life", ["life", "live", "lives"]],
  ["The company is understood to be ___ with the investigation.", "cooperating", ["cooperating", "cooperate", "cooperated"]],
  ["It denies any ___ of consumer law.", "breach", ["breach", "beach", "breath"]],
  ["The CEO is believed ___ resigned last night.", "to have", ["to have", "to has", "having"]],
  ["It is ___ that the firm will appeal.", "thought", ["thought", "thinking", "thinks"]],
  ["The company ___ any intentional wrongdoing.", "denied", ["denied", "declined", "defied"]],
  ["The regulator opened an ___ into the company.", "investigation", ["investigation", "invitation", "investment"]],
  ["The phone maker could ___ fined millions of euros.", "be", ["be", "been", "being"]],
 ],
 falar=[
  ["The company is alleged to have overcharged thousands of customers.", "A empresa é acusada de ter cobrado a mais de milhares de clientes.", "Se acusa a la empresa de haber cobrado de más a miles de clientes."],
  ["It is reported that bills included extra charges.", "Informa-se que as contas incluíam cobranças extras.", "Se informa de que las facturas incluían cargos extra."],
  ["The consumer regulator is said to be looking into it.", "Diz-se que o órgão regulador está analisando o caso.", "Se dice que el organismo regulador lo está investigando."],
  ["The company is thought to face a large fine.", "Acredita-se que a empresa enfrente uma multa alta.", "Se cree que la empresa se enfrenta a una multa elevada."],
  ["There are believed to be over fifty thousand affected customers.", "Acredita-se que haja mais de cinquenta mil clientes afetados.", "Se cree que hay más de cincuenta mil clientes afectados."],
  ["These are only allegations. Nothing has been proven yet.", "São só acusações. Nada foi provado ainda.", "Son solo acusaciones. Todavía no se ha demostrado nada."],
  ["The brand is reported to have been using misleading advertising.", "A marca teria usado publicidade enganosa.", "Se informa de que la marca habría usado publicidad engañosa."],
  ["It's supposed to last two days and it barely lasts one.", "Supostamente dura dois dias e mal dura um.", "Se supone que dura dos días y apenas aguanta uno."],
  ["The company is understood to be cooperating with the investigation.", "Entende-se que a empresa está cooperando com a investigação.", "Se entiende que la empresa está colaborando con la investigación."],
  ["It denies any breach of consumer law.", "Nega qualquer violação da lei do consumidor.", "Niega haber infringido la ley de consumo."],
 ],
 trans=[
  ["neg", "The allegations have been proven.", ["The allegations haven't been proven.", "The allegations have not been proven."]],
  ["perg", "The regulator is looking into the case.", ["Is the regulator looking into the case?"]],
  ["sujeito", "Leire was overcharged.", ["Leire and her neighbours were overcharged."], "Leire and her neighbours"],
  ["corrigir", "The company is alleged to overcharged customers.", ["The company is alleged to have overcharged customers."]],
  ["corrigir", "It is reported what bills were wrong.", ["It is reported that bills were wrong."]],
  ["corrigir", "The regulator is said to looking into it.", ["The regulator is said to be looking into it."]],
  ["corrigir", "There is believed to be fifty thousand victims.", ["There are believed to be fifty thousand victims."]],
  ["completar", "(…a publicidade enganosa) …misleading ___", ["advertising"]],
  ["completar", "(…a duração da bateria) …battery ___", ["life"]],
  ["completar", "(…a empresa de energia) …the energy ___", ["company"]],
 ],
))

L.append(dict(
 id=1343, tit="I had the lock changed and got the landlord to pay: causative have and get", pt="Causativos avançados: have / get something done (I had the lock changed), have someone do something (I had the plumber check it), get someone to do something (I got the landlord to pay), passiva com get (got fined, got hacked, got overcharged) e causativos negativos (had my wallet stolen), sobre problemas domésticos e direitos do inquilino", es="Causativos avanzados: have / get something done (I had the lock changed), have someone do something (I had the plumber check it), get someone to do something (I got the landlord to pay), pasiva con get (got fined, got hacked, got overcharged) y causativos negativos (had my wallet stolen), sobre problemas domésticos y derechos del inquilino", en="Advanced causatives: have / get something done (I had the lock changed), have someone do something (I had the plumber check it), get someone to do something (I got the landlord to pay), the get-passive (got fined, got hacked, got overcharged) and negative causatives (had my wallet stolen), about household problems and tenants' rights",
 cenas=[dict(pt="A fechadura e a carteira", es="La cerradura y la cartera", en="The lock and the wallet"), dict(pt="A multa de estacionamento", es="La multa de aparcamiento", en="The parking fine")],
 dlg=[
  ["Iker", "You look stressed, Tomás. What happened?", "Você parece estressado, Tomás. O que aconteceu?", "Te veo estresado, Tomás. ¿Qué ha pasado?"],
  ["Tomás", "I had my wallet stolen on the bus last week — with my house keys inside.", "Roubaram a minha carteira no ônibus semana passada — com as chaves de casa dentro.", "Me robaron la cartera en el autobús la semana pasada, con las llaves de casa dentro."],
  ["Iker", "Oh no! Did you get the locks changed?", "Ah, não! Você trocou as fechaduras?", "¡Vaya! ¿Cambiaste las cerraduras?"],
  ["Tomás", "Yes, I had a locksmith change them the same evening. It cost two hundred euros.", "Sim, chamei um chaveiro para trocá-las na mesma noite. Custou duzentos euros.", "Sí, hice que un cerrajero las cambiara esa misma tarde. Me costó doscientos euros."],
  ["Iker", "Who's paying for that, you or the landlord?", "Quem vai pagar isso, você ou o proprietário?", "¿Quién paga eso, tú o el casero?"],
  ["Tomás", "I managed to get the landlord to pay half, since the old locks were faulty anyway.", "Consegui fazer o proprietário pagar metade, já que as fechaduras antigas estavam com defeito mesmo.", "Conseguí que el casero pagara la mitad, ya que las cerraduras viejas estaban defectuosas de todos modos."],
  ["Iker", "Smart. And your cards?", "Esperto. E os seus cartões?", "Bien hecho. ¿Y tus tarjetas?"],
  ["Tomás", "I got them blocked immediately, and I'm having new ones sent to my address.", "Bloqueei na hora, e vão mandar novos para o meu endereço.", "Las bloqueé enseguida y me están enviando unas nuevas a casa."],
 ],
 cena2=[
  ["Iker", "Bad week. I got fined for parking in a loading zone in the old quarter.", "Semana ruim. Fui multado por estacionar numa área de carga e descarga no centro histórico.", "Mala semana. Me multaron por aparcar en una zona de carga y descarga del casco viejo."],
  ["Tomás", "Can you appeal?", "Você pode recorrer?", "¿Puedes recurrir?"],
  ["Iker", "Maybe. The sign was hidden behind a tree. I'm going to have a lawyer friend look at it.", "Talvez. A placa estava escondida atrás de uma árvore. Vou pedir para um amigo advogado dar uma olhada.", "Puede. La señal estaba tapada por un árbol. Le voy a pedir a un amigo abogado que le eche un vistazo."],
  ["Tomás", "Good idea. Take photos of the sign and get them dated as evidence.", "Boa ideia. Tire fotos da placa e registre a data como prova.", "Buena idea. Haz fotos de la señal y que tengan fecha, como prueba."],
 ],
 voc=[
  ["have something stolen", "ter algo roubado", "robarle algo a alguien", "be the victim of theft"],
  ["wallet", "carteira", "cartera", "a small case for money and cards"],
  ["lock", "fechadura", "cerradura", "a device that keeps a door closed"],
  ["locksmith", "chaveiro", "cerrajero", "a person who makes and repairs locks"],
  ["have something done", "mandar fazer algo", "hacer que se haga algo", "arrange for someone to do something for you"],
  ["get someone to do", "fazer alguém fazer", "conseguir que alguien haga", "persuade someone to do"],
  ["faulty", "com defeito", "defectuoso", "not working properly"],
  ["block a card", "bloquear um cartão", "bloquear una tarjeta", "stop a card from being used"],
  ["get fined", "ser multado", "ser multado", "receive a penalty to pay"],
  ["loading zone", "área de carga e descarga", "zona de carga y descarga", "a place for delivery vehicles"],
  ["appeal", "recorrer", "recurrir", "ask for a decision to be changed"],
  ["sign", "placa, sinal", "señal", "a board with information"],
  ["lawyer", "advogado", "abogado", "a person who gives legal advice"],
  ["evidence", "prova", "prueba", "information that shows something is true"],
  ["dated", "datado", "con fecha", "with the date recorded"],
  ["get hacked", "ser hackeado", "ser hackeado", "have an account accessed illegally"],
 ],
 gram=dict(
  pt="<b>have / get + objeto + particípio</b><br>• Serviço: <i>I had the locks changed. · I'm having new cards sent.</i><br>• Experiência negativa: <i>I had my wallet stolen.</i> (✘ <i>I was stolen my wallet</i>)" + HR +
     "<b>have + pessoa + infinitivo sem to</b><br>• <i>I had a locksmith change them. · I'll have a lawyer look at it.</i>" + HR +
     "<b>get + pessoa + to + infinitivo</b> (persuadir)<br>• <i>I got the landlord to pay half.</i>" + HR +
     "<b>Passiva com get</b> (informal, muitas vezes negativa ou inesperada)<br>• <i>I got fined. · My account got hacked. · We got overcharged.</i>",
  es="<b>have / get + objeto + participio</b><br>• Servicio: <i>I had the locks changed. · I'm having new cards sent.</i><br>• Experiencia negativa: <i>I had my wallet stolen.</i> (✘ <i>I was stolen my wallet</i>)" + HR +
     "<b>have + persona + infinitivo sin to</b><br>• <i>I had a locksmith change them. · I'll have a lawyer look at it.</i>" + HR +
     "<b>get + persona + to + infinitivo</b> (convencer)<br>• <i>I got the landlord to pay half.</i>" + HR +
     "<b>Pasiva con get</b> (informal, a menudo negativa o inesperada)<br>• <i>I got fined. · My account got hacked. · We got overcharged.</i>",
  en="<i>I had the locks changed · I'm having new cards sent · I had my wallet stolen</i>" + HR +
     "<i>I had a locksmith change them</i> (have + person + bare infinitive)" + HR +
     "<i>I got the landlord to pay</i> (get + person + to-infinitive)" + HR +
     "<i>got fined · got hacked · got overcharged</i>",
 ),
 leitura=dict(
  tit="What to do if you lose your wallet abroad",
  texto="Few things are as stressful as having your wallet stolen in a foreign country. Yet acting quickly and calmly can limit the damage considerably. Consumer organisations recommend the following steps.\nFirst, get your bank cards blocked immediately. Most banks have a 24-hour helpline, and many allow you to freeze a card directly from their mobile app. Under European rules, once you have reported a card as lost or stolen, you are generally not liable for payments made with it afterwards, provided that you have not acted with gross negligence.\nSecond, report the theft to the police. In Spain, this can often be done online and confirmed later at a police station. A police report is usually required if you want to claim on your insurance or have new identity documents issued. If your passport was in the wallet, contact your consulate as soon as possible; they can arrange for emergency travel documents to be issued.\nThird, think about your home. If your keys and any document showing your address were taken, it may be wise to have the locks changed. Tenants should inform their landlord: depending on the circumstances and the contract, it may be possible to get the landlord to share the cost, particularly if the existing locks were old or faulty.\nFinally, watch out for fraud. Criminals sometimes use stolen personal details to open accounts or make purchases. Check your bank statements carefully over the following weeks, and consider having your credit file monitored.\nPrevention is, of course, better than cure. Carry only the cards you need, keep a separate copy of important documents and never keep your PIN in the same place as your cards.",
  perguntas=[
   ["What should you do first if your wallet is stolen?", "get your cards blocked", ["get your cards blocked", "buy a new wallet", "change your phone"]],
   ["When are you generally not liable for payments with a stolen card?", "after reporting it, unless grossly negligent", ["after reporting it, unless grossly negligent", "never", "only if you have insurance"]],
   ["Why is a police report useful?", "for insurance claims and new documents", ["for insurance claims and new documents", "to get a discount", "to change your address"]],
   ["When might the landlord share the cost of new locks?", "if the existing locks were old or faulty", ["if the existing locks were old or faulty", "always", "never"]],
   ["What advice is given to prevent problems?", "carry only the cards you need and keep copies of documents", ["carry only the cards you need and keep copies of documents", "keep your PIN with your cards", "carry all your cards"]],
  ],
  glossario=[["helpline", "central de atendimento", "línea de atención", "a phone service for help"], ["freeze", "congelar, bloquear", "congelar, bloquear", "stop temporarily"], ["gross negligence", "negligência grave", "negligencia grave", "extreme carelessness"], ["consulate", "consulado", "consulado", "an office representing a foreign country"], ["credit file", "histórico de crédito", "historial crediticio", "a record of a person's borrowing"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva uma mensagem (cerca de 120 palavras) contando a um amigo uma semana de problemas práticos (algo roubado, consertos, uma multa…). Use pelo menos sete causativos diferentes: have/get something done, have someone do, get someone to do e passiva com get.",
   es="Escribe un mensaje (unas 120 palabras) contándole a un amigo una semana de problemas prácticos (un robo, reparaciones, una multa…). Usa al menos siete causativos distintos: have/get something done, have someone do, get someone to do y pasiva con get.",
   en="Write a message (about 120 words) telling a friend about a week of practical problems (a theft, repairs, a fine…). Use at least seven different causatives: have/get something done, have someone do, get someone to do and the get-passive."),
  min=110, usar=["had my", "stolen", "got the locks changed", "had a locksmith", "got the landlord to", "got fined", "having", "sent"],
  modelo="Hi Leire,\nWhat a week! On Monday I had my bike stolen outside the library, together with the bag that had my keys in it. That evening I got the locks changed, which was expensive. Luckily, I had a locksmith come at eight o'clock, so I could sleep at home.\nAfter a long phone call, I got the landlord to pay for half of it, because the old lock didn't work properly.\nThen, on Wednesday, I got fined for leaving my car in a loading zone for ten minutes!\nAt least the bank was efficient: I'm having a new card sent to my address, and they had my old one cancelled within minutes.\nNext week can only be better!\nTomás",
  dicas=dict(pt="Hi…, What a week! On… I had my… stolen… · That evening I got the locks changed… · Luckily, I had a locksmith… · …I got the landlord to… · Then, on…, I got fined for… · At least…: I'm having a new… sent… and they had my old one cancelled… · Next week can only be better!", es="Hi…, What a week! On… I had my… stolen… · That evening I got the locks changed… · Luckily, I had a locksmith… · …I got the landlord to… · Then, on…, I got fined for… · At least…: I'm having a new… sent… and they had my old one cancelled… · Next week can only be better!", en="Hi…, What a week! On… I had my… stolen… · That evening I got the locks changed… · Luckily, I had a locksmith… · …I got the landlord to… · Then, on…, I got fined for… · At least…: I'm having a new… sent… and they had my old one cancelled… · Next week can only be better!"),
 ),
 ex=[
  ["I had my wallet ___ on the bus.", "stolen", ["stolen", "stole", "steal"]],
  ["Did you get the locks ___?", "changed", ["changed", "change", "changing"]],
  ["I had a ___ change them the same evening.", "locksmith", ["locksmith", "blacksmith", "lockout"]],
  ["I had a locksmith ___ them.", "change", ["change", "to change", "changed"]],
  ["I managed to get the landlord ___ pay half.", "to", ["to", "for", "that"]],
  ["…since the old locks were ___ anyway.", "faulty", ["faulty", "faultless", "false"]],
  ["I got my cards ___ immediately.", "blocked", ["blocked", "block", "blocking"]],
  ["I'm having new ones ___ to my address.", "sent", ["sent", "send", "sending"]],
  ["I got ___ for parking in a loading zone.", "fined", ["fined", "fine", "finding"]],
  ["Can you ___?", "appeal", ["appeal", "apply of", "appal"]],
  ["I'm going to have a lawyer friend ___ at it.", "look", ["look", "to look", "looked"]],
  ["Take photos as ___.", "evidence", ["evidence", "evident", "evidences"]],
 ],
 ex2=[
  ["My email account got ___ last night.", "hacked", ["hacked", "hack", "hacking"]],
  ["We got ___ at that restaurant — they added two extra drinks.", "overcharged", ["overcharged", "overcharge", "overcharging"]],
  ["Iratxe had her car ___ at the garage in Lekunberri.", "repaired", ["repaired", "repair", "to repair"]],
  ["I'll get my brother ___ me move the furniture.", "to help", ["to help", "help", "helped"]],
  ["Patxi had the plumber ___ the boiler.", "check", ["check", "to check", "checked"]],
  ["Leire is having her kitchen ___ next month.", "painted", ["painted", "paint", "painting"]],
  ["The parking ___ was hidden behind a tree.", "sign", ["sign", "sing", "signal of"]],
  ["You should get the photos ___ as evidence.", "dated", ["dated", "date", "dating"]],
 ],
 falar=[
  ["I had my wallet stolen on the bus.", "Roubaram a minha carteira no ônibus.", "Me robaron la cartera en el autobús."],
  ["Did you get the locks changed?", "Você trocou as fechaduras?", "¿Cambiaste las cerraduras?"],
  ["I had a locksmith change them the same evening.", "Chamei um chaveiro para trocá-las na mesma noite.", "Hice que un cerrajero las cambiara esa misma tarde."],
  ["I managed to get the landlord to pay half.", "Consegui fazer o proprietário pagar metade.", "Conseguí que el casero pagara la mitad."],
  ["The old locks were faulty anyway.", "As fechaduras antigas estavam com defeito mesmo.", "Las cerraduras viejas estaban defectuosas de todos modos."],
  ["I got my cards blocked immediately.", "Bloqueei os meus cartões na hora.", "Bloqueé las tarjetas enseguida."],
  ["I'm having new ones sent to my address.", "Vão mandar novos para o meu endereço.", "Me están enviando unas nuevas a casa."],
  ["I got fined for parking in a loading zone.", "Fui multado por estacionar numa área de carga e descarga.", "Me multaron por aparcar en una zona de carga y descarga."],
  ["I'm going to have a lawyer friend look at it.", "Vou pedir para um amigo advogado dar uma olhada.", "Le voy a pedir a un amigo abogado que le eche un vistazo."],
  ["Take photos of the sign as evidence.", "Tire fotos da placa como prova.", "Haz fotos de la señal como prueba."],
 ],
 trans=[
  ["neg", "Tomás had the locks changed.", ["Tomás didn't have the locks changed.", "Tomás did not have the locks changed."]],
  ["perg", "Tomás got the landlord to pay half.", ["Did Tomás get the landlord to pay half?"]],
  ["sujeito", "Iker got fined.", ["Iker and his brother got fined."], "Iker and his brother"],
  ["corrigir", "I was stolen my wallet.", ["I had my wallet stolen.", "My wallet was stolen."]],
  ["corrigir", "I had a locksmith to change the locks.", ["I had a locksmith change the locks."]],
  ["corrigir", "I got the landlord pay half.", ["I got the landlord to pay half."]],
  ["corrigir", "I'm having sent new cards to my address.", ["I'm having new cards sent to my address."]],
  ["completar", "(…a área de carga e descarga) …a loading ___", ["zone"]],
  ["completar", "(…as fechaduras antigas) …the old ___", ["locks"]],
  ["completar", "(…um amigo advogado) …a lawyer ___", ["friend"]],
 ],
))

L.append(dict(
 id=1344, tit="My complaint is being dealt with: passives of phrasal and prepositional verbs and two-object verbs", pt="Voz passiva avançada: verbos com dois objetos (I was given a refund / A refund was given to me), verbos preposicionais e phrasal verbs na passiva (The complaint is being dealt with, The case was looked into, I was referred to the manager, The meeting was put off), passiva com verbos de percepção (was seen to, was heard to), sobre reclamações de consumidores e devoluções", es="Voz pasiva avanzada: verbos con dos objetos (I was given a refund / A refund was given to me), verbos preposicionales y phrasal verbs en pasiva (The complaint is being dealt with, The case was looked into, I was referred to the manager, The meeting was put off), pasiva con verbos de percepción (was seen to, was heard to), sobre reclamaciones de consumo y devoluciones", en="Advanced passive: two-object verbs (I was given a refund / A refund was given to me), prepositional and phrasal verbs in the passive (The complaint is being dealt with, The case was looked into, I was referred to the manager, The meeting was put off), passive with perception verbs (was seen to, was heard to), about consumer complaints and refunds",
 cenas=[dict(pt="O laptop com defeito", es="El portátil defectuoso", en="The faulty laptop"), dict(pt="O livro de reclamações", es="Las hojas de reclamación", en="The complaints form")],
 dlg=[
  ["Tomás", "I bought a laptop online three weeks ago, and the screen stopped working after five days.", "Comprei um laptop pela internet há três semanas, e a tela parou de funcionar depois de cinco dias.", "Compré un portátil por internet hace tres semanas y la pantalla dejó de funcionar a los cinco días."],
  ["Amaia", "Have you contacted the shop?", "Você entrou em contato com a loja?", "¿Has contactado con la tienda?"],
  ["Tomás", "Yes. First I was told to restart it, then I was sent a link to a video tutorial.", "Sim. Primeiro me disseram para reiniciar, depois me mandaram um link de um tutorial em vídeo.", "Sí. Primero me dijeron que lo reiniciara, luego me enviaron un enlace a un videotutorial."],
  ["Amaia", "Typical. And after that?", "Típico. E depois disso?", "Típico. ¿Y después?"],
  ["Tomás", "I was referred to the technical department, and I've been promised a reply within forty-eight hours.", "Fui encaminhado ao departamento técnico, e me prometeram uma resposta em quarenta e oito horas.", "Me derivaron al departamento técnico y me han prometido una respuesta en cuarenta y ocho horas."],
  ["Amaia", "Under EU law, a product that fails within the first weeks must be repaired or replaced free of charge.", "Pela lei da UE, um produto que falha nas primeiras semanas deve ser consertado ou trocado gratuitamente.", "Según la ley europea, un producto que falla en las primeras semanas se debe reparar o sustituir gratis."],
  ["Tomás", "I know. They say my complaint is being dealt with, but I've already been put off twice.", "Eu sei. Dizem que a minha reclamação está sendo tratada, mas já me enrolaram duas vezes.", "Lo sé. Dicen que están tramitando mi reclamación, pero ya me han dado largas dos veces."],
  ["Amaia", "Then put it in writing. A written complaint has to be taken seriously.", "Então coloque por escrito. Uma reclamação por escrito tem que ser levada a sério.", "Pues ponlo por escrito. Una reclamación por escrito se tiene que tomar en serio."],
 ],
 cena2=[
  ["Tomás", "Good news! The case was looked into by a manager, and I was offered a full refund.", "Boas notícias! O caso foi analisado por um gerente, e me ofereceram reembolso total.", "¡Buenas noticias! Un responsable revisó el caso y me ofrecieron el reembolso completo."],
  ["Amaia", "Excellent! Were you given an apology too?", "Ótimo! Pediram desculpas também?", "¡Genial! ¿Te pidieron disculpas también?"],
  ["Tomás", "Sort of. The manager was heard to say \"these things happen\".", "Mais ou menos. Ouviram o gerente dizer \"essas coisas acontecem\".", "Más o menos. Se oyó al responsable decir \"son cosas que pasan\"."],
  ["Amaia", "Well, at least the problem has been sorted out. That's what matters.", "Bom, pelo menos o problema foi resolvido. É o que importa.", "Bueno, al menos se ha solucionado el problema. Es lo que importa."],
 ],
 voc=[
  ["screen", "tela", "pantalla", "the part of a device that shows images"],
  ["restart", "reiniciar", "reiniciar", "turn off and on again"],
  ["video tutorial", "tutorial em vídeo", "videotutorial", "a video explaining how to do something"],
  ["refer to", "encaminhar a", "derivar a, remitir a", "send to another person or department"],
  ["technical department", "departamento técnico", "departamento técnico", "the section dealing with technical problems"],
  ["repair", "consertar", "reparar", "fix"],
  ["replace", "trocar, substituir", "sustituir", "give a new one instead"],
  ["free of charge", "gratuitamente", "gratis, sin coste", "without payment"],
  ["deal with", "tratar de, lidar com", "tramitar, ocuparse de", "take action to solve"],
  ["put off", "enrolar, adiar", "dar largas, aplazar", "delay or discourage"],
  ["take seriously", "levar a sério", "tomar en serio", "treat as important"],
  ["look into", "analisar", "estudiar, investigar", "investigate"],
  ["refund", "reembolso", "reembolso", "money returned to a customer"],
  ["apology", "pedido de desculpas", "disculpa", "words saying you are sorry"],
  ["be heard to", "ser ouvido (dizendo)", "oírsele decir", "be heard saying"],
  ["sort out", "resolver", "solucionar, arreglar", "solve"],
 ],
 gram=dict(
  pt="<b>Verbos com dois objetos</b><br>• Ativa: <i>They gave me a refund.</i><br>• Passiva (mais comum: pessoa como sujeito): <i>I was given a refund. · I was offered a full refund. · I've been promised a reply.</i><br>• Alternativa: <i>A refund was given to me.</i>" + HR +
     "<b>Verbos preposicionais e phrasal verbs</b><br>• A preposição/partícula fica junto do verbo: <i>My complaint is being dealt with. · The case was looked into. · I was referred to the technical department. · I've been put off twice.</i>" + HR +
     "<b>Verbos de percepção na passiva</b><br>• Ativa: <i>We heard him say…</i> (sem to)<br>• Passiva: <i>He was heard to say…</i> (com to!) · <i>She was seen to leave.</i>" + HR +
     "<b>Modal + passiva</b><br>• <i>must be repaired or replaced · has to be taken seriously</i>",
  es="<b>Verbos con dos objetos</b><br>• Activa: <i>They gave me a refund.</i><br>• Pasiva (lo más común: persona como sujeto): <i>I was given a refund. · I was offered a full refund. · I've been promised a reply.</i><br>• Alternativa: <i>A refund was given to me.</i>" + HR +
     "<b>Verbos preposicionales y phrasal verbs</b><br>• La preposición/partícula se queda con el verbo: <i>My complaint is being dealt with. · The case was looked into. · I was referred to the technical department. · I've been put off twice.</i>" + HR +
     "<b>Verbos de percepción en pasiva</b><br>• Activa: <i>We heard him say…</i> (sin to)<br>• Pasiva: <i>He was heard to say…</i> (¡con to!) · <i>She was seen to leave.</i>" + HR +
     "<b>Modal + pasiva</b><br>• <i>must be repaired or replaced · has to be taken seriously</i>",
  en="<i>I was given a refund · I was offered · I've been promised a reply</i>" + HR +
     "<i>is being dealt with · was looked into · was referred to · have been put off</i>" + HR +
     "<i>We heard him say</i> → <i>He was heard to say</i>" + HR +
     "<i>must be repaired or replaced · has to be taken seriously</i>",
 ),
 leitura=dict(
  tit="Know your rights: faulty goods in the EU",
  texto="Buying a product that turns out to be faulty is frustrating, but consumers in the European Union are protected by some of the strongest consumer laws in the world. Knowing these rights can make the difference between being put off by a shop and getting a problem sorted out quickly.\nUnder EU rules, sellers are responsible for any defect that appears within a legal guarantee period of at least two years from delivery. During this period, consumers are entitled to have faulty goods repaired or replaced free of charge. If neither option is possible, or if it cannot be done within a reasonable time, the consumer may be offered a price reduction or a full refund. Importantly, if a fault appears within the first year, it is generally assumed to have existed at the time of delivery, so the consumer does not have to prove it.\nFor online purchases, there is an additional right: in most cases, consumers can cancel the contract within fourteen days without giving any reason. The cost of returning the goods may, however, have to be paid by the buyer if this was clearly stated before the purchase.\nWhen a complaint is made, it should be dealt with promptly. Experts recommend that customers always put their complaints in writing and keep copies of receipts, emails and photographs. If the problem is not resolved, it can be referred to a consumer organisation or an alternative dispute resolution body, which can often settle disagreements without the need for court action. In Spain, customers can also ask for an official complaints form, which businesses are obliged to provide.\nIn short, consumers who are told that \"nothing can be done\" should not accept that answer too easily.",
  perguntas=[
   ["How long is the minimum legal guarantee in the EU?", "at least two years", ["at least two years", "six months", "fourteen days"]],
   ["What can consumers ask for first if goods are faulty?", "repair or replacement free of charge", ["repair or replacement free of charge", "a new shop", "a bigger product"]],
   ["What happens if a fault appears within the first year?", "It is assumed to have existed at delivery.", ["It is assumed to have existed at delivery.", "The consumer must prove it.", "The guarantee ends."]],
   ["What additional right exists for online purchases?", "cancelling within fourteen days without a reason", ["cancelling within fourteen days without a reason", "free delivery forever", "a free gift"]],
   ["What do experts recommend when complaining?", "put complaints in writing and keep evidence", ["put complaints in writing and keep evidence", "shout at the staff", "accept the first answer"]],
  ],
  glossario=[["guarantee", "garantia", "garantía", "a promise that a product will work"], ["assume", "presumir", "presumir, suponer", "accept as true without proof"], ["promptly", "prontamente", "con prontitud", "quickly"], ["receipt", "recibo, nota fiscal", "tique, recibo", "a paper proving payment"], ["dispute resolution", "resolução de conflitos", "resolución de conflictos", "settling disagreements"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um relato (cerca de 120 palavras) para um fórum de consumidores sobre uma reclamação que você fez (real ou imaginada). Use pelo menos sete passivas avançadas: verbos com dois objetos, phrasal verbs e verbos preposicionais na passiva.",
   es="Escribe un relato (unas 120 palabras) para un foro de consumidores sobre una reclamación que hiciste (real o imaginada). Usa al menos siete pasivas avanzadas: verbos con dos objetos, phrasal verbs y verbos preposicionales en pasiva.",
   en="Write an account (about 120 words) for a consumer forum about a complaint you made (real or imagined). Use at least seven advanced passives: two-object verbs, phrasal verbs and prepositional verbs in the passive."),
  min=110, usar=["I was told", "I was sent", "I was referred to", "was being dealt with", "was looked into", "I was offered", "was put off"],
  modelo="Last month I ordered a pair of hiking boots online, but when they arrived, one of the soles was already coming off.\nWhen I called customer service, I was told to send photos by email. A week later, I was sent an automatic reply saying that my case was being dealt with.\nAfter several more calls, I was referred to the returns department, where I was put off again with the same excuse.\nIn the end, I wrote a formal complaint and mentioned EU consumer law. Within two days, my case was looked into by a manager, and I was offered a full refund or a new pair.\nMy advice: be polite, keep records, and if you are ignored, put everything in writing.",
  dicas=dict(pt="Last month I ordered…, but when they arrived, … · When I called customer service, I was told to… · A week later, I was sent… saying that my case was being dealt with · After several more calls, I was referred to…, where I was put off again… · In the end, I wrote… Within two days, my case was looked into… and I was offered… · My advice: …", es="Last month I ordered…, but when they arrived, … · When I called customer service, I was told to… · A week later, I was sent… saying that my case was being dealt with · After several more calls, I was referred to…, where I was put off again… · In the end, I wrote… Within two days, my case was looked into… and I was offered… · My advice: …", en="Last month I ordered…, but when they arrived, … · When I called customer service, I was told to… · A week later, I was sent… saying that my case was being dealt with · After several more calls, I was referred to…, where I was put off again… · In the end, I wrote… Within two days, my case was looked into… and I was offered… · My advice: …"),
 ),
 ex=[
  ["The ___ stopped working after five days.", "screen", ["screen", "scream", "scene"]],
  ["First I was ___ to restart it.", "told", ["told", "said", "telling"]],
  ["Then I was ___ a link to a video tutorial.", "sent", ["sent", "send", "sending"]],
  ["I was ___ to the technical department.", "referred", ["referred", "refered of", "reffered"]],
  ["I've been ___ a reply within forty-eight hours.", "promised", ["promised", "promise", "promising"]],
  ["It must be repaired or ___ free of charge.", "replaced", ["replaced", "replace", "replacing"]],
  ["…free of ___.", "charge", ["charge", "change", "charges of"]],
  ["My complaint is being dealt ___.", "with", ["with", "by", "for"]],
  ["I've already been put ___ twice.", "off", ["off", "out", "away"]],
  ["A written complaint has to be ___ seriously.", "taken", ["taken", "took", "taking"]],
  ["The case was looked ___ by a manager.", "into", ["into", "in", "at"]],
  ["I was ___ a full refund.", "offered", ["offered", "offer", "offering"]],
 ],
 ex2=[
  ["Were you ___ an apology too?", "given", ["given", "gave", "give"]],
  ["The manager was heard ___ say \"these things happen\".", "to", ["to", "of", "for"]],
  ["The problem has been ___ out.", "sorted", ["sorted", "sort", "sorting"]],
  ["The meeting with the shop manager was ___ off until Friday.", "put", ["put", "putted", "puts"]],
  ["Leire's complaint was ___ about by the whole office.", "talked", ["talked", "talk", "talking"]],
  ["The boiler problem should be ___ after by the landlord.", "looked", ["looked", "look", "looking"]],
  ["Patxi was seen ___ the shop with two boxes.", "to leave", ["to leave", "leave", "leaving of"]],
  ["Tomás was ___ a discount for the delay.", "offered", ["offered", "offering", "offer"]],
 ],
 falar=[
  ["The screen stopped working after five days.", "A tela parou de funcionar depois de cinco dias.", "La pantalla dejó de funcionar a los cinco días."],
  ["First I was told to restart it.", "Primeiro me disseram para reiniciar.", "Primero me dijeron que lo reiniciara."],
  ["I was referred to the technical department.", "Fui encaminhado ao departamento técnico.", "Me derivaron al departamento técnico."],
  ["I've been promised a reply within forty-eight hours.", "Me prometeram uma resposta em quarenta e oito horas.", "Me han prometido una respuesta en cuarenta y ocho horas."],
  ["It must be repaired or replaced free of charge.", "Deve ser consertado ou trocado gratuitamente.", "Se debe reparar o sustituir gratis."],
  ["My complaint is being dealt with.", "A minha reclamação está sendo tratada.", "Están tramitando mi reclamación."],
  ["I've already been put off twice.", "Já me enrolaram duas vezes.", "Ya me han dado largas dos veces."],
  ["A written complaint has to be taken seriously.", "Uma reclamação por escrito tem que ser levada a sério.", "Una reclamación por escrito se tiene que tomar en serio."],
  ["The case was looked into, and I was offered a full refund.", "O caso foi analisado, e me ofereceram reembolso total.", "Revisaron el caso y me ofrecieron el reembolso completo."],
  ["At least the problem has been sorted out.", "Pelo menos o problema foi resolvido.", "Al menos se ha solucionado el problema."],
 ],
 trans=[
  ["neg", "Tomás was given an apology.", ["Tomás wasn't given an apology.", "Tomás was not given an apology."]],
  ["perg", "The complaint is being dealt with.", ["Is the complaint being dealt with?"]],
  ["sujeito", "Tomás was offered a refund.", ["Tomás and two other customers were offered a refund."], "Tomás and two other customers"],
  ["corrigir", "My complaint is being dealt.", ["My complaint is being dealt with."]],
  ["corrigir", "The manager was heard say \"these things happen\".", ["The manager was heard to say \"these things happen\"."]],
  ["corrigir", "It was given to me a refund.", ["I was given a refund.", "A refund was given to me."]],
  ["corrigir", "The case was looked by a manager.", ["The case was looked into by a manager."]],
  ["completar", "(…o departamento técnico) …the technical ___", ["department"]],
  ["completar", "(…um reembolso total) …a full ___", ["refund"]],
  ["completar", "(…o tutorial em vídeo) …a video ___", ["tutorial"]],
 ],
))

L.append(dict(
 id=1345, tit="Taking legal action: collocations of law and civil disputes", pt="Collocations jurídicas de disputas civis: take legal action, file a claim, bring a case, settle out of court, reach a settlement, seek compensation, sue for damages, win / lose a case, rule in favour of, appeal against a decision, the burden of proof, legal advice, small claims, e a diferença entre lawyer, solicitor, barrister e judge", es="Colocaciones jurídicas de conflictos civiles: take legal action, file a claim, bring a case, settle out of court, reach a settlement, seek compensation, sue for damages, win / lose a case, rule in favour of, appeal against a decision, the burden of proof, legal advice, small claims, y la diferencia entre lawyer, solicitor, barrister y judge", en="Legal collocations for civil disputes: take legal action, file a claim, bring a case, settle out of court, reach a settlement, seek compensation, sue for damages, win / lose a case, rule in favour of, appeal against a decision, the burden of proof, legal advice, small claims, and the difference between lawyer, solicitor, barrister and judge",
 cenas=[dict(pt="O vazamento do vizinho", es="La fuga del vecino", en="The neighbour's leak"), dict(pt="O acordo", es="El acuerdo", en="The settlement")],
 dlg=[
  ["Patxi", "My upstairs neighbour's washing machine leaked and ruined my kitchen ceiling. His insurance company refuses to pay.", "A máquina de lavar do meu vizinho de cima vazou e estragou o teto da minha cozinha. A seguradora dele se recusa a pagar.", "La lavadora de mi vecino de arriba tuvo una fuga y me destrozó el techo de la cocina. Su seguro se niega a pagar."],
  ["Tomás", "That's outrageous. Are you going to take legal action?", "Que absurdo. Você vai entrar na justiça?", "Qué barbaridad. ¿Vas a emprender acciones legales?"],
  ["Patxi", "I'd rather not. Going to court is expensive and slow. But I've sought legal advice.", "Prefiro não. Ir ao tribunal é caro e demorado. Mas pedi orientação jurídica.", "Preferiría no hacerlo. Ir a juicio es caro y lento. Pero he pedido asesoramiento jurídico."],
  ["Tomás", "What did the lawyer say?", "O que o advogado disse?", "¿Qué te dijo el abogado?"],
  ["Patxi", "That I could file a claim for damages. Since it's under two thousand euros, it would go to the small claims procedure.", "Que eu poderia abrir um processo por danos. Como é menos de dois mil euros, iria para o procedimento de pequenas causas.", "Que podría presentar una demanda por daños. Como son menos de dos mil euros, iría por el procedimiento de reclamaciones de menor cuantía."],
  ["Tomás", "And who has to prove what?", "E quem tem que provar o quê?", "¿Y quién tiene que probar qué?"],
  ["Patxi", "The burden of proof is on me. I have photos, the plumber's report and the repair invoice, so I think I'd win the case.", "O ônus da prova é meu. Tenho fotos, o laudo do encanador e a fatura do conserto, então acho que ganharia a causa.", "La carga de la prueba recae en mí. Tengo fotos, el informe del fontanero y la factura de la reparación, así que creo que ganaría el caso."],
  ["Tomás", "Maybe the insurer will prefer to settle out of court once they see your evidence.", "Talvez a seguradora prefira fazer um acordo extrajudicial quando vir as suas provas.", "A lo mejor la aseguradora prefiere llegar a un acuerdo extrajudicial cuando vea tus pruebas."],
 ],
 cena2=[
  ["Patxi", "You were right! The insurance company offered to reach a settlement — they'll pay the full repair cost.", "Você tinha razão! A seguradora ofereceu um acordo — vão pagar o valor total do conserto.", "¡Tenías razón! La aseguradora ha ofrecido llegar a un acuerdo: pagarán el coste total de la reparación."],
  ["Tomás", "Fantastic! So you won't need to sue anyone.", "Fantástico! Então você não vai precisar processar ninguém.", "¡Fantástico! O sea, que no tendrás que demandar a nadie."],
  ["Patxi", "No. If the judge had ruled against me, I'd have had to appeal, and that would have taken a year.", "Não. Se o juiz tivesse decidido contra mim, eu teria que recorrer, e isso levaria um ano.", "No. Si el juez hubiera fallado en mi contra, habría tenido que recurrir, y eso habría llevado un año."],
  ["Tomás", "A good settlement is often better than a long court case.", "Um bom acordo muitas vezes é melhor do que um longo processo judicial.", "Un buen acuerdo suele ser mejor que un pleito largo."],
 ],
 voc=[
  ["leak", "vazar, vazamento", "tener una fuga, fuga", "let water escape"],
  ["ceiling", "teto", "techo", "the top surface of a room"],
  ["insurance company", "seguradora", "aseguradora", "a company that provides insurance"],
  ["take legal action", "entrar na justiça", "emprender acciones legales", "start a legal process"],
  ["go to court", "ir ao tribunal", "ir a juicio", "have a case decided by a judge"],
  ["seek legal advice", "pedir orientação jurídica", "pedir asesoramiento jurídico", "ask a lawyer for help"],
  ["file a claim", "abrir um processo, fazer uma reclamação", "presentar una demanda", "formally request compensation"],
  ["damages", "indenização por danos", "daños y perjuicios", "money paid as compensation"],
  ["small claims", "pequenas causas", "reclamaciones de menor cuantía", "cases about small amounts of money"],
  ["burden of proof", "ônus da prova", "carga de la prueba", "the duty to prove something"],
  ["invoice", "fatura", "factura", "a document requesting payment"],
  ["win a case", "ganhar uma causa", "ganar un caso", "be successful in a legal dispute"],
  ["settle out of court", "fazer acordo extrajudicial", "llegar a un acuerdo extrajudicial", "agree without a trial"],
  ["reach a settlement", "chegar a um acordo", "llegar a un acuerdo", "agree on a solution"],
  ["sue", "processar", "demandar", "take legal action against"],
  ["rule against", "decidir contra", "fallar en contra de", "make a legal decision against"],
 ],
 gram=dict(
  pt="<b>Iniciar um processo</b><br>• <i>take legal action (against) · bring a case (against) · file a claim (for) · sue (someone) for damages · seek compensation · seek legal advice</i>" + HR +
     "<b>No tribunal</b><br>• <i>go to court · the burden of proof (is on…) · give evidence · the judge rules in favour of / against</i><br>• <i>win / lose a case · appeal against a decision</i>" + HR +
     "<b>Resolver sem julgamento</b><br>• <i>settle out of court · reach a settlement · come to an agreement · drop a case</i>" + HR +
     "<b>Profissões (inglês britânico)</b><br>• <i>lawyer</i> (geral) · <i>solicitor</i> (consultoria, documentos) · <i>barrister</i> (atua no tribunal) · <i>judge</i> (juiz)",
  es="<b>Iniciar un proceso</b><br>• <i>take legal action (against) · bring a case (against) · file a claim (for) · sue (someone) for damages · seek compensation · seek legal advice</i>" + HR +
     "<b>En el tribunal</b><br>• <i>go to court · the burden of proof (is on…) · give evidence · the judge rules in favour of / against</i><br>• <i>win / lose a case · appeal against a decision</i>" + HR +
     "<b>Resolver sin juicio</b><br>• <i>settle out of court · reach a settlement · come to an agreement · drop a case</i>" + HR +
     "<b>Profesiones (inglés británico)</b><br>• <i>lawyer</i> (general) · <i>solicitor</i> (asesoría, documentos) · <i>barrister</i> (actúa en el tribunal) · <i>judge</i> (juez)",
  en="<i>take legal action · bring a case · file a claim · sue for damages · seek compensation · seek legal advice</i>" + HR +
     "<i>go to court · burden of proof · rule in favour of / against · win / lose a case · appeal against</i>" + HR +
     "<i>settle out of court · reach a settlement · drop a case</i>" + HR +
     "<i>lawyer · solicitor · barrister · judge</i>",
 ),
 leitura=dict(
  tit="Before you sue: resolving disputes without going to court",
  texto="When a disagreement with a neighbour, a business or an insurance company cannot be resolved informally, many people's first instinct is to threaten legal action. Yet going to court is rarely the quickest or cheapest solution, and lawyers themselves often advise clients to consider alternatives first.\nThe first step is usually to seek legal advice. Many consumer associations, trade unions and local councils offer free or low-cost guidance, and some home insurance policies include legal assistance. A lawyer can explain whether a claim is likely to succeed and, crucially, who bears the burden of proof — that is, which party must demonstrate that its version of events is true.\nIn many cases, simply sending a formal letter, sometimes called a letter before action, is enough to persuade the other side to take the complaint seriously. Faced with clear evidence and the possibility of legal costs, companies frequently prefer to settle out of court. Reaching a settlement allows both parties to avoid the uncertainty of a trial, in which a judge might rule against either of them.\nAnother option is mediation, a process in which a neutral third person helps the two sides come to an agreement. Mediation is generally faster and less confrontational than litigation, which makes it particularly suitable for disputes between neighbours or family members who will have to continue living near each other.\nFor modest sums, many legal systems, including Spain's, offer simplified procedures for small claims, in which individuals can often file a claim without hiring a lawyer. Even so, preparation matters: photos, invoices, contracts and written correspondence can make the difference between winning and losing a case.\nUltimately, the law is a powerful tool, but it works best as a last resort rather than a first response.",
  perguntas=[
   ["What is many people's first instinct in a dispute?", "to threaten legal action", ["to threaten legal action", "to move house", "to say nothing"]],
   ["What is the burden of proof?", "the duty to show that one's version is true", ["the duty to show that one's version is true", "the cost of a lawyer", "the length of a trial"]],
   ["Why do companies often settle out of court?", "to avoid legal costs and uncertainty", ["to avoid legal costs and uncertainty", "because judges require it", "because it is illegal to go to court"]],
   ["What is mediation?", "a neutral person helping both sides agree", ["a neutral person helping both sides agree", "a type of insurance", "a court appeal"]],
   ["How does the text describe the law?", "as a last resort rather than a first response", ["as a last resort rather than a first response", "as useless", "as always the best first option"]],
  ],
  glossario=[["instinct", "instinto", "instinto", "a natural reaction"], ["trade union", "sindicato", "sindicato", "an organisation that protects workers"], ["trial", "julgamento", "juicio", "a formal examination of a case in court"], ["litigation", "litígio", "litigio", "the process of taking legal action"], ["last resort", "último recurso", "último recurso", "the final option when others fail"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um parágrafo (cerca de 120 palavras) dando conselhos a alguém que tem uma disputa com uma empresa ou vizinho. Use pelo menos oito collocations jurídicas da lição.",
   es="Escribe un párrafo (unas 120 palabras) dando consejos a alguien que tiene un conflicto con una empresa o un vecino. Usa al menos ocho colocaciones jurídicas de la lección.",
   en="Write a paragraph (about 120 words) giving advice to someone who has a dispute with a company or a neighbour. Use at least eight legal collocations from the lesson."),
  min=110, usar=["seek legal advice", "take legal action", "burden of proof", "file a claim", "small claims", "settle out of court", "reach a settlement", "go to court"],
  modelo="If you are in a dispute with a company, my first piece of advice is to seek legal advice before doing anything else. Many consumer associations offer it free of charge.\nDon't take legal action immediately. Instead, send a formal letter explaining the problem and what you expect. Remember that the burden of proof will usually be on you, so collect photos, receipts and emails.\nIf the amount is small, you may be able to file a claim through the small claims procedure without hiring a lawyer.\nHowever, many companies prefer to settle out of court once they see that you are well prepared. If they offer to reach a settlement, consider it carefully: if you go to court, it can take months and the result is never guaranteed.",
  dicas=dict(pt="If you are in a dispute with…, my first piece of advice is to seek legal advice… · Don't take legal action immediately. Instead, … · Remember that the burden of proof will usually be on you, so… · If the amount is small, you may be able to file a claim through the small claims procedure… · However, many companies prefer to settle out of court… · If they offer to reach a settlement, … going to court can…", es="If you are in a dispute with…, my first piece of advice is to seek legal advice… · Don't take legal action immediately. Instead, … · Remember that the burden of proof will usually be on you, so… · If the amount is small, you may be able to file a claim through the small claims procedure… · However, many companies prefer to settle out of court… · If they offer to reach a settlement, … going to court can…", en="If you are in a dispute with…, my first piece of advice is to seek legal advice… · Don't take legal action immediately. Instead, … · Remember that the burden of proof will usually be on you, so… · If the amount is small, you may be able to file a claim through the small claims procedure… · However, many companies prefer to settle out of court… · If they offer to reach a settlement, … going to court can…"),
 ),
 ex=[
  ["My neighbour's washing machine ___ and ruined my ceiling.", "leaked", ["leaked", "licked", "lacked"]],
  ["…ruined my kitchen ___.", "ceiling", ["ceiling", "sealing", "selling"]],
  ["Are you going to take legal ___?", "action", ["action", "act", "acting"]],
  ["Going to ___ is expensive and slow.", "court", ["court", "caught", "coat"]],
  ["I've sought legal ___.", "advice", ["advice", "advise", "advices"]],
  ["I could ___ a claim for damages.", "file", ["file", "fill", "fail"]],
  ["…a claim for ___.", "damages", ["damages", "damage of", "damaging"]],
  ["It would go to the small ___ procedure.", "claims", ["claims", "clams", "claiming"]],
  ["The burden of ___ is on me.", "proof", ["proof", "prove", "proven"]],
  ["I have the repair ___.", "invoice", ["invoice", "invoke", "involve"]],
  ["I think I'd ___ the case.", "win", ["win", "gain", "earn"]],
  ["The insurer may prefer to settle ___ of court.", "out", ["out", "outside of", "off"]],
 ],
 ex2=[
  ["They offered to reach a ___.", "settlement", ["settlement", "settling", "settler"]],
  ["You won't need to ___ anyone.", "sue", ["sue", "sew", "sow"]],
  ["If the judge had ruled ___ me, I'd have appealed.", "against", ["against", "versus of", "contrary"]],
  ["The judge ruled in ___ of the tenant.", "favour", ["favour", "flavour", "favourite"]],
  ["Patxi decided to appeal ___ the decision.", "against", ["against", "to", "for"]],
  ["The neighbours tried ___ before going to court.", "mediation", ["mediation", "medication", "meditation"]],
  ["Leire is seeking ___ for the damage to her car.", "compensation", ["compensation", "compassion", "competition"]],
  ["In Britain, a ___ argues cases in the higher courts.", "barrister", ["barrister", "barista", "banister"]],
 ],
 falar=[
  ["My neighbour's washing machine leaked and ruined my ceiling.", "A máquina de lavar do meu vizinho vazou e estragou o meu teto.", "La lavadora de mi vecino tuvo una fuga y me destrozó el techo."],
  ["Are you going to take legal action?", "Você vai entrar na justiça?", "¿Vas a emprender acciones legales?"],
  ["Going to court is expensive and slow.", "Ir ao tribunal é caro e demorado.", "Ir a juicio es caro y lento."],
  ["I've sought legal advice.", "Pedi orientação jurídica.", "He pedido asesoramiento jurídico."],
  ["I could file a claim for damages.", "Eu poderia abrir um processo por danos.", "Podría presentar una demanda por daños."],
  ["The burden of proof is on me.", "O ônus da prova é meu.", "La carga de la prueba recae en mí."],
  ["I think I'd win the case.", "Acho que ganharia a causa.", "Creo que ganaría el caso."],
  ["The insurer may prefer to settle out of court.", "A seguradora pode preferir um acordo extrajudicial.", "La aseguradora puede preferir un acuerdo extrajudicial."],
  ["They offered to reach a settlement.", "Ofereceram um acordo.", "Han ofrecido llegar a un acuerdo."],
  ["A good settlement is often better than a long court case.", "Um bom acordo muitas vezes é melhor do que um longo processo judicial.", "Un buen acuerdo suele ser mejor que un pleito largo."],
 ],
 trans=[
  ["neg", "Patxi took legal action.", ["Patxi didn't take legal action.", "Patxi did not take legal action."]],
  ["perg", "The insurance company reached a settlement.", ["Did the insurance company reach a settlement?"]],
  ["sujeito", "Patxi sought legal advice.", ["Patxi and his wife sought legal advice."], "Patxi and his wife"],
  ["corrigir", "I'm going to make legal action.", ["I'm going to take legal action."]],
  ["corrigir", "The burden of prove is on me.", ["The burden of proof is on me."]],
  ["corrigir", "They settled outside court.", ["They settled out of court."]],
  ["corrigir", "The judge ruled in favor for me.", ["The judge ruled in favour of me.", "The judge ruled in my favour."]],
  ["completar", "(…a fatura do conserto) …the repair ___", ["invoice"]],
  ["completar", "(…a seguradora dele) …his insurance ___", ["company"]],
  ["completar", "(…o laudo do encanador) …the plumber's ___", ["report"]],
 ],
))

ES = {
 "…o contrato de aluguel": "…el contrato de alquiler",
 "…as letras miúdas do contrato": "…la letra pequeña del contrato",
 "…a taxa de condomínio": "…los gastos de comunidad",
 "…a publicidade enganosa": "…la publicidad engañosa",
 "…a duração da bateria": "…la duración de la batería",
 "…a empresa de energia": "…la compañía de energía",
 "…a área de carga e descarga": "…la zona de carga y descarga",
 "…as fechaduras antigas": "…las cerraduras viejas",
 "…um amigo advogado": "…un amigo abogado",
 "…o departamento técnico": "…el departamento técnico",
 "…um reembolso total": "…el reembolso completo",
 "…o tutorial em vídeo": "…el videotutorial",
 "…a fatura do conserto": "…la factura de la reparación",
 "…a seguradora dele": "…su aseguradora",
 "…o laudo do encanador": "…el informe del fontanero",
}

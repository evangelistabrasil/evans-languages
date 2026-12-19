# Evans Languages — inglês v2 · C2 · Unidade 191 "Negociação avançada" · lições 1901–1905
L = []
HR = '<hr class="gram-sep">'

L.append(dict(
 id=1901, tit="Interests, not positions: preparing to negotiate", pt="Preparar uma negociação: vocabulário (a position, an interest, a BATNA, a walk-away point, a target, leverage, common ground, a deal-breaker, to do your homework, to put yourself in their shoes, the bargaining zone, a trade-off) e como planejar com clareza (What's my best alternative if… · My walk-away point is… · What they really need is… · Where do our interests overlap? · I'd be prepared to…) — o Raj se prepara para negociar o contrato com a universidade de Galway", es="Preparar una negociación: vocabulario (a position, an interest, a BATNA, a walk-away point, a target, leverage, common ground, a deal-breaker, to do your homework, to put yourself in their shoes, the bargaining zone, a trade-off) y cómo planificar con claridad (What's my best alternative if… · My walk-away point is… · What they really need is… · Where do our interests overlap? · I'd be prepared to…): Raj se prepara para negociar su contrato con la universidad de Galway", en="Preparing to negotiate: vocabulary (a position, an interest, a BATNA, a walk-away point, a target, leverage, common ground, a deal-breaker, to do your homework, to put yourself in their shoes, the bargaining zone, a trade-off) and how to plan clearly (What's my best alternative if… · My walk-away point is… · What they really need is… · Where do our interests overlap? · I'd be prepared to…) — Raj prepares to negotiate his contract with the university in Galway",
 cenas=[dict(pt="O contrato de Galway", es="El contrato de Galway", en="The Galway contract"), dict(pt="O ponto de desistência", es="El punto de ruptura", en="The walk-away point")],
 dlg=[
  ["Iratxe", "Welcome to our new block: work at the highest level. We're starting with negotiation, and Raj has a real case for us.", "Bem-vindos ao nosso novo bloco: trabalho no mais alto nível. Começamos com negociação, e o Raj tem um caso real para nós.", "Bienvenidos a nuestro nuevo bloque: el trabajo al más alto nivel. Empezamos con la negociación, y Raj nos trae un caso real."],
  ["Raj", "The university in Galway wants to extend my remote project for two years. They've offered a daily rate, but it's lower than I hoped. The meeting is on Friday.", "A universidade de Galway quer estender meu projeto remoto por dois anos. Ofereceram uma diária, mas é menor do que eu esperava. A reunião é na sexta.", "La universidad de Galway quiere ampliar mi proyecto en remoto dos años. Me han ofrecido una tarifa diaria, pero es más baja de lo que esperaba. La reunión es el viernes."],
  ["Mr Callan", "First, separate your position from your interests. Your position is \"I want a higher rate\". But what do you really need?", "Primeiro, separe sua posição dos seus interesses. Sua posição é \"quero uma diária maior\". Mas do que você realmente precisa?", "Primero, separa tu postura de tus intereses. Tu postura es \"quiero una tarifa más alta\". Pero ¿qué necesitas de verdad?"],
  ["Raj", "Honestly? Income security, flexibility to work from here, and recognition as a co-author on the publications. The money matters, but so does the rest.", "Sinceramente? Segurança de renda, flexibilidade para trabalhar daqui e reconhecimento como coautor nas publicações. O dinheiro importa, mas o resto também.", "¿Sinceramente? Seguridad económica, flexibilidad para trabajar desde aquí y que se me reconozca como coautor en las publicaciones. El dinero importa, pero lo demás también."],
  ["Lucía", "Now put yourself in their shoes. What do they need? Probably continuity, someone who already knows the data, and a project that stays within budget.", "Agora se coloque no lugar deles. Do que eles precisam? Provavelmente continuidade, alguém que já conhece os dados e um projeto que fique dentro do orçamento.", "Ahora ponte en su lugar. ¿Qué necesitan ellos? Seguramente continuidad, alguien que ya conozca los datos y un proyecto que no se salga del presupuesto."],
  ["Gorka", "And what's your best alternative if you can't reach a deal? Negotiators call it your BATNA.", "E qual é sua melhor alternativa se não chegar a um acordo? Os negociadores chamam isso de BATNA.", "¿Y cuál es tu mejor alternativa si no llegáis a un acuerdo? Los negociadores lo llaman MAAN."],
  ["Raj", "A company in Bilbao has offered me a consultancy job. It pays slightly more, but it's less interesting and I'd have to commute three days a week.", "Uma empresa de Bilbao me ofereceu um trabalho de consultoria. Paga um pouco mais, mas é menos interessante e eu teria que me deslocar três dias por semana.", "Una empresa de Bilbao me ha ofrecido un trabajo de consultoría. Paga algo más, pero es menos interesante y tendría que desplazarme tres días a la semana."],
  ["Mr Callan", "That's your leverage. It also helps you set your walk-away point: the lowest offer you'd accept before choosing Bilbao.", "Essa é sua vantagem. Também te ajuda a definir seu ponto de desistência: a menor oferta que você aceitaria antes de escolher Bilbao.", "Esa es tu baza. También te ayuda a fijar tu punto de ruptura: la oferta más baja que aceptarías antes de elegir Bilbao."],
 ],
 cena2=[
  ["Raj", "So my target is fifteen per cent above their offer, and my walk-away point is about seven per cent above.", "Então minha meta é quinze por cento acima da oferta deles, e meu ponto de desistência é cerca de sete por cento acima.", "O sea, mi objetivo es un quince por ciento más que su oferta, y mi punto de ruptura, alrededor de un siete por ciento más."],
  ["Amaia", "And if they can't move much on money, I'd be prepared to trade: guaranteed co-authorship or a travel budget for conferences.", "E se eles não puderem se mexer muito no dinheiro, eu estaria disposta a trocar: coautoria garantida ou um orçamento de viagens para conferências.", "Y si no pueden moverse mucho en el dinero, yo estaría dispuesta a negociar otras cosas: coautoría garantizada o un presupuesto de viajes para congresos."],
  ["Lucía", "Is anything a deal-breaker for you?", "Alguma coisa é inegociável para você?", "¿Hay algo que para ti rompa el trato?"],
  ["Raj", "Moving to Ireland full-time. I've just found my place here. Everything else is on the table.", "Mudar para a Irlanda em tempo integral. Acabei de encontrar meu lugar aqui. Todo o resto está em negociação.", "Mudarme a Irlanda a tiempo completo. Acabo de encontrar mi sitio aquí. Todo lo demás se puede negociar."],
 ],
 voc=[
  ["extend", "estender, prorrogar", "ampliar, prorrogar", "make longer"],
  ["daily rate", "diária", "tarifa diaria", "payment for one day's work"],
  ["position", "posição", "postura", "what someone says they want"],
  ["interest", "interesse", "interés", "the underlying need behind a position"],
  ["income security", "segurança de renda", "seguridad económica", "a stable income"],
  ["recognition", "reconhecimento", "reconocimiento", "public credit for work"],
  ["put yourself in someone's shoes", "colocar-se no lugar de alguém", "ponerse en el lugar de alguien", "imagine their situation"],
  ["continuity", "continuidade", "continuidad", "the state of continuing without interruption"],
  ["within budget", "dentro do orçamento", "dentro del presupuesto", "not costing more than planned"],
  ["BATNA", "melhor alternativa sem acordo", "MAAN (mejor alternativa a un acuerdo negociado)", "best alternative to a negotiated agreement"],
  ["consultancy", "consultoria", "consultoría", "giving expert advice to companies"],
  ["leverage", "poder de barganha, vantagem", "baza, poder de negociación", "power to influence the result"],
  ["walk-away point", "ponto de desistência", "punto de ruptura", "the point at which you stop negotiating"],
  ["target", "meta", "objetivo", "the result you aim for"],
  ["deal-breaker", "ponto inegociável", "condición innegociable", "something that ends a deal"],
  ["on the table", "em negociação", "sobre la mesa", "available for discussion"],
 ],
 gram=dict(
  pt="<b>Planejar uma negociação</b><br>• <i>Separate your position from your interests. · What do you really need?</i><br>• <i>What's your best alternative if you can't reach a deal?</i><br>• <i>My target is… and my walk-away point is… · I'd be prepared to trade… · Is anything a deal-breaker?</i>" + HR +
     "<b>Vocabulário</b><br>• <i>a position · an interest · BATNA · leverage · a walk-away point · a target · common ground · a deal-breaker · the bargaining zone · a trade-off · on the table</i>" + HR +
     "<b>so does / so is (concordância)</b><br>• <i>The money matters, but so does the rest.</i>" + HR +
     "<b>Condicional para alternativas</b><br>• <i>I'd have to commute. · I'd be prepared to trade.</i>",
  es="<b>Planificar una negociación</b><br>• <i>Separate your position from your interests. · What do you really need?</i><br>• <i>What's your best alternative if you can't reach a deal?</i><br>• <i>My target is… and my walk-away point is… · I'd be prepared to trade… · Is anything a deal-breaker?</i>" + HR +
     "<b>Vocabulario</b><br>• <i>a position · an interest · BATNA · leverage · a walk-away point · a target · common ground · a deal-breaker · the bargaining zone · a trade-off · on the table</i>" + HR +
     "<b>so does / so is (concordancia)</b><br>• <i>The money matters, but so does the rest.</i>" + HR +
     "<b>Condicional para alternativas</b><br>• <i>I'd have to commute. · I'd be prepared to trade.</i>",
  en="<i>position vs interests · What do you really need? · best alternative · target · walk-away point · I'd be prepared to… · deal-breaker</i>" + HR +
     "<i>BATNA · leverage · common ground · bargaining zone · trade-off · on the table</i>" + HR +
     "<i>…but so does the rest</i>" + HR +
     "<i>I'd have to… · I'd be prepared to…</i>",
 ),
 leitura=dict(
  tit="Before you sit down",
  texto="Most experienced negotiators agree that the outcome of a negotiation is largely determined before the parties meet. Preparation allows negotiators to understand their own goals and limits, anticipate the other side's concerns and identify possibilities for agreement that might otherwise be missed. Yet in many business and personal situations, people enter negotiations with little more than a figure in mind.\n\nOne of the most influential frameworks for preparation comes from the Harvard Negotiation Project, popularised in the 1981 book Getting to Yes by Roger Fisher and William Ury. The authors distinguished between positions, the specific demands parties make, and interests, the underlying needs, concerns and motivations that lie behind them. Focusing on interests, they argued, often reveals that apparently incompatible positions can be reconciled, since the same interest may be satisfied in several different ways.\n\nThe same work introduced the concept of the BATNA, the best alternative to a negotiated agreement. A negotiator's BATNA is what they will do if the current negotiation fails: accept another job offer, buy from a different supplier, go to court or simply continue as before. Knowing one's BATNA protects against accepting an agreement that is worse than the alternative and against rejecting one that is better. The stronger a party's BATNA, the more leverage they generally have. Estimating the other side's BATNA is equally valuable.\n\nFrom these elements, negotiators can define a reservation point or walk-away point, the least favourable terms they would accept, and a target, the outcome they realistically hope to achieve. The range between the two parties' walk-away points, if they overlap, is sometimes called the zone of possible agreement or bargaining zone. If the zones do not overlap, no agreement is possible on the current terms unless new options are introduced.\n\nPreparation also involves research and empathy. Understanding the other party's situation, constraints, culture and decision-making process allows negotiators to frame proposals in terms that address the other side's interests. Many advisers recommend identifying several issues beyond price, such as timing, quality, risk, recognition and future cooperation, since multiple issues create opportunities for trade-offs in which each side gives up something it values less in exchange for something it values more.\n\nFinally, negotiators are encouraged to identify in advance any deal-breakers, conditions they cannot accept under any circumstances, while remaining open on everything else.",
  perguntas=[
   ["When is the outcome of a negotiation largely determined, according to experienced negotiators?", "before the parties meet", ["before the parties meet", "in the last five minutes", "after the contract is signed"]],
   ["What is the difference between positions and interests?", "Positions are demands; interests are underlying needs.", ["Positions are demands; interests are underlying needs.", "They mean exactly the same thing.", "Interests are always about money."]],
   ["What does a BATNA protect against?", "accepting an agreement worse than the alternative", ["accepting an agreement worse than the alternative", "all negotiations", "paying taxes"]],
   ["What is the bargaining zone?", "the range between the parties' walk-away points", ["the range between the parties' walk-away points", "the meeting room", "the final price"]],
   ["Why do advisers recommend identifying several issues beyond price?", "They create opportunities for trade-offs.", ["They create opportunities for trade-offs.", "They make meetings longer.", "They confuse the other side."]],
  ],
  glossario=[["framework", "estrutura, modelo", "marco", "a basic structure of ideas"], ["reconcile", "conciliar", "conciliar", "make two things compatible"], ["reservation point", "ponto de reserva", "punto de reserva", "the least favourable acceptable terms"], ["constraint", "restrição", "limitación", "something that limits action"], ["frame", "enquadrar, formular", "plantear", "express in a particular way"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um plano de preparação (cerca de 150 palavras) para uma negociação real ou imaginada (salário, aluguel, compra, contrato): sua posição e seus interesses, os interesses do outro lado, sua BATNA, sua meta, seu ponto de desistência e o que você estaria disposto a trocar. Use pelo menos oito expressões da lição.",
   es="Escribe un plan de preparación (unas 150 palabras) para una negociación real o imaginaria (sueldo, alquiler, compra, contrato): tu postura y tus intereses, los intereses de la otra parte, tu MAAN, tu objetivo, tu punto de ruptura y qué estarías dispuesto a intercambiar. Usa al menos ocho expresiones de la lección.",
   en="Write a preparation plan (about 150 words) for a real or imagined negotiation (salary, rent, purchase, contract): your position and interests, the other side's interests, your BATNA, your target, your walk-away point and what you would be prepared to trade. Use at least eight expressions from the lesson."),
  min=150, usar=["position", "interests", "put myself in their shoes", "best alternative", "target", "walk-away point", "I'd be prepared to", "deal-breaker"],
  modelo="Next month I have to renegotiate the rent for my flat in Lisbon. My landlord has proposed a twelve per cent increase. My position is simple: I want the rent to stay the same. My real interests, however, are stability, staying close to my office and keeping my monthly costs predictable. When I put myself in their shoes, I suspect the landlord's main interests are reliable payment, a tenant who looks after the flat and avoiding the cost of finding someone new. My best alternative is a smaller flat in another neighbourhood, which would be cheaper but add forty minutes to my commute. My target is an increase of no more than four per cent, and my walk-away point is seven per cent. If the landlord refuses to move on the figure, I'd be prepared to sign a three-year contract or take care of minor repairs myself. My only deal-breaker is a rule against working from home.",
  dicas=dict(pt="Next month I have to renegotiate… · …has proposed… · My position is simple: … · My real interests, however, are… · When I put myself in their shoes, I suspect… · My best alternative is…, which would… · My target is… and my walk-away point is… · If… refuses to move on the figure, I'd be prepared to… · My only deal-breaker is…", es="Next month I have to renegotiate… · …has proposed… · My position is simple: … · My real interests, however, are… · When I put myself in their shoes, I suspect… · My best alternative is…, which would… · My target is… and my walk-away point is… · If… refuses to move on the figure, I'd be prepared to… · My only deal-breaker is…", en="Next month I have to renegotiate… · …has proposed… · My position is simple: … · My real interests, however, are… · When I put myself in their shoes, I suspect… · My best alternative is…, which would… · My target is… and my walk-away point is… · If… refuses to move on the figure, I'd be prepared to… · My only deal-breaker is…"),
 ),
 ex=[
  ["The university wants to ___ his project for two years.", "extend", ["extend", "extent", "expend"]],
  ["They've offered a daily ___.", "rate", ["rate", "date", "rite"]],
  ["Separate your position from your ___.", "interests", ["interests", "interiors", "intents"]],
  ["Income ___ matters to him.", "security", ["security", "seniority", "severity"]],
  ["Put yourself in their ___.", "shoes", ["shoes", "shows", "shores"]],
  ["They need ___ and someone who knows the data.", "continuity", ["continuity", "contiguity", "community"]],
  ["A project that stays within ___.", "budget", ["budget", "budge", "badge"]],
  ["A company in Bilbao offered him a ___ job.", "consultancy", ["consultancy", "constituency", "consistency"]],
  ["That's your ___.", "leverage", ["leverage", "leaflet", "beverage"]],
  ["The lowest offer you'd accept: your walk-___ point.", "away", ["away", "out", "off"]],
  ["Is anything a deal-___?", "breaker", ["breaker", "broker", "baker"]],
  ["Everything else is on the ___.", "table", ["table", "cable", "label"]],
 ],
 ex2=[
  ["An influential ___ for preparation.", "framework", ["framework", "frameless", "fieldwork"]],
  ["Positions can sometimes be ___.", "reconciled", ["reconciled", "recognised", "recycled"]],
  ["The least favourable terms: the ___ point.", "reservation", ["reservation", "preservation", "observation"]],
  ["The other party's ___.", "constraints", ["constraints", "contrasts", "constructs"]],
  ["___ proposals in terms of their interests.", "Frame", ["Frame", "Flame", "Fame"]],
  ["Best alternative to a negotiated agreement: ___.", "BATNA", ["BATNA", "BANANA", "BATON"]],
  ["Power to influence the result: ___.", "leverage", ["leverage", "average", "levy"]],
  ["Available for discussion: on the ___.", "table", ["table", "tablet", "tab"]],
 ],
 falar=[
  ["Raj has a real case for us.", "O Raj tem um caso real para nós.", "Raj nos trae un caso real."],
  ["It's lower than I hoped.", "É menor do que eu esperava.", "Es más baja de lo que esperaba."],
  ["What do you really need?", "Do que você realmente precisa?", "¿Qué necesitas de verdad?"],
  ["The money matters, but so does the rest.", "O dinheiro importa, mas o resto também.", "El dinero importa, pero lo demás también."],
  ["Now put yourself in their shoes.", "Agora se coloque no lugar deles.", "Ahora ponte en su lugar."],
  ["What's your best alternative if you can't reach a deal?", "Qual é sua melhor alternativa se não chegar a um acordo?", "¿Cuál es tu mejor alternativa si no llegáis a un acuerdo?"],
  ["I'd have to commute three days a week.", "Eu teria que me deslocar três dias por semana.", "Tendría que desplazarme tres días a la semana."],
  ["That's your leverage.", "Essa é sua vantagem.", "Esa es tu baza."],
  ["Is anything a deal-breaker for you?", "Alguma coisa é inegociável para você?", "¿Hay algo que para ti rompa el trato?"],
  ["Everything else is on the table.", "Todo o resto está em negociação.", "Todo lo demás se puede negociar."],
 ],
 trans=[
  ["neg", "The offer is higher than Raj hoped.", ["The offer isn't higher than Raj hoped.", "The offer is not higher than Raj hoped."]],
  ["perg", "Raj has a strong BATNA.", ["Does Raj have a strong BATNA?", "Has Raj got a strong BATNA?"]],
  ["sujeito", "The interest lies behind the position.", ["The interests lie behind the position."], "The interests"],
  ["corrigir", "The money matters, but so do the rest.", ["The money matters, but so does the rest."]],
  ["corrigir", "Put yourself in their shoe.", ["Put yourself in their shoes."]],
  ["corrigir", "I'd be prepared trading co-authorship.", ["I'd be prepared to trade co-authorship."]],
  ["corrigir", "Everything else is on the desk.", ["Everything else is on the table."]],
  ["completar", "(…o projeto remoto do Raj) …Raj's remote ___", ["project"]],
  ["completar", "(…a empresa de Bilbao) …the company in ___", ["Bilbao"]],
  ["completar", "(…a reunião de sexta-feira) …Friday's ___", ["meeting"]],
 ],
))

L.append(dict(
 id=1902, tit="Who goes first? Opening offers and anchoring", pt="Ofertas iniciais e ancoragem: vocabulário (an opening offer, to anchor, a counter-offer, to justify, a benchmark, the going rate, ambitious but credible, to lowball, to haggle, to split the difference, a ballpark figure, to hold firm, to concede) e como apresentar e responder a uma oferta (Based on… we're looking at… · That's well below… · Could you walk me through how you arrived at…? · I'm afraid that's not something we can… · Let's see if we can find…) — o Pau negocia com um fornecedor pela primeira vez", es="Ofertas iniciales y anclaje: vocabulario (an opening offer, to anchor, a counter-offer, to justify, a benchmark, the going rate, ambitious but credible, to lowball, to haggle, to split the difference, a ballpark figure, to hold firm, to concede) y cómo presentar y responder a una oferta (Based on… we're looking at… · That's well below… · Could you walk me through how you arrived at…? · I'm afraid that's not something we can… · Let's see if we can find…): Pau negocia con un proveedor por primera vez", en="Opening offers and anchoring: vocabulary (an opening offer, to anchor, a counter-offer, to justify, a benchmark, the going rate, ambitious but credible, to lowball, to haggle, to split the difference, a ballpark figure, to hold firm, to concede) and how to present and respond to an offer (Based on… we're looking at… · That's well below… · Could you walk me through how you arrived at…? · I'm afraid that's not something we can… · Let's see if we can find…) — Pau negotiates with a supplier for the first time",
 cenas=[dict(pt="O fornecedor de aço", es="El proveedor de acero", en="The steel supplier"), dict(pt="Dividir a diferença?", es="¿Partir la diferencia?", en="Split the difference?")],
 dlg=[
  ["Pau", "My manager has asked me to negotiate with a steel supplier for the bridge repairs. It's my first negotiation. Should I make the first offer or wait for theirs?", "Minha gerente me pediu para negociar com um fornecedor de aço para os reparos da ponte. É minha primeira negociação. Devo fazer a primeira oferta ou esperar a deles?", "Mi jefa me ha pedido que negocie con un proveedor de acero para la reparación del puente. Es mi primera negociación. ¿Hago yo la primera oferta o espero a la suya?"],
  ["Mr Callan", "Research suggests the first figure on the table often acts as an anchor: it pulls the final result towards it. If you know the market well, going first can work in your favour.", "Pesquisas sugerem que o primeiro número na mesa muitas vezes funciona como uma âncora: puxa o resultado final na sua direção. Se você conhece bem o mercado, ir primeiro pode jogar a seu favor.", "Los estudios indican que la primera cifra que se pone sobre la mesa suele actuar como ancla: arrastra el resultado final hacia ella. Si conoces bien el mercado, empezar tú puede jugar a tu favor."],
  ["Raj", "But your opening offer must be ambitious but credible. If you lowball them, they may think you're not serious and walk away.", "Mas sua oferta inicial deve ser ambiciosa, porém crível. Se você oferecer muito baixo, eles podem achar que você não está falando sério e ir embora.", "Pero tu oferta inicial tiene que ser ambiciosa pero creíble. Si les ofreces una miseria, pueden pensar que no vas en serio y levantarse de la mesa."],
  ["Pau", "What's the going rate? I've looked at three other quotes, and the average is around nine hundred euros a tonne.", "Qual é o preço de mercado? Vi três outros orçamentos, e a média é de uns novecentos euros a tonelada.", "¿Cuál es el precio de mercado? He mirado otros tres presupuestos y la media ronda los novecientos euros la tonelada."],
  ["Amaia", "Then you have a benchmark. You could open with: \"Based on current market prices, we're looking at around eight hundred and twenty a tonne.\" And justify it.", "Então você tem uma referência. Você poderia abrir com: \"Com base nos preços atuais de mercado, estamos pensando em cerca de oitocentos e vinte a tonelada.\" E justificar.", "Entonces tienes una referencia. Podrías empezar con: \"Según los precios actuales del mercado, estamos pensando en unos ochocientos veinte la tonelada\". Y justificarlo."],
  ["Pau", "And if they come back with a counter-offer of nine hundred and fifty?", "E se eles voltarem com uma contraproposta de novecentos e cinquenta?", "¿Y si vuelven con una contraoferta de novecientos cincuenta?"],
  ["Lucía", "Don't react emotionally. Ask: \"Could you walk me through how you arrived at that figure?\" Make them justify it too. Often there's room to move.", "Não reaja emocionalmente. Pergunte: \"Você poderia me explicar como chegou a esse valor?\" Faça-os justificar também. Muitas vezes há margem para mudar.", "No reacciones con emoción. Pregunta: \"¿Podría explicarme cómo ha llegado a esa cifra?\". Haz que ellos también lo justifiquen. Muchas veces hay margen."],
  ["Gorka", "And whatever you do, don't split the difference too quickly. That just rewards whoever started with the more extreme number.", "E faça o que fizer, não divida a diferença rápido demais. Isso só recompensa quem começou com o número mais extremo.", "Y hagas lo que hagas, no partas la diferencia demasiado pronto. Eso solo premia a quien empezó con la cifra más extrema."],
 ],
 cena2=[
  ["Pau", "The meeting went well! They opened at nine hundred and eighty; I explained our benchmark and held firm.", "A reunião foi boa! Eles abriram com novecentos e oitenta; expliquei nossa referência e me mantive firme.", "¡La reunión fue bien! Empezaron con novecientos ochenta; expliqué nuestra referencia y me mantuve firme."],
  ["Iratxe", "And the final price?", "E o preço final?", "¿Y el precio final?"],
  ["Pau", "Eight hundred and sixty, with delivery included. My manager said it was the best price the firm has paid in two years.", "Oitocentos e sessenta, com entrega incluída. Minha gerente disse que foi o melhor preço que a empresa pagou em dois anos.", "Ochocientos sesenta, con el transporte incluido. Mi jefa dijo que era el mejor precio que la empresa ha pagado en dos años."],
  ["Mr Callan", "Not bad for a man who arrived in a blazer and was told everyone wears jeans.", "Nada mal para alguém que chegou de blazer e ouviu que todo mundo usa jeans.", "Nada mal para alguien que llegó con americana y le dijeron que allí todos van en vaqueros."],
 ],
 voc=[
  ["supplier", "fornecedor", "proveedor", "a company that provides goods"],
  ["steel", "aço", "acero", "a strong metal"],
  ["anchor", "âncora; ancorar", "ancla; anclar", "a first figure that influences the result"],
  ["in your favour", "a seu favor", "a tu favor", "to your advantage"],
  ["opening offer", "oferta inicial", "oferta inicial", "the first proposal in a negotiation"],
  ["credible", "crível", "creíble", "believable"],
  ["lowball", "oferecer muito baixo", "ofrecer una miseria", "make an unreasonably low offer"],
  ["going rate", "preço de mercado", "precio de mercado", "the usual price"],
  ["quote", "orçamento", "presupuesto", "a price offered for a job or goods"],
  ["tonne", "tonelada", "tonelada", "one thousand kilograms"],
  ["benchmark", "referência", "referencia", "a standard used for comparison"],
  ["justify", "justificar", "justificar", "give reasons for"],
  ["counter-offer", "contraproposta", "contraoferta", "an offer made in response to another"],
  ["walk someone through", "explicar passo a passo", "explicar paso a paso", "explain each step"],
  ["split the difference", "dividir a diferença", "partir la diferencia", "agree on a figure halfway between"],
  ["hold firm", "manter-se firme", "mantenerse firme", "refuse to change your position"],
 ],
 gram=dict(
  pt="<b>Apresentar e responder a uma oferta</b><br>• <i>Based on current market prices, we're looking at around 820 a tonne.</i><br>• <i>That's well below / above the going rate.</i><br>• <i>Could you walk me through how you arrived at that figure?</i><br>• <i>I'm afraid that's not something we can accept. · Let's see if we can find a figure that works for both of us.</i>" + HR +
     "<b>Vocabulário</b><br>• <i>an opening offer · anchor · a counter-offer · a benchmark · the going rate · ambitious but credible · lowball · haggle · split the difference · a ballpark figure · hold firm · concede</i>" + HR +
     "<b>whoever / whatever</b><br>• <i>Whatever you do, don't… · It rewards whoever started with the more extreme number.</i>" + HR +
     "<b>Números em negociação</b><br>• <i>around · roughly · in the region of · a ballpark figure</i>",
  es="<b>Presentar y responder a una oferta</b><br>• <i>Based on current market prices, we're looking at around 820 a tonne.</i><br>• <i>That's well below / above the going rate.</i><br>• <i>Could you walk me through how you arrived at that figure?</i><br>• <i>I'm afraid that's not something we can accept. · Let's see if we can find a figure that works for both of us.</i>" + HR +
     "<b>Vocabulario</b><br>• <i>an opening offer · anchor · a counter-offer · a benchmark · the going rate · ambitious but credible · lowball · haggle · split the difference · a ballpark figure · hold firm · concede</i>" + HR +
     "<b>whoever / whatever</b><br>• <i>Whatever you do, don't… · It rewards whoever started with the more extreme number.</i>" + HR +
     "<b>Cifras en una negociación</b><br>• <i>around · roughly · in the region of · a ballpark figure</i>",
  en="<i>Based on…, we're looking at… · well below… · walk me through how you arrived at… · I'm afraid that's not something we can… · Let's see if we can find…</i>" + HR +
     "<i>opening offer · anchor · counter-offer · benchmark · going rate · lowball · split the difference · hold firm</i>" + HR +
     "<i>Whatever you do… · whoever started…</i>" + HR +
     "<i>around · in the region of · a ballpark figure</i>",
 ),
 leitura=dict(
  tit="The power of the first number",
  texto="Few moments in a negotiation attract as much debate as the opening offer. Should a negotiator make the first move or wait for the other side? How ambitious should the first figure be? Research in psychology and economics has shed considerable light on these questions, particularly through the study of anchoring.\n\nAnchoring refers to the tendency of people to rely heavily on the first piece of numerical information they encounter when making judgements. In a famous experiment published in 1974, the psychologists Amos Tversky and Daniel Kahneman showed that people's estimates of a quantity could be influenced by an obviously random number presented beforehand. Subsequent studies have found anchoring effects in many domains, including property valuations, salary negotiations and legal settlements, and among experts as well as novices.\n\nIn negotiation, the first offer often functions as an anchor, shaping the other side's perception of what is reasonable and pulling counter-offers towards it. Several studies have found that the party who makes the first offer tends to achieve a better outcome, particularly when they have good information about the value of what is being negotiated. However, going first carries risks when information is limited: an offer that is too modest may leave value on the table, while one that is unrealistically extreme can damage trust or end the discussion altogether.\n\nFor this reason, advisers commonly recommend opening offers that are ambitious but credible, supported by objective justification such as market data, comparable transactions or independent valuations, often called benchmarks. A justified offer is harder to dismiss and invites discussion of criteria rather than a simple contest of wills.\n\nWhen receiving an extreme first offer, negotiators are advised not to let it anchor their thinking. Strategies include refusing to treat it as a serious starting point, asking the other party to explain the basis for it, introducing alternative benchmarks and, if necessary, making a well-justified counter-offer quickly to establish a competing anchor.\n\nAnother common practice, splitting the difference between two offers, can appear fair but may in fact reward whichever party opened more aggressively. Many negotiation specialists therefore advise caution, recommending that concessions be made gradually, justified and, where possible, exchanged for something in return.",
  perguntas=[
   ["What is anchoring?", "relying heavily on the first number encountered", ["relying heavily on the first number encountered", "refusing to negotiate", "always accepting the last offer"]],
   ["Who published the famous experiment on anchoring in 1974?", "Tversky and Kahneman", ["Tversky and Kahneman", "Fisher and Ury", "Poe and Chekhov"]],
   ["When does going first carry risks?", "when information is limited", ["when information is limited", "when you know the market well", "never"]],
   ["What kind of opening offer do advisers recommend?", "ambitious but credible", ["ambitious but credible", "as low as possible", "random"]],
   ["Why may splitting the difference not be fair?", "It may reward the party who opened more aggressively.", ["It may reward the party who opened more aggressively.", "It is always illegal.", "It takes too long."]],
  ],
  glossario=[["shed light on", "esclarecer", "arrojar luz sobre", "help to explain"], ["novice", "novato", "novato", "a beginner"], ["valuation", "avaliação", "tasación", "an estimate of value"], ["dismiss", "descartar", "descartar", "refuse to consider"], ["contest of wills", "queda de braço", "pulso", "a fight about who is more determined"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um parágrafo (cerca de 150 palavras) descrevendo uma negociação de preço que você fez ou poderia fazer (carro, serviço, aluguel, salário): como você pesquisou o preço de mercado, qual foi a oferta inicial, como respondeu à contraproposta e qual foi o resultado. Use pelo menos oito expressões da lição.",
   es="Escribe un párrafo (unas 150 palabras) describiendo una negociación de precio que hiciste o podrías hacer (coche, servicio, alquiler, sueldo): cómo investigaste el precio de mercado, cuál fue la oferta inicial, cómo respondiste a la contraoferta y cuál fue el resultado. Usa al menos ocho expresiones de la lección.",
   en="Write a paragraph (about 150 words) describing a price negotiation you made or could make (car, service, rent, salary): how you researched the going rate, what the opening offer was, how you responded to the counter-offer and what the result was. Use at least eight expressions from the lesson."),
  min=150, usar=["going rate", "quotes", "benchmark", "opening offer", "counter-offer", "walk me through", "held firm", "split the difference"],
  modelo="When I bought my first car, a five-year-old hatchback, I decided to prepare properly. I spent a week checking online listings to find the going rate for the same model, and I also asked two garages for quotes on the repairs it needed. With that benchmark in mind, I made an opening offer of eight thousand euros, explaining that similar cars were selling for around eight and a half and that the tyres needed replacing. The seller came back with a counter-offer of nine thousand two hundred. Instead of arguing, I asked him to walk me through how he had arrived at that figure. He mentioned a new clutch and full service history, which was useful information. I raised my offer slightly but held firm on the cost of the tyres. When he suggested that we split the difference, I agreed only after he included the winter tyres. We settled at eight thousand six hundred.",
  dicas=dict(pt="When I bought…, I decided to prepare properly · I spent a week checking… to find the going rate…, and I also asked… for quotes… · With that benchmark in mind, I made an opening offer of…, explaining that… · The seller came back with a counter-offer of… · Instead of arguing, I asked him to walk me through… · I raised my offer slightly but held firm on… · When he suggested that we split the difference, I agreed only after… · We settled at…", es="When I bought…, I decided to prepare properly · I spent a week checking… to find the going rate…, and I also asked… for quotes… · With that benchmark in mind, I made an opening offer of…, explaining that… · The seller came back with a counter-offer of… · Instead of arguing, I asked him to walk me through… · I raised my offer slightly but held firm on… · When he suggested that we split the difference, I agreed only after… · We settled at…", en="When I bought…, I decided to prepare properly · I spent a week checking… to find the going rate…, and I also asked… for quotes… · With that benchmark in mind, I made an opening offer of…, explaining that… · The seller came back with a counter-offer of… · Instead of arguing, I asked him to walk me through… · I raised my offer slightly but held firm on… · When he suggested that we split the difference, I agreed only after… · We settled at…"),
 ),
 ex=[
  ["Negotiate with a steel ___.", "supplier", ["supplier", "supporter", "supplement"]],
  ["The first figure acts as an ___.", "anchor", ["anchor", "angle", "ankle"]],
  ["Going first can work in your ___.", "favour", ["favour", "flavour", "fever"]],
  ["Ambitious but ___.", "credible", ["credible", "edible", "incredible"]],
  ["If you ___ them, they may walk away.", "lowball", ["lowball", "lowland", "football"]],
  ["What's the going ___?", "rate", ["rate", "route", "rite"]],
  ["I've looked at three other ___.", "quotes", ["quotes", "quotas", "coats"]],
  ["Nine hundred euros a ___.", "tonne", ["tonne", "tune", "tone"]],
  ["Then you have a ___.", "benchmark", ["benchmark", "bookmark", "birthmark"]],
  ["They come back with a counter-___.", "offer", ["offer", "office", "order"]],
  ["Don't split the ___ too quickly.", "difference", ["difference", "deference", "diffidence"]],
  ["I explained our benchmark and held ___.", "firm", ["firm", "form", "farm"]],
 ],
 ex2=[
  ["Research has ___ light on these questions.", "shed", ["shed", "shad", "shred"]],
  ["Anchoring affects experts and ___.", "novices", ["novices", "notices", "novels"]],
  ["Property ___.", "valuations", ["valuations", "variations", "vacations"]],
  ["A justified offer is harder to ___.", "dismiss", ["dismiss", "dismay", "dismount"]],
  ["A simple contest of ___.", "wills", ["wills", "walls", "wells"]],
  ["The usual price: the going ___.", "rate", ["rate", "race", "rare"]],
  ["Explain each step: walk someone ___.", "through", ["through", "thorough", "throw"]],
  ["An offer in response: a ___.", "counter-offer", ["counter-offer", "counterpart", "countdown"]],
 ],
 falar=[
  ["It's my first negotiation.", "É minha primeira negociação.", "Es mi primera negociación."],
  ["Should I make the first offer or wait for theirs?", "Devo fazer a primeira oferta ou esperar a deles?", "¿Hago yo la primera oferta o espero a la suya?"],
  ["Going first can work in your favour.", "Ir primeiro pode jogar a seu favor.", "Empezar tú puede jugar a tu favor."],
  ["They may think you're not serious.", "Eles podem achar que você não está falando sério.", "Pueden pensar que no vas en serio."],
  ["Based on current market prices, we're looking at around eight hundred and twenty.", "Com base nos preços atuais de mercado, estamos pensando em cerca de oitocentos e vinte.", "Según los precios actuales del mercado, estamos pensando en unos ochocientos veinte."],
  ["Could you walk me through how you arrived at that figure?", "Você poderia me explicar como chegou a esse valor?", "¿Podría explicarme cómo ha llegado a esa cifra?"],
  ["Often there's room to move.", "Muitas vezes há margem para mudar.", "Muchas veces hay margen."],
  ["Whatever you do, don't split the difference too quickly.", "Faça o que fizer, não divida a diferença rápido demais.", "Hagas lo que hagas, no partas la diferencia demasiado pronto."],
  ["I held firm.", "Me mantive firme.", "Me mantuve firme."],
  ["Delivery included.", "Entrega incluída.", "Transporte incluido."],
 ],
 trans=[
  ["neg", "Pau lowballed the supplier.", ["Pau didn't lowball the supplier.", "Pau did not lowball the supplier."]],
  ["perg", "The supplier justified the price.", ["Did the supplier justify the price?"]],
  ["sujeito", "The quote is below the benchmark.", ["The quotes are below the benchmark."], "The quotes"],
  ["corrigir", "Could you walk me over how you arrived at that?", ["Could you walk me through how you arrived at that?"]],
  ["corrigir", "Whatever you do, don't to split the difference.", ["Whatever you do, don't split the difference."]],
  ["corrigir", "The first offer acts like anchor.", ["The first offer acts as an anchor.", "The first offer acts like an anchor."]],
  ["corrigir", "He held firmly his position on.", ["He held firm on his position."]],
  ["completar", "(…os reparos da ponte) …the bridge ___", ["repairs"]],
  ["completar", "(…a gerente do Pau) …Pau's ___", ["manager"]],
  ["completar", "(…o preço final com entrega) …the final price with ___", ["delivery"]],
 ],
))

L.append(dict(
 id=1903, tit="If you…, we could…: trading concessions", pt="Trocar concessões: vocabulário (a concession, to trade, in return, a package deal, to bundle, a sweetener, to meet someone halfway, to give ground, a sticking point, a variable, volume, payment terms, exclusivity, to have room for manoeuvre) e como condicionar concessões (If you could…, we'd be able to… · We could consider… provided that… · On condition that… · What if we… in exchange for…? · I can move on…, but only if…) — a Begoña renegocia com o fornecedor de café", es="Intercambiar concesiones: vocabulario (a concession, to trade, in return, a package deal, to bundle, a sweetener, to meet someone halfway, to give ground, a sticking point, a variable, volume, payment terms, exclusivity, to have room for manoeuvre) y cómo condicionar concesiones (If you could…, we'd be able to… · We could consider… provided that… · On condition that… · What if we… in exchange for…? · I can move on…, but only if…): Begoña renegocia con su proveedor de café", en="Trading concessions: vocabulary (a concession, to trade, in return, a package deal, to bundle, a sweetener, to meet someone halfway, to give ground, a sticking point, a variable, volume, payment terms, exclusivity, to have room for manoeuvre) and how to make conditional concessions (If you could…, we'd be able to… · We could consider… provided that… · On condition that… · What if we… in exchange for…? · I can move on…, but only if…) — Begoña renegotiates with her coffee supplier",
 cenas=[dict(pt="O preço do café", es="El precio del café", en="The price of coffee"), dict(pt="Um pacote", es="Un paquete", en="A package deal")],
 dlg=[
  ["Begoña", "My coffee supplier wants to raise prices by eighteen per cent. If I pass that on to customers, the Espresso Train loses half its regulars.", "Meu fornecedor de café quer aumentar os preços em dezoito por cento. Se eu repassar isso aos clientes, o Espresso Train perde metade dos frequentadores.", "Mi proveedor de café quiere subir los precios un dieciocho por ciento. Si se lo traslado a los clientes, el Espresso Train pierde a la mitad de los habituales."],
  ["Mr Callan", "Never give a concession for free. Every time you give ground, ask for something in return.", "Nunca faça uma concessão de graça. Toda vez que você ceder, peça algo em troca.", "Nunca hagas una concesión gratis. Cada vez que cedas terreno, pide algo a cambio."],
  ["Raj", "Look at all the variables, not just the price: volume, payment terms, delivery frequency, the length of the contract, exclusivity.", "Olhe todas as variáveis, não só o preço: volume, condições de pagamento, frequência de entrega, duração do contrato, exclusividade.", "Fíjate en todas las variables, no solo en el precio: volumen, condiciones de pago, frecuencia de entrega, duración del contrato, exclusividad."],
  ["Begoña", "Well, he's always complaining that I pay late. And he'd love me to stop buying tea from his competitor.", "Bem, ele está sempre reclamando que eu pago atrasado. E adoraria que eu parasse de comprar chá do concorrente dele.", "Bueno, siempre se queja de que pago tarde. Y le encantaría que dejara de comprarle el té a su competidor."],
  ["Lucía", "Then you have room for manoeuvre. Use conditional language: \"If you could keep the increase to eight per cent, we'd be able to pay within fifteen days.\"", "Então você tem margem de manobra. Use linguagem condicional: \"Se vocês pudessem limitar o aumento a oito por cento, poderíamos pagar em quinze dias.\"", "Entonces tienes margen de maniobra. Usa un lenguaje condicional: \"Si pudieran dejar la subida en un ocho por ciento, podríamos pagar en quince días\"."],
  ["Amaia", "And: \"We could consider buying our tea from you as well, provided that the price is competitive.\" That's a package deal: you bundle several things together.", "E: \"Poderíamos considerar comprar o chá de vocês também, desde que o preço seja competitivo.\" Isso é um pacote: você junta várias coisas.", "Y: \"Podríamos plantearnos comprarles también el té, siempre que el precio sea competitivo\". Eso es un paquete: agrupas varias cosas."],
  ["Gorka", "What if he refuses to move on price at all?", "E se ele se recusar a mexer no preço de jeito nenhum?", "¿Y si se niega a moverse en el precio?"],
  ["Mr Callan", "Then that's the sticking point, and you may need to ask for a sweetener: free equipment maintenance, a longer price guarantee, a few kilos of free coffee for events.", "Então esse é o ponto de impasse, e você talvez precise pedir uma compensação: manutenção gratuita do equipamento, uma garantia de preço mais longa, alguns quilos de café grátis para eventos.", "Entonces ese es el punto conflictivo y quizá tengas que pedir algún aliciente: mantenimiento gratuito de la máquina, una garantía de precio más larga, unos kilos de café gratis para eventos."],
 ],
 cena2=[
  ["Begoña", "I did it! Ten per cent instead of eighteen, on condition that I pay within fifteen days and buy his tea.", "Consegui! Dez por cento em vez de dezoito, com a condição de que eu pague em quinze dias e compre o chá dele.", "¡Lo he conseguido! Un diez por ciento en lugar de un dieciocho, a condición de que pague en quince días y le compre el té."],
  ["Pau", "And the sweetener?", "E a compensação?", "¿Y el aliciente?"],
  ["Begoña", "Free maintenance for the espresso machine for two years. That alone saves me four hundred euros a year.", "Manutenção grátis da máquina de espresso por dois anos. Só isso me economiza quatrocentos euros por ano.", "Mantenimiento gratuito de la cafetera durante dos años. Solo con eso me ahorro cuatrocientos euros al año."],
  ["Tomás", "So we met him halfway, and the coffee stays at one euro forty. That's the best news of the year.", "Então fomos até a metade do caminho, e o café continua a um euro e quarenta. É a melhor notícia do ano.", "O sea que nos encontramos a medio camino y el café sigue a un euro cuarenta. Es la mejor noticia del año."],
 ],
 voc=[
  ["raise prices", "aumentar os preços", "subir los precios", "make things more expensive"],
  ["pass on", "repassar", "trasladar", "transfer a cost to someone else"],
  ["regulars", "frequentadores", "clientes habituales", "customers who come often"],
  ["concession", "concessão", "concesión", "something you give up in a negotiation"],
  ["give ground", "ceder terreno", "ceder terreno", "accept a less favourable position"],
  ["in return", "em troca", "a cambio", "as an exchange"],
  ["variable", "variável", "variable", "an element that can change"],
  ["payment terms", "condições de pagamento", "condiciones de pago", "rules about when and how to pay"],
  ["exclusivity", "exclusividade", "exclusividad", "being the only supplier"],
  ["competitor", "concorrente", "competidor", "a rival business"],
  ["room for manoeuvre", "margem de manobra", "margen de maniobra", "freedom to make changes"],
  ["provided that", "desde que", "siempre que", "on condition that"],
  ["package deal", "pacote", "paquete", "an agreement covering several things"],
  ["bundle", "juntar, agrupar", "agrupar", "combine several items"],
  ["sticking point", "ponto de impasse", "punto conflictivo", "an issue that prevents agreement"],
  ["sweetener", "compensação, incentivo", "aliciente", "something extra offered to make a deal attractive"],
 ],
 gram=dict(
  pt="<b>Condicionar concessões</b><br>• <i>If you could keep the increase to 8%, we'd be able to pay within 15 days.</i><br>• <i>We could consider buying your tea, provided that the price is competitive.</i><br>• <i>…on condition that I pay within 15 days. · What if we signed for two years in exchange for…?</i><br>• <i>I can move on delivery, but only if you move on price.</i>" + HR +
     "<b>Vocabulário</b><br>• <i>a concession · give ground · in return · a variable · payment terms · volume · exclusivity · room for manoeuvre · a package deal · bundle · a sticking point · a sweetener · meet someone halfway</i>" + HR +
     "<b>Condicionais conectores</b><br>• <i>if · provided (that) · providing · on condition that · as long as · unless</i>" + HR +
     "<b>Second conditional para soar flexível</b><br>• <i>If you could…, we'd be able to… (mais suave que \"If you can…, we will…\")</i>",
  es="<b>Condicionar concesiones</b><br>• <i>If you could keep the increase to 8%, we'd be able to pay within 15 days.</i><br>• <i>We could consider buying your tea, provided that the price is competitive.</i><br>• <i>…on condition that I pay within 15 days. · What if we signed for two years in exchange for…?</i><br>• <i>I can move on delivery, but only if you move on price.</i>" + HR +
     "<b>Vocabulario</b><br>• <i>a concession · give ground · in return · a variable · payment terms · volume · exclusivity · room for manoeuvre · a package deal · bundle · a sticking point · a sweetener · meet someone halfway</i>" + HR +
     "<b>Conectores condicionales</b><br>• <i>if · provided (that) · providing · on condition that · as long as · unless</i>" + HR +
     "<b>Segundo condicional para sonar flexible</b><br>• <i>If you could…, we'd be able to… (más suave que \"If you can…, we will…\")</i>",
  en="<i>If you could…, we'd be able to… · provided that… · on condition that… · What if we… in exchange for…? · but only if…</i>" + HR +
     "<i>concession · give ground · in return · variables · payment terms · room for manoeuvre · package deal · sticking point · sweetener</i>" + HR +
     "<i>provided · on condition that · as long as · unless</i>" + HR +
     "<i>If you could… we'd…</i>",
 ),
 leitura=dict(
  tit="Never give without getting",
  texto="Concessions, the adjustments parties make to their positions as a negotiation progresses, are an inevitable part of most agreements. How they are made, however, can significantly affect both the outcome and the relationship between the parties. Negotiation research and practitioner advice offer several widely shared principles.\n\nThe first is reciprocity. People tend to feel obliged to respond to a concession with a concession of their own, a social norm observed across many cultures. Skilled negotiators use this tendency deliberately, but they also avoid giving concessions unilaterally, without receiving anything in return. A common rule of thumb is to make every concession conditional: \"If you can do this, we can do that.\" Conditional phrasing protects value and signals that concessions are traded rather than given away.\n\nThe second principle concerns the pattern of concessions. Large, rapid concessions may suggest that a negotiator has a great deal of room left, encouraging the other side to push for more. Concessions that become progressively smaller, by contrast, signal that the negotiator is approaching their limit. Some advisers also recommend justifying each concession, so that it appears principled rather than arbitrary.\n\nThe third principle involves expanding the number of issues under discussion. When negotiation focuses on a single variable, typically price, any gain for one side is a loss for the other, a situation described as distributive or zero-sum. When several variables are considered together, such as quantities, delivery schedules, payment terms, quality standards, warranties, exclusivity and contract length, parties can trade concessions on issues that matter less to them for gains on issues that matter more. Because parties often value issues differently, such packages can create value for both sides, an approach described as integrative.\n\nNegotiators also use sweeteners, additional benefits that cost the giver relatively little but are valued by the receiver, to overcome sticking points. A supplier might offer free maintenance or extended warranties; a buyer might offer a longer commitment or faster payment.\n\nFinally, concessions should be recorded carefully. Misunderstandings about what was agreed, and under what conditions, are a common source of later disputes. Summarising each concession and its conditions during the negotiation, and confirming the overall package in writing, helps ensure that both sides share the same understanding.",
  perguntas=[
   ["What is reciprocity in negotiation?", "the tendency to respond to a concession with a concession", ["the tendency to respond to a concession with a concession", "refusing all concessions", "paying in advance"]],
   ["What does conditional phrasing signal?", "Concessions are traded rather than given away.", ["Concessions are traded rather than given away.", "The negotiator is angry.", "The deal is finished."]],
   ["What do progressively smaller concessions signal?", "The negotiator is approaching their limit.", ["The negotiator is approaching their limit.", "The negotiator has unlimited room.", "The negotiator is lying."]],
   ["What is an integrative approach?", "trading across several issues to create value", ["trading across several issues to create value", "focusing only on price", "refusing to negotiate"]],
   ["Why should concessions be recorded carefully?", "Misunderstandings are a common source of disputes.", ["Misunderstandings are a common source of disputes.", "Lawyers require long documents.", "It makes negotiations slower."]],
  ],
  glossario=[["reciprocity", "reciprocidade", "reciprocidad", "giving something in response"], ["unilaterally", "unilateralmente", "unilateralmente", "by one side only"], ["arbitrary", "arbitrário", "arbitrario", "without a clear reason"], ["zero-sum", "soma zero", "suma cero", "where one side's gain is the other's loss"], ["warranty", "garantia", "garantía", "a promise to repair or replace a product"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva uma mensagem de negociação (cerca de 150 palavras) a um fornecedor, cliente ou proprietário propondo um pacote: diga o que você pode oferecer e sob que condições, usando concessões condicionais e pelo menos uma compensação. Use pelo menos oito expressões da lição.",
   es="Escribe un mensaje de negociación (unas 150 palabras) a un proveedor, cliente o propietario proponiendo un paquete: di qué puedes ofrecer y en qué condiciones, usando concesiones condicionales y al menos un aliciente. Usa al menos ocho expresiones de la lección.",
   en="Write a negotiation message (about 150 words) to a supplier, client or landlord proposing a package: say what you can offer and under what conditions, using conditional concessions and at least one sweetener. Use at least eight expressions from the lesson."),
  min=150, usar=["If you could", "we'd be able to", "provided that", "in return", "payment terms", "package", "on condition that", "sweetener"],
  modelo="Dear Mr Duarte,\n\nThank you for your proposal to increase the price of our printing contract by fifteen per cent from January. We understand that paper and energy costs have risen, and we would like to continue working with you. However, an increase of that size would be difficult for us to absorb, so I would like to suggest a package that might work for both sides.\n\nIf you could limit the increase to seven per cent, we'd be able to commit to a two-year contract instead of renewing annually. We could also improve our payment terms, paying within twenty days rather than forty-five, provided that invoices are sent electronically. In return, we would ask you to include delivery to both of our offices at no extra cost.\n\nFinally, we would be happy to move our brochure printing to your company as well, on condition that your price is competitive. As a small sweetener, we could also mention your company in our annual report.\n\nI look forward to hearing your thoughts.\n\nKind regards,\nPatrícia Nunes",
  dicas=dict(pt="Thank you for your proposal to… · We understand that…, and we would like to continue… · However, …, so I would like to suggest a package… · If you could…, we'd be able to… · We could also improve our payment terms…, provided that… · In return, we would ask you to… · …on condition that… · As a small sweetener, …", es="Thank you for your proposal to… · We understand that…, and we would like to continue… · However, …, so I would like to suggest a package… · If you could…, we'd be able to… · We could also improve our payment terms…, provided that… · In return, we would ask you to… · …on condition that… · As a small sweetener, …", en="Thank you for your proposal to… · We understand that…, and we would like to continue… · However, …, so I would like to suggest a package… · If you could…, we'd be able to… · We could also improve our payment terms…, provided that… · In return, we would ask you to… · …on condition that… · As a small sweetener, …"),
 ),
 ex=[
  ["He wants to ___ prices by eighteen per cent.", "raise", ["raise", "rise", "raze"]],
  ["If I pass that ___ to customers…", "on", ["on", "off", "out"]],
  ["The café loses half its ___.", "regulars", ["regulars", "regulators", "rectangles"]],
  ["Never give a ___ for free.", "concession", ["concession", "confession", "conception"]],
  ["Every time you give ___, ask for something.", "ground", ["ground", "grind", "grounds's"]],
  ["Look at all the ___.", "variables", ["variables", "vegetables", "verbals"]],
  ["Payment ___.", "terms", ["terms", "teams", "turns"]],
  ["Buying tea from his ___.", "competitor", ["competitor", "computer", "competence"]],
  ["You have room for ___.", "manoeuvre", ["manoeuvre", "manure", "maneuvering's"]],
  ["___ that the price is competitive.", "Provided", ["Provided", "Proved", "Provoked"]],
  ["That's the sticking ___.", "point", ["point", "paint", "pint"]],
  ["You may need to ask for a ___.", "sweetener", ["sweetener", "sweater", "sweeper"]],
 ],
 ex2=[
  ["A social norm of ___.", "reciprocity", ["reciprocity", "precocity", "receptivity"]],
  ["Avoid giving concessions ___.", "unilaterally", ["unilaterally", "universally", "unbelievably"]],
  ["Principled rather than ___.", "arbitrary", ["arbitrary", "arbitrator", "itinerary"]],
  ["A ___ situation: one side's gain is the other's loss.", "zero-sum", ["zero-sum", "zero-hour", "net-sum"]],
  ["Extended ___.", "warranties", ["warranties", "warrants's", "varieties"]],
  ["Combine several items: ___.", "bundle", ["bundle", "bungle", "bubble"]],
  ["As an exchange: in ___.", "return", ["return", "retain", "result"]],
  ["Something given up: a ___.", "concession", ["concession", "procession", "succession"]],
 ],
 falar=[
  ["He wants to raise prices by eighteen per cent.", "Ele quer aumentar os preços em dezoito por cento.", "Quiere subir los precios un dieciocho por ciento."],
  ["Never give a concession for free.", "Nunca faça uma concessão de graça.", "Nunca hagas una concesión gratis."],
  ["Ask for something in return.", "Peça algo em troca.", "Pide algo a cambio."],
  ["Look at all the variables, not just the price.", "Olhe todas as variáveis, não só o preço.", "Fíjate en todas las variables, no solo en el precio."],
  ["He's always complaining that I pay late.", "Ele está sempre reclamando que eu pago atrasado.", "Siempre se queja de que pago tarde."],
  ["Then you have room for manoeuvre.", "Então você tem margem de manobra.", "Entonces tienes margen de maniobra."],
  ["That's a package deal.", "Isso é um pacote.", "Eso es un paquete."],
  ["What if he refuses to move on price at all?", "E se ele se recusar a mexer no preço de jeito nenhum?", "¿Y si se niega a moverse en el precio?"],
  ["Ten per cent instead of eighteen.", "Dez por cento em vez de dezoito.", "Un diez por ciento en lugar de un dieciocho."],
  ["That's the best news of the year.", "É a melhor notícia do ano.", "Es la mejor noticia del año."],
 ],
 trans=[
  ["neg", "Begoña gave the concession for free.", ["Begoña didn't give the concession for free.", "Begoña did not give the concession for free."]],
  ["perg", "The supplier agreed to free maintenance.", ["Did the supplier agree to free maintenance?"]],
  ["sujeito", "The concession is conditional.", ["The concessions are conditional."], "The concessions"],
  ["corrigir", "If you can keep the increase low, we'd be able to pay sooner.", ["If you could keep the increase low, we'd be able to pay sooner.", "If you can keep the increase low, we'll be able to pay sooner."]],
  ["corrigir", "Provided the price will be competitive, we'll buy it.", ["Provided the price is competitive, we'll buy it."]],
  ["corrigir", "We met him at half way.", ["We met him halfway."]],
  ["corrigir", "Ask for something in exchange of it.", ["Ask for something in exchange for it.", "Ask for something in return."]],
  ["completar", "(…o fornecedor de café da Begoña) …Begoña's coffee ___", ["supplier"]],
  ["completar", "(…a máquina de espresso) …the espresso ___", ["machine"]],
  ["completar", "(…o preço do café) …the price of ___", ["coffee"]],
 ],
))

L.append(dict(
 id=1904, tit="Stalemate: breaking a deadlock and handling hardball", pt="Impasses e táticas duras: vocabulário (a deadlock, a stalemate, hardball, an ultimatum, a bluff, to call someone's bluff, take it or leave it, good cop/bad cop, a time-out, to reframe, an impasse, to save face, to lose your temper, to de-escalate) e como desbloquear uma negociação sem perder a calma (We seem to have reached an impasse · Let's take a step back · What would it take for you to… · I'm not comfortable with… · Perhaps we could look at this differently) — a aldeia negocia com a empresa de ônibus", es="Bloqueos y tácticas duras: vocabulario (a deadlock, a stalemate, hardball, an ultimatum, a bluff, to call someone's bluff, take it or leave it, good cop/bad cop, a time-out, to reframe, an impasse, to save face, to lose your temper, to de-escalate) y cómo desbloquear una negociación sin perder la calma (We seem to have reached an impasse · Let's take a step back · What would it take for you to… · I'm not comfortable with… · Perhaps we could look at this differently): el pueblo negocia con la empresa de autobuses", en="Deadlock and hardball tactics: vocabulary (a deadlock, a stalemate, hardball, an ultimatum, a bluff, to call someone's bluff, take it or leave it, good cop/bad cop, a time-out, to reframe, an impasse, to save face, to lose your temper, to de-escalate) and how to unblock a negotiation calmly (We seem to have reached an impasse · Let's take a step back · What would it take for you to… · I'm not comfortable with… · Perhaps we could look at this differently) — the village negotiates with the bus company",
 cenas=[dict(pt="O ônibus das sete", es="El autobús de las siete", en="The seven o'clock bus"), dict(pt="Pagar para ver", es="Ver el farol", en="Calling the bluff")],
 dlg=[
  ["Iratxe", "The bus company wants to cancel the early bus to Pamplona. Fifteen people depend on it to get to work. The mayor has asked me to join the negotiation with Amaia.", "A empresa de ônibus quer cancelar o ônibus cedo para Pamplona. Quinze pessoas dependem dele para chegar ao trabalho. O prefeito me pediu para participar da negociação com a Amaia.", "La empresa de autobuses quiere suprimir el autobús temprano a Pamplona. Quince personas dependen de él para ir a trabajar. El alcalde me ha pedido que participe en la negociación con Amaia."],
  ["Amaia", "The first meeting was a stalemate. Their manager said: \"Take it or leave it. Either the council pays for the route, or it disappears in March.\"", "A primeira reunião foi um impasse. O gerente deles disse: \"É pegar ou largar. Ou a prefeitura paga pela linha, ou ela desaparece em março.\"", "La primera reunión fue un punto muerto. Su gerente dijo: \"Lo toman o lo dejan. O el ayuntamiento paga la línea, o desaparece en marzo\"."],
  ["Gorka", "That's hardball. An ultimatum like that is often a bluff. Do they really want to lose the route's other passengers and the regional subsidy?", "Isso é jogo duro. Um ultimato assim muitas vezes é blefe. Eles realmente querem perder os outros passageiros da linha e o subsídio regional?", "Eso es jugar duro. Un ultimátum así a menudo es un farol. ¿De verdad quieren perder al resto de viajeros de la línea y la subvención foral?"],
  ["Mr Callan", "Don't call their bluff too aggressively. If they feel cornered, they can't back down without losing face.", "Não pague para ver o blefe de forma agressiva demais. Se eles se sentirem encurralados, não podem recuar sem perder a reputação.", "No les veas el farol de forma demasiado agresiva. Si se sienten acorralados, no pueden echarse atrás sin quedar mal."],
  ["Lucía", "And they used good cop, bad cop. The manager was rigid, and his assistant kept saying, \"I'm sure we can help you, but he won't agree.\"", "E eles usaram policial bom, policial mau. O gerente era inflexível, e o assistente dele ficava dizendo: \"Tenho certeza de que podemos ajudar, mas ele não vai concordar.\"", "Y usaron lo del poli bueno y el poli malo. El gerente se mostraba inflexible y su ayudante no paraba de decir: \"Seguro que podemos ayudarles, pero él no va a aceptar\"."],
  ["Raj", "Recognise the tactic, name it politely if necessary, and don't respond to it. Focus on interests. What would it take for them to keep the early bus?", "Reconheça a tática, nomeie-a com educação se necessário, e não reaja a ela. Foque nos interesses. O que seria preciso para eles manterem o ônibus cedo?", "Reconoce la táctica, nómbrala con educación si hace falta y no entres al trapo. Céntrate en los intereses. ¿Qué haría falta para que mantuvieran el autobús temprano?"],
  ["Amaia", "In the next meeting, I'll say: \"We seem to have reached an impasse. Let's take a step back and look at the numbers together.\"", "Na próxima reunião, vou dizer: \"Parece que chegamos a um impasse. Vamos dar um passo atrás e olhar os números juntos.\"", "En la próxima reunión diré: \"Parece que hemos llegado a un punto muerto. Demos un paso atrás y miremos juntos los números\"."],
  ["Iratxe", "And if things get heated, ask for a time-out. Nobody negotiates well after losing their temper.", "E se as coisas esquentarem, peça um intervalo. Ninguém negocia bem depois de perder a calma.", "Y si la cosa se calienta, pide un descanso. Nadie negocia bien después de perder los nervios."],
 ],
 cena2=[
  ["Amaia", "Good news. We reframed the problem: not \"who pays\" but \"how to fill the bus\". The library will promote the route, and the factory homes will add passengers.", "Boa notícia. Reformulamos o problema: não \"quem paga\", mas \"como encher o ônibus\". A biblioteca vai promover a linha, e as moradias da fábrica vão trazer passageiros.", "Buenas noticias. Replanteamos el problema: no \"quién paga\", sino \"cómo llenar el autobús\". La biblioteca promocionará la línea y las viviendas de la fábrica sumarán viajeros."],
  ["Iratxe", "The early bus stays for a one-year trial. If it reaches twenty-five passengers a day, it becomes permanent.", "O ônibus cedo fica por um ano de teste. Se chegar a vinte e cinco passageiros por dia, vira permanente.", "El autobús temprano se mantiene un año de prueba. Si llega a veinticinco viajeros diarios, será permanente."],
  ["Mr Callan", "And the manager could tell his boss he'd won a guarantee. Everyone saved face.", "E o gerente pôde dizer ao chefe que conseguiu uma garantia. Todos salvaram a reputação.", "Y el gerente pudo decirle a su jefe que había conseguido una garantía. Todos quedaron bien."],
  ["Gorka", "I'll start taking it on Mondays. For the village.", "Vou começar a pegá-lo às segundas. Pela aldeia.", "Empezaré a cogerlo los lunes. Por el pueblo."],
 ],
 voc=[
  ["cancel", "cancelar", "suprimir, cancelar", "stop something planned"],
  ["stalemate", "impasse", "punto muerto", "a situation where no progress is possible"],
  ["take it or leave it", "é pegar ou largar", "lo toman o lo dejan", "accept this offer or nothing"],
  ["hardball", "jogo duro", "juego duro", "tough, aggressive negotiation"],
  ["ultimatum", "ultimato", "ultimátum", "a final demand with a threat"],
  ["bluff", "blefe", "farol", "pretending you will do something you won't"],
  ["subsidy", "subsídio", "subvención", "money given by a government"],
  ["call someone's bluff", "pagar para ver", "verle el farol a alguien", "challenge someone to do what they threaten"],
  ["cornered", "encurralado", "acorralado", "in a position with no escape"],
  ["back down", "recuar", "echarse atrás", "withdraw from a position"],
  ["lose face", "perder a reputação", "quedar mal", "be embarrassed publicly"],
  ["good cop, bad cop", "policial bom, policial mau", "poli bueno, poli malo", "a tactic using one friendly and one tough negotiator"],
  ["impasse", "impasse", "punto muerto", "a deadlock"],
  ["time-out", "intervalo", "descanso", "a short break"],
  ["lose your temper", "perder a calma", "perder los nervios", "become angry"],
  ["reframe", "reformular", "replantear", "look at a problem in a new way"],
 ],
 gram=dict(
  pt="<b>Desbloquear uma negociação</b><br>• <i>We seem to have reached an impasse. · Let's take a step back.</i><br>• <i>What would it take for you to keep the early bus?</i><br>• <i>I'm not comfortable with ultimatums. · Perhaps we could look at this differently.</i><br>• <i>Shall we take a short time-out?</i>" + HR +
     "<b>Táticas duras e como responder</b><br>• <i>take it or leave it · an ultimatum · a bluff · good cop, bad cop · hardball</i><br>• responder: reconhecer a tática, nomeá-la com educação, voltar aos interesses, permitir que o outro <i>save face</i>" + HR +
     "<b>What would it take for… to…?</b><br>• <i>What would it take for you to agree?</i>" + HR +
     "<b>seem to have + particípio</b><br>• <i>We seem to have reached an impasse.</i>",
  es="<b>Desbloquear una negociación</b><br>• <i>We seem to have reached an impasse. · Let's take a step back.</i><br>• <i>What would it take for you to keep the early bus?</i><br>• <i>I'm not comfortable with ultimatums. · Perhaps we could look at this differently.</i><br>• <i>Shall we take a short time-out?</i>" + HR +
     "<b>Tácticas duras y cómo responder</b><br>• <i>take it or leave it · an ultimatum · a bluff · good cop, bad cop · hardball</i><br>• responder: reconocer la táctica, nombrarla con educación, volver a los intereses, dejar que el otro <i>save face</i>" + HR +
     "<b>What would it take for… to…?</b><br>• <i>What would it take for you to agree?</i>" + HR +
     "<b>seem to have + participio</b><br>• <i>We seem to have reached an impasse.</i>",
  en="<i>We seem to have reached an impasse · Let's take a step back · What would it take for you to…? · I'm not comfortable with… · look at this differently</i>" + HR +
     "<i>take it or leave it · ultimatum · bluff · good cop, bad cop · save face</i>" + HR +
     "<i>What would it take for you to agree?</i>" + HR +
     "<i>seem to have reached…</i>",
 ),
 leitura=dict(
  tit="When talks get tough",
  texto="Not all negotiations proceed smoothly. Parties may reach a deadlock, in which neither side is willing to move, or encounter tactics designed to pressure them into concessions. Understanding these situations, and the options available for responding to them, is an important part of negotiation skill.\n\nHardball tactics take many forms. An ultimatum, often expressed as \"take it or leave it\", presents a single offer as final. Extreme opening demands aim to anchor the discussion. The \"good cop, bad cop\" routine pairs a tough negotiator with a sympathetic one, encouraging the other side to make concessions to the apparently friendlier partner. Other tactics include artificial deadlines, claims of limited authority (\"I'd love to agree, but my boss won't allow it\"), personal attacks, deliberate delays and the last-minute introduction of new demands, sometimes called \"nibbling\".\n\nAdvisers generally recommend recognising such tactics without being drawn into them. Simply identifying a tactic, politely and without accusation, can reduce its effectiveness. Returning the discussion to interests, objective criteria and alternatives helps shift the focus away from pressure. Negotiators with a strong BATNA are less vulnerable, since they can walk away if necessary. Testing an ultimatum, sometimes described as calling someone's bluff, can be effective but is risky, particularly if the other side feels unable to retreat without humiliation.\n\nThe concept of face, a person's public image and sense of dignity, is important here. People who feel that backing down would make them look weak may resist even reasonable proposals. Skilled negotiators therefore look for ways to let the other side save face: presenting agreements as mutual gains, attributing changes to new information, allowing the other party to claim credit or framing concessions as exceptions rather than precedents.\n\nWhen talks reach an impasse, several techniques may help. Taking a break can reduce tension and allow both sides to consult and reflect. Reframing the problem, describing it in new terms that emphasise shared interests, can open up new possibilities. Breaking a large issue into smaller parts, agreeing on less contentious points first, introducing new variables, proposing a trial period or involving a neutral third party, such as a mediator, are other common approaches.\n\nAbove all, many experienced negotiators stress the importance of emotional control. Losing one's temper rarely improves an outcome, while a calm, firm and respectful approach tends to preserve both one's position and the possibility of a future relationship.",
  perguntas=[
   ["What is nibbling?", "introducing new demands at the last minute", ["introducing new demands at the last minute", "eating during meetings", "making a first offer"]],
   ["How can identifying a tactic help?", "It can reduce its effectiveness.", ["It can reduce its effectiveness.", "It always ends the negotiation.", "It makes the tactic stronger."]],
   ["Why are negotiators with a strong BATNA less vulnerable?", "They can walk away if necessary.", ["They can walk away if necessary.", "They never make offers.", "They have more time."]],
   ["What does letting the other side save face mean?", "helping them avoid humiliation", ["helping them avoid humiliation", "making them pay more", "ignoring their feelings"]],
   ["Which technique for an impasse is mentioned?", "proposing a trial period", ["proposing a trial period", "losing your temper", "issuing an ultimatum"]],
  ],
  glossario=[["routine", "encenação, número", "número, rutina", "a fixed series of actions"], ["nibbling", "pedidos de última hora", "pedir más al final", "asking for small extra concessions at the end"], ["retreat", "recuar", "retirarse", "move back from a position"], ["precedent", "precedente", "precedente", "an action used as an example for the future"], ["contentious", "polêmico", "polémico", "likely to cause disagreement"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um parágrafo (cerca de 150 palavras) sobre uma negociação difícil (real ou imaginada) que chegou a um impasse: que tática dura o outro lado usou, como você reagiu sem perder a calma e como o impasse foi resolvido. Use pelo menos oito expressões da lição.",
   es="Escribe un párrafo (unas 150 palabras) sobre una negociación difícil (real o imaginaria) que llegó a un punto muerto: qué táctica dura usó la otra parte, cómo reaccionaste sin perder la calma y cómo se resolvió. Usa al menos ocho expresiones de la lección.",
   en="Write a paragraph (about 150 words) about a difficult negotiation (real or imagined) that reached a deadlock: what hardball tactic the other side used, how you reacted without losing your temper and how the impasse was resolved. Use at least eight expressions from the lesson."),
  min=150, usar=["stalemate", "take it or leave it", "ultimatum", "bluff", "reached an impasse", "take a step back", "What would it take", "save face"],
  modelo="Last year, our small design studio was negotiating the renewal of a contract with a large retail client. After three meetings, we were in a stalemate: they wanted a thirty per cent discount, and we couldn't go below ten. In the fourth meeting, their procurement manager announced, \"Take it or leave it: thirty per cent, or we move to another agency next month.\" My colleague wanted to walk out, but I suspected the ultimatum was partly a bluff, since changing agencies in the middle of their spring campaign would be expensive and risky for them. Instead of reacting, I said calmly, \"It seems we've reached an impasse. Let's take a step back. What would it take for you to keep working with us at a fair price?\" It turned out that their real problem was a budget cut in one department. We offered a smaller package for that department only, which allowed the manager to save face and report a saving to his director.",
  dicas=dict(pt="Last year, … was negotiating… · After three meetings, we were in a stalemate: … · In the fourth meeting, … announced, \"Take it or leave it: …\" · …but I suspected the ultimatum was partly a bluff, since… · Instead of reacting, I said calmly, \"It seems we've reached an impasse. Let's take a step back. What would it take for you to…?\" · It turned out that… · …which allowed the manager to save face…", es="Last year, … was negotiating… · After three meetings, we were in a stalemate: … · In the fourth meeting, … announced, \"Take it or leave it: …\" · …but I suspected the ultimatum was partly a bluff, since… · Instead of reacting, I said calmly, \"It seems we've reached an impasse. Let's take a step back. What would it take for you to…?\" · It turned out that… · …which allowed the manager to save face…", en="Last year, … was negotiating… · After three meetings, we were in a stalemate: … · In the fourth meeting, … announced, \"Take it or leave it: …\" · …but I suspected the ultimatum was partly a bluff, since… · Instead of reacting, I said calmly, \"It seems we've reached an impasse. Let's take a step back. What would it take for you to…?\" · It turned out that… · …which allowed the manager to save face…"),
 ),
 ex=[
  ["The company wants to ___ the early bus.", "cancel", ["cancel", "cancer", "chancel"]],
  ["The first meeting was a ___.", "stalemate", ["stalemate", "statement", "stalemate's"]],
  ["Take it or ___ it.", "leave", ["leave", "live", "lift"]],
  ["That's ___.", "hardball", ["hardball", "hardware", "handball"]],
  ["An ___ like that is often a bluff.", "ultimatum", ["ultimatum", "ultimate", "optimum"]],
  ["They don't want to lose the regional ___.", "subsidy", ["subsidy", "subsidiary", "subside"]],
  ["Don't call their ___ too aggressively.", "bluff", ["bluff", "blush", "buff"]],
  ["If they feel ___, they can't back down.", "cornered", ["cornered", "concerned", "covered"]],
  ["They can't back down without losing ___.", "face", ["face", "fake", "fact"]],
  ["We seem to have reached an ___.", "impasse", ["impasse", "impulse", "impose"]],
  ["Ask for a time-___.", "out", ["out", "off", "up"]],
  ["Nobody negotiates well after losing their ___.", "temper", ["temper", "tempo", "temple"]],
 ],
 ex2=[
  ["The good cop, bad cop ___.", "routine", ["routine", "route", "routing"]],
  ["Last-minute demands, or ___.", "nibbling", ["nibbling", "nibbing", "bubbling"]],
  ["Unable to ___ without humiliation.", "retreat", ["retreat", "retract's", "retrieve"]],
  ["Exceptions rather than ___.", "precedents", ["precedents", "presidents", "precedence's"]],
  ["Agree on less ___ points first.", "contentious", ["contentious", "contented", "conscientious"]],
  ["Look at a problem in a new way: ___.", "reframe", ["reframe", "refrain", "reform"]],
  ["Withdraw from a position: back ___.", "down", ["down", "up", "off"]],
  ["A final demand with a threat: an ___.", "ultimatum", ["ultimatum", "ultimatums's", "umbrella"]],
 ],
 falar=[
  ["Fifteen people depend on it to get to work.", "Quinze pessoas dependem dele para chegar ao trabalho.", "Quince personas dependen de él para ir a trabajar."],
  ["Take it or leave it.", "É pegar ou largar.", "Lo toman o lo dejan."],
  ["That's hardball.", "Isso é jogo duro.", "Eso es jugar duro."],
  ["An ultimatum like that is often a bluff.", "Um ultimato assim muitas vezes é blefe.", "Un ultimátum así a menudo es un farol."],
  ["They can't back down without losing face.", "Não podem recuar sem perder a reputação.", "No pueden echarse atrás sin quedar mal."],
  ["What would it take for them to keep the early bus?", "O que seria preciso para eles manterem o ônibus cedo?", "¿Qué haría falta para que mantuvieran el autobús temprano?"],
  ["We seem to have reached an impasse.", "Parece que chegamos a um impasse.", "Parece que hemos llegado a un punto muerto."],
  ["Let's take a step back and look at the numbers together.", "Vamos dar um passo atrás e olhar os números juntos.", "Demos un paso atrás y miremos juntos los números."],
  ["Everyone saved face.", "Todos salvaram a reputação.", "Todos quedaron bien."],
  ["I'll start taking it on Mondays.", "Vou começar a pegá-lo às segundas.", "Empezaré a cogerlo los lunes."],
 ],
 trans=[
  ["neg", "The bus company backed down immediately.", ["The bus company didn't back down immediately.", "The bus company did not back down immediately."]],
  ["perg", "The ultimatum was a bluff.", ["Was the ultimatum a bluff?"]],
  ["sujeito", "The passenger depends on the early bus.", ["The passengers depend on the early bus."], "The passengers"],
  ["corrigir", "What would it take you for agreeing?", ["What would it take for you to agree?"]],
  ["corrigir", "We seem to reach an impasse yesterday.", ["We seem to have reached an impasse."]],
  ["corrigir", "They can't back up without losing face.", ["They can't back down without losing face."]],
  ["corrigir", "Nobody negotiates well after lose their temper.", ["Nobody negotiates well after losing their temper."]],
  ["completar", "(…o ônibus das sete para Pamplona) …the seven o'clock bus to ___", ["Pamplona"]],
  ["completar", "(…o gerente da empresa de ônibus) …the bus company's ___", ["manager"]],
  ["completar", "(…o ano de teste) …the one-year ___", ["trial"]],
 ],
))

L.append(dict(
 id=1905, tit="Same table, different rules: negotiating across cultures", pt="Negociar entre culturas: vocabulário (high-context, low-context, direct, indirect, relationship-based, task-based, small talk, rapport, hierarchy, consensus, a decision-maker, silence, to lose face, to build trust, punctuality, a cultural blind spot) e como falar de diferenças sem estereótipos (In my experience… · People there tend to… · It's easy to misread… as… · Of course, individuals vary · It pays to…) — o grupo compartilha experiências de negociação internacional", es="Negociar entre culturas: vocabulario (high-context, low-context, direct, indirect, relationship-based, task-based, small talk, rapport, hierarchy, consensus, a decision-maker, silence, to lose face, to build trust, punctuality, a cultural blind spot) y cómo hablar de diferencias sin estereotipos (In my experience… · People there tend to… · It's easy to misread… as… · Of course, individuals vary · It pays to…): el grupo comparte experiencias de negociación internacional", en="Negotiating across cultures: vocabulary (high-context, low-context, direct, indirect, relationship-based, task-based, small talk, rapport, hierarchy, consensus, a decision-maker, silence, to lose face, to build trust, punctuality, a cultural blind spot) and how to discuss differences without stereotypes (In my experience… · People there tend to… · It's easy to misread… as… · Of course, individuals vary · It pays to…) — the group shares experiences of international negotiation",
 cenas=[dict(pt="Silêncios", es="Silencios", en="Silences"), dict(pt="Pontos cegos", es="Puntos ciegos", en="Blind spots")],
 dlg=[
  ["Lucía", "When I interpreted for a Spanish company negotiating in Japan, the Spanish team kept filling every silence. The Japanese team saw silence as time to think; the Spanish saw it as a problem.", "Quando fui intérprete de uma empresa espanhola negociando no Japão, a equipe espanhola enchia todo silêncio. A equipe japonesa via o silêncio como tempo para pensar; os espanhóis o viam como um problema.", "Cuando hice de intérprete para una empresa española que negociaba en Japón, el equipo español llenaba todos los silencios. El equipo japonés veía el silencio como tiempo para pensar; los españoles, como un problema."],
  ["Mr Callan", "It's easy to misread silence as disagreement, or politeness as acceptance. A Japanese \"we will consider it\" may mean something quite different from a Spanish \"lo estudiaremos\".", "É fácil interpretar mal o silêncio como discordância, ou a cortesia como aceitação. Um \"vamos considerar\" japonês pode significar algo bem diferente de um \"lo estudiaremos\" espanhol.", "Es fácil interpretar el silencio como desacuerdo, o la cortesía como aceptación. Un \"lo consideraremos\" japonés puede significar algo muy distinto de un \"lo estudiaremos\" español."],
  ["Tomás", "In Brazil, negotiations are often relationship-based. You need rapport first: coffee, small talk about football and family. Jump straight to the contract and people may find you cold.", "No Brasil, as negociações muitas vezes são baseadas em relacionamento. Primeiro você precisa de afinidade: café, conversa sobre futebol e família. Vá direto ao contrato e as pessoas podem achar você frio.", "En Brasil, las negociaciones suelen basarse en la relación. Primero hay que crear sintonía: un café, charla sobre fútbol y familia. Si vas directo al contrato, pueden pensar que eres frío."],
  ["Raj", "With my Irish colleagues, it's more relaxed than with the Germans I worked with in Munich. The Germans wanted a detailed agenda and data before any meeting. Very task-based, very punctual.", "Com meus colegas irlandeses, é mais descontraído do que com os alemães com quem trabalhei em Munique. Os alemães queriam uma pauta detalhada e dados antes de qualquer reunião. Muito focados na tarefa, muito pontuais.", "Con mis compañeros irlandeses es más relajado que con los alemanes con los que trabajé en Múnich. Los alemanes querían un orden del día detallado y datos antes de cualquier reunión. Muy centrados en la tarea, muy puntuales."],
  ["Amaia", "Careful, though. Of course, individuals vary enormously. Not every German is task-based, and not every Brazilian wants to talk about football first.", "Mas cuidado. Claro, as pessoas variam enormemente. Nem todo alemão é focado na tarefa, e nem todo brasileiro quer falar de futebol primeiro.", "Cuidado, eso sí. Por supuesto, cada persona es un mundo. No todos los alemanes se centran en la tarea, ni todos los brasileños quieren hablar primero de fútbol."],
  ["Lucía", "Exactly. Cultural patterns are tendencies, not rules. In my experience, the biggest differences are often between companies, generations or professions.", "Exatamente. Padrões culturais são tendências, não regras. Pela minha experiência, as maiores diferenças muitas vezes são entre empresas, gerações ou profissões.", "Exacto. Los patrones culturales son tendencias, no reglas. Por mi experiencia, las mayores diferencias suelen darse entre empresas, generaciones o profesiones."],
  ["Gorka", "And hierarchy matters. Sometimes the person talking isn't the decision-maker. In some organisations, decisions are made by consensus after the meeting.", "E a hierarquia importa. Às vezes quem fala não é quem decide. Em algumas organizações, as decisões são tomadas por consenso depois da reunião.", "Y la jerarquía importa. A veces quien habla no es quien decide. En algunas organizaciones, las decisiones se toman por consenso después de la reunión."],
  ["Mr Callan", "It pays to do your homework: who decides, how direct people are, how long things usually take. And to ask a trusted local contact when in doubt.", "Vale a pena fazer a lição de casa: quem decide, quão diretas as pessoas são, quanto tempo as coisas costumam levar. E perguntar a um contato local de confiança na dúvida.", "Merece la pena prepararse bien: quién decide, cuán directa es la gente, cuánto suelen tardar las cosas. Y preguntar a un contacto local de confianza en caso de duda."],
 ],
 cena2=[
  ["Pau", "What about us here in Spain? What would a foreigner misread?", "E nós aqui na Espanha? O que um estrangeiro interpretaria mal?", "¿Y nosotros aquí en España? ¿Qué malinterpretaría un extranjero?"],
  ["Raj", "Interrupting. In my first meetings here, I thought people were being rude. Then I realised that overlapping conversation often shows engagement, not disrespect.", "As interrupções. Nas minhas primeiras reuniões aqui, achei que as pessoas estavam sendo grosseiras. Depois percebi que falar ao mesmo tempo muitas vezes mostra envolvimento, não desrespeito.", "Las interrupciones. En mis primeras reuniones aquí pensaba que la gente era maleducada. Luego me di cuenta de que hablar a la vez a menudo demuestra implicación, no falta de respeto."],
  ["Iratxe", "We all have cultural blind spots. The trick is to notice our own before judging others.", "Todos temos pontos cegos culturais. O segredo é perceber os nossos antes de julgar os outros.", "Todos tenemos puntos ciegos culturales. El truco es detectar los nuestros antes de juzgar a los demás."],
  ["Gorka", "My blind spot is lunch. In a negotiation, I can't think after two o'clock without eating.", "Meu ponto cego é o almoço. Numa negociação, não consigo pensar depois das duas sem comer.", "Mi punto ciego es la comida. En una negociación, a partir de las dos no puedo pensar sin comer."],
 ],
 voc=[
  ["interpret", "interpretar, ser intérprete", "hacer de intérprete", "translate spoken language"],
  ["misread", "interpretar mal", "malinterpretar", "understand wrongly"],
  ["disagreement", "discordância", "desacuerdo", "a difference of opinion"],
  ["acceptance", "aceitação", "aceptación", "agreement to something"],
  ["relationship-based", "baseado em relacionamento", "basado en la relación", "depending on personal connections"],
  ["rapport", "afinidade, sintonia", "sintonía", "a friendly understanding between people"],
  ["small talk", "conversa informal", "charla trivial", "light conversation about everyday topics"],
  ["agenda", "pauta", "orden del día", "a list of topics for a meeting"],
  ["task-based", "focado na tarefa", "centrado en la tarea", "focused on the work rather than relationships"],
  ["punctual", "pontual", "puntual", "arriving on time"],
  ["tendency", "tendência", "tendencia", "a likely way of behaving"],
  ["hierarchy", "hierarquia", "jerarquía", "a system of levels of authority"],
  ["decision-maker", "quem decide", "quien toma las decisiones", "the person with authority to decide"],
  ["consensus", "consenso", "consenso", "general agreement"],
  ["engagement", "envolvimento", "implicación", "active interest and participation"],
  ["blind spot", "ponto cego", "punto ciego", "something you don't notice about yourself"],
 ],
 gram=dict(
  pt="<b>Falar de diferenças culturais com cuidado</b><br>• <i>In my experience, … · People there tend to… · It's easy to misread silence as disagreement.</i><br>• <i>Of course, individuals vary enormously. · Cultural patterns are tendencies, not rules.</i><br>• <i>It pays to do your homework.</i>" + HR +
     "<b>Vocabulário</b><br>• <i>high-context × low-context · direct × indirect · relationship-based × task-based · small talk · rapport · hierarchy · consensus · a decision-maker · punctuality · a blind spot</i>" + HR +
     "<b>misread / see / regard… as…</b><br>• <i>They saw silence as time to think. · It's easy to misread politeness as acceptance.</i>" + HR +
     "<b>Evitar generalizações absolutas</b><br>• <i>all Germans… → many German companies I've worked with… · Brazilians always… → in my experience, people in Brazil often…</i>",
  es="<b>Hablar de diferencias culturales con cuidado</b><br>• <i>In my experience, … · People there tend to… · It's easy to misread silence as disagreement.</i><br>• <i>Of course, individuals vary enormously. · Cultural patterns are tendencies, not rules.</i><br>• <i>It pays to do your homework.</i>" + HR +
     "<b>Vocabulario</b><br>• <i>high-context × low-context · direct × indirect · relationship-based × task-based · small talk · rapport · hierarchy · consensus · a decision-maker · punctuality · a blind spot</i>" + HR +
     "<b>misread / see / regard… as…</b><br>• <i>They saw silence as time to think. · It's easy to misread politeness as acceptance.</i>" + HR +
     "<b>Evitar generalizaciones absolutas</b><br>• <i>all Germans… → many German companies I've worked with… · Brazilians always… → in my experience, people in Brazil often…</i>",
  en="<i>In my experience… · People there tend to… · It's easy to misread… as… · individuals vary · It pays to…</i>" + HR +
     "<i>high-/low-context · relationship-/task-based · rapport · hierarchy · consensus · decision-maker · blind spot</i>" + HR +
     "<i>misread silence as disagreement</i>" + HR +
     "Avoid absolute generalisations",
 ),
 leitura=dict(
  tit="Culture at the negotiating table",
  texto="As business, diplomacy and academic collaboration become increasingly international, negotiators frequently find themselves working with counterparts from different cultural backgrounds. Researchers in intercultural communication have proposed various frameworks to describe cultural differences that may affect negotiation, while also cautioning against applying them too rigidly.\n\nOne influential distinction, developed by the anthropologist Edward T. Hall, contrasts high-context and low-context communication. In high-context communication, much of the meaning is conveyed implicitly, through shared understanding, relationships, tone and non-verbal cues; in low-context communication, meaning is expressed more explicitly in words. A negotiator from a low-context background may interpret indirect responses as evasive, while one from a high-context background may experience very direct statements as blunt or even rude.\n\nOther dimensions frequently discussed include attitudes to time, ranging from strict scheduling and punctuality to more flexible approaches; the relative importance of building relationships before discussing business; attitudes to hierarchy and the role of senior figures in decision-making; and preferences for individual versus collective decisions. In some organisations, the people at the table have authority to commit; in others, agreements must be approved by colleagues or superiors after consensus-building processes that may take considerable time.\n\nSilence and conversational turn-taking also vary. In some contexts, pauses are comfortable and signal reflection; in others, they create pressure to speak. Overlapping speech may signal enthusiasm in one setting and disrespect in another. Similarly, expressions of agreement such as \"yes\" may indicate understanding rather than acceptance.\n\nScholars increasingly emphasise the limits of such generalisations. National cultures are internally diverse, shaped by region, generation, profession, organisational culture and individual personality. Experienced international negotiators may adapt their style to their counterparts, and globalisation has produced shared professional norms in many industries. Treating cultural frameworks as fixed rules risks stereotyping and may lead negotiators to overlook the particular individuals in front of them.\n\nPractical advice therefore tends to combine preparation with openness: learning about general tendencies and local practices, identifying decision-makers and processes, building trust, checking understanding frequently, asking clarifying questions and remaining aware of one's own cultural assumptions, which are often the most difficult to see.",
  perguntas=[
   ["Who developed the distinction between high-context and low-context communication?", "Edward T. Hall", ["Edward T. Hall", "Roger Fisher", "Daniel Kahneman"]],
   ["How is meaning conveyed in high-context communication?", "implicitly, through shared understanding and cues", ["implicitly, through shared understanding and cues", "only in written contracts", "through long explicit speeches"]],
   ["What may \"yes\" indicate in some contexts?", "understanding rather than acceptance", ["understanding rather than acceptance", "a final agreement always", "anger"]],
   ["Why do scholars emphasise the limits of generalisations?", "National cultures are internally diverse.", ["National cultures are internally diverse.", "Culture has no effect on negotiation.", "All countries negotiate identically."]],
   ["Which assumptions are often the most difficult to see?", "one's own cultural assumptions", ["one's own cultural assumptions", "the other side's prices", "the meeting agenda"]],
  ],
  glossario=[["counterpart", "contraparte", "homólogo", "a person in an equivalent role on the other side"], ["implicitly", "implicitamente", "implícitamente", "without being stated directly"], ["evasive", "evasivo", "evasivo", "avoiding a direct answer"], ["blunt", "direto, brusco", "brusco", "very direct and not polite"], ["turn-taking", "alternância de turnos", "turnos de palabra", "the way speakers take turns"]],
 ),
 escrita=dict(
  tarefa=dict(
   pt="Escreva um parágrafo (cerca de 150 palavras) sobre uma diferença cultural que você observou no trabalho, nos estudos ou em viagens (silêncio, pontualidade, franqueza, hierarquia, conversa informal), explicando como ela pode ser mal interpretada e evitando estereótipos. Use pelo menos oito expressões da lição.",
   es="Escribe un párrafo (unas 150 palabras) sobre una diferencia cultural que hayas observado en el trabajo, los estudios o los viajes (silencio, puntualidad, franqueza, jerarquía, charla trivial), explicando cómo puede malinterpretarse y evitando estereotipos. Usa al menos ocho expresiones de la lección.",
   en="Write a paragraph (about 150 words) about a cultural difference you have observed at work, in your studies or when travelling (silence, punctuality, directness, hierarchy, small talk), explaining how it can be misread and avoiding stereotypes. Use at least eight expressions from the lesson."),
  min=150, usar=["In my experience", "tend to", "small talk", "rapport", "It's easy to misread", "individuals vary", "decision-maker", "blind spot"],
  modelo="When I started working with a team in the Netherlands, I was surprised by how quickly meetings got down to business. In my experience in Brazil, people tend to spend the first ten minutes on small talk, building rapport before discussing any figures. My Dutch colleagues, by contrast, usually opened the laptop and went straight to the agenda. At first I found them a little cold, and they probably found me slow. It's easy to misread directness as rudeness, or friendliness as a lack of focus, when both are simply different ways of showing respect. Of course, individuals vary: one of my Dutch colleagues loved to chat about cycling, and some Brazilian managers are extremely brief. I also learnt that the most senior person in the room was not always the decision-maker; the team decided together. That experience made me aware of my own blind spot: I had assumed that my way of building trust was the natural one.",
  dicas=dict(pt="When I started working with…, I was surprised by… · In my experience in…, people tend to spend… on small talk, building rapport before… · My… colleagues, by contrast, … · At first I found them…, and they probably found me… · It's easy to misread… as…, or… as…, when… · Of course, individuals vary: … · I also learnt that… was not always the decision-maker… · That experience made me aware of my own blind spot: …", es="When I started working with…, I was surprised by… · In my experience in…, people tend to spend… on small talk, building rapport before… · My… colleagues, by contrast, … · At first I found them…, and they probably found me… · It's easy to misread… as…, or… as…, when… · Of course, individuals vary: … · I also learnt that… was not always the decision-maker… · That experience made me aware of my own blind spot: …", en="When I started working with…, I was surprised by… · In my experience in…, people tend to spend… on small talk, building rapport before… · My… colleagues, by contrast, … · At first I found them…, and they probably found me… · It's easy to misread… as…, or… as…, when… · Of course, individuals vary: … · I also learnt that… was not always the decision-maker… · That experience made me aware of my own blind spot: …"),
 ),
 ex=[
  ["When I ___ for a Spanish company in Japan…", "interpreted", ["interpreted", "interrupted", "intercepted"]],
  ["It's easy to ___ silence as disagreement.", "misread", ["misread", "mislead", "misled"]],
  ["Or politeness as ___.", "acceptance", ["acceptance", "acceptable", "accent"]],
  ["Negotiations are often ___-based.", "relationship", ["relationship", "relation", "related"]],
  ["You need ___ first.", "rapport", ["rapport", "report", "repast"]],
  ["Small ___ about football and family.", "talk", ["talk", "walk", "tale"]],
  ["The Germans wanted a detailed ___.", "agenda", ["agenda", "legend", "addenda"]],
  ["Very ___-based, very punctual.", "task", ["task", "mask", "tusk"]],
  ["Cultural patterns are ___, not rules.", "tendencies", ["tendencies", "tenancies", "tenderness"]],
  ["And ___ matters.", "hierarchy", ["hierarchy", "heresy", "hairy"]],
  ["Decisions are made by ___.", "consensus", ["consensus", "census", "consent"]],
  ["We all have cultural blind ___.", "spots", ["spots", "slots", "shots"]],
 ],
 ex2=[
  ["Negotiators meet ___ from different backgrounds.", "counterparts", ["counterparts", "counterfeits", "countertops"]],
  ["Meaning is conveyed ___.", "implicitly", ["implicitly", "impolitely", "impulsively"]],
  ["Indirect responses may seem ___.", "evasive", ["evasive", "invasive", "pervasive"]],
  ["Very direct statements may seem ___.", "blunt", ["blunt", "brunt", "blend"]],
  ["Conversational ___ varies.", "turn-taking", ["turn-taking", "turnover", "undertaking"]],
  ["The person with authority: the decision-___.", "maker", ["maker", "taker", "breaker"]],
  ["Understand wrongly: ___.", "misread", ["misread", "mislay", "misreal"]],
  ["Arriving on time: ___.", "punctual", ["punctual", "punctured", "practical"]],
 ],
 falar=[
  ["The Spanish team kept filling every silence.", "A equipe espanhola enchia todo silêncio.", "El equipo español llenaba todos los silencios."],
  ["It's easy to misread silence as disagreement.", "É fácil interpretar mal o silêncio como discordância.", "Es fácil interpretar el silencio como desacuerdo."],
  ["You need rapport first.", "Primeiro você precisa de afinidade.", "Primero hay que crear sintonía."],
  ["People may find you cold.", "As pessoas podem achar você frio.", "Pueden pensar que eres frío."],
  ["Of course, individuals vary enormously.", "Claro, as pessoas variam enormemente.", "Por supuesto, cada persona es un mundo."],
  ["Cultural patterns are tendencies, not rules.", "Padrões culturais são tendências, não regras.", "Los patrones culturales son tendencias, no reglas."],
  ["Sometimes the person talking isn't the decision-maker.", "Às vezes quem fala não é quem decide.", "A veces quien habla no es quien decide."],
  ["It pays to do your homework.", "Vale a pena fazer a lição de casa.", "Merece la pena prepararse bien."],
  ["We all have cultural blind spots.", "Todos temos pontos cegos culturais.", "Todos tenemos puntos ciegos culturales."],
  ["I can't think after two o'clock without eating.", "Não consigo pensar depois das duas sem comer.", "A partir de las dos no puedo pensar sin comer."],
 ],
 trans=[
  ["neg", "Every German is task-based.", ["Not every German is task-based."]],
  ["perg", "The person talking is the decision-maker.", ["Is the person talking the decision-maker?"]],
  ["sujeito", "The culture has blind spots.", ["The cultures have blind spots."], "The cultures"],
  ["corrigir", "It's easy to misread silence like disagreement.", ["It's easy to misread silence as disagreement."]],
  ["corrigir", "People there tend to talking first.", ["People there tend to talk first."]],
  ["corrigir", "It pays doing your homework.", ["It pays to do your homework."]],
  ["corrigir", "Individuals varies enormously.", ["Individuals vary enormously."]],
  ["completar", "(…os colegas alemães de Munique) …the German colleagues in ___", ["Munich"]],
  ["completar", "(…a equipe japonesa) …the Japanese ___", ["team"]],
  ["completar", "(…o ponto cego do Gorka) …Gorka's blind ___", ["spot"]],
 ],
))

ES = {
 "…o projeto remoto do Raj": "…el proyecto en remoto de Raj",
 "…a empresa de Bilbao": "…la empresa de Bilbao",
 "…a reunião de sexta-feira": "…la reunión del viernes",
 "…os reparos da ponte": "…la reparación del puente",
 "…a gerente do Pau": "…la jefa de Pau",
 "…o preço final com entrega": "…el precio final con transporte",
 "…o fornecedor de café da Begoña": "…el proveedor de café de Begoña",
 "…a máquina de espresso": "…la cafetera de espresso",
 "…o preço do café": "…el precio del café",
 "…o ônibus das sete para Pamplona": "…el autobús de las siete a Pamplona",
 "…o gerente da empresa de ônibus": "…el gerente de la empresa de autobuses",
 "…o ano de teste": "…el año de prueba",
 "…os colegas alemães de Munique": "…los compañeros alemanes de Múnich",
 "…a equipe japonesa": "…el equipo japonés",
 "…o ponto cego do Gorka": "…el punto ciego de Gorka",
}

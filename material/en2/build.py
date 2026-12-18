# Gera www/en2/indice.js (títulos + vocabulário de todas as lições) e www/en2/uNNN.js (lições completas por unidade)
import json, sys, os, glob, importlib.util
AQUI = os.path.dirname(os.path.abspath(__file__))
W = os.path.join(AQUI, '..', '..', 'www', 'en2') + os.sep
os.makedirs(W, exist_ok=True)
UNIDADES = {
 1: dict(pt="Olá! Primeiros contatos", es="¡Hola! Primeros contactos", en="Hello! First contacts"),
 2: dict(pt="Família", es="Familia", en="Family"),
 3: dict(pt="Números, dias e horas", es="Números, días y horas", en="Numbers, days and time"),
 4: dict(pt="Coisas ao meu redor", es="Cosas a mi alrededor", en="Things around me"),
 5: dict(pt="Minha casa", es="Mi casa", en="My home"),
 6: dict(pt="Rotina diária", es="Rutina diaria", en="Daily routine"),
 7: dict(pt="A rotina dos outros", es="La rutina de los demás", en="Other people's routines"),
 8: dict(pt="Tempo livre", es="Tiempo libre", en="Free time"),
 9: dict(pt="Comida e bebida", es="Comida y bebida", en="Food and drink"),
 10: dict(pt="Compras", es="Compras", en="Shopping"),
 11: dict(pt="Na cidade", es="En la ciudad", en="In town"),
 12: dict(pt="Habilidades", es="Habilidades", en="Abilities"),
 13: dict(pt="Agora mesmo", es="Ahora mismo", en="Right now"),
 14: dict(pt="Tempo, meses e datas", es="El tiempo, meses y fechas", en="Weather, months and dates"),
 15: dict(pt="Trabalho e estudo", es="Trabajo y estudio", en="Work and study"),
 16: dict(pt="Ontem: was e were", es="Ayer: was y were", en="Yesterday: was and were"),
 17: dict(pt="O passado (verbos regulares)", es="El pasado (verbos regulares)", en="The past (regular verbs)"),
 18: dict(pt="O passado (verbos irregulares)", es="El pasado (verbos irregulares)", en="The past (irregular verbs)"),
 19: dict(pt="Planos", es="Planes", en="Plans"),
 20: dict(pt="Revisão e prova do A1", es="Repaso y examen del A1", en="Review and A1 test"),
 # A2
 21: dict(pt="Experiências", es="Experiencias", en="Experiences"),
 22: dict(pt="Novidades: just, already, yet", es="Novedades: just, already, yet", en="What's new? just, already, yet"),
 23: dict(pt="Há quanto tempo? for e since", es="¿Desde cuándo? for y since", en="How long? for and since"),
 24: dict(pt="Comparar: o maior, o melhor", es="Comparar: el mayor, el mejor", en="Comparing: the biggest, the best"),
 25: dict(pt="O futuro com will", es="El futuro con will", en="The future with will"),
 26: dict(pt="Saúde e conselhos", es="Salud y consejos", en="Health and advice"),
 27: dict(pt="Histórias: o passado contínuo", es="Historias: el pasado continuo", en="Stories: the past continuous"),
 28: dict(pt="Quantidades: too, enough, a few", es="Cantidades: too, enough, a few", en="Quantities: too, enough, a few"),
 29: dict(pt="Regras: must e mustn't", es="Normas: must y mustn't", en="Rules: must and mustn't"),
 30: dict(pt="Descrever: who, which, that", es="Describir: who, which, that", en="Describing: who, which, that"),
 31: dict(pt="Sentimentos e opiniões", es="Sentimientos y opiniones", en="Feelings and opinions"),
 32: dict(pt="Se… (primeiro condicional)", es="Si… (primer condicional)", en="If… (first conditional)"),
 33: dict(pt="Gostar de fazer: -ing e to", es="Gustar de hacer: -ing y to", en="Verb patterns: -ing and to"),
 34: dict(pt="Antigamente: used to", es="Antes: used to", en="In the past: used to"),
 35: dict(pt="Tecnologia: a voz passiva", es="Tecnología: la voz pasiva", en="Technology: the passive"),
 36: dict(pt="Phrasal verbs do dia a dia", es="Phrasal verbs del día a día", en="Everyday phrasal verbs"),
 37: dict(pt="Notícias: passado ou present perfect", es="Noticias: pasado o present perfect", en="News: past simple or present perfect"),
 38: dict(pt="Meio ambiente: might e will", es="Medio ambiente: might y will", en="The environment: might and will"),
 39: dict(pt="No trabalho: e-mails e telefonemas", es="En el trabajo: correos y llamadas", en="At work: emails and phone calls"),
 40: dict(pt="Revisão e prova do A2", es="Repaso y examen del A2", en="Review and A2 test"),
 # B1
 41: dict(pt="Quem somos: os tempos presentes", es="Quiénes somos: los tiempos presentes", en="Who we are: present tenses"),
 42: dict(pt="Histórias: o passado perfeito", es="Historias: el pasado perfecto", en="Stories: the past perfect"),
 43: dict(pt="Memórias: used to e would", es="Recuerdos: used to y would", en="Memories: used to and would"),
 44: dict(pt="Planos e compromissos: o futuro", es="Planes y compromisos: el futuro", en="Plans and arrangements: the future"),
 45: dict(pt="Daqui a dez anos: o futuro contínuo e perfeito", es="Dentro de diez años: el futuro continuo y perfecto", en="In ten years' time: future continuous and perfect"),
 46: dict(pt="Há quanto tempo? present perfect contínuo", es="¿Cuánto tiempo llevas? present perfect continuo", en="How long have you been…? present perfect continuous"),
 47: dict(pt="Regras e conselhos no trabalho", es="Normas y consejos en el trabajo", en="Rules and advice at work"),
 48: dict(pt="Mistérios: must, might, can't", es="Misterios: must, might, can't", en="Mysteries: must, might, can't"),
 49: dict(pt="E se…? O segundo condicional", es="¿Y si…? El segundo condicional", en="What if…? The second conditional"),
 50: dict(pt="Decisões: condicionais, unless e in case", es="Decisiones: condicionales, unless e in case", en="Decisions: conditionals, unless and in case"),
 51: dict(pt="Mídia e produção: a voz passiva", es="Medios y producción: la voz pasiva", en="Media and production: the passive"),
 52: dict(pt="Serviços: have something done", es="Servicios: have something done", en="Services: have something done"),
 53: dict(pt="O que disseram? Discurso indireto", es="¿Qué dijeron? Estilo indirecto", en="What did they say? Reported speech"),
 54: dict(pt="Perguntas e pedidos indiretos", es="Preguntas y peticiones indirectas", en="Reported questions and requests"),
 55: dict(pt="Pessoas e lugares: orações relativas", es="Personas y lugares: oraciones de relativo", en="People and places: relative clauses"),
 56: dict(pt="Hábitos e mudanças: -ing e to", es="Hábitos y cambios: -ing y to", en="Habits and changes: -ing and to"),
 57: dict(pt="Escolhas: comparações", es="Elecciones: comparaciones", en="Choices: comparisons"),
 58: dict(pt="Trabalho em equipe: both, either, neither", es="Trabajo en equipo: both, either, neither", en="Teamwork: both, either, neither"),
 59: dict(pt="Desejos: I wish e If only", es="Deseos: I wish e If only", en="Wishes: I wish and If only"),
 60: dict(pt="Revisão e simulado do meio do B1", es="Repaso y simulacro de mitad del B1", en="Review and B1 mid-level test"),
 61: dict(pt="Sorte e azar: o terceiro condicional", es="Suerte y mala suerte: el tercer condicional", en="Luck: the third conditional"),
 62: dict(pt="Erros: should have, could have", es="Errores: should have, could have", en="Mistakes: should have, could have"),
 63: dict(pt="Relacionamentos: phrasal verbs", es="Relaciones: phrasal verbs", en="Relationships: phrasal verbs"),
 64: dict(pt="Comida e consumo: artigos e quantidades", es="Comida y consumo: artículos y cantidades", en="Food and consumption: articles and quantities"),
 65: dict(pt="Sentimentos: palavras com preposição", es="Sentimientos: palabras con preposición", en="Feelings: dependent prepositions"),
 66: dict(pt="Argumentos: although, however, despite", es="Argumentos: although, however, despite", en="Arguments: although, however, despite"),
 67: dict(pt="Tecnologia: finalidade e resultado", es="Tecnología: finalidad y resultado", en="Technology: purpose and result"),
 68: dict(pt="Viagens: perguntas indiretas e question tags", es="Viajes: preguntas indirectas y question tags", en="Travel: indirect questions and question tags"),
 69: dict(pt="Conversa: concordar e discordar", es="Conversación: estar de acuerdo o no", en="Conversation: agreeing and disagreeing"),
 70: dict(pt="Vida nova: be used to e get used to", es="Vida nueva: be used to y get used to", en="A new life: be used to and get used to"),
 71: dict(pt="Mudança de planos: was going to", es="Cambio de planes: was going to", en="Change of plans: was going to"),
 72: dict(pt="Liberdade: make, let, allow", es="Libertad: make, let, allow", en="Freedom: make, let, allow"),
 73: dict(pt="Contar histórias", es="Contar historias", en="Telling stories"),
 74: dict(pt="E-mails formais e informais", es="Correos formales e informales", en="Formal and informal emails"),
 75: dict(pt="Resenhas e relatórios", es="Reseñas e informes", en="Reviews and reports"),
 76: dict(pt="Saúde e estilo de vida", es="Salud y estilo de vida", en="Health and lifestyle"),
 77: dict(pt="Dinheiro e consumo", es="Dinero y consumo", en="Money and shopping"),
 78: dict(pt="Meio ambiente e sociedade", es="Medio ambiente y sociedad", en="The environment and society"),
 79: dict(pt="Estratégias para a prova B1", es="Estrategias para el examen B1", en="B1 exam strategies"),
 80: dict(pt="Revisão e prova do B1", es="Repaso y examen del B1", en="Review and B1 test"),
 81: dict(pt="Identidade e personalidade", es="Identidad y personalidad", en="Identity and personality"),
 82: dict(pt="Primeiras impressões", es="Primeras impresiones", en="First impressions"),
 83: dict(pt="Memórias", es="Recuerdos", en="Memories"),
 84: dict(pt="Histórias e acontecimentos", es="Historias y sucesos", en="Stories and events"),
 85: dict(pt="Relacionamentos", es="Relaciones", en="Relationships"),
 86: dict(pt="Trabalho e carreira", es="Trabajo y carrera", en="Work and careers"),
 87: dict(pt="Comunicação no trabalho", es="Comunicación en el trabajo", en="Communication at work"),
 88: dict(pt="Educação", es="Educación", en="Education"),
 89: dict(pt="Tecnologia e IA", es="Tecnología e IA", en="Technology and AI"),
 90: dict(pt="Mídia e notícias", es="Medios y noticias", en="The media and the news"),
 91: dict(pt="Saúde e ciência", es="Salud y ciencia", en="Health and science"),
 92: dict(pt="Arrependimentos", es="Arrepentimientos", en="Regrets"),
 93: dict(pt="Cidades e moradia", es="Ciudades y vivienda", en="Cities and housing"),
 94: dict(pt="Viagens", es="Viajes", en="Travel"),
 95: dict(pt="Cultura e artes", es="Cultura y artes", en="Culture and the arts"),
 96: dict(pt="Comida e cultura", es="Comida y cultura", en="Food and culture"),
 97: dict(pt="Crime e justiça", es="Crimen y justicia", en="Crime and justice"),
 98: dict(pt="Meio ambiente", es="Medio ambiente", en="The environment"),
 99: dict(pt="Dinheiro e economia", es="Dinero y economía", en="Money and the economy"),
 100: dict(pt="Revisão da metade do B2", es="Repaso de mitad del B2", en="B2 mid-level review"),
 101: dict(pt="Ciência e descobertas", es="Ciencia y descubrimientos", en="Science and discovery"),
 102: dict(pt="Esporte e competição", es="Deporte y competición", en="Sport and competition"),
 103: dict(pt="Publicidade e persuasão", es="Publicidad y persuasión", en="Advertising and persuasion"),
 104: dict(pt="Redes sociais", es="Redes sociales", en="Social media"),
 105: dict(pt="Cidadania e sociedade", es="Ciudadanía y sociedad", en="Citizenship and society"),
 106: dict(pt="Negócios e negociação", es="Negocios y negociación", en="Business and negotiation"),
 107: dict(pt="Língua e comunicação", es="Lengua y comunicación", en="Language and communication"),
 108: dict(pt="Psicologia e comportamento", es="Psicología y comportamiento", en="Psychology and behaviour"),
 109: dict(pt="Arquitetura e design", es="Arquitectura y diseño", en="Architecture and design"),
 110: dict(pt="Leitura e escrita: a redação argumentativa", es="Lectura y escritura: la redacción argumentativa", en="Reading and writing: the discursive essay"),
 111: dict(pt="Dilemas éticos", es="Dilemas éticos", en="Ethical dilemmas"),
 112: dict(pt="Turismo e seu impacto", es="El turismo y su impacto", en="Tourism and its impact"),
 113: dict(pt="Inovação e startups", es="Innovación y startups", en="Innovation and start-ups"),
 114: dict(pt="Questões globais", es="Cuestiones globales", en="Global issues"),
 115: dict(pt="Entretenimento", es="Entretenimiento", en="Entertainment"),
 116: dict(pt="História", es="Historia", en="History"),
 117: dict(pt="Desenvolvimento pessoal", es="Desarrollo personal", en="Personal development"),
 118: dict(pt="Cartas formais e candidaturas", es="Cartas formales y candidaturas", en="Formal letters and applications"),
 119: dict(pt="Estratégias para a prova B2", es="Estrategias para el examen B2", en="B2 exam strategies"),
 120: dict(pt="Revisão e prova do B2", es="Repaso y examen del B2", en="Review and B2 test"),
 121: dict(pt="Identidade e pertencimento", es="Identidad y pertenencia", en="Identity and belonging"),
 122: dict(pt="Linguagem e poder", es="Lenguaje y poder", en="Language and power"),
 123: dict(pt="Mente e memória", es="Mente y memoria", en="Mind and memory"),
 124: dict(pt="O trabalho no futuro", es="El trabajo del futuro", en="The future of work"),
 125: dict(pt="Ciência e ética", es="Ciencia y ética", en="Science and ethics"),
 126: dict(pt="Comunicação intercultural", es="Comunicación intercultural", en="Intercultural communication"),
 127: dict(pt="Mídia e verdade", es="Medios y verdad", en="Media and truth"),
 128: dict(pt="Economia comportamental", es="Economía conductual", en="Behavioural economics"),
 129: dict(pt="Cidades do futuro", es="Ciudades del futuro", en="Cities of the future"),
 130: dict(pt="Leitura e escrita: o ensaio C1", es="Lectura y escritura: la redacción C1", en="Reading and writing: the C1 essay"),
 131: dict(pt="Natureza e conservação", es="Naturaleza y conservación", en="Nature and conservation"),
 132: dict(pt="Arte e criatividade", es="Arte y creatividad", en="Art and creativity"),
 133: dict(pt="Bem-estar e equilíbrio", es="Bienestar y equilibrio", en="Wellbeing and balance"),
 134: dict(pt="Globalização", es="Globalización", en="Globalisation"),
 135: dict(pt="Leis e direitos", es="Leyes y derechos", en="Law and rights"),
 136: dict(pt="Tecnologia e privacidade", es="Tecnología y privacidad", en="Technology and privacy"),
 137: dict(pt="Aprender a vida toda", es="Aprender toda la vida", en="Lifelong learning"),
 138: dict(pt="Liderança e gestão", es="Liderazgo y gestión", en="Leadership and management"),
 139: dict(pt="Humor e ironia", es="Humor e ironía", en="Humour and irony"),
 140: dict(pt="Revisão da metade do C1", es="Repaso de mitad del C1", en="C1 mid-level review"),
 141: dict(pt="Viagens e identidade cultural", es="Viajes e identidad cultural", en="Travel and cultural identity"),
 142: dict(pt="Literatura", es="Literatura", en="Literature"),
 143: dict(pt="Debate e retórica", es="Debate y retórica", en="Debate and rhetoric"),
 144: dict(pt="Risco e decisão", es="Riesgo y decisión", en="Risk and decision-making"),
 145: dict(pt="Consumo e sustentabilidade", es="Consumo y sostenibilidad", en="Consumption and sustainability"),
 146: dict(pt="Corpo e mente", es="Cuerpo y mente", en="Body and mind"),
 147: dict(pt="Esporte e alto desempenho", es="Deporte y alto rendimiento", en="Sport and high performance"),
 148: dict(pt="Família e gerações", es="Familia y generaciones", en="Family and generations"),
 149: dict(pt="Mídia digital e influência", es="Medios digitales e influencia", en="Digital media and influence"),
 150: dict(pt="Leitura e escrita: relatório e proposta", es="Lectura y escritura: informe y propuesta", en="Reading and writing: reports and proposals"),
 151: dict(pt="O espaço e a exploração", es="El espacio y la exploración", en="Space and exploration"),
 152: dict(pt="O futuro da alimentação", es="El futuro de la alimentación", en="The future of food"),
 153: dict(pt="Música e emoção", es="Música y emoción", en="Music and emotion"),
 154: dict(pt="Moradia e comunidade", es="Vivienda y comunidad", en="Housing and community"),
 155: dict(pt="Negócios internacionais", es="Negocios internacionales", en="International business"),
 156: dict(pt="Pesquisa e vida acadêmica", es="Investigación y vida académica", en="Research and academic life"),
 157: dict(pt="Mudanças e transições", es="Cambios y transiciones", en="Change and transitions"),
 158: dict(pt="Escrita profissional", es="Escritura profesional", en="Professional writing"),
 159: dict(pt="Estratégias para a prova C1", es="Estrategias para el examen C1", en="C1 exam strategies"),
 160: dict(pt="Revisão e prova do C1", es="Repaso y examen del C1", en="Review and C1 test"),
 # C2
 161: dict(pt="Nuance e precisão", es="Matices y precisión", en="Nuance and precision"),
 162: dict(pt="Registro e estilo", es="Registro y estilo", en="Register and style"),
 163: dict(pt="Expressões idiomáticas avançadas", es="Expresiones idiomáticas avanzadas", en="Advanced idioms"),
 164: dict(pt="Ênfase: clivadas e anteposição", es="Énfasis: oraciones escindidas y anteposición", en="Emphasis: cleft sentences and fronting"),
 165: dict(pt="Coesão em textos longos", es="Cohesión en textos largos", en="Cohesion in longer texts"),
 166: dict(pt="Linguagem cautelosa: hedging", es="Lenguaje prudente: hedging", en="Cautious language: hedging"),
 167: dict(pt="Metáfora e linguagem figurada", es="Metáfora y lenguaje figurado", en="Metaphor and figurative language"),
 168: dict(pt="Filosofia e grandes ideias", es="Filosofía y grandes ideas", en="Philosophy and big ideas"),
 169: dict(pt="Persuasão e manipulação", es="Persuasión y manipulación", en="Persuasion and manipulation"),
 170: dict(pt="Leitura e escrita: o ensaio C2", es="Lectura y escritura: el ensayo C2", en="Reading and writing: the C2 essay"),
 171: dict(pt="Economia global e desigualdade", es="Economía global y desigualdad", en="The global economy and inequality"),
 172: dict(pt="Cérebro e consciência", es="Cerebro y conciencia", en="The brain and consciousness"),
 173: dict(pt="Tradução e interpretação", es="Traducción e interpretación", en="Translation and interpreting"),
 174: dict(pt="Política e governo", es="Política y gobierno", en="Politics and government"),
 175: dict(pt="Justiça internacional", es="Justicia internacional", en="International justice"),
 176: dict(pt="O clima e o futuro do planeta", es="El clima y el futuro del planeta", en="Climate and the future of the planet"),
 177: dict(pt="Bioética e medicina", es="Bioética y medicina", en="Bioethics and medicine"),
 178: dict(pt="Inteligência artificial e sociedade", es="Inteligencia artificial y sociedad", en="Artificial intelligence and society"),
 179: dict(pt="Arte contemporânea e crítica", es="Arte contemporáneo y crítica", en="Contemporary art and criticism"),
 180: dict(pt="Leitura e escrita: a resenha crítica", es="Lectura y escritura: la reseña crítica", en="Reading and writing: the critical review"),
 181: dict(pt="Os clássicos da literatura inglesa", es="Los clásicos de la literatura inglesa", en="Classics of English literature"),
 182: dict(pt="Poesia, ritmo e som", es="Poesía, ritmo y sonido", en="Poetry, rhythm and sound"),
 183: dict(pt="Teatro e cinema", es="Teatro y cine", en="Theatre and film"),
 184: dict(pt="Jornalismo investigativo", es="Periodismo de investigación", en="Investigative journalism"),
 185: dict(pt="Diplomacia e negociação", es="Diplomacia y negociación", en="Diplomacy and negotiation"),
 186: dict(pt="Liderança e discurso público", es="Liderazgo y discurso público", en="Leadership and public speaking"),
 187: dict(pt="Finanças e mercados", es="Finanzas y mercados", en="Finance and markets"),
 188: dict(pt="Empreendedorismo social", es="Emprendimiento social", en="Social enterprise"),
 189: dict(pt="Sotaques e variedades do inglês", es="Acentos y variedades del inglés", en="Accents and varieties of English"),
 190: dict(pt="Leitura e escrita: o artigo de opinião", es="Lectura y escritura: el artículo de opinión", en="Reading and writing: the opinion article"),
 191: dict(pt="A história das ideias", es="La historia de las ideas", en="The history of ideas"),
 192: dict(pt="Crenças e valores", es="Creencias y valores", en="Beliefs and values"),
 193: dict(pt="Migração e identidade", es="Migración e identidad", en="Migration and identity"),
 194: dict(pt="Patrimônio e cidades históricas", es="Patrimonio y ciudades históricas", en="Heritage and historic cities"),
 195: dict(pt="Gastronomia e cultura", es="Gastronomía y cultura", en="Gastronomy and culture"),
 196: dict(pt="Esporte, ética e dinheiro", es="Deporte, ética y dinero", en="Sport, ethics and money"),
 197: dict(pt="Moda e consumo", es="Moda y consumo", en="Fashion and consumption"),
 198: dict(pt="Psicologia social", es="Psicología social", en="Social psychology"),
 199: dict(pt="Educação e oportunidades", es="Educación y oportunidades", en="Education and opportunity"),
 200: dict(pt="Revisão da metade do C2", es="Repaso de mitad del C2", en="C2 mid-level review"),
 201: dict(pt="Phrasal verbs avançados", es="Phrasal verbs avanzados", en="Advanced phrasal verbs"),
 202: dict(pt="Collocations de alto nível", es="Colocaciones de alto nivel", en="High-level collocations"),
 203: dict(pt="Formação de palavras", es="Formación de palabras", en="Word formation"),
 204: dict(pt="Subjuntivo e formas raras", es="Subjuntivo y formas poco comunes", en="The subjunctive and rare forms"),
 205: dict(pt="Elipse e substituição", es="Elipsis y sustitución", en="Ellipsis and substitution"),
 206: dict(pt="Relatar com precisão", es="Referir con precisión", en="Reporting with precision"),
 207: dict(pt="Ironia e understatement", es="Ironía y understatement", en="Irony and understatement"),
 208: dict(pt="Inglês britânico, americano e global", es="Inglés británico, americano y global", en="British, American and global English"),
 209: dict(pt="Humor e jogos de palavras", es="Humor y juegos de palabras", en="Humour and wordplay"),
 210: dict(pt="Leitura e escrita: a carta formal C2", es="Lectura y escritura: la carta formal C2", en="Reading and writing: the C2 formal letter"),
 211: dict(pt="Dados e estatística", es="Datos y estadística", en="Data and statistics"),
 212: dict(pt="O universo e a cosmologia", es="El universo y la cosmología", en="The universe and cosmology"),
 213: dict(pt="Oceanos e biodiversidade", es="Océanos y biodiversidad", en="Oceans and biodiversity"),
 214: dict(pt="Energia e transição", es="Energía y transición", en="Energy and transition"),
 215: dict(pt="Genética e herança", es="Genética y herencia", en="Genetics and inheritance"),
 216: dict(pt="Saúde pública", es="Salud pública", en="Public health"),
 217: dict(pt="Envelhecer bem", es="Envejecer bien", en="Ageing well"),
 218: dict(pt="Automação e o futuro do trabalho", es="Automatización y el futuro del trabajo", en="Automation and the future of work"),
 219: dict(pt="Privacidade e vigilância", es="Privacidad y vigilancia", en="Privacy and surveillance"),
 220: dict(pt="Leitura e escrita: o relatório C2", es="Lectura y escritura: el informe C2", en="Reading and writing: the C2 report"),
 221: dict(pt="Mitos e narrativas", es="Mitos y relatos", en="Myths and narratives"),
 222: dict(pt="Memória coletiva", es="Memoria colectiva", en="Collective memory"),
 223: dict(pt="Música, som e silêncio", es="Música, sonido y silencio", en="Music, sound and silence"),
 224: dict(pt="Arquitetura e espaço público", es="Arquitectura y espacio público", en="Architecture and public space"),
 225: dict(pt="Tradição e modernidade", es="Tradición y modernidad", en="Tradition and modernity"),
 226: dict(pt="Ética nos negócios", es="Ética en los negocios", en="Business ethics"),
 227: dict(pt="Crises e resiliência", es="Crisis y resiliencia", en="Crisis and resilience"),
 228: dict(pt="Algoritmos e polarização", es="Algoritmos y polarización", en="Algorithms and polarisation"),
 229: dict(pt="Viagem e literatura de viagem", es="Viajes y literatura de viajes", en="Travel and travel writing"),
 230: dict(pt="Leitura e escrita: a proposta C2", es="Lectura y escritura: la propuesta C2", en="Reading and writing: the C2 proposal"),
 231: dict(pt="Apresentações", es="Presentaciones", en="Giving presentations"),
 232: dict(pt="Reuniões e entrevistas", es="Reuniones y entrevistas", en="Meetings and interviews"),
 233: dict(pt="O debate formal", es="El debate formal", en="Formal debate"),
 234: dict(pt="Escrita acadêmica", es="Escritura académica", en="Academic writing"),
 235: dict(pt="Resumir e parafrasear", es="Resumir y parafrasear", en="Summarising and paraphrasing"),
 236: dict(pt="Compreender palestras e podcasts", es="Entender conferencias y pódcasts", en="Understanding lectures and podcasts"),
 237: dict(pt="Use of English do C2 Proficiency", es="Use of English del C2 Proficiency", en="C2 Proficiency Use of English"),
 238: dict(pt="IELTS e TOEFL: rumo à nota máxima", es="IELTS y TOEFL: hacia la nota máxima", en="IELTS and TOEFL: aiming for the top"),
 239: dict(pt="Estratégias para a prova C2", es="Estrategias para el examen C2", en="C2 exam strategies"),
 240: dict(pt="Revisão e prova do C2", es="Repaso y examen del C2", en="Review and C2 test"),
}
lic = {}
ES_UNID = {}
for f in sorted(glob.glob(os.path.join(AQUI, 'u[0-9][0-9][0-9][ab].py'))):
    sp = importlib.util.spec_from_file_location(os.path.basename(f)[:-3], f); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    u = int(os.path.basename(f)[1:4])
    for l in m.L: l['u'] = u; lic[l['id']] = l
    ES_UNID.update(getattr(m, 'ES', {}))   # traduções para o espanhol das dicas da unidade
# extras escritos na própria lição (unidades 2 em diante): cena2 = lista de falas
for l in lic.values():
    if isinstance(l.get('cena2'), list):
        c2 = l.pop('cena2'); l['cena2'] = len(l['dlg']); l['dlg'] = l['dlg'] + c2
    l['ex'] = l['ex'] + l.pop('ex2', [])
# conteúdo extra (uNNNx.py): 2ª cena do diálogo, mais lacunas, frases de fala e exercícios de reescrever
for f in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'u[0-9][0-9][0-9]x.py'))):
    sp = importlib.util.spec_from_file_location(os.path.basename(f)[:-3], f); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    for i, x in m.X.items():
        l = lic[i]
        if x.get('cena2'): l['cena2'] = len(l['dlg']); l['dlg'] = l['dlg'] + x['cena2']; l['cenas'] = x.get('cenas')
        l['ex'] = l['ex'] + x.get('ex2', []); l['falar'] = x.get('falar', []); l['trans'] = x.get('trans', [])
ids = sorted(lic)
# reescritas: também valem o inglês americano e "have" no lugar de "have got" (5º campo; o app mostra a forma do curso como "também")
import re
US = [(r"\bcolour", "color"), (r"\bfavourite", "favorite"), (r"\bcentre\b", "center"), (r"\bgrey\b", "gray"), (r"\btheatre\b", "theater"),
      (r"\bneighbour", "neighbor"), (r"\borganis", "organiz"), (r"\b(kilo)?metres?\b", lambda m: m.group(0).replace("metre", "meter")),
      (r"\btravell(ing|ed|er)\b", r"travel\1"), (r"\bprogramme\b", "program"), (r"\b[Mm]um\b", lambda m: m.group(0)[0] + "om"),
      (r"\bfilms?\b", lambda m: "movie" + m.group(0)[4:]), (r"\bflats?\b", lambda m: "apartment" + m.group(0)[4:]),
      (r"\bon holiday\b", "on vacation"), (r"\b(summer|Christmas) holidays\b", r"\1 vacation"), (r"\bfootball\b", "soccer"),
      (r"\bmobile( phone)?\b", "cell phone"), (r"\bthe lift\b", "the elevator"), (r"\bthe underground\b", "the subway"),
      (r"\bautumn\b", "fall"), (r"\btrousers\b", "pants"), (r"\bjumpers?\b", lambda m: "sweater" + m.group(0)[6:]),
      (r"\bbiscuits\b", "cookies"), (r"\bsweets\b", "candy"), (r"\bat the weekend\b", "on the weekend"), (r"\bat weekends\b", "on weekends")]
HG = [(r"\b(I|you|we|they|You|We|They)'ve got\b", r"\1 have"), (r"\b(he|she|it|He|She|It)'s got\b", r"\1 has"),
      (r"\bhave got\b", "have"), (r"\bhas got\b", "has"), (r"\bhaven't got\b", "don't have"), (r"\bhasn't got\b", "doesn't have"),
      (r"\bHave (\w+) got\b", r"Do \1 have"), (r"\bHas (\w+) got\b", r"Does \1 have")]
def troca(x, regras):
    for r, n in regras: x = re.sub(r, n, x)
    return x
def variantes(resps):
    out = list(resps)
    for r in resps:
        for v in (troca(r, US), troca(r, HG), troca(troca(r, US), HG)):
            if v not in out: out.append(v)
    return out
for i in ids:
    for t in lic[i].get('trans', []):
        if t[0] in ('curta', 'completa'): continue
        extra = [v for v in variantes(t[2]) if v not in t[2]]
        if extra:
            while len(t) < 4: t.append('')
            t[4:] = [extra]   # 5º campo: respostas que também valem, mas não aparecem como "resposta correta"

# app em espanhol: versão em espanhol das dicas e frases em português dos exercícios (trad_es.py) → exEs / trEs
sys.path.insert(0, AQUI)
import trad_es
trad_es.ES.update({k: v for k, v in ES_UNID.items() if k != v})
for i in ids:
    exEs, trEs = trad_es.lesson_es(lic[i], trad_es.ES, trad_es.FRASES)
    for e in exEs.values(): assert e[1] in e[2] and len(set(e[2])) == len(e[2]), (i, e)
    if exEs: lic[i]['exEs'] = exEs
    if trEs: lic[i]['trEs'] = trEs

CODS = {'neg', 'perg', 'curta', 'completa', 'sim', 'nao', 'sujeito', 'corrigir', 'plural', 'completar'}
for i in ids:
    for t in lic[i].get('trans', []): assert t[0] in CODS and isinstance(t[2], list) and t[2], (i, t)
    for f in lic[i].get('falar', []): assert len(f) == 3, (i, f)
for i in ids:
    l = lic[i]
    assert all(len(d) == 4 for d in l['dlg']) and len(l['dlg']) >= 8, i
    assert all(len(v) == 4 for v in l['voc']) and len(l['voc']) >= 15, i
    assert len(l['ex']) >= 12, i
    for e in l['ex']: assert '___' in e[0] and e[1] in e[2] and len(set(e[2])) == len(e[2]), (i, e)
    for q in l['leitura']['perguntas']: assert q[1] in q[2], (i, q)
    for k in ('pt', 'es', 'en'):
        g = l['gram'][k]
        for t in ('b', 'i'): assert g.count('<%s>' % t) == g.count('</%s>' % t), (i, k, t)
        assert l['escrita']['tarefa'][k]
j = lambda x: json.dumps(x, ensure_ascii=False, separators=(',', ':'))
NIVEIS = [dict(cod="A1", de=1, ate=200), dict(cod="A2", de=201, ate=400), dict(cod="B1", de=401, ate=800), dict(cod="B2", de=801, ate=1200), dict(cod="C1", de=1201, ate=1600), dict(cod="C2", de=1601, ate=2400)]
# completo = todas as lições do nível prontas; só então o app troca as lições antigas desse nível pelas novas
for n in NIVEIS: n['completo'] = all(i in lic for i in range(n['de'], n['ate'] + 1))
indice = dict(
  niveis=NIVEIS,
  unidades=[dict(u=u, n=u, tit=t) for u, t in sorted(UNIDADES.items()) if any(lic[i]['u'] == u for i in ids)],
  primeiraPaga=401,
  sub=dict(pt="Curso novo de inglês, do A1 ao C2. Do A1 ao C1 tudo é novo; o C2 está sendo renovado.", es="Nuevo curso de inglés, del A1 al C2. Del A1 al C1 todo es nuevo; el C2 se está renovando.", fr="Nouveau cours d'anglais, du A1 au C2. Du A1 au C1, tout est nouveau ; le niveau C2 est en cours de rénovation.", de="Neuer Englischkurs von A1 bis C2. Von A1 bis C1 ist alles neu; C2 wird gerade erneuert."),
  licoes=[dict(id=i, u=lic[i]['u'], tit=lic[i]['tit'], pt=lic[i]['pt'], es=lic[i]['es'], en=lic[i]['en'], voc=lic[i]['voc']) for i in ids])
open(W + 'indice.js', 'w').write("// Evans Languages — inglês v2: índice (títulos e vocabulário). Gerado por build.py · Made by Evangelista PS\nwindow.EN2_INDICE = " + j(indice) + ";\n")
for u in sorted(set(lic[i]['u'] for i in ids)):
    full = [{k: lic[i][k] for k in ('id', 'dlg', 'gram', 'leitura', 'escrita', 'ex', 'cena2', 'cenas', 'falar', 'trans', 'exEs', 'trEs') if k in lic[i]} for i in ids if lic[i]['u'] == u]
    open(W + 'u%03d.js' % u, 'w').write("// Evans Languages — inglês v2: unidade %d. Gerado por build.py · Made by Evangelista PS\n(window.EN2_LICOES = window.EN2_LICOES || {})[%d] = %s;\n" % (u, u, j(full)))
print('ok', len(ids), 'lições;', sum(len(lic[i]['dlg']) for i in ids), 'falas;', sum(len(lic[i].get('falar', [])) for i in ids), 'frases de fala;', sum(len(lic[i].get('trans', [])) for i in ids), 'reescritas;', sum(len(lic[i]['voc']) for i in ids), 'palavras;', sum(len(lic[i]['ex']) for i in ids), 'exercícios;', sum(len(lic[i]['leitura']['texto'].split()) for i in ids), 'palavras de leitura')

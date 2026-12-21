# Historias de los 100 verbos: 3 por grupo.
#
#   h1 / h2  → historias para conjugar (rellenar huecos)
#       {inf|respuesta}          → pista "(inf)"
#       {inf|tiempo|respuesta}   → pista "(inf · indef.)" / "(inf · imperf.)"
#   h3       → historia de arrastrar (fichas ya conjugadas)
#       [inf|respuesta]          → la ficha es "respuesta"; inf solo sirve para comprobar
#                                   que la historia usa los 20 verbos del grupo
#
# Los párrafos se separan con una línea en blanco.
# Respuestas alternativas en h1/h2: sepáralas con "/" (ej. {ir|vamos/nos vamos}).
# En h3 cada hueco debe tener una sola solución posible: fíjate en la persona y el tiempo.

S = {}

# ───────────── GRUPO 1 ─────────────
S[1] = dict(
h1=dict(icon='☀️', title='Un sábado de Lucía', tense='presente', text='''
Me llamo Lucía, {ser|soy} de Sevilla y {tener|tengo} veinticinco años. {hablar|Hablo} tres idiomas: español, inglés y un poco de francés. Hoy {ser|es} sábado y {estar|estoy} muy contenta, porque los sábados no trabajo y {poder|puedo} hacer lo que quiero.

Por la mañana {ir|voy} al mercado con mi hermano. En el mercado {haber|hay} fruta, pescado y flores. Mi hermano siempre {decir|dice} que la fruta de allí {parecer|parece} más bonita que la del supermercado. Yo {creer|creo} que tiene razón.

A mediodía {quedar|quedo} con mis amigas en una terraza. Ellas siempre {llegar|llegan} tarde, ¡y yo nunca {saber|sé} por qué! Mientras espero, {ver|veo} pasar a la gente y {poner|pongo} música en el móvil.

Por la tarde nosotras {hacer|hacemos} una tarta para el cumpleaños de Marta. Su novio le {dar|da} un regalo precioso, y todos la {querer|queremos} mucho. Marta {pasar|pasa} una tarde muy feliz.

Por la noche estoy cansada, pero no {deber|debo} acostarme tarde, porque mañana tengo que estudiar.
''', en='''My name is Lucía, I'm from Seville and I'm twenty-five. I speak three languages: Spanish, English and a little French. Today is Saturday and I'm very happy, because on Saturdays I don't work and I can do whatever I want.

In the morning I go to the market with my brother. At the market there is fruit, fish and flowers. My brother always says that the fruit there looks nicer than the supermarket's. I think he's right.

At midday I meet my friends on a terrace. They always arrive late, and I never know why! While I wait, I watch people go by and I put some music on my phone.

In the afternoon we make a cake for Marta's birthday. Her boyfriend gives her a beautiful present, and we all love her very much. Marta has a very happy afternoon.

At night I'm tired, but I shouldn't go to bed late, because tomorrow I have to study.'''),
h2=dict(icon='🚋', title='Un viaje a Lisboa', tense='pasado', text='''
El verano pasado {ir|indef|fui} a Lisboa con mi amiga Carmen. Nosotros {llegar|indef|llegamos} un viernes por la noche. {hacer|imperf|Hacía} mucho calor y la ciudad {estar|imperf|estaba} llena de turistas.

Nuestro hotel {ser|imperf|era} pequeño pero muy bonito. En la habitación {haber|imperf|había} un balcón con vistas al río. El primer día {ver|indef|vimos} el castillo y {pasar|indef|pasamos} la tarde en el barrio de Alfama.

Carmen {hablar|imperf|hablaba} un poco de portugués, pero yo no {saber|imperf|sabía} decir ni «hola». Un día, un señor nos {decir|indef|dijo} algo en la calle y yo no {poder|indef|pude} entender nada. ¡Me {parecer|indef|pareció} muy divertido!

El sábado nosotros {querer|imperf|queríamos} ir a la playa, pero {tener|indef|tuvimos} un problema: Carmen {creer|imperf|creía} que el tren salía a las diez, ¡pero salía a las nueve! Al final nos {quedar|indef|quedamos} en la ciudad.

El último día yo {poner|indef|puse} todas las fotos del viaje en un álbum y se lo {dar|indef|di} a Carmen. Yo {deber|imperf|debía} volver al trabajo el lunes, ¡pero quería quedarme más!
''', en='''Last summer I went to Lisbon with my friend Carmen. We arrived on a Friday night. It was very hot and the city was full of tourists.

Our hotel was small but very pretty. In the room there was a balcony with views of the river. On the first day we saw the castle and spent the afternoon in the Alfama neighbourhood.

Carmen spoke a little Portuguese, but I couldn't even say "hello". One day, a man said something to us in the street and I couldn't understand anything. I found it very funny!

On Saturday we wanted to go to the beach, but we had a problem: Carmen thought the train left at ten, but it left at nine! In the end we stayed in the city.

On the last day I put all the photos from the trip in an album and gave it to Carmen. I had to go back to work on Monday, but I wanted to stay longer!'''),
h3=dict(icon='🐈', title='Mi nueva vecina', text='''
Mi nueva vecina, Giulia, [ser|es] de Italia y [tener|tiene] dos gatos. [hablar|Habla] muy bien español porque vive aquí desde hace años.

Ayer el cartero [llegar|llegó] con un paquete para ella, pero Giulia no [estar|estaba] en casa, así que el cartero me [dar|dio] el paquete a mí.

Por la tarde [pasar|pasé] por su casa. En el salón [haber|había] muchas cajas y [hacer|hacía] mucho calor. Giulia me [decir|dijo]: «¡Mil gracias! ¿[querer|Quieres] un café?». Yo no tomo café por la tarde, pero no [poder|pude] decir que no.

Ella [poner|puso] música italiana y nos [quedar|quedamos] hablando dos horas. Desde su balcón [ver|vimos] el mar. Giulia me [parecer|pareció] muy simpática, pero todavía no [saber|sabe] que yo también tengo un gato…

Mañana [ir|vamos] juntas al mercado. Pero antes [deber|debo] ordenar mi casa: ¡la suya está perfecta! Yo [creer|creo] que seremos muy buenas amigas.
''', en='''My new neighbour, Giulia, is from Italy and has two cats. She speaks Spanish very well because she has lived here for years.

Yesterday the postman arrived with a parcel for her, but Giulia wasn't at home, so the postman gave the parcel to me.

In the afternoon I dropped by her house. In the living room there were lots of boxes and it was very hot. Giulia said to me: "Thanks so much! Would you like a coffee?" I don't drink coffee in the afternoon, but I couldn't say no.

She put on some Italian music and we stayed talking for two hours. From her balcony we saw the sea. I found Giulia very nice, but she doesn't know yet that I have a cat too…

Tomorrow we're going to the market together. But first I must tidy my house: hers is perfect! I think we'll be very good friends.'''),
)

# ───────────── GRUPO 2 ─────────────
S[2] = dict(
h1=dict(icon='🐕', title='La rutina de Daniel', tense='presente', text='''
Daniel {vivir|vive} en Valencia con su perro, Toby. Cada mañana {salir|sale} de casa a las siete y {llevar|lleva} a Toby al parque. Después {tomar|toma} un café en el bar de la esquina.

Daniel {empezar|empieza} a trabajar a las nueve. Trabaja en una escuela de idiomas y {conocer|conoce} a gente de todo el mundo. Sus alumnos siempre le {contar|cuentan} historias de sus países.

A las dos {volver|vuelve} a casa para comer. Por la tarde {buscar|busca} piso, porque su apartamento es muy pequeño. Pero no es fácil: él {pensar|piensa} que el piso perfecto no {existir|existe}.

Por la noche, su hermana lo {llamar|llama} por teléfono. «¿Cuándo {venir|vienes} a vernos?», le pregunta. Daniel {sentir|siente} que no tiene tiempo para nada.

Antes de dormir, {mirar|mira} los anuncios de pisos otra vez. Daniel {seguir|sigue} buscando y {esperar|espera} tener suerte. Si no {encontrar|encuentra} nada, {tratar|trata} de no pensar en eso, {dejar|deja} el móvil en la mesa y se va a dormir.
''', en='''Daniel lives in Valencia with his dog, Toby. Every morning he leaves home at seven and takes Toby to the park. Then he has a coffee in the bar on the corner.

Daniel starts work at nine. He works at a language school and meets people from all over the world. His students always tell him stories about their countries.

At two he comes back home for lunch. In the afternoon he looks for a flat, because his apartment is very small. But it isn't easy: he thinks the perfect flat doesn't exist.

At night his sister calls him. "When are you coming to see us?" she asks. Daniel feels he doesn't have time for anything.

Before going to sleep, he looks at the flat ads again. Daniel keeps looking and hopes to be lucky. If he doesn't find anything, he tries not to think about it, leaves his phone on the table and goes to sleep.'''),
h2=dict(icon='🚇', title='Mi primer día en Madrid', tense='pasado', text='''
Hace diez años {dejar|indef|dejé} mi pueblo y {venir|indef|vine} a Madrid a estudiar. Al principio yo no {conocer|imperf|conocía} a nadie y {vivir|imperf|vivía} en una habitación muy pequeña.

El primer día {salir|indef|salí} a dar un paseo y {tomar|indef|tomé} el metro sin mapa. ¡Qué error! Después de una hora, yo todavía {buscar|imperf|buscaba} la universidad. Un señor me {mirar|indef|miró} y me preguntó: «¿Te ayudo?».

Él me {llevar|indef|llevó} hasta la puerta de la universidad. Por el camino me {contar|indef|contó} que él también {empezar|indef|empezó} allí sus estudios hace muchos años.

Esa noche {llamar|indef|llamé} a mi madre. Ella {esperar|imperf|esperaba} mi llamada con el teléfono en la mano, porque {pensar|imperf|pensaba} que yo estaba perdido. Le dije que no {existir|imperf|existía} una ciudad más complicada que Madrid, y me {sentir|indef|sentí} un poco mejor.

Pero {seguir|indef|seguí} adelante. Poco a poco {encontrar|indef|encontré} amigos y {tratar|indef|traté} de hablar con todo el mundo. Cuando {volver|indef|volví} al pueblo en Navidad, ¡ya era un madrileño más!
''', en='''Ten years ago I left my village and came to Madrid to study. At first I didn't know anyone and I lived in a tiny room.

On the first day I went out for a walk and took the metro without a map. What a mistake! After an hour I was still looking for the university. A man looked at me and asked: "Can I help you?"

He took me to the door of the university. On the way he told me that he had also started his studies there many years before.

That night I called my mother. She was waiting for my call with the phone in her hand, because she thought I was lost. I told her that there wasn't a more complicated city than Madrid, and I felt a bit better.

But I kept going. Little by little I found friends and tried to talk to everyone. When I went back to the village at Christmas, I was already a true madrileño!'''),
h3=dict(icon='🌹', title='Una cita a ciegas', text='''
Mi amiga Sara [vivir|vive] sola desde hace un año. El mes pasado [conocer|conoció] a un chico en una aplicación y el sábado [salir|salieron] juntos por primera vez.

Él la [esperar|esperaba] en la puerta del restaurante con unas flores. Sara [llevar|llevaba] un vestido rojo y se [sentir|sentía] un poco nerviosa.

Durante la cena, él le [contar|contó] toda su vida y no [dejar|dejó] de hablar de su exnovia. Sara [mirar|miraba] el móvil cada cinco minutos y [pensar|pensó]: «Este chico no es para mí». Después del postre, [buscar|buscó] una excusa y [volver|volvió] a casa en taxi.

Esa noche me [llamar|llamó] por teléfono y me lo contó todo. Al día siguiente nosotras [tomar|tomamos] un café y nos reímos mucho.

Ahora Sara [seguir|sigue] soltera, pero [tratar|trata] de conocer gente en la vida real: la semana pasada [empezar|empezó] a ir a clases de baile. Ella dice que los chicos perfectos no [existir|existen], pero yo creo que allí [encontrar|va a encontrar] el amor. ¿Y tú? ¿[venir|Vienes] con nosotras a bailar el viernes?
''', en='''My friend Sara has lived alone for a year. Last month she met a guy on an app and on Saturday they went out together for the first time.

He was waiting for her at the restaurant door with some flowers. Sara was wearing a red dress and felt a bit nervous.

During dinner he told her his whole life story and didn't stop talking about his ex-girlfriend. Sara looked at her phone every five minutes and thought: "This guy isn't for me." After dessert, she looked for an excuse and went home by taxi.

That night she called me and told me everything. The next day we had a coffee and laughed a lot.

Now Sara is still single, but she tries to meet people in real life: last week she started going to dance classes. She says perfect guys don't exist, but I think she's going to find love there. What about you? Are you coming dancing with us on Friday?'''),
)

# ───────────── GRUPO 3 ─────────────
S[3] = dict(
h1=dict(icon='✍️', title='Elena, camarera y escritora', tense='presente', text='''
Elena {trabajar|trabaja} en un restaurante del centro. Su turno {comenzar|comienza} a las doce y {terminar|termina} a las once de la noche. Ella {entrar|entra} por la puerta de la cocina y saluda a todos.

Los clientes {pedir|piden} sus platos y Elena los {servir|sirve} con una sonrisa. A veces un turista no {entender|entiende} el menú, y ella se lo explica en inglés. Elena {recordar|recuerda} el nombre de todos los clientes habituales.

Pero su verdadera pasión es otra: Elena {escribir|escribe} novelas. Cada noche {sacar|saca} su cuaderno y escribe una hora. Su trabajo no le {permitir|permite} tener mucho tiempo libre, pero ella {conseguir|consigue} escribir un poco cada día.

Elena {necesitar|necesita} dinero para publicar su libro. Por eso {mantener|mantiene} los dos trabajos. Todos los meses {recibir|recibe} cartas de editoriales, pero siempre dicen que no.

A veces {perder|pierde} la esperanza. ¿Qué {ocurrir|ocurre} si nadie quiere su libro? Entonces {aparecer|aparece} su abuela y le dice: «El trabajo duro siempre {producir|produce} resultados». Y es verdad: escribir le {resultar|resulta} cada día más fácil.
''', en='''Elena works in a restaurant in the city centre. Her shift begins at twelve and ends at eleven at night. She comes in through the kitchen door and says hello to everyone.

The customers order their dishes and Elena serves them with a smile. Sometimes a tourist doesn't understand the menu, and she explains it in English. Elena remembers the names of all the regular customers.

But her real passion is something else: Elena writes novels. Every night she takes out her notebook and writes for an hour. Her job doesn't allow her to have much free time, but she manages to write a little every day.

Elena needs money to publish her book. That's why she keeps both jobs. Every month she gets letters from publishers, but they always say no.

Sometimes she loses hope. What happens if nobody wants her book? Then her grandmother shows up and tells her: "Hard work always produces results." And it's true: writing gets easier for her every day.'''),
h2=dict(icon='🛂', title='El día que perdí el pasaporte', tense='pasado', text='''
El verano pasado {ocurrir|indef|ocurrió} algo terrible en mi viaje a Roma: {perder|indef|perdí} el pasaporte. Y yo {necesitar|imperf|necesitaba} volver a España dos días después.

Primero {entrar|indef|entré} en una comisaría. El policía no {entender|imperf|entendía} mi italiano, pero al final {escribir|indef|escribió} un informe. Después me {pedir|indef|pidió} una foto y mis datos.

Luego fui al consulado. Allí {trabajar|imperf|trabajaba} una señora muy simpática. Ella me {permitir|indef|permitió} usar su teléfono y me {servir|indef|sirvió} un café mientras esperaba. Yo {mantener|indef|mantuve} la calma, aunque estaba muy nerviosa.

Todo el proceso {comenzar|indef|comenzó} a las nueve y {terminar|indef|terminó} a las cinco. Por la tarde {recibir|indef|recibí} un documento provisional. ¡{conseguir|indef|Conseguí} volver a casa a tiempo!

Una semana después, el pasaporte {aparecer|indef|apareció}: ¡estaba en el bolsillo de mi otra chaqueta! Yo no lo {recordar|imperf|recordaba}. Cuando lo {sacar|indef|saqué} del bolsillo, me reí mucho. La aventura {resultar|indef|resultó} cara, pero {producir|indef|produjo} una buena historia para contar.
''', en='''Last summer something terrible happened on my trip to Rome: I lost my passport. And I needed to go back to Spain two days later.

First I went into a police station. The police officer didn't understand my Italian, but in the end he wrote a report. Then he asked me for a photo and my details.

Then I went to the consulate. A very nice woman worked there. She let me use her phone and served me a coffee while I waited. I kept calm, although I was very nervous.

The whole process began at nine and finished at five. In the afternoon I received a temporary document. I managed to get home on time!

A week later, the passport turned up: it was in the pocket of my other jacket! I didn't remember. When I took it out of the pocket, I laughed a lot. The adventure turned out to be expensive, but it produced a good story to tell.'''),
h3=dict(icon='🍫', title='La fábrica de chocolate', text='''
Mi tío [trabajar|trabaja] en una fábrica de chocolate. La fábrica [producir|produce] dos toneladas de chocolate al día y los trabajadores [mantener|mantienen] las máquinas muy limpias.

El año pasado mi tío nos [conseguir|consiguió] entradas para visitarla. La visita [comenzar|comenzaba] a las diez. Primero [entrar|entramos] en una sala enorme. Allí la guía nos [permitir|permitió] probar el chocolate y nos [servir|sirvió] un chocolate caliente. Mi hermano [sacar|sacaba] fotos de todo. Las explicaciones de la guía [resultar|resultaron] muy interesantes.

De repente [ocurrir|ocurrió] algo divertido: un gato [aparecer|apareció] encima de una máquina. Mientras todos miraban al gato, mi hermano [perder|perdió] su gorra.

Al final, la visita [terminar|terminó] con una sorpresa: la guía [escribir|escribió] nuestros nombres en una tableta de chocolate y nosotros [recibir|recibimos] una caja de bombones. Al salir, yo [pedir|pedí] trabajo en la fábrica, ¡en broma!

Todavía no [entender|entiendo] cómo mi tío no engorda. Yo siempre [recordar|recordaré] ese día y [necesitar|necesito] volver pronto.
''', en='''My uncle works in a chocolate factory. The factory produces two tonnes of chocolate a day and the workers keep the machines very clean.

Last year my uncle got us tickets to visit it. The tour began at ten. First we went into a huge room. There the guide let us taste the chocolate and served us a hot chocolate. My brother was taking photos of everything. The guide's explanations turned out to be very interesting.

Suddenly something funny happened: a cat appeared on top of a machine. While everyone was looking at the cat, my brother lost his cap.

In the end, the tour finished with a surprise: the guide wrote our names on a chocolate bar and we received a box of chocolates. On the way out, I asked for a job at the factory, as a joke!

I still don't understand how my uncle doesn't put on weight. I'll always remember that day and I need to go back soon.'''),
)

# ───────────── GRUPO 4 ─────────────
S[4] = dict(
h1=dict(icon='📚', title='El club de lectura', tense='presente', text='''
Todos los jueves mi amiga Inés {abrir|abre} las puertas de su librería para el club de lectura. Nosotros {formar|formamos} un grupo de diez personas. Cada mes {leer|leemos} una novela diferente.

Inés siempre {presentar|presenta} el libro y {traer|trae} galletas caseras. Ella {partir|parte} las galletas por la mitad y las pone en la mesa. Yo {suponer|supongo} que las hace su madre, porque son buenísimas.

En la reunión, cada persona da su opinión. Inés {aceptar|acepta} todas las opiniones, pero a veces discutimos mucho. Algunos {considerar|consideran} que una novela es aburrida y otros no lo {comprender|comprenden}.

Este mes leemos una novela sobre una escritora que {crear|crea} un mundo fantástico. En la historia, una niña {oír|oye} una voz misteriosa y se {convertir|convierte} en pájaro. Al final, el malo {caer|cae} de una torre y {morir|muere}. ¡Perdón por el spoiler!

El club {cambiar|cambia} la vida de sus miembros: muchos {lograr|logran} leer un libro al mes por primera vez. Además, cada año el club {realizar|realiza} un concurso de cuentos, y el ganador {ganar|gana} un viaje a Salamanca. La reunión {acabar|acaba} siempre a las nueve, pero nadie quiere irse.
''', en='''Every Thursday my friend Inés opens the doors of her bookshop for the book club. We form a group of ten people. Every month we read a different novel.

Inés always introduces the book and brings homemade biscuits. She breaks the biscuits in half and puts them on the table. I suppose her mother makes them, because they're delicious.

At the meeting, everyone gives their opinion. Inés accepts all opinions, but sometimes we argue a lot. Some consider a novel boring and others don't understand it.

This month we're reading a novel about a writer who creates a fantasy world. In the story, a girl hears a mysterious voice and turns into a bird. In the end, the villain falls from a tower and dies. Sorry for the spoiler!

The club changes its members' lives: many manage to read a book a month for the first time. Also, every year the club holds a short-story competition, and the winner wins a trip to Salamanca. The meeting always ends at nine, but nobody wants to leave.'''),
h2=dict(icon='📰', title='La historia de mi abuela Rosa', tense='pasado', text='''
De joven, mi abuela Rosa {leer|imperf|leía} un libro cada noche. Ella {considerar|imperf|consideraba} que los libros {abrir|imperf|abrían} la mente. En 1965 {acabar|indef|acabó} sus estudios y {aceptar|indef|aceptó} un trabajo en un periódico.

Allí {formar|indef|formó} un equipo con otras dos periodistas. Juntas {realizar|indef|realizaron} reportajes muy importantes y {lograr|indef|lograron} cambiar algunas leyes. Una vez, en un viaje a Egipto, mi abuela se {caer|indef|cayó} de un camello. ¡Ella siempre se ríe cuando lo cuenta!

Un día, el director le {presentar|indef|presentó} a un fotógrafo joven: mi abuelo. Al principio ella {suponer|indef|supuso} que era un chico arrogante, pero él le {traer|indef|trajo} flores cada día durante un mes. Al final ella {cambiar|indef|cambió} de opinión.

Después ellos {crear|indef|crearon} juntos una revista. Esa revista {ganar|indef|ganó} muchos premios y se {convertir|indef|convirtió} en la más leída de la ciudad.

Mi abuelo {morir|indef|murió} en 2010, y a mi abuela se le {partir|indef|partió} el corazón. Cuando yo era pequeño, {oír|imperf|oía} sus historias durante horas y no {comprender|imperf|comprendía} cómo una persona podía vivir tantas aventuras.
''', en='''When she was young, my grandmother Rosa read a book every night. She considered that books opened the mind. In 1965 she finished her studies and accepted a job at a newspaper.

There she formed a team with two other journalists. Together they carried out very important reports and managed to change some laws. Once, on a trip to Egypt, my grandmother fell off a camel. She always laughs when she tells the story!

One day, the editor introduced her to a young photographer: my grandfather. At first she assumed he was an arrogant guy, but he brought her flowers every day for a month. In the end she changed her mind.

Then they created a magazine together. That magazine won lots of prizes and became the most-read in the city.

My grandfather died in 2010, and my grandmother's heart broke. When I was little, I listened to her stories for hours and didn't understand how one person could live so many adventures.'''),
h3=dict(icon='👨‍🍳', title='La final del concurso de cocina', text='''
Anoche [acabar|acabó] el concurso de cocina más famoso de la tele. Este año lo [presentar|presenta] una actriz muy simpática.

En la final, los dos concursantes [crear|crearon] un menú de tres platos. Pero hubo un problema: Lucas [abrir|abrió] el horno demasiado pronto y su pastel se [caer|cayó]. Para él, eso [suponer|suponía] perder el concurso.

Pero Lucas no [aceptar|aceptó] la derrota: [partir|partió] el pastel en trozos pequeños y lo [convertir|convirtió] en un postre nuevo. Los jueces [considerar|consideraron] que era una idea genial. Cuando [oír|oímos] el resultado, toda mi familia gritó: ¡Lucas [ganar|ganó]!

Este concurso [cambiar|cambió] su vida: por fin [lograr|logró] su sueño, y el año que viene [realizar|realizará] su propio programa de cocina. Su abuela, que [morir|murió] hace dos años, le enseñó a cocinar. Lucas y ella [formar|formaban] un gran equipo en la cocina.

Ayer [leer|leí] una entrevista con Lucas y ahora [comprender|comprendo] por qué cocina con tanto amor. Si quieres, mañana te [traer|traigo] la revista.
''', en='''Last night the most famous cooking competition on TV ended. This year it's presented by a very nice actress.

In the final, the two contestants created a three-course menu. But there was a problem: Lucas opened the oven too soon and his cake collapsed. For him, that meant losing the competition.

But Lucas didn't accept defeat: he cut the cake into small pieces and turned it into a new dessert. The judges considered it a brilliant idea. When we heard the result, my whole family shouted: Lucas won!

This competition changed his life: he finally achieved his dream, and next year he'll do his own cooking show. His grandmother, who died two years ago, taught him to cook. He and she made a great team in the kitchen.

Yesterday I read an interview with Lucas and now I understand why he cooks with so much love. If you like, I'll bring you the magazine tomorrow.'''),
)

# ───────────── GRUPO 5 ─────────────
S[5] = dict(
h1=dict(icon='🎻', title='Hugo, estudiante de música', tense='presente', text='''
Hoy Hugo {cumplir|cumple} veinte años. {estudiar|Estudia} música en Sevilla y {tocar|toca} el violín en la orquesta de la universidad. La orquesta la {dirigir|dirige} una profesora argentina.

Hugo se {levantar|levanta} a las siete todos los días. Antes de clase {correr|corre} media hora por el parque y, mientras corre, {escuchar|escucha} música clásica. Le {gustar|gusta} mucho Mozart.

En clase, la profesora {explicar|explica} las piezas nuevas y los alumnos le {preguntar|preguntan} sus dudas. Hugo siempre {intentar|intenta} tocar sin errores. Si un compañero tiene problemas, él lo {ayudar|ayuda}.

Para practicar, Hugo {utilizar|utiliza} una aplicación. Con ella {descubrir|descubre} compositores nuevos cada semana. No es gratis: {pagar|paga} cinco euros al mes.

Los fines de semana, Hugo y sus amigos {jugar|juegan} al fútbol. Allí nadie lo {reconocer|reconoce} como músico. Este mes {nacer|nace} su primer sobrino, y Hugo le {ofrecer|ofrece} a su hermana un concierto en casa. Todavía no {alcanzar|alcanza} el nivel de los mejores violinistas, pero trabaja cada día para conseguirlo.
''', en='''Today Hugo turns twenty. He studies music in Seville and plays the violin in the university orchestra. The orchestra is conducted by an Argentinian teacher.

Hugo gets up at seven every day. Before class he runs for half an hour in the park and, while he runs, he listens to classical music. He really likes Mozart.

In class, the teacher explains the new pieces and the students ask her their questions. Hugo always tries to play without mistakes. If a classmate has problems, he helps him.

To practise, Hugo uses an app. With it he discovers new composers every week. It isn't free: he pays five euros a month.

At weekends, Hugo and his friends play football. Nobody there recognises him as a musician. This month his first nephew is being born, and Hugo is offering his sister a concert at home. He hasn't reached the level of the best violinists yet, but he works every day to get there.'''),
h2=dict(icon='💍', title='El anillo de la cueva', tense='pasado', text='''
Yo {nacer|indef|nací} en un pueblo pequeño de Asturias. De niño, {jugar|imperf|jugaba} en la calle con mis amigos y nosotros {correr|imperf|corríamos} por el campo todo el día.

Me {gustar|imperf|gustaban} mucho los animales. Mi abuelo me {explicar|imperf|explicaba} el nombre de cada pájaro y yo le {preguntar|imperf|preguntaba} mil cosas.

Un verano, mi abuelo y yo {descubrir|indef|descubrimos} una cueva cerca del río. Yo {intentar|indef|intenté} entrar, pero él me dijo que era peligroso. Al día siguiente él {utilizar|indef|utilizó} una linterna y entramos juntos.

Dentro, el agua nos {alcanzar|imperf|alcanzaba} casi las rodillas. Yo {levantar|indef|levanté} una piedra y encontré un anillo antiguo. Llevamos el anillo al museo. El señor que {dirigir|imperf|dirigía} el museo {reconocer|indef|reconoció} el anillo enseguida: ¡era romano!

El museo nos {ofrecer|indef|ofreció} un trabajo de verano y nos {pagar|indef|pagó} muy bien. Ese verano yo {ayudar|indef|ayudé} a limpiar piezas antiguas. Años después {estudiar|indef|estudié} Arqueología. El día que {cumplir|indef|cumplí} treinta años, volví a aquella cueva y {tocar|indef|toqué} las paredes con emoción. Mientras {escuchar|imperf|escuchaba} el ruido del río, pensé en mi abuelo.
''', en='''I was born in a small village in Asturias. As a child, I played in the street with my friends and we ran around the countryside all day.

I really liked animals. My grandfather used to explain the name of every bird to me and I used to ask him a thousand things.

One summer, my grandfather and I discovered a cave near the river. I tried to go in, but he told me it was dangerous. The next day he used a torch and we went in together.

Inside, the water came almost up to our knees. I lifted a stone and found an ancient ring. We took the ring to the museum. The man who ran the museum recognised the ring immediately: it was Roman!

The museum offered us a summer job and paid us very well. That summer I helped clean ancient objects. Years later I studied Archaeology. On the day I turned thirty, I went back to that cave and touched the walls with emotion. While I listened to the sound of the river, I thought of my grandfather.'''),
h3=dict(icon='🎂', title='El cumpleaños de la abuela', text='''
Ayer mi abuela [cumplir|cumplió] noventa años. [nacer|Nació] en 1935 en un pueblo de Galicia.

Toda la familia [ayudar|ayudó] a preparar la fiesta. Mi tío [pagar|pagó] la comida y mis primos [tocar|tocaron] música tradicional. Mi hermana y yo [utilizar|utilizamos] fotos antiguas para hacer un vídeo.

Cuando vio el vídeo, la abuela [reconocer|reconoció] a su hermana en una foto de 1950. Así [descubrir|descubrimos] que de joven ella [jugar|jugaba] al baloncesto y [correr|corría] más rápido que los chicos. La abuela nos [explicar|explicó] la historia de cada foto y nosotros la [escuchar|escuchábamos] en silencio.

Después, mi primo pequeño le [preguntar|preguntó]: «Abuela, ¿cuál es tu secreto?». Ella [levantar|levantó] su copa y dijo: «Hay que [intentar|intentar] ser feliz cada día».

Mi madre, que [dirigir|dirige] un coro, nos hizo cantar a todos. A todos nos [gustar|gustó] mucho la fiesta. Yo [estudiar|estudio] Historia y la abuela me [ofrecer|ofreció] sus diarios para mi trabajo final. Espero [alcanzar|alcanzar] su edad con tanta energía.
''', en='''Yesterday my grandmother turned ninety. She was born in 1935 in a village in Galicia.

The whole family helped prepare the party. My uncle paid for the food and my cousins played traditional music. My sister and I used old photos to make a video.

When she saw the video, Grandma recognised her sister in a photo from 1950. That's how we discovered that, when she was young, she played basketball and ran faster than the boys. Grandma explained the story of each photo to us and we listened to her in silence.

Then my little cousin asked her: "Grandma, what's your secret?" She raised her glass and said: "You have to try to be happy every day."

My mother, who conducts a choir, made us all sing. We all really enjoyed the party. I study History and Grandma offered me her diaries for my final project. I hope to reach her age with so much energy.'''),
)

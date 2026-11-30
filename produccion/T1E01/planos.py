"""Datos de producción T1E01 «La Cámara de los Sueños».

Cada plano: (dur_s, plano, cámara, personajes, acción_EN, diálogo, fmt)
- personajes: letras V=Vera F=FOCO R=Ramón L=Lucía C=Carmen T=Tito N=vecinos
- diálogo: lista de (hablante, texto). Hablante "VO-V" = voz en off de Vera.
- fmt: "V" apto para vertical, "H" solo horizontal, "G" gráfico de montaje (no IA)
"""

STYLE = (
    "Premium cinematic 3D animation, warm teal-and-amber palette, soft volumetric "
    "lighting, shallow depth of field, high detail, expressive characters, 16:9, "
    "subject centered with safe framing for vertical crop, no text, no letters"
)

CHARS = {
    "V": "Vera: 25-year-old woman, voluminous curly brown hair, hazel eyes, mustard-yellow "
         "jacket, white t-shirt, light blue jeans, small gold hoop earrings, expressive face",
    "F": "FOCO: small vintage camera-robot, orange and black body, one large camera-lens face "
         "with two glowing blue eyes, short antenna, small articulated arms, friendly",
    "R": "Don Ramón: 68-year-old man, grey beard, round glasses, worn navy suit, warm but tired expression",
    "L": "Lucía: 22-year-old barista, dark hair in a ponytail, brown apron, cheerful",
    "C": "Doña Carmen: 80-year-old woman, short white hair, lilac cardigan, pearl necklace, tender eyes",
    "T": "Tito: 30-year-old salesman, slick hair, sunglasses indoors, shiny grey suit, smug grin",
    "N": "diverse neighborhood people of all ages",
}

LOC = {
    "CAFE_NOCHE": "Exterior terrace of a cozy old neighborhood café at night, wooden chairs, string lights, "
                  "a white bedsheet hung as a screen, across the street a huge cold neon-lit chain coffee shop",
    "ESTUDIO_AMANECER": "Tiny creative film studio, film posters, cables, cheap camera, bills on the desk, "
                        "dawn golden light through the window",
    "ESTUDIO_DIA": "Tiny creative film studio, film posters, cables, cheap camera, daylight",
    "ESTUDIO_NOCHE": "Tiny creative film studio at night, desk lamp, glowing laptop, post-its on the wall",
    "CALLE_DIA": "Charming old city street by day, cozy café with wooden facade and plants, "
                 "across the street a big chain coffee shop under construction",
    "CAFE_DIA": "Interior of a cozy old café, warm wood, plants, vintage framed photos, "
                "morning window light, half-empty",
    "CAFE_LLUVIA": "Interior of a cozy old café on a rainy morning, raindrops on the windows, soft grey light "
                   "mixed with warm lamps",
    "CALLE_LLUVIA": "Old city street in the rain, wet cobblestones, a wooden bench, grey light",
    "AZOTEA": "Rooftop of an old building at sunset, city skyline, warm orange and purple sky",
    "GRAFICO": "",
}

SCENES = [
 ("E00", "Cold open: el apagón", "CAFE_NOCHE", [
  (10, "Plano general", "Grúa descendente", "N V L", "Night terrace of the café packed with neighbors waiting for a screening", [], "H"),
  (10, "Plano medio", "Fija", "V", "Vera nervously connects a projector cable to her laptop, hands trembling", [], "V"),
  (10, "Plano medio", "Cámara en mano", "L V", "Lucía rushes to Vera excited, pointing at the crowd", [("Lucía", "¡Vera! Están todos. Hasta el panadero ha cerrado antes.")], "V"),
  (10, "Primer plano", "Acercamiento lento", "V", "Vera forces a tense smile", [("Vera", "Perfecto. Sin presión. Cero presión.")], "V"),
  (10, "Plano general", "Paneo", "", "Across the street a huge neon-lit chain coffee shop with blinding lights and loud crowds", [], "H"),
  (10, "Plano detalle", "Fija", "V", "Vera's finger presses play on the laptop and the bedsheet lights up", [], "V"),
  (10, "Plano general", "Fija", "N", "The whole street suddenly plunges into darkness, a blackout, people murmuring", [("Ramón", "Vera…")], "H"),
  (10, "Primer plano", "Fija", "V", "In darkness Vera's face is lit only by the laptop glow, panicking", [("Vera", "No, no, no, no…")], "V"),
  (10, "Primer plano", "Acercamiento lento", "F V", "Two glowing blue robot eyes switch on next to Vera in the dark", [("FOCO", "¿Recuerdas lo que te dije?")], "V"),
 ]),
 ("E01", "Título", "GRAFICO", [
  (10, "Gráfico", "—", "", "MONTAJE: claqueta que se cierra + logo DameVisión · Historias que se Ven", [], "G"),
  (5, "Gráfico", "—", "", "MONTAJE: título «La Cámara de los Sueños» + rótulo «72 horas antes»", [], "G"),
 ]),
 ("E02", "El estudio de Vera", "ESTUDIO_AMANECER", [
  (10, "Plano general", "Acercamiento lento", "", "City skyline at dawn, golden sky, calm", [], "H"),
  (10, "Plano general", "Travelling a través de la ventana", "", "Camera glides through a window into the tiny studio full of film posters and bills", [], "H"),
  (10, "Plano medio", "Fija", "V", "Vera asleep on her keyboard, a notification sound wakes her with a key mark on her cheek", [], "V"),
  (10, "Primer plano", "Fija", "V", "Vera reads an email, disappointed", [("Vera", "Gracias por su propuesta, pero buscamos un perfil con más experiencia…")], "V"),
  (10, "Plano detalle", "Fija", "", "Laptop screen with rejection emails stacking up, unreadable blurred text", [("Vera", "…con más equipo… con más presupuesto.")], "V"),
  (10, "Plano medio", "Fija", "V", "Vera closes the laptop and sighs", [("Vera", "Con más todo. Genial.")], "V"),
  (10, "Plano medio", "Paneo", "V F", "Vera looks at a shelf with a dusty powered-off vintage camera-robot with dark eyes and a small paper tag", [], "V"),
  (10, "Primer plano", "Fija", "V", "Vera talks softly to the dusty robot", [("Vera", "Tú también llevas años sin trabajar, ¿eh?")], "V"),
  (10, "Plano detalle", "Cenital", "V", "Vera opens a sketchbook full of drawings of red carpets and film premieres", [], "V"),
  (10, "Plano medio", "Fija", "V", "Vera daydreams by the window, chin on her hand", [("VO-V", "Desde pequeña quise contar historias.")], "V"),
  (10, "Primer plano", "Acercamiento lento", "V", "Vera's hopeful eyes reflecting the sunrise", [("VO-V", "El problema es que nadie te deja contarlas… hasta que ya has contado una.")], "V"),
  (10, "Plano medio", "Fija", "V", "Someone knocks on the door, Vera turns surprised", [], "V"),
 ]),
 ("E03", "El encargo", "ESTUDIO_DIA", [
  (10, "Plano americano", "Fija", "R", "Don Ramón stands in the doorway, hat in hand and a tablet, looking around suspiciously", [("Ramón", "¿Usted es DameVisión?")], "V"),
  (10, "Plano medio", "Cámara en mano", "V", "Vera scrambles to hide bills from the desk", [("Vera", "¡Sí! Bueno, soy yo. Toda yo. Somos… yo. Pase.")], "V"),
  (10, "Plano medio", "Fija", "R V", "Ramón sits down and turns his tablet toward Vera", [], "V"),
  (10, "Plano detalle", "Acercamiento lento", "", "Tablet shows an old sepia photo of the café crowded in the 1980s", [], "V"),
  (10, "Primer plano", "Fija", "R", "Ramón speaks with restrained emotion", [("Ramón", "Mi mujer y yo abrimos Café con Alma hace cuarenta y dos años. Ella murió hace tres.")], "V"),
  (10, "Plano detalle", "Fija", "", "A finger swipes the tablet to a recent photo of the café half empty", [("Vera", "Lo siento mucho.")], "V"),
  (10, "Primer plano", "Fija", "R", "Ramón looks worried", [("Ramón", "El sábado abren un MegaCoffee justo enfrente. Café a un euro, luces, música.")], "V"),
  (10, "Plano medio", "Fija", "R", "Ramón explains, a bit embarrassed", [("Ramón", "Mi nieta dice que necesito un anuncio para redes. Necesitamos un anuncio para nuestra cafetería.")], "V"),
  (10, "Primer plano", "Fija", "V", "Vera asks, then freezes at the answer", [("Vera", "¿Para cuándo?"), ("Ramón", "Para el sábado.")], "V"),
  (10, "Primer plano", "Fija", "V", "Vera counts on her fingers and gulps", [("Vera", "Eso es… pasado mañana… ¿Y el presupuesto?")], "V"),
  (10, "Primer plano", "Fija", "R", "Ramón answers with dignity", [("Ramón", "Trescientos euros. Y café gratis mientras viva.")], "V"),
  (10, "Plano detalle", "Cambio de foco", "", "Bills on the desk, focus shifts to the open sketchbook of dreams", [], "V"),
  (10, "Primer plano", "Acercamiento lento", "V", "Vera clenches her fist, determined", [("Vera", "¡Acepto el reto!")], "V"),
  (10, "Plano americano", "Fija", "R", "Ramón stands up and puts his hat on", [("Ramón", "Una cosa, señorita. No quiero lástima. Quiero que la gente vuelva.")], "V"),
  (10, "Plano medio", "Fija", "V", "The door closes and Vera leans her back against it", [], "V"),
  (10, "Primer plano", "Fija", "V", "Vera breathes, overwhelmed", [("Vera", "Tres días. Trescientos euros. Una cámara de segunda mano.")], "V"),
  (5, "Primer plano", "Fija", "V", "Vera gives a nervous half smile", [("Vera", "¿Qué puede salir mal?")], "V"),
 ]),
 ("E04", "La competencia", "CALLE_DIA", [
  (10, "Plano general", "Travelling", "V", "Vera walks up the street toward the café; across the street the chain coffee shop is under construction", [], "H"),
  (10, "Plano medio", "Fija", "T R", "Tito shows his phone to Ramón at the café door", [("Tito", "Esto, don Ramón, es impacto visual. Drones, efectos, 4K.")], "V"),
  (10, "Plano detalle", "Fija", "", "Phone screen with a flashy ad: explosions, drones, slow-motion coffee splash", [], "V"),
  (10, "Plano medio", "Fija", "T", "Tito smiles like a salesman", [("Tito", "Tres mil euros y lo tiene el viernes."), ("Ramón", "No tengo tres mil euros.")], "V"),
  (10, "Plano medio", "Fija", "T V", "Tito looks Vera up and down with disdain", [("Tito", "Bueno… siempre puede ir a lo barato.")], "V"),
  (10, "Plano detalle", "Fija", "T R", "Tito hands a shiny business card to Ramón and walks away", [], "V"),
  (10, "Primer plano", "Fija", "V", "Vera watches the flashy video on her phone and shrinks", [], "V"),
  (5, "Primer plano", "Fija", "V", "Vera looks at her small camera with ironic determination", [("Vera", "Si ellos ponen drones, yo pongo… muchos drones imaginarios.")], "V"),
 ]),
 ("E05", "El caos creativo", "ESTUDIO_NOCHE", [
  (10, "Plano detalle", "Fija", "V", "Vera frantically draws storyboards of exploding coffee cups", [], "V"),
  (10, "Plano detalle", "Fija", "V", "She draws a coffee rocket flying through space", [], "V"),
  (10, "Plano detalle", "Fija", "", "A download progress bar crawling on the laptop", [], "V"),
  (10, "Plano medio", "Fija", "V", "Vera tests flashy transitions, lens flares reflecting on her face", [], "V"),
  (10, "Plano detalle", "Fija", "", "The laptop overheating, fan spinning loudly, red glow", [], "V"),
  (10, "Plano medio", "Fija", "V", "Post-it notes falling off the wall all around her", [], "V"),
  (10, "Plano detalle", "Fija", "", "Laptop screen showing a chaotic mess of spinning shapes and flares", [], "V"),
  (10, "Primer plano", "Acercamiento lento", "V", "Vera grabs her head with both hands", [("Vera", "¡Necesito algo épico! ¡Más épico!")], "V"),
  (10, "Primer plano", "Fija", "V", "Vera stares at the screen, frustrated", [("Vera", "¿Por qué no se siente épico?")], "V"),
  (10, "Plano medio", "Fija", "V", "The laptop goes PUF with a puff of smoke and the screen goes black, silence", [], "V"),
  (5, "Primer plano", "Fija", "V", "Vera deadpan in the dark", [("Vera", "…Vale. Eso sí ha sido épico.")], "V"),
 ]),
 ("E06", "Aparece FOCO", "ESTUDIO_NOCHE", [
  (10, "Plano medio", "Fija", "V", "In the dark Vera searches the shelf using her phone flashlight", [], "V"),
  (10, "Plano detalle", "Fija", "F", "The vintage camera-robot falls onto a plugged-in charger, a spark flies", [], "V"),
  (10, "Primer plano", "Acercamiento lento", "F", "The robot's lens lights up blue, eyes blink, antenna unfolds", [], "V"),
  (10, "Plano medio", "Fija", "F", "The robot shakes off dust", [("FOCO", "Sistema… iniciado. Batería: tres por ciento. Polvo: noventa y siete por ciento.")], "V"),
  (10, "Plano medio", "Fija", "V", "Vera frozen, holding a broom like a weapon", [("Vera", "¿Quién… qué… eres?")], "V"),
  (10, "Primer plano", "Fija", "F", "FOCO introduces himself warmly", [("FOCO", "Soy FOCO. Tu abuelo me programó para ayudar a quien de verdad quisiera contar historias.")], "V"),
  (10, "Plano medio", "Fija", "F", "FOCO looks at the smoking laptop", [("FOCO", "Veo que llego a tiempo.")], "V"),
  (10, "Primer plano", "Fija", "V", "Vera, amazed", [("Vera", "¿Mi abuelo hacía robots?")], "V"),
  (10, "Plano medio", "Fija", "F", "FOCO remembers fondly", [("FOCO", "Tu abuelo hacía películas de bodas con una cámara y mucha paciencia. Yo era su ayudante.")], "V"),
  (10, "Plano medio", "Fija", "F V", "Vera explains enthusiastically gesturing big", [("FOCO", "¿Qué estás intentando hacer?"), ("Vera", "Un anuncio épico para salvar una cafetería. Con drones, efectos, explosiones…")], "V"),
  (10, "Primer plano", "Fija", "F V", "Vera hesitates, unable to answer", [("FOCO", "¿Y de qué trata?"), ("Vera", "De… de café. Y de que es épico.")], "V"),
  (10, "Primer plano", "Acercamiento lento", "F", "FOCO points with his small arm", [("FOCO", "Primero, una historia.")], "V"),
 ]),
 ("E07", "La lección", "ESTUDIO_NOCHE", [
  (10, "Plano medio", "Fija", "F", "FOCO projects a blue hologram of two simple figures sharing coffee onto the wall", [], "V"),
  (10, "Primer plano", "Fija", "F", "FOCO speaks calmly in the hologram glow", [("FOCO", "La gente no recuerda efectos. Recuerda cómo la hiciste sentir.")], "V"),
  (10, "Plano medio", "Fija", "F", "The hologram shows a cold flashy ad full of explosions", [("FOCO", "Esto impresiona tres segundos.")], "V"),
  (10, "Plano medio", "Fija", "F", "The hologram changes to a grandmother smiling as she receives a cup", [("FOCO", "Esto se recuerda tres años.")], "V"),
  (10, "Primer plano", "Fija", "V", "Vera, doubtful", [("Vera", "Pero no tengo dinero para efectos…"), ("FOCO", "Perfecto. Así no te distraen.")], "V"),
  (10, "Plano medio", "Fija", "F", "FOCO counts three on his small fingers", [("FOCO", "Una historia necesita tres cosas: alguien que quiera algo, algo que se lo impida y un momento verdadero.")], "V"),
  (10, "Plano detalle", "Cenital", "V", "Vera writes quickly in her notebook", [("Vera", "Alguien… algo… momento verdadero.")], "V"),
  (10, "Primer plano", "Fija", "F", "FOCO, wise", [("FOCO", "Conecta con emociones. Y para eso hay que ir a mirar.")], "V"),
  (10, "Plano medio", "Fija", "F V", "Vera looks up curious at FOCO", [("Vera", "¿Mirar qué?"), ("FOCO", "Lo que nadie está mirando.")], "V"),
 ]),
 ("E08", "Buscando la historia", "CAFE_DIA", [
  (10, "Plano general", "Paneo lento", "", "Cozy half-empty café interior in the morning", [], "H"),
  (10, "Plano medio", "Fija", "V F", "Vera enters with a backpack, FOCO's lens peeking out", [("FOCO", "No grabes todavía. Observa.")], "V"),
  (10, "Plano medio", "Fija", "C", "Doña Carmen walks in exactly at 8 o'clock, a wall clock behind her", [], "V"),
  (10, "Plano medio", "Fija", "L C", "Lucía already serves her coffee without her asking", [], "V"),
  (10, "Plano detalle", "Fija", "L", "Lucía draws a heart in the milk foam", [], "V"),
  (10, "Primer plano", "Fija", "C", "Carmen smiles tenderly at her coffee", [], "V"),
  (10, "Plano medio", "Fija", "R", "Ramón cleans an old chipped porcelain cup that nobody uses and puts it away carefully", [], "V"),
  (10, "Plano medio", "Fija", "V L", "Vera asks Lucía quietly at the counter", [("Vera", "¿Por qué la guarda?"), ("Lucía", "Era la taza de mi abuela.")], "V"),
  (10, "Primer plano", "Fija", "L", "Lucía speaks softly, looking at her grandfather", [("Lucía", "Cada mañana, el abuelo le servía el primer café del día en esa taza. Ahora la limpia… y la vuelve a guardar.")], "V"),
  (10, "Plano medio", "Fija", "V C", "Vera sits down next to Carmen", [("Vera", "¿Cuánto tiempo lleva viniendo aquí?")], "V"),
  (10, "Primer plano", "Fija", "C", "Carmen remembers, eyes shining", [("Carmen", "Cuarenta años, hija. Aquí conocí a mi marido. Aquí lloré cuando se fue.")], "V"),
  (10, "Primer plano", "Fija", "C L", "Carmen smiles at Lucía", [("Carmen", "Aquí nunca he estado sola.")], "V"),
  (10, "Primer plano", "Acercamiento lento", "F", "FOCO in the backpack, eyes glowing brighter", [("FOCO", "Ahí está.")], "V"),
  (10, "Primer plano", "Fija", "V", "Vera, moved, whispering", [("Vera", "No es un anuncio de café. Es una cafetería con alma…"), ("FOCO", "…donde nadie toma café solo.")], "V"),
  (10, "Plano detalle", "Cenital", "V", "Vera writes a sentence in her notebook and underlines it", [("Vera", "En Café con Alma, nadie toma café solo.")], "V"),
 ]),
 ("E09", "Plan de rodaje", "ESTUDIO_NOCHE", [
  (10, "Plano cenital", "Fija", "V F", "Vera and FOCO over a simple 8-panel storyboard on the desk", [], "V"),
  (10, "Plano medio", "Fija", "F V", "Vera laughs at herself", [("FOCO", "¿Cuántos planos necesitas?"), ("Vera", "Antes tenía cuarenta y siete. Y un cohete.")], "V"),
  (10, "Primer plano", "Fija", "V", "Vera explains, confident", [("FOCO", "¿Y ahora?"), ("Vera", "Ocho. Carmen llega a las ocho. Lucía ya le tiene el café.")], "V"),
  (10, "Plano detalle", "Fija", "V", "Vera's finger moves across the storyboard panels", [("Vera", "El corazón en la espuma. Las manos de Carmen. Ramón y la taza de la abuela.")], "V"),
  (10, "Primer plano", "Fija", "F V", "Vera describes the ending with emotion", [("FOCO", "¿Qué final?"), ("Vera", "Ramón saca la taza… y le sirve en ella el primer café a Carmen.")], "V"),
  (10, "Primer plano", "Acercamiento lento", "F", "FOCO stays silent for a long moment, eyes softening", [("FOCO", "Tu abuelo habría llorado.")], "V"),
  (10, "Plano medio", "Fija", "V", "Vera puts on headphones, focused like a director", [("Vera", "Plano corto, luz cálida… luz de ventana. Sin focos. Sin drones.")], "V"),
  (5, "Primer plano", "Fija", "F", "FOCO nods proudly", [("FOCO", "Ahora estás dirigiendo.")], "V"),
 ]),
 ("E10", "En acción", "CAFE_LLUVIA", [
  (10, "Plano general", "Fija", "", "Heavy rain pouring outside the café windows, grey light", [], "H"),
  (10, "Primer plano", "Fija", "V", "Vera holding her camera, frustrated by the rain", [("Vera", "¡No! Necesitaba luz de ventana, sol, calidez…")], "V"),
  (10, "Primer plano", "Fija", "F", "FOCO looks at the window", [("FOCO", "La lluvia también cuenta historias. Gotas en el cristal, vapor del café… Acércate.")], "V"),
  (10, "Plano detalle", "Acercamiento lento", "", "Steam rising from a coffee cup against raindrops on the glass, beautiful", [], "V"),
  (10, "Plano medio", "Fija", "C", "Carmen sits stiffly in front of the camera, staring straight into the lens", [("Carmen", "¿Así? ¿Sonrío ya?")], "V"),
  (10, "Primer plano", "Fija", "F", "FOCO whispers to Vera", [("FOCO", "No la dirijas. Háblale.")], "V"),
  (10, "Plano medio", "Fija", "V C", "Vera lowers the camera and sits with Carmen", [("Vera", "Cuénteme cómo conoció a su marido.")], "V"),
  (10, "Primer plano", "Fija", "C", "Carmen relaxes, laughs, her eyes light up", [], "V"),
  (10, "Plano detalle", "Fija", "V F", "Camera battery indicator blinking red", [("Vera", "¡Me quedan treinta segundos!"), ("FOCO", "Una toma. La buena.")], "V"),
  (10, "Plano medio", "Fija", "R", "Ramón takes out his late wife's chipped cup and looks at it", [], "V"),
  (10, "Plano detalle", "Fija", "R", "Ramón pours the first coffee into the old cup for Carmen", [], "V"),
  (10, "Primer plano", "Fija", "C R", "Carmen holds Ramón's hand, Ramón's eyes are wet", [], "V"),
  (10, "Plano medio", "Fija", "L", "Lucía smiles behind the counter; the camera beeps off", [], "V"),
  (5, "Primer plano", "Fija", "V F", "Vera whispers, emotional", [("Vera", "Captura la esencia."), ("FOCO", "La has capturado.")], "V"),
 ]),
 ("E11", "La magia del montaje", "ESTUDIO_NOCHE", [
  (10, "Plano medio", "Fija", "V F", "Vera edits at a screen with a video timeline, FOCO beside her", [], "V"),
  (10, "Plano detalle", "Fija", "V F", "She adds a flashy transition, FOCO clears his throat, she deletes it", [("Vera", "Ya, ya…")], "V"),
  (10, "Plano detalle", "Fija", "", "Clips on the timeline being trimmed calmly", [], "V"),
  (10, "Primer plano", "Fija", "V", "Vera listens with headphones to the sound of rain and a spoon", [], "V"),
  (10, "Plano detalle", "Fija", "", "A soft audio waveform of piano music added to the timeline", [], "V"),
  (10, "Plano medio", "Acercamiento lento", "", "The monitor plays Carmen laughing in the café", [], "V"),
  (10, "Plano medio", "Fija", "", "The monitor plays Ramón pouring coffee into the old cup", [], "V"),
  (10, "Primer plano", "Fija", "V", "Vera has tears in her eyes", [("Vera", "Ahora cobra sentido.")], "V"),
  (10, "Primer plano", "Fija", "F", "FOCO speaks gently", [("FOCO", "El montaje no es añadir. Es quitar todo lo que no es verdad.")], "V"),
  (10, "Primer plano", "Fija", "V", "Vera smiles curiously", [("Vera", "¿Eso también te lo enseñó mi abuelo?")], "V"),
  (10, "Primer plano", "Fija", "F", "FOCO, with dry humor", [("FOCO", "No. Eso se lo enseñé yo a él.")], "V"),
 ]),
 ("E12", "La duda", "CAFE_DIA", [
  (10, "Plano medio", "Fija", "R V", "Ramón watches the ad on Vera's laptop with no expression", [], "V"),
  (10, "Primer plano", "Fija", "R", "The ad ends; Ramón remains silent and still", [], "V"),
  (10, "Plano americano", "Fija", "T", "Tito bursts in without knocking", [("Tito", "Don Ramón, última oferta: mil quinientos y le pongo un dron.")], "V"),
  (10, "Plano medio", "Fija", "T", "Tito glances at the laptop mockingly", [("Tito", "Ah… ¿lluvia y una señora? Bonito. Para un funeral.")], "V"),
  (10, "Plano general", "Fija", "N", "Through the window, the chain coffee shop installs giant lights and a queue forms", [], "H"),
  (10, "Primer plano", "Fija", "R", "Ramón speaks in a low voice, avoiding Vera's eyes", [("Ramón", "Quizá… necesito algo más moderno, señorita.")], "V"),
  (10, "Plano medio", "Fija", "V", "Vera sits on a wooden bench in the rain outside, defeated", [("Vera", "Lo sabía. Necesitaba más equipo, más efectos, más todo…")], "V"),
  (10, "Primer plano", "Fija", "F V", "FOCO peeks out of the backpack", [("FOCO", "¿Viste su cara? No tenía expresión porque estaba aguantando. Por eso dijo que no.")], "V"),
  (10, "Plano medio", "Acercamiento lento", "V", "Vera stands up in the rain, determined", [("Vera", "Entonces que no lo vea solo. Que lo vea con todo el barrio.")], "V"),
 ]),
 ("E13", "El estreno", "CAFE_NOCHE", [
  (10, "Plano general", "Grúa descendente", "N C", "The terrace full of neighbors, Carmen in the front row, the chain store blasting music across the street", [], "H"),
  (10, "Plano detalle", "Fija", "V", "Vera presses play and the street blacks out", [("Ramón", "Vera…")], "V"),
  (10, "Primer plano", "Fija", "F", "FOCO's eyes glow in the dark", [("FOCO", "Una historia no necesita equipo. Necesita a alguien que la cuente.")], "V"),
  (10, "Primer plano", "Fija", "V", "Vera realizes the projector is dead and looks at FOCO", [("Vera", "¿Puedes…?")], "V"),
  (10, "Primer plano", "Fija", "F", "FOCO's lens starts glowing like a projector", [("FOCO", "Batería al cuarenta por ciento. Lo justo para una historia.")], "V"),
  (10, "Plano general", "Fija", "F N", "A beam of light from FOCO's lens projects onto the bedsheet in the dark, crowd silhouettes", [], "H"),
  (10, "Plano medio", "Fija", "N", "Neighbors lean closer in silence to listen", [], "V"),
  (10, "Primer plano", "Fija", "C", "Carmen sees herself on the screen and puts her hand on her chest", [], "V"),
  (10, "Plano medio", "Fija", "L R", "Lucía hugs her grandfather", [], "V"),
  (10, "Primer plano", "Acercamiento lento", "R", "Ramón finally cries", [], "V"),
  (10, "Plano general", "Fija", "N", "Silence, then one clap, then the whole neighborhood applauds", [], "H"),
  (10, "Plano general", "Grúa ascendente", "N", "The lights come back, warm café glow; across the street people come out of the chain store to watch", [], "H"),
 ]),
 ("E14", "El éxito", "CAFE_DIA", [
  (10, "Plano medio", "Fija", "R V", "At night inside the café, Ramón hands Vera the old cup full of coffee", [("Ramón", "El primer café de la nueva etapa es para usted.")], "V"),
  (10, "Primer plano", "Fija", "R", "Ramón gives a big thumbs up", [("Vera", "Don Ramón… ¿entonces?"), ("Ramón", "¡Perfecto!")], "V"),
  (10, "Plano medio", "Fija", "L", "Lucía shows her phone excitedly", [("Lucía", "¡Abuelo! Doce mil visitas. Y la gente comenta: mañana voy con mi madre.")], "V"),
  (10, "Plano general", "Fija", "N", "Days later, a long morning queue at the café door", [], "H"),
  (10, "Plano medio", "Fija", "C L", "Carmen signs napkins like a movie star while Lucía draws hearts in foam", [("VO-V", "No necesité el equipo más caro. Solo necesité mirar mejor.")], "V"),
  (10, "Plano medio", "Fija", "T", "Tito walks by, sees the queue and lifts his sunglasses in disbelief", [("VO-V", "A veces, solo necesitas contar bien tu historia.")], "V"),
 ]),
 ("E15", "Cierre + teaser", "AZOTEA", [
  (10, "Plano general", "Fija", "V F", "Vera and FOCO sit on the rooftop edge at sunset, Vera sips from the old cup", [("Vera", "¿Y ahora qué?")], "V"),
  (10, "Plano detalle", "Fija", "V", "Vera's phone lights up with a new email notification, unreadable text", [], "V"),
  (10, "Primer plano", "Fija", "V F", "Vera smiles at FOCO", [("Vera", "Y ahora… ¡a por el siguiente!"), ("FOCO", "Voy a necesitar más batería.")], "V"),
  (10, "Plano general", "Alejamiento lento", "V F", "Silhouettes of Vera and FOCO against the sunset over the city", [("VO-V", "Las grandes ideas merecen verse.")], "H"),
  (5, "Gráfico", "—", "", "MONTAJE: rótulo «Próximo episodio: La luz que lo cambió todo»", [], "G"),
 ]),
 ("E16", "Logo y llamada", "GRAFICO", [
  (10, "Gráfico", "—", "", "MONTAJE: logo DameVisión + «Suscríbete»", [], "G"),
  (5, "Gráfico", "—", "", "MONTAJE: FOCO guiña un ojo en la esquina (reutilizar clip E06)", [], "G"),
 ]),
]

# Shorts 9:16: (nombre, escena_inicio, escena_fin) — se cortan del máster vertical
SHORTS = [
    ("01_el_apagon", "E00", "E00"),
    ("02_y_de_que_trata", "E06", "E06"),
    ("03_tres_cosas_historia", "E07", "E07"),
    ("04_la_taza_de_la_abuela", "E08", "E08"),
    ("05_no_la_dirijas", "E10", "E10"),
    ("06_montar_es_quitar", "E11", "E11"),
    ("07_el_estreno", "E13", "E13"),
]

VOICES = {
    "Vera": "Mujer 25 años, español de España, cálida, rápida, se ríe de sí misma",
    "VO-V": "Misma voz de Vera, narración íntima, más pausada",
    "FOCO": "Voz robótica suave y grave, calmada, humor seco (ligero filtro metálico)",
    "Ramón": "Hombre 68 años, grave, pausado, orgulloso",
    "Lucía": "Mujer 22 años, alegre, directa",
    "Carmen": "Mujer 80 años, tierna, voz suave y algo temblorosa",
    "Tito": "Hombre 30 años, comercial exagerado, sonrisa en la voz",
}

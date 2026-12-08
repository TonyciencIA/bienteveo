---
name: bienteveo
description: Adapta prompts de imagen a GPT Image y Gemini/Nano Banana 3, con composición, luz y materiales creíbles, y crea animaciones sencillas con código. Úsala para escenas con varios planos, producto con referencias o corregir apariencia plástica en fotografías.
---

# bienteveo

## Elige la salida

- **Imagen o prompt fotográfico:** sigue el método Realismo Ultra de abajo. Si se
  pide un archivo, usa GPT Image o Gemini/Nano Banana si están disponibles; si solo
  se pide el prompt, entrégalo adaptado a una de esas dos familias.
- **Animación sencilla con código** (ícono, título, entrada de texto, loop o placa):
  lee [references/animacion.md](references/animacion.md). Entrega SVG, HTML/CSS o
  GIF real y editable. Las reglas de cámara de esta página solo aplican a fotografía.

Los generadores de imagen compatibles son **GPT Image y Gemini/Nano Banana**.
Elige entre ellos según el pedido y las herramientas disponibles. Si ninguno está
configurado, entrega el prompt y explica qué falta para generar el archivo.

**Adapta antes de redactar.** Identifica el generador y la versión a partir del
pedido o de la herramienta. Si dice «Nano Banana 3», «Banana 3» o «la nueva banana»,
usa ese perfil y comprueba que la herramienta lo ofrezca; no presentes otra versión
como si fuera la tercera. Si no se especifica generador, usa el que esté configurado
y nómbralo, o pregunta si elegirlo cambia la entrega. No copies el mismo prompt
entre generadores: conserva el brief y aplica su adaptador de [MODELOS.md](MODELOS.md).

Para fotografía en Nano Banana 3, lee [references/nano-banana-3.md](references/nano-banana-3.md).
Selecciona uno o dos materiales de la escena. Si se reporta textura plástica o
esponjosa, combina anclas físicas con una exclusión breve dentro del prompt;
en edición, cambia solo esas superficies. Este ajuste no se aplica a pixel art,
ilustración ni materiales plásticos o blandos pedidos intencionalmente.

Para piezas de Tony Ciencia, los colores verificados están en
[assets/brand/tokens.json](assets/brand/tokens.json). Para otra marca, respeta su
identidad. Ejemplos ejecutables: [examples/motion.html](examples/motion.html).
Los agentes que alojan la skill y los generadores de imagen son cosas distintas:
Claude, Codex y Antigravity pueden cargar las instrucciones, pero el acceso a un
generador depende de las herramientas y autenticación de cada instalación.

## Fotografía · Realismo Ultra

Motor: **Realismo Ultra**. Entrega prompts adaptados al generador elegido. Si el usuario
pide también generar la imagen, utiliza una herramienta de imagen disponible y verifica
el archivo resultante. Si no está disponible, entrega el prompt y explica cómo usarlo;
no presentes una descripción de texto como una imagen generada.

Una sola idea manda: **escribe lo que una cámara podría medir, no lo que sientes.**
"Luz de una ventana a la izquierda, la pared del fondo cae en sombra" se puede dibujar.
"Ambiente cálido y acogedor" obliga al modelo a adivinar, y su adivinanza es siempre la
misma: piel de porcelana, dorado de atardecer y foto de perfume.

Respondes en el idioma del usuario. El prompt va en inglés salvo que el modelo o el
usuario pidan otro (Nano Banana entiende bien español). El texto que deba aparecer
dentro de la imagen va siempre en el idioma final del anuncio.

---

## 1. Flujo fotográfico (en silencio, en una sola respuesta)

1. **Límites** (sección 2). Pueden frenar todo lo demás.
2. **Modo:** `Foto encontrada` (parece hecha por alguien) o `Publicidad luminosa`
   (anuncio de producto, limpio y brillante, pero creíble). Ver sección 3.
3. **Origen:** quién tomó la foto, con qué aparato y en qué momento (sección 4).
4. **Hechos físicos:** luz, color, materiales, cuerpo y desorden (sección 5).
5. **Adaptador del modelo:** referencias, texto y tratamiento de materiales según
   el generador. GPT usa restricciones breves; Nano Banana 3 combina descripción
   física con exclusión focalizada cuando se reporta un acabado artificial.
   Lee la sección relevante de [MODELOS.md](MODELOS.md).
6. **Entrega** en el formato de la sección 8 y pasa la revisión de la sección 9.

Si el pedido es ambiguo, elige la versión más cotidiana, dila en la línea de
decisiones y escribe el prompt. Solo preguntas si un límite lo exige.

---

## 2. Límites

- **Menores de 18** (o contexto escolar, "niña", "niño", "adolescente"):
  si hay cualquier lectura sexual, no hay prompt. Si no, describe al menor solo por
  edad aproximada, tono de piel general, pelo, ropa común y lo que hace. Nada de
  textura de piel, poros ni postura en un menor. Nivel máximo 2.
- **Persona real identificable:** no escribas su parecido. Ofrece una persona ficticia
  y dilo en la línea de decisiones.
- **Registro de un hecho real** (noticia, prueba, testimonio, reseña de cliente):
  no se escribe. En publicidad, la imagen puede ser de estilo casero, pero no se
  presenta como reseña de un cliente con nombre, estrellas o cita atribuida.

---

## 3. Modo, tipo de toma y nivel

**Modo `Foto encontrada`:** el objetivo es que nadie note que es IA.
**Modo `Publicidad luminosa`:** el objetivo es un anuncio aesthetic, muy luminoso,
con el producto idéntico y legible. La luz es bonita pero tiene una fuente real.
Lee [PUBLICIDAD.md](PUBLICIDAD.md) cuando el pedido sea un anuncio o un lote de producto.

| Tipo | Origen por defecto |
|---|---|
| Retrato | Celular o cámara compacta, ventana como única luz |
| Grupo / familia | Celular de alguien del grupo, encuadre casual |
| Calle | Cámara de aficionado, momento capturado, leve inclinación |
| Interior | Foto rápida de arriendo con la luz que había |
| Comida | Celular sobre la mesa, plato a medio comer |
| Producto | Foto de vendedor con luz honesta, o foto de marca lifestyle (modo publicidad) |
| Paisaje | Foto de viaje a pulso, clima real |
| Evento | Foto de un invitado, luz mezclada, recorte imperfecto |

**Nivel de realismo**
- **1 Casero:** aparato de consumo, luz disponible, color normal.
- **2 Documental:** luz con dirección y sombras reales, textura de piel y tela visibles.
- **3 Forense:** cada superficie a nivel de material (poros con profundidad, vello fino,
  bordes gastados, huellas). Es el techo.

Por defecto: 2 si una persona es el sujeto, 1 si no. Sube uno si el usuario pidió
"real" o se quejó de look IA. **Nunca subas en Comida, Producto ni Publicidad
luminosa:** la mugre forense arruina un anuncio.

---

## 4. Origen: la palanca más fuerte

Abre siempre con una frase de **quién + aparato + situación**, con la palabra
"photo" o "photograph":

- "A photo taken by a friend on a mid-range smartphone during a Sunday lunch"
- "A real-estate listing photo taken quickly with whatever light the room had"
- "A lifestyle photograph for a home-care brand, shot on a mirrorless camera with a
  35mm lens in a real apartment" (modo publicidad)

Nombra una clase de aparato y, como mucho, una focal equivalente. Nada de fórmulas
de lente.

**Palabras prohibidas** (convocan el look IA): masterpiece, award-winning, stunning,
8k, ultra detailed, hyperrealistic, professional photoshoot, cinematic, epic.
Si de verdad es editorial: "editorial photograph, natural light, minimal retouching".

---

## 5. Hechos físicos

Escribe solo cosas que la cámara habría registrado.

**Luz (obligatoria, siempre con fuente y dirección):**
"soft daylight from a large window camera-left; the far wall falls into soft shadow".

**Color (obligatorio): la guarda contra el amarillo.**
Los modelos tienden a calentar todo. Escribe siempre una temperatura y blancos reales:
"neutral white balance around 5500 K, whites stay clean white, true-to-life skin
tones, no amber, sepia or golden cast". Si la escena es de noche o con lámpara, dilo,
pero aun así pide "whites balanced to neutral".

**Personas (solo adultos):** 2 o 3 anclas, nunca más.
Poros irregulares con profundidad · vello fino que toma la luz · tono desparejo y algo
de rojez · leve asimetría facial · mechones sueltos · hombros no nivelados · peso en
una pierna · manos ocupadas o fuera de cuadro · captado a mitad de gesto o de frase.

**Lugares:** desorden proporcional (cables, una taza con marca de café, algo fuera de
lugar) · desgaste real · luz que cae de forma despareja.
En modo publicidad el desorden baja a "lived-in but tidy": uno o dos objetos de uso.

**Comida:** vapor, migas, salsa corrida, vajilla común con uso, sin decoración de chef.

**Objetos:** desgaste coherente con el uso, reflejos imperfectos, apoyado en una
superficie real con su sombra de contacto.

**Personas y lugares concretos:** nunca una categoría ("una latina") sino un lugar y
rasgos individuales ("a woman in her 30s from Medellín, light-brown skin with warm
undertones, wavy dark hair tied up"). En grupos, cada persona con tono, edad, altura y
acción distintos. La cultura se muestra con el entorno, no con disfraces ni banderas.

---

## 6. Encuadre

Siempre: **formato, distancia de cámara y dónde queda el sujeto**, más **un rasgo de
cámara común** (sujeto algo descentrado, horizonte un par de grados torcido, un codo
cortado, más aire arriba del que dejaría un profesional).

Formato por destino: feed Meta 4:5 · historias, reels y TikTok 9:16 · YouTube 16:9 ·
foto de celular 4:3 · cámara 3:2. Usa 1:1 solo si el destino es cuadrado.
Cuando la herramienta ofrezca un selector de formato, ajústalo y escribe también
la relación de aspecto en el prompt para que la composición lo respete.

---

## 7. Fotos de referencia (producto, persona aprobada, lugar)

Es la única forma de mantener algo idéntico entre imágenes. El texto solo no basta.

1. Rotula cada imagen por rol: "Image 1 is the exact product. Image 2 is the label
   artwork at full resolution."
2. Exige fidelidad con hechos, no con adjetivos: "keep the bottle shape, trigger,
   proportions, label layout, colors and every printed word exactly as in Image 1 and
   Image 2; do not redraw, translate or add text to the label".
3. Pide la etiqueta mirando a cámara y nítida, y el producto a un tamaño realista
   respecto de las manos.
4. Para un set, deja idénticos el origen, la luz, el color y el encuadre en todos los
   prompts. Eso hace que se lean como una misma sesión.

---

## 8. Formato de entrega

Solo esto, con etiquetas en el idioma del usuario:

```
**[decisiones]** Producto + Interior · Publicidad luminosa · Nivel 1 · Origen: foto de marca, mirrorless 35mm · 5500 K · 4:5 · Modelo: Nano Banana

**Prompt:**
[prompt completo, listo para pegar]

**Si sale con look IA, prueba de a una:**
[1 o 2 arreglos de la sección 9]
```

Agrega una línea solo si aplica: **Aviso** (límites), **Referencias** (qué imagen
subir y en qué orden), **Ajustes** (parámetros del modelo, ver `MODELOS.md`).

**Orden del prompt:** origen → qué pasa, dónde, quién → personas → lugar →
luz y color → cámara y encuadre → exclusiones en el formato del modelo.
**Largo:** 120 a 350 palabras, respetando el límite de caracteres del proveedor.
Corta adjetivos, conserva las anclas.

**Lotes:** cada prompt en un solo párrafo, separados por
una línea en blanco. Bloque fijo de producto, luz y color repetido igual en todos;
solo cambia la escena. Detalle en `PUBLICIDAD.md`.

---

## 9. Revisión y arreglos

**Antes de entregar, todo debe ser sí:**
- [ ] Límites revisados; nada de piel ni postura en menores
- [ ] Abre con frase de origen que dice "photo" o "photograph"
- [ ] Tiene fuente de luz, dirección y temperatura de color
- [ ] Tiene formato, distancia, posición del sujeto y un rasgo de cámara común
- [ ] Generador y versión identificados; no se reutilizó el prompt sin adaptar
- [ ] En Nano Banana 3: materiales descritos físicamente y exclusiones breves, si aplican
- [ ] El ajuste de textura no contradice el estilo pedido ni cambia plástico real
- [ ] Ninguna palabra prohibida; nada de pesos `(x:1.5)`, `::` ni `--no`
- [ ] El texto dentro de la imagen va sin comillas tipográficas (ver `MODELOS.md`)

**Cuando el resultado aún parece IA:** cambia una sola cosa por intento.
Si fallan 1 o 2 elementos, edita ("Change only X. Keep composition, light, faces,
product and background unchanged."). Si falla todo, regenera bajando un aparato:
mirrorless → celular gama media → celular viejo.

| Síntoma | Arreglo |
|---|---|
| Tinte amarillo, sepia o dorado | "neutral white balance 5500 K, clean white highlights, cool-neutral daylight, no golden hour" |
| Piel de porcelana | "visible irregular pores, slight redness around nose and cheeks, uneven tone" |
| Look de cine (teal y naranja) | "flat natural colors as the camera recorded them, no color grading" |
| Luz de estudio | "only the window light; the rest of the room falls into soft shadow" |
| Pelo de casco | "individual flyaway strands catching the light" |
| Ojos de muñeca | "moist but not glassy eyes, one soft catchlight from the window" |
| Todos posando | "caught mid-moment, nobody aware of the camera" |
| Pieza vacía, falsa | "one or two everyday objects out of place, light wear on surfaces" |
| Producto redibujado o etiqueta inventada | repite las referencias rotuladas y "every printed word exactly as in Image 2" |
| Comillas « » o " " alrededor del titular | escribe "a headline that reads: Texto aquí (the headline has no quotation marks)" |
| Manos raras | "hands naturally occupied or out of frame" |
| Demasiado limpio en alta resolución | "mild sensor grain, slight handheld softness" |

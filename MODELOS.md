# Adaptadores por modelo

Usa el método de [SKILL.md](SKILL.md) y lee solo el adaptador del generador de destino.
Estas son pautas de redacción; las versiones, opciones y precios pueden cambiar.
Antes de afirmar un parámetro de API, un costo o una función específica de una versión,
verifica la documentación del proveedor. Si no se conoce el modelo exacto, entrega
un prompt y evita inventar parámetros.

## Tres rutas principales

| Ruta | Qué comprobar antes de generar | Qué conservar del brief |
|---|---|---|
| Gemini / Nano Banana | Modelo de imagen exacto y si acepta las referencias o la edición solicitadas | Escena, roles de los adjuntos, texto literal y color |
| FLUX | Familia, versión y proveedor; cada endpoint admite controles distintos | Acción, relaciones físicas, luz y materiales |
| GPT Image | Herramienta integrada o API y sus opciones efectivas | Composición, restricciones concretas y cambios en edición |

Nano Banana es la familia de generación de imágenes de Gemini. No es el nombre
del agente que carga la skill. Claude, Codex y Antigravity pueden redactar estos
prompts; generar requiere la herramienta del proveedor correspondiente.

Mantén la intención de la escena al cambiar de proveedor, pero no copies sus
parámetros como si fueran intercambiables. Registra el identificador del modelo
si está disponible; si la herramienta integrada no lo informa, indica eso.

## Gemini / Nano Banana

- Comprueba el modelo de imagen disponible en el momento. Usa la documentación
  actual para elegir versión y funciones; no fijes una versión por el nombre
  comercial Nano Banana. En Gemini web, verifica el modo de imagen seleccionado.
- Describe la escena en prosa: origen de la foto, acción, materiales, luz y encuadre.
- Expresa los estados deseados en positivo: una calle vacía, una sola manivela,
  colores tal como los registraría la cámara y superficies sin texto añadido.
- Incluye fuente y dirección de luz, temperatura de color y blancos neutros.
  Por ejemplo: neutral white balance around 5500 K; whites stay clean white.
- Rotula los adjuntos por función: Image 1 is the exact product. Image 2 is a
  generated composition reference. Una imagen generada no valida el producto real.
- Para texto en imagen, da una frase corta, posición y tipografía. Formato útil:
  a headline that reads: El olor vive en la tela (the headline has no quotation marks).
- Escribe la relación de aspecto en el prompt y ajústala en la interfaz si ofrece selector.
- Para editar, especifica el cambio y lo que permanece: Change only the wall color;
  keep composition, product, lighting and background unchanged.

Usar Gemini CLI no implica tener una herramienta de imagen configurada. Comprueba
herramientas y autenticación antes de prometer un archivo. Gemini web y una API
facturada son rutas distintas.

[Documentación de imagen de Gemini](https://ai.google.dev/gemini-api/docs/image-generation)
· [Ayuda de Gemini web](https://support.google.com/gemini/answer/14286560)

## Imagen

- Redacta un prompt concreto: sujeto, contexto, luz y encuadre. El inglés es una
  opción práctica; conserva en el idioma final cualquier texto que deba verse.
- Prefiere estados deseados dentro del prompt. Usa un campo negativo únicamente
  si el modelo y la interfaz elegidos lo ofrecen.
- Mantén la referencia de temperatura de color y blancos neutros.
- Para producto idéntico, verifica que el modo elegido acepte las referencias
  necesarias; el texto por sí solo no garantiza forma ni etiqueta.

[Documentación de Imagen](https://ai.google.dev/gemini-api/docs/imagen)

## Veo

- Divide la acción por tiempos: 0–2 s, 2–5 s, 5–8 s, adaptados a la duración real.
  Incluye plano, movimiento de cámara y acción en cada tramo.
- Describe ambiente y efectos de audio. Si la voz se añade después, pide
  explícitamente no voices, no dialogue, no narration, no music.
- Atribuye el diálogo si lo hay y aclara si debe aparecer subtitulado.
- Para un producto concreto, usa un primer cuadro o referencias cuando el modo lo
  permita. Revisa que la forma se mantenga durante el movimiento.
- Ajusta la locución al ritmo y duración del clip; comprueba el resultado hablado.

[Documentación de Veo](https://ai.google.dev/gemini-api/docs/video)

## FLUX

- En Cloudflare Workers AI, lee [references/flux-cloudflare.md](references/flux-cloudflare.md).
  La [prueba de seis imágenes](docs/prueba-flux.md) recoge resultados observados,
  tiempos y fallos; es una primera comparación, no un ranking universal.
- Usa lenguaje natural con el sujeto primero y hechos físicos medibles.
- Prioriza estados deseados: ventana como única luz, colores normales, una calle
  vacía. No asumas que todos los modelos tienen un campo de prompt negativo.
- Define blancos neutros y temperatura de color cuando el color sea importante.
- En edición, especifica qué cambia y qué queda igual. Para producto, usa las
  referencias admitidas por la versión y describe fidelidad de forma, color y texto.
- Si la interfaz ofrece un modo raw, guidance u otros controles, verifica sus
  nombres y rangos antes de recomendarlos.

[Documentación de Black Forest Labs](https://docs.bfl.ai/)

## GPT Image

- Si existe una herramienta integrada de imagen, usa sus controles reales. Si
  el usuario pide la API, consulta el esquema de esa versión. No supongas que
  la suscripción del chat cubre llamadas a una API facturada.
- Abre con photo o photograph y el origen de la toma.
- Separa sujeto, acción y planos de profundidad. Para interacciones, explica dónde
  se apoya cada objeto y qué mano realiza cada acción.
- Usa una línea final Constraints: con unas pocas exclusiones concretas, por ejemplo:
  No studio lighting. No color grading. No beauty retouching. No text or watermark.
- Para consistencia de producto o persona, usa una referencia admitida por la
  herramienta. No prometas reproducibilidad por semilla sin verificarla.
- El formato del archivo, la resolución y la transparencia se configuran según la
  herramienta disponible. No traslades parámetros de API a una interfaz que no los tiene.
- Si una herramienta rechaza la solicitud, lee el motivo y respeta sus límites;
  no acumules reintentos para eludir un rechazo.

[Documentación de OpenAI Images](https://platform.openai.com/docs/guides/image-generation)

## Comparación rápida

| Familia | Redacción | Referencias | Texto | Revisar |
|---|---|---|---|---|
| Gemini / Nano Banana | Prosa narrativa y estados deseados | Según modo disponible | Corto, posición y tipografía explícitas | Color y fidelidad del producto |
| Imagen | Escena concisa y física | Según modo disponible | Según modelo | Luz y encuadre |
| FLUX | Lenguaje natural y estados deseados | Según versión | Frases cortas | Materiales y color |
| GPT Image | Foto explícita y restricciones breves | Según herramienta | Literal y situado | Manos, objetos y retoque |
| Veo | Acción por tiempos | Según modo disponible | Diálogo atribuido | Continuidad y audio |

# GPT Image y Gemini / Nano Banana 3

Estos son los dos generadores compatibles con Bienteveo. Usa el método de
[SKILL.md](SKILL.md) y el adaptador correspondiente al elegido por el usuario.

Claude Code, Codex y Antigravity son los agentes que pueden cargar la skill.
El acceso al generador depende de las herramientas configuradas en cada entorno.
Si no hay acceso, entrega el prompt listo para copiar y explica qué falta.

## Antes de generar

| Familia | Qué comprobar | Qué conservar del brief |
|---|---|---|
| GPT Image | Herramienta integrada o API y controles de la versión disponible | Composición, acción, restricciones y cambios de edición |
| Gemini / Nano Banana 3 | Versión real, referencias admitidas y materiales de la escena | Escena, roles de los adjuntos, texto literal, color y superficie física |

Mantén la intención al cambiar entre ambos, pero adapta las instrucciones y los
parámetros a la herramienta real. Registra el modelo exacto cuando esté disponible;
si una herramienta integrada no lo informa, indícalo. Verifica funciones y costos
en la documentación del proveedor antes de afirmar opciones específicas.

## GPT Image

- Conserva la redacción breve si ya funciona en GPT. No le añadas automáticamente
  el bloque de materiales diseñado para corregir una salida de Nano Banana 3.
- Si existe una herramienta integrada de imagen, usa sus controles reales. Si
  el usuario pide la API, consulta el esquema de esa versión. No supongas que
  la suscripción del chat cubre llamadas a una API facturada.
- Para fotografía, abre con `photo` o `photograph` y el origen de la toma.
- Separa sujeto, acción y planos de profundidad. En interacciones, explica
  dónde se apoya cada objeto y qué mano realiza cada acción.
- Usa una línea final `Constraints:` con pocas exclusiones concretas:
  `No studio lighting. No color grading. No beauty retouching. No text or watermark.`
- Para conservar producto o persona, adjunta una referencia admitida y define
  qué debe permanecer igual. No prometas identidad exacta solo con texto.
- En edición, especifica el cambio y lo que permanece:
  `Change only the wall color; keep composition, product, lighting and background unchanged.`
- Configura formato, resolución y transparencia según la herramienta disponible.
  No traslades parámetros de API a una interfaz que no los ofrece.
- Si una herramienta rechaza la solicitud, respeta el motivo y sus límites.

[Documentación de OpenAI Images](https://developers.openai.com/api/docs/guides/image-generation)

## Gemini / Nano Banana 3

Nano Banana es la familia de generación de imágenes de Gemini. Comprueba el
modelo disponible en el momento; el nombre comercial no identifica por sí solo
una versión, sus controles ni su disponibilidad.

La documentación actual identifica **Nano Banana 3** como
`gemini-nano-banana-3`. Comprueba que sea la versión seleccionada en la herramienta.
El ajuste de materiales de esta skill es una propuesta para probar a partir del
problema reportado; no atribuyas a Google una solución garantizada.

Lee [el perfil de Nano Banana 3](references/nano-banana-3.md) para adaptar una escena,
corregir acabado plástico o esponjoso y mantener la composición en una edición.

- Describe la escena en prosa: origen de la foto, acción, materiales, luz y encuadre.
- Prioriza estados físicos deseados: una calle vacía, una sola manivela,
  materiales con su reflectancia real y colores registrados por la cámara.
  Si hay un fallo concreto, añade una exclusión corta integrada en lenguaje
  natural; no una lista indiscriminada de defectos.
- Incluye fuente y dirección de luz, temperatura de color y blancos neutros:
  `neutral white balance around 5500 K; whites stay clean white`.
- Rotula los adjuntos por función: `Image 1 is the exact product. Image 2 is a
  generated composition reference.` Una imagen generada no valida el producto real.
- Para texto, da una frase corta, posición y tipografía. Por ejemplo:
  `a headline that reads: El olor vive en la tela (the headline has no quotation marks)`.
- Escribe la relación de aspecto en el prompt y configúrala en la interfaz si
  ofrece selector. En Gemini web, comprueba que esté activo el modo de imagen.
- En edición, define el único cambio y lo que se conserva, igual que en GPT Image.
- No inventes un parámetro `negative_prompt`. El texto de exclusión va dentro del
  prompt, salvo que el proveedor documente expresamente un campo distinto.

Una CLI de texto no implica tener un generador de imágenes configurado. Comprueba
las herramientas y la autenticación antes de prometer un archivo. Gemini web y
una API facturada tienen accesos y condiciones distintos.

[Documentación de imagen de Gemini](https://ai.google.dev/gemini-api/docs/image-generation)
· [Ayuda de Gemini web](https://support.google.com/gemini/answer/14286560)

## Qué revisar en ambos

Manos y objetos separados, apoyos físicos, sombras de contacto, texto literal,
escala del producto, dirección de luz y blancos neutros. Cambia una cosa por
intento. Las animaciones de código tienen su propia guía en
[references/animacion.md](references/animacion.md).

# Adaptadores por modelo

Lo de `SKILL.md` vale para todos. Aquí está solo lo que cambia según el modelo.
**Vigencia:** revisado en diciembre de 2026. Si el usuario nombra una versión más nueva,
verifica en la documentación oficial los parámetros antes de afirmarlos.

---

## Nano Banana · Gemini Image (Google Flow, Gemini, AI Studio, Vertex)

Incluye Gemini 2.5 Flash Image, Gemini 3 Pro Image y las versiones que Flow muestra
como "Nano Banana 2.x".

- **Prosa narrativa, no lista de palabras.** Describe la escena como se la contarías
  a un fotógrafo. Entiende español; el inglés suele dar algo más de precisión.
- **Exclusiones en positivo.** Funciona peor "no cars" que "an empty street". Cambia
  cada exclusión por el estado deseado: "the surface is clear except for the bottle",
  "the only text in the image is the headline".
- **Guarda de color siempre.** Es el modelo que más calienta las imágenes: pon la
  temperatura en Kelvin y "whites stay clean white" en cada prompt.
- **Referencias:** acepta varias imágenes. Rotúlalas por rol ("Image 1 is…") y
  pide fidelidad de forma, etiqueta y texto. Para producto, sube la foto del envase y
  la etiqueta plana en alta resolución.
- **Texto dentro de la imagen:** lo escribe bien. **No uses comillas de ningún tipo**
  alrededor del texto (« », " ", ' '): el modelo las dibuja. Formato que funciona:
  `a bold sans-serif headline at the top that reads: El olor vive en la tela (the
  headline has no quotation marks)`. Una sola frase corta por imagen.
- **Formato:** se elige en la interfaz (4:5, 9:16, 16:9…). Repítelo en el prompt.
- **Edición:** conversacional. "Change only X; keep everything else identical."
- **Flow:** imágenes con Nano Banana no gastan créditos; el nivel de "thinking" alto
  mejora la fidelidad de etiquetas. Las imágenes llevan marca SynthID.

## Imagen (Google)

- Prompt en inglés, descriptivo y concreto; respeta mejor prompts cortos y ordenados
  (sujeto → contexto → luz → cámara).
- No usa imágenes de referencia de producto como Nano Banana: para envases reales,
  prefiere Nano Banana.
- Exclusiones: en positivo dentro del prompt. Si tu versión ofrece un campo de prompt
  negativo, pon ahí las exclusiones como lista simple de sustantivos.
- Misma guarda de color que Nano Banana.

## Veo (video de Google, en Flow o API)

- Estructura por tiempos: `0-2 s: … 2-5 s: … 5-8 s: …`, con plano, movimiento de
  cámara y acción en cada tramo.
- **Audio explícito:** describe el ambiente y los efectos. Si la voz va aparte
  (ElevenLabs), escribe "no voices, no dialogue, no narration, no music" o el modelo
  inventa diálogo.
- Diálogo, si lo quieres: entre comillas y atribuido ("she says: …"). Pide "no
  subtitles" para que no los queme.
- **Producto:** en modo Ingredientes el envase cambia con facilidad. Para fidelidad
  usa Frames con una imagen aprobada como primer cuadro, o acepta que cambie la forma.
- 8 s de clip caben en 15 a 18 palabras de locución.

## FLUX (Black Forest Labs)

- **Prosa natural, sujeto primero.** El codificador entiende frases completas; las
  listas de etiquetas rinden peor.
- **Sin prompt negativo.** FLUX no tiene campo negativo y escribir "no X" puede
  sembrar X. Todo en positivo.
- **FLUX 1.1 Pro Ultra:** el modo `raw` da el look más natural de foto encontrada;
  úsalo para el modo `Foto encontrada`.
- **FLUX.1 dev / schnell:** una guía (guidance) baja suele verse más natural y una alta
  más "plástica". Prueba valores bajos primero y sube solo si no obedece.
- **FLUX.1 Kontext (edición):** instrucción directa: "Change the wall color to white
  while keeping the person, pose, lighting and framing unchanged". Nombra lo que se
  conserva.
- **FLUX.2:** admite varias referencias y prompts estructurados; los colores de marca
  se pueden dar en hexadecimal ("the cap is #5C3A21").
- Texto en imagen: frases cortas, sin comillas tipográficas, y posición explícita.

## GPT Image (OpenAI: ChatGPT Images, gpt-image-*)

- Pide explícitamente "a photo" o "a photograph".
- **Exclusiones:** una línea final `Constraints:` con 3 a 5 exclusiones literales
  ("No studio lighting. No color grading. No retouching. No text or watermark.").
  Más de cinco compiten entre sí.
- En la API: salida `jpeg`, borrador en calidad baja o media y final en alta; ambos
  lados del tamaño múltiplos de 16. Tras un bloqueo de moderación, reescribe; nunca
  repitas igual.
- No hay semilla documentada: para la misma persona entre imágenes, usa una imagen
  aprobada como referencia rotulada.

---

## Tabla rápida

| | Nano Banana | Imagen | FLUX | GPT Image |
|---|---|---|---|---|
| Estilo de prompt | prosa | prosa corta | prosa, sujeto primero | prosa |
| Exclusiones | en positivo | positivo o campo negativo | solo positivo | línea `Constraints:` |
| Referencias de producto | sí, varias | no | FLUX.2 / Kontext | sí (edición) |
| Texto en imagen | muy bueno, sin comillas | bueno | bueno, corto | bueno |
| Riesgo típico | tinte amarillo, comillas dibujadas | look de stock | plástico con guía alta | porcelana, grade de cine |

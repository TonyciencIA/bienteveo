# Nano Banana 3 · materiales fotográficos, sin acabado de utilería

Este perfil adapta el brief al generador. Responde a la apariencia plástica o
esponjosa reportada al trasladar prompts que funcionaban en GPT Image.
Las frases siguientes son propuestas de Bienteveo para probar, **sin una prueba
visual comparativa de Nano Banana 3 ejecutada en este repositorio**.

## Modelo y selección

La documentación actual de Google identifica Nano Banana 3 como
`gemini-nano-banana-3`. La disponibilidad depende de la herramienta. Si no puedes
verificar la versión real, indícalo y entrega el prompt para esa versión sin
afirmar que ya la ejecutaste.

La guía de Google recomienda concretar la escena y describir la ausencia de un
elemento mediante el resultado deseado. También describe edición conversacional
localizada. Esta base documental es distinta de nuestras hipótesis sobre texturas.

[Fuente oficial de modelo y pautas](https://aistudio.google.com/docs/image-generation)
· Verificado el 8 de diciembre de 2026.

## Construye el prompt según el material

Conserva sujeto, acción, planos, iluminación y formato del brief. Elige **uno o dos**
materiales protagonistas. Describe rasgos que se verían a esa distancia, evitando
convertir toda la escena en macrofotografía o exagerar el grano.

| Superficie que falla | Estado físico que conviene pedir | Exclusión corta, solo si hace falta |
|---|---|---|
| Piel de una persona adulta | Variación tonal suave e irregular, pliegues finos y brillo localizado según la luz | `Avoid waxy or plastic-looking skin.` |
| Ropa que parece acolchada | Trama textil discreta, costuras, peso y pliegues con bordes variados | `Do not turn this cotton fabric into foam or padded material.` |
| Pan que parece esponja sintética | Corteza quebradiza y miga con cavidades irregulares de distintos tamaños | `Avoid a uniform synthetic-foam crumb.` |
| Comida cubierta de brillo uniforme | Humedad o grasa solo donde corresponde al alimento | `Avoid a uniform glossy coating across all food surfaces.` |
| Madera, metal y cerámica con el mismo acabado | Veta en madera, reflejo propio del metal y esmalte de cerámica diferenciados | `Do not give every surface the same smooth coating.` |

La exclusión nombra un fallo concreto **después** de describir el resultado físico.
No copies todas las filas: elige la que corresponde. No envíes estas frases como
un campo API `negative_prompt` salvo que la interfaz lo documente expresamente.

La piel de menores conserva las restricciones del [método principal](../SKILL.md).
No apliques este perfil fotográfico a pixel art, ilustración o al peluche, plástico,
espuma, vidrio, agua o metal que el usuario pidió mostrar. Sus acabados auténticos
se conservan; tampoco conviertas piel húmeda o metal en superficies totalmente mates.

## Un brief, dos prompts

Brief compartido: persona adulta en una mesa de playa, a punto de comer, manos y
plato visibles, mar y ciudad detrás. Los siguientes textos son ejemplos de
adaptación; no se presentan como resultados ya generados.

### Versión para GPT Image

```text
A casual smartphone photograph taken by a friend during lunch at a beach restaurant in Cartagena, Colombia. A fictional Black Colombian man in his thirties, wearing a faded blue cotton T-shirt, sits under a canopy. His right hand raises a small forkful of rice toward his mouth while his left hand steadies a single white plate resting flat on the table. The plate contains fried fish, coconut rice, patacones and lime. Hands, face and food occupy the foreground; beach umbrellas, Caribbean water and the distant city form the background. Soft daylight enters from the open canopy at camera-right, neutral white balance near 5600 K, ordinary skin and fabric detail at a one-meter viewing distance. Horizontal 4:3 frame at seated eye level, a casually cropped table corner. Constraints: No beauty retouching. No artificial skin smoothing. No added text or watermark.
```

### Versión para Nano Banana 3

```text
A casual smartphone photograph taken by a friend during lunch at a beach restaurant in Cartagena, Colombia. A fictional Black Colombian man in his thirties wears a faded blue cotton T-shirt and sits under a canopy. He raises a small forkful of rice toward his mouth with his right hand; his left hand steadies a single white plate resting flat on the table. Fried fish, coconut rice, patacones and lime remain separate on the plate. His face, hands and meal form the foreground, with beach umbrellas, Caribbean water and the distant city behind him. Render adult skin with subtle irregular tonal variation, fine natural folds and localized highlights from the light source. The cotton shirt has a discreet weave, seams and folds shaped by the weight of real cloth. Avoid waxy or plastic-looking skin; do not turn the cotton into foam or padded material. Keep those surface details proportionate to a one-meter viewing distance. Soft daylight enters from camera-right through the open canopy, with neutral white balance near 5600 K and a clean white plate. Horizontal 4:3 framing at seated eye level, casually cropped table corner, ordinary phone-camera colors.
```

## Si ya tienes la imagen de Nano Banana 3

Adjunta esa salida como **objetivo de edición** y, si hay otra referencia, rotúlala
por su función. Pide una corrección localizada:

```text
Edit only the surface rendering of the adult man's visible skin and cotton shirt. Give the skin subtle, irregular tonal variation and fine natural folds, with highlights limited to areas reached by the existing light. Restore the cotton's discreet weave, seams and cloth-weight folds. Avoid waxy or plastic-looking skin and foam-like fabric. Preserve the person, expression, pose, hands, plate, food, camera position, framing, lighting direction, background and colors. Do not change the materials of other objects.
```

Si solo falla piel o ropa, elimina la otra superficie de la petición. Corregir
todo a la vez impide saber qué cambio ayudó. En producto, conserva las referencias
y las palabras de la etiqueta según [PUBLICIDAD.md](../PUBLICIDAD.md).

## Cómo evaluar el ajuste

Guarda el prompt anterior como A y la adaptación como B. Compara la misma escena,
versión del modelo, referencias, formato y opciones disponibles. Revisa textura
de los materiales elegidos, brillo, formas infladas, manos, objetos, identidad y
composición. Registra también cualquier regresión. Una sola pareja ofrece una
primera impresión; no demuestra causalidad ni una mejora universal.

No subas de golpe a más resolución ni añadas muchas etiquetas de detalle. Prueba
una corrección cada vez. Si el usuario pidió solo adaptar el prompt, entrega ese
texto sin ejecutar una generación. Antes de una tanda facturada, acuerda su alcance.

## Revisión visual de materiales

Contribución propuesta por **Grok (xAI) mediante su CLI** y revisada e integrada
con Codex. Cuando existan las salidas A y B, compáralas con el mismo encuadre y
la misma ampliación. Estas comprobaciones no constituyen una validación del
ajuste: aún no se ejecutó una comparación visual de Nano Banana 3 en este repo.

1. **Piel adulta.** En cara y manos, busca variación tonal suave e irregular,
   pliegues finos y brillo solo donde llega la luz. Anota una superficie uniforme,
   cerosa o plástica. Limita esta lectura a la persona adulta del brief; los
   menores conservan las restricciones del [método principal](../SKILL.md).
2. **Algodón.** Busca trama discreta, costuras y pliegues acordes al peso de la
   tela. Anota volúmenes que parezcan espuma o acolchado. Conserva los materiales
   blandos o plásticos pedidos a propósito y el acabado del pixel art o la ilustración.
3. **Miga y corteza.** Si hay pan, comprueba la corteza quebradiza y las cavidades
   de distintos tamaños en la miga. Anota los poros uniformes de aspecto sintético.
4. **Brillo de la comida.** La humedad o grasa debe corresponder a cada alimento.
   Anota una capa brillante idéntica sobre pescado, arroz, patacones y limón.
5. **Reflejos por material.** El plato de cerámica, el cubierto de metal y la madera
   conservan acabados distintos. Anota también si piel húmeda o metal quedaron
   totalmente mates al intentar corregir el brillo.
6. **Distancia del brief.** Juzga la textura a la distancia pedida. Anota si B solo
   parece más detallado porque lo ampliaste más que A, o si el grano convierte una
   escena cotidiana en una macrofotografía.

Registra la superficie y el cambio observado, incluidas regresiones. Una pareja
comparada de esta manera ofrece una primera impresión, no una mejora demostrada
para todos los briefs.

[Adaptadores](../MODELOS.md) · [Método](../SKILL.md)

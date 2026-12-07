<p align="center"><img src="assets/bienteveo.svg" width="180" alt="bienteveo"></p>

# bienteveo

Prompts para generar imágenes y videos que se ven reales, con cualquier modelo.
Trae la skill **Realismo Ultra** para Claude.

Skill para Claude que convierte un pedido de foto en un prompt que da imágenes que
parecen tomadas por una persona, no generadas por IA. Funciona con:

- **Nano Banana / Gemini Image** (Google Flow, Gemini, AI Studio)
- **Imagen** y **Veo** (video) de Google
- **FLUX** (1.1 Pro Ultra raw, Kontext, FLUX.2)
- **GPT Image** de OpenAI

## Cómo piensa

1. **Escribe lo que una cámara podría medir.** Fuente de luz, dirección, temperatura
   de color, materiales y desgaste. Nada de "ambiente mágico".
2. **Empieza por quién tomó la foto.** "Foto de una amiga con su celular" pesa más que
   cualquier adjetivo.
3. **Adapta al modelo.** Cada uno entiende las exclusiones, las referencias y el texto
   de forma distinta (`MODELOS.md`).
4. **Guarda de color.** Temperatura en Kelvin en cada prompt para cortar el tinte
   amarillo de los modelos de Google.
5. **Dos modos:** `Foto encontrada` (que nadie note la IA) y `Publicidad luminosa`
   (anuncio aesthetic con el producto idéntico, `PUBLICIDAD.md`).

## Archivos

| Archivo | Qué tiene |
|---|---|
| `SKILL.md` | El método: límites, origen, hechos físicos, encuadre, referencias, revisión |
| `MODELOS.md` | Lo que cambia en Nano Banana, Imagen, Veo, FLUX y GPT Image |
| `PUBLICIDAD.md` | Receta de anuncios de producto luminosos y lotes para Flow / Ads Ultimate |

## Uso

Copia `SKILL.md`, `MODELOS.md` y `PUBLICIDAD.md` en `~/.claude/skills/realismo-ultra/` y pide, por ejemplo:
"una foto real de una familia cenando en Bogotá, para Nano Banana" o
"lote de 10 anuncios luminosos de mi spray con estas dos fotos de referencia".

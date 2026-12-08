<p align="center">
  <img src="assets/bienteveo-pixel-art.png" width="320" alt="Logo Bienteveo en pixel art: bichofué regordete, pecho amarillo, alas naranjas y ojo ampliado sobre una rama.">
</p>

<h1 align="center">bienteveo</h1>
<p align="center"><strong>Imágenes con intención. Animaciones con vida.</strong></p>
<p align="center">Una skill abierta para Claude Code, Codex y Antigravity.<br>Imágenes con GPT Image y Gemini/Nano Banana · Animaciones sencillas con código.</p>
<table align="center">
  <tr>
    <td align="center" width="220"><a href="MODELOS.md#gpt-image"><img src="assets/providers/openai-blossom.svg" width="64" height="64" alt="OpenAI"></a><br><strong>GPT Image</strong><br><sub>OpenAI</sub></td>
    <td align="center" width="220"><a href="MODELOS.md#gemini--nano-banana-3"><img src="assets/providers/nano-banana-3.svg" width="64" height="64" alt="Identificador de Nano Banana 3"></a><br><strong>Nano Banana 3</strong><br><sub>Gemini · Google</sub></td>
  </tr>
</table>
<p align="center"><a href="#empieza-aquí">Instalar</a> · <a href="#mira-lo-que-puedes-crear">Galería</a> · <a href="examples/motion.html">Demo HTML</a> · <a href="docs/ejemplos.md">Prompts</a> · <a href="README.en.md">English</a></p>

---

**Tu idea merece algo más que una lista de adjetivos.** Bienteveo te ayuda a decidir
qué se ve, dónde cae la luz y qué se mueve. Describe una escena o una pieza: tu
agente prepara el prompt, usa su generador de imágenes si está disponible o
construye una animación con código.

El nombre viene del **bichofué**, el pájaro del Caribe colombiano que parece decir
“bien te veo”. Nuestro método fotográfico se llama **Realismo Ultra**; el objetivo
es sencillo: menos apariencia artificial, más intención en cada plano.

## Empieza aquí

```bash
npx skills add TonyciencIA/bienteveo --skill bienteveo
```

Elige Claude Code, Codex o Antigravity en el instalador. Requiere Node.js 22.20+.
Añade `-g` para instalarla globalmente. [Instalación manual y rutas →](docs/instalacion.md)

Después, pide algo concreto:

```text
Usa bienteveo: una persona negra a punto de comer un plato de pescado
en una playa de Cartagena. El gesto cerca y la ciudad detrás.
Genera la imagen si tienes una herramienta disponible; formato 4:3.
```

```text
Usa bienteveo: anima mi logo en un loop de cuatro segundos. Un parpadeo,
el cuerpo quieto y los colores de mi marca. Entrega SVG editable
y una versión estática para quienes prefieren menos movimiento.
```

En Codex también puedes escribir `$bienteveo`; en Claude Code, `/bienteveo`.
Los agentes cargan la skill; el generador de imagen lo aporta tu entorno.

## Un mismo brief, un prompt para cada generador

Bienteveo identifica si elegiste **GPT Image** o **Nano Banana 3** antes de redactar.
Conserva la escena y cambia el énfasis de materiales, restricciones y edición.

Para la apariencia plástica o esponjosa reportada en Nano Banana, el perfil nuevo
combina texturas físicas concretas con una exclusión breve dentro del prompt.
Se aplica a fotografía y al material que falla; respeta estilos intencionales
como pixel art, ilustración, plástico real o personajes de peluche.

```text
Usa bienteveo para Nano Banana 3. Conserva esta escena, pero adapta el prompt:
la piel y la ropa están saliendo plásticas y esponjosas.
```

[Ver el ajuste de materiales y los ejemplos GPT / Nano Banana 3 →](references/nano-banana-3.md)
La adaptación está documentada para probar; todavía no hay una comparación
visual ejecutada con Nano Banana 3 en este repositorio.

## Mira lo que puedes crear

### Personas, lugares y pequeños accidentes

<table>
  <tr>
    <td width="50%"><img src="assets/ejemplos/cartagena-almuerzo.png" alt="Imagen sintética: un hombre negro, sentado en una playa de Cartagena, acerca el primer bocado de arroz a la boca."></td>
    <td width="50%"><img src="assets/ejemplos/mujer-bicicleta.png" alt="Imagen sintética: una mujer rubia sentada en la ciclovía después de una caída leve, con la bicicleta a su lado."></td>
  </tr>
  <tr>
    <td><strong>01 · El instante antes del bocado</strong><br>Almuerzo en la playa, Cartagena al fondo.<br><a href="docs/ejemplos.md#almuerzo-en-cartagena">Ver prompt →</a></td>
    <td><strong>02 · Acaba de pasar</strong><br>Una caída leve, una reacción espontánea.<br><a href="docs/ejemplos.md#mujer-y-bicicleta">Ver prompt →</a></td>
  </tr>
  <tr>
    <td><img src="assets/ejemplos/valparaiso-lluvia.png" alt="Imagen sintética: pasillo escalonado entre casas de Valparaíso después de la lluvia."></td>
    <td><img src="assets/ejemplos/pan-desayuno.png" alt="Imagen sintética: pan con palta, café y migas sobre una mesa de madera."></td>
  </tr>
  <tr>
    <td><strong>03 · El pasillo después de la lluvia</strong><br>Pintura gastada, humedad y luz disponible.<br><a href="docs/ejemplos.md#pasillo-de-valparaíso">Ver prompt →</a></td>
    <td><strong>04 · El pan de todos los días</strong><br>Un desayuno que no necesita posar.<br><a href="docs/ejemplos.md#pan-con-palta">Ver prompt →</a></td>
  </tr>
</table>

Estas cuatro fotografías son **sintéticas**, generadas con la herramienta integrada
de imágenes de OpenAI. Las personas y situaciones son ficticias; no son registros
documentales. Cada ejemplo incluye el prompt utilizado.

### Demos de animación

La demo vectorial del observador de papel tiene pico exagerado y un ojo que
parpadea cada cuatro segundos, con el cuerpo inmóvil.

El [banner de demostración](assets/brand/hero.gif) es un **GIF hecho con código**. Incluimos su
script, un [cuadro estático](assets/brand/hero.png) y un
[SVG animado editable](assets/motion/bienteveo-loop.svg).

Abre [examples/motion.html](examples/motion.html) en tu navegador: encontrarás el
pájaro animado, un título y una placa con nombre. Tiene pausa, opción de movimiento
reducido y funciona sin servicios externos. GitHub muestra el código HTML; para
ver la demo, descarga el repo y abre ese archivo.

```bash
python -m pip install -r requirements.txt
python scripts/render_demo.py --output output/mi-demo --width 960
```

Ese comando genera un GIF y un PNG localmente. [Cómo adaptar el movimiento →](references/animacion.md)

## Elige tu camino

| Quieres crear | Bienteveo prepara | Necesitas |
|---|---|---|
| Una foto casual o una escena compleja | Acción, planos, luz, materiales y prompt adaptado | Generador de imagen o copiar el prompt |
| Una pieza de producto | Referencias, etiqueta, proporción y sesión consistente | Fotos reales del producto y generador compatible |
| Un logo, título o loop animado | SVG, HTML/CSS o GIF con código editable | Navegador; Python y Pillow para el GIF incluido |

**Dos modos de fotografía:** *Foto encontrada*, para momentos cotidianos, y
*Publicidad luminosa*, para piezas de marca con luz creíble. Los adaptadores
cubren **GPT Image y Gemini / Nano Banana**.
[Ver el método](SKILL.md) · [Ver adaptadores](MODELOS.md) · [Producto y lotes](PUBLICIDAD.md)

## De una frase a una pieza

1. **Describe la intención:** qué pasa, para quién y dónde se publicará.
2. **Elige la salida:** fotografía, prompt, SVG, HTML/CSS o GIF.
3. **Construye y revisa:** composición y color en imágenes; tiempo y continuidad en loops.
4. **Ajusta una cosa:** conserva lo que funciona y corrige el fallo concreto.

La skill no incluye créditos ni añade herramientas de generación a tu cuenta.
Las animaciones de código incluidas funcionan localmente; las fotografías dependen
del generador configurado. No se promete fidelidad exacta sin referencias.

## Abierta para crear juntos

¿La probaste con otra escena o generador? Comparte el prompt, una imagen que puedas
publicar y el cambio que mejoró tu resultado. [Abre un issue](https://github.com/TonyciencIA/bienteveo/issues/new/choose)
o [envía una mejora](CONTRIBUTING.md). Si te sirve, una estrella ayuda a que otros
creadores la descubran.

<details>
<summary><strong>Dentro del repositorio</strong></summary>

```text
bienteveo/
├── SKILL.md                 Entrada para el agente
├── MODELOS.md               GPT Image y Gemini/Nano Banana
├── PUBLICIDAD.md            Producto, referencias y lotes
├── references/animacion.md   Dirección y entrega de movimiento
├── agents/openai.yaml       Ícono y metadatos de Codex
├── assets/brand/             Paleta, GIF y cabecera estática
├── assets/ejemplos/          Galería fotográfica sintética
├── assets/motion/            Bichofué en SVG animado
├── examples/motion.html      Tres animaciones con CSS
├── scripts/                 Render reproducible y verificación
└── docs/                    Prompts, instalación y decisiones
```

</details>

Identidad basada en la paleta de [tonyciencia.com](https://tonyciencia.com/).
[Referentes y decisiones de diseño →](docs/diseno.md)

## Créditos y contribuciones

- **[Antonio Duque · Tony Ciencia](https://tonyciencia.com/):** idea, dirección artística y selección de escenas.
- **[Codex (OpenAI)](https://github.com/codex):** asistente de IA que colaboró en la skill, el personaje, las
  animaciones, la documentación, la integración y las comprobaciones.
- **Grok (xAI):** contribución por CLI a la revisión visual de materiales del
  perfil de Nano Banana 3, integrada y revisada con Codex.
- **Claude (Anthropic):** aportación inicial al método y al primer logo SVG.

[Cómo contribuir](CONTRIBUTING.md)

Código e instrucciones bajo licencia [MIT](LICENSE). La galería se identifica
como contenido generado; los nombres comerciales pertenecen a sus titulares.
[Procedencia de los identificadores visuales](assets/providers/README.md).

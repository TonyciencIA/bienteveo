<p align="center">
  <img src="assets/brand/hero.gif" width="1000" alt="Bienteveo. Tu idea, con buen ojo. Un bichofué animado sobre la paleta de Tony Ciencia.">
</p>

<h1 align="center">bienteveo</h1>
<p align="center"><strong>Imágenes con intención. Animaciones con vida.</strong></p>
<p align="center">Una skill abierta para Claude Code, Codex y Antigravity.<br>Fotografía creíble, composición y movimiento sencillo para creadores de contenido.</p>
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
Usa bienteveo: un hombre preparando café en una montaña del Eje Cafetero
colombiano. Manos y café cerca, la persona en medio y las montañas detrás.
Genera la imagen si tienes una herramienta disponible; formato 3:2.
```

```text
Usa bienteveo: anima mi logo en un loop de cuatro segundos. Un parpadeo,
un movimiento suave y los colores de mi marca. Entrega SVG editable
y una versión estática para quienes prefieren menos movimiento.
```

En Codex también puedes escribir `$bienteveo`; en Claude Code, `/bienteveo`.
Los agentes cargan la skill; el generador de imagen lo aporta tu entorno.

## Mira lo que puedes crear

### 01 · Una acción, tres planos

<p align="center"><img src="assets/ejemplos/cafe-eje-cafetero.png" width="1000" alt="Imagen sintética: un hombre preparando café en una terraza con montañas colombianas al fondo."></p>

**Café en el Eje Cafetero.** Manos que hacen algo, una persona en el plano medio y
un paisaje que da profundidad. [Copia el prompt →](docs/ejemplos.md#café-en-la-montaña)

<table>
  <tr>
    <td width="50%"><img src="assets/ejemplos/pesca-shimano.png" alt="Imagen sintética de una mujer armando una caña; manos y carrete en primer plano."></td>
    <td width="50%"><img src="assets/ejemplos/valparaiso-lluvia.png" alt="Imagen sintética de una escalera de Valparaíso después de la lluvia."></td>
  </tr>
  <tr>
    <td><strong>02 · Un gesto que se entiende</strong><br>Manos, objetos y relaciones físicas.<br><a href="docs/ejemplos.md#pesca-en-primer-plano">Prompt de pesca →</a></td>
    <td><strong>03 · El lugar cuenta la historia</strong><br>Luz disponible, pintura gastada y lluvia.<br><a href="docs/ejemplos.md#valparaíso-después-de-la-lluvia">Prompt de calle →</a></td>
  </tr>
</table>

Estas fotografías son **sintéticas**, generadas con OpenAI `image_gen`. Los prompts
para Gemini son adaptaciones aún no probadas allí. El carrete es una aproximación
visual; para un producto exacto, aporta fotografías auténticas de referencia.

### 04 · Un bichofué con vida

La cabecera es un **GIF hecho con código**, no un video generado. Incluimos su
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
| Un clip fotográfico | Secuencia por tiempos, cámara y audio | Proveedor de video configurado; guía para Veo |

**Dos modos de fotografía:** *Foto encontrada*, para momentos cotidianos, y
*Publicidad luminosa*, para piezas de marca con luz creíble. Los adaptadores
cubren Gemini / Nano Banana, GPT Image, FLUX, Imagen y Veo.
[Ver el método](SKILL.md) · [Ver adaptadores](MODELOS.md) · [Producto y lotes](PUBLICIDAD.md)

## De una frase a una pieza

1. **Describe la intención:** qué pasa, para quién y dónde se publicará.
2. **Elige la salida:** fotografía, prompt, SVG, HTML/CSS, GIF o guion de video.
3. **Construye y revisa:** composición y color en imágenes; tiempo y continuidad en loops.
4. **Ajusta una cosa:** conserva lo que funciona y corrige el fallo concreto.

La skill no incluye créditos ni añade herramientas de generación a tu cuenta.
Las animaciones de código incluidas funcionan localmente; las fotografías y los
videos dependen de tu proveedor. No se promete fidelidad exacta sin referencias.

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
├── MODELOS.md               Adaptadores de imagen y video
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

Creada por **[Antonio Duque · Tony Ciencia](https://tonyciencia.com/)**.
Código e instrucciones bajo licencia [MIT](LICENSE). La galería se identifica
como contenido generado; los nombres comerciales pertenecen a sus titulares.

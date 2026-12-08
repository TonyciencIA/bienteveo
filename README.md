<p align="center">
  <img src="assets/bienteveo.svg" width="148" height="148" alt="bienteveo: un bichofué de pecho amarillo, antifaz negro y pico grande">
</p>

<h1 align="center">bienteveo</h1>

<p align="center"><strong>Que parezca una foto. Desde el prompt.</strong></p>

<p align="center">
  Una skill para describir luz, materiales y momentos que una cámara podría registrar.<br>
  Gemini / Nano Banana · GPT Image · FLUX · Imagen · Veo
</p>

<p align="center">
  <a href="#instalación">Instalar</a> ·
  <a href="#mira-los-resultados">Ver resultados</a> ·
  <a href="docs/ejemplos.md">Copiar un prompt</a> ·
  <a href="SKILL.md">Leer la skill</a>
</p>

---

**Escribe lo que una cámara podría medir.** De dónde viene la luz, qué está pasando,
a qué distancia está cada persona y cómo se ve una superficie usada. Ese es el
método de **bienteveo**, con el motor de prompts Realismo Ultra.

La skill transforma una idea en un prompt listo para tu generador. También ayuda a
corregir imágenes con piel plástica, iluminación de catálogo o colores demasiado
amarillos. Puedes usarla desde un agente compatible o copiar sus prompts en tu
herramienta de imagen o video.

## Mira los resultados

Tres escenas generadas con OpenAI `image_gen` a partir de este método. Son imágenes
sintéticas; cada ejemplo incluye su prompt final y una versión adaptada a Gemini.

<p align="center">
  <img src="assets/ejemplos/cafe-eje-cafetero.png" width="900" alt="Hombre preparando café en prensa francesa, con cultivos y montañas colombianas al fondo">
</p>

**Una acción, tres planos.** Manos y café cerca, una persona en el plano medio y las
montañas detrás. [Ver el prompt del café →](docs/ejemplos.md#café-en-la-montaña)

<table>
  <tr>
    <td width="50%"><img src="assets/ejemplos/pesca-shimano.png" alt="Primer plano casual de una mujer montando un carrete bajo una caña de pescar"></td>
    <td width="50%"><img src="assets/ejemplos/valparaiso-lluvia.png" alt="Escalera entre casas de Valparaíso después de la lluvia, con luz nublada"></td>
  </tr>
  <tr>
    <td><strong>Manos, objetos y atención.</strong><br>Una tarea concreta en primer plano.<br><a href="docs/ejemplos.md#pesca-en-primer-plano">Ver el prompt de pesca →</a></td>
    <td><strong>Una foto de paseo.</strong><br>Humedad, pintura gastada y luz disponible.<br><a href="docs/ejemplos.md#valparaíso-después-de-la-lluvia">Ver el prompt de calle →</a></td>
  </tr>
</table>

El carrete del ejemplo es una interpretación aproximada del Shimano Sienna 4000 FG.
Para reproducir un producto concreto, aporta fotografías auténticas de referencia.

## Instalación

Con [Skills CLI](https://github.com/vercel-labs/skills), ejecuta en tu proyecto y
elige el agente de destino:

```bash
npx skills add tinychef/bienteveo --skill bienteveo
```

Para instalarla en tu configuración global:

```bash
npx skills add tinychef/bienteveo --skill bienteveo -g
```

También puedes clonar este repositorio en la carpeta de skills de tu agente.
Conserva `SKILL.md`, `MODELOS.md`, `PUBLICIDAD.md`, `agents/` y `assets/` juntos.
Las rutas habituales son `~/.claude/skills/bienteveo/` para Claude Code,
`~/.codex/skills/bienteveo/` para Codex y `~/.gemini/skills/bienteveo/` para Gemini CLI.
La detección y carga dependen del agente y su configuración.

## Pruébala con una frase

```text
Usa bienteveo: una mujer armando su caña de pescar junto a un lago,
con las manos y el carrete en primer plano. Para Gemini, formato 4:3.
```

```text
Usa bienteveo: un hombre preparando café en una montaña del Eje
Cafetero colombiano. Quiero profundidad y aspecto de foto casual.
Para GPT Image, formato 3:2.
```

```text
Usa bienteveo: mejora este prompt. La piel se ve plástica y toda
la escena sale amarilla. Conserva la composición. Para Nano Banana.
```

En Codex también puedes invocarla como `$bienteveo`. Si solo quieres usar Gemini
web, abre [los ejemplos](docs/ejemplos.md), copia el prompt de Gemini y pide una
imagen. No necesitas instalar la skill para copiar sus prompts.

## Qué aporta al prompt

| Decisión | Qué cambia en la imagen |
|---|---|
| Quién toma la foto y con qué aparato | Da un origen concreto a la escena: celular de un amigo, cámara de viaje o foto de marca. |
| Acción y planos de profundidad | Define qué mira la cámara, qué hacen las manos y qué queda detrás. |
| Fuente y dirección de luz | Sitúa sombras, reflejos y zonas menos iluminadas. |
| Balance de blancos explícito | Da una referencia de color y ayuda a corregir dominantes. |
| Materiales e imperfecciones cotidianas | Añade uso, textura y asimetría en proporción a la escena. |
| Adaptador por modelo | Ajusta referencias, texto y exclusiones a la herramienta elegida. |

## Dos modos

| | Foto encontrada | Publicidad luminosa |
|---|---|---|
| Origen | Foto de alguien que estaba ahí | Foto de marca en un espacio creíble |
| Luz | La que había en el lugar | Luz brillante con una fuente identificable |
| Composición | Casual, con pequeñas imperfecciones | Limpia, con el producto visible |
| Detalle | Uso y desorden cotidiano | Superficies cuidadas y uno o dos objetos de uso |
| Referencias | Opcionales según la escena | Importantes para conservar producto, etiqueta y proporciones |

## Herramientas de destino

| Familia | En qué se centra el adaptador |
|---|---|
| Gemini / Nano Banana | Prosa narrativa, color neutro, referencias y texto en imagen. |
| GPT Image | Fotografía explícita, instrucciones de composición y restricciones breves. |
| FLUX | Descripción física en lenguaje natural y estados deseados. |
| Imagen | Escena concreta y concisa, con luz y encuadre definidos. |
| Veo | Acción por tiempos, movimiento de cámara y audio explícito. |

El modelo y sus funciones disponibles dependen de tu proveedor.
[Ver los adaptadores →](MODELOS.md)

## Qué recibes

Una línea con las decisiones de toma, el prompt listo para copiar y una o dos
correcciones concretas para probar si el resultado falla. En lotes, un prompt por
párrafo. En video, una secuencia con tiempos, cámara y audio.

La skill es un conjunto de instrucciones: la generación requiere una herramienta
de imagen o video. El costo y los permisos pertenecen a esa herramienta; instalar
la skill no incluye créditos. Los resultados varían y se revisan imagen por imagen.

## Dentro del repositorio

```text
bienteveo/
├── SKILL.md                 Método Realismo Ultra y flujo de trabajo
├── MODELOS.md               Adaptadores de imagen y video
├── PUBLICIDAD.md            Referencias y lotes de producto
├── agents/openai.yaml       Nombre e ícono para Codex
├── assets/bienteveo.svg      El bichofué
├── assets/ejemplos/          Imágenes de demostración
├── docs/ejemplos.md          Prompts originales y versiones Gemini
└── LICENSE                  MIT
```

## El pájaro

El ícono es nuestro **bichofué**, también conocido como bienteveo: pecho amarillo,
antifaz negro y un pico que se hace notar. La identidad nace del Caribe colombiano.
El nombre común bichofué corresponde a *Pitangus sulphuratus*.
[Referencia: guía de aves de WCS Colombia](https://colombia.wcs.org/Portals/113/Publicaciones%20y%20libros/Divulgativas%202025/Guia%20de%20aves%20Riomanso.pdf).

## Compártela con una prueba

Prueba una escena, conserva el prompt y comparte qué modelo usaste, qué salió bien
y qué cambiarías. Los reportes con imagen y prompt ayudan a mejorar el método.
Puedes proponer ajustes en [Issues](https://github.com/tinychef/bienteveo/issues)
o enviar un pull request. Si te sirvió, una estrella ayuda a que otros la encuentren.

Creada por [Antonio Duque · tinychef](https://github.com/tinychef). Licencia [MIT](LICENSE).

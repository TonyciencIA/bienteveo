# FLUX en Cloudflare Workers AI

Consulta el catálogo y el esquema del modelo antes de generar. Estas diferencias
se verificaron con la API y una tanda real el 8 de diciembre de 2026.

| Modelo | Entrada REST | Controles comprobados |
|---|---|---|
| `@cf/black-forest-labs/flux-1-schnell` | JSON | `prompt` y `steps`; prompt de hasta 2048 caracteres y un máximo de 8 pasos |
| `@cf/black-forest-labs/flux-2-klein-4b` | `multipart/form-data` | `prompt`, `width`, `height`, `seed`; cuatro pasos fijos |
| `@cf/black-forest-labs/flux-2-dev` | `multipart/form-data` | `prompt`, `width`, `height`, `seed`, `steps`, `guidance` |

En nuestra tanda se usaron 4 pasos en Schnell, el proceso fijo de Klein y 25 pasos
con guidance 4.0 en Dev. Las seis salidas fueron de 1024×1024; en Schnell fue el
tamaño por defecto del proveedor. No le envíes controles ausentes del esquema.

FLUX.2 recibe multipart **también cuando solo envías texto**. Un objeto JSON con
`prompt` no sustituye ese cuerpo multipart. En el binding de Workers, el campo
`multipart` lleva el cuerpo serializado y su `contentType`, con el boundary real.
Comprueba las opciones y límites vigentes antes de adjuntar referencias.

## Elegir según la tarea

- **Klein 4B:** punto de partida económico para explorar escenas. En nuestra
  muestra tardó unos 9.5 s por imagen y necesitó revisión de objetos y comida.
- **Dev:** una opción para interacciones más complejas; en esta tanda organizó
  mejor el plato y la bicicleta, con más costo y unos 14.1 s de media.
- **Schnell:** útil para explorar rápidamente una idea sencilla. Fue el más
  rápido, pero los dos ejemplos mostraron fallos físicos importantes.

Son observaciones de dos escenas por modelo con una configuración por modelo.
No prueban cuál gana en otros prompts ni que esa configuración sea óptima.

## Ajustar sin gastar a ciegas

Redacta sujeto, acción y soporte físico antes de acumular texturas. Para una
acción con comida, precisa un solo plato apoyado en la mesa y un bocado pequeño;
para una bicicleta, revisa uniones de cuadro, horquilla, ruedas y manillar.

Si aparecen objetos duplicados, cambia esa relación o usa una referencia cuando
el modelo la admita. No asumas que subir pasos corregirá por sí solo la geometría.
Cambia una variable por prueba y guarda los resultados fallidos también.

Comprueba dimensiones, límites y costos antes de una tanda. Solicita el presupuesto
cuando no esté autorizado; respeta el techo acordado y cuenta también intentos
fallidos. El costo tarifario no equivale necesariamente al cargo final después
de la cuota gratuita. No uses una semilla como garantía de equivalencia entre
familias de modelos.

## Comprobar acceso sin generar

```bash
npx wrangler whoami
npx wrangler ai models
```

El esquema se consulta con `GET /accounts/{account_id}/ai/models/schema?model=...`.
Las credenciales permanecen en el gestor local o el entorno, nunca dentro de la skill.

[Resultados e imágenes](../docs/prueba-flux.md) ·
[Esquemas de modelos](https://developers.cloudflare.com/api/resources/ai/subresources/models/subresources/schema/) ·
[Precios oficiales](https://developers.cloudflare.com/workers-ai/platform/pricing/) ·
[FLUX.1 Schnell](https://developers.cloudflare.com/workers-ai/models/flux-1-schnell/) ·
[FLUX.2 Klein 4B](https://developers.cloudflare.com/workers-ai/models/flux-2-klein-4b/) ·
[FLUX.2 Dev](https://developers.cloudflare.com/workers-ai/models/flux-2-dev/) ·
[Multipart de FLUX.2](https://developers.cloudflare.com/changelog/post/2025-11-25-flux-2-dev-workers-ai/)

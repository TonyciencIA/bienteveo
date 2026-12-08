# FLUX en Cloudflare · seis generaciones, con sus fallos

Prueba exploratoria realizada el **8 de diciembre de 2026**. Dos escenas —almuerzo
en Cartagena y caída leve de bicicleta— con el mismo prompt por escena en tres
modelos. Son imágenes sintéticas de personas ficticias.

Se hizo **una generación por escena y modelo**, sin reintentos. El resultado permite
elegir un punto de partida; no demuestra una configuración óptima ni establece
un ranking universal. Gemini / Nano Banana y GPT Image no se ejecutaron en esta tanda.

## Tiempo y costo

| Modelo | Cartagena | Bicicleta | Media observada | Valor tarifario estimado por imagen |
|---|---:|---:|---:|---:|
| FLUX.1 Schnell | 2.452 s | 2.079 s | **2.27 s** | US$0.0019008 |
| FLUX.2 Klein 4B | 10.210 s | 8.787 s | **9.50 s** | US$0.001148 |
| FLUX.2 Dev | 12.531 s | 15.741 s | **14.14 s** | US$0.041 |

Equivalente tarifario total estimado: **US$0.0880976** por las seis imágenes, antes
de descontar la asignación gratuita. No se consultó la factura ni el saldo gratuito
restante; este valor no es una afirmación del importe finalmente cobrado.

Los cálculos usan las [tarifas publicadas de Cloudflare](https://developers.cloudflare.com/workers-ai/platform/pricing/).
Schnell reportó 172.8 neuronas por imagen, consistentes con cuatro tiles de 512×512
y cuatro pasos. En Klein y Dev no se devolvió consumo en la respuesta, por lo que
sus costos se estimaron a partir de dimensiones y pasos. Los tiempos incluyen la
solicitud HTTP desde el equipo de prueba. Hubo una solicitud simultánea por modelo;
no se separó arranque en frío de ejecución caliente.

## Mira los resultados

Haz clic en cada imagen para verla completa.

| Cartagena · Schnell | Cartagena · Klein 4B | Cartagena · Dev |
|---|---|---|
| [![Schnell: plato flotante y pescado duplicado](../assets/benchmarks/flux-2026-12-08/flux-1-schnell--cartagena.jpg)](../assets/benchmarks/flux-2026-12-08/flux-1-schnell--cartagena.jpg) | [![Klein: escena coherente, detalles de comida mejorables](../assets/benchmarks/flux-2026-12-08/flux-2-klein-4b--cartagena.jpg)](../assets/benchmarks/flux-2026-12-08/flux-2-klein-4b--cartagena.jpg) | [![Dev: plato sobre la mesa y gesto más coherente](../assets/benchmarks/flux-2026-12-08/flux-2-dev--cartagena.jpg)](../assets/benchmarks/flux-2026-12-08/flux-2-dev--cartagena.jpg) |

| Bicicleta · Schnell | Bicicleta · Klein 4B | Bicicleta · Dev |
|---|---|---|
| [![Schnell: manillar separado del cuadro](../assets/benchmarks/flux-2026-12-08/flux-1-schnell--bicicleta.jpg)](../assets/benchmarks/flux-2026-12-08/flux-1-schnell--bicicleta.jpg) | [![Klein: postura legible, geometría de bicicleta mejorable](../assets/benchmarks/flux-2026-12-08/flux-2-klein-4b--bicicleta.jpg)](../assets/benchmarks/flux-2026-12-08/flux-2-klein-4b--bicicleta.jpg) | [![Dev: bicicleta apoyada y postura distinta de la pedida](../assets/benchmarks/flux-2026-12-08/flux-2-dev--bicicleta.jpg)](../assets/benchmarks/flux-2026-12-08/flux-2-dev--bicicleta.jpg) |

## Lectura visual

Esta valoración es cualitativa, hecha por Codex sobre las seis imágenes; no es
una evaluación ciega ni una puntuación humana independiente.

| Modelo | Qué funcionó | Qué falló |
|---|---|---|
| Schnell | Rapidez y reconocimiento de los sujetos y escenarios. | En Cartagena generó un plato adicional flotante. En bicicleta separó el manillar del cuadro y alteró la postura. Ambos fallos son importantes para este uso. |
| Klein 4B | Contexto, manos y postura más legibles; menor costo estimado de esta tanda. | Comida con formas y cantidades poco naturales; geometría de la bicicleta aún mejorable. |
| Dev | En Cartagena dejó un solo plato apoyado y organizó mejor la acción. La bicicleta forma una escena más coherente que en Schnell. | El cubierto se parece a una cuchara, aunque se pidió tenedor. La mujer no extiende una pierna como indicaba el prompt; color y acabado siguen siendo algo publicitarios. |

**Punto de partida sugerido:** Klein 4B para explorar con bajo costo; Dev para
probar interacciones más exigentes si el presupuesto lo permite. Schnell puede
servir para bocetos rápidos de escenas sencillas, con revisión estricta de objetos.
Ninguna salida de esta muestra está exenta de fallos ni se adopta automáticamente
como pieza final de la galería principal.

## Parámetros utilizados

| Modelo | Solicitud |
|---|---|
| Schnell | JSON, `prompt`, `steps: 4`. Tamaño resultante por defecto: 1024×1024. Su esquema consultado no admite semilla ni dimensiones. |
| Klein 4B | Multipart, `prompt`, `width: 1024`, `height: 1024`, `seed: 1907`. Proceso fijo de cuatro pasos. |
| Dev | Multipart, `prompt`, `width: 1024`, `height: 1024`, `seed: 1907`, `steps: 25`, `guidance: 4.0`. |

La misma semilla en dos familias no significa el mismo ruido inicial ni hace
equivalentes las muestras. Se conservó exactamente el prompt entre modelos;
no se optimizó una redacción distinta para favorecer a cada uno.

Los **prompts completos**, resultados, parámetros y consumo devuelto están en
[results.json](../assets/benchmarks/flux-2026-12-08/results.json). Las imágenes
publicadas son los archivos originales recibidos de Cloudflare, sin retoque.

## Cómo se aplica a la skill

La escena, acción y relaciones físicas se conservan entre proveedores. Se adapta
el formato de solicitud y los controles al esquema real. Si falla un objeto,
se corrige esa relación o se añade una referencia compatible antes de asumir que
más pasos resolverán el problema.

[Guía de FLUX en Cloudflare](../references/flux-cloudflare.md) ·
[Adaptadores Gemini / Nano Banana, FLUX y GPT Image](../MODELOS.md) ·
[Volver al README](../README.md)

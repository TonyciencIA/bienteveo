# De dónde sale esta presentación

La identidad combina el bienteveo del Caribe colombiano con la paleta observada
en [tonyciencia.com](https://tonyciencia.com/) el 8 de diciembre de 2026. Se leyeron
variables CSS y estilos calculados de la página pública; no se dedujeron de una
imagen comprimida.

| Uso | Color |
|---|---|
| Fondo | `#0a0a0b` |
| Superficie | `#17171a` |
| Texto | `#f5f5f7` |
| Texto secundario | `#a1a1a6` |
| Bordes | `#2a2a2e` |
| Acento | `#44b1ff` |
| Pecho del bichofué | `#F6C915` |

El amarillo es propio del ave del proyecto. El resto y las familias Inter y
JetBrains Mono proceden del sitio. Las fuentes se resuelven con alternativas
locales y no se incluyen como archivos. Los valores reutilizables están en
[tokens.json](../assets/brand/tokens.json).

## Referentes de estructura

| Repositorio consultado | Patrón adaptado |
|---|---|
| [anthropics/skills](https://github.com/anthropics/skills) | Una skill autónoma con metadatos y recursos relativos. |
| [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | Presentación reconocible, ejemplos e instalación por herramienta. |
| [iart-ai/motion-skills](https://github.com/iart-ai/motion-skills) | Mostrar movimiento al principio y acompañar cada capacidad con archivos reproducibles. |
| [vercel-labs/skills](https://github.com/vercel-labs/skills) | Instalación desde el repositorio y elección del agente. |

Se consultaron sus repositorios públicos; no se copiaron sus ilustraciones,
plantillas ni código. No hay afiliación con esos proyectos. La estructura ayuda
a entender y compartir la skill; no garantiza difusión ni resultados virales.

## Logo aprobado · pixel art

El logo de Bienteveo es `assets/bienteveo-pixel-art.png`: un bichofué regordete,
de pecho amarillo y alas naranjas, con el ojo ampliado y fondo transparente.
Se creó con la herramienta integrada de imágenes a partir de una referencia
aportada por Antonio y fue seleccionado por él para el proyecto. Se conserva
el archivo aprobado sin modificarlo. La portada y el ícono de la skill lo utilizan.

## Demo vectorial · el observador de papel

El personaje de demostración tiene cuerpo asimétrico de papel recortado, pico exagerado,
un ojo desproporcionado, ala angulosa y patas desparejas. Mantiene la identidad
amarilla, blanca y negra del bichofué, con el azul de Tony Ciencia en los detalles.
Solo parpadea el ojo: ni el cuerpo ni los textos de la cabecera oscilan.

La geometría compartida vive en `scripts/character.py`. Ese archivo genera los
SVG y actualiza el personaje de la demo; el render GIF utiliza las mismas formas.
Para reconstruir todos los recursos:

```bash
python scripts/character.py
python scripts/render_demo.py --output assets/brand
```

Dirección artística: Antonio Duque. Desarrollo asistido por Codex (OpenAI).

## Qué está comprobado

La galería fotográfica se generó con la herramienta integrada de imágenes de OpenAI.
Las cuatro escenas incluyen sus prompts reales y no se presentan como resultados
probados en otros proveedores. La demo de
movimiento se construyó con código. La instalación se comprueba con Skills CLI;
eso no equivale a ejecutar todas las funciones dentro de cada agente.

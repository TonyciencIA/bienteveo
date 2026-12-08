# Animación sencilla para creadores

Usa código para un ícono que parpadea, texto que entra, una placa con nombre o un
loop gráfico. Usa generación de video cuando la petición necesite movimiento
fotográfico, personas o cambios de escena que no se resuelvan con formas.

## Decide el archivo según el destino

| Destino | Entrega |
|---|---|
| README de GitHub | GIF animado más un PNG estático y el código fuente |
| Web o pieza interactiva | HTML/CSS o SVG, con `prefers-reduced-motion` |
| Editor de video | Confirma si necesita MP4, transparencia o una secuencia; comprueba que exista un exportador antes de prometerlo |

El GIF no tiene audio ni transparencia de calidad fotográfica. Una página HTML
animada tampoco es un MP4. Di qué formato entregaste y cómo abrirlo.

## Dirección del movimiento

- Define tamaño, duración, entrada, permanencia, salida y repetición.
- Usa una acción protagonista: mirar, revelar, deslizar o resaltar. Evita mover
  todos los elementos a la vez.
- Para loops, la posición y el color deben conectar entre el final y el inicio.
  Una oscilación sinusoidal facilita esa continuidad.
- Mantén el texto legible durante la permanencia. Da al menos un estado estático
  completo; la animación no debe ser la única forma de comprender el mensaje.
- Al pausar, conserva un cuadro útil. Con movimiento reducido, muestra la versión
  final de los elementos; no dejes el texto escondido.
- Conserva la paleta del usuario y la forma del logo. Para Tony Ciencia consulta
  `../assets/brand/tokens.json`; el pecho amarillo distingue al bichofué.

## Archivos reutilizables de este repo

- `../examples/motion.html`: tres ejemplos con CSS, pausa y repetición, sin CDN.
- `../assets/motion/bienteveo-loop.svg`: ícono animado editable con CSS.
- `../scripts/render_demo.py`: genera el GIF de cabecera y un PNG estático.
  Requiere Python 3.10+ y Pillow; no utiliza APIs ni claves.

Desde la carpeta instalada de la skill:

```bash
python -m pip install -r requirements.txt
python scripts/render_demo.py --output output/demo --width 960
```

Instala dependencias solo cuando la entrega lo necesite y el entorno lo permita.
El script admite `--font` y `--bold-font` si no encuentra fuentes en el sistema.

## Verifica la entrega

Abre el resultado. Revisa un cuadro de entrada, uno intermedio y el último, bordes,
acentos, texto y contraste. En GIF, confirma múltiples fotogramas y repetición; en
HTML, prueba pausa y la preferencia de movimiento reducido. Comprueba que no
dependa de archivos o servicios que el destinatario no tendrá. Entrega el archivo,
su fuente y una instrucción breve de uso; no lo presentes como video generado.

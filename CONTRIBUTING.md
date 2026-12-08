# Contribuir con buen ojo

Las mejores contribuciones muestran una prueba concreta:

1. Escena o resultado que buscabas.
2. Prompt, modelo o herramienta y referencias que se puedan compartir.
3. Imagen o animación de salida, con el fallo señalado.
4. Un cambio acotado y una comparación después del cambio.

No compartas claves, datos de clientes ni imágenes privadas. Si aportas recursos,
indica su procedencia y que tienes permiso para distribuirlos.

Para cambios de código o recursos:

```bash
python -m pip install -r requirements.txt
python scripts/verify.py
```

Si cambias el movimiento, revisa el loop y la versión con movimiento reducido.
Si cambias instrucciones, prueba al menos una petición real y explica qué agente
y generador usaste. Los ejemplos de otros proveedores deben indicar si solo son
prompts adaptados.

Abre un issue o envía un pull request. La licencia del proyecto es [MIT](LICENSE).

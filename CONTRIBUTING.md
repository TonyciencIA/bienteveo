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

## Créditos de contribución

- **Antonio Duque · Tony Ciencia:** idea, dirección artística, selección de escenas y revisión.
- **[Codex (OpenAI)](https://github.com/codex):** asistencia en el desarrollo de la skill, diseño del personaje
  en SVG, animación del parpadeo, documentación, integración y comprobaciones.
- **Grok (xAI):** revisión por CLI y propuesta de las comprobaciones visuales de
  materiales para el perfil de Nano Banana 3, integrada y revisada con Codex.
- **Claude (Anthropic):** aportación inicial al método y al primer logo SVG,
  registrada en los commits originales del proyecto.

Codex es el asistente de IA que colaboró en este proyecto. Las fotografías de
demostración se generaron con la herramienta integrada de imágenes de OpenAI.

### Créditos en los commits y en GitHub

La sección automática de Contributors de GitHub depende de la autoría de los
commits y de identidades que GitHub pueda vincular. Mencionar a un asistente aquí
no basta para que aparezca en esa lista.

Cuando una contribución use una identidad verificable, registra el autor o un
trailer `Co-authored-by` con el correo que corresponda a esa cuenta. Para Codex,
la identidad comprobada es `Codex <codex@openai.com>`, vinculada a
[@codex](https://github.com/codex).

Si no hay una identidad verificable para un asistente, conserva su crédito en
la documentación y en un trailer descriptivo como `Assisted-by: Grok (xAI)`.
No inventes un correo ni enlaces una cuenta que simplemente tenga el mismo nombre.
Para registrar una atribución nueva, crea un commit nuevo con una contribución
concreta. Los datos de Contributors pueden tardar en actualizarse.

[Cómo GitHub reconoce contribuyentes](https://docs.github.com/en/repositories/viewing-activity-and-data-for-your-repository/viewing-a-projects-contributors)
· [Commits con varios autores](https://docs.github.com/en/pull-requests/how-tos/commit-changes/creating-a-commit-with-multiple-authors)

# Instalar Bienteveo

La skill usa `SKILL.md` y referencias relativas. Conserva la carpeta completa.

## Con Skills CLI

Requiere Node.js 22.20 o posterior según la versión actual de
[Skills CLI](https://github.com/vercel-labs/skills).

```bash
npx skills add TonyciencIA/bienteveo --skill bienteveo
```

Selecciona tu agente en el instalador. Añade `-g` si la quieres disponible en todos
tus proyectos. Si tu versión no reconoce el agente, usa la instalación manual.

## Instalación manual

| Agente | En el proyecto | Global |
|---|---|---|
| Claude Code | `.claude/skills/bienteveo/` | `~/.claude/skills/bienteveo/` |
| Codex | `.agents/skills/bienteveo/` | `~/.agents/skills/bienteveo/` |
| Antigravity App / IDE / CLI | `.agents/skills/bienteveo/` | `~/.gemini/config/skills/bienteveo/` |

Ejemplo para instalarla en un proyecto con Codex o Antigravity:

```bash
git clone https://github.com/TonyciencIA/bienteveo.git .agents/skills/bienteveo
```

Para Claude Code:

```bash
git clone https://github.com/TonyciencIA/bienteveo.git .claude/skills/bienteveo
```

Abre una conversación nueva y prueba: `Usa bienteveo para…`. En Codex puedes usar
`$bienteveo`; en Claude Code, `/bienteveo`. En Antigravity comprueba que figure en
Skills o Customizations; las opciones cambian entre App, IDE y CLI.

La compatibilidad se basa en el formato abierto y las rutas documentadas. Las
salidas se deben probar con las herramientas de cada agente: instalar la skill
no añade por sí mismo una API de imágenes ni una suscripción.

## Dependencias opcionales

- Prompts: ninguna.
- Demo HTML/CSS: un navegador moderno; abre `examples/motion.html`.
- Regenerar GIF y comprobar recursos: Python 3.10+ y
  `python -m pip install -r requirements.txt`.
- Generar fotografías: una herramienta de imagen configurada en tu agente, o
  copia el prompt en tu generador. El proveedor define disponibilidad y costos.

## Fuentes de compatibilidad

Verificadas el 8 de diciembre de 2026:
[Claude Code](https://code.claude.com/docs/en/skills),
[Codex](https://learn.chatgpt.com/docs/build-skills) y
[Antigravity](https://antigravity.google/docs/skills/?tab=ide).

[Volver](../README.md)

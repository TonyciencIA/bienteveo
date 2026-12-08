# bienteveo

**Images with intention. Simple motion with character.**

![Bienteveo animated bird, using Tony Ciencia's brand colors](assets/brand/hero.gif)

An open Agent Skill for **Claude Code, Codex and Google Antigravity**. It helps
creators describe believable photography, compose scenes and build small editable
animations in SVG, HTML/CSS or GIF.

## Install

```bash
npx skills add TonyciencIA/bienteveo --skill bienteveo
```

Choose your agent; add `-g` for a global installation. Requires Node.js 22.20+.
[Manual installation and agent paths](docs/instalacion.md).

## Try it

```text
Use bienteveo: a man brewing coffee on a Colombian mountain farm.
Hands and coffee in the foreground, the person in the middle,
mountain ridges behind. Generate an image if a tool is available, 3:2.
```

```text
Use bienteveo: create a four-second loop of my bird icon blinking
and floating gently. Deliver editable SVG and a static fallback.
```

## Explore

- [Photo gallery and prompts](docs/ejemplos.md): synthetic images made with OpenAI
  `image_gen`; Gemini prompt adaptations have not been run there.
- [Three code animations](examples/motion.html): download and open in your browser.
  Includes pause and reduced motion; no external services.
- [Animated SVG](assets/motion/bienteveo-loop.svg) and [motion guide](references/animacion.md).
- [Model adapters](MODELOS.md): Gemini / Nano Banana, GPT Image, FLUX, Imagen and Veo.

To reproduce the header GIF locally:

```bash
python -m pip install -r requirements.txt
python scripts/render_demo.py --output output/my-demo --width 960
```

The skill supplies instructions, not image/video credits or generator access.
Code demos run locally; generated photography requires a configured provider.
Agent compatibility follows the open skill format and documented install paths;
it does not mean every provider has been tested in every agent.

The mascot is a **bichofué**, also called bienteveo, from the Colombian Caribbean.
Brand colors come from [Tony Ciencia](https://tonyciencia.com/), with the bird's
yellow breast as its own accent. [Design references](docs/diseno.md).

[Contribute](CONTRIBUTING.md) · [MIT license](LICENSE) · [Español](README.md)

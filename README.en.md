# bienteveo

**Images with intention. Simple motion with character.**

<p align="center"><img src="assets/bienteveo-pixel-art.png" width="320" alt="Bienteveo pixel-art logo: a plump yellow and orange kiskadee with an enlarged eye."></p>

<p align="center"><img src="assets/providers/openai-blossom.svg" width="52" height="52" alt="OpenAI"> &nbsp; <img src="assets/providers/nano-banana-3.svg" width="52" height="52" alt="Nano Banana 3 compatibility icon"><br><strong>GPT Image · Nano Banana 3</strong></p>

An open Agent Skill for **Claude Code, Codex and Google Antigravity**, targeting
**GPT Image and Gemini / Nano Banana**. It helps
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
Use bienteveo: a Black man about to eat lunch at a beach in Cartagena.
Show the first bite close to camera, with the beach and city behind.
Generate an image if a tool is available, 4:3.
```

```text
Use bienteveo: create a four-second loop of my bird icon blinking
while keeping its body still. Deliver editable SVG and a static fallback.
```

## Explore

- [Photo gallery and prompts](docs/ejemplos.md): synthetic images made with OpenAI
  image-generation tool. Four fictional scenes, each with its actual prompt.
- [Three code animations](examples/motion.html): download and open in your browser.
  Includes pause and reduced motion; no external services.
- [Animated SVG](assets/motion/bienteveo-loop.svg) and [motion guide](references/animacion.md).
- [Model adapters](MODELOS.md): GPT Image and Gemini / Nano Banana.
- [Nano Banana 3 material profile](references/nano-banana-3.md): model-specific
  prompt adaptation for reported plastic or foam-like photographic textures.
  This is a proposed adjustment, not a validated Nano Banana 3 comparison.

To reproduce the header GIF locally:

```bash
python -m pip install -r requirements.txt
python scripts/render_demo.py --output output/my-demo --width 960
```

The skill supplies instructions, not image credits or generator access.
Code demos run locally; generated photography requires a configured provider.
Agent compatibility follows the open skill format and documented install paths;
it does not mean every provider has been tested in every agent.

The mascot is a **bichofué**, also called bienteveo, from the Colombian Caribbean.
Brand colors come from [Tony Ciencia](https://tonyciencia.com/), with the bird's
yellow breast as its own accent. [Design references](docs/diseno.md).

[Contribute](CONTRIBUTING.md) · [MIT license](LICENSE) · [Español](README.md)

[Provider icon sources and attribution](assets/providers/README.md).

## Credits

**Antonio Duque / Tony Ciencia:** concept and art direction.
**Codex (OpenAI):** AI assistance with skill development, the paper-cut bird
character, blinking animation, documentation, integration and validation.
**Grok (xAI):** CLI contribution to the Nano Banana 3 material-review checklist,
reviewed and integrated with Codex.
**Claude (Anthropic):** initial method and SVG logo contribution.

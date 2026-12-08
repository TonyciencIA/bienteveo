"""Render local de la cabecera de Bienteveo. No usa APIs, red ni credenciales."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from character import bird_frame

ROOT = Path(__file__).resolve().parents[1]
COLORS = json.loads((ROOT/"assets/brand/tokens.json").read_text(encoding="utf-8"))["colors"]

def find_font(explicit: str | None, bold: bool = False) -> str:
    if explicit:
        if not Path(explicit).is_file():
            raise ValueError(f"Fuente inexistente: {explicit}")
        return explicit
    candidates = (["C:/Windows/Fonts/segoeuib.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
                   "/System/Library/Fonts/Supplemental/Arial Bold.ttf"] if bold else
                  ["C:/Windows/Fonts/segoeui.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
                   "/System/Library/Fonts/Supplemental/Arial.ttf"])
    for candidate in candidates:
        if Path(candidate).is_file():
            return candidate
    raise ValueError("No se encontró una fuente local. Indica --font y --bold-font con rutas TTF.")

def render_frame(phase: float, regular: str, bold: str) -> Image.Image:
    im = Image.new("RGB",(1200,530),COLORS["background"])
    d = ImageDraw.Draw(im)
    def text(pos, value, size, color="text", weight=False):
        d.text(pos,value,font=ImageFont.truetype(bold if weight else regular,size),fill=COLORS[color])
    d.rounded_rectangle((1,1,1198,528),radius=28,outline=COLORS["border"],width=2)
    text((52,39),"TONY CIENCIA  /  OPEN CREATIVE SKILL",14,"highlight",True)
    text((48,87),"bienteveo",86,"text",True)
    text((52,210),"Tu idea.",54,"text",True)
    text((52,266),"Con buen ojo.",54,"text",True)
    underline = 250
    d.rounded_rectangle((55,336,55+underline,340),radius=2,fill=COLORS["highlight"])
    text((54,365),"Imágenes · composición · movimiento",23,"secondary")
    x = 54
    for name in ("Claude Code","Codex","Antigravity"):
        f = ImageFont.truetype(regular,17)
        width = int(d.textlength(name,font=f))+32
        d.rounded_rectangle((x,435,x+width,476),radius=20,fill=COLORS["surface"],outline=COLORS["border"])
        d.text((x+16,443),name,font=f,fill=COLORS["text"])
        x += width+10
    d.rounded_rectangle((774,74,1144,444),radius=30,fill=COLORS["surface_subtle"])
    for x,y,sx,sy in [(790,90,1,1),(1128,90,-1,1),(790,428,1,-1),(1128,428,-1,-1)]:
        d.line((x,y,x+sx*30,y),fill=COLORS["highlight"],width=2)
        d.line((x,y,x,y+sy*30),fill=COLORS["highlight"],width=2)
    bird = bird_frame(phase).resize((344,344),Image.Resampling.LANCZOS)
    im.paste(bird,(786,91),bird)
    text((790,463),"HECHO PARA MIRAR DISTINTO",14,"secondary",True)
    return im

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",type=Path,default=ROOT/"output/demo")
    parser.add_argument("--width",type=int,default=1200)
    parser.add_argument("--frames",type=int,default=50)
    parser.add_argument("--duration",type=float,default=4.0,help="Segundos por ciclo")
    parser.add_argument("--font")
    parser.add_argument("--bold-font")
    args = parser.parse_args()
    if not 320 <= args.width <= 2400:
        parser.error("--width debe estar entre 320 y 2400")
    if not 8 <= args.frames <= 200 or not .5 <= args.duration <= 30:
        parser.error("Usa 8–200 fotogramas y una duración de 0.5–30 segundos")
    args.output.mkdir(parents=True,exist_ok=True)
    regular,bold = find_font(args.font),find_font(args.bold_font,True)
    size = (args.width,round(args.width*530/1200))
    frames = [render_frame(i/args.frames,regular,bold).resize(size,Image.Resampling.LANCZOS)
              for i in range(args.frames)]
    # Una paleta compartida evita parpadeos de color entre fotogramas.
    palette = frames[0].quantize(colors=112)
    indexed = [frame.quantize(palette=palette,dither=Image.Dither.NONE) for frame in frames]
    frame_ms = max(10,round(args.duration*1000/args.frames/10)*10)
    indexed[0].save(args.output/"hero.gif",save_all=True,append_images=indexed[1:],
                    duration=frame_ms,loop=0,optimize=True,disposal=1)
    frames[0].save(args.output/"hero.png",optimize=True)
    with Image.open(args.output/"hero.gif") as gif:
        assert gif.n_frames > 1 and gif.info["loop"] == 0
        actual_frames = gif.n_frames
        actual = sum((gif.seek(i) or gif.info["duration"]) for i in range(gif.n_frames))
    print(json.dumps({"output":str(args.output),"size":size,"frames":actual_frames,"sampled_frames":len(frames),
                      "duration_ms":actual,"gif_bytes":(args.output/"hero.gif").stat().st_size}))

if __name__ == "__main__":
    main()

"""Bichofué de papel: geometría compartida por SVG, demo HTML y GIF."""
from pathlib import Path
import json
import re
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
C = json.loads((ROOT/"assets/brand/tokens.json").read_text(encoding="utf-8"))["colors"]
INK,WHITE,BLUE,YELLOW = C["border"],C["text"],C["highlight"],C["bird_yellow"]

# Silueta asimétrica, ala de papel recortado, patas desparejas y pico imposible.
# M/L/C/Q/Z se convierten a SVG y a curvas muestreadas para Pillow.
SHAPES = [
 (INK,None,0,[("M",159,293),("L",55,332),("L",92,269),("L",71,257),("L",175,246),("Z",)]),
 (YELLOW,None,0,[("M",160,262),("C",230,224,334,247,345,310),("C",369,375,304,425,242,419),("C",175,431,126,383,137,322),("Z",)]),
 (WHITE,None,0,[("M",141,227),("C",116,181,127,115,176,96),("C",229,67,276,88,309,132),("C",355,187,336,247,284,272),("C",234,297,168,273,141,227),("Z",)]),
 (INK,None,0,[("M",132,167),("C",126,128,160,94,204,87),("L",192,61),("L",232,89),("L",259,49),("L",264,101),("L",294,82),("L",282,123),("C",304,130,316,146,323,163),("L",276,150),("L",247,139),("L",209,151),("L",177,151),("L",150,175),("Z",)]),
 ("#111113",None,0,[("M",132,192),("C",174,172,225,166,303,168),("C",346,170,352,223,307,246),("L",223,258),("L",147,239),("L",130,217),("Z",)]),
 (WHITE,None,0,[("M",162,249),("L",253,267),("L",211,295),("L",174,275),("Z",)]),
 (INK,None,0,[("M",179,320),("C",214,294,277,307,294,337),("L",268,343),("L",287,354),("L",252,356),("L",264,372),("C",215,393,173,367,179,320),("Z",)]),
 (None,BLUE,3,[("M",191,331),("Q",224,344,260,328)]),
 (None,WHITE,2,[("M",195,344),("Q",220,354,245,349)]),
 (None,INK,4,[("M",304,360),("L",314,352),("M",306,375),("L",321,366),("M",296,390),("L",311,384)]),
 (None,WHITE,5,[("M",215,415),("L",204,455),("L",173,462),("M",204,455),("L",223,466)]),
 (None,WHITE,5,[("M",278,411),("L",294,449),("L",327,459),("M",294,449),("L",282,465)]),
 (None,BLUE,2,[("M",81,470),("L",433,470)]),
 (INK,WHITE,2,[("M",313,179),("L",485,213),("L",346,245),("L",313,228),("Z",)]),
 (None,BLUE,3,[("M",337,226),("L",465,214)]),
]

def points(commands):
    result=[]
    current=(0,0)
    start=None
    for command in commands:
        op,*v=command
        if op in ("M","L"):
            current=tuple(v);result.append(current)
            if op=="M": start=current
        elif op in ("C","Q"):
            a=current
            for i in range(1,33):
                t=i/32;u=1-t
                if op=="C":
                    p=(u**3*a[0]+3*u*u*t*v[0]+3*u*t*t*v[2]+t**3*v[4],
                       u**3*a[1]+3*u*u*t*v[1]+3*u*t*t*v[3]+t**3*v[5])
                else:
                    p=(u*u*a[0]+2*u*t*v[0]+t*t*v[2],u*u*a[1]+2*u*t*v[1]+t*t*v[3])
                result.append(p)
            current=p
        elif op=="Z":
            result.append(start);current=start
    return result

def eye_openness(phase):
    # El cuerpo nunca se mueve. Un solo parpadeo breve cada cuatro segundos.
    return min(1,max(.035,abs(phase-.72)/.06))

def bird_frame(phase):
    im=Image.new("RGBA",(512,512));d=ImageDraw.Draw(im)
    for fill,stroke,width,commands in SHAPES:
        # Múltiples trazos no deben unirse entre sí.
        groups=[]
        for command in commands:
            if command[0]=="M": groups.append([])
            groups[-1].append(command)
        for group in groups:
            p=points(group)
            if fill: d.polygon(p,fill=fill)
            if stroke: d.line(p,fill=stroke,width=width,joint="curve")
    openness=eye_openness(phase)
    eye=Image.new("RGBA",(140,140));e=ImageDraw.Draw(eye)
    e.ellipse((8,6,126,132),fill=WHITE,outline=BLUE,width=3)
    e.ellipse((60,37,111,97),fill=YELLOW)
    e.ellipse((70,45,111,90),fill="#111113")
    e.polygon([(87,48),(88,61),(101,62),(89,65),(88,76),(84,65),(77,63),(85,60)],fill=WHITE)
    eye=eye.resize((140,max(5,round(140*openness))),Image.Resampling.LANCZOS)
    im.alpha_composite(eye,(200,round(192-eye.height/2)))
    return im

def svg(animated=False,background=True,class_name=""):
    parts=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512" class="{class_name}" role="img" aria-label="Bichofué de papel, con ojo enorme y pico asimétrico">']
    parts.append('<title>Bienteveo · el observador de papel</title>')
    if animated:
        parts.append('<style>.bienteveo-eye{transform-origin:270px 192px;animation:bienteveo-blink 4s linear infinite}@keyframes bienteveo-blink{0%,66%,78%,100%{transform:scaleY(1)}72%{transform:scaleY(.035)}}@media(prefers-reduced-motion:reduce){.bienteveo-eye{animation:none}}</style>')
    if background: parts.append(f'<rect width="512" height="512" rx="72" fill="{C["background"]}"/>')
    for fill,stroke,width,commands in SHAPES:
        data=" ".join(str(c[0])+" "+" ".join(str(n) for n in c[1:]) for c in commands)
        parts.append(f'<path d="{data}" fill="{fill or "none"}" stroke="{stroke or "none"}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"/>')
    parts.append(f'<g class="bienteveo-eye"><ellipse cx="267" cy="191" rx="59" ry="63" fill="{WHITE}" stroke="{BLUE}" stroke-width="3"/><ellipse cx="285.5" cy="189" rx="25.5" ry="30" fill="{YELLOW}"/><ellipse cx="290.5" cy="189.5" rx="20.5" ry="22.5" fill="#111113"/><path d="M287 170 288 183 301 184 289 187 288 198 284 187 277 185 285 182Z" fill="{WHITE}"/></g></svg>')
    return "\n".join(parts)+"\n"

if __name__=="__main__":
    (ROOT/"assets/bienteveo.svg").write_text(svg(),encoding="utf-8")
    (ROOT/"assets/motion/bienteveo-loop.svg").write_text(svg(animated=True),encoding="utf-8")
    html_path=ROOT/"examples/motion.html"
    html=html_path.read_text(encoding="utf-8")
    html,count=re.subn(r'<svg[^>]*class="bird".*?</svg>',lambda m:svg(animated=True,background=False,class_name="bird"),html,count=1,flags=re.S)
    assert count==1,"No se encontró el personaje de la demo"
    html_path.write_text(html,encoding="utf-8")
    print("Personaje actualizado en SVG estático, SVG con parpadeo y demo HTML")

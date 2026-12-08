"""Comprueba metadatos, enlaces locales, SVG y archivos de imagen del paquete."""
from pathlib import Path
import re
import xml.etree.ElementTree as ET
from urllib.parse import unquote, urlsplit
import yaml
from PIL import Image, ImageChops

ROOT = Path(__file__).resolve().parents[1]

def main():
    skill = (ROOT/"SKILL.md").read_text(encoding="utf-8")
    front = re.match(r"\A---\s*\n(.*?)\n---",skill,re.S)
    assert front, "Falta frontmatter"
    metadata = yaml.safe_load(front[1])
    assert metadata["name"] == "bienteveo" and metadata["description"].strip()
    ui = yaml.safe_load((ROOT/"agents/openai.yaml").read_text(encoding="utf-8"))["interface"]
    assert 25 <= len(ui["short_description"]) <= 64
    assert "$bienteveo" in ui["default_prompt"]
    for key in ("icon_small","icon_large"):
        assert (ROOT/ui[key]).is_file(),ui[key]
    # Recursos del paquete: output y tmp quedan fuera intencionalmente.
    files = [p for p in ROOT.rglob("*") if p.is_file() and not any(
        s in {".git","output","tmp",".venv",".wrangler","node_modules","__pycache__"} for s in p.relative_to(ROOT).parts)]
    links = 0
    for path in files:
        if path.suffix == ".md":
            text = path.read_text(encoding="utf-8")
            targets = re.findall(r"\]\(([^)]+)\)",text)+re.findall(r'(?:src|href)="([^"]+)"',text)
            for target in targets:
                target = target.split(' "')[0]
                parsed = urlsplit(target)
                if parsed.scheme or parsed.netloc or not parsed.path:
                    continue
                local = (path.parent/unquote(parsed.path)).resolve()
                assert local.is_relative_to(ROOT),f"Enlace fuera del paquete: {path}: {target}"
                assert local.exists(),f"Enlace roto: {path}: {target}"
                links += 1
        elif path.suffix == ".svg":
            svg = ET.parse(path).getroot()
            assert svg.tag.endswith("svg") and ("viewBox" in svg.attrib or
                {"width","height"}.issubset(svg.attrib)), f"SVG sin tamaño: {path}"
            for elem in svg.iter():
                assert not elem.tag.endswith("script"),f"Script SVG: {path}"
                assert not any(k.lower().startswith("on") for k in elem.attrib),f"Evento SVG: {path}"
                for key,val in elem.attrib.items():
                    if key.endswith("href"):
                        assert val.startswith("#"),f"Recurso SVG externo: {path}"
        elif path.suffix.lower() in {".png",".gif",".jpg"}:
            with Image.open(path) as im:
                im.verify()
    with Image.open(ROOT/"assets/brand/hero.gif") as gif:
        assert gif.n_frames >= 2 and gif.info["loop"] == 0
        first = gif.convert("RGB")
        differences=[]
        duration=0
        for i in range(gif.n_frames):
            gif.seek(i)
            duration+=gif.info["duration"]
            box=ImageChops.difference(first,gif.convert("RGB")).getbbox()
            if box:
                differences.append(box)
                assert box[0]>=915 and box[1]>=170 and box[2]<=1020 and box[3]<=275, "Se mueve algo fuera del ojo"
        assert differences, "El GIF no cambia entre fotogramas"
        assert duration==4000, "La duración del loop cambió"
    print(f"OK: skill, metadatos, {links} enlaces locales y recursos de {len(files)} archivos")

if __name__ == "__main__":
    main()

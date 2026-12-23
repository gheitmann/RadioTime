#!/usr/bin/env python3
"""Generate per-skin RadioTime layouts from setup/skin/Blue3wide for 1.39 skins."""
import json, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
MATRIX = pathlib.Path(r"C:\OpenCode\mp-tools\audit\skin_plugin_matrix.json")
SRC = ROOT / "setup" / "skin" / "Blue3wide"
OUT = ROOT / "Skins"
FILES = ["RadioTime.xml", "RadioTimeMiniGuide.xml", "radiotimenowplaying.xml", "RadioTimePresets.xml"]
ASSETS = ["hover_radiotime.png", "radiotime_logo.png"]
X_TAGS = {"posX","width","textureWidth","itemWidth","scrollbarWidth","textXOff","textXOff2","textXOff3","IconXOff","spinWidth","spinPosX","buttonX","buttonwidth","PinIconWidth","PinIconXOff"}
Y_TAGS = {"posY","height","textureHeight","itemHeight","scrollbarHeight","textYOff","textYOff2","textYOff3","IconYOff","spinHeight","spinPosY","buttonY","buttonheight","PinIconHeight","PinIconYOff"}
TAG_RE = re.compile(r"<([A-Za-z_][A-Za-z0-9_]*)>(\d+)</\1>")
def scale_xml(text, sx, sy):
    if sx == 1.0 and sy == 1.0:
        return text
    def repl(m):
        tag, value = m.group(1), int(m.group(2))
        if value == 0: return m.group(0)
        if tag in X_TAGS: factor = sx
        elif tag in Y_TAGS: factor = sy
        else: return m.group(0)
        return "<%s>%d</%s>" % (tag, max(1, int(round(value * factor))), tag)
    return TAG_RE.sub(repl, text)
def main():
    data = json.load(open(MATRIX, encoding="utf-8"))
    made = 0
    for item in data["skins"]:
        skin = item["skin"]
        w, h = [int(x) for x in item["resolution"].split("x")]
        sx, sy = w / 1280.0, h / 720.0
        d = OUT / skin
        (d / "Media").mkdir(parents=True, exist_ok=True)
        for name in FILES:
            text = (SRC / name).read_text(encoding="utf-8-sig")
            out = scale_xml(text, sx, sy)
            skinroot = pathlib.Path("C:/OpenCode/audit-full-x64/data/skin") / skin
            lines = []
            for line in out.splitlines(True):
                if "<import>" in line and ".xml</import>" in line:
                    imp = line.split("<import>", 1)[1].split("</import>", 1)[0].strip()
                    if not (skinroot / imp).exists():
                        continue
                lines.append(line)
            out = "".join(lines)
            if skin == "aMPed":
                out = out.replace("<controls>", "<controls>" + chr(10) + "    <import>aMPed.settings.xml</import>", 1)
            (d / name).write_text(out, encoding="utf-8")
        for a in ASSETS:
            (d / "Media" / a).write_bytes((SRC / "Media" / a).read_bytes())
        made += 1
    print("total", made)
if __name__ == "__main__":
    main()

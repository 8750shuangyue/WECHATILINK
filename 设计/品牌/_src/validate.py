# -*- coding: utf-8 -*-
import os
import re
import xml.etree.ElementTree as ET

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

svgs = [
    "logo.svg", "logo-dark.svg", "logo-mono.svg", "logo-mono-dark.svg",
    "logo-icon.svg", "logo-glyph.svg", "logo-glyph-dark.svg",
    "方向/03-SP猫爪芽-浅底.svg",
]
for s in svgs:
    try:
        r = ET.parse(s).getroot()
        print("OK  ", s, r.get("width"), r.get("height"), r.get("viewBox"))
    except Exception as e:
        print("FAIL", s, e)

for p in ["icon-32.png", "icon-180.png", "icon-512.png", "icon-1024.png",
          "品牌样式.png", "应用/社媒图-1080.png", "应用/网页页头-1440.png"]:
    im = Image.open(p)
    print("IMG ", p, im.size, im.mode, "corner", im.convert("RGBA").getpixel((0, 0)))

html = open("品牌样式.html", encoding="utf-8").read()
refs = sorted(set(re.findall(r'(?:src|href)="([^"]+)"', html)))
for r in refs:
    if r.startswith("data:") or r.startswith("#"):
        continue
    print(("OK  " if os.path.exists(r) else "MISSING ") + r)

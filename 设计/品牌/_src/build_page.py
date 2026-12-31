# -*- coding: utf-8 -*-
"""组装《品牌样式.html》：内嵌字体子集 + 渲染整页 PNG。"""
import base64
import os
import re
import tempfile

from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools import subset
from PIL import Image

import build_brand as B

BASE = B.BASE
ROOT = B.ROOT
FONTS = B.FONTS
TEMPLATE = os.path.join(BASE, "brand_sheet.template.html")


def b64_woff2_bytes(raw):
    return base64.b64encode(raw).decode()


def latin_face(family, filename, weight):
    raw = open(os.path.join(FONTS, filename), "rb").read()
    return (
        f"@font-face{{font-family:'{family}';font-style:normal;font-weight:{weight};font-display:swap;"
        f"src:url(data:font/woff2;base64,{b64_woff2_bytes(raw)}) format('woff2');}}"
    )


def make_cn_subset(chars, weight):
    vf_path = r"C:\Windows\Fonts\NotoSansSC-VF.ttf"
    font = TTFont(vf_path)
    font = instantiateVariableFont(font, {"wght": weight}, inplace=False)
    opts = subset.Options()
    opts.flavor = "woff2"
    opts.name_IDs = ["*"]
    opts.name_legacy = True
    opts.notdef_outline = True
    opts.recalc_bounds = True
    opts.drop_tables += ["FFTM"]
    sub = subset.Subsetter(options=opts)
    sub.populate(text=chars)
    sub.subset(font)
    out = os.path.join(FONTS, f"NotoSansSC-subset-{weight}.woff2")
    font.flavor = "woff2"
    font.save(out)
    raw = open(out, "rb").read()
    print("  Noto Sans SC", weight, len(raw), "bytes")
    return (
        f"@font-face{{font-family:'Noto Sans SC';font-style:normal;font-weight:{weight};font-display:swap;"
        f"src:url(data:font/woff2;base64,{b64_woff2_bytes(raw)}) format('woff2');}}"
    )


def build_wrong_color():
    """错误示例：把品牌色换成紫 + 橙。"""
    src = open(os.path.join(ROOT, "logo.svg"), encoding="utf-8").read()
    wrong = (
        src.replace(B.FOREST, "#4A37C9")
           .replace(B.SPROUT, "#FFC857")
           .replace(B.LEAF, "#FF9F45")
           .replace(B.MUTED, "#7B6BCB")
           .replace("Sekai PetPlant 标志（浅底标准版）", "错误示例：随意换色")
    )
    out = os.path.join(BASE, "wrong-color.svg")
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(wrong)


def trim_png(png_path, bg=(238, 240, 234), pad=0):
    """裁掉底部与背景同色的空白，保留整页内容。"""
    im = Image.open(png_path).convert("RGB")
    w, h = im.size
    px = im.load()
    last = h - 1
    while last > 0:
        row_same = True
        for x in range(0, w, 4):
            if px[x, last] != bg:
                row_same = False
                break
        if not row_same:
            break
        last -= 1
    new_h = min(h, last + 1 + pad)
    return im.crop((0, 0, w, new_h))


def main():
    template = open(TEMPLATE, encoding="utf-8").read()

    # 收集模板中的所有字符，做中文字体子集
    chars = "".join(sorted(set(template)))
    # 补上常用 ASCII 与标点，便于以后改字
    chars += "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz !\"#$%&'()*+,-./:;<=>?@[\\]^_`{|}~·—…“”‘’「」《》、。，；：？！（）×≥≤÷→"
    print("subset chars:", len(set(chars)))

    faces = [
        latin_face("Fredoka", "Fredoka-600.woff2", 600),
        latin_face("Fredoka", "Fredoka-700.woff2", 700),
        latin_face("Nunito", "Nunito-400.woff2", 400),
        latin_face("Nunito", "Nunito-600.woff2", 600),
        latin_face("Nunito", "Nunito-700.woff2", 700),
    ]
    for w in (400, 500, 600, 700, 800):
        faces.append(make_cn_subset(chars, w))

    html = template.replace("/*__FONT_FACES__*/", "\n".join(faces))
    out_html = os.path.join(ROOT, "品牌样式.html")
    with open(out_html, "w", encoding="utf-8") as fh:
        fh.write(html)
    print("wrote", out_html, len(html), "bytes")

    build_wrong_color()

    # 渲染整页（先给足高度，再裁掉底部空白）
    tmp_png = os.path.join(tempfile.mkdtemp(prefix="sekai-sheet-"), "sheet.png")
    B.render_html_file(out_html, tmp_png, 1440, 8200, scale=1)
    im = trim_png(tmp_png, pad=40)
    out_png = os.path.join(ROOT, "品牌样式.png")
    im.save(out_png)
    print("wrote", out_png, im.size)


if __name__ == "__main__":
    main()

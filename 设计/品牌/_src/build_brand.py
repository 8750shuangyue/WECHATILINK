# -*- coding: utf-8 -*-
"""Sekai PetPlant 正式 logo 构建脚本。

用法：python build_brand.py
- 读取 _src/fonts 中的 Fredoka（SIL OFL 1.1）把字标转成轮廓路径，文件不依赖任何字体。
- 生成 设计/品牌/ 根目录下的正式 SVG 与图标 PNG。
"""
import base64
import os
import subprocess
import tempfile
import time

from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.boundsPen import BoundsPen
from PIL import Image

BASE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(BASE)
FONTS = os.path.join(BASE, "fonts")
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

# --------------------------------------------------------------------------
# 颜色
# --------------------------------------------------------------------------
FOREST = "#143F31"   # 深林绿：主色
SPROUT = "#B7E59A"   # 新芽绿：爪垫、深底叶片
LEAF = "#9BC77E"     # 嫩叶绿：浅底叶片
PAPER = "#FDFDF9"    # 暖白
MUTED = "#5F6F66"    # 次级字
DARKSUB = "#BFD2C6"  # 深底次级字

# --------------------------------------------------------------------------
# 图形（单位与概念稿一致，便于并排比对）
# --------------------------------------------------------------------------
S_PATH = "M77 38C57 21 27 28 23 54C19 81 75 70 77 99C79 126 47 140 19 121"
LEAF_PATH = "M70 38C74 20 89 8 105 9C100 26 88 39 71 43Z"
P_STEM = "M84 44V131"
P_BOWL = "M84 47H108C138 47 138 97 108 97H84Z"
PAW = [
    ("ellipse", {"cx": "107", "cy": "80.2", "rx": "8", "ry": "6.2"}),
    ("circle", {"cx": "96.6", "cy": "69.6", "r": "3.4"}),
    ("circle", {"cx": "107", "cy": "66", "r": "3.4"}),
    ("circle", {"cx": "117.4", "cy": "69.6", "r": "3.4"}),
]


def paw_svg(fill):
    out = []
    for tag, attrs in PAW:
        a = " ".join(f'{k}="{v}"' for k, v in attrs.items())
        out.append(f"<{tag} {a} fill=\"{fill}\"/>")
    return "".join(out)


def mark_group(body, leaf, bowl, paw, stroke=16, pill=16, stroke_col=None):
    """SP 猫爪芽符号；返回 <g> 内部内容（不含外层 transform）。"""
    return (
        f'<path d="{S_PATH}" fill="none" stroke="{body}" stroke-width="{stroke}" stroke-linecap="round" stroke-linejoin="round"/>'
        f'<path d="{LEAF_PATH}" fill="{leaf}"/>'
        f'<path d="{P_STEM}" fill="none" stroke="{body}" stroke-width="{stroke}" stroke-linecap="round"/>'
        f'<path d="{P_BOWL}" fill="{bowl}" stroke="{body}" stroke-width="{pill}" stroke-linejoin="round"/>'
        f'{paw_svg(paw)}'
    )


def mark_color(variant="light"):
    if variant == "light":      # 浅底：深林绿 + 嫩叶绿 + 新芽绿，爪印深林绿
        return mark_group(FOREST, LEAF, SPROUT, FOREST)
    if variant == "dark":       # 深底：暖白 + 新芽绿，爪印深林绿
        return mark_group(PAPER, SPROUT, SPROUT, FOREST)
    raise ValueError(variant)


def mark_mono(color=FOREST):
    """单色版：全部同色，爪印镂空（透明）。"""
    mask = (
        '<mask id="pawHole" maskUnits="userSpaceOnUse" x="70" y="40" width="80" height="70">'
        '<rect x="70" y="40" width="80" height="70" fill="#fff"/>'
        f'{paw_svg("#000")}'
        '</mask>'
    )
    return (
        f'<defs>{mask}</defs>'
        f'<path d="{S_PATH}" fill="none" stroke="{color}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/>'
        f'<path d="{LEAF_PATH}" fill="{color}"/>'
        f'<path d="{P_STEM}" fill="none" stroke="{color}" stroke-width="16" stroke-linecap="round"/>'
        f'<g mask="url(#pawHole)">'
        f'<path d="{P_BOWL}" fill="{color}" stroke="{color}" stroke-width="16" stroke-linejoin="round"/>'
        f'</g>'
    )


# --------------------------------------------------------------------------
# 字标（Fredoka → 轮廓路径）
# --------------------------------------------------------------------------
def load_font(name):
    return TTFont(os.path.join(FONTS, name))


def text_outline(text, font, size, tracking=0.0):
    """返回 (内部路径字符串（基于 0,0 原点）, 墨迹 bbox(xmin,ymin,xmax,ymax), 前进宽度)。"""
    cmap = font.getBestCmap()
    glyph_set = font.getGlyphSet()
    hmtx = font["hmtx"]
    upem = font["head"].unitsPerEm
    scale = size / upem
    parts = []
    cursor = 0.0
    xmin = ymin = float("inf")
    xmax = ymax = float("-inf")
    for i, ch in enumerate(text):
        gname = cmap[ord(ch)]
        pen = SVGPathPen(glyph_set)
        glyph_set[gname].draw(pen)
        cmds = pen.getCommands()
        if cmds:
            parts.append(
                f'<path transform="translate({cursor:.3f} 0) scale({scale:.6f} {-scale:.6f})" d="{cmds}"/>'
            )
        bp = BoundsPen(glyph_set)
        glyph_set[gname].draw(bp)
        if bp.bounds:
            x0, y0, x1, y1 = bp.bounds
            xmin = min(xmin, cursor + x0 * scale)
            xmax = max(xmax, cursor + x1 * scale)
            ymin = min(ymin, -y1 * scale)
            ymax = max(ymax, -y0 * scale)
        cursor += hmtx[gname][0] * scale + (tracking if i < len(text) - 1 else 0)
    return "".join(parts), (xmin, ymin, xmax, ymax), cursor


F_PLANT = load_font("Fredoka-700.ttf")
F_SEKAI = load_font("Fredoka-600.ttf")

PP_RAW, PP_BOX, _ = text_outline("PetPlant", F_PLANT, 66, tracking=-1.0)
SK_RAW, SK_BOX, _ = text_outline("Sekai", F_SEKAI, 27, tracking=3.2)

# 光学校正：把 Sekai 的左墨迹与 PetPlant 的左墨迹对齐
PP_LEFT = 220.0
PP_BASELINE = 183.0
PP_X = PP_LEFT - PP_BOX[0]
SK_X = PP_LEFT - SK_BOX[0] + 1.0   # 小字视觉上略微右缩
SK_BASELINE = 119.0


def wordmark(color_main, color_sub):
    return (
        f'<g transform="translate(0 {SK_BASELINE})" fill="{color_sub}" aria-label="Sekai">'
        f'<g transform="translate({SK_X:.4f} 0)">{SK_RAW}</g></g>'
        f'<g transform="translate(0 {PP_BASELINE})" fill="{color_main}" aria-label="PetPlant">'
        f'<g transform="translate({PP_X:.4f} 0)">{PP_RAW}</g></g>'
    )


# --------------------------------------------------------------------------
# 浏览器栅格化（透明背景）
# --------------------------------------------------------------------------
CHROME_PROFILE = os.path.join(tempfile.gettempdir(), "chrome-sekai-brand")


def render_html_file(html_path, out_png, width, height, scale=1):
    url = "file:///" + html_path.replace("\\", "/").replace(" ", "%20").replace("#", "%23")
    # 中文路径也要百分号编码
    from urllib.parse import quote
    url = "file:///" + quote(html_path.replace("\\", "/"), safe="/:")
    cmd = [
        CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-sandbox",
        f"--user-data-dir={CHROME_PROFILE}", "--force-device-scale-factor=%s" % scale,
        "--default-background-color=00000000",
        f"--window-size={width},{height}", f"--screenshot={out_png}", url,
    ]
    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False)
    for _ in range(30):
        if os.path.exists(out_png) and os.path.getsize(out_png) > 0:
            return out_png
        time.sleep(0.2)
    raise RuntimeError("Chrome screenshot failed: " + out_png)


def render_svg_to_png(svg_text, out_png, width, height, scale=1, transparent=True):
    tmpdir = tempfile.mkdtemp(prefix="sekai-brand-")
    svg_path = os.path.join(tmpdir, "art.svg")
    html_path = os.path.join(tmpdir, "art.html")
    with open(svg_path, "w", encoding="utf-8") as fh:
        fh.write(svg_text)
    bg = "transparent" if transparent else "#FDFDF9"
    html = (
        f'<!doctype html><meta charset="utf-8"><style>html,body{{margin:0;background:{bg}}}'
        f'img{{display:block;width:{width}px;height:{height}px}}</style>'
        f'<img src="art.svg" width="{width}" height="{height}">'
    )
    with open(html_path, "w", encoding="utf-8") as fh:
        fh.write(html)
    return render_html_file(html_path, out_png, width, height, scale=scale)


def ink_bbox(png_path):
    im = Image.open(png_path).convert("RGBA")
    alpha = im.getchannel("A")
    return alpha.getbbox()


# --------------------------------------------------------------------------
# 1) 求符号本身的墨迹范围（用于图标居中与适配）
# --------------------------------------------------------------------------
def measure_mark_bbox():
    art = (
        '<svg xmlns="http://www.w3.org/2000/svg" width="900" height="900" viewBox="-20 -20 180 180">'
        + mark_color("light") + '</svg>'
    )
    tmp = os.path.join(tempfile.mkdtemp(prefix="sekai-measure-"), "m.png")
    render_svg_to_png(art, tmp, 900, 900)
    x0, y0, x1, y1 = ink_bbox(tmp)
    k = 180.0 / 900.0
    return (-20 + x0 * k, -20 + y0 * k, -20 + x1 * k, -20 + y1 * k)


MARK_BOX = measure_mark_bbox()
MARK_W = MARK_BOX[2] - MARK_BOX[0]
MARK_H = MARK_BOX[3] - MARK_BOX[1]
MARK_CX = (MARK_BOX[0] + MARK_BOX[2]) / 2
MARK_CY = (MARK_BOX[1] + MARK_BOX[3]) / 2


# --------------------------------------------------------------------------
# 2) 资产定义
# --------------------------------------------------------------------------
def build_icon_svg(rx=16, target_h=51.0, bg=FOREST, variant="dark"):
    s = target_h / MARK_H
    tx = 32 - MARK_CX * s
    ty = 32 - MARK_CY * s
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="64" height="64" viewBox="0 0 64 64" role="img" aria-labelledby="t d">'
        '<title id="t">Sekai PetPlant 图标</title>'
        '<desc id="d">深林绿圆角方块中的 SP 字母：S 像卷起的猫尾并长出一片嫩芽，P 的圆肚是带爪印的新芽绿爪垫。</desc>'
        f'<rect width="64" height="64" rx="{rx}" fill="{bg}"/>'
        f'<g transform="translate({tx:.3f} {ty:.3f}) scale({s:.5f})">{mark_color(variant)}</g>'
        '</svg>'
    )


def build_logo_svg(mode="light", canvas=None):
    """横向主标：符号 + Sekai / PetPlant 字标。"""
    if mode == "light":
        mark = mark_color("light")
        main, sub = FOREST, MUTED
        title = "Sekai PetPlant 标志（浅底标准版）"
    elif mode == "dark":
        mark = mark_color("dark")
        main, sub = PAPER, DARKSUB
        title = "Sekai PetPlant 标志（深底版）"
    elif mode == "mono":
        mark = mark_mono(FOREST)
        main, sub = FOREST, FOREST
        title = "Sekai PetPlant 标志（单色版）"
    elif mode == "mono-white":
        mark = mark_mono(PAPER)
        main, sub = PAPER, PAPER
        title = "Sekai PetPlant 标志（单色反白版）"
    else:
        raise ValueError(mode)

    vb = canvas or (-12, -8, 506, 232)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{vb[2]}" height="{vb[3]}" viewBox="{vb[0]} {vb[1]} {vb[2]} {vb[3]}" role="img" aria-labelledby="t d">'
        f'<title id="t">{title}</title>'
        '<desc id="d">左侧为 SP 猫爪芽字母标：S 尾梢长出一片嫩芽，P 的圆肚里是爪印；右侧为 Sekai PetPlant 字标。</desc>'
        f'<g transform="translate(43 43) scale(1.1)">{mark}</g>'
        f'{wordmark(main, sub)}'
        '</svg>'
    )


def build_glyph_svg(color_mode="light"):
    pad = 5.0
    vb = (MARK_BOX[0] - pad, MARK_BOX[1] - pad, MARK_W + pad * 2, MARK_H + pad * 2)
    mark = mark_color(color_mode) if color_mode in ("light", "dark") else mark_mono(FOREST)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{vb[2]:.0f}" height="{vb[3]:.0f}" viewBox="{vb[0]:.2f} {vb[1]:.2f} {vb[2]:.2f} {vb[3]:.2f}" role="img">'
        '<title>Sekai PetPlant 符号（透明底）</title>'
        f'{mark}</svg>'
    )


def measure_lockup_bbox():
    draft = build_logo_svg("light", canvas=(-80, -80, 700, 420))
    tmp = os.path.join(tempfile.mkdtemp(prefix="sekai-measure-"), "l.png")
    render_svg_to_png(draft, tmp, 700, 420)
    x0, y0, x1, y1 = ink_bbox(tmp)
    return (-80 + x0, -80 + y0, -80 + x1, -80 + y1)


def main():
    import math
    lock_box = measure_lockup_bbox()
    print("MARK_BOX", tuple(round(v, 2) for v in MARK_BOX), "size", round(MARK_W, 2), round(MARK_H, 2))
    print("LOCK_BOX", tuple(round(v, 2) for v in lock_box))

    pad = 12.0
    x = math.floor(lock_box[0] - pad)
    y = math.floor(lock_box[1] - pad)
    w = math.ceil(lock_box[2] + pad) - x
    h = math.ceil(lock_box[3] + pad) - y
    canvas = (x, y, w, h)
    print("LOGO_CANVAS", canvas, "aspect %.3f" % (w / h))

    files = {
        "logo.svg": build_logo_svg("light", canvas=canvas),
        "logo-dark.svg": build_logo_svg("dark", canvas=canvas),
        "logo-mono.svg": build_logo_svg("mono", canvas=canvas),
        "logo-mono-dark.svg": build_logo_svg("mono-white", canvas=canvas),
        "logo-icon.svg": build_icon_svg(target_h=51.0),
        "logo-glyph.svg": build_glyph_svg("light"),
        "logo-glyph-dark.svg": build_glyph_svg("dark"),
    }
    for name, svg in files.items():
        path = os.path.join(ROOT, name)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(svg)
        print("wrote", name, len(svg), "bytes")

    icon_svg = files["logo-icon.svg"]
    for size in (32, 180, 512, 1024):
        out = os.path.join(ROOT, f"icon-{size}.png")
        render_svg_to_png(icon_svg, out, size, size)
        im = Image.open(out)
        print("wrote", os.path.basename(out), im.size, im.mode)


if __name__ == "__main__":
    main()

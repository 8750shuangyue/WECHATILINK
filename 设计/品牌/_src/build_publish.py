#!/usr/bin/env python3
"""Build the public static showcase for the Sekai PetPlant brand system."""

from pathlib import Path
import re
import shutil


BRAND = Path(__file__).resolve().parent.parent
OUT = BRAND / "发布"

FONT_FILES = {
    ("Fredoka", "600"): "Fredoka-600.woff2",
    ("Fredoka", "700"): "Fredoka-700.woff2",
    ("Nunito", "400"): "Nunito-400.woff2",
    ("Nunito", "600"): "Nunito-600.woff2",
    ("Nunito", "700"): "Nunito-700.woff2",
    ("Noto Sans SC", "400"): "NotoSansSC-subset-400.woff2",
    ("Noto Sans SC", "500"): "NotoSansSC-subset-500.woff2",
    ("Noto Sans SC", "600"): "NotoSansSC-subset-600.woff2",
    ("Noto Sans SC", "700"): "NotoSansSC-subset-700.woff2",
    ("Noto Sans SC", "800"): "NotoSansSC-subset-800.woff2",
}


def externalize_fonts(html: str) -> str:
    """Replace data: font URIs because the publish CSP blocks them."""

    def swap(match: re.Match[str]) -> str:
        block = match.group(0)
        family = re.search(r"font-family:'([^']+)'", block)
        weight = re.search(r"font-weight:(\d+)", block)
        if not family or not weight:
            return block
        filename = FONT_FILES[(family.group(1), weight.group(1))]
        return re.sub(
            r"src:url\(data:font/woff2;base64,[^)]+\) format\('woff2'\);",
            f"src:url(fonts/{filename}) format('woff2');",
            block,
        )

    return re.sub(r"@font-face\{[^}]*\}", swap, html)


def main() -> None:
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)

    files = [
        "logo.svg",
        "logo-dark.svg",
        "logo-mono.svg",
        "logo-mono-dark.svg",
        "logo-icon.svg",
        "logo-glyph.svg",
        "logo-glyph-dark.svg",
        "icon-32.png",
        "icon-180.png",
        "icon-512.png",
        "icon-1024.png",
        "品牌样式.png",
        "品牌规范.md",
        "README.md",
    ]
    for name in files:
        shutil.copy2(BRAND / name, OUT / name)

    # The sheet's negative example is kept in _src in the working pack. Publish
    # it at the web root and rewrite that single reference.
    shutil.copy2(BRAND / "_src" / "wrong-color.svg", OUT / "wrong-color.svg")

    for folder in ("方向", "应用"):
        shutil.copytree(BRAND / folder, OUT / folder)

    (OUT / "fonts").mkdir()
    for filename in sorted(set(FONT_FILES.values())):
        shutil.copy2(BRAND / "_src" / "fonts" / filename, OUT / "fonts" / filename)

    html = (BRAND / "品牌样式.html").read_text(encoding="utf-8")
    html = html.replace('src="_src/wrong-color.svg"', 'src="wrong-color.svg"')
    html = externalize_fonts(html)
    html = html.replace(
        "<span>本页，离线自包含（字体已内嵌）</span>",
        "<span>品牌规范展示页（发布版字体按需加载）</span>",
    )

    marker = '<meta name="viewport" content="width=device-width, initial-scale=1">'
    additions = (
        '<meta name="description" content="Sekai PetPlant 品牌规范 v1.0：'
        'SP 猫爪芽 Logo 家族、配色、字体、禁用示例与应用样例。">\n'
        '<link rel="icon" type="image/png" href="icon-180.png">'
    )
    if 'name="description"' not in html:
        html = html.replace(marker, marker + "\n" + additions, 1)

    (OUT / "index.html").write_text(html, encoding="utf-8")
    print("Built", OUT)


if __name__ == "__main__":
    main()

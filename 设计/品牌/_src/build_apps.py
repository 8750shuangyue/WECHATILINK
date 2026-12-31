# -*- coding: utf-8 -*-
"""生成两张品牌应用样例：社媒方图 1080、官网页头 1440。"""
import base64
import os
import shutil

import build_brand as B

BASE = B.BASE
ROOT = B.ROOT
APPS = os.path.join(ROOT, "应用")
os.makedirs(APPS, exist_ok=True)


def font_face(family, filename, weight):
    raw = open(os.path.join(B.FONTS, filename), "rb").read()
    b64 = base64.b64encode(raw).decode()
    return (
        f"@font-face{{font-family:'{family}';font-style:normal;font-weight:{weight};font-display:block;"
        f"src:url(data:font/woff2;base64,{b64}) format('woff2');}}"
    )


FONT_CSS = (
    font_face("Fredoka", "Fredoka-600.woff2", 600)
    + font_face("Fredoka", "Fredoka-700.woff2", 700)
    + font_face("Nunito", "Nunito-600.woff2", 600)
    + font_face("Nunito", "Nunito-700.woff2", 700)
)

# 中文子集在 build_page.py 里统一生成；这两张样例先引用本机 Noto Sans SC
CN_FONT = '"Noto Sans SC","Microsoft YaHei","PingFang SC",sans-serif'


def abs_uri(path):
    from urllib.parse import quote
    return "file:///" + quote(path.replace("\\", "/"), safe="/:")


def logo_data_uri(name="logo.svg"):
    raw = open(os.path.join(ROOT, name), "rb").read()
    return "data:image/svg+xml;base64," + base64.b64encode(raw).decode()


# --------------------------------------------------------------------------
# 1) 社媒方图 1080 × 1080
# --------------------------------------------------------------------------
SOCIAL_HTML = f"""<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><title>Sekai PetPlant · 社媒方图 1080</title>
<style>
{FONT_CSS}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:1080px;height:1080px;overflow:hidden}}
body{{font-family:"Nunito",{CN_FONT};background:#FDFDF9;-webkit-font-smoothing:antialiased}}
.post{{position:relative;width:1080px;height:1080px;background:#FDFDF9;overflow:hidden}}
.shape{{position:absolute;right:-150px;top:-190px;width:430px;height:430px;border-radius:50%;background:#EEF0EA}}
.ring{{position:absolute;right:-132px;bottom:-156px;width:612px;height:612px;border-radius:50%;border:1.6px dashed rgba(31,122,77,.30)}}
.orb{{position:absolute;right:-96px;bottom:-120px;width:560px;height:560px;border-radius:50%;background:#143F31}}
.orb-glyph{{position:absolute;right:112px;bottom:104px;width:306px;height:auto;display:block}}
.top{{position:absolute;left:84px;top:74px;right:84px;display:flex;align-items:center;justify-content:space-between}}
.top .logo{{height:74px;width:auto;display:block}}
.pill{{font-family:{CN_FONT};font-size:25px;font-weight:700;letter-spacing:.05em;color:#143F31;
  border:1.6px solid rgba(20,63,49,.24);border-radius:999px;padding:15px 28px 14px;background:rgba(253,253,249,.72)}}
h1{{position:absolute;left:78px;top:236px;font-family:{CN_FONT};font-weight:800;font-size:110px;line-height:1.16;
  letter-spacing:-.025em;color:#143F31}}
.sub{{position:absolute;left:86px;top:648px;font-family:"Nunito",{CN_FONT};font-size:32px;line-height:1.62;
  font-weight:600;color:#5F6F66;letter-spacing:.005em}}
.chips{{position:absolute;left:84px;top:788px;display:flex;gap:12px}}
.chips span{{font-family:{CN_FONT};font-size:24px;font-weight:700;color:#143F31;background:#EEF0EA;border-radius:999px;padding:12px 22px 11px;white-space:nowrap}}
.foot{{position:absolute;left:86px;bottom:76px}}
.site{{font-family:"Fredoka","Nunito",sans-serif;font-weight:600;font-size:36px;color:#143F31;letter-spacing:.005em}}
.foot .cn{{margin-top:8px;font-family:{CN_FONT};font-size:22px;font-weight:500;letter-spacing:.14em;color:#5F6F66}}
.dot{{position:absolute;border-radius:50%}}
.dot.a{{right:150px;top:664px;width:26px;height:26px;background:#B7E59A}}
.dot.b{{right:96px;top:726px;width:12px;height:12px;background:#9BC77E}}
</style></head>
<body>
  <div class="post">
    <div class="shape"></div>
    <div class="ring"></div>
    <div class="orb"></div>
    <img class="orb-glyph" src="{logo_data_uri('logo-glyph-dark.svg')}" alt="">
    <div class="dot a"></div><div class="dot b"></div>
    <div class="top">
      <img class="logo" src="{logo_data_uri('logo.svg')}" alt="Sekai PetPlant">
      <div class="pill">世宠绿护 · AI 护理助手</div>
    </div>
    <h1>拍一张照，<br>把宠物和绿植<br>照顾好。</h1>
    <p class="sub">AI 识图诊断、护理档案和智能提醒，<br>都在一个地方。</p>
    <div class="chips"><span>拍照问一问</span><span>记下每次照顾</span><span>到点提醒你</span></div>
    <div class="foot">
      <div class="site">sekaipetplant.com</div>
      <div class="cn">Sekai PetPlant · 世宠绿护</div>
    </div>
  </div>
</body></html>
"""

# --------------------------------------------------------------------------
# 2) 官网页头 1440 × 96
# --------------------------------------------------------------------------
HEADER_HTML = f"""<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><title>Sekai PetPlant · 官网页头 1440</title>
<style>
{FONT_CSS}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:1440px;height:96px;overflow:hidden}}
body{{font-family:"Nunito",{CN_FONT};-webkit-font-smoothing:antialiased}}
header{{height:96px;background:#F4F4EE;border-bottom:1px solid rgba(198,211,202,.78)}}
.wrap{{width:1240px;height:96px;margin:0 auto;display:flex;align-items:center;gap:36px}}
.logo{{height:52px;width:auto;display:block}}
nav{{display:flex;align-items:center;gap:36px;margin-left:auto}}
nav a{{font-family:{CN_FONT};font-size:16px;font-weight:600;color:#516259;text-decoration:none;letter-spacing:.01em}}
nav a.active{{color:#143F31}}
.actions{{display:flex;align-items:center;gap:22px}}
.login{{font-family:{CN_FONT};font-size:16px;font-weight:600;color:#516259;text-decoration:none}}
.btn{{display:inline-flex;align-items:center;gap:8px;height:48px;padding:0 24px;border-radius:999px;background:#1F7A4D;
  color:#FDFDF9;font-family:{CN_FONT};font-size:16px;font-weight:700;text-decoration:none;letter-spacing:.01em}}
.btn svg{{width:18px;height:18px}}
</style></head>
<body>
  <header>
    <div class="wrap">
      <img class="logo" src="{logo_data_uri('logo.svg')}" alt="Sekai PetPlant">
      <nav>
        <a class="active" href="#">能做什么</a>
        <a href="#">照护流程</a>
        <a href="#">常见问题</a>
      </nav>
      <div class="actions">
        <a class="login" href="#">登录</a>
        <a class="btn" href="#">开始使用
          <svg viewBox="0 0 20 20" fill="none" aria-hidden="true"><path d="M4 10h11M11 5l5 5-5 5" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/></svg>
        </a>
      </div>
    </div>
  </header>
</body></html>
"""


def main():
    # 社媒图
    social_html_path = os.path.join(APPS, "社媒图-1080.html")
    with open(social_html_path, "w", encoding="utf-8") as fh:
        fh.write(SOCIAL_HTML)
    B.render_html_file(social_html_path, os.path.join(APPS, "社媒图-1080.png"), 1080, 1080)

    # 页头
    header_html_path = os.path.join(APPS, "网页页头-1440.html")
    with open(header_html_path, "w", encoding="utf-8") as fh:
        fh.write(HEADER_HTML)
    B.render_html_file(header_html_path, os.path.join(APPS, "网页页头-1440.png"), 1440, 96)
    print("apps done")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""把 comics/out/<id>/panel-N.png 與 spec 內的說明文字合成一張含文字的漫畫頁（預覽用）。
用法：python3 tools/comics_compose.py comics/case-075.json [--lang zh] [--title 標題]"""
import argparse, json, os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT = "/System/Library/Fonts/STHeiti Medium.ttc"

def wrap(draw, text, font, width):
    lines, cur = [], ""
    for ch in text:
        if draw.textlength(cur + ch, font=font) > width and cur:
            lines.append(cur); cur = ch
        else:
            cur += ch
    if cur: lines.append(cur)
    return lines

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("spec"); ap.add_argument("--lang", default="zh"); ap.add_argument("--title", default="")
    a = ap.parse_args()
    spec = json.load(open(a.spec, encoding="utf-8"))
    d = os.path.join(ROOT, "comics", "out", spec["id"])
    cols, pw, gap, margin = 2, 560, 28, 40
    ph = pw * 2 // 3
    f_cap = ImageFont.truetype(FONT, 26); f_num = ImageFont.truetype(FONT, 30); f_title = ImageFont.truetype(FONT, 44)
    probe = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    caps = [wrap(probe, p["caption"][a.lang], f_cap, pw - 24) for p in spec["panels"]]
    cap_h = max(len(c) for c in caps) * 38 + 24
    rows = (len(caps) + cols - 1) // cols
    top = 110 if a.title else margin
    W = margin * 2 + cols * pw + (cols - 1) * gap
    H = top + rows * (ph + cap_h + gap) + margin - gap
    page = Image.new("RGB", (W, H), (253, 248, 238))
    dr = ImageDraw.Draw(page)
    if a.title: dr.text((margin, 32), a.title, font=f_title, fill=(30, 70, 80))
    for i, p in enumerate(spec["panels"]):
        r, c = divmod(i, cols)
        x = margin + c * (pw + gap); y = top + r * (ph + cap_h + gap)
        img = Image.open(os.path.join(d, f"panel-{i+1}.png")).convert("RGB").resize((pw, ph), Image.LANCZOS)
        page.paste(img, (x, y))
        dr.rectangle([x, y, x + pw, y + ph], outline=(40, 40, 40), width=4)
        dr.ellipse([x + 10, y + 10, x + 54, y + 54], fill=(230, 140, 50), outline=(40, 40, 40), width=3)
        dr.text((x + 32, y + 32), str(i + 1), font=f_num, fill="white", anchor="mm")
        dr.rectangle([x, y + ph, x + pw, y + ph + cap_h], fill=(255, 255, 255), outline=(40, 40, 40), width=4)
        for j, line in enumerate(caps[i]):
            dr.text((x + 12, y + ph + 12 + j * 38), line, font=f_cap, fill=(40, 40, 40))
    out = os.path.join(d, f"comic-preview-{a.lang}.png")
    page.save(out); print(out, page.size)

main()

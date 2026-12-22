#!/usr/bin/env python3
"""把「六格漫畫大圖」切成 6 張 webp，並寫入 data/cases.json 與 data/changelog.json。

用法（在專案根目錄）：
  python3 tools/comics_slice.py <案例編號> <大圖路徑> [--dry-run]
例：
  python3 tools/comics_slice.py 54 ~/Downloads/case54.png

大圖格式：3 列 × 2 欄，格與格之間、外圍有白色間隔。
做的事：
  1. 偵測白色間隔，切成 6 格（每格內縮 3px 去掉白邊），壓成 webp（品質 88），存到 assets/comics/case-0NN-1..6.webp
  2. 把原圖複製到 comics/in/case-0NN-source.png（此資料夾被 .gitignore 忽略，不會進 git）
  3. 在 data/cases.json 該案例加上 comic、comic_sizes、i18n.zh.comic_captions（取自 comics/specs/case-0NN.json）
  4. 在 data/changelog.json 版本號 +0.1.0 並新增一條更新紀錄
  --dry-run：只印出偵測到的格線與尺寸，不寫任何檔案。
需要 Pillow、numpy。簡體由 tools/build_zhcn.py 另外產生（見 comics/GPT_DOT_TASK.md）。
"""
import argparse, json, os, re, shutil, sys, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INSET = 3


def runs(v, thr=240):
    idx = [i for i in range(len(v)) if v[i] > thr]
    out, s, p = [], None, None
    for i in idx:
        if s is None:
            s = i
        elif i != p + 1:
            out.append((s, p)); s = i
        p = i
    if s is not None:
        out.append((s, p))
    return out


def cells(gaps, total, n):
    """依白色間隔算出 n 個區段；外圍白邊與中間間隔都扣掉。"""
    inner = [g for g in gaps if g[0] > 0 and g[1] < total - 1]
    lead = [g for g in gaps if g[0] == 0]
    trail = [g for g in gaps if g[1] >= total - 1]
    if len(inner) != n - 1:
        sys.exit(f"偵測到 {len(inner)} 條中間間隔，預期 {n - 1} 條；請確認這是 3 列×2 欄、有白色間隔的大圖")
    start = (lead[0][1] + 1) if lead else 0
    end = (trail[0][0] - 1) if trail else total - 1
    bounds, cur = [], start
    for g in inner:
        bounds.append((cur, g[0] - 1)); cur = g[1] + 1
    bounds.append((cur, end))
    return [(a + INSET, b - INSET + 1) for a, b in bounds]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("number", type=int)
    ap.add_argument("image")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    from PIL import Image
    import numpy as np

    cid = f"case-{a.number:03d}"
    im = Image.open(os.path.expanduser(a.image)).convert("RGB")
    g = np.asarray(im).astype(float).mean(2)
    xs = ys = None
    for thr in (245, 240, 235, 230):  # 先用嚴格門檻（畫面內有白色貼紙邊框時，例如案例 79）；間隔偏灰時（例如案例 3）再放寬
        try:
            xs = cells(runs(g.mean(0), thr), im.size[0], 2)
            ys = cells(runs(g.mean(1), thr), im.size[1], 3)
            break
        except SystemExit:
            if thr == 230:
                raise
    if thr != 245:
        print("（白色門檻調整為", thr, "才偵測到格線）")
    boxes = [(x0, y0, x1, y1) for (y0, y1) in ys for (x0, x1) in xs]
    print("原圖", im.size, "欄", xs, "列", ys)
    sizes = [[b[2] - b[0], b[3] - b[1]] for b in boxes]
    print("每格尺寸", sizes)
    if a.dry_run:
        return

    spec_path = os.path.join(ROOT, "comics", "specs", f"{cid}.json")
    spec = json.load(open(spec_path, encoding="utf-8"))
    captions = [p["caption"] for p in spec["panels"]]
    if len(captions) != 6:
        sys.exit("spec 的 panels 不是 6 格")

    out_dir = os.path.join(ROOT, "assets", "comics"); os.makedirs(out_dir, exist_ok=True)
    for i, b in enumerate(boxes, 1):
        im.crop(b).save(os.path.join(out_dir, f"{cid}-{i}.webp"), "WEBP", quality=88)
    src_dir = os.path.join(ROOT, "comics", "in"); os.makedirs(src_dir, exist_ok=True)
    shutil.copyfile(os.path.expanduser(a.image), os.path.join(src_dir, f"{cid}-source.png"))

    cp = os.path.join(ROOT, "data", "cases.json")
    cases = json.load(open(cp, encoding="utf-8"))
    case_id = spec.get("id", cid)  # 早期案例 id 是英文代稱（例如 qrcode-cap-demo），spec 內有記
    c = next(x for x in cases if x["id"] in (case_id, cid))
    c["comic"] = [f"assets/comics/{cid}-{i}.webp" for i in range(1, 7)]
    c["comic_sizes"] = sizes
    c["i18n"]["zh"]["comic_captions"] = captions
    with open(cp, "w", encoding="utf-8") as f:
        json.dump(cases, f, ensure_ascii=False, indent=2); f.write("\n")

    lp = os.path.join(ROOT, "data", "changelog.json")
    log = json.load(open(lp, encoding="utf-8"))
    m = re.match(r"v(\d+)\.(\d+)\.(\d+)", log["version"])
    log["version"] = f"v{m.group(1)}.{int(m.group(2)) + 1}.0"
    title = spec["title"]
    log["entries"].insert(0, {
        "date": datetime.date.today().isoformat(),
        "notes": f"情境漫畫新增案例：{title}（案例 {a.number}），用六格漫畫說明問題、做法與限制；提供繁體與簡體說明，吉祥物為瓶仔。",
    })
    with open(lp, "w", encoding="utf-8") as f:
        json.dump(log, f, ensure_ascii=False, indent=2); f.write("\n")
    print("完成，新版本", log["version"], "。接著請跑 tools/build_zhcn.py 並測試。")
    print("請檢查更新紀錄文字（data/changelog.json 第一條），可補上這個案例的重點。")


main()

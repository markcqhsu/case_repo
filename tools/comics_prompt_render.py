#!/usr/bin/env python3
"""把 comics/specs/case-XXX.json 轉成 comics/case-XXX_chatgpt.md（ChatGPT 手動製作用 prompt，瓶仔版）。
檔名以 _ 開頭的 spec 當範例，不會輸出。用法：python3 tools/comics_prompt_render.py [spec.json ...]"""
import glob, json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

STEP0B = ('I uploaded the character reference sheet with three characters: Xiao Li, Lao Chen and the mascot Ping-zai. '
 'I will ask you to draw a 6-panel comic one panel at a time. In every panel keep these characters looking exactly like the reference sheet, '
 'and never redesign Ping-zai (it can stand, sit, be held or be placed next to things; it does not need to float). '
 'Use this style every time: flat vector illustration, bold clean outlines, soft pastel palette (teal, warm orange, cream, light grey), '
 'friendly workplace humor, simple shapes, minimal background detail, wide 3:2 landscape composition (1536x1024). '
 'Absolutely no text, no letters, no numbers, no logos, no captions anywhere in the image; any screens, labels, gauges or panels show only abstract icons, '
 'color blocks, tick marks and grey placeholder bars. Reply "ready" and wait for my first panel.')

def render(spec):
    n = int(spec['number']); P = spec['panels']
    L = [f"# case-{n:03d} {spec['title']}：ChatGPT 手動製作用 prompt（瓶仔版）", "",
"規格與已完成的案例相同：6 格、橫式 3:2、同一組角色（小李、老陳、瓶仔）、同一種畫風、圖中不含任何文字（文字由網站疊上去）。", "",
"## 事前準備",
"1. 準備角色設定圖 `comics/out/sheet-pingzai.png`（小李、老陳、瓶仔；還沒有的話先照 `comics/00_瓶仔角色設定圖.md` 做一次）。",
"2. 開一個**新的** ChatGPT 對話（用能生成圖片的模型），上傳角色設定圖。",
"3. 先貼「步驟 0」，等它回覆 ready，再一格一格貼第 1～6 格。**一格一張**、每格橫式 3:2（1536×1024）。",
"4. 圖裡出現文字時回它：`Remove all text, letters and numbers from the image and regenerate, keeping everything else the same.`", "",
"## 步驟 0：先貼這段（連同上傳的角色設定圖）", "", STEP0B, ""]
    for i, p in enumerate(P, 1):
        L += [f"## 第 {i} 格：{p['role']}", "",
              f"Panel {i} of 6. Same characters and style, wide 3:2 landscape.",
              f"Scene: {p['scene'].strip()}",
              "No text, letters, numbers or logos anywhere.", ""]
    L += ["## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）", "", "| 格 | 正體中文 |", "|---|---|"]
    L += [f"| {i} | {p['caption']} |" for i, p in enumerate(P, 1)]
    L += ["", "簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。", "", "## 與案例內容對齊的注意事項"]
    L += [f"- {x}" for x in spec['notes']]
    return "\n".join(L) + "\n"

files = sys.argv[1:] or sorted(glob.glob(os.path.join(ROOT, 'comics', 'specs', '*.json')))
for f in files:
    if os.path.basename(f).startswith('_'): continue
    s = json.load(open(f, encoding='utf-8'))
    out = os.path.join(ROOT, 'comics', f"case-{int(s['number']):03d}_chatgpt.md")
    open(out, 'w', encoding='utf-8').write(render(s)); print('寫出', os.path.relpath(out, ROOT))

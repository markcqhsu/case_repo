# case-053 SOP制度標準化：建立一致、可追溯的作業管理機制：ChatGPT 手動製作用 prompt（瓶仔版）

規格與已完成的案例相同：6 格、橫式 3:2、同一組角色（小李、老陳、瓶仔）、同一種畫風、圖中不含任何文字（文字由網站疊上去）。

## 事前準備
1. 準備角色設定圖 `comics/out/sheet-pingzai.png`（小李、老陳、瓶仔；還沒有的話先照 `comics/00_瓶仔角色設定圖.md` 做一次）。
2. 開一個**新的** ChatGPT 對話（用能生成圖片的模型），上傳角色設定圖。
3. 先貼「步驟 0」，等它回覆 ready，再一格一格貼第 1～6 格。**一格一張**、每格橫式 3:2（1536×1024）。
4. 圖裡出現文字時回它：`Remove all text, letters and numbers from the image and regenerate, keeping everything else the same.`

## 步驟 0：先貼這段（連同上傳的角色設定圖）

I uploaded the character reference sheet with three characters: Xiao Li, Lao Chen and the mascot Ping-zai. I will ask you to draw a 6-panel comic one panel at a time. In every panel keep these characters looking exactly like the reference sheet, and never redesign Ping-zai (it can stand, sit, be held or be placed next to things; it does not need to float). Use this style every time: flat vector illustration, bold clean outlines, soft pastel palette (teal, warm orange, cream, light grey), friendly workplace humor, simple shapes, minimal background detail, wide 3:2 landscape composition (1536x1024). Absolutely no text, no letters, no numbers, no logos, no captions anywhere in the image; any screens, labels, gauges or panels show only abstract icons, color blocks, tick marks and grey placeholder bars. Reply "ready" and wait for my first panel.

## 第 1 格：痛點

Panel 1 of 6. Same characters and style, wide 3:2 landscape.
Scene: a busy office with several desks. Xiao Li holds three different paper documents with different layouts and asks a colleague (clearly a different person, yellow cardigan) who points at a fourth different version on a screen. Files are scattered in piles, some folders marked with mismatched colors. Lao Chen stands with a puzzled look, scratching his head. Ping-zai is not in this panel. Mood: everyone does the same job differently, versions are mixed up.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: a meeting room whiteboard sketch of a circular lifecycle diagram with simple icons (pen, magnifier, stamp, book, check). Lao Chen draws on the whiteboard with a marker, Xiao Li takes notes, Ping-zai sits on the table pointing at the circle. Mood: a clear idea, manage SOPs through their whole lifecycle.
No text, letters, numbers or logos anywhere.

## 第 3 格：做法一

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: a work floor interview. Xiao Li, holding a tablet, interviews an operator (clearly a different person, in a teal uniform) at a workstation while the operator demonstrates the real steps. A laptop on a cart shows a unified document template made of grey bars and a flow-chart sketch with handover nodes. Ping-zai stands on the cart watching. Mood: write down what is really done, not just what is assumed.
No text, letters, numbers or logos anywhere.

## 第 4 格：做法二

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: a review room. A document with a stamp-like check icon is placed on a central tablet-style document platform that shows version blocks, a lock icon and a small history list made of grey bars. Xiao Li and a colleague (clearly a different person, in a blue shirt) review a printed draft with a pen and role-play a scenario. Ping-zai holds a small stamp. Lao Chen approves. Mood: review, test in practice, publish only the valid version.
No text, letters, numbers or logos anywhere.

## 第 5 格：核對與限制

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: a training room. Xiao Li demonstrates a task for trainees (clearly different people, mixed outfits) following a printed SOP card, while Lao Chen watches with a checklist and an old crossed-out version of a document sits in an archive box. A small AI assistant window on a laptop shows a draft with a question mark and Ping-zai holds a clipboard with a check box, reviewing it. Mood: AI drafts only help, people confirm, practice it for real.
No text, letters, numbers or logos anywhere.

## 第 6 格：成果

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: a bright office wall with a simple progress board of colored sticky notes moving toward a finished column, no numbers. Xiao Li pins a note. Lao Chen and a colleague (clearly a different person) look at it. Ping-zai stands on the desk with a small flag. Mood: planned, a pilot is moving forward, expected gains still to be measured.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 同一件工作每個人做法不同，文件格式和版本也不一致。 |
| 2 | 想法是把 SOP 從編寫、審查、發布到修訂，都放進同一套管理制度。 |
| 3 | 先到現場訪談實際作業，再用統一範本寫下步驟、權責和異常處理。 |
| 4 | 文件經審查和情境演練後核准發布，集中管理有效版本。 |
| 5 | AI 只是輔助草稿，仍須人工審查、實際演練，不能只有文件沒有落實。 |
| 6 | 目前是導入規劃，先試行高頻流程，成效要之後量測才能確認。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 本案例是「導入規劃中」，提案草案，實際進度待確認，所以第 6 格只畫試行進度板，不暗示成效已達成。
- AI 只用來整理草稿、檢查一致性與製作教材，且都要人工審查；第 5 格用來呈現這個限制。
- 文件、看板、範本一律用灰色色條與圖示，不要出現文字或編號；ChatGPT 容易自己寫字。
- 漫畫不要畫出「機密資料輸入未核准工具」的情境；AI 視窗只畫成抽象草稿。
- 案例若已有封面圖，漫畫放在「執行成果、產生價值」後面，不取代它。

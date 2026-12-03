# case-069 THC 情報中心：月報週報整合與業績分析平台：ChatGPT 手動製作用 prompt（瓶仔版）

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
Scene: a sales department office. A sales manager (clearly a different person, a man in a grey suit) sits in front of a laptop with many spreadsheet windows stacked and overlapping, each with a different layout of grey bars, flipping between monthly and weekly reports with a puzzled face. Xiao Li, in a teal work uniform and white safety helmet, brings yet another report file on a tablet. Ping-zai is not in this panel. Mood: reports scattered across different formats, months and worksheets, hard to follow one customer over time.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: a meeting room. Lao Chen, grey hair, round glasses, dark blue jacket, points at a wall display showing a platform concept: several report file icons flowing into a single hub with a customer icon in the center and key-and-lock icons around it. Xiao Li and the sales manager in a grey suit watch. Ping-zai stands on the meeting table pointing at the hub. Mood: one place to read the reports, with permissions.
No text, letters, numbers or logos anywhere.

## 第 3 格：匯入核對

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: a laptop where an Excel file icon is dropped into an import window; a preview shows rows as grey bars, with hidden worksheets faded and skipped with a small crossed-eye icon, and a comparison panel with two bars of slightly different lengths and an orange difference marker between them. Xiao Li drags the file in. Ping-zai sits on the laptop edge, holding a small magnifying glass over the difference marker. Mood: check the source, show differences honestly instead of hiding them.
No text, letters, numbers or logos anywhere.

## 第 4 格：查閱與摘要

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: a large monitor with a performance dashboard: horizontal bars comparing budget and actual per team in green and grey, a trend line, and a customer card expanded to show a timeline of monthly notes with a small sparkle-icon summary box beside a small original-document excerpt icon linked by a thin line. The sales manager in a grey suit points at it. Ping-zai stands on the desk next to the monitor pointing at the excerpt link. Mood: AI-organized progress summaries sit beside the original source.
No text, letters, numbers or logos anywhere.

## 第 5 格：核對與限制

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: Lao Chen and the sales manager in a grey suit sit together reviewing a customer card: a summary box on one side and the original excerpt on the other, joined by a line, with an orange question-mark icon on an unconfirmed customer match. A small calculator icon with a gear stands for formal amounts being computed by the program, separate from the AI sparkle icon, and a padlock icon shows login is required. Ping-zai sits on the table holding a tiny stamp. Mood: amounts computed by rules, AI only organizes text, people confirm uncertain matches.
No text, letters, numbers or logos anywhere.

## 第 6 格：成果

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: a bright office. Xiao Li, the sales manager in a grey suit and a section chief (clearly a different person, a woman with short black hair in a light-blue shirt) look at the platform on a laptop and on a phone, giving thumbs-up; a green check mark icon floats on the wall display. Lao Chen smiles. Ping-zai stands in front holding a small flag. Mood: officially launched and in use for monthly and weekly reports, effects not yet measured; no numbers shown.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 各單位的月報、週報格式不同、分散在多份 Excel，要看同一客戶的歷月變化很費力。 |
| 2 | 整合成一個內部平台，各單位有自己的報告空間，只有被授權的人能看。 |
| 3 | 匯入時檢查期間與來源，隱藏內容不解析，金額差異直接標出來。 |
| 4 | 主管看圖表與客戶歷程，AI 整理的進度摘要旁邊都附有原文依據。 |
| 5 | 正式金額由程式計算，AI 只整理文字；未確認的客戶對應仍要人工核對。 |
| 6 | 平台已正式發布，可查閱月報與週報；實際節省工時與使用率尚未量測。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 這個平台運作時有用 AI（整理進度、問題與下一步並附來源），所以可寫 AI；但案例強調正式金額由程式計算、AI 不決定權限，第 5 格刻意畫出分工。
- 案例明說尚未量測工時節省、使用率或營收影響，成果格不放任何效益暗示或數字。
- 案例註明對外展示應使用合成資料，漫畫的報表、客戶、金額、帳號一律只畫色塊與灰色色條。
- 隱藏工作表不解析也不送 AI、需登入授權才可閱讀，這些限制要保留，不要畫成人人都能打開。
- ChatGPT 容易在儀表板上亂寫數字與文字，請提醒只畫圖形。

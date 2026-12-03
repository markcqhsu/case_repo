# case-028 品質與廢料追蹤儀表板（Quality & Waste Dashboard — Printing BK04-06 & Assembly BL06-08）：ChatGPT 手動製作用 prompt（瓶仔版）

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
Scene: a factory office where Xiao Li sits at a desk with several large printed weekly spreadsheets of grid lines and tiny cells spread across the desk and a monitor, rubbing his tired eyes. Lao Chen stands beside him, pointing at the stacks and asking where the problem is, with a worried look. Only grid lines and grey bars, no readable text. Ping-zai is not in this panel. Mood: too much weekly data, hard to see which person, machine or defect type is the problem.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: Xiao Li and Lao Chen at a desk with a laptop; a thought cloud above shows spreadsheet pages flowing into an AI assistant icon (a simple chat bubble with a sparkle) and coming out as a colorful dashboard. Ping-zai sits on the desk pointing at the cloud. Mood: an idea, let AI turn the weekly sheets into a dashboard.
No text, letters, numbers or logos anywhere.

## 第 3 格：做法

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: a monitor showing an interactive dashboard: KPI cards at the top as colored blocks with grey bars, bar charts comparing people and machines, a pareto chart with descending bars and a line, and a language toggle switch with two flag-less symbols. Xiao Li points at the Pareto chart. Ping-zai stands on the desk holding a small pointer stick. Mood: the data becomes clear charts, bilingual interface.
No text, letters, numbers or logos anywhere.

## 第 4 格：功能亮點

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: a monitor split into two views: on the left a printing-machine icon with a bar chart by shift and film type, on the right an assembly-machine icon with another chart by operator and week trend line; a filterable detail table below made of grey bars. Xiao Li and a foreign supervisor, clearly a different person with a light-colored shirt and a name badge lanyard, look at the screen together. Ping-zai stands on the desk beside the monitor with a small filter funnel icon prop. Mood: easy to find the cause by machine, shift or operator.
No text, letters, numbers or logos anywhere.

## 第 5 格：核對與限制

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: Xiao Li at a desk manually exporting a spreadsheet file icon from a small factory data cabinet and uploading it to the laptop each week, shown by an arrow with a calendar icon; two separate toolboxes for printing and assembly sit side by side with a small wrench to show they are maintained separately. Lao Chen holds a pen and reviews the dashboard against a printed report. Ping-zai sits on the desk holding a small calendar. Mood: still weekly manual upload, two sets of logic to maintain.
No text, letters, numbers or logos anywhere.

## 第 6 格：成果

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: a bright factory meeting room where Xiao Li, Lao Chen and a production supervisor (a clearly different person in a gray polo shirt) review the dashboard on a wall screen with colored bars and a green check icon next to a reusable skill card for the assembly line. They discuss improvement points with relaxed smiles. Ping-zai stands on the table holding a small flag. Mood: faster review prep, the assembly line can reuse it every week.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 每週品質與廢料資料量大又分散，很難看出問題出在哪個人、機台或缺陷。 |
| 2 | 想到把每週 Excel 交給 AI，自動整理成一張看得懂的儀表板。 |
| 3 | AI 彙整出指標卡、人員與機台比較圖和缺陷排行，介面可切換兩種語言。 |
| 4 | 印刷與組裝兩種製程分開看，能依機台、班別、操作員和膜材找出原因。 |
| 5 | 目前仍要每週手動匯出 Excel 上傳，印刷和組裝兩套邏輯也是分開維護。 |
| 6 | 每週報表整理時間縮短，組裝製程已封裝成技能，每週上傳新資料就能產出。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 這個案例的核心就是由 AI（Claude）讀 Excel 並產出儀表板，組裝製程還封裝成可重複使用的 skill，所以 ai_in_operation 為 true，說明文字可以提 AI。
- 案例的「大幅縮短」沒有具體數字，說明文字不放數字；漫畫也不要畫出實際的缺陷率或廢料數字，圖表只用色條。
- 原案例涉及泰文／英文雙語介面與特定客戶，漫畫只用語言切換的圖示表示，不放泰文或客戶名稱。
- 限制是每週仍要手動匯出上傳、兩套邏輯分開維護，所以第 5 格畫出這點，不要畫成即時自動串接。
- 案例若有封面圖或儀表板截圖，漫畫放在「執行成果、產生價值」後面，不取代它們。

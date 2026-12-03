# case-037 東南亞 SO/DN/WO 營運資料分析平台（SEA SODNWO）：ChatGPT 手動製作用 prompt（瓶仔版）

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
Scene: a regional headquarters office with a world-map wall and flag pins in several places. Xiao Li sits at a desk surrounded by many spreadsheet printouts and open spreadsheet windows from different subsidiaries, with coin icons of different shapes floating around to suggest different currencies. He looks overwhelmed while merging them by hand. Lao Chen stands by the map with a worried look. Ping-zai is not in this panel. Mood: scattered exports, mixed currencies, duplicates and nobody can trace a number back.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: same office. Lao Chen points at a laptop where many file icons flow like a funnel into one single web page icon. Xiao Li nods holding a spreadsheet file icon. Ping-zai sits on the desk, watching the funnel with wide eyes. Mood: a spark of an idea, upload everything to one place.
No text, letters, numbers or logos anywhere.

## 第 3 格：匯入

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: a laptop showing a two-step import flow: first a preview panel with a grid of green check marks and one yellow warning icon, a duplicate-file icon, and a location-pin check; second a big confirm button. A progress bar fills at the bottom. Xiao Li uploads files while a locked gate icon shows that if any file has a problem nothing is written. Ping-zai stands next to the progress bar like a gatekeeper holding a small flag. Mood: validate first, import only when everything passes. No text or numbers.
No text, letters, numbers or logos anywhere.

## 第 4 格：儀表板

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: a large dashboard on a wall monitor: KPI cards with small up-arrow badges, trend lines, a donut chart, and a breadcrumb of four nested levels shown as four stacked layers (group, country, company, site). Lao Chen drills down by tapping one layer; Xiao Li holds a tablet. Ping-zai sits on the table pointing at the layers. Mood: clear, drill down from group to a single site. No numbers.
No text, letters, numbers or logos anywhere.

## 第 5 格：追溯與限制

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: a close view where Xiao Li clicks one chart bar and a small panel opens showing the original spreadsheet row highlighted, with a version-history icon. Next to it, a calendar icon with a dashed upload arrow and a coin icon with an empty slot for exchange rates that people must maintain. Lao Chen holds a checklist. Ping-zai sits on the desk holding a small magnifying glass. Mood: every number traces back to its source row, but data depends on regular uploads and maintained exchange rates.
No text, letters, numbers or logos anywhere.

## 第 6 格：成果

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: a bright regional meeting room: Lao Chen, Xiao Li and two colleagues (clearly different people: a woman in a red blazer, a man in a batik-style shirt) review a big dashboard with colored bars and trend lines, with small flag pins on the wall map in six places. Ping-zai stands on the table holding a small flag. Mood: one trusted source for regional operations, calm and satisfied. No numbers.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 各國子公司的接單、出貨、報工資料都要各自匯出 Excel 再人工彙整，幣別不同、也容易重複計算。 |
| 2 | 想法是讓各單位直接把 ERP 匯出的 Excel 傳到同一個網站，由平台統一整理。 |
| 3 | 上傳後先預覽驗證，全部通過才確認匯入；只要有一份檔案有問題，整批都不寫入。 |
| 4 | 儀表板可依集團、國家、公司、據點逐層查看，也能和去年同期比較。 |
| 5 | 每個數字都能追溯到原始 Excel 的那一列；但資料靠定期上傳，匯率也要自己維護。 |
| 6 | 平台已上線，涵蓋東南亞各國與多個據點，總部能看到一致且可追溯的營運資料。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 這個平台運作時**沒有用 AI**：「本期重點」刻意用規則產生，AI 只用在開發（Claude Code），所以 caption 不寫「AI」。
- 限制：資料靠人工從 ERP 匯出再上傳、尚未直接串接；匯率由使用者維護，第 5 格刻意畫出，不要畫成自動連 ERP。
- 漫畫不要出現真實國名、公司名、金額或數字，旗子與地圖只用抽象色塊；不同幣別用抽象硬幣圖示。
- 儀表板的四層導覽請畫成抽象的堆疊層級，不要讓 ChatGPT 畫出可讀的文字。
- 案例若已有封面圖或截圖，漫畫放在「執行成果、產生價值」後面，不取代它們。

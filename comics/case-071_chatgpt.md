# case-071 BF 整合式生產管理系統：ChatGPT 手動製作用 prompt（瓶仔版）

從這個案例開始，漫畫裡的吉祥物由「小查」改成「**瓶仔**」公仔。規格其餘不變：6 格、橫式 3:2、畫風相同、圖中不含任何文字（文字由網站疊上去）。
人物只有小李、老陳兩位真人角色，加上瓶仔。

## 事前準備
1. 準備兩張參考圖：
   - 舊的角色設定圖 `comics/out/case-075/sheet.png`（**只取小李和老陳，不要小查**）。
   - 瓶仔公仔的圖片（你提供的那張）。
2. 開一個**新的** ChatGPT 對話（用能生成圖片的模型）。
3. 先做「步驟 0-A」產生新的角色設定圖，**這張只需要做一次，之後所有案例共用**。滿意後存成 `comics/out/sheet-pingzai.png`（之後給 Claude 或 Codex 時也用它）。
4. 再貼「步驟 0-B」，然後一格一格貼第 1～6 格。**一格一張**、每格橫式 3:2（1536×1024）。
5. 圖裡出現文字時回它：`Remove all text, letters and numbers from the image and regenerate, keeping everything else the same.`

## 步驟 0-A：做新的角色設定圖（只做一次）
上傳「舊角色設定圖」和「瓶仔圖片」，貼：

Image 1 is an old character reference sheet with Xiao Li (young staff member, teal work uniform, white hard hat, tool belt), Lao Chen (senior supervisor, grey hair, round glasses, dark blue jacket) and a small robot called Chi-bot. Image 2 is the company mascot doll "Ping-zai".
Create a NEW character reference sheet on a plain cream background, full body, front view, three characters side by side: Xiao Li and Lao Chen exactly as in image 1, and Ping-zai exactly as in image 2 in the place of Chi-bot. Do NOT draw Chi-bot. Keep Ping-zai's design, colors, proportions and face exactly as the image 2 mascot; do not redesign or restyle it, but redraw it in the same flat vector comic style as the two humans so they look like one set. If the mascot design contains any text or logo, leave that area blank.
Style: flat vector illustration, bold clean outlines, soft pastel palette (teal, warm orange, cream, light grey), friendly workplace humor, simple shapes. No text, letters or numbers.

## 步驟 0-B：開始畫漫畫前先貼這段（連同上傳的新角色設定圖）

I uploaded the character reference sheet with three characters: Xiao Li, Lao Chen and the mascot Ping-zai. I will ask you to draw a 6-panel comic one panel at a time. In every panel keep these characters looking exactly like the reference sheet, and never redesign Ping-zai (it can stand, sit, be held or be placed next to things; it does not need to float). Use this style every time: flat vector illustration, bold clean outlines, soft pastel palette (teal, warm orange, cream, light grey), friendly workplace humor, simple shapes, minimal background detail, wide 3:2 landscape composition (1536x1024). Absolutely no text, no letters, no numbers, no logos, no captions anywhere in the image; any screens, labels, gauges or panels show only abstract icons, color blocks, tick marks and grey placeholder bars. Reply "ready" and wait for my first panel.

## 第 1 格：痛點

Panel 1 of 6. Same characters and style, wide 3:2 landscape.
Scene: a factory production line where a machine winds material onto rolls with paper cores; finished rolls are stacked on a cart and packed cartons sit nearby. Xiao Li sits at a small table hand-writing on a paper core roll with a marker, a messy pile of paper slips and crossed-out scribbles beside him (only scribbles, no readable writing), looking slow and frustrated. In the background Lao Chen walks briskly toward the machine with a worried look and a drop of sweat, to check the machine in person. Ping-zai is not in this panel.
Mood: slow manual work, mistakes, supervisor having to run to the floor.
No text, letters, numbers or logos anywhere.

## 第 2 格：標籤站（想法）

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: a tablet is mounted on a stand next to the machine as a label station. On the screen are three big abstract buttons: a work-order document icon, a roll icon and a printer icon (highlighted), each with only a grey bar. Xiao Li presses the print icon with a finger. Beside the tablet a small desktop label printer is printing a strip label that shows only a small QR-style square and grey bars. Ping-zai stands on the table next to the tablet like a friendly guide, pointing at the screen. Lao Chen watches nearby, impressed.
Mood: a spark of an idea, enter once and print automatically.
No text, letters, numbers or logos anywhere.

## 第 3 格：資料送到中央伺服器

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: Xiao Li sticks a freshly printed label (abstract QR-style square and grey bars only) onto a paper-core roll. Behind him, glowing Wi-Fi wave icons rise from the tablet and travel along a dotted line through the air to a small server computer on a shelf with a few blinking indicator lights and a folder-archive icon. Ping-zai stands beside the server, looking at the incoming data cards with a pleased expression.
Mood: every roll is recorded automatically, traceable.
No text, letters, numbers or logos anywhere.

## 第 4 格：即時看板

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: Lao Chen sits comfortably in the office holding a phone, with a laptop beside him. The screen shows a live dashboard: four machine cards in a row, each with a colored status light (green or yellow), a small person icon and grey bars, a round speed gauge with a small flag marking the target, and a shift timeline bar made of colored segments (many green segments with a few grey gaps). He smiles and does not need to leave his seat. Xiao Li can be seen small in the background at the machine giving a thumbs-up. Ping-zai sits on the desk next to the laptop, waving.
Mood: relaxed, instantly knowing the machine status without walking to the floor.
Do not show any real person names, customer names or numbers; only grey placeholder bars.
No text, letters, numbers or logos anywhere.

## 第 5 格：班別摘要與歷史資料

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: end of shift. Xiao Li enters good-piece and scrap quantities on the tablet; a small scale icon and an arrow turn the scrap into a number of sheets (shown only as abstract icons). A summary sheet comes out with a chat-bubble icon and a spreadsheet icon next to it (no brand logos). Another small screen shows a magnifying-glass icon over a list of history records. Ping-zai holds a little magnifying glass prop over the history list. Lao Chen nods approvingly.
Mood: quick shift summary, history available to look up.
No text, letters, numbers or logos anywhere.

## 第 6 格：成果

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: a bright view of the production floor: four machines in a row, each with a small green light on top and a small tablet on a stand. Xiao Li stands happily by the first machine with a thumbs-up. Lao Chen and a second operator (a clearly different person, in a teal uniform with a green cap) look at a wall screen that shows a simple upward arrow and bar icons (no numbers). Ping-zai stands in front holding a small flag.
Mood: rolled out on several machines, a calm, satisfied team. Do not show specific numbers.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 紙芯標籤靠手寫，又慢又容易出錯；主管想知道機台狀況，還得走到現場。 |
| 2 | 平板上的標籤站，工單資料只要輸入一次，就能自動編捲號、列印每一捲的標籤。 |
| 3 | 每一捲的資料即時送到中央伺服器，保存成可追溯的紀錄。 |
| 4 | 主管用手機或電腦看即時看板，機台狀態、速度和班別時間軸一目了然。 |
| 5 | 工單結束輸入良品與廢料，系統自動換算並產生班別摘要，可複製到 LINE 或匯出 Excel。 |
| 6 | 已在 4 台機台上線，生產單位回報產能提升；實際幅度仍需用明確的量測方法確認。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 這套系統是**標籤站、伺服器與看板**，運作時沒有用 AI（AI 只用在協助開發與分析歷史資料）。所以瓶仔在漫畫裡只是導覽吉祥物，說明文字不寫「AI」。
- 案例的限制：裝置要和伺服器在同一個網路、需固定 IP 和資訊部門設定、閒置原因還無法區分。這些細節不畫進漫畫，但**不要畫成不用任何網路設定就能用**。
- 案例 71 的畫面截圖原本就遮掉了作業員姓名與客戶欄位，漫畫裡**不要出現真實姓名、客戶名、工單號或機台編號**，看板一律用灰色色條。
- 產能數字（每小時 5.6 箱到 9 箱以上）是生產單位回報的，漫畫與說明文字都**不放具體數字**。
- 這個案例已有封面圖與看板截圖，漫畫放在頁面「執行成果、產生價值」後面，不取代它們。

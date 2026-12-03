# case-070 標籤廢料單位換算系統：ChatGPT 手動製作用 prompt（瓶仔版）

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
Scene: a label slitting production area with a slitting machine and rolls of film. Xiao Li, in a teal work uniform and white safety helmet, sits at a small table with a calculator and a waste report form, tapping buttons with a frown, a scrap box and a roll of cut-off film beside him. A warehouse assistant (clearly a different person, in a navy polo) checks his work with a pencil and looks tired near a wall clock hinting at overtime. Ping-zai is not in this panel. Mood: slow hand calculation of kilograms, pieces and meters, easy to make mistakes.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: near the machine. Lao Chen, grey hair, round glasses, dark blue jacket, holds up a printed QR-style square and sticks it onto the machine's side panel, while Xiao Li watches with a spark of interest. A small spreadsheet icon with grey rows floats above, linked to the QR square by a dotted line to suggest one shared data file. Ping-zai stands on the machine's work table pointing at the QR square. Mood: a QR code on every machine, one shared data source.
No text, letters, numbers or logos anywhere.

## 第 3 格：做法

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: Xiao Li scans the QR square on the machine with a phone; the phone shows a simple converter page with a work-order dropdown icon, three input boxes shown as grey bars with icons (a weight scale, a stack of sheets, a ruler), and one box filled in with a green highlight. Ping-zai sits on the machine table beside the phone, pointing at the filled box. Mood: scan, pick the work order, enter one value.
No text, letters, numbers or logos anywhere.

## 第 4 格：結果

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: a phone close-up held in Xiao Li's hand: the three value boxes are all filled in green with a small equals-sign icon between them, plus a small conversion-ratio badge under them. He copies the numbers onto a waste report form on a clipboard with a pen. A tiny calculator icon is set aside with a cross over it. Ping-zai stands on the clipboard edge, giving a thumbs-up. Mood: the other two values appear instantly, ready to fill in.
No text, letters, numbers or logos anywhere.

## 第 5 格：核對與限制

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: Xiao Li looks at the phone showing an orange warning bar and a work-order icon with a half-empty data card (missing data), then picks up the calculator and the paper method again. In the background Lao Chen and a planning staff member (clearly a different person, a woman with short black hair in a light-blue shirt) edit the spreadsheet icon on a laptop to fix data. A small Wi-Fi icon shows the phone must be on the same network as the server. Ping-zai stands on the table pointing at the warning bar. Mood: when data is missing or odd, report it and calculate by hand.
No text, letters, numbers or logos anywhere.

## 第 6 格：成果

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: a bright factory floor with several slitting machines in a row, each with a small QR-style square on its side panel. Xiao Li and the warehouse assistant in a navy polo (clearly different people) smile, with the assistant finishing earlier and closing the report folder. Lao Chen nods near a wall dashboard of simple colored bars that look the same everywhere. Ping-zai stands in the foreground holding a small flag. Mood: officially rolled out, consistent numbers across stations; no numbers shown.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 分切後的廢料要手算公斤、片數和公尺才能填報表，慢又容易算錯。 |
| 2 | 在每台機台貼上換算用 QR Code，數值都取自全廠共用的同一份 BOM。 |
| 3 | 掃 QR Code、選工單代號，輸入公斤、片數或公尺任一個數值。 |
| 4 | 系統立刻算出其餘兩個數值和換算率，直接填進廢料報表。 |
| 5 | 工單不在 BOM 或資料不全時不換算，要通報並改用手算；也需連同一個 Wi-Fi。 |
| 6 | 2026/11/24 起正式上線，各站別與儀表板的數值都來自同一份 BOM。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 這個換算工具運作時沒有用 AI（AI 只用在協助寫換算邏輯與驗證公式），所以說明文字不寫「AI」，瓶仔只是導覽吉祥物。
- 案例限制：只適用單排分切產品與 BL、BF、BFR、BCC 站別，且 BOM 資料不完整的代號不換算、須改手算；第 5 格刻意畫出，不要畫成萬能。
- 案例沒有量化的工時或加班節省，成果格只寫已上線與數值一致，不放數字。
- 工單代號、公斤、片數、公尺等數值一律不要畫出，輸入框只用色塊與灰色色條。
- ChatGPT 容易把分切機畫得不像，請它維持簡單的機台與膜捲示意；案例若已有截圖，漫畫放在成果後面。

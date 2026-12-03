# case-041 工作日誌彙整優化：ChatGPT 手動製作用 prompt（瓶仔版）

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
Scene: a quality-assurance office beside a beverage factory floor. Xiao Li sits at a desk with a tablet leaning on a stand on his left and a large spreadsheet on a monitor on his right, copying from one to the other by hand, with a tired look and a stack of paper forms beside him. A clock-shaped icon floats above his head to show time passing. Through the window, machines run in a row. Ping-zai is not in this panel. Mood: tedious repeated copying, risk of typing mistakes.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: the same office. Xiao Li holds the tablet showing a simple audit form with checkboxes and grey bars (abstract icons only). Ping-zai stands on the desk next to the tablet, pointing at it like a guide. Lao Chen leans in from the side with a curious, interested expression. A dotted arrow icon goes from the tablet to a spreadsheet icon on the monitor. Mood: a spark of an idea, the data already exists digitally so why copy it again.
No text, letters, numbers or logos anywhere.

## 第 3 格：做法

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: Xiao Li sits at the desk using a small tool window on the monitor: two simple input boxes (a calendar icon and a person icon) and one big start button, all shown as abstract icons with grey bars. Ping-zai sits on the desk beside the keyboard pointing at the start button. Lao Chen stands behind, nodding. Mood: simple, only two things to enter.
No text, letters, numbers or logos anywhere.

## 第 4 格：自動匯出

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: a split-view scene: on the left a browser window with a report-system icon logging in by itself (a cursor arrow moves on its own), a CSV file icon flying out; on the right a spreadsheet work-log with rows filling in automatically, with colored cells appearing one after another. Xiao Li watches with arms crossed and a pleased face. Ping-zai stands on the desk holding a small stopwatch prop. Mood: automatic, quick, no hand copying.
No text, letters, numbers or logos anywhere.

## 第 5 格：核對與限制

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: Xiao Li carefully reviews the filled spreadsheet on the monitor with a pen in hand and a magnifying glass icon over a few rows, while a small calendar and an hourglass icon float nearby to suggest the audit must be recorded first. Another monitor shows a browser window that he must keep open, with a small warning triangle icon. Ping-zai sits on the desk holding a checklist prop. Lao Chen stands nearby reading the work-log with a thoughtful look. Mood: careful checking, steady and responsible.
No text, letters, numbers or logos anywhere.

## 第 6 格：成果

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: a bright factory-side office. Xiao Li smiles, relaxed, standing up to walk out toward the production line with his tablet, leaving the finished work-log on the monitor. Lao Chen reads the work-log on a laptop and writes a reply with a pen icon. A second staff member (clearly a different person, in a teal uniform with a green cap) gives a thumbs-up in the background. Ping-zai stands in front holding a small flag. Mood: time saved for floor audits, no more copying.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 每天早晚班都要把平板上的稽核資料，一台一台謄寫到 Excel 工作日誌，費時又容易抄錯。 |
| 2 | 稽核資料早就在 IRP 系統裡了，何必再用人工搬一次？ |
| 3 | 只要輸入報表日期和稽核人員姓名，按下開始，程式就接手。 |
| 4 | 程式自動登入 IRP 下載當天報表檔，再依各產品格式填進工作日誌，約一到兩分鐘完成。 |
| 5 | 同仁要先完成稽核記錄、執行時不關視窗，匯出後仍要確認內容，每種產品用各自的版本。 |
| 6 | 已在一廠與二廠上線，免去逐台謄寫、避免抄錯，省下的時間可投入現場稽核。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 這個工具是 Python 匯出程式，運作時沒有用 AI（Claude 只用在協助寫程式與設計操作介面），所以說明文字不寫「AI」。
- 案例的限制（各產品要用各自版本、須先完成稽核記錄、執行中不可關視窗、網站格式變更要改程式）已放進第 5 格，不要畫成「完全不用人看」。
- 螢幕、報表、日誌一律只用圖示和灰色色條，ChatGPT 容易在畫面上亂生文字，請檢查並重畫；不要出現真實機台編號、料號或人名。
- 案例寫到約 1～2 分鐘完成，是案例自己的成果描述，caption 有保留；若有封面圖或截圖，漫畫放在「執行成果、產生價值」後面。

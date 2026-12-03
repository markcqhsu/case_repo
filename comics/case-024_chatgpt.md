# case-024 集團不良品重量與廢料出售自動彙整系統：ChatGPT 手動製作用 prompt（瓶仔版）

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
Scene: an audit office where Xiao Li sits at a desk with several monitors, each showing a different-looking spreadsheet made of grid lines and colored cells (different layouts); sticky notes and a pile of printed tables surround him. He hunts through files looking tired and worried about mistakes. Lao Chen stands behind with a coffee cup, looking concerned. Only grid lines and grey bars, no readable text. Ping-zai is not in this panel. Mood: tedious copy-and-paste from many different plant reports, easy to put numbers in the wrong row.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: Xiao Li and Lao Chen at a desk looking at a laptop that shows a web page with a large upload area and a stack of file icons dropping into it. A thought cloud above Xiao Li shows many spreadsheets merging into one tidy table. Ping-zai sits on the desk next to the laptop, pointing at the upload area. Mood: an idea, upload everything once.
No text, letters, numbers or logos anywhere.

## 第 3 格：做法

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: a monitor showing many file icons in different colors (old and new spreadsheet formats) being sorted by a small scanner beam into labeled folders for plant and product, with a small total-row marker highlighted in each file. Xiao Li watches with satisfaction. Ping-zai stands on the desk holding a small sorting basket. Mood: the tool automatically recognizes the plant, the product and the total row.
No text, letters, numbers or logos anywhere.

## 第 4 格：功能亮點

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: a monitor showing a preview table with several rows filled, one row highlighted with a small yellow warning triangle marking a duplicate (icon only), and a download button with a spreadsheet-style icon. Xiao Li points at the warning triangle while Lao Chen looks on. Ping-zai stands on the desk holding up the warning card. Mood: preview before export, duplicates are flagged.
No text, letters, numbers or logos anywhere.

## 第 5 格：核對與限制

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: Lao Chen and Xiao Li at a desk comparing the downloaded summary workbook on a laptop with a printed source report, using small check icons; one cell column for an adjustment is highlighted with a pencil icon to show it must still be confirmed by hand. A note-card icon shows that new products need a row prepared in the template first. Ping-zai holds a small magnifying glass over the highlighted column. Mood: careful, the audit still reviews the adjustment fields.
No text, letters, numbers or logos anywhere.

## 第 6 格：成果

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: a bright audit office where Xiao Li and an auditor colleague (a clearly different person in a navy shirt with a lanyard) smile at a monitor showing a finished summary workbook with four colored sheets and many plant icons in a row with green check marks. Lao Chen gives a thumbs-up. Ping-zai stands on the desk holding a small flag. Mood: a whole batch of plants processed at once, calm and tidy.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 各廠廢料表格式不一，要逐檔查、手動填進集團彙總表，很費時也容易填錯列。 |
| 2 | 做一個網頁工具，各廠的 Excel 一次上傳就好。 |
| 3 | 系統自動辨識每個檔案的廠別、產品和合計列，新舊格式都能讀。 |
| 4 | 下載前先預覽，重複的檔案和還沒設定的項目都會被提醒。 |
| 5 | 來源檔要有廠名、產品和合計列；差異調整欄不會自動算，仍要稽核人員確認。 |
| 6 | 已能整批處理十多個廠區的檔案，匯出集團彙總報表，正式上線使用。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 工具運作時是 Excel 解析與彙總，沒有用 AI；AI（Codex）只用來協助開發，所以 ai_in_operation 為 false，說明文字不寫「AI」。
- 測試批次的數字（14 個廠區、28 筆）出現在案例成果中，漫畫只說「十多個廠區」，不放精確數字。
- Excel 表格請畫成格線與色塊，不要出現任何可讀的儲存格文字或數值。
- 限制：差異調整欄位不自動計算、新產品需先在範本建立列位，第 5 格已呈現。
- 案例若有封面圖或截圖，漫畫放在「執行成果、產生價值」後面。

# case-042 國內COA 自動建立：ChatGPT 手動製作用 prompt（瓶仔版）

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
Scene: a warehouse next to a beverage factory with stacked pallets of bottle cartons. Xiao Li holds a phone to photograph a pallet, and a paper shipping form on a clipboard in his other hand is covered in scribbles only. In the foreground of the same panel a second Xiao Li-sized inset shows him at a computer typing entries one by one, with a clock icon and a tired, sweating face. Ping-zai is not in this panel. Mood: repeated hand-writing and typing, a busy peak season.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: an office desk. Xiao Li looks at a familiar spreadsheet shipping table on his monitor with columns of grey bars and date and quantity icons. Ping-zai stands on the desk beside the monitor, pointing at the table as if saying just fill this one in. Lao Chen leans in with an interested expression. A lightbulb icon floats above. Mood: just use the familiar table and let a program do the rest.
No text, letters, numbers or logos anywhere.

## 第 3 格：做法

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: Xiao Li types the manufacturing date and quantity into the spreadsheet shipping table, then clicks a run button on a small Python tool window (icons only, a play-button triangle). Ping-zai sits on the keyboard side of the desk watching with a thumbs-up. Lao Chen stands behind with a coffee cup, impressed. Mood: easy input, no new system to learn.
No text, letters, numbers or logos anywhere.

## 第 4 格：自動建立

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: a split-view scene: on the left a database icon marked only by a magnifying glass, representing daily audit data, with data cards flowing along a dotted line; on the right an internal company web system where a form fills itself in and a PDF document icon pops out. Xiao Li watches with a satisfied smile; Ping-zai stands beside the monitor holding a stopwatch prop. Mood: data matched automatically, document produced in minutes.
No text, letters, numbers or logos anywhere.

## 第 5 格：核對與限制

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: Xiao Li holds a printed document sheet (only grey bars and a seal-shaped icon) and checks it against the shipping table with a pen. Small warning icons nearby: a table with misaligned columns, an hourglass for audit data not yet filled in. Lao Chen stands next to him and reviews too. Ping-zai sits on the desk holding a checklist prop. Mood: careful verification before shipping.
No text, letters, numbers or logos anywhere.

## 第 6 格：成果

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: a dispatch dock: a truck loads pallets of cartons, a staff member (clearly a different person, in a teal uniform with a green cap) hands a PDF document sheet to a driver. Xiao Li gives a thumbs-up with a relaxed face; Lao Chen smiles. Ping-zai stands in front holding a small flag. A small clock icon with a short arc suggests saved time (no numbers). Mood: peak-season shipments handled calmly.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 出貨要先拍照、手寫出貨表，再到 EIP 逐筆登打 COA，旺季尤其辛苦，也曾打錯日期和數量。 |
| 2 | 想法很簡單：同仁只在熟悉的 Excel 出貨表輸入資料，其餘交給程式。 |
| 3 | 出貨資訊輸入出貨表後執行程式，不需要學新系統。 |
| 4 | 程式比對 IRP 的每日稽核數據，自動登入 EIP 建立 COA 並產生 PDF。 |
| 5 | 出貨表格式要固定、當日稽核數據要先填好，產出的 COA 仍要同仁確認後才能隨貨出貨。 |
| 6 | 一廠與二廠國內出貨已上線，登打時間大幅縮短、錯字減少，旺季也能穩定出 COA。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 這個工具是 Python 自動化程式，運作時沒有用 AI（Claude 只用在協助寫程式與除錯），說明文字不寫「AI」。
- 案例寫到每日約 45 分鐘縮短為約 3～5 分鐘，caption 只用「大幅縮短」，不放具體數字，避免與實測不一致。
- 第 5 格呈現限制：出貨表格式固定、IRP 數據要先填、COA 仍需人工確認。不要畫成「按一下就直接出貨」。
- 畫面上的 COA、出貨表、系統畫面請只用灰色色條與圖示，ChatGPT 容易自己生出亂碼文字；不要出現客戶名、料號或真實數字。第 1 格若 ChatGPT 畫不好「兩個動作」，可改成單一動作。

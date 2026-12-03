# case-003 調撥單辨識與 Excel 自動產生系統：ChatGPT 手動製作用 prompt（瓶仔版）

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
Scene: a warehouse office with a desk stacked with paper transfer forms (only grey lines and boxes, no readable text) and a pallet area visible through a window. Xiao Li types into a spreadsheet on a computer with tired eyes while glancing at a form in his other hand; a wall clock suggests late hours. Ping-zai is not in this panel. Mood: tedious manual typing, risk of typos and missing items.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: the same warehouse office. Xiao Li holds up a form to the camera of a tablet standing on a stand; on the tablet appear abstract frames and scan lines over the form image. Ping-zai stands on the desk next to the tablet, pointing at it as a guide, and Lao Chen watches with raised eyebrows. Mood: a new idea, let the computer read the forms.
No text, letters, numbers or logos anywhere.

## 第 3 格：做法

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: a computer monitor showing a split view: on the left an image of a form and on the right a neat table of rows and columns with colored cells, linked by thin arrows. Xiao Li drags several files toward an upload area icon with a mouse. Ping-zai sits on the desk near the keyboard, watching the table fill in. Mood: efficient, batch processing of many sheets and pages.
No text, letters, numbers or logos anywhere.

## 第 4 格：核對與限制

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: close view of the monitor where one row of the table is highlighted with an amber frame and a question-mark icon. Xiao Li leans in, comparing the highlighted row with the paper form in his hand, and fixes it with the mouse. Lao Chen stands behind him and points at the row. Ping-zai stands on the desk holding up one hand like saying wait. Mood: careful, human checking the recognition result.
No text, letters, numbers or logos anywhere.

## 第 5 格：功能亮點

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: the warehouse office: Xiao Li clicks an export button icon on the monitor and a spreadsheet file icon with a green sheet shape flies out to a second window. Lao Chen holds a printed table and nods. A small icon of a coin with a tiny calendar suggests low monthly cost. Ping-zai sits on the desk, cheering with both hands up. Mood: satisfied, tidy output.
No text, letters, numbers or logos anywhere.

## 第 6 格：成果

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: the warehouse office at a tidy moment: the paper stack is much smaller, Xiao Li drinks tea and reads a finished table while a clearly different person, a coworker in a blue vest with a barcode scanner, shows a thumbs-up at the door. Lao Chen smiles. Ping-zai stands on the desk beside the laptop with a happy pose. Mood: relaxed, time saved for other work.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 現場收到一疊調撥單，要逐張看、逐筆輸入 Excel，量一多就又慢又容易出錯。 |
| 2 | 改成把調撥單拍照或上傳 PDF，交給 Claude OCR 先讀出日期、品號和數量。 |
| 3 | 一次上傳多張圖片或多頁 PDF，系統就把欄位辨識出來，整理成同一種表格。 |
| 4 | 辨識後要先人工確認，遇到不在清單的品號或模糊的單據，要由人員核對或補上。 |
| 5 | 確認無誤後一鍵匯出 Excel，格式一致，之後查詢、管理庫存都方便。 |
| 6 | 現場不用再逐筆打字，只要上傳、確認、匯出，把時間留給其他工作。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 本系統運作時使用 Claude OCR，因此 ai_in_operation 為 true，caption 可以提到 AI。
- 案例有寫每月費用約 1 美元，但這是使用量相關的約略數字，漫畫只用硬幣圖示暗示低成本，不放具體數字。
- 第 4 格是核對重點：匯出前需人工確認，未知品號要人員處理，請不要畫成全自動免檢查。
- 單據、表格請只用灰色線條與色塊，避免 ChatGPT 畫出可讀文字或真實品號。
- 單據可能含敏感資料，圖中不要出現真實內容。

# case-062 AI 一般物件圖片辨識系統：ChatGPT 手動製作用 prompt（瓶仔版）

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
Scene: a shipping and logistics office with a warehouse window behind. Xiao Li, in a teal work uniform and white safety helmet, sits at a desk with a stack of photos and delivery paperwork, looking at one photo through a magnifying glass, then typing into a spreadsheet by hand, with a few crumpled sheets nearby. The photos show abstract boxes and labels with only grey bars. Ping-zai is not in this panel. Mood: slow, repetitive visual checking, easy to miss things.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: the same logistics office. Lao Chen, grey hair, round glasses, dark blue jacket, holds up a tablet showing an abstract photo icon being scanned by a glowing grid of small squares and bounding frames drawn around a few objects. Xiao Li leans in with wide eyes. Ping-zai stands on the desk next to the tablet, pointing at it like a guide. Mood: curiosity, trying an in-house image-recognition tool.
No text, letters, numbers or logos anywhere.

## 第 3 格：做法

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: a computer monitor with a simple tool window: an upload area with an image icon on the left and, on the right, the same image with colored frames around a shipping label and a delivery note, each frame linked by a line to a small tag icon with grey bars. Xiao Li drags a photo into the upload area. Ping-zai sits on the monitor stand watching the frames appear. Mood: photo goes in, objects are picked out.
No text, letters, numbers or logos anywhere.

## 第 4 格：輸出

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: a laptop where the recognized items are arranged into a neat table with grey bars, and a spreadsheet file icon with a green arrow is exported beside it. Xiao Li clicks the export button; a printer in the background and a stack of delivery notes show the real documents involved. Ping-zai stands on the laptop palm rest holding a small spreadsheet prop. Mood: results turn into an Excel file automatically.
No text, letters, numbers or logos anywhere.

## 第 5 格：核對與限制

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: a desk with a tablet showing the recognition result on one side and the original photo on the other; Xiao Li compares them closely with a pen in hand, ticking a checklist, with an orange warning mark beside a blurry, dim, angled photo on the side. A small icon set around the desk shows a light bulb, an angle arrow and a blocked-object icon, suggesting lighting, angle and occlusion matter. Lao Chen stands by and nods. Ping-zai holds a tiny magnifying glass over the result. Mood: careful, AI results must be verified by a person.
No text, letters, numbers or logos anywhere.

## 第 6 格：現況

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: a bright office wall with a simple progress bar that is about one third filled, next to a few test-photo folders and a tablet running the tool. Xiao Li gives a modest thumbs-up. Lao Chen and a second colleague (clearly a different person, a woman with short black hair in a light-blue shirt) review the folders together. Ping-zai stands in front holding a small flag. Mood: encouraging but still early, testing continues; no numbers shown.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 要判讀圖片裡的物件，只能一張一張人工查看，再手動整理成表格。 |
| 2 | 自己開發一套圖片辨識系統，把圖片丟進去，讓 AI 找出裡面的物件。 |
| 3 | 把出貨標籤、出貨單的照片放進系統，由 AI 辨識圖片中的內容。 |
| 4 | 已能辨識出貨標籤與出貨單，並把結果匯出成 Excel 檔案。 |
| 5 | 辨識結果可能受光線、角度、遮蔽影響，仍要由人對照原圖核對。 |
| 6 | 系統還在持續開發與測試，先累積辨識成功與失敗的紀錄，再評估後續用途。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 這個系統運作時確實用了 AI 影像辨識，所以說明文字可以寫 AI，但要同時畫出人工核對的情節。
- 案例狀態只有約三成進度，成果只寫到已能辨識出貨標籤與出貨單並匯出 Excel，漫畫不要畫成已全面上線或大幅節省人力。
- 標籤、出貨單、照片裡的客戶與單號都用灰色色條代替，不要出現真實客戶名稱或單據內容。
- ChatGPT 容易讓辨識框裡出現文字，請提醒它只畫色塊、框線與圖示。
- 案例沒有封面圖時，漫畫放在「執行成果、產生價值」後面，作為補充說明。

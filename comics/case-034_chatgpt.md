# case-034 無菌飲料一廠(PET1線) 生產排程編輯器：ChatGPT 手動製作用 prompt（瓶仔版）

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
Scene: an aseptic beverage plant control office with a large window showing a PET bottle filling line in the background. Xiao Li sits at a desk with a large printed monthly schedule full of crossed-out lines, a calculator and a spreadsheet open on a monitor, recalculating by hand with a frown. Lao Chen stands behind with a clock icon above his head suggesting urgency. Ping-zai is not in this panel. Mood: a batch change forces tedious recalculation, easy to make errors.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: same office. Xiao Li opens a laptop with a coding assistant window (chat-bubble icon, terminal icon) while Lao Chen draws a horizontal bar timeline on a sticky pad. Ping-zai sits on the desk next to the laptop, pointing at the timeline sketch. Mood: an idea to see the schedule as a visual timeline and let the computer do the math.
No text, letters, numbers or logos anywhere.

## 第 3 格：做法

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: a laptop showing a schedule editor: a horizontal Gantt-style timeline with colored bars for batches, a side panel with a dropdown list of pallet paper items, a small number field, and small summary tiles with icons for batches, cases and weight. Xiao Li adjusts the end of one bar by dragging it. Ping-zai sits on the laptop edge, cheering. Mood: drag a bar and the statistics follow. No readable text or numbers.
No text, letters, numbers or logos anywhere.

## 第 4 格：輸出

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: Xiao Li clicks an export button icon and a printer next to the laptop outputs a neat multi-bar schedule sheet. A colleague from the filling line (clearly different person, man in an orange safety vest and cap) takes the sheet and smiles. A small cloud icon above the laptop suggests the page is hosted online. Ping-zai stands on the printer tray holding the sheet. Mood: result is easy to share with the floor.
No text, letters, numbers or logos anywhere.

## 第 5 格：核對與限制

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: Xiao Li at the laptop looks at a small browser-window icon with a warning triangle and a trash-can icon with a cross over it, to suggest data stored only in this browser could vanish. Lao Chen holds a printed PDF and a checklist, reminding him to keep backups. A cut dotted line toward an ERP server icon on the shelf suggests no connection to the official system. Ping-zai sits on the desk holding a small shield. Mood: remember to export copies, data still entered by people.
No text, letters, numbers or logos anywhere.

## 第 6 格：成果

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: a bright planning room: Xiao Li presents the timeline schedule on a wall monitor to Lao Chen and the filling line colleague, with printed PDF sheets on the table. Everyone looks satisfied. Ping-zai stands on the table beside the printed sheets giving a thumbs-up. Mood: quick adjustments, clear communication. No numbers.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | PET1 線的月排程以 Excel 或紙本製作，批次一有異動，箱數、噸數都要重新試算。 |
| 2 | 想法是做一個網頁，把排程畫成時間軸，讓換算交給電腦自動計算。 |
| 3 | 拖曳批次的充填時段、選棧板紙料號並輸入箱數，甘特圖和統計數字就會即時同步更新。 |
| 4 | 排程完成後一鍵匯出 PDF，現場和相關單位都能拿到同一份結果。 |
| 5 | 資料暫存在這台電腦的瀏覽器，清除快取或換裝置可能遺失，要定期匯出 PDF，也尚未連 ERP。 |
| 6 | 排程異動不用再手動重算，調整更快，排程結果也更透明、好留存與查閱。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 這個案例的排程編輯器**運作時沒有用 AI**（AI 只協助開發網頁），所以說明文字不寫「AI」。
- 限制是資料只存在本機瀏覽器、需定期匯出 PDF，且尚未串接 ERP，第 5 格刻意畫出，不要畫成雲端自動同步。
- 充填線畫成一般的 PET 瓶充填設備即可，不要放真實機台編號、批次號或產量數字；甘特圖用色條表示。
- 案例沒有量測節省時間，成果只寫「不用手動重算、更透明」，不要暗示具體效益。
- 案例若已有封面圖或截圖，漫畫放在「執行成果、產生價值」後面，不取代它們。

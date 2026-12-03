# case-025 季度總表歷史處理方式自動彙整工具：ChatGPT 手動製作用 prompt（瓶仔版）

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
Scene: an office desk with two big spreadsheet windows side by side on a monitor and a pile of printed old tables beside it; Xiao Li copies cells one by one from the old table to the new, with a stack of tired sticky notes on the monitor edge. Lao Chen glances at the clock on the wall. Only grid lines and grey bars, no readable text. Ping-zai is not in this panel. Mood: repetitive quarterly lookup, tiring and error prone.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: Xiao Li and Lao Chen at a desk looking at a spreadsheet window with a small macro button highlighted; a thought cloud above shows a magnifying glass automatically matching rows between two sheets. Ping-zai sits on the keyboard desk pointing at the macro button. Mood: an idea, let a macro do the repetitive lookup.
No text, letters, numbers or logos anywhere.

## 第 3 格：做法

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: a monitor showing a file-open dialog drawn as abstract icons: a new-quarter workbook and an older history workbook being selected; arrows then lead to department tabs shown as four colored sheet tabs. Xiao Li clicks the select buttons. Ping-zai stands next to the monitor with a small checklist, pointing at the tabs. Mood: choose the files and the tool finds the right sheets.
No text, letters, numbers or logos anywhere.

## 第 4 格：功能亮點

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: a monitor showing two tables linked by glowing lines between matching rows, a small key icon at the left of each row, and new columns being added beside a plant column for follow-up and mailing check. A duplicated row is highlighted in a different color. Xiao Li watches and nods, Ping-zai stands on the desk pointing at the new columns. Mood: matching, filling and checking columns automatically.
No text, letters, numbers or logos anywhere.

## 第 5 格：核對與限制

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: Xiao Li and Lao Chen stand at a desk with a result window showing three small colored counters (success, not found, duplicates, icons only). Lao Chen points at a calendar icon on the source file to show the period must be checked, while Xiao Li double-checks the file version. Ping-zai holds a small magnifying glass over the not-found counter. Mood: results reported, humans still confirm the right period and version.
No text, letters, numbers or logos anywhere.

## 第 6 格：成果

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: a bright office where Xiao Li and a colleague from another department (a clearly different person with a ponytail and a blue cardigan) smile at the finished quarterly table on a monitor with neatly filled columns and green check icons. Lao Chen gives a thumbs-up. Ping-zai stands on the desk holding a small flag. Mood: quarterly work done in one run, still in trial use.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 每季都要逐筆查前期處理方式、複製貼到新總表，耗時又怕貼錯。 |
| 2 | 想到用 Excel VBA 做一個按鈕，讓電腦自己比對歷史資料。 |
| 3 | 選好最新總表和歷史來源檔，工具會自動找出各部門的工作表。 |
| 4 | 依物料號碼比對，把前期處理方式帶進來，缺的追蹤欄位也會補上。 |
| 5 | 完成後會回報成功、找不到與重複筆數，來源檔的期間與版本仍要人工確認。 |
| 6 | 一次執行就完成歷史處理方式回填，每季的重複作業省下不少力氣。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 這個工具運作時是 Excel VBA，沒有用 AI；ChatGPT 只是協助寫程式與除錯，所以 ai_in_operation 為 false，說明文字不寫「AI」。
- 案例目前狀態是「測試使用中」，漫畫成果格不要畫成已全面導入；效益也沒有量測數字，說明文字不放具體時間。
- 物料號碼、年月、表格內容一律用灰色色條，不要畫出可讀文字。
- 限制：檔名要能辨識年月、工作表需有必要欄位、部門名稱依關鍵字辨識，第 5 格強調人工確認期間與版本。
- 案例若有封面圖或截圖，漫畫放在「執行成果、產生價值」後面。

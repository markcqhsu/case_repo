# case-036 清新廠倉儲部出勤自動統計範本：ChatGPT 手動製作用 prompt（瓶仔版）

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
Scene: a warehouse office next to a forklift area seen through a window. Xiao Li sits at a desk with a monitor full of rows of clock-in records (tiny grey cells) and a printed leave record, checking each person's day one by one with a pen. Lao Chen stands beside, checking his watch. A moon icon for night shift and a sun icon for day shift are on a small wall chart. Ping-zai is not in this panel. Mood: tedious, line by line judgment of attendance every month.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: same office. Xiao Li and Lao Chen discuss with a coding assistant shown as a chat-bubble icon on a laptop; a notepad lists a few rule icons (a half-day sun icon, a missing-card icon). Ping-zai sits on the desk, nodding. Mood: first agree on clear rules, then turn them into formulas.
No text, letters, numbers or logos anywhere.

## 第 3 格：做法

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: a laptop with a spreadsheet workbook with two sheets: a detail sheet with many rows where an extra column on the right shows small colored marks (green full day, yellow half day, red alert), and a summary sheet listing people with day counts shown as grey bars. Xiao Li pastes data into the detail sheet as a clipboard icon. Ping-zai sits on the laptop edge, pointing at the marks. Mood: paste data and the formulas calculate. No numbers.
No text, letters, numbers or logos anywhere.

## 第 4 格：例外

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: close view of the detail sheet on a monitor where one row is highlighted with an orange flag and a question mark icon: a single clock-in with an unclear leave. Next to it an adjustment column with a pencil icon and a note icon. Xiao Li adds a manual adjustment while Lao Chen watches. Ping-zai holds a magnifying glass prop over the flagged row. Mood: unusual cases are separated out for people to confirm and the reason is kept.
No text, letters, numbers or logos anywhere.

## 第 5 格：核對與限制

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: Xiao Li and Lao Chen compare the workbook's summary with a human-made reference table side by side; two rows are circled in red as differences waiting for confirmation, with a question mark. A small calendar shows a missing day with a dashed outline, meaning no record is not the same as absent. Ping-zai sits on the table, holding a small checklist. Mood: careful verification, some points still unconfirmed.
No text, letters, numbers or logos anywhere.

## 第 6 格：成果

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: the warehouse office: Xiao Li hands a blank template file on a laptop to a colleague (clearly different person, a woman in a yellow high-visibility vest holding a forklift key) who pastes the next month's data. The summary sheet appears neatly with colored marks. Ping-zai stands on the desk giving a thumbs-up. Lao Chen smiles in the background. Mood: reusable monthly template, testing completed, saved time not measured yet. No numbers.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 每個月要從系統匯出的打卡檔，逐人逐日判斷出勤，還有夜班、跨日和請假要處理，很耗時間。 |
| 2 | 先和需求方確認好判斷規則，再把規則做成可重複使用的 Excel 公式範本。 |
| 3 | 每月只要設定月份、把匯出資料貼進去，公式就自動算出出勤天數、無出勤天數和日期備註。 |
| 4 | 缺卡或資料矛盾的紀錄會被標出來，由人確認後填入調整與原因，原始資料不會被蓋掉。 |
| 5 | 統計只反映有資料的日子，沒資料不等於缺勤；還有兩筆與人工預期不同，要等需求方確認。 |
| 6 | 提供含資料的測試版、空白範本和操作說明，每月可重複使用，實際節省工時仍待量測。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 這個案例的範本日常是 Excel 公式在算，**運作時沒有用 AI**（AI 只用在設計與驗證範本，第 2 格 scene 的對話圖示只是呈現開發過程）。
- 案例明講「尚未量測實際節省工時、也未完成正式驗收」，第 6 格 caption 已保留這一點，不要加上效益數字。
- 出勤資料屬個人資料，漫畫裡不要出現真實姓名、工號或實際打卡時間；表格全用灰色色條與色塊。
- 第 5 格呈現「沒資料不等於缺勤」與兩筆待確認差異，是這個案例最重要的限制，請 ChatGPT 清楚畫出。
- 案例若已有封面圖或截圖，漫畫放在「執行成果、產生價值」後面，不取代它們。

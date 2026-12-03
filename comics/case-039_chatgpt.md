# case-039 工作待辦事項及會議通知 (LINE BOT)：ChatGPT 手動製作用 prompt（瓶仔版）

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
Scene: a quality assurance office in a bottle and cap factory. Lao Chen stands in the middle of the room with a calendar on the wall behind him, trying to remind several people one by one: Xiao Li and two colleagues (clearly different people: a woman in a white lab coat, a man in a grey shirt) look at him with blank faces, one forgetting a sample test. Lao Chen has a sweat drop. A small speech bubble with an exclamation mark only. Ping-zai is not in this panel. Mood: verbal reminders every day, easy to forget or miss.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: same office. Lao Chen writes in a simple spreadsheet on a laptop: only rows with a calendar icon and a short bar. A cloud drive folder icon sits nearby with a small workflow icon. Xiao Li nods. Ping-zai sits on the desk pointing at the spreadsheet. Mood: just fill in the table once, no new system to learn.
No text, letters, numbers or logos anywhere.

## 第 3 格：做法

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: a diagram-like scene: a clock icon at early morning on a wall; a workflow machine icon (small connected nodes) reads a spreadsheet from a cloud folder; an AI sparkle chip checks today's rows and writes a neat message card with a calendar icon and a bell. Xiao Li watches from a desk. Ping-zai stands next to the nodes, holding a small bell. Mood: every morning it checks automatically. No readable text.
No text, letters, numbers or logos anywhere.

## 第 4 格：推播

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: early morning in a factory break room. A colleague (clearly different person, a woman in a white lab coat) holds a phone showing a group chat with a single neat reminder card with a bell and a calendar icon; two other colleagues check their phones too. A small clock on the wall shows early morning. Ping-zai sits on the table next to a coffee cup, pointing at the phone. Mood: a clear reminder arrives in the group. No readable text.
No text, letters, numbers or logos anywhere.

## 第 5 格：核對與限制

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: Lao Chen at a laptop checks a spreadsheet with a few cells outlined in red and a warning triangle; beside it a quota gauge icon is nearly full with a message-count icon, and a cloud with a broken link icon suggests a service could be down. Xiao Li holds a checklist. Ping-zai sits on the desk, holding a small wrench. Mood: depends on correct filling, fixed format, push limits and service uptime.
No text, letters, numbers or logos anywhere.

## 第 6 格：成果

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: a bright office with three department groups represented as three small desks with different colored flags (bottle section, cap section, trade section) all with phones showing a reminder card. Lao Chen relaxes with a cup of tea and Xiao Li gives a thumbs-up. Ping-zai stands on a desk holding a small flag. Mood: fewer forgotten tasks, calmer manager, spread to several sections. No numbers.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 交辦事項、樣品測試和會議通知多靠主管口頭提醒，同仁容易忘記，主管也要天天重複說。 |
| 2 | 主管只要在雲端 Excel 填好日期和事項，就算登錄完成，不用學新系統。 |
| 3 | 每天固定時間，流程會讀取 Excel，由 AI 判斷今天有沒有要提醒的事項，並整理成易讀的通知。 |
| 4 | 上午 08:00 提醒自動推播到各課的 LINE 群組；沒有事項的日子就不打擾，週五還會預告下週重點。 |
| 5 | 提醒內容取決於 Excel 填得對不對，推播也有月用量上限，任一服務異常當天就可能沒推播。 |
| 6 | 已推廣到瓶品、蓋品、自貿三個課，主管不用天天重複提醒，漏辦的情況明顯減少。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 這個流程**運作時有用 AI**（Gemini 判斷當天是否有事項並整理訊息），所以 caption 可以寫「AI」。
- 限制：靠 Excel 欄位格式正確、LINE 官方帳號免費方案有每月推播上限、依賴 n8n 與雲端服務，第 5 格刻意畫出，不要畫成永遠不出錯。
- 每月約 15 則推播是案例數字，caption 不放具體數字；LINE 畫面只畫抽象的通知卡片，不要出現可讀文字或 LINE 商標。
- 工作流程平台只用節點連線圖示表示，不要讓 ChatGPT 畫出真實軟體的商標。
- 案例若已有封面圖或截圖，漫畫放在「執行成果、產生價值」後面，不取代它們。

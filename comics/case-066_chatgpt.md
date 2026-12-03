# case-066 宏全技術處專案管理平台：ChatGPT 手動製作用 prompt（瓶仔版）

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
Scene: an engineering department office with a meeting-room wall behind. Lao Chen, grey hair, round glasses, dark blue jacket, stands surrounded by piles of progress sheets, approval documents, investment report folders and photos on a long table, looking for one project's status with a puzzled face. Xiao Li, in a teal work uniform and white safety helmet, holds two different-looking spreadsheets, unsure which is the latest version. All papers show only grey bars. Ping-zai is not in this panel. Mood: scattered data across years and plants, hard to trace changes.
No text, letters, numbers or logos anywhere.

## 第 2 格：首頁

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: Lao Chen sits at a large monitor showing a dashboard home page: a row of colored summary cards with simple icons (a clock for stale updates, a calendar for due soon, a flag for needs help, a bell for notices) and grey bars, no readable text. Xiao Li looks over his shoulder, interested. Ping-zai stands on the desk next to the monitor, pointing at the flag card. Mood: key management points visible at a glance.
No text, letters, numbers or logos anywhere.

## 第 3 格：總帳與時間軸

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: a wide monitor split in two: on the left a project ledger as a table of grey bars with filter chips, and on the right one project page with a cover picture, a progress bar and a vertical lifecycle timeline whose nodes expand to show attached documents and photos as small icons. Xiao Li clicks one timeline node. Ping-zai sits on the monitor stand, watching. Mood: every progress update is a node with its documents, history is kept.
No text, letters, numbers or logos anywhere.

## 第 4 格：文件辨識

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: a desk with a scanner. Xiao Li feeds a document and a spreadsheet into an upload area on the monitor; a preview table appears where several cells are highlighted yellow, next to each is a small original-document thumbnail and a confidence meter drawn as a half-filled bar. Ping-zai stands on the keyboard pointing at the highlighted cells. Lao Chen watches from the side. Mood: AI suggests field values, shown side by side with the original.
No text, letters, numbers or logos anywhere.

## 第 5 格：核對與限制

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: Lao Chen and Xiao Li sit together, ticking chosen fields with checkboxes in the preview table and comparing them with the original paper in hand using a magnifying glass; a small orange caution icon marks one blurry scanned page. A small server-with-key icon on the side reminds that AI needs server-side setup. Ping-zai sits on the table holding a tiny stamp prop. Mood: confidence is not a guarantee, humans confirm before anything is saved.
No text, letters, numbers or logos anywhere.

## 第 6 格：現況

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: a meeting room where Lao Chen presents the dashboard on a wall display to Xiao Li and two managers (clearly different people, one in a grey suit, one in a light-blue shirt). A progress path on the wall shows a few finished steps with check marks and one open step with a question-mark icon for company-environment rollout. Ping-zai stands on the table holding a small flag. Mood: functions built and tested locally, company rollout and user acceptance still to confirm; no numbers.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 技術處的專案跨年度、跨工廠，資料散在進度表、簽呈和照片裡，難追查變化。 |
| 2 | 首頁直接把久未更新、即將到期、需協助的專案挑出來。 |
| 3 | 專案總帳可篩選，進去後用時間軸看歷次進度，附件跟著當次更新。 |
| 4 | 上傳文件後，AI 提出欄位建議，並排顯示原件、辨識值與來源，供逐欄核對。 |
| 5 | 信心分數不是保證，圖片或掃描件可能讀錯，勾選確認後才會建立或更新專案。 |
| 6 | 主要功能已完成並通過本機測試；公司環境的部署與使用者驗收仍待確認。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 這個平台設計上有 AI 文件分析，所以說明文字可以寫 AI，但案例強調 AI 只提建議、人工勾選確認後才寫入。
- 案例限制：公司環境部署、真實資料與使用者驗收狀態尚待確認，第 6 格刻意畫出未完成步驟，不要畫成已全面上線。
- 儀表板、總帳、文件都只畫色塊與灰色色條，不要出現專案名稱、金額、日期或真實姓名。
- 案例沒有實際成效數據，不要暗示節省多少時間。
- ChatGPT 容易把儀表板畫得太複雜，請維持簡單的卡片與時間軸。

# case-012 集團 AI 推廣管理 Dashboard（THC AI Enablement Platform）：ChatGPT 手動製作用 prompt（瓶仔版）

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
Scene: a group headquarters office with several desks. Xiao Li stands among piles of different report folders, spreadsheets printed on paper in different shapes and colors, and meeting-note notebooks, trying to put them together on one big table, looking overwhelmed. Several unit staff members, clearly different people in plain shirts, hand over more papers. Lao Chen stares at the messy table with a frown. Ping-zai is not in this panel. Mood: scattered reports, hard to see the whole picture.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: an office wall with a whiteboard showing a ladder of six steps, each step in a different shade from pale to deep green, drawn only as colored blocks with no numbers or letters. Xiao Li points at the steps while Lao Chen watches. Ping-zai stands on the table next to a small paper model of the ladder, acting as the guide. Mood: a spark of an idea, one common yardstick for everyone.
No text, letters, numbers or logos anywhere.

## 第 3 格：做法

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: a big monitor on a desk showing a dashboard: a few key indicator tiles with abstract icons and grey bars, a round pie chart in several green shades, and a bar chart for different regions. Xiao Li sits at the desk with a laptop while Lao Chen watches the monitor with interest. Ping-zai sits on the desk beside the monitor with one arm pointing at the pie chart. Mood: all key figures in one place, clear and tidy.
No text, letters, numbers or logos anywhere.

## 第 4 格：做法（續）

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: a laptop screen showing a side menu with abstract icons for units, projects, cases, people and cost, and a form with grey bars. Xiao Li adds a record while a colleague, clearly a different person with a lanyard, watches over the shoulder. Ping-zai stands next to the laptop holding a small list-shaped prop. Lao Chen holds a coffee cup, nodding. Mood: each unit's projects, talents and costs are recorded in one system.
No text, letters, numbers or logos anywhere.

## 第 5 格：核對與限制

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: a meeting table where Lao Chen and Xiao Li review the dashboard on a laptop. A unit staff member, clearly a different person, holds a form and fills it in carefully. Next to the laptop a small icon of an unfinished puzzle piece sits where one cost tile is greyed out. Ping-zai sits on the table pointing at the greyed tile. Mood: careful, honest about what is still missing.
No text, letters, numbers or logos anywhere.

## 第 6 格：成果

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: a large conference room with a wall display showing the dashboard charts in green shades. Group managers and unit representatives, clearly different people in business wear, look at the display and discuss. Xiao Li presents with a pointer while Lao Chen smiles. Ping-zai stands on the table with raised arms. Mood: shared view, confident decisions, ideas copied across units.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 各單位的導入進度散在不同報表與會議紀錄裡，管理層很難看到全貌。 |
| 2 | 先把各單位的導入程度分成六個成熟度等級，大家用同一把尺來看。 |
| 3 | 首頁儀表板一次看成熟度、專案案例數、導入單位數與費用，還能依月份與地區篩選。 |
| 4 | 專案、案例、人才與成本都集中管理，帳號採白名單邀請，不開放公開註冊。 |
| 5 | 目前仍在開發中，部分功能還要接各單位實際資料，數據也要靠各單位如實填報並定期覆核。 |
| 6 | 管理層有了統一的資料來源，各單位的專案也更容易被看見、被複製。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 這個平台本身是管理工具，運作時沒有用 AI，所以說明文字不寫『AI』，標題裡的 AI 指的是被追蹤的推動主題。
- 案例仍在開發中，部分模組如 API 成本自動歸集尚未串接實際資料，第 5 格刻意畫出灰色的未完成項目。
- 成熟度等級與各項數據依賴各單位填報，不要畫成全自動收集。
- 畫面一律只用圖示、色塊與灰色色條，不要出現網址、單位名稱或數字。
- 案例若已有封面圖或截圖，漫畫放在『執行成果、產生價值』後面，不取代它們。

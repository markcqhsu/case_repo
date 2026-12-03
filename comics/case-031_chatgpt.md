# case-031 生產監控儀表板與週會 KPI（Production Dashboard + Weekly Printing/Assembly KPI Meeting, incl. OEE）：ChatGPT 手動製作用 prompt（瓶仔版）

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
Scene: an office next to a printing and assembly factory floor, seen through a big window in the background. Xiao Li sits at a desk buried under stacks of printed daily report sheets and several open spreadsheet windows full of tiny grey cells, copying numbers by hand with a tired face. A wall clock shows the weekly meeting is near. Lao Chen stands at the door with a worried look, checking his watch. Ping-zai is not in this panel. Mood: rushed, error-prone manual compiling before the weekly meeting.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: same office. Xiao Li drags a daily production spreadsheet file onto a laptop where an AI assistant window is open, shown only as a friendly chat-bubble icon and a sparkle icon. Ping-zai sits on the desk beside the laptop, pointing at the file with a curious look. Lao Chen leans in from behind with raised eyebrows. Mood: a new idea, let the AI read the raw files.
No text, letters, numbers or logos anywhere.

## 第 3 格：做法

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: a close view of the laptop workspace: the AI reads messy spreadsheet tables and sorts them into neat groups, shown as colored bars for machine rows and person icons, with three small gauge icons for availability, performance and quality combined into one weighted round dial. Arrows flow from the raw tables to the dial. Xiao Li compares the result against a printed formula sheet (only grey bars). Ping-zai holds a tiny ruler prop next to the gauges. Mood: careful calculation following the company formula.
No text, letters, numbers or logos anywhere.

## 第 4 格：儀表板

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: a clean web dashboard on a large monitor: a row of machine cards with green or yellow status lights, a bar chart of output per machine, and a multi-month line trend with a dashed threshold line. Xiao Li points at one card, Lao Chen nods. Ping-zai stands on the desk edge, waving toward the monitor. Mood: clear overview, easy to compare machines and months, no numbers shown.
No text, letters, numbers or logos anywhere.

## 第 5 格：核對與限制

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: Xiao Li on the factory floor is exporting data: he holds a tablet showing a spreadsheet icon with a download arrow while standing between a printing machine and an assembly machine, then walks back to the office with a file icon. In a thought bubble he sees a small calendar with a repeating cycle arrow. Lao Chen holds a checklist clipboard (grey bars only) and checks the dashboard against it. Ping-zai sits on the clipboard holder, holding a small magnifying glass. Mood: still needs weekly manual export and upload, results are checked by people.
No text, letters, numbers or logos anywhere.

## 第 6 格：成果

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: a bright meeting room during the weekly KPI meeting. Lao Chen, Xiao Li and two colleagues (clearly different people: one woman in a grey blazer with short hair, one man in a light blue shirt) sit around a table facing a projected dashboard with colored bars and trend lines (no text). They discuss improvement actions, one pointing at a weak machine bar. Ping-zai stands on the table holding a little flag. Mood: meetings focus on improvement, not on preparing data.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 每天各機台的生產與品質資料散在多份 Excel，每週開 KPI 週會前都要人工整理，又慢又容易出錯。 |
| 2 | 小李把每日生產的原始 Excel 交給 AI 讀取，請它依機台和人員來彙整。 |
| 3 | AI 依公司既有的 OEE 加權公式，算出各機台與人員的 Availability、Performance、Quality。 |
| 4 | 產出的生產監控儀表板，能依機台顯示產量與是否達標，也能跨月份比較趨勢。 |
| 5 | 目前仍要每週手動匯出 Excel 並上傳，儀表板才會更新，結果也由人檢查。 |
| 6 | 週會前的資料整理時間大幅縮短，大家可以把時間用在討論改善重點。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 這個案例運作時**有用 AI**：每週把 Excel 交給 AI（Claude）彙整與計算 OEE，所以 caption 可以提到 AI；但儀表板本身是獨立 HTML 檔。
- 案例限制是仍需手動匯出 Excel、自行上傳資料，第 5 格刻意畫出這個步驟，不要畫成全自動串接。
- 成果只寫「資料整理時間大幅縮短」，案例沒有給具體數字，漫畫與說明都不放數字。
- 儀表板、Excel 表格一律用色塊與灰色色條，不要讓 ChatGPT 畫出可讀的文字或數值；機台只畫印刷機與組裝機的大致外觀，不要出現機台編號。
- 案例若已有封面圖或截圖，漫畫放在「執行成果、產生價值」後面，不取代它們。

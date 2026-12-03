# case-029 生產計畫密度檢核工具（HCFD Planning — เช็คความแน่นแพลน）：ChatGPT 手動製作用 prompt（瓶仔版）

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
Scene: a production planning office where Xiao Li looks at a wall calendar crowded with many order cards stuck on the same single date, forming a big messy pile that is falling off; a phone rings on the desk with an urgent rush order. Lao Chen stands with a hand on his forehead, sweating. Only blank cards and grey bars, no readable text. Ping-zai is not in this panel. Mood: too many orders due the same day, overtime and late delivery looming.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: Xiao Li and Lao Chen at a desk with a laptop; a thought cloud above shows order cards sliding backward along a calendar arrow, each landing on its own start day with a small clock icon. Ping-zai sits on the desk pointing at the backward arrow. Mood: an idea, work backward from the due date to find the start date.
No text, letters, numbers or logos anywhere.

## 第 3 格：做法

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: a monitor showing a monthly calendar grid where each day is filled with a color: green for relaxed days, orange for tight days and red for overloaded days, plus a small bar on each day that stands for how much of the production capacity is used. Xiao Li points at a red day. Ping-zai stands on the desk beside the monitor holding a small traffic-light prop. Mood: the capacity load is clear at a glance by color.
No text, letters, numbers or logos anywhere.

## 第 4 格：功能亮點

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: a laptop showing a calculator panel with a new-order input box and two switch modes (normal and overtime) side by side, with a result card showing the earliest feasible delivery date as a calendar icon with a check mark; a browser version of the tool shows an upload icon and a search box. Xiao Li enters a new order while a sales colleague, clearly a different person in a white shirt and a tie, watches over his shoulder. Ping-zai stands on the desk pointing at the overtime switch. Mood: quick answer for a new order on the spot.
No text, letters, numbers or logos anywhere.

## 第 5 格：核對與限制

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: Lao Chen and Xiao Li at a desk looking at a settings panel with sliders for capacity hours, buffer days and thresholds, and a holiday calendar icon; an arrow from a stack of order sheets to the laptop shows orders still have to be entered by hand, with a small clock icon beside an old-looking dusty database to show data must be kept up to date. Ping-zai holds a small checklist. Mood: the tool depends on people keeping parameters and data current.
No text, letters, numbers or logos anywhere.

## 第 6 格：成果

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: a bright planning room where Xiao Li, Lao Chen and the sales colleague (a clearly different person in a white shirt and a tie) look at a calendar wall screen with a smooth mix of green and orange days and just one red day being resolved by an overtime icon. A customer phone call is being handled calmly. Ping-zai stands on the table holding a small flag. Mood: confident delivery promises, risk found early.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 很多訂單的交期擠在同一天，產線一下子爆量，還不知道能不能接新單。 |
| 2 | 想到從交期往前回推，算出每張訂單應該哪天開工。 |
| 3 | 每天的產能占用用綠、橘、紅上色，哪天鬆、哪天緊、哪天爆單一眼看出。 |
| 4 | 新單進來輸入所需工時，就能試算正常或加班下最快的可交貨日。 |
| 5 | 產能參數和訂單資料仍要人工輸入並定期更新，過舊的資料看不出真實狀況。 |
| 6 | 計畫人員接單前就能預估交期，提早找出撞期的日子，調整排程或安排加班。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 這個工具運作時是 Excel 與網頁的排程計算，沒有用 AI；AI（Claude）只用於分析資料、設計邏輯與開發網頁工具，所以 ai_in_operation 為 false，說明文字不寫「AI」。
- 案例成果提到的「單日需求達到正常產能 246%」是分析結果，漫畫不放具體百分比，只用紅色日期與色條表示過載。
- 限制是仍要人工輸入或上傳訂單、產能參數需保持更新，第 5 格已畫出，不要畫成與 ERP 自動同步。
- 原案例含泰文頁籤名稱，漫畫不要出現任何泰文或可讀文字，月曆只用色塊。
- 綠、橘、紅的門檻（鬆／緊／爆單）請畫成清楚的三種顏色，ChatGPT 容易把顏色畫亂。

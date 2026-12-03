# case-056 近三年員工心理健康趨勢分析：ChatGPT 手動製作用 prompt（瓶仔版）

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
Scene: a health office with filing cabinets and a desk. A nurse (clearly a different person, light blue uniform) sits among twelve separate folders and spreadsheet printouts piled in three stacks (three years) across four colored trays (four factories), looking unable to compare them. Xiao Li holds one more folder. Lao Chen scratches his head. Ping-zai is not in this panel. Mood: scattered yearly data, nobody ever compared them.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: the same office with a laptop. The nurse (clearly a different person, light blue uniform) points at the folders while Xiao Li opens a chat-style assistant window on the laptop that shows many spreadsheet icons flowing into one. Ping-zai sits on the desk watching the flow with interest. Lao Chen nods. Mood: let AI gather them into one consistent format.
No text, letters, numbers or logos anywhere.

## 第 3 格：做法一

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: a large monitor shows many different spreadsheets whose columns do not line up, then a funnel icon pulls them into one tidy table with aligned grey columns. A small magnifying glass checks the column structure. Xiao Li watches the screen, the nurse (clearly a different person) checks a printed sheet. Ping-zai stands on the desk holding a small magnifying glass prop. Mood: tidy up the data first.
No text, letters, numbers or logos anywhere.

## 第 4 格：做法二

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: a screen showing a clean trend chart: three groups of simple colored bars for three years and a line trending slightly, no numbers or labels. Beside it a report document with chart thumbnails and grey text bars is being assembled. Xiao Li and the nurse (clearly a different person) look at it together. Ping-zai points at one bar group with a small pointer. Lao Chen watches approvingly. Mood: the first time seeing the three-year trend.
No text, letters, numbers or logos anywhere.

## 第 5 格：核對與限制

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: a quiet private meeting. The nurse (clearly a different person) and a doctor (clearly a different person, white coat) review the report together; a lock icon and a de-identified silhouette group icon (faceless crowd) sit beside it, and a note icon shows that scale results are screening only, not for diagnosing individuals. Xiao Li listens. Ping-zai holds a small check sign. Mood: careful, confidential, interpretation by professionals.
No text, letters, numbers or logos anywhere.

## 第 6 格：成果

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: a bright meeting room. A report with a simple bar chart and a small EAP support icon (a heart in hands) is on the table. Lao Chen and the nurse (clearly a different person) discuss it, Xiao Li takes notes. On the wall, a simple moon icon and a tired-face icon are highlighted as the top concerns, without numbers. Ping-zai stands on the table holding a small flag. Mood: needs become visible, a base for planning, no numbers.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 三年、四廠的量表資料分散在十二份檔案裡，過去一直沒人整合比較。 |
| 2 | 想法是請 AI 把這些格式不一的資料整合成同一套結構。 |
| 3 | AI 先檢查各份資料的欄位和格式，整合成一致的結構。 |
| 4 | 統計各年度結果，畫出趨勢圖表，整理成第一份跨年度報告。 |
| 5 | 資料屬敏感個資，只呈現去識別的統計；量表是篩檢，解讀交給職護與醫師。 |
| 6 | 完成首份跨年度趨勢報告與 EAP 導入建議，睡眠是最突出的困擾。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 案例是 AI 整合與分析資料，AI 的解讀仍由職護與醫師判斷；第 5 格刻意畫去識別與篩檢限制。
- 心理健康是敏感資料，漫畫只畫匿名群體與統計圖，不畫任何個別員工的心理狀況。
- 案例的有效樣本人數與題項分數都不放進圖與說明文字；圖表只用抽象色條，不要出現數字或文字。
- 「睡眠是最突出的困擾」可以用月亮圖示表示，不要畫成診斷。
- 漫畫放在「執行成果、產生價值」後面，不取代案例原有的圖片。

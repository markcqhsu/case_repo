# case-057 呼吸防護計畫生理評估：ChatGPT 手動製作用 prompt（瓶仔版）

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
Scene: an occupational health office. A nurse (clearly a different person, light blue uniform) sits at a desk piled with many assessment forms, a thick regulation binder and a company procedure folder, going through each form with a pen, looking tired. Xiao Li carries another stack of forms. In the background a worker in a respirator mask (clearly a different person, grey coveralls) waits on a bench. Lao Chen frowns. Ping-zai is not in this panel. Mood: scattered criteria, slow case by case, hard to keep one standard.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: the same office. Xiao Li opens a chat-style assistant window on a laptop with a document icon flowing into three stacked step boxes. The nurse (clearly a different person) points at the plan binder. Ping-zai sits next to the laptop, looking at the three steps. Lao Chen nods. Mood: let AI turn the scattered conditions into simple steps.
No text, letters, numbers or logos anywhere.

## 第 3 格：做法一

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: a large poster-like flowchart on the wall: three connected steps drawn as boxes with icons only: a locked gate icon (mandatory), a small branching icon for health history categories (heart, lungs, brain, bone, mind) and a load gauge. Colors mark mandatory steps in red and discretionary steps in blue. Xiao Li points at the chart. Ping-zai stands on the table holding a small pointer. The nurse (clearly a different person) nods. Mood: clear steps, rules separated from discretion.
No text, letters, numbers or logos anywhere.

## 第 4 格：做法二

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: a screen showing one summary table of a group of people, drawn as rows of tiny silhouettes without faces, with colored cells in green, yellow and red and small respirator icons. Beside it a document of per-case reasons made of grey bars. Xiao Li and the nurse (clearly a different person) review it together. Ping-zai stands on the desk with a magnifying glass prop. Mood: one table, reasons recorded.
No text, letters, numbers or logos anywhere.

## 第 5 格：核對與限制

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: a three-person discussion: the nurse (clearly a different person, light blue uniform), a doctor (clearly a different person, white coat) and a safety officer (clearly a different person, white shirt). They review the table with a small flag on a row marked as an extension judgement. A lock icon shows sensitive health data. Xiao Li listens. Ping-zai holds a clipboard. Mood: the tool only helps, doctors and nurses make the final call.
No text, letters, numbers or logos anywhere.

## 第 6 格：成果

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: a bright office. The summary table is pinned on a board, the nurse (clearly a different person) hands a folder to the doctor (clearly a different person) who nods. A worker (clearly a different person, grey coveralls) puts on a respirator mask with confidence in the background. Xiao Li gives a thumbs-up, Lao Chen smiles and Ping-zai holds a small flag. Mood: consistent standard, nobody who needs a doctor is missed. No numbers.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 轉介判斷的條件分散在法規與辦法裡，逐人檢視費時，也不易用同一標準判斷。 |
| 2 | 想法是請 AI 讀懂計畫，把轉介判斷整理成簡單的三個步驟。 |
| 3 | 三步驟依序判斷，並標明哪一步是法規強制、哪一步是公司裁量。 |
| 4 | 評估結果彙整成一張總表，用顏色區分，並逐案寫下判定理由。 |
| 5 | 三步驟只協助初步判斷，是否適合配戴由醫師與職護決定。 |
| 6 | 每位配戴人員用同一套標準評估，判定都有紀錄可查。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 案例是 AI 整理判斷步驟與彙整，不是由 AI 決定能否配戴，第 5 格要畫出醫師與職護做最後判斷。
- 健康資料屬敏感個資，漫畫只畫無臉剪影的表格，不要出現姓名、病名或工號。
- 總表與流程圖只用顏色與圖示，不放數字；案例的 28 位人數不放進圖和說明。
- 配戴呼吸防護具的員工要畫得明顯與主角不同；防護具外觀請貼近一般半面罩，ChatGPT 容易畫錯。
- 漫畫放在「執行成果、產生價值」後面，不取代案例原有的圖片。

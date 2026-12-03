# case-058 肌肉骨骼症狀調查分析：ChatGPT 手動製作用 prompt（瓶仔版）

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
Scene: an occupational health office. A nurse (clearly a different person, light blue uniform) sits in front of a spreadsheet printout with many rows and columns, marking cells with a highlighter, a clock on the wall and a calendar with several days crossed off in a big bracket. Xiao Li holds a pile of questionnaire printouts. Lao Chen looks concerned. Ping-zai is not in this panel. Mood: rows and rows checked by hand, slow and easy to miss.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: the same office. Xiao Li opens a chat-style assistant window with a document icon labelled by a book icon (the official guideline) and a spreadsheet icon; the nurse (clearly a different person) holds up the guideline binder. Ping-zai sits on the desk watching. Lao Chen nods. Mood: read the guideline first, then analyse.
No text, letters, numbers or logos anywhere.

## 第 3 格：做法一

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: a screen with a spreadsheet where some cells are crooked or marked with a small wrench icon, and a cleaning arrow turns them into aligned cells. A separate untouched original file is shown with a lock icon beside it. Xiao Li watches. Ping-zai stands on the desk holding a tiny broom prop. Mood: clean the data, keep the original untouched.
No text, letters, numbers or logos anywhere.

## 第 4 格：做法二

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: a large screen shows a summary: a body outline icon with a few highlighted joints (neck, shoulder, wrist, back, knee, foot) in orange, a list of rows with some rows colored, and a small pie-like shape, no numbers. A second independent calculation window sits beside it with a double check mark. Xiao Li and the nurse (clearly a different person) look at it. Ping-zai points at the double check mark. Mood: judged one by one, double checked.
No text, letters, numbers or logos anywhere.

## 第 5 格：核對與限制

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: the nurse (clearly a different person) and a doctor (clearly a different person, white coat) review the list; a question-mark icon floats above a few rows from a different factory, and a lock icon covers the staff ID column shown as grey bars. Xiao Li listens. Lao Chen points at the list. Ping-zai holds a clipboard with a check box. Mood: the list is only a first screening, professionals decide the scope and next steps.
No text, letters, numbers or logos anywhere.

## 第 6 格：成果

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: a bright meeting room. Four small factory icons connect to the same tidy list template shown on the wall (same layout in each). The nurse (clearly a different person) hands the lists to Lao Chen who smiles. Xiao Li gives a thumbs-up. Ping-zai holds a small flag. A small clock icon shows a short duration, drawn without numbers. Mood: quick, consistent, ready for follow-up.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 每位員工要檢視十幾個部位的分數，一廠就要人工看上好幾天。 |
| 2 | 想法是請 AI 先讀官方指引確認標準，再去分析問卷資料。 |
| 3 | AI 先清理資料格式，原始檔案完全不動。 |
| 4 | 逐筆判定並統計，再用獨立計算逐筆複核，產出健康管理名單。 |
| 5 | 名單只是初步篩選，分析範圍要確認，是否有危害仍由職護與醫師評估。 |
| 6 | 四廠都產出版型一致的名單，分析時間縮短到一小時內，可立刻安排後續評估。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 案例有量測：每廠分析由約 2 天縮短到 1 小時內，這是案例寫到的成果，所以第 6 格可以說「一小時內」，但圖上不要出現數字。
- 健康資料屬敏感個資，漫畫裡的名單一律用灰色色條，工號欄用遮蔽，不要出現姓名或工號。
- 判定結果只是初步篩選，第 5 格要畫出職護與醫師的進一步評估；不要畫成 AI 診斷。
- 身體部位只畫簡單人形與關節標示，ChatGPT 容易畫得太寫實或加文字，請提醒。
- 漫畫放在「執行成果、產生價值」後面，不取代案例原有的圖片。

# case-054 一般性作業安全許可證－臨時使用與職安確認增修：ChatGPT 手動製作用 prompt（瓶仔版）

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
Scene: a factory gate and a work site with a maintenance area. A contractor worker (clearly a different person, orange vest and white helmet) stands at the gate with a paper permit form while a machine in the background has stopped with a yellow warning light. Xiao Li holds the form and looks worried: the worker needs to enter urgently but some papers are missing. Lao Chen hurries over. Ping-zai is not in this panel. Mood: urgent work, missing documents, unclear record.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: an office desk with the old form and a new revised form side by side. The new one has two added areas below the work content: a row of tick boxes and a confirmation area, shown as abstract squares and grey bars. Xiao Li points at the new area. Ping-zai stands on the desk like a guide beside the forms. Lao Chen nods. Mood: add what is missing in the same form.
No text, letters, numbers or logos anywhere.

## 第 3 格：做法

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: close view of a form on a clipboard held by Xiao Li at the gate: tick boxes for reasons are checked with a pen, then three more tick boxes for missing items are marked with three small icons (an insurance shield, a training cap and a group-insurance people icon). The contractor worker (clearly a different person, orange vest) watches. Ping-zai stands on the clipboard stand pointing. Mood: fill in honestly with simple ticks.
No text, letters, numbers or logos anywhere.

## 第 4 格：追蹤

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: a safety office desk with a calendar showing one week highlighted with a bracket. A safety officer (clearly a different person, white shirt and badge) ticks a confirmation box on a returned form and checks a computer upload icon. A small tray holds forms with green or red marks. Xiao Li hands over a folder. Ping-zai sits by the calendar watching. Mood: follow up within a week.
No text, letters, numbers or logos anywhere.

## 第 5 格：核對與限制

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: a small meeting with Lao Chen, the safety officer and a contractor manager (clearly a different person, in a grey suit). A form with a red mark is on the table and two other papers stand for a deduction notice and a corrective-action notice, shown as abstract documents. Xiao Li explains. Ping-zai stands on the table pointing at the papers. Mood: serious, rules still apply even for temporary use.
No text, letters, numbers or logos anywhere.

## 第 6 格：成果

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: a bright office wall with a tidy filing cabinet and a finished new form pinned up as an example. Xiao Li, Lao Chen and the safety officer (clearly a different person) look at the form with satisfied smiles; Ping-zai stands on the desk holding a small flag. A contractor worker (clearly a different person) walks away with a copy. Mood: a clear record in one form, calm and traceable. No numbers.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 突發狀況要立刻進場施工，但人員資料還沒繳齊，原有許可證沒有欄位可以記錄。 |
| 2 | 想法是在同一張許可證的施工內容下方，加上臨時使用和職安確認欄。 |
| 3 | 申請人據實勾選臨時使用的原因，以及缺繳的資料項目。 |
| 4 | 職安要在一週內確認資料有沒有補繳，並記錄結果。 |
| 5 | 臨時使用不是免繳資料：沒補繳要依規定扣款，或開矯正預防處理單。 |
| 6 | 一張許可證就留下申請原因和補繳追蹤，稽核時更容易追溯。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 這是表單增修案例，運作時沒有 AI（AI 只協助版面設計），所以說明文字不寫「AI」，瓶仔只是導覽吉祥物。
- 案例強調勾選要據實，且一週內補件、未繳要扣款或開矯正預防處理單，第 5 格刻意呈現，不要畫成臨時使用就可以免繳。
- 表單上的欄位只畫成方框與灰色色條，不要出現文字、姓名、公司名或單號。
- 承攬商要畫成與主角明顯不同的人（橘背心與白安全帽），避免 ChatGPT 把他和小李畫成同一人。
- 案例若有表單截圖，漫畫放在「執行成果、產生價值」後面，不取代它。

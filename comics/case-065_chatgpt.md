# case-065 SST 豁免 Schedule A 申報表 AI 自動製表：ChatGPT 手動製作用 prompt（瓶仔版）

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
Scene: a finance and parts-purchasing office. Xiao Li, in a teal work uniform and white safety helmet, sits in front of a monitor with a large spreadsheet form made of tiny grid cells, with three paper stacks around him (an exemption letter, an invoice pile and a customs form pile, only grey bars and scribbles). He hunts through them with a worried look. At the next desk a finance colleague (clearly a different person, in a beige cardigan) circles marks with a red pen on a printed form. Ping-zai is not in this panel. Mood: repetitive hand filling and double checking of a government form that must not be wrong.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: a desk with a laptop. Lao Chen, grey hair, round glasses, dark blue jacket, points at a laptop showing a file-folder icon with three document icons dropping into it and a friendly chat window with a sparkle icon. Xiao Li watches, curious. Ping-zai stands on the desk beside the laptop pointing at the folder. Mood: an idea to let AI do the form filling based on written rules.
No text, letters, numbers or logos anywhere.

## 第 3 格：做法

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: a laptop where a chat assistant window works through a folder: three document icons (a letter, an invoice, a customs form, grey bars only) are scanned by a light beam, and values flow as small colored dots into a blank form template made of grid cells. A blurry scanned page is also being read. Xiao Li drops files into the folder and starts the task. Ping-zai sits on the laptop edge cheering. Mood: AI reads the documents, including scans, and fills the form.
No text, letters, numbers or logos anywhere.

## 第 4 格：勾稽

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: a close-up of the monitor: several rows of the filled form linked by thin lines to a small calculator icon and a balance-scale icon, with green check marks on each row and one row marked with an orange stop-hand icon. A tracking table icon sits in the corner with rows of grey bars. Xiao Li points at the orange row. Ping-zai stands on the keyboard holding a small magnifying glass. Mood: cross-checking every amount and quantity, stopping when something does not add up.
No text, letters, numbers or logos anywhere.

## 第 5 格：核對與限制

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: a finance desk where the colleague in a beige cardigan holds the printed PDF form beside the original documents, checking line by line with a pen and a checklist, then placing it into an envelope for submission to the government. On the monitor a yellow warning icon appears next to an unusual case folder. Xiao Li looks over, ready to help decide. Ping-zai sits on the desk next to the envelope. Mood: human review before submission, unusual cases left to people.
No text, letters, numbers or logos anywhere.

## 第 6 格：成果

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: a bright office. The finance colleague in a beige cardigan relaxes with a cup of tea, reviewing a neat stack of finished forms, while Xiao Li gives a thumbs-up at the laptop and the folder icon on screen has a green check. Lao Chen nods approvingly. A small icon of the Skill book is shared between two laptops on different desks. Ping-zai stands in front holding a small flag. Mood: from filling forms to reviewing, rules preserved; no numbers shown.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 政府申報表要對照豁免函、發票和報關單手動填寫，財務還得逐份重複審核。 |
| 2 | 把填表規則整理成 Claude Skill，文件放進案件資料夾，讓 AI 來製表。 |
| 3 | AI 讀取豁免函、發票與 K1 報單，連掃描件也能判讀，再依規則填入申報表。 |
| 4 | 產出前先做金額與數量的交叉勾稽，不通過就停下來，不會自己調整數字。 |
| 5 | 這是政府申報文件，AI 產出後仍由人員核對再送件，特殊情況交給人判斷。 |
| 6 | 製表改由 AI 完成、人員只需覆核，已做成 Skill 讓財務同仁操作；仍在持續測試。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 這個案例運作時確實用了 AI（Claude 讀文件、填表、勾稽），說明文字可以寫 AI，但要強調人員覆核後才送件。
- 案例仍在測試中，已實際產出約 5 份；效益數字（分鐘、每月小時）屬估算，漫畫與說明文字不放具體數字。
- 政府表單、豁免函、發票、報關單都只畫色塊與灰色色條，不要出現可讀文字、金額、單號或真實公司名稱。
- 第 4 格的勾稽與第 5 格的人工核對是案例精神，不要畫成按一下就自動送件。
- ChatGPT 容易把表單畫成滿滿文字，請提醒它用格線與色塊表示。

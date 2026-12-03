# case-055 異常工作負荷管理辦法修訂：ChatGPT 手動製作用 prompt（瓶仔版）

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
Scene: a nurse's office with shelves of binders and a desk. A nurse (clearly a different person, light blue uniform) flips through a thick management document on one side and a pile of regulation papers on the other, comparing them with a ruler, looking overwhelmed. Xiao Li brings another stack of papers. Lao Chen stands by with a worried face. Ping-zai is not in this panel. Mood: too many clauses to compare by hand, easy to miss something.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: the same office. The nurse (clearly a different person, light blue uniform) places documents next to a laptop that shows a chat-style assistant with two document columns side by side and small link lines between them. Xiao Li points at the screen. Ping-zai sits beside the laptop looking at the link lines. Lao Chen smiles. Mood: let AI read both side by side.
No text, letters, numbers or logos anywhere.

## 第 3 格：做法

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: a laptop screen with a split view: left column of grey bars for the current document, right column for the regulation, and colored link lines connecting matching clauses, a few highlighted in yellow. Xiao Li and the nurse (clearly a different person) lean in together. Ping-zai stands on the desk with a small magnifying glass prop. Mood: AI points out where the document needs adjusting, with reasons.
No text, letters, numbers or logos anywhere.

## 第 4 格：追蹤修訂

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: a document on the screen showing tracked changes, drawn as red-and-blue strike-through bars and insert bars in the margins, with small bubble icons for reasons. The existing structure of chapters stays intact in a left sidebar. Xiao Li studies it with a pen while the nurse (clearly a different person) nods. Ping-zai stands on the desk giving a thumbs-up. Lao Chen watches. Mood: keep the company structure, show every change clearly.
No text, letters, numbers or logos anywhere.

## 第 5 格：核對與限制

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: the nurse (clearly a different person, light blue uniform) checks the regulation original on paper against the screen, with a large magnifying glass over a clause, while a stamp-like approval icon on a document-control folder waits unchecked. Lao Chen points at the folder, reminding about formal approval. A small privacy lock icon sits on a health-interview sheet. Ping-zai holds a clipboard with a check box. Mood: verify the originals, confirm item by item, formal approval still needed.
No text, letters, numbers or logos anywhere.

## 第 6 格：成果

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: a bright office. The nurse (clearly a different person) hands a finished revised document to Lao Chen who smiles, while Xiao Li puts a copy on a shelf. On the wall a simple icon sequence shows a doctor interview and a privacy lock. Ping-zai stands on the desk holding a small flag. Mood: a revised version with clear marks, ready for review. No numbers.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 辦法條文要和法規、指引一條一條比對，內容多又費時，也容易漏看。 |
| 2 | 想法是把辦法、法規和官方指引都交給 AI，請它逐條對照。 |
| 3 | AI 逐條比對後，列出需要調整的條文和理由。 |
| 4 | 在保留公司既有架構的前提下，產出修改處清楚標示的追蹤修訂版。 |
| 5 | AI 引用的條文要回原文核對，職護逐項確認，並經文件管制程序才生效。 |
| 6 | 完成修訂版，修改處一目了然，可直接進入審核。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 案例是 AI 協助對照法規與擬修訂文字，AI 的建議是否採用由職護決定；第 5 格刻意畫回原文核對與正式核准。
- 不要畫出文件編號與條文內容，文件只用灰色色條；ChatGPT 容易自己寫字。
- 職護是與主角明顯不同的人，請維持淺藍制服。
- 員工健康與隱私資料只用鎖頭圖示，不要畫出個別員工的健康畫面。
- 案例沒有量測數字，漫畫與說明文字都不放數字；漫畫放在「執行成果、產生價值」後面。

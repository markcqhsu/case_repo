# case-030 自動化標籤列印系統（Standalone Label Printing — 取代手寫紙芯標籤）：ChatGPT 手動製作用 prompt（瓶仔版）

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
Scene: a factory floor next to a machine winding material onto paper-core rolls; Xiao Li sits at a small table hand-writing on a paper-core roll with a marker, with smudged scribbles and a crumpled slip on the table (only scribbles, no readable writing), looking hurried. Lao Chen frowns at a roll with a blurry hand-written mark, unable to trace it. Ping-zai is not in this panel. Mood: messy handwriting, easy mistakes, hard to trace later.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: Xiao Li and Lao Chen near the machine looking at a rugged Windows tablet on a stand next to a small desktop label printer; a thought cloud above shows a hand-writing pen turning into a printed label with a small QR-style square. Ping-zai stands on the table beside the tablet, pointing at the cloud. Mood: an idea, replace handwriting with step-by-step input and printing.
No text, letters, numbers or logos anywhere.

## 第 3 格：做法

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: a close view of a tablet on a stand showing a three-step progress bar made of three big colored blocks (enter data, print label, history), a row of five lane buttons in different colors and a small stepper icon for the number of splices. Xiao Li taps the lane button with his finger. Ping-zai stands on the table next to the tablet, pointing at the first step block. Lao Chen watches. Mood: guided, simple steps for the operator.
No text, letters, numbers or logos anywhere.

## 第 4 格：功能亮點

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: a desktop label printer next to the tablet printing a strip label with only a small QR-style square and grey bars; Xiao Li sticks the printed label onto a paper-core roll while a history list icon on the tablet shows past print records as rows of grey bars. A small database icon glows in the background to show a structured record is saved. Ping-zai stands on the table holding a tiny magnifying glass over the history list. Lao Chen nods approvingly. Mood: clear label printed, history kept.
No text, letters, numbers or logos anywhere.

## 第 5 格：核對與限制

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: Xiao Li at the machine still typing the information on the tablet by hand, with an arrow showing it is not yet captured automatically, and a small hardware box of a tablet plus a label printer connected by a cable to show equipment is required. Lao Chen checks a printed label against the roll with a small check icon. Ping-zai sits on the table holding a small checklist. Mood: still manual input, needs the tablet and printer to work.
No text, letters, numbers or logos anywhere.

## 第 6 格：成果

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: a bright factory floor where Xiao Li, Lao Chen and several operators in a training session gather around the tablet and printer while a trainer (a clearly different person in a teal vest holding a presentation clicker) explains on a wall slide shown as abstract icons. Everyone looks engaged. A small database icon and an arrow pointing to a future MES cloud icon appear in a thought bubble. Ping-zai stands on the table holding a small flag. Mood: deployed with training, ready for the future MES link.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 紙芯標籤靠人手寫，字跡不清、容易抄錯，事後也很難追溯。 |
| 2 | 想到用平板一步一步輸入，再直接印出標籤，取代手寫。 |
| 3 | 照畫面三個步驟輸入捲號、道次和接頭數量，操作很直覺。 |
| 4 | 按下列印，標籤直接印出，每次的列印紀錄也留下來可以查。 |
| 5 | 目前仍需人員手動輸入資料，也要有平板和標籤機才能運作。 |
| 6 | 現場完成導入與教育訓練，標籤不再手寫，累積的紀錄也為串接 MES 打好基礎。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 這個系統運作時是瀏覽器標籤列印工具，沒有用 AI；Claude 只用於系統設計與產出教材、提案內容，所以 ai_in_operation 為 false，說明文字不寫「AI」。
- 案例與案例 71 的紙芯標籤情境相近，但本案例重點是「平板加標籤機直接列印」與「未來接 MES」，畫面要跟 71 的標籤站區分，不要畫成看板。
- 標籤、捲號、道次一律只畫 QR 樣的方塊與灰色色條，不要出現實際文字或編號。
- 印表機不要畫出品牌標誌；ChatGPT 容易畫出品牌字樣，請提醒不要。
- 限制是仍需人工輸入、需要現場硬體，第 5 格已畫出；MES 串接只是「預作準備」，不要畫成已串接。

# case-023 Exploration 生命週期與歷程管理：ChatGPT 手動製作用 prompt（瓶仔版）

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
Scene: a modern office where Xiao Li stares at a wall board of sticky notes representing exploration projects; the notes are all the same color so nobody can tell which are paused, done or stopped, and some are half-peeling off. Lao Chen scratches his head, asking why a project stopped. Only blank notes and grey scribbles. Ping-zai is not in this panel. Mood: confusion, no clear state and no record of the reasons.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: Xiao Li and Lao Chen at a whiteboard sketching four colored state circles connected by arrows: a green circle, a yellow circle, a blue circle and a red circle, with a small logbook icon beside them. Ping-zai stands on the table pointing at the arrows between circles. Mood: a clear plan, give every exploration a life cycle and a history.
No text, letters, numbers or logos anywhere.

## 第 3 格：做法

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: Xiao Li at a computer working with a status panel made of abstract icons: a pause button, a play button, a check button and a stop button, plus an empty text box for a reason with a small pen icon. Xiao Li clicks the pause button. Ping-zai sits beside the monitor holding a small notepad. Mood: every status change needs a reason.
No text, letters, numbers or logos anywhere.

## 第 4 格：功能亮點

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: a monitor showing a vertical timeline made of colored dots connected by a line; each dot has a small person icon, a clock icon and grey text bars, representing a history that cannot be edited, with a small lock icon on every entry. Xiao Li points at the timeline while Lao Chen reads it with an approving nod. Ping-zai stands on the desk holding a small magnifying glass. Mood: traceable, tamper-proof history.
No text, letters, numbers or logos anywhere.

## 第 5 格：核對與限制

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: a big monitor shows a completed exploration card with a large padlock icon and a grey read-only badge; a red cross icon appears over a reopen button. Xiao Li shakes his head to show it cannot be reopened and Lao Chen holds a new blank exploration card to show that a new one must be created. A small warning icon hovers beside the reason text box to show no sensitive personal data should be typed. Ping-zai sits on the desk pointing at the padlock. Mood: clear limits, finished means finished.
No text, letters, numbers or logos anywhere.

## 第 6 格：成果

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: a bright meeting room where Lao Chen, Xiao Li and a colleague (a clearly different person with glasses and a green sweater) look at a dashboard with a row of exploration cards in different colors and a green check mark icon on a test checklist. They look relieved. Ping-zai stands on the table holding a small flag. Mood: transparency, tests passed, decisions are traceable.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 探索案件不知道是暫停、完成還是停止，當初為什麼這樣決定也查不到。 |
| 2 | 先定出四種狀態和合法的轉換路徑，每次變化都留下歷程。 |
| 3 | 建立者每次要變更狀態，都必須先填寫原因再送出。 |
| 4 | 每次轉換都記下前後狀態、操作者、時間與原因，而且不能被改寫。 |
| 5 | 完成或停止後不可重開，要重新探索就得建立新案件，原因也別寫敏感個資。 |
| 6 | 測試版已完成並通過驗證，案件現況與決策脈絡一目了然。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 這個功能是狀態管理與歷程，運作時沒有用 AI（案例明說未使用 AI 自動判斷），說明文字不寫「AI」。
- 案例狀態有四種（進行、暫停、完成、停止）；漫畫只用四種顏色圓圈與圖示表示，不要在圖上出現英文字。
- 限制：只有建立者可轉換、終態不可重開，第 5 格已呈現；目前狀態是測試版待建 checkpoint，所以成果格不要畫成已全面上線。
- 本案例是辦公室情境，不要畫成工廠。
- 此案例偏技術，ChatGPT 容易畫出程式碼或終端機文字，請提醒只用抽象圖示。

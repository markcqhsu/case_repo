# case-033 生產計畫團隊任務管理系統（Planning Team Task Management）：ChatGPT 手動製作用 prompt（瓶仔版）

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
Scene: a production planning office with four team members at desks. Xiao Li looks confused holding two different sticky notes while a colleague (clearly different person, man in a light grey shirt) points to another note on a monitor edge; Lao Chen stands by a small whiteboard with unclear scribbles asking questions with a worried expression. Speech is only suggested by empty speech bubbles with question marks. Ping-zai is not in this panel. Mood: tasks given verbally, unclear who does what, messy progress.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: same office. Lao Chen sketches four vertical columns on a whiteboard as an idea, with small cards sitting in the columns. Xiao Li nods eagerly and holds a laptop. Ping-zai stands on the desk watching with sparkle marks around it. Mood: a spark of an idea, move the cards on a board.
No text, letters, numbers or logos anywhere.

## 第 3 格：做法

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: a laptop showing a kanban board: four columns with small cards in them, each card has a colored priority stripe (red, orange, yellow, blue), a small person icon for the assignee and a smaller second person icon for the backup, and a calendar icon. A hand drags a card from one column to the next. Xiao Li operates the mouse. Ping-zai sits beside the laptop pointing at a card. Mood: easy drag-and-drop updates. No text on cards.
No text, letters, numbers or logos anywhere.

## 第 4 格：手冊

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: a training corner: Xiao Li shows a colleague (clearly different person, a woman in a pink cardigan who looks unfamiliar with computers) how to use the board on a simplified screen with only large simple buttons. A printed manual booklet with a flag icon (to suggest another language) lies on the desk. Ping-zai stands on the manual like a guide. Mood: friendly, low learning barrier for non-technical users.
No text, letters, numbers or logos anywhere.

## 第 5 格：核對與限制

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: Lao Chen and Xiao Li stand at the team monitor showing the board; Xiao Li hesitates with a finger above a card while Lao Chen holds a checklist and points at a card that looks outdated (a faded card with a small clock icon). A dotted line to a factory-system icon is cut with a scissors icon to suggest no automatic link to the production system. Ping-zai sits on the desk, holding a small pencil. Mood: status is updated by people, priorities need human judgment.
No text, letters, numbers or logos anywhere.

## 第 6 格：成果

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: the team meeting around a big wall monitor showing the board with cards spread across columns and several project cards with progress bars. Lao Chen, Xiao Li and two colleagues (clearly different people) discuss calmly, one pointing at a card of an upcoming task. Ping-zai stands on the table holding a small flag. Mood: transparent workload, smoother cooperation and faster decisions. No numbers.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 計畫團隊同時推動好幾個專案，工作多靠口頭交辦，誰負責什麼、進度如何都不清楚。 |
| 2 | 大家想到用看板的方式管理：每個專案和任務都做成卡片，放進不同階段的欄位。 |
| 3 | 任務卡片可指派負責人和備援人員，標上優先順序與截止日期，拖曳就能更新進度。 |
| 4 | 介面特別簡化，也準備了泰文使用手冊，不熟悉系統的同事也能快速上手。 |
| 5 | 看板還沒有和生產系統自動連動，進度和優先順序仍要靠人判斷、手動更新。 |
| 6 | 工作分配變得透明，大家能隨時掌握各專案的進度與完成度，跨人員協作更順暢。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 這個案例是團隊內部的 Kanban 工具，**運作時沒有用 AI**（AI 只協助設計簡化介面與製作泰文手冊），所以說明文字不寫「AI」。
- 限制是看板狀態要人工維護、尚未與生產系統連動，第 5 格刻意畫出這件事，不要畫成會自動更新。
- 卡片、欄位名稱都用色條與圖示，不要讓 ChatGPT 畫出可讀文字；優先順序用顏色表示即可。
- 泰文手冊只用一面旗子圖示暗示，不要畫出實際的泰文字。
- 案例若已有封面圖或截圖，漫畫放在「執行成果、產生價值」後面，不取代它們。

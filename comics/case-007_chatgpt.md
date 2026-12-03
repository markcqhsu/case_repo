# case-007 宏全半年報提醒系統：ChatGPT 手動製作用 prompt（瓶仔版）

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
Scene: a large meeting room during a presentation: a presenter, Xiao Li, stands at a projector screen showing abstract chart shapes, glancing nervously at his wrist watch. Around the table sit managers; Lao Chen at the head of the table taps his fingers while another clearly different person, a manager in a dark suit with a tie, looks at the clock on the wall. Ping-zai is not in this panel. Mood: tense, easy to run over time.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: a small office desk where Xiao Li and Lao Chen look at a laptop showing a big flip-clock style countdown made of abstract rounded cards. Ping-zai stands on the desk next to the laptop, pointing at the clock. Lao Chen smiles and nods. Mood: a bright idea, a big countdown clock for the meeting.
No text, letters, numbers or logos anywhere.

## 第 3 格：做法

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: a close view of a laptop screen: on the left a list of agenda bars with small clock icons, on the right a large flip clock. Xiao Li clicks one agenda bar and the flip clock jumps to the matching time. Ping-zai sits on the desk next to the keyboard, watching the clock flip. Mood: easy to use, one click to start.
No text, letters, numbers or logos anywhere.

## 第 4 格：功能亮點

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: the meeting room: the flip clock is shown on the large projector screen in fullscreen, a small bell icon with a sound wave appears beside it, and the presenter hears it and smiles. Lao Chen nods on the side of the table. Ping-zai sits on the table near the projector remote, with one hand raised like reminding. Mood: gentle reminder, the clock turns red and counts upward when overtime.
No text, letters, numbers or logos anywhere.

## 第 5 格：核對與限制

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: a meeting room preparation scene: Xiao Li and Lao Chen test the countdown before the meeting, with a laptop connected to a projector cable and a speaker on the table. Lao Chen holds a paper agenda with grey bars and compares it with the agenda on the laptop. Ping-zai sits on the table next to the speaker, looking thoughtful. Mood: careful, check agenda and sound before the meeting begins.
No text, letters, numbers or logos anywhere.

## 第 6 格：成果

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: the meeting room: the presentation proceeds calmly, a presenter finishes just as the clock shows the end, managers nod. Xiao Li smiles at the back of the room holding a laptop, Lao Chen applauds. Ping-zai stands on the table beside the projector, giving a thumbs-up. Mood: orderly and smooth meeting.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 半年報會議的報告人很多，每個人時間有限，講著講著就容易忘了時間、超時。 |
| 2 | 做一個倒數計時網站，用翻頁鐘的樣式顯示，讓大家一眼就看到剩多少時間。 |
| 3 | 議程表內建好，點一個項目就自動帶入時間，議程內容也能自己編輯。 |
| 4 | 快到時間會提醒，時間到再提醒一次，超時後改成正計時，全螢幕投影大家都看得到。 |
| 5 | 會議前要先確認議程時間與音效、投影都正常，避免現場出狀況。 |
| 6 | 會議進行更守時，報告人和主持人都更容易掌握節奏。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 本案例資料只有摘要、功能與工具，沒有問題背景與量化成果，所以第 1 格痛點與第 6 格成果只做保守的情境推演，成果不放數字。
- 本工具運作時沒有使用 AI，Claude 只用於協助開發，caption 不提 AI。
- 案例沒有寫明「限制與注意事項」，第 5 格以會前測試議程、音效與投影作為合理的人工確認，請依需要調整。
- 時鐘與議程只用圖形表示，請避免 ChatGPT 畫出可讀數字或文字。
- 部署於 Vercel 與案例細節沒有畫入圖中。

# case-038 THC LINE Insight：LINE 群組訊息 AI 分析平台：ChatGPT 手動製作用 prompt（瓶仔版）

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
Scene: a factory control room and a sales office split in two halves, both people looking at phones full of overlapping chat bubbles. Xiao Li scrolls through an endless chat on his phone looking for an earlier report about a machine breakdown, while Lao Chen at a desk with a stack of paper and a laptop spreadsheet tries to count how many times it happened. Small Thai-style and English speech-bubble icons mix in a corner (no readable text). Ping-zai is not in this panel. Mood: reports are buried in chat history, hard to search and count.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: a factory floor corner: an operator (clearly different person, a man in a light blue work shirt and a cap) reports a machine problem on his phone in a group chat just like always. A small friendly robot-like account icon (a plain chat-bubble with a sparkle, not a character) joins the group on the phone. Xiao Li smiles. Ping-zai stands on a workbench pointing at the phone. Mood: nobody changes their habit, the account just listens in.
No text, letters, numbers or logos anywhere.

## 第 3 格：AI 萃取

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: a diagram-like illustration in a server and desk setting: chat bubbles float into a funnel; an AI icon (a sparkle brain-like chip) turns them into neat cards of different shapes: a warning triangle card for an event, a box card for a production batch, a project flag card. Xiao Li watches on a laptop. Ping-zai sits near the funnel holding a sorting tray. Mood: messy talk becomes structured records. No readable text.
No text, letters, numbers or logos anywhere.

## 第 4 格：儀表板

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: a big wall dashboard showing a bar chart of equipment breakdown ranking, a Pareto chart with a curve, a timeline strip with colored segments, and a translated message card with a language-swap icon from a foreign language to Chinese. Lao Chen taps a card that opens the original chat bubble beside it. Xiao Li gives a thumbs-up. Ping-zai stands on the table pointing at the chart. Mood: from scrolling chat to looking at a dashboard, traceable to original messages. No numbers.
No text, letters, numbers or logos anywhere.

## 第 5 格：核對與限制

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: an admin desk: Lao Chen reviews a review queue on a laptop where a few cards have an amber low-confidence badge and an edit pencil icon; he corrects one card. A lock icon with a group icon shows access by category, and a calendar with a dashed line before a start point shows that older messages before joining are not included. Ping-zai sits on the desk holding a small magnifying glass. Xiao Li watches. Mood: AI results with low confidence get human review, short vague reports can be misjudged, permissions are controlled.
No text, letters, numbers or logos anywhere.

## 第 6 格：成果

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: a bright office: several people from different units (Xiao Li, Lao Chen, and two colleagues, clearly different people: a woman in a green plant uniform and a man in a white shirt with a tie) each hold phones in a group chat as usual, while a dashboard on the wall shows accumulated colored charts. A daily summary notification icon pops on Lao Chen's phone. Ping-zai stands on the table holding a small flag. Mood: keep the same habit, data accumulates automatically. No numbers.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 設備異常、生產批次和專案進度都在 LINE 群組裡回報，訊息一多就被洗掉，想統計只能往回翻。 |
| 2 | 現場照舊在 LINE 群組回報，只要讓官方帳號加入群組，自動收下每一則訊息。 |
| 3 | AI 依群組類型，把口語回報整理成異常事件、生產批次、專案進度等結構化資料。 |
| 4 | 管理者改看儀表板，能看到排行、趨勢和時間軸；泰文、英文訊息也自動翻成中文，還能回看原始對話。 |
| 5 | AI 沒把握的判斷會進入人工審核，回報太簡略也可能判錯；加入前的舊訊息不會被分析。 |
| 6 | 同仁照原本方式回報，資料自動累積成可查詢的紀錄，管理者每天也會收到摘要推播。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 這個平台**運作時有用 AI**（Claude 依模板萃取、翻譯、摘要），所以 caption 可以寫「AI」。
- 限制：AI 判斷可能出錯、低信心要人工審核、只分析官方帳號加入後的訊息、群組訊息屬敏感資訊要控權限，第 5 格刻意畫出，不要畫成 AI 全自動且永遠正確。
- LINE 群組畫面只用抽象聊天泡泡，不要出現可讀文字、真實姓名、機台編號或實際數字；不要畫出 LINE 的商標。
- 官方帳號只用泡泡加星星的圖示表示，不要畫成另一個吉祥物，以免和瓶仔混淆。
- 案例若已有封面圖或截圖，漫畫放在「執行成果、產生價值」後面，不取代它們。

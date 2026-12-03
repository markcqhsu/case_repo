# case-051 運用 AI 製作環安衛與心理諮詢宣導資料：ChatGPT 手動製作用 prompt（瓶仔版）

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
Scene: a beverage factory break room and safety notice board next to a bottling line with forklifts parked in the background. Xiao Li stands in front of a cluttered notice board with old, faded and overlapping paper notices (only grey bars and scribbles, no readable text), holding a stack of mismatched posters, looking tired. Lao Chen frowns at the messy board with arms crossed. A worker in a different uniform (clearly a different person, orange vest and cap) squints at a notice, confused. Ping-zai is not in this panel. Mood: slow to make, hard to update, hard for everyone to understand.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: an office meeting table with a laptop, a cup of tea and a folder of approved documents with a stamp-like check icon. Xiao Li sits at the laptop where a chat-style assistant window shows a friendly draft with grey text bars and a small picture thumbnail. Lao Chen points at the folder of approved documents, indicating that only approved material goes in. Ping-zai sits on the table next to the laptop like a guide, giving a thumbs-up. Mood: a good idea, start from approved materials and let the AI draft.
No text, letters, numbers or logos anywhere.

## 第 3 格：做法

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: the same office, a large monitor splits into several output cards side by side: a short briefing note, a picture card, a poster layout and a translated version marked with small color blocks (no real flags, no text). Xiao Li drags one theme into the cards with a mouse and looks delighted. Ping-zai stands on the desk pointing at the row of cards. Lao Chen watches with a smile. Mood: one topic becomes many formats quickly.
No text, letters, numbers or logos anywhere.

## 第 4 格：審核

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: a review room with a long table. A safety officer (clearly a different person, white shirt and a hard hat on the table), a nurse (clearly a different person, light blue uniform) and an HR staff member (clearly a different person, beige cardigan) each hold a printed draft card and a pen, ticking small check boxes drawn as abstract squares. Xiao Li stands by and notes down their comments. Ping-zai sits at the table edge holding a tiny clipboard. Lao Chen nods. Mood: careful professional review before anything is published.
No text, letters, numbers or logos anywhere.

## 第 5 格：核對與限制

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: Xiao Li holds a smartphone toward a printed poster that has a plain square QR-style pattern and grey bars; a small green check mark appears above the phone after a test. Next to him a locked folder icon on a computer stands for private data kept out, and a small crossed-out icon of a person file shows that personal data is never fed into the tool. Lao Chen watches the test carefully. Ping-zai stands next to the phone holding a small check mark sign. Mood: test the QR link and protect privacy, careful not hasty.
No text, letters, numbers or logos anywhere.

## 第 6 格：成果

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: a bright break room with a freshly updated notice board: neat posters with colorful picture cards and a calm support-service corner with a QR-style square, no readable text. Several employees of different appearance (clearly different people, one in a teal uniform, one in an orange vest) look at the board and seem relaxed. Xiao Li pins the last card. Lao Chen and Ping-zai stand together and watch. Mood: clear, friendly information, still a plan awaiting real results; no numbers.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 宣導海報一做就要來回協調很久，內容更新慢，現場員工也不一定看得懂。 |
| 2 | 想法是只拿公司核准的資料交給 AI，先產出文案和圖像的初稿。 |
| 3 | 同一個主題，可以轉成班前會短文、圖卡、海報和多語版本。 |
| 4 | 環安衛、職護與人資逐項審核內容，多語版本也要由合格人員複核。 |
| 5 | QR Code 發布前要實際測試，並且不輸入個人健康或諮詢資料。 |
| 6 | 宣導資料更清楚好懂，但目前是應用規劃，實際成效還要導入後驗證。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 這個案例是「應用規劃」，導入與成效待驗證，所以漫畫第 6 格只畫宣導環境變清楚，不暗示成效數字。
- 案例的 AI 用在草稿與初稿圖像，重點是審核與隱私：第 4、5 格刻意畫審核與 QR 測試，不要畫成 AI 一鍵發布。
- 海報、板子、QR Code 一律用抽象圖樣與灰色色條，ChatGPT 容易自己加文字，請提醒它不要出現任何文字。
- 不畫任何個人健康紀錄或諮詢內容；心理支持角落只畫成溫和的空間，不要畫出員工求助的情緒畫面。
- 漫畫會放在「執行成果、產生價值」後面，不取代案例原有的圖片。

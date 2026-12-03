# case-009 AI 影片製作：多國語言旁白與字幕自動化：ChatGPT 手動製作用 prompt（瓶仔版）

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
Scene: a small recording room of a safety training center: Xiao Li sits in front of a microphone with a pop filter, headphones on, tired, with a long script printed with grey lines. Behind glass, a clearly different person, a translator in a beige sweater with glasses, looks puzzled holding a notebook. Lao Chen checks a wall calendar worriedly. Ping-zai is not in this panel. Mood: slow recording, translation hard to schedule.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: an office desk where Xiao Li holds a script while a laptop displays a timeline of video clips with sound-wave shapes. Lao Chen looks at the laptop curiously. Ping-zai stands on the desk next to the laptop, pointing at the sound wave. Mood: a new idea, let AI read the script aloud.
No text, letters, numbers or logos anywhere.

## 第 3 格：做法

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: a monitor with a video editing timeline: three parallel strips, a voice wave, a subtitle strip and a slide picture. Xiao Li clicks a generate button icon and sound waves flow into the voice strip. Ping-zai sits on the desk beside the keyboard, listening closely with a hand to its ear. Mood: efficient, the first draft appears quickly.
No text, letters, numbers or logos anywhere.

## 第 4 格：功能亮點

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: a monitor showing the same video in several versions side by side, each with a small flag-colored badge in a corner, and a globe icon in the middle. Xiao Li points at the badges. A clearly different person, a worker from another country with darker skin and a yellow safety helmet, watches a version on a tablet with a smile. Ping-zai stands beside the tablet, waving. Mood: multilingual, easy to reach more sites.
No text, letters, numbers or logos anywhere.

## 第 5 格：核對與限制

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: a review room where Xiao Li and the translator from the first panel, now relaxed, sit in front of a monitor with subtitle strips, with a checklist board with empty tick boxes and icons of a book and a safety helmet on the table. A clearly different person, a local-language staff member in a red polo, points at a subtitle strip. Ping-zai sits on the table next to the checklist board, looking thoughtful. Mood: careful human proofreading.
No text, letters, numbers or logos anywhere.

## 第 6 格：成果

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: a training room where workers in safety helmets watch the video on a projector, nodding; Xiao Li stands at the side with a laptop, Lao Chen applauds. A small calendar icon with a short check mark shows less time. Ping-zai stands on a chair at the front, waving to the audience. Mood: proud, faster production and updates.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 教育訓練影片要真人錄旁白、聽打字幕，還要找翻譯，一支影片光錄製就至少兩天以上。 |
| 2 | 改用 AI 生成旁白語音，並用 ChatGPT 和 Codex 整理逐字稿、串接製作流程。 |
| 3 | 準備好腳本與畫面後，AI 生成旁白、自動產生字幕，初版影片當天就能完成。 |
| 4 | 同一支影片可以快速輸出多國語言的旁白與字幕，不必每個語言重錄一次。 |
| 5 | AI 的旁白和字幕仍要人工校對，多國語言版本建議請熟悉當地語言的人複核。 |
| 6 | 製作時間明顯縮短，內容更新更快，跨廠區、跨語言的宣導也更有效率。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 本案例運作時有使用 AI 生成旁白與字幕，因此 ai_in_operation 為 true。
- 第 5 格呈現案例限制：旁白與字幕仍需人工校對，多國語言版本需熟悉當地語言者複核。
- 案例有寫 40 分鐘印尼語影片等具體數字，但漫畫 caption 不放數字，只以日曆圖示暗示時間縮短。
- 影片時間軸與字幕請只用色條與波形，避免出現可讀文字。
- 不同國籍的員工請用服裝與膚色區分即可，避免刻板印象與具體國旗圖案。

# case-011 AI 職安衛教育訓練教材製作：ChatGPT 手動製作用 prompt（瓶仔版）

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
Scene: a safety and health training room in a factory office. A projector wall shows a dense, grey, text-heavy slide made only of tiny grey lines (no readable writing). Several coworkers in work clothes, clearly different people from the main cast (one yawning, one resting his chin on his hand, one looking at a phone), sit at a long table. Xiao Li stands at the front holding a thick binder of regulation pages, looking worried. Lao Chen sits at the back with arms crossed. Ping-zai is not in this panel. Mood: boring, heavy text, nobody absorbing the safety rules.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: an office desk with a laptop. Xiao Li types a request in a chat window shown only as abstract bubbles and grey bars, with a pile of regulation pages beside the laptop. Ping-zai sits on the desk next to the laptop, waving one arm at the screen like a friendly guide. Lao Chen leans in from the side and points at the pile of pages with a curious look. Mood: a spark of an idea, ask GPT to reorganize the key points.
No text, letters, numbers or logos anywhere.

## 第 3 格：做法

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: a bright office where the laptop screen shows a colorful safety poster being generated: abstract icons only, such as a car, a motorcycle, a sun with heat waves, a rain cloud, a person on a ladder, a chemical bottle with a warning triangle, each with grey bars. Xiao Li watches the poster appear with delight. Ping-zai stands on the desk holding a small paper poster like a showcase. Lao Chen smiles beside them. Mood: text turning into pictures, excited.
No text, letters, numbers or logos anywhere.

## 第 4 格：做法（續）

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: a factory work area. Xiao Li holds up a phone to take a photo of a machine area with a rotating part and a stack of boxes. Next to it, the laptop shows the same photo with red circles and arrows marking risk spots, and a second image of an improved, tidier version with a guard fitted, all drawn only as abstract shapes and grey bars. Ping-zai stands on a nearby crate pointing at the red circles. Lao Chen studies the before and after pictures. Mood: curious, practical, risk spots found.
No text, letters, numbers or logos anywhere.

## 第 5 格：核對與限制

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: a meeting room table. A safety and health specialist, clearly a different person with a green safety vest and glasses, carefully reviews a printed poster with a pen, checking beside an open regulation book with abstract page lines. Xiao Li waits nearby holding the laptop. Ping-zai sits on the table beside the poster with a small checkmark-shaped sign made only of a tick shape. Lao Chen nods slowly with a serious expression. Mood: careful review before anything is released.
No text, letters, numbers or logos anywhere.

## 第 6 格：成果

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: a training room again, now with a colorful poster wall of abstract safety icons (car, sun, ladder, chemical bottle, rotating gear) on the projector and on the walls. The same coworkers from the first panel now sit upright, looking at the posters with interest, one pointing and smiling. Xiao Li presents happily at the front. Ping-zai stands on the table cheering with raised arms. Lao Chen gives a thumbs up from the back. Mood: lively, easier to understand, willing to learn.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 職安衛教育訓練教材多半是大量文字，內容枯燥，同仁不容易吸收。 |
| 2 | 小李把法規與安全知識交給 GPT，請它先整理重點、換成簡單易懂的說法。 |
| 3 | GPT 把文字內容做成圖文並茂的宣導海報，像防禦駕駛、預防中暑、高空墜落等主題。 |
| 4 | 依現場照片標註風險位置，並產生改善前後的模擬對比圖。 |
| 5 | 產出的圖像與說明，要由職安衛專業人員確認符合法規與現場，才能正式對外宣導。 |
| 6 | 圖像化的教材更直觀，職安衛中心也能自己快速做出宣導教材。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 這個案例的核心是用 GPT 協助整理教材與產生海報，AI 在製作教材時使用，所以說明文字可以提到 GPT。
- 案例的限制是 AI 產生的圖像與說明必須由職安衛專業人員確認，第 5 格刻意畫出複核過程，不要畫成『一鍵完成就能發佈』。
- 案例沒有提供量化效益，成果只寫『更直觀、更容易理解』，不要畫出分數或比例。
- ChatGPT 容易在海報裡畫出亂碼文字，請提醒它所有海報只用圖示與灰色色條，不要有文字。
- 案例若已有封面圖或海報截圖，漫畫放在『執行成果、產生價值』後面，不取代它們。

# case-022 AI 影片製作：鷹架組裝教學與使用安全：ChatGPT 手動製作用 prompt（瓶仔版）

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
Scene: a factory training room where Xiao Li and a few workers in helmets sit looking at a wall display filled with dense grey text lines and small plain diagrams of a scaffold, looking bored and sleepy; one worker is yawning. Lao Chen stands at the front frowning at the lack of attention. Only grey bars on the display, no readable text. Ping-zai is not in this panel. Mood: dull, wordy safety lesson that nobody remembers.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: Lao Chen and Xiao Li at a desk with a laptop; above the laptop a thought cloud shows a plain scaffold diagram turning into a small movie-clip icon with a play button. Ping-zai sits on the desk, excitedly pointing at the cloud. Xiao Li holds a printed scaffold manual that is turning into floating picture frames. Mood: an idea, turn the written rules into a short video with AI instead of filming real people.
No text, letters, numbers or logos anywhere.

## 第 3 格：做法

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: Xiao Li at a computer working with an AI image-generation tool shown as abstract panels: a row of generated scene frames showing workers in helmets assembling a metal scaffold step by step, plus a small animated character figure and a microphone icon for narration. Ping-zai stands on the desk beside the monitor, giving a thumbs-up. Mood: creative, the scaffold assembly steps being generated as pictures.
No text, letters, numbers or logos anywhere.

## 第 4 格：做法續

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: Xiao Li at a video-editing timeline on a monitor with colored clip blocks, a subtitle track of grey bars and small highlight stars marking key safety points; a small icon of a weight scale with a limit marker shows the load-limit scene. Ping-zai sits on the keyboard desk pointing at a highlight star. Lao Chen looks over Xiao Li's shoulder. Mood: polishing, adding subtitles and key points.
No text, letters, numbers or logos anywhere.

## 第 5 格：核對與限制

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: Lao Chen and a safety officer (a clearly different person in a yellow safety vest and white helmet) sit at a desk watching the draft video on a laptop while holding the real scaffold safety rule sheet and checking each scene with small check icons; one scene is marked with a small question-mark icon to be corrected. A small padlock icon floats beside a restricted-area photo icon. Ping-zai sits on the desk holding a tiny checklist. Mood: careful human verification before release.
No text, letters, numbers or logos anywhere.

## 第 6 格：成果

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: a bright factory break area where Xiao Li, Lao Chen and several workers in helmets watch a scaffold teaching video on a big wall screen and on a phone; the video shows a clean assembly sequence with a small play icon. Workers look engaged and nod. A small video-platform play icon floats at the corner. Ping-zai stands on the table holding a small flag. Mood: engaged learners, videos can be watched anytime.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 鷹架規範圖文條文又多又枯燥，大家看完沒有留下印象。 |
| 2 | 想到可以用 AI 把靜態圖文做成動態影片，不必再找人演出拍攝。 |
| 3 | 以 AI 生成實際鷹架組裝的畫面，並配上動畫角色與旁白。 |
| 4 | 再剪輯加上字幕和重點，把重量限制等使用安全情境演示出來。 |
| 5 | AI 做出的畫面與旁白要人工確認符合真實安全規範，敏感區域也要控管。 |
| 6 | 兩支教學影片完成並上傳平台，同仁隨時能看，安全宣導更有感。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 這個案例的核心就是用 AI 生成影片素材，所以 ai_in_operation 設為 true，說明文字可以提 AI。
- ChatGPT 容易把鷹架結構畫錯（立柱、橫桿、斜撐的連接）；請提醒它以一般工地常見的金屬鷹架為準，不要出現真實廠區識別。
- 畫面中的字幕、標語一律用灰色色條，不要出現文字。
- 限制是 AI 生成的內容需人工確認、敏感區域要控管，第 5 格就畫這點。
- 案例的觀看率提升沒有具體數字，漫畫不暗示數字。

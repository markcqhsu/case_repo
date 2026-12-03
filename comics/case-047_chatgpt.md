# case-047 AI 堆高機追蹤安全研發：ChatGPT 手動製作用 prompt（瓶仔版）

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
Scene: a security monitor room next to a warehouse. Xiao Li sits in front of a wall of surveillance monitors showing grids of small camera views (grey blocks and tiny stick figures), rubbing his tired eyes while rewinding footage, with a clock icon above. A forklift drives in one of the camera views. Ping-zai is not in this panel. Mood: watching hours of footage by eye is exhausting.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: Xiao Li and Lao Chen stand in front of a monitor showing a warehouse camera view where a rectangle frame tracks a walking person (abstract frame and dot only). Ping-zai stands on the desk pointing at the frame with curious eyes. A lightbulb icon floats above. Mood: could the existing cameras start watching for us.
No text, letters, numbers or logos anywhere.

## 第 3 格：做法

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: a camera view on a large monitor of a warehouse aisle: a walking worker with a frame and a small trail line showing tracking; a second worker wearing a safety helmet with a small helmet icon marker. Xiao Li operates a laptop that runs tests, with a notebook of test records beside it. Ping-zai sits on the desk holding a small camera prop. Mood: testing person detection and tracking step by step.
No text, letters, numbers or logos anywhere.

## 第 4 格：測試紀錄

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: a table with two columns of recorded test cases shown as green check-mark cards and red cross cards, and a monitor showing a worker clearly wearing a helmet but marked with a red warning frame by mistake (abstract). Xiao Li scratches his head, Lao Chen leans in with a frown. Ping-zai points at the red warning frame with a puzzled face. Mood: honest testing, success and failure both recorded.
No text, letters, numbers or logos anywhere.

## 第 5 格：核對與限制

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: a warehouse aisle in daylight, where a safety officer (clearly a different person, in a navy vest with glasses) walks with Xiao Li to check camera angles, a shelf blocking the view and glare from a window, with small icons for angle, obstruction and light beside the camera. Physical barriers and floor lines separate forklift and pedestrian paths. Ping-zai sits on a pallet holding a magnifying glass. Mood: AI can misjudge, physical safety measures still needed.
No text, letters, numbers or logos anywhere.

## 第 6 格：成果

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: a meeting room where Xiao Li, Lao Chen and the safety officer (clearly a different person, navy vest, glasses) look at a roadmap board with simple icons: person detection (done), helmet check (in progress), event report (planned). Ping-zai stands in front holding a small flag. Mood: early research stage, steady progress, still fixing problems.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 監視器多半只拿來事後回放，職安人員得靠人工看大量影像，確認堆高機作業安不安全。 |
| 2 | 能不能讓既有監視器加上 AI 影像辨識，主動協助辨識作業風險？ |
| 3 | 研發團隊用實際監視器畫面，逐步測試人員辨識、走動追蹤和安全帽判定。 |
| 4 | 測試中也出現實際有戴安全帽卻被判成沒戴的誤判，成功與失敗結果都記錄下來。 |
| 5 | 角度、遮蔽和光線都會影響辨識，AI 可能誤判；人車分流等措施仍不可少。 |
| 6 | 目前仍在研發階段，完成人員行走辨識測試，安全帽判定仍待修正，後續再規劃事件紀錄。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 這是「研發中」案例，不是已上線系統；第 6 格用路線圖呈現進度，不要畫成已完成或已用於正式管理。
- 案例明確寫到安全帽誤判、程式仍有 bug，第 4 格刻意畫出，不要隱藏這個限制。
- 影像涉及隱私，圖中人物用簡化樣貌，不要放真實人臉或公司識別；監視器畫面只用灰色方塊與框線。
- ChatGPT 容易把堆高機畫錯外觀，請檢查；案例若有截圖，漫畫放在「執行成果、產生價值」後面。

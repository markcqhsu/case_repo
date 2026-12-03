# case-063 紙本單據線上取號系統：ChatGPT 手動製作用 prompt（瓶仔版）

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
Scene: a general affairs office with a whiteboard on the wall covered in scribbled number-like marks and tally strokes (no readable writing). Xiao Li, in a teal work uniform and white safety helmet, stands in front of the whiteboard holding a paper payment form, scratching his head, while two other staff (clearly different people: one in a grey suit holding a suitcase, one in a navy polo) queue behind him looking puzzled. A few paper forms with crossed-out marks lie on a desk. Ping-zai is not in this panel. Mood: confusing, easy to duplicate or skip numbers, nothing recorded.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: an office desk. Lao Chen, grey hair, round glasses, dark blue jacket, sits at a laptop and points at a clean web page showing four big colored buttons, each with a different simple document icon (payment, advance, expense proof, purchase request) and no readable text. Xiao Li stands beside him, interested. Ping-zai stands on the desk next to the laptop, pointing at the buttons. Mood: a simple idea, one website issues the numbers.
No text, letters, numbers or logos anywhere.

## 第 3 格：做法

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: Xiao Li at his desk, away from the general affairs office, clicks one of the big document-type buttons on his laptop; a big round get-number button glows and a single ticket-like card slides out with grey bars and a small icon. A paper form with a blank number box sits beside the keyboard. Ping-zai sits on the desk pointing at the ticket card. Mood: one click, unique number, no walking over.
No text, letters, numbers or logos anywhere.

## 第 4 格：記錄

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: a cloud icon above the laptop with a counter/key-box icon inside, and a dotted line leading down to a database page icon with rows of grey bars, a small person icon and a calendar icon on each row, plus a little circular-arrow retry icon. Xiao Li fills the number into a paper form with a pen. Ping-zai stands on the desk next to the laptop holding a tiny notebook prop. Mood: every number is recorded with who and when, automatically backed up.
No text, letters, numbers or logos anywhere.

## 第 5 格：核對與限制

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: Xiao Li at his desk holds the paper form with a pen, signing it by hand, while a small hourglass icon floats above the laptop showing the number takes a few seconds to arrive. Lao Chen stands behind pointing at an empty lock-shaped placeholder icon by the website window, meaning login is not set up yet. A paper approval folder sits at the corner of the desk. Ping-zai sits on the desk, tapping the hourglass. Mood: honest limits, forms still filled by hand, a few seconds wait, no login yet.
No text, letters, numbers or logos anywhere.

## 第 6 格：成果

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: a bright office during the day. Several staff (clearly different people: Xiao Li, a woman in a navy polo, a man in a grey suit with a suitcase) each use laptops or phones to get numbers, while the whiteboard in the background is empty and clean. Lao Chen smiles near the door giving a thumbs-up. Ping-zai stands on the front desk holding a small flag. Mood: calm and satisfied, in use since launch, no numbers shown.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 紙本單據的編號要跑去總務部白板登記，出差或新進同仁常搞混，還會自己亂編。 |
| 2 | 財務主管想到：做一個線上取號網站，由系統統一發號。 |
| 3 | 選好單據類型、點一下，就拿到不重複的號碼，不必再跑到總務部。 |
| 4 | 系統自動記下是誰、哪天取的號，並同步到雲端資料庫備份，出錯時能追查。 |
| 5 | 系統只負責發號，表單仍要人工填寫與簽核；取號要等幾秒，也還沒有登入驗證。 |
| 6 | 2026 年 5 月上線至今，同仁點一下就能取號，每個號碼都能追溯到人和日期。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 這個網站運作時沒有用 AI（Claude 只用在協助開發與部署），所以說明文字不寫「AI」，瓶仔只是導覽吉祥物。
- 案例限制：取號要等數秒、系統只發號不處理簽核、尚未設登入驗證。這些要在第 5 格表現出來，不要畫成完美無缺。
- 白板、單據、號碼一律不要畫出可讀的文字或數字，只用色塊與灰色色條。
- 成果只寫到「各部門反饋大致良好」與可追溯，沒有量化效益，所以不畫節省時間的數字。
- 案例若已有封面圖或截圖，漫畫放在「執行成果、產生價值」後面，不取代它們。

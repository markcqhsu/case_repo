# case-021 宏全國際集團建廠專案資料庫：ChatGPT 手動製作用 prompt（瓶仔版）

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
Scene: an office meeting room table covered with stacks of printed change reports, loose inspection photos and printed pages spread everywhere. Xiao Li, a young employee, searches through the piles with a puzzled look while Lao Chen points at two different piles, worried the sheets from two different plants are being mixed up. Only scribbles and grey bars on the papers, no readable writing. Ping-zai is not in this panel. Mood: scattered paperwork, confusion about which plant the data belongs to.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: Xiao Li at a desk in the office gathers the reports, photos and short video clips into one organized stack and scans them with a document scanner next to a computer. Ping-zai sits on the desk beside the scanner, pointing at a simple folder-tree icon on the monitor that is split into two colored branches, one blue and one orange. Lao Chen stands behind them with his arms crossed, nodding. Mood: a spark of an idea, put everything in one knowledge base while keeping the original evidence.
No text, letters, numbers or logos anywhere.

## 第 3 格：做法

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: a close view of a laptop showing a login page as abstract icons: a lock icon and two empty input boxes, then a plant-selection page with two big buttons in different colors representing two different plants. Xiao Li taps one button. Ping-zai stands on the desk next to the laptop, holding up a small key prop with a proud expression. Lao Chen watches from the side. Mood: only logged-in people get in, and each plant is kept separate.
No text, letters, numbers or logos anywhere.

## 第 4 格：功能亮點

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: a large monitor shows a ledger-like table made of colored category tabs, grey bars and a small bar chart of amounts (no numbers), next to a photo viewer window with a big photo, small thumbnails below and left and right arrow icons. Xiao Li browses with the arrows on the keyboard while a new colleague, clearly a different person with short black hair and a light blue shirt, leans in to learn why changes were made. Ping-zai stands on the desk pointing at a design-guideline card with a lightbulb icon. Mood: easy searching, new people understand quickly.
No text, letters, numbers or logos anywhere.

## 第 5 格：核對與限制

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: Lao Chen and Xiao Li stand together at a desk comparing the website on a laptop against a thick approved report binder and a printed latest site-record sheet, each item marked with a small check icon or a small refresh icon. A small padlock icon floats beside a folder of photos to show that sensitive files are handled carefully. Ping-zai holds a small magnifying glass over the binder. Mood: careful verification, the website needs regular updating and the approved report is the final authority.
No text, letters, numbers or logos anywhere.

## 第 6 格：成果

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: a bright office where Xiao Li, Lao Chen and a sales colleague (a clearly different person in a gray blazer with a lanyard) gather around a wall display showing the plant database with tabs, a photo gallery and a small bar chart (no numbers). The sales colleague points at the screen while explaining to a visiting client, clearly a different person in a beige suit. Ping-zai stands on the table holding a small flag. Mood: confident cross-department explanation, the site is live and in use.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 建廠追加減報告、驗收文字和現場照片散落各處，不同廠區的資料還容易混在一起。 |
| 2 | 把報告、照片與影片集中整理成一個資料庫，原始佐證都保留下來。 |
| 3 | 要先登入、再選廠區，兩個廠的資料分開，不會混算。 |
| 4 | 可依工程分類與金額查變更，照片影片同一視窗切換，新進同仁也看得懂。 |
| 5 | 金額、狀態與驗收結果仍以核准報告和現場最新紀錄為準，網站要定期更新。 |
| 6 | 網站已正式上線，業務和客戶都能用有佐證的資料說清楚工程決策。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 這個網站運作時只是資料庫與瀏覽功能；AI 只用在協助閱讀報告、整理分類與調整文案，所以 ai_in_operation 設為 false，說明文字不寫「AI」。
- 案例資料為內部工程報告，照片、報告、金額一律畫成灰色色條與抽象圖示，不要出現實際文字、數字、廠名或金額。
- 兩個廠區要用不同顏色區分（例如藍與橘），ChatGPT 容易把兩個廠區畫成同一種，請檢查。
- 限制是金額與驗收結果須以核准報告為準，且影音檔需遵守資訊安全規範，所以第 5 格強調核對與保密。
- 本案例若已有封面圖或截圖，漫畫放在「執行成果、產生價值」後面，不取代它們。

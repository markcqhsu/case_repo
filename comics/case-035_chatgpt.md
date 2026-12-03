# case-035 跨國員工績效自評與多階主管評核 Web App：ChatGPT 手動製作用 prompt（瓶仔版）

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
Scene: an HR office in a Southeast Asian factory site, with a world map on the wall and pins in several countries. Xiao Li sits among stacks of paper evaluation forms and a spreadsheet with mismatched weights, trying to match each person's different KPI items by hand. A colleague (clearly different person, a woman in a purple polo with a nametag showing only a grey bar) looks over with a puzzled face. Ping-zai is not in this panel. Mood: every employee has different KPIs and reviewers, hard to manage with a generic form.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: same office. Lao Chen points at a laptop showing a spreadsheet icon connected by arrows to a web page icon, while Xiao Li nods. A small badge-and-key icon floats near, suggesting login by ID and PIN. Ping-zai sits on the desk watching with wide eyes. Mood: use the spreadsheet as a database and build a web page on top, no extra software cost.
No text, letters, numbers or logos anywhere.

## 第 3 格：自評

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: a factory break room: a production operator (clearly different person, a man in a light blue work shirt and a cap) holds a phone and logs in with an ID badge icon and a numeric keypad icon. The phone shows a two-page form: a list of KPI rows with sliders and weight bars, and a second page with a teamwork section. A small language switch icon with a globe sits in the corner. Ping-zai stands on the table beside the phone, pointing at the form. Mood: simple self-evaluation, in his own language.
No text, letters, numbers or logos anywhere.

## 第 4 格：多階評核

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: a row of three reviewers at three desks connected by arrows like a relay: the first reviewer is a woman manager in a green blazer, the second is a man in a white shirt with glasses, the third is Lao Chen. Each desk has a small tablet with a checkmark icon; the next desk's tablet is dimmed until the previous one is done. Ping-zai stands by the arrows like a guide holding a baton. Mood: reviewers evaluate in order, later ones can see the earlier comments.
No text, letters, numbers or logos anywhere.

## 第 5 格：核對與限制

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: Xiao Li at the laptop carefully checks a settings sheet while Lao Chen holds a checklist; icons show a padlock with a key (PIN is only light security), a calendar clock for quota limits, a weight bar that must reach full length, and a button with a loop arrow to redeploy after code changes. Ping-zai sits on the desk, holding a tiny padlock. Mood: needs setup checks, access limited to administrators, language wording reviewed by native speakers.
No text, letters, numbers or logos anywhere.

## 第 6 格：成果

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: a bright meeting room with a world map on the wall; Xiao Li, Lao Chen and two HR colleagues (clearly different people, one woman in a purple polo and one man in a teal shirt) look at a laptop showing a neat results dashboard with bars and a check mark. Ping-zai stands on the table holding a small flag. Mood: a low-cost evaluation process that was tested and works, still being finalized. No numbers.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 各國廠區每位員工的 KPI 與評核主管都不同，用一般表單很難處理，也不是人人都有公司帳號。 |
| 2 | 想法是用 Google Sheets 當資料庫、做成網頁，員工憑工號和 PIN 就能登入，不必買額外軟體。 |
| 3 | 員工用工號和 PIN 登入，在手機上分兩頁完成自評，介面支援多種語言。 |
| 4 | 主管 1 到 3 依序評核，後面的主管可以看到員工自評與前面主管的分數與評語。 |
| 5 | 上線前要檢查權重合計、權限與部署，PIN 只是輕量登入，各國用語也要請當地人複核。 |
| 6 | 在不採購付費 HR 系統的情況下，完成可操作的測試版本，持續進行多語言與正式上線驗證。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 這個案例的考核系統**運作時沒有用 AI**（AI 只用在協助開發程式、翻譯與文件），所以說明文字不寫「AI」。
- 案例目前是「可操作測試版本」，還在進行驗證，第 6 格不要畫成已全面上線。
- 考核資料屬個人敏感資料，漫畫裡不要出現真實姓名、分數、國家名稱或公司名稱；表單全用色條與圖示。
- 第 4 格的三位主管要請 ChatGPT 畫成明顯不同的三個人，並與小李、老陳區分開。
- 案例若已有封面圖或截圖，漫畫放在「執行成果、產生價值」後面，不取代它們。

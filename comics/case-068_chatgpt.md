# case-068 OEM 客戶生產排程與棧板分配系統：ChatGPT 手動製作用 prompt（瓶仔版）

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
Scene: a sales office of a beverage contract manufacturer. A salesperson (clearly a different person, a woman with short black hair in a light-blue shirt) is surrounded by emails and printed production schedules with colored bars, a phone to her ear and a laptop with a spreadsheet open; sheets with crossed-out marks lie around. Xiao Li, in a teal work uniform and white safety helmet, passes her another sheet from the planning department. Ping-zai is not in this panel. Mood: back-and-forth emails and calls to confirm pallet-sheet allocations, easy to use an old version.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: a small meeting room. Lao Chen, grey hair, round glasses, dark blue jacket, points at a laptop showing a web page with three role icons (an administrator, a salesperson, a customer) connected by arrows in a loop. Xiao Li and the salesperson in a light-blue shirt watch. Ping-zai stands on the table next to the laptop, pointing at the loop. Mood: move the whole process online, each role sees only what it should.
No text, letters, numbers or logos anywhere.

## 第 3 格：排程匯入

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: the salesperson in a light-blue shirt at a laptop: on one side a planning-department spreadsheet icon with rows in several colors (rows from other customers faded grey), an arrow leads to a Gantt-chart view of production lines with colored batch bars and a few grey downtime blocks, and a preview panel with green, yellow and red change marks. Ping-zai sits on the laptop edge, holding a tiny checkmark sign. Mood: upload the schedule, preview the differences before importing.
No text, letters, numbers or logos anywhere.

## 第 4 格：客戶分配

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: a customer representative (clearly a different person: a man in a beige jacket) at his own laptop, on which each batch row has a pallet-sheet type selector and quantity bars that fill up to a green full bar; a small pallet icon and a counter icon update beside the bar. Xiao Li watches on a side monitor from the other site. Ping-zai stands on the desk beside the customer's laptop pointing at the full green bar. Mood: the customer allocates by himself and sees the totals match instantly.
No text, letters, numbers or logos anywhere.

## 第 5 格：核對與限制

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: the salesperson in a light-blue shirt reviews the customer's submission on her laptop with a checklist, then a return arrow icon sends one batch back with a small question-mark note icon; beside her a document icon shows a version badge with a small lock for the finalized version. A small page icon of an Excel file with a missing column highlighted in orange reminds that the planning sheet needs a particular code column. Ping-zai sits on the desk holding a tiny stamp. Mood: review, return and version control, formal PDF only after a person confirms.
No text, letters, numbers or logos anywhere.

## 第 6 格：成果

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: a bright sales office. The salesperson in a light-blue shirt and the customer representative in a beige jacket shake hands near a laptop displaying a neat formal schedule document icon with a green check; production line icons for three lines appear on a wall board. Lao Chen gives a thumbs-up and Xiao Li stands behind. Ping-zai stands on the desk holding a small flag. Mood: a trial with one customer on three lines is running smoothly; no numbers shown.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 業務要拿著排程表，用信件和電話跟客戶反覆確認每批的棧板紙分配。 |
| 2 | 把流程搬上線：業務排程、客戶分配、業務確認、客戶線上確認。 |
| 3 | 生管的排程 Excel 可直接上傳，系統先預覽差異，業務確認後才寫入。 |
| 4 | 客戶自己登入分配每批的棧板紙，系統即時算棧板數，確認分配完整。 |
| 5 | 業務審核可退回修改，定稿後產生正式 PDF；生管 Excel 也要有客戶料號代碼欄。 |
| 6 | 已由一家代工客戶以三條產線試行，排程、分配到客戶確認整段流程都能在線上完成。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 這個系統運作時沒有用 AI（Claude Code 只用在開發、測試與寫說明），所以說明文字不寫「AI」，瓶仔只是導覽吉祥物。
- 案例狀態是試行中，成果只寫到一家客戶、三條產線；不要畫成全面導入。限制（需客戶料號代碼欄、匯入只適用編排中排程）在第 5 格帶到。
- 客戶、品牌、產品名稱一律不要出現，排程與 PDF 只用色塊與灰色色條。
- 案例有 12 次需求變更、161 個自動測試等數字，屬開發過程資訊，漫畫不放。
- ChatGPT 容易把甘特圖畫成滿滿文字，請提醒只畫彩色橫條。

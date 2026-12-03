# case-005 產品型錄 APP（iOS 版本）：ChatGPT 手動製作用 prompt（瓶仔版）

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
Scene: a sales person's desk in an office: a thick printed catalog, loose spec sheets and several open files on a monitor. Xiao Li flips pages with a worried look, a phone in his other hand while a customer's message bubble icon (no text) pops from it. Lao Chen stands by, checking his watch. Ping-zai is not in this panel. Mood: product information scattered, slow to answer a customer.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: an office where Xiao Li and Lao Chen look at a tablet showing a grid of simple product icons: bottle caps and preforms in different shapes. Ping-zai stands on the table next to the tablet, pointing at the grid like a guide. Mood: a clear idea, put all product specs in one mobile catalog.
No text, letters, numbers or logos anywhere.

## 第 3 格：做法

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: a close view of a phone and tablet held by Xiao Li. The phone shows a search bar at the top, filter chips below and a list of cards with small cap and preform icons and grey bars for specs. His finger taps a filter chip. Ping-zai sits on a nearby desk, watching the phone. Mood: quick, easy searching.
No text, letters, numbers or logos anywhere.

## 第 4 格：功能亮點

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: an outdoor customer site: Xiao Li shows his tablet to a clearly different customer, a man in a brown work jacket and a cap, near a loading dock with pallets. Ping-zai stands on a crate beside them, pointing at the tablet. A small cloud icon with an arrow above the tablet suggests data updated from the backend. Mood: instant answers in front of the customer.
No text, letters, numbers or logos anywhere.

## 第 5 格：核對與限制

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: a meeting room where Xiao Li holds the tablet and Lao Chen points at a checklist board with empty tick boxes and icons of a delivery truck, a calendar, a factory and a gauge. A clearly different person, a product manager in a beige cardigan, sits across the table with a laptop. Ping-zai sits on the table next to the checklist board, looking thoughtful. Mood: serious, the app is a reference, formal specs need confirming.
No text, letters, numbers or logos anywhere.

## 第 6 格：成果

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: a corner of the office where Xiao Li proudly holds up his phone showing an app icon with a small ribbon badge, while a tidy shelf in the background has fewer paper catalogs. Lao Chen applauds. Ping-zai stands on the desk giving a thumbs-up. Mood: proud, officially released, easier to use.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 產品規格散在型錄、規格表和各種檔案裡，業務要回覆客戶時得花時間翻找。 |
| 2 | 把集團產品規格集中整理，做成 iOS 的產品型錄 APP，隨身就能查。 |
| 3 | 輸入條件或點選篩選，就能查瓶蓋、瓶胚的尺寸、重量、瓶口類型與生產據點。 |
| 4 | 資料由後端更新，不用每次重發 APP，業務在客戶現場就能立刻查到最新資訊。 |
| 5 | APP 資料只供查詢與溝通參考，正式規格、產能、最低訂購量和交期，仍要相關單位確認。 |
| 6 | APP 已正式上架 iOS，業務不用再靠紙本型錄，查產品更方便。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 本 APP 運作時沒有使用 AI，AI 只協助整理資料與開發程式，所以 caption 不提 AI。
- 第 5 格呈現關鍵限制：正式規格、供應地點、產能與交期需確認，且產品資料需定期維護。
- 案例提到收錄超過 200 種規格，但漫畫不放數字，也不畫真實產品尺寸。
- 手機畫面請只用搜尋列、篩選標籤和卡片的抽象圖示，避免出現可讀文字。
- 案例若已有封面圖或截圖，漫畫放在成果區之後。

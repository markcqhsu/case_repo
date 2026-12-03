# case-040 集團產品搜尋平台（Group Product Finder）：ChatGPT 手動製作用 prompt（瓶仔版）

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
Scene: a customer's lobby meeting area. Xiao Li, dressed as a salesperson, sits across from a customer (clearly a different person, a middle-aged man in a dark suit and glasses) holding a sample bottle. Xiao Li flips through a thick folder of scattered catalogs and a phone full of forms, unable to find a similar product, with a small sweat drop. Ping-zai is not in this panel. Mood: product info scattered across catalogs and personal memory, an awkward pause in front of the customer.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: a corridor outside the meeting room: Xiao Li on the phone-call-like gesture with Lao Chen, who points at a tablet showing a search bar icon and a grid of product thumbnails. Ping-zai stands on a nearby table, pointing at the tablet as if guiding. Mood: one entrance to search all group products.
No text, letters, numbers or logos anywhere.

## 第 3 格：搜尋

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: a tablet in Xiao Li's hands showing a clean category grid at the top, a search field with a magnifier, filter chips with small icons for size, origin and neck type, and a result list of product cards with bottle thumbnails (bottles, caps, containers drawn generically, no logos). The customer looks at the tablet with interest. Ping-zai stands on the table next to the tablet, pointing at a card. Mood: quick, mobile-friendly search by category and specification. No text.
No text, letters, numbers or logos anywhere.

## 第 4 格：工廠關聯

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: a close view of a product detail card on the tablet: a bottle illustration with a spec list of grey bars, and two separate factory sections: one with a solid green check mark and a factory icon (confirmed supply), another with a dashed outline and a wrench-and-gear icon (production capability only). Xiao Li points to the difference. Ping-zai sits at the edge holding a small magnifying glass. Mood: two kinds of factory links are clearly separated.
No text, letters, numbers or logos anywhere.

## 第 5 格：核對與限制

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: Xiao Li and Lao Chen at a desk: Xiao Li holds a phone call-like gesture to a factory contact while Lao Chen points at the dashed-outline factory marker on the tablet with a raised hand like a stop sign. A small padlock and an intranet cloud icon show access limited to company network. A half-empty product shelf icon suggests missing items in the database do not mean the group cannot make them. Ping-zai sits on the desk holding a checklist. Mood: confirm supply before promising the customer.
No text, letters, numbers or logos anywhere.

## 第 6 格：成果

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: a bright sales office: a maintainer (clearly different person, a woman in a navy cardigan) updates product data on a desktop with an edit pencil icon and a small log book icon next to it, while Xiao Li heads out with a tablet toward the customer with a confident smile. Lao Chen watches with a nod. Ping-zai stands on the desk holding a small flag. Mood: online on the intranet, maintained in a controlled way. No numbers.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 業務在客戶面前要找相近的產品，資料卻散在各種型錄和表單，一時查不到。 |
| 2 | 想法是建一個集團內部的產品搜尋平台，用單一入口查所有產品。 |
| 3 | 依分類、名稱、規格和產地搜尋，手機或平板上就能快速查到產品和詳細資料。 |
| 4 | 產品頁把「已確認供應的工廠」和「只具備生產能力的工廠」分開標示，避免混淆。 |
| 5 | 具備生產能力不等於已確認可供應，對客戶承諾前仍要確認；沒查到的產品也不代表做不到。 |
| 6 | 平台已在內網上線，有登入帳號、分層權限和異動紀錄，業務查詢和資料維護都更有依據。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 這個平台**運作時沒有用 AI**（AI 只協助開發程式、測試與 CI/CD 分析），所以 caption 不寫「AI」。
- 限制是只限公司內網與授權帳號、「具備生產能力」不等於「已確認可供應」、搜尋結果取決於主檔完整度，第 4、5 格刻意畫出。
- 產品用一般瓶罐示意，不要出現真實客戶名、品牌商標、產品編號或工廠名；畫面全用色塊與圖示。
- 不要畫成對外公開的型錄網站；請保留內網與登入權限的暗示。
- 案例若已有封面圖或截圖，漫畫放在「執行成果、產生價值」後面，不取代它們。

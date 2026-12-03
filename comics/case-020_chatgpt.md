# case-020 現代化飲料產品型錄與權限管理系統：ChatGPT 手動製作用 prompt（瓶仔版）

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
Scene: a beverage sales office with shelves of many bottle products in different shapes and colors on display, and a messy spreadsheet on a laptop with a slow loading spinner icon. Xiao Li, acting as a salesperson, scrolls through a long list while a customer, clearly a different person in a casual jacket, waits at the table holding a tablet, impatient. Lao Chen stands with a worried look. Ping-zai is not in this panel. Mood: slow search, hard to find the right product quickly.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: a laptop showing a clean product catalog page: a search bar with a magnifying glass icon, a grid of product cards with bottle thumbnails and grey bars, and a small globe icon for language. Xiao Li smiles at it. Ping-zai stands on the table next to the laptop pointing at the search bar like a guide. Lao Chen leans in with interest. Mood: a spark of an idea, a fast searchable catalog.
No text, letters, numbers or logos anywhere.

## 第 3 格：做法

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: a screen showing a login page with a simple Google-style sign-in button icon and a shield, then a small allow-list drawn as a list of person icons with a green checkmark next to one and a red cross next to another unknown person. Xiao Li watches. Ping-zai stands beside the monitor like a gatekeeper holding a small door key prop. Lao Chen nods. Mood: only approved people get in.
No text, letters, numbers or logos anywhere.

## 第 4 格：做法（續）

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: a laptop where the user types in the search bar and product cards appear instantly, with a small lightning icon beside it; a second panel shows a backup database icon taking over when a search service icon is greyed out. Xiao Li types, a customer looks at the grid. Ping-zai points at the lightning icon on the desk. Mood: quick search with a backup plan.
No text, letters, numbers or logos anywhere.

## 第 5 格：核對與限制

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: an admin desk where a manager, clearly a different person with a lanyard, edits and deletes product cards on the laptop with a trash icon and a pencil icon visible, while Xiao Li on a second laptop can only see the grid without edit buttons. A small lock icon sits between them. Ping-zai sits on the desk pointing at the lock. Lao Chen checks the screen. Mood: clear roles, only admins can modify.
No text, letters, numbers or logos anywhere.

## 第 6 格：成果

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: a beverage exhibition-style room where Xiao Li shows the product catalog on a large tablet to the customer, who points at a product card; bottles are lined up on the shelf behind. Lao Chen smiles. Ping-zai stands on the table cheering with raised arms. Mood: quick, smooth, easy to present products.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 產品資料又多又雜，搜尋很慢，客戶來了還要翻半天才找到要的飲料。 |
| 2 | 建立一個型錄平台，輸入關鍵字就能很快找到產品，也能切換語言。 |
| 3 | 用公司帳號單一登入，系統在背景檢查是不是白名單或管理員，再進到首頁。 |
| 4 | 搜尋同時整合全文檢索與原生查詢，搜尋額度用完時還有備援。 |
| 5 | 只有指定的管理員信箱能新增、編輯與刪除產品，一般使用者只能查看；目前也只是測試版本。 |
| 6 | 業務能很快查找與展示飲料產品，行銷與展演更順暢。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 這個系統運作時沒有用 AI（Algolia 是全文檢索服務，不是 AI 功能），所以說明文字不寫『AI』。
- 案例狀態是已完成測試版本，且後台只有指定管理員可修改，第 5 格已畫出權限區分與限制。
- 案例提到毫秒級回應，但沒有實測數據，說明文字不放具體數字。
- 產品卡片只用瓶子縮圖與灰色色條，不要出現品牌名、價格或登入帳號文字；瓶子外觀請避免畫成特定品牌。
- 案例若已有封面圖或截圖，漫畫放在『執行成果、產生價值』後面，不取代它們。

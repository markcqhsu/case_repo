# case-015 訂單與財務智慧分析平台（THC Report）：ChatGPT 手動製作用 prompt（瓶仔版）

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
Scene: a group headquarters office. Xiao Li is surrounded by paper order sheets, folders and spreadsheet printouts in many colors and several envelopes marked by different colored coin icons, trying to combine them. A few sales staff, clearly different people in plain shirts, bring more reports. Lao Chen waits with an impatient look at a clock icon. Ping-zai is not in this panel. Mood: scattered reports, different currencies and formats, slow to combine.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: a desk with a scanner and a laptop. Xiao Li feeds a paper order into a scanner while a PDF icon and an Excel icon appear on the monitor, both flowing into one funnel icon. Ping-zai stands on the desk watching the funnel like a guide. Lao Chen leans in with curiosity. Mood: a spark of an idea, bring all sources into one platform.
No text, letters, numbers or logos anywhere.

## 第 3 格：做法

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: a monitor showing an order upload result: a scanned order thumbnail on the left with colored highlight boxes, and extracted fields in a list of grey bars on the right, one pair marked with a small duplicate warning icon. Xiao Li compares the thumbnail and the fields carefully. Ping-zai sits beside the monitor holding a small magnifying glass prop. Mood: recognized, but check suspected duplicates.
No text, letters, numbers or logos anywhere.

## 第 4 格：做法（續）

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: a dashboard on a large monitor with a bubble chart in several greens, a ranked bar list, a regional split drawn as simple colored blocks, and a currency exchange icon with a small settings gear. Xiao Li adjusts the gear setting while Lao Chen watches the charts. Ping-zai stands on the desk pointing at the biggest bubble. Mood: many angles from one dataset, exchange rate set by an administrator.
No text, letters, numbers or logos anywhere.

## 第 5 格：核對與限制

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: a meeting table with a laptop showing a chart where a few bars are patterned as incomplete with a small note icon, and a finance staff member, clearly a different person with glasses, checks a printed order against the screen. Ping-zai sits on the table beside a small hand icon showing that someone must set the exchange rate manually. Xiao Li and Lao Chen discuss. Mood: careful, some data still incomplete, humans confirm.
No text, letters, numbers or logos anywhere.

## 第 6 格：成果

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: a conference room where managers in business wear, clearly different people, look at a wall display of the dashboard in green tones, one pointing at a bubble in the chart. Xiao Li presents, Lao Chen smiles. Ping-zai stands on the table cheering with raised arms. Mood: shared view, core customers visible, confident discussion.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 訂單與財務資料散在各業務單位，格式、幣別都不同，管理層要彙整很費工。 |
| 2 | 把紙本、PDF 訂單與 SAP 匯出的 Excel、財報檔，都匯入同一個平台。 |
| 3 | OCR 辨識訂單內容並建立結構化資料，疑似重複的訂單會標示出來讓人確認。 |
| 4 | 集團總覽、區域與客戶分析一次看，金額依公司匯率設定換算後再加總。 |
| 5 | 部分成本還沒登入時毛利率會排除並提示，匯率要手動維護，OCR 結果也要人工確認。 |
| 6 | 管理層可即時看到集團與各單位的銷售與毛利表現，也能找出核心客戶。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 這個平台的訂單辨識有用 OCR／AI，開發也用了 Claude Code，ai_in_operation 設為 true。
- 案例的限制很重要：成本未登入會排除毛利、匯率手動維護、OCR 需人工確認、僅限帳號權限內使用，第 5 格已呈現，不要畫成全自動。
- 案例有列出訂單筆數、客戶數等數字，漫畫與說明刻意不放具體數字。
- 畫面一律用色塊、泡泡與灰色色條，不要出現客戶名、金額或網址。
- 案例若已有封面圖或截圖，漫畫放在『執行成果、產生價值』後面，不取代它們。

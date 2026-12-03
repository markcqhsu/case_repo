# case-002 飲料代工產線智慧查詢網站：ChatGPT 手動製作用 prompt（瓶仔版）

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
Scene: a sales office with desks covered in paper folders and a wall with abstract factory map pins in several regions. Xiao Li sits at the desk with a phone held to his ear and a pile of scattered spreadsheets printed on paper (only grey bars, no readable text), looking stressed. Lao Chen stands behind him scratching his head. Ping-zai is not in this panel. Mood: data scattered, having to ask around to find a suitable production line.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: an office where Xiao Li and Lao Chen look at a whiteboard sketched with abstract icons: a juice bottle, a can, a tag icon, a gear icon and a certificate icon, all connected by arrows to a factory icon. Ping-zai stands on the table pointing at the whiteboard like a guide. Mood: a clear idea, turn the scattered line data into one searchable website.
No text, letters, numbers or logos anywhere.

## 第 3 格：做法

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: a desk with a laptop showing a web page of filter menus: drop-down boxes, check boxes and colored tags only as abstract shapes. Xiao Li taps filter options with a finger while Lao Chen watches. A list of result cards with small factory icons appears on the right side of the display. Ping-zai sits on the desk beside the laptop, holding a tiny magnifier-shaped icon. Mood: smooth selecting, focused.
No text, letters, numbers or logos anywhere.

## 第 4 格：功能亮點

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: a meeting room where a clearly different person, a foreign customer with light brown hair in a green sweater, sits at the table looking at a tablet showing the same filter page. Xiao Li stands beside her pointing. Three little flag-colored buttons at the top of the tablet suggest language switching. Ping-zai stands on the table next to the tablet, waving. Mood: welcoming, easy to use for customers in different regions.
No text, letters, numbers or logos anywhere.

## 第 5 格：核對與限制

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: a factory-office meeting where Xiao Li holds the tablet with result cards while Lao Chen and a clearly different person, a production planner in a white shirt with a lanyard, review a checklist board with empty tick boxes and icons of a formula bottle, a calendar and a capacity gauge. Ping-zai sits on the table next to the checklist board, looking thoughtful. Mood: serious, the website result is a first screening, not a production promise.
No text, letters, numbers or logos anywhere.

## 第 6 格：成果

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: a sales office where Xiao Li smoothly shows the finder website on a laptop to a customer in a grey suit, clearly a different person with short hair, who nods. In the background Lao Chen holds a paper folder pile pushed aside to a shelf. Ping-zai stands on the desk giving a thumbs-up. Mood: efficient, confident, less dependent on specific veterans.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 客戶一提需求，業務得翻找各種資料、到處詢問，才能初步判斷哪條產線可能合適。 |
| 2 | 把集團各地的產線、設備、規格與認證資料整理起來，做成一個可以篩選的查詢網站。 |
| 3 | 使用者依飲料類型、包裝規格、設備與認證條件逐項選擇，網站就篩出較符合的產線。 |
| 4 | 中文、英文、日文介面都有，客戶也能自己操作查詢，更快了解集團的代工能力。 |
| 5 | 查詢結果只是初步參考，配方、產能、排程等仍要由相關單位確認，資料也要定期更新。 |
| 6 | 業務能先自己做初步查詢，縮短跨單位確認的時間，也不必再只依賴熟悉產線的人。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 本網站運作時沒有使用 AI，AI 只協助整理資料、規劃流程與開發程式，所以說明文字不提 AI。
- 第 5 格呈現案例最重要的限制：結果不代表生產承諾，需相關單位確認，請不要畫成按一下就確定可生產。
- 網站畫面請只用篩選選單、標籤與卡片的抽象圖形，不要出現可讀文字或真實工廠名稱。
- 客戶與生管人員是不同於小李、老陳的人物，請注意區分。
- 案例若已有封面圖或截圖，漫畫放在成果區之後。

# case-013 訂單拆分工作台：ChatGPT 手動製作用 prompt（瓶仔版）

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
Scene: an order processing office. Xiao Li sits at a desk covered with a thick stack of printed order pages in mixed colors, flipping through them one by one with a pen in hand, a sticky note pile at the side, looking tired. Several small piles on the desk are marked with only colored sticky tabs. In the background Lao Chen walks by looking at a clock icon on the wall with concern. Ping-zai is not in this panel. Mood: slow page-by-page sorting, easy to make mistakes.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: a desk with a computer. Xiao Li drags a single PDF file icon into an upload area shown as a dashed box with a folder icon. Ping-zai stands on the desk next to the monitor, welcoming like a guide. Lao Chen leans in with curiosity. A small sketch beside the monitor shows only the top strip of a page highlighted in a color band. Mood: a spark of an idea, only read the header strip of each page.
No text, letters, numbers or logos anywhere.

## 第 3 格：做法

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: a monitor showing a grid of page thumbnails grouped into several colored folders, each group having a small progress dot icon in green or yellow, with only grey bars for names. Xiao Li watches while the pages get grouped by themselves. Ping-zai sits on the desk, pointing at one of the yellow dots. Lao Chen nods. Mood: pages being sorted automatically, some need a second look.
No text, letters, numbers or logos anywhere.

## 第 4 格：核對

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: a monitor showing one company group opened, with thumbnails and a small edit pen icon next to the company field and a green approve checkmark button. Xiao Li carefully compares a thumbnail with the original paper order in his hand, then corrects one group by moving a page. Ping-zai stands on the desk holding a small magnifying glass prop. Lao Chen watches the correction closely. Mood: careful, the person stays in charge.
No text, letters, numbers or logos anywhere.

## 第 5 格：限制

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: a desk with two stacks of order pages: one stack in neat standard layout, another in unusual layout set aside with a question mark icon sticker. The monitor behind shows a group with a yellow warning dot. Xiao Li picks up the unusual page and examines it with a puzzled look. Ping-zai sits beside the stack with a small tick-shaped sign. Lao Chen points at the standard stack with a reminding gesture. Mood: works best on standard formats, still needs people.
No text, letters, numbers or logos anywhere.

## 第 6 格：成果

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: an office where Xiao Li clicks a download button on the monitor, which shows a ZIP-like folder icon and several separate document icons, each marked by only grey bars. Several customer-specific folders on the desk look neat. Lao Chen smiles and gives a thumbs up. Ping-zai stands on the desk cheering with raised arms. Mood: tidy, relieved, work made easier.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 一份 PDF 混了好幾家客戶的訂單，只能逐頁翻、逐頁比對公司名稱再手動分開。 |
| 2 | 把 PDF 上傳後，只擷取每頁頁首的公司名稱區域去辨識，不送整份文件。 |
| 3 | 系統用 OCR 辨識頁首，把同一家公司的頁面自動分組，並顯示縮圖與信心狀態。 |
| 4 | 使用者逐家確認或修正辨識結果，每家公司都要核可才能匯出。 |
| 5 | 訂單格式要符合特定版型才容易辨識準確，辨識結果仍要人工確認，不是全自動。 |
| 6 | 確認完成後可單獨下載各公司 PDF，或一次下載 ZIP，整理混合訂單輕鬆多了。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 這個工具用 Google Cloud Vision OCR 辨識頁首公司名稱，運作時有用 AI 類技術，所以 ai_in_operation 設為 true。
- 案例強調只送頁首區域、不上傳完整 PDF，敏感訂單不需整份上傳，這點第 2 格有畫出，但不要畫出雲端大量資料流。
- 案例狀態是開發中，且需特定格式與人工確認，第 4、5 格刻意畫出人工核對與格式限制。
- 訂單上不要出現真實公司名稱、金額，只用色條與色標籤，ChatGPT 容易畫出亂碼文字，請提醒避免。
- 案例未提供量化數字，不要畫出節省時間的數值。

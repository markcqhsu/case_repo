# case-018 SDS 化學品申報總表一鍵更新系統：ChatGPT 手動製作用 prompt（瓶仔版）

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
Scene: an environmental and safety office with shelves of binders of chemical safety data sheets and a desk piled with printed documents and spreadsheets. Xiao Li copies ingredient information from a data sheet to a spreadsheet by hand, a calculator beside, looking tired. Lao Chen stands holding a thick annual purchase list with a worried look. Ping-zai is not in this panel. Mood: scattered data, repetitive copying and calculating, easy to err.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: a computer desk with a folder icon labeled only by a chemical bottle symbol and a double-click shortcut icon shaped like a lightning bolt on the desktop. Xiao Li places data sheet files into the folder. Ping-zai stands next to the monitor pointing at the shortcut icon like a guide. Lao Chen leans in with curiosity. Mood: a spark of an idea, one folder, one double-click.
No text, letters, numbers or logos anywhere.

## 第 3 格：做法

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: a monitor showing the tool reading files: PDF and spreadsheet document icons moving into a funnel, then extracting an ingredient list drawn as grey bars with a highlighted top row meaning the highest ratio. Xiao Li watches. Ping-zai sits on the desk beside the monitor holding a magnifying glass prop. Lao Chen nods. Mood: automatic reading of formats, picking the highest ingredient ratio.
No text, letters, numbers or logos anywhere.

## 第 4 格：做法（續）

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: a monitor showing three result sheets as three tabs with grey bars, a scale icon converting purchase weight into chemical weight, and a threshold line on a bar chart with items above and below. Xiao Li compares a few cells with a formula trace icon. Ping-zai stands on the desk pointing at the threshold line. Lao Chen watches. Mood: clear formulas, traceable results.
No text, letters, numbers or logos anywhere.

## 第 5 格：核對與限制

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: a desk where a safety officer, clearly a different person in a white lab coat and glasses, examines a scanned-looking blurred document with a question mark icon sticker and a list of items marked as to-be-checked with yellow dots. Xiao Li hands over the items. Ping-zai sits on the desk with a tick-shaped sign. Lao Chen nods seriously. Mood: careful, specialist confirms before official filing.
No text, letters, numbers or logos anywhere.

## 第 6 格：成果

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: an office where Xiao Li opens a neat spreadsheet with three tabs on the monitor, with green tick icons and a small yellow-dot list for to-be-checked items. A test checklist beside it is fully ticked in green. Lao Chen gives a thumbs up. Ping-zai stands on the desk cheering with raised arms. Mood: tidy, reliable, repeatable process.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 每次新增或更新 SDS，都要人工查成分、CAS 與濃度，再配合年度採購重量計算，又繁又容易出錯。 |
| 2 | 把 SDS 放進指定資料夾，雙擊一次，就重新讀取全部資料。 |
| 3 | 工具讀取 PDF 與 Excel 格式的 SDS，依料號擷取成分與最高比例。 |
| 4 | 依採購重量換算、跨料號彙總後判斷是否需申報，並與既有物質清單比對，公式可追溯。 |
| 5 | 掃描型或特殊版面的 PDF 可能讀不到，待查項目也要人工確認，再由熟悉法規的人員核可。 |
| 6 | 產出三張結果工作表，自動化測試也通過，申報與待查項目更容易複核。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 這個工具是本機的 Python 程式加 Excel，運作時沒有用 AI（AI 只用在需求拆解、寫程式與測試），所以說明文字不寫『AI』。
- 案例的限制很重要：掃描或加密 PDF 可能讀不到、無效或保密 CAS 要人工處理、結果需由熟悉法規人員確認，第 5 格已呈現。
- 案例有 9 份 SDS、42 筆等具體數字，漫畫與說明不放具體數字。
- SDS 與化學品畫面只用圖示與灰色色條，不要出現真實化學品名稱或 CAS 號碼。
- 案例若已有封面圖或截圖，漫畫放在『執行成果、產生價值』後面，不取代它們。

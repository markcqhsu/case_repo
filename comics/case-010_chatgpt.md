# case-010 異常工作負荷風險分析：ChatGPT 手動製作用 prompt（瓶仔版）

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
Scene: an occupational health office: Xiao Li sits in front of three monitors with three different spreadsheets of grey grids and colored cells, and a stack of printed lists. He cross-checks with a ruler on one screen with tired eyes. A wall calendar shows many crossed-out days. Ping-zai is not in this panel. Mood: tedious manual comparison across messy files.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: the same office: Lao Chen holds an official guideline booklet and shows it to Xiao Li, and a laptop displays three data file icons merging into one list with a gear icon. Ping-zai stands on the desk pointing at the merge icon. Mood: an idea, let AI read the guideline and combine the data.
No text, letters, numbers or logos anywhere.

## 第 3 格：做法

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: a monitor showing three tables flowing into a single table with colored rows in four tones, linked by thin arrows through a gear. Xiao Li watches with his chin on his hand; the original data folder is shown separate and untouched with a lock icon. Ping-zai sits on the desk beside the monitor, watching the colors appear. Mood: efficient, systematic.
No text, letters, numbers or logos anywhere.

## 第 4 格：功能亮點

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: a monitor with two columns of tables checked against each other, small green check icons between rows, and one amber mark. Xiao Li compares them, Lao Chen points at the mismatching row. Ping-zai stands on the desk with one hand raised like saying check. Mood: careful, independent cross-check.
No text, letters, numbers or logos anywhere.

## 第 5 格：核對與限制

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: a private consultation room: a clearly different person, an occupational nurse in a light-blue uniform, and a doctor in a white coat review a printed list with Lao Chen. Boundary rows are highlighted on the list. A lock icon sits on the table because data is sensitive. Ping-zai sits on the table beside the list, looking thoughtful. Mood: serious, AI results are only a first screening, humans decide.
No text, letters, numbers or logos anywhere.

## 第 6 格：成果

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: the health office: the nurse and a doctor talk with a clearly different person, an employee in a factory uniform sitting calmly in a chair, while Xiao Li stands at the door holding a neat list folder. Lao Chen gives a thumbs-up. A calendar icon with a short check shows time saved. Ping-zai stands on the desk, waving cheerfully. Mood: warm, more time for interviews and follow-up.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 職護要用 Excel 逐筆比對三份資料，每廠就得花好幾天，也容易在比對與分級時出錯。 |
| 2 | 請 AI 先讀官方指引確認分級標準，再用工號把三份資料整合在一起。 |
| 3 | AI 依指引自動分級，產出分頁、上色的健康管理名單，原始檔案不會被修改。 |
| 4 | 另寫一套獨立計算逐筆重算複核，人數與工號都要對得起來。 |
| 5 | 結果只是初步篩選，邊界值要人工複核，是否面談由職護與醫師判斷，個資也要保護。 |
| 6 | 四廠都完成名單，分析時間大幅縮短，職護能把時間留給面談和追蹤，高風險同仁更早被注意。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 本案例的分析由 Claude 閱讀指引、撰寫並執行程式完成，運作時有使用 AI，因此 ai_in_operation 為 true。
- 健康資料屬敏感個資：圖中不放姓名、工號或可讀數值，名單只用色塊與灰色色條。
- 第 5 格呈現案例限制：AI 分級只是初步篩選，邊界值需人工複核，面談與處置由職護與醫師判斷。
- 案例有寫 855 人、3–4 天縮短為 1 小時，但漫畫 caption 不放數字，只用日曆圖示暗示時間節省。
- 職護與醫師是不同於主要角色的人物，請維持穿著區別。

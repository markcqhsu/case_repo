# case-004 宏全職安衛法規整理網站：ChatGPT 手動製作用 prompt（瓶仔版）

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
Scene: an office desk of a safety officer: a monitor with a government-style web page of grey text lines, and a spreadsheet beside it. Xiao Li copies and pastes line by line with a mouse, a long stack of printed pages at his side and a tired expression. Lao Chen glances over, concerned. Ping-zai is not in this panel. Mood: tedious copy-and-paste of legal articles, risk of missing items.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: the same desk. Xiao Li pastes a link into a simple web page with one big input box and a convert button icon; Ping-zai stands on the desk pointing at the input box like a friendly guide. Lao Chen watches with interest. Mood: a simple idea, paste a URL and let the website do the rest.
No text, letters, numbers or logos anywhere.

## 第 3 格：做法

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: a monitor displaying the formatted register table with neat columns in different colors and empty cells for filling in. Xiao Li fills in an empty cell with a finger on the keyboard; a small puzzle-piece icon in the browser toolbar indicates a browser extension. Ping-zai sits near the keyboard, pointing at the toolbar icon. Mood: smooth, focused.
No text, letters, numbers or logos anywhere.

## 第 4 格：功能亮點

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: the monitor shows several government site icons in a row (drawn as simple colored badges) all pointing to one table; Xiao Li clicks an export button and two file icons, one spreadsheet and one document, pop out. Lao Chen holds a printed page, nodding. Ping-zai stands next to the monitor holding one of the files. Mood: convenient, many sources one format.
No text, letters, numbers or logos anywhere.

## 第 5 格：核對與限制

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: a meeting corner where Xiao Li and a clearly different person, a senior safety officer woman with a gray bun and a high-visibility vest, compare the printed table with the original law page, using a checklist board with empty tick boxes and icons of a calendar, a document and a factory. Ping-zai sits on the table next to the checklist board, looking thoughtful. Mood: careful, the tool does not judge compliance.
No text, letters, numbers or logos anywhere.

## 第 6 格：成果

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: the office afterwards: Xiao Li now walks the factory floor with a clipboard beside a machine while his desk monitor shows the finished table in the background through a window. Lao Chen walks with him, smiling. Ping-zai is carried in Xiao Li's other arm. Mood: time freed for on-site checking and improvement tracking.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 職安衛人員得把政府網站上的法規條文一條一條複製到 Excel，既費時又怕漏掉。 |
| 2 | 改成做一個網站，只要貼上政府法規網址，就能自動整理出公司的法規鑑定登錄表。 |
| 3 | 網站依公司表格格式自動帶入法規名稱、條號與條文，另有瀏覽器擴充功能協助讀取。 |
| 4 | 可讀取多種政府法規網站，整理後匯出成 Excel 或 PDF，方便填寫與保存。 |
| 5 | 系統只負責整理條文，是否適用、符合與否，仍要由專業人員確認版本與條號是否正確。 |
| 6 | 重複的整理工作交給網站，職安衛人員有更多時間做法規判斷、現場確認和改善追蹤。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 本網站與瀏覽器擴充功能運作時沒有使用 AI，AI 只用於協助開發，因此 caption 不提 AI。
- 第 5 格呈現關鍵限制：系統不會自動判斷符合性，也要確認法規版本、條號與適用範圍。
- 法規頁面請用灰色文字線條表示，避免畫出可讀文字或真實法規名稱。
- 案例提到需另外安裝 HC Regulation 擴充功能，圖中用工具列拼圖圖示簡單帶過即可。
- 資深職安人員是不同於主要角色的人物，請維持穿著區別。

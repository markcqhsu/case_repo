# case-076 招標與廠商管理系統：ChatGPT 手動製作用 prompt（瓶仔版）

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
Scene: an office where a large spreadsheet is open on a big monitor, covered with tiny grey cells in many columns and several worksheet tabs at the bottom. Xiao Li sits at the desk searching it with a magnifying glass icon floating over the screen, a messy stack of printed sheets and sticky notes beside him, looking tired. Lao Chen, in a dark blue jacket, stands behind him with a frown and a question mark above his head. Three similar but slightly different vendor cards (only grey bars and different small colored shapes) float near the screen to suggest the same company appearing under several spellings. Ping-zai is not in this panel. Mood: hunting through a huge Excel sheet by hand, same vendor counted several times.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: a small meeting corner. Xiao Li and Lao Chen sit at a table with a laptop, discussing with a thoughtful look. Floating above them are simple abstract icon cards linked by arrows: a spreadsheet icon pointing to a database cylinder, a key-and-shield icon, and a tidy list icon. Ping-zai stands on the table next to the laptop, pointing at the database cylinder like a friendly guide. Mood: a spark of an idea, one database, one set of rules, access by role.
No text, letters, numbers or logos anywhere.

## 第 3 格：做法

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: Xiao Li feeds a stack of spreadsheet sheets into a big funnel that leads to a glowing blue database cylinder, with a small orange arrow showing the flow. Next to the database a cleaning station: three slightly different vendor cards go through a small filter machine and come out as one tidy card with a green check mark. A coin icon and a banknote icon sit on either side of a double-headed arrow, hinting at original currency and local currency conversion. Lao Chen watches with his arms crossed and an approving nod. Ping-zai stands beside the filter holding a small clipboard. Mood: importing and tidying the data, similar vendor names merged into one.
No text, letters, numbers or logos anywhere.

## 第 4 格：結果

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: a bright office where Xiao Li sits at a laptop showing an abstract web system: a dark side menu with icons, three colored cards (clipboard, group of people, signed contract) and a bar chart with a donut chart below, plus a table made only of grey bars. He smiles and points at a filter bar on top. A calendar icon with a small alert bell hints at contract expiry control. Ping-zai stands on the desk next to the laptop waving. Lao Chen looks at the screen with a pleased smile. Mood: search, vendors, contracts and overview now in one place, no more flipping through Excel.
No text, letters, numbers or logos anywhere.

## 第 5 格：核對與限制

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: a desk where an auditor, a clearly different person with short black hair in a grey shirt and glasses, views the system on a laptop, with a small eye icon and a shield icon above the screen showing view-only access (no edit buttons shown). On the other side, Xiao Li types a new vendor into a form; a small warning card pops up showing two similar vendor cards side by side with a question mark, so he stops to confirm. Lao Chen holds a magnifying glass over a column of amounts to double-check them. Ping-zai stands between them holding a small shield. Mood: the audit side only views, similar names need a human decision, amounts must be checked regularly; not fully automatic. No numbers shown.
No text, letters, numbers or logos anywhere.

## 第 6 格：成果

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: a bright office with several colleagues from different units gathered around a wall screen that shows the simple dashboard of colored bars and a donut chart (no numbers). Xiao Li and Lao Chen smile, a buyer in a teal uniform with a green cap and the auditor in a grey shirt each hold a tablet showing the same tidy page. A small badge with a green check hovers above the screen. Ping-zai stands in the foreground holding a small flag. Mood: officially launched, everyone looking at the same data; no numbers shown.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 招標資料全擠在一份大型 Excel 總表裡，要查某家廠商做過哪些案子，只能人工一頁頁翻找。 |
| 2 | 與 Claude 討論後定下做法：資料集中進一個資料庫、規則統一、依角色分別授權。 |
| 3 | 歷年案件一次匯入資料庫；廠商名稱先正規化比對，原幣與台幣也能雙向自動換算。 |
| 4 | 案件檢索、廠商管理、合約到期控管和總覽儀表板都在同一個網站，不必再翻 Excel。 |
| 5 | 稽核只開檢視權限；相近的廠商名稱要人工確認，金額與幣別也要承辦人員定期核對。 |
| 6 | 系統已正式上線，承辦與稽核看的是同一份資料，歷年招標成為可持續累積的共用資產。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 這套系統運作時沒有用 AI（Claude 用在討論規格、寫程式、測試與資料清理），所以說明文字不寫「AI 幫忙查詢」，瓶仔只是導覽吉祥物。
- 案例限制：匯入後資料改在系統內維護、廠商只有簡繁／大小寫／空白／公司後綴不同才視為同一家、其餘需人工確認、金額與幣別填錯會讓統計失真；第 5 格要畫出人工確認這一步，不要畫成全自動。
- 案例沒有量化的工時節省，成果格只寫已上線、資料集中與防重複機制，不放省了多少的數字；案件數、廠商數、金額、廠商名稱一律不要畫出，表格與卡片只用色塊和灰色色條。
- 案例已有封面圖，漫畫放在成果後面。ChatGPT 容易把畫面畫出文字，請它用抽象圖示（試算表、資料庫圓柱、放大鏡、合約、盾牌）。

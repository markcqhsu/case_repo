# case-044 AI 輔助建廠專案資料庫與工程總帳系統開發：ChatGPT 手動製作用 prompt（瓶仔版）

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
Scene: a plant construction project office. A big table is covered with scattered site photos (abstract), meeting notes, folders, contract papers, and change-order sheets, with sticky notes everywhere. Xiao Li searches through the pile with a confused look while Lao Chen stands holding a phone and looking worried. Floor-plan blueprints hang on the wall. Ping-zai is not in this panel. Mood: scattered information, hard to find and track.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: Xiao Li sits at a laptop and describes a need by typing into a chat window, shown as a chat-bubble icon, while a rough sketch of a web page with boxes and tabs (grey bars only) is shown on the monitor next to him. Ping-zai stands on the table pointing at the sketch. Lao Chen nods. Mood: describe the need, adjust the page together.
No text, letters, numbers or logos anywhere.

## 第 3 格：做法

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: a large monitor shows a web app with a left menu for different plant sites (small building icons) and tabs for checklist, specs, meeting notes and ledger, drawn as simple icons and grey bars. Xiao Li clicks a tab. Ping-zai stands on the desk beside the monitor holding a pointer stick. Lao Chen watches. Mood: one place for each site's data.
No text, letters, numbers or logos anywhere.

## 第 4 格：工程總帳

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: close view of a ledger page on a monitor: three cards of construction types (a building icon, a plug-and-bolt icon, a paint-roller icon), a bar chart with grey bars, and small stacked cards for contract entries and design changes with photo thumbnails. A plus and minus icon sit on the cards. Xiao Li adds a card; the bar chart updates. Ping-zai sits at the edge of the desk holding a calculator prop. Mood: totals follow the cards automatically.
No text, letters, numbers or logos anywhere.

## 第 5 格：核對與限制

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: Xiao Li and Lao Chen look at the ledger; a card with an empty-zero icon shows a missing amount, a backup disk icon with a calendar sits at the side, and a currency-exchange icon with a small question mark sits near the rate setting. A colleague from another department (clearly a different person, in a gray suit and glasses) points at the exchange icon to confirm. Ping-zai sits on the table holding a checklist prop. Mood: careful verification and backups.
No text, letters, numbers or logos anywhere.

## 第 6 格：成果

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: the project office looks tidy now: Xiao Li, Lao Chen and the colleague from another department (clearly a different person, in a gray suit and glasses) gather around one monitor showing the web system, with a tidy shelf of folders behind them. A small server box with a house icon on the desk suggests it runs locally on the company's own computer. Ping-zai stands in front holding a small flag. Mood: organized, ready to extend to other sites.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 建廠的規格、會議紀錄、發包與設計變更散在各種文件裡，查找和追蹤都很費力。 |
| 2 | 專案團隊用文字和畫面截圖說明需求，邊看邊調整出一套依廠區整理的網頁系統。 |
| 3 | 每個廠區都有查核表、需求規格、會議紀錄、資料管理和工程總帳，集中在同一個地方。 |
| 4 | 土建、機電、室修分開管理，金額摘要依有效的發包與設計變更卡片自動加總。 |
| 5 | 原發包金額要先建卡片、匯率由使用者設定須再核對，附件和資料庫也要定期備份。 |
| 6 | 目前在本機運作並持續改進，資料集中、好查找，也可以延伸到其他廠區。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 這套系統運作時沒有用 AI；AI（Codex）只用在協助開發程式與排查問題，所以說明文字不寫「AI」。
- 案例限制：目前只有本機版本、沒有公開網址，所以第 6 格用本機伺服器圖示表示，不要畫成雲端或對外網站。
- 金額、匯率、廠區名稱與合約資訊不放進圖裡，畫面只用圖示與灰色色條。
- 若案例有封面圖或截圖，漫畫放在「執行成果、產生價值」後面，不取代它們。

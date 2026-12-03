# case-017 最美發言人小工具（每日市場報告自動彙整）：ChatGPT 手動製作用 prompt（瓶仔版）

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
Scene: a company spokesperson office in the late afternoon. Xiao Li, acting as the spokesperson's assistant, has several browser windows open on two monitors, each showing different chart-like pages made of colored lines and grey bars, and copies figures by hand onto a paper form, looking rushed. A wall clock icon shows time pressure. Lao Chen stands at the door tapping his wrist. Ping-zai is not in this panel. Mood: many sites to check, easy to miss or mis-copy a figure.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: a desk with a laptop showing a single clean page with a text box filled with grey lines and a big copy button icon. Xiao Li looks at it with relief. Ping-zai sits next to the laptop holding a small clipboard prop like a guide. Lao Chen leans in with interest. Mood: a spark of an idea, one page with a ready-made report.
No text, letters, numbers or logos anywhere.

## 第 3 格：做法

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: a stylized scene of a calendar and a clock with two time markers, a smaller afternoon marker for a currency snapshot and a later evening marker for the other data, connected by arrows to a small gear icon and a file icon storing the text. Xiao Li points at the clock while Lao Chen watches. Ping-zai stands on the desk holding a small stopwatch prop. Mood: scheduled, automatic, orderly.
No text, letters, numbers or logos anywhere.

## 第 4 格：做法（續）

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: a laptop where Xiao Li presses a refresh button, and the screen shows six small data cards in a row, five with green tick marks and one with a yellow warning triangle and grey bars, the others still showing normally. Ping-zai points at the yellow card with one arm. Lao Chen nods. Mood: refresh anytime, one failure doesn't break the others.
No text, letters, numbers or logos anywhere.

## 第 5 格：核對與限制

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: a desk where Xiao Li compares the report on the laptop with a printed number slip from a manual check, using a small magnifying glass, the two lists matching closely but not exactly drawn with slightly different bar lengths. A small calendar icon beside shows an oil can icon with a once-a-day sun icon. Ping-zai sits beside with a tick-shaped sign. Lao Chen reminds with a raised finger. Mood: careful, reference figures may differ slightly.
No text, letters, numbers or logos anywhere.

## 第 6 格：成果

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: a spokesperson's office where the spokesperson, clearly a different person in a formal suit, pastes the finished report text into a message window on a tablet to send to the chairman, shown only as a window with grey bars and a send icon. Xiao Li stands relaxed with a cup of tea. Ping-zai stands on the desk cheering. Lao Chen smiles at the door. Mood: relaxed, report ready, no more manual copying.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 每天要開好幾個網站查大盤、股價、匯率、原油與美股，再手動抄寫排版，很容易抄錯或漏掉。 |
| 2 | 打開一個頁面，就有當天預先組好的固定格式報告文字，可以直接複製。 |
| 3 | 排程在每個交易日固定時間自動抓取各項資料，組成報告文字並存檔。 |
| 4 | 需要最新資料時按『重新讀取』；某個資料源失敗，其他項目照常顯示，並標出失敗的是哪一項。 |
| 5 | 成交量與人工查詢可能有些許落差，原油價為每日更新的參考價，資料源調整格式時也要跟著改。 |
| 6 | 發言人不用再逐一開網站抄數字，開頁面就能拿到當日現成的報告文字。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 這個小工具運作時是排程與資料抓取，沒有用 AI（AI 只用在探查資料來源、開發與除錯），所以說明文字不寫『AI』。
- 案例的限制：成交量口徑可能與人工查詢有落差、原油為每日參考價、部分資料源非官方 API，第 5 格已呈現。
- 不要在畫面上出現具體股價、指數或匯率數字，一律用色條與圖示表示。
- 漫畫裡的『總裁』不畫出真人，只用一個簡單的訊息視窗表示，避免出現真實人物。
- 案例若已有封面圖或截圖，漫畫放在『執行成果、產生價值』後面，不取代它們。

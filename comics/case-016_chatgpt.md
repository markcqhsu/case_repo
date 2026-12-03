# case-016 包材減碳效益計算機：ChatGPT 手動製作用 prompt（瓶仔版）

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
Scene: a sales office desk. Xiao Li, acting as a salesperson, sits with a thick pile of documents, a calculator and a scribbled notepad (only scribbles), searching through several folders for emission factor tables, looking stressed. A customer, clearly a different person in a business suit holding a tablet, waits on a video call icon on the monitor with an expecting look. Lao Chen stands behind with a worried look. Ping-zai is not in this panel. Mood: slow to find factors, afraid of miscalculating, hard to reply fast.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: an office desk with a laptop. Xiao Li looks at a simple online calculator page made of two big tab buttons with icons, a lightweight bottle icon and a swap-arrows icon, and a few input boxes drawn as grey bars. Ping-zai stands on the desk next to the laptop pointing at the two tab buttons like a guide. Lao Chen leans in with interest. Mood: a spark of an idea, two simple modes.
No text, letters, numbers or logos anywhere.

## 第 3 格：做法

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: a close view of Xiao Li's hands entering values on the laptop: input boxes for weights and quantities drawn as grey bars, a dropdown list of material icons (a bottle, a cap, a label roll) for built-in factors, and a small pencil icon for custom input. Ping-zai sits on the desk holding a small ruler prop beside the bottle icon. Lao Chen watches. Mood: simple, choosing built-in values or typing your own.
No text, letters, numbers or logos anywhere.

## 第 4 格：做法（續）

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: the laptop shows a result area with a large leaf icon, a breakdown table of grey bars, and a small box icon showing conversion to cartons. Xiao Li copies the result with a copy icon button. A customer on a video call window nods in the corner of the monitor. Ping-zai stands on the desk next to the leaf icon. Lao Chen smiles. Mood: result and details shown at once.
No text, letters, numbers or logos anywhere.

## 第 5 格：限制

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: a meeting table where Xiao Li and Lao Chen review the result. A simple lifecycle strip drawn as a row of icons: raw material, molding, transport, with only the first raw material icon highlighted in green and the others greyed out. A small gear icon beside the factor list indicates manual updates. Ping-zai sits on the table pointing at the greyed icons. Mood: careful, this only covers the raw material stage.
No text, letters, numbers or logos anywhere.

## 第 6 格：成果

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: a sales office where Xiao Li confidently talks with the customer, a different person in a business suit, on a video call shown on the monitor, while the calculator result is visible on the laptop. Lao Chen gives a thumbs up. Ping-zai stands on the desk cheering with raised arms. Mood: quick and confident reply to the customer.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 客戶問包材改善能減多少碳排，業務得翻文件查係數、套公式，又慢又怕算錯。 |
| 2 | 把常用的算法做成線上計算機，分成輕量化與材料或工法替代兩種模式。 |
| 3 | 選內建係數，或自己輸入係數與單位，再填重量、用量與出貨數量。 |
| 4 | 系統自動算出減碳量與計算明細，也能換算出貨箱數。 |
| 5 | 目前只估算原料生產階段，不含成型與運輸；係數有更新時要自行調整。 |
| 6 | 業務可自己快速回覆客戶的減碳詢問，也統一了計算邏輯與係數來源。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 這個計算機運作時只是公式計算，沒有用 AI（AI 只用在歸納公式與協助開發），所以說明文字不寫『AI』。
- 案例的限制是只估算原料生產階段，第 5 格用生命週期圖示強調其他階段沒有包含，不要畫成完整碳足跡。
- 案例說結果與內部既有案例交叉驗證一致，但沒有節省時間的量化數字，漫畫不放任何數值。
- 計算機畫面只用輸入框色條與圖示，不要出現數字、係數或化學名稱，ChatGPT 容易亂寫文字。
- 案例若已有封面圖或截圖，漫畫放在『執行成果、產生價值』後面，不取代它們。

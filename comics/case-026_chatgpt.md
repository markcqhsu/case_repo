# case-026 報價底價檢查系統：ChatGPT 手動製作用 prompt（瓶仔版）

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
Scene: a manager's office where Lao Chen sits at a desk with a tall stack of printed order cost sheets, checking each line with a pen and a magnifying glass, looking tired. Xiao Li waits beside the desk holding more sheets. Only grey bars and scribbles on the sheets, no readable text. Ping-zai is not in this panel. Mood: tedious line-by-line review, easy to miss a low price.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: Xiao Li and Lao Chen at a desk looking at a laptop; a thought cloud above shows many different part icons (a label, a cap, a bottle) grouped under a few shared price-floor tags. Ping-zai sits on the desk pointing at the grouping cloud. Mood: an idea, group similar products and set one floor per group instead of one per item.
No text, letters, numbers or logos anywhere.

## 第 3 格：做法

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: Lao Chen at a laptop setting group floors on a simple screen made of four colored group cards (label, cap, bottle, filling service) each with a small slider and a grey bar. Xiao Li watches while holding a sheet. Ping-zai stands on the desk beside the laptop, holding a small tag prop. Mood: the manager sets a floor price per group, simple and short.
No text, letters, numbers or logos anywhere.

## 第 4 格：功能亮點

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: a monitor showing a PDF file icon being dragged into a browser window; the file is read inside the browser, shown by a small shield icon around the window to indicate the document stays on the computer. Then a short exception list appears: a few rows with small red warning flags and grey bars. Xiao Li uploads the files, Ping-zai stands on the desk pointing at the short exception list. Mood: only the abnormal items are listed.
No text, letters, numbers or logos anywhere.

## 第 5 格：核對與限制

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: Lao Chen and Xiao Li at a desk looking at an exception list with one row marked by a yellow question-mark flag for an unclassified new product, and a scanned-paper icon with a red cross to show scanned images may not work. A small single-computer icon shows settings are saved in one browser only. Lao Chen holds a pen to confirm the flagged row by hand. Ping-zai holds a small magnifying glass over the question-mark row. Mood: unknown items are marked for checking, not passed.
No text, letters, numbers or logos anywhere.

## 第 6 格：成果

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: a bright sales office where Xiao Li and a sales colleague (a clearly different person with a short bob haircut and a red scarf) check a quote on a laptop before sending it, with a green check icon beside a short exception list. Lao Chen nods approvingly in the background. Ping-zai stands on the desk holding a small flag. Mood: catching low quotes before approval, a test version in use.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 主管要逐筆核對訂單成本表上的業務報價，很花時間，也怕漏看低價。 |
| 2 | 想到把品名規格相近的產品分成群組，每組只設一個最低價。 |
| 3 | 主管依產品群組設定核准的最低銷售單價，新增料號不必重設。 |
| 4 | 一次上傳多份 PDF 在瀏覽器內解析，只列出低於底價或要確認的品項。 |
| 5 | 沒歸類的新產品會標示待確認，PDF 改版或掃描檔也可能需要調整規則。 |
| 6 | 測試版已用實際訂單驗證，業務送審前就能先發現低價報價。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 這個工具運作時是瀏覽器內解析 PDF 與比對底價，沒有用 AI；AI（Codex）只用於開發與整理規則，所以 ai_in_operation 為 false，說明文字不寫「AI」。
- 案例強調 PDF 在瀏覽器內解析、機密文件不上傳伺服器，所以第 4 格用盾牌圖示表示；不要把它畫成上傳到雲端。
- 訂單、品名、價格、底價一律用灰色色條與抽象圖示，不要出現數字或客戶名；案例中的群組數量也不放進圖裡。
- 案例目前是測試版 v0.2.0，底價設定只存在單一瀏覽器，漫畫成果格不要畫成已全面導入。
- 案例若有封面圖或截圖，漫畫放在「執行成果、產生價值」後面。

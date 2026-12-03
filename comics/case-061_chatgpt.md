# case-061 外籍員工薪資清冊離線比對工具：ChatGPT 手動製作用 prompt（瓶仔版）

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
Scene: a finance office desk covered with printed paper payroll lists and a laptop showing a spreadsheet of grey rows and columns. Xiao Li, wearing a teal work uniform and white safety helmet as usual, sits at the desk running a finger down the paper list while comparing it with the spreadsheet, rubbing his tired eyes. A blurry scanned page lies beside the keyboard with smudged marks (no readable writing). A second person, clearly a different person (a finance colleague in a beige cardigan with a ponytail), looks over with a worried frown. Ping-zai is not in this panel. Mood: tedious line-by-line checking, worried about misreads.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: the same finance office. Lao Chen, grey hair, round glasses, dark blue jacket, points at a desktop computer where an electronic filing window is open (abstract icons and grey bars only) and a printer-selection list with a PDF-document icon highlighted. Xiao Li leans in, nodding. Ping-zai stands on the desk beside the monitor, pointing at the highlighted icon like a guide. Mood: a spark of an idea, save a text-based PDF instead of an image.
No text, letters, numbers or logos anywhere.

## 第 3 格：做法

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: a Windows laptop on a desk showing a simple friendly window with three big buttons: a PDF-document icon, a spreadsheet icon and a folder icon, with a green progress bar underneath. Xiao Li clicks the folder icon with the mouse. A small padlock-and-laptop badge floats near the laptop to suggest everything stays on this machine, with no cloud or arrow leaving the computer. Ping-zai sits next to the laptop holding a tiny checklist prop. Mood: simple, offline, no command typing.
No text, letters, numbers or logos anywhere.

## 第 4 格：配對比對

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: a split view on one monitor: on the left a document page icon with rows, on the right a spreadsheet icon with rows; thin glowing lines connect matching rows between them, using an ID-card icon as the matching key. A few connected rows glow green, one pair glows orange for a difference, one row on the left has no partner and is marked with a grey question-mark icon. Xiao Li watches, pointing at the orange pair. Ping-zai stands on the keyboard holding a magnifying glass prop. Mood: precise matching by a unique ID, differences highlighted.
No text, letters, numbers or logos anywhere.

## 第 5 格：核對與限制

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: Xiao Li holds a printed image-only PDF page (blurry, scribbled lines only) and a warning dialog on the monitor with a yellow triangle icon and a stop-hand icon, telling him to get the text version. Next to it, a result list has a few items flagged with a small person-with-magnifier icon meaning needs human check. The finance colleague in a beige cardigan opens a binder of original files to check them manually. Ping-zai sits on the desk pointing at the warning icon. Mood: careful, honest limits, human checking of flagged items.
No text, letters, numbers or logos anywhere.

## 第 6 格：成果

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: a bright finance office. Xiao Li and the finance colleague in a beige cardigan look together at a laptop showing a tidy report with a pie icon and a short list of flagged rows (grey bars, a few orange marks), and a CSV/spreadsheet file icon beside it. Lao Chen stands behind them, nodding. A small package-box icon on the desk stands for the Windows release folder. Ping-zai stands in front holding a small flag. Mood: calm, satisfied, still being verified; no numbers shown.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 每月兩批外籍員工薪資，要逐筆核對清冊與 Excel，圖片版 PDF 又常讀錯字。 |
| 2 | 改從電子申報系統用 Microsoft Print to PDF 另存，就能得到可讀取文字的 PDF。 |
| 3 | 在本機選好 PDF、Excel 和結果資料夾，介面是繁體中文，不用輸入任何指令。 |
| 4 | 依居留證號一對一配對，再比對姓名、代號與金額，差異和缺漏一目了然。 |
| 5 | 圖片版 PDF 會先提示並停止；待確認項目仍要回查原始檔，人工確認。 |
| 6 | 七月清冊已測試比對成功，可匯出報表供回查；實際節省工時仍待量測。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 這個工具運作時沒有用 AI，AI（Codex）只用在協助開發與整理規則，所以說明文字不寫「AI」，瓶仔只是導覽吉祥物。
- 案例的重點限制是需要文字版 PDF、待確認項目要人工回查原件；第 5 格刻意畫出警示與人工核對，不要畫成按一下全部搞定。
- 所得清冊、薪資、證號、姓名都屬敏感資料，圖中一律只用灰色色條，不要出現真實姓名、證號或金額。
- 案例寫明尚未量測節省工時與錯誤率，且無 Python 電腦的實際驗證仍待完成，所以成果格不放任何效益數字。
- ChatGPT 容易在螢幕與紙張上亂寫文字，請提醒它只畫色塊與圖示，不要出現可讀文字。

# case-064 廢料管理追蹤平台：ChatGPT 手動製作用 prompt（瓶仔版）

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
Scene: a factory scrap yard area with bins of scrap material and a platform scale. Xiao Li, in a teal work uniform and white safety helmet, writes on a paper tag beside the scale. In the background are small desk vignettes of four other departments (a warehouse clerk, a general affairs person, an auditor, a finance person, each clearly a different person) each holding their own different-looking spreadsheet and paper stack, with question marks over their heads. Ping-zai is not in this panel. Mood: every department keeps its own version, messy and inconsistent.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: a meeting room table. Lao Chen, grey hair, round glasses, dark blue jacket, draws a simple flow diagram on a whiteboard with only arrows and icons: scale icon, label icon, warehouse icon, truck icon, linked to one shared database icon in the center. Xiao Li and two colleagues (clearly different people in light-blue shirts) watch. Ping-zai stands on the table pointing at the shared center icon. Mood: one label, one platform for everyone.
No text, letters, numbers or logos anywhere.

## 第 3 格：做法

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: beside the platform scale, Xiao Li taps a tablet on a stand showing a few big colored category buttons and a get-number button, while a small label printer next to it prints a sticker label with only a QR-style square and grey bars. A scrap bin sits on the scale. Ping-zai stands on the table beside the printer, watching the label come out. Mood: weigh, get a number, print the label right there.
No text, letters, numbers or logos anywhere.

## 第 4 格：共享庫存

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: a split scene: on the left the warehouse where a worker scans a labeled bin and a forklift moves it; on the right a general affairs office and a finance office where staff look at laptops showing the same dashboard of grey bars and inventory icons, all linked by dotted lines to one spreadsheet-style database icon in the middle. Ping-zai stands on the central desk pointing at the shared dashboard. Mood: everyone sees the same live inventory, no emails needed.
No text, letters, numbers or logos anywhere.

## 第 5 格：核對與限制

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: at the scale, Xiao Li reads the weight from the scale display (an abstract dial, no numbers) and types it into the tablet by hand, while an auditor (clearly a different person, in a grey suit with a clipboard) checks the scrap bin against the list. A warning icon floats beside a stack of old paper forms that are crossed out, meaning do not go back to offline records. Ping-zai sits on the scale platform edge pointing at the tablet. Mood: weight still keyed by humans, accuracy depends on the input, follow the platform.
No text, letters, numbers or logos anywhere.

## 第 6 格：成果

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: a bright scrap-storage area where bins carry neat labels (QR-style squares only). Xiao Li, the warehouse clerk and the auditor (clearly different people) walk through checking bins with tablets, giving thumbs-up. Lao Chen watches from the side. A wall board shows a simple calendar-style timeline with one marker for trial and one marker for planned launch (icons only, no dates). Ping-zai stands in front holding a small flag. Mood: in trial, calm progress; no numbers shown.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 廢料橫跨五個單位，各自用紙本和 Excel 記錄，同一批廢料出現好幾個版本。 |
| 2 | 統一標籤、同一平台：廢料一產生就拿到唯一編號，所有異動都記在同一處。 |
| 3 | 秤重後在網站選廢料類別取號，標籤直接列印，貼在廢料上。 |
| 4 | 庫存即時共享，出售或粉碎直接在網站辦出庫，廠務不用再寄信通知。 |
| 5 | 重量仍要人工秤重、輸入，資料正確與否看輸入端；各部門也得照平台流程做。 |
| 6 | 目前各部門在試用，預計正式上線後再補充量化成效。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 這個平台運作時沒有用 AI（Claude 只用在協助開發），所以說明文字不寫「AI」，瓶仔只是導覽吉祥物。
- 案例狀態是測試中，成果沒有量化效益；漫畫的結尾只畫試用與規劃上線，不要暗示已省下多少時間或成本。
- 廢料重量需人工秤重輸入、各部門要依平台流程操作，第 5 格刻意畫出，避免像是全自動。
- 標籤與看板只用 QR 色塊、灰色色條與圖示，不要出現可讀文字、數字或廠名。
- ChatGPT 容易把磅秤、標籤畫得很複雜，請維持簡單的工廠廢料區場景。

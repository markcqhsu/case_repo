# case-014 室內裝修驗收與缺失改善管理系統：ChatGPT 手動製作用 prompt（瓶仔版）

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
Scene: a building interior renovation site with unfinished walls, ladders and a corridor. Xiao Li holds a phone showing a crowded chat group with many small photo thumbnails and grey bars, looking confused, with printed photos and meeting notes in different piles on a temporary table. Several people, clearly different persons in hard hats and work vests (a contractor foreman and a site supervisor), each hold a different version of the paper list. Lao Chen frowns at the mess. Ping-zai is not in this panel. Mood: scattered photos and versions, progress hard to track.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: a corridor with a visible defect on a wall, such as an uneven paint area drawn only as a rough patch. Xiao Li holds up a smartphone to take a photo of the defect. Ping-zai stands on a small ladder step next to him pointing at the spot. Lao Chen watches with arms folded and an interested look. Mood: a spark of an idea, record the defect on the spot with a phone.
No text, letters, numbers or logos anywhere.

## 第 3 格：做法

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: a phone screen close to Xiao Li's hands showing a simple mobile web page: a photo thumbnail, a dropdown icon, a status tag in a colored block and grey bars. Beside him a laptop shows a table of defect items with before and after photo thumbnails. Ping-zai sits on a toolbox beside the laptop pointing at the photos. Lao Chen glances over. Mood: neat, clear status per defect.
No text, letters, numbers or logos anywhere.

## 第 4 格：做法（續）

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: a construction corridor where a contractor worker, clearly a different person in an orange vest, takes a photo of a repaired wall with a phone to report the improvement. A supervisor in a blue vest and glasses checks it on a tablet, with a green approve icon. Ping-zai stands on a box beside them holding a small clipboard prop. Xiao Li watches from behind. Mood: repair reported, then reviewed in order.
No text, letters, numbers or logos anywhere.

## 第 5 格：核對與限制

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: a corridor where Xiao Li checks the phone screen carefully before sending, and a small signal-bars icon on the phone shows only one weak bar with a pause symbol. Ping-zai sits on a toolbox nearby pointing at the signal icon. Lao Chen looks at a tablet on which two separate piles of folders represent test data and formal data kept apart. Mood: careful, make sure the photo and the submission are right.
No text, letters, numbers or logos anywhere.

## 第 6 格：成果

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: an office meeting table with a laptop showing a neat report page made of photo thumbnails and grey bars, and a printed Word-style document beside it. Xiao Li, Lao Chen, the contractor, the supervisor and a building owner representative in a suit, clearly different people, review the same page together. Ping-zai stands on the table cheering. Mood: everyone looking at the same record, closure achieved.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 驗收缺失散在 LINE 群組、照片和會議紀錄裡，大家手上的版本都不一樣。 |
| 2 | 現場看到缺失，直接用手機拍照、填說明，集中記在同一個系統裡。 |
| 3 | 手機選照片、自動壓縮上傳，缺失的前後照片、說明與處理狀態都放在同一處。 |
| 4 | 施工單位回報改善，重點監造先確認，再由業主驗收簽核。 |
| 5 | 現場拍照上傳需要穩定網路，送出前仍要確認照片與結果；正式與測試資料也要分開。 |
| 6 | 各方在同一筆紀錄上回報確認，驗收紀錄與缺失改善報告也能匯出成 Word 文件。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 這個系統運作時沒有用 AI（AI 只用在協助需求整理、開發與測試），所以說明文字不寫『AI』。
- 案例的第一版僅處理室內裝修及參觀走道驗收，漫畫場景請畫室內走道，不要畫成大型工地或戶外。
- 網路不穩與資料分開是案例的限制，第 5 格以訊號小圖示呈現，不要畫成不需網路。
- 手機與電腦畫面只用圖示、縮圖與灰色色條，不要出現文字、人名或專案名。
- 案例若已有封面圖或截圖，漫畫放在『執行成果、產生價值』後面，不取代它們。

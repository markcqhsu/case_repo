# case-043 外銷COA 自動建立：ChatGPT 手動製作用 prompt（瓶仔版）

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
Scene: a quality-assurance office. Xiao Li sits among stacks of papers and barcode printouts (abstract stripes only), typing shipping details into a document by hand with several different customer templates open on a monitor as colorful tiles. A clock icon and sweat drops show it takes a long time; a few tiles have small question-mark icons. Ping-zai is not in this panel. Mood: heavy, error-prone manual work.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: Xiao Li stands at a warehouse dock holding a barcode scanner and a tablet, scanning a carton; a data file icon (text document icon) floats out from the scanner. Ping-zai stands on a pallet near him, pointing at the file icon. Lao Chen stands behind with a clipboard, nodding. Mood: capture shipping data once, let the program load it.
No text, letters, numbers or logos anywhere.

## 第 3 格：做法

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: a split-view scene: on the left a folder icon holding many template files in different colors, with a magnifying glass picking the one that matches a product; on the right a small Python tool window with arrows from three sources: a shipping data file, an inspection database icon and a spreadsheet of extra measurements, all merging into one document. Xiao Li watches the monitor, Ping-zai sits beside the monitor pointing at the merging arrows. Mood: data from three places combined automatically.
No text, letters, numbers or logos anywhere.

## 第 4 格：自動產出

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: Xiao Li at his desk with two monitors, which show document layouts that differ for each customer (grey bars and table-grid icons only, no readable text), one in a word-processor style and one in a spreadsheet style. A small PDF icon waits at the side with an arrow. Ping-zai stands on the desk holding a small stopwatch. Mood: documents produced in the right format for each customer.
No text, letters, numbers or logos anywhere.

## 第 5 格：核對與限制

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: Xiao Li and Lao Chen review a document on the monitor side by side, Xiao Li pointing at rows with a pen while Lao Chen holds a checklist. Nearby, a folder with misplaced file icons and a spreadsheet with a warning triangle suggest the data files must keep a fixed format and templates must be stored correctly. Ping-zai sits on the desk holding a magnifying glass prop. Mood: careful human check before conversion to PDF.
No text, letters, numbers or logos anywhere.

## 第 6 格：成果

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: a bright office. Xiao Li gives a thumbs-up beside a monitor, a pile of finished PDF document icons beside him. Lao Chen smiles; a second staff member (clearly a different person, in a teal uniform with a green cap) pins a world-map icon with a few pins on the wall to suggest overseas customers. A small calendar with a few unfinished items suggests two products are still in development. Ping-zai stands in front holding a small flag. Mood: partially rolled out, progress continuing.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 外銷 COA 每個客戶格式不同、資訊又多，人工逐份登打又慢，箱號和流水號常出錯。 |
| 2 | 出貨資訊從現場條碼取得後存成檔案，直接讓程式載入，不再用手輸入。 |
| 3 | 程式整合出貨檔、IRP 檢驗數據和額外量測的 Excel，再依產品料號從範本資料夾找出客戶專屬範本。 |
| 4 | 依客戶需求自動產出 Word 或 Excel 格式的英文版 COA，確認後再轉成 PDF。 |
| 5 | 出貨檔格式要固定、範本要放對位置，內容經同仁確認無誤後才轉 PDF。 |
| 6 | 已支援多家外銷客戶的專屬格式，製作時間明顯縮短；另有兩種產品仍在開發中。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 這個工具是 Python 自動化程式，運作時沒有用 AI（Claude 只用在協助寫程式與除錯），所以說明文字不寫「AI」。
- 案例目前是「部分上線」，尚有 2 種產品開發中，第 6 格已刻意保留這個狀態，不要畫成全部完成。
- 案例寫到每份從至少 30 分鐘縮到約 5～7 分鐘，caption 不放具體數字；客戶名稱、PO 碼、箱號都不畫進圖裡。
- 文件與範本畫面請只用灰色色條與圖示，ChatGPT 容易自己生出文字，請檢查。

# case-006 COA 製作與寄送自動化流程：ChatGPT 手動製作用 prompt（瓶仔版）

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
Scene: a quality assurance office: Xiao Li sits at a desk with a monitor showing a spreadsheet and a stack of document pages, with a mail window half open and a list of recipient names as grey bars. His shoulders sag as he sends emails one by one; a pile of finished folders in different colours sits in front of him. Ping-zai is not in this panel. Mood: repetitive, error-prone, many customers.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: the same office. Lao Chen points at a whiteboard sketch where icons flow in sequence: a delivery truck, a document, a folder, an envelope. Xiao Li nods with a lightbulb above his head. Ping-zai stands on the desk like a guide, pointing at the first icon. Mood: an idea, standardise the whole flow.
No text, letters, numbers or logos anywhere.

## 第 3 格：做法

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: a computer screen with a simple flow diagram: a spreadsheet icon becomes a document icon through a gear. Xiao Li confirms the shipping figures on a clipboard with a pen while checking a warehouse sheet with abstract numbers as grey bars. Ping-zai sits on the desk beside the monitor, watching the documents pile up. Mood: careful preparation.
No text, letters, numbers or logos anywhere.

## 第 4 格：功能亮點

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: a monitor showing a workflow canvas of connected nodes: a folder, a list, an envelope and a send arrow. Xiao Li places COA files into customer-named folders and clicks a run button. Letters with attachment clips fly out toward different small person icons, some marked as copy recipients. Ping-zai stands on the desk with one hand raised toward the run button. Mood: smooth batch sending.
No text, letters, numbers or logos anywhere.

## 第 5 格：核對與限制

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: a meeting corner where Xiao Li and Lao Chen review a checklist board with empty tick boxes and icons of a calendar, an inbox, a folder and an envelope. A clearly different person, a quality manager in a white lab coat with glasses, holds a COA document and points at it. Ping-zai sits on the table next to the checklist board, looking thoughtful. Mood: serious, double checking before running.
No text, letters, numbers or logos anywhere.

## 第 6 格：成果

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: the quality office afterwards: Xiao Li relaxes with tea, a short list of finished tasks on the wall, while a clearly different person, a customer service colleague in a red cardigan, holds a phone and smiles because the customer replied happily. Lao Chen gives a thumbs-up. Ping-zai stands on the desk next to the monitor, happily waving. Mood: efficient, reliable, easy to hand over.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 品保人員要整理出貨資料、製作 COA，再一封一封查收件人、寄給客戶，重複又容易出錯。 |
| 2 | 把製作和寄送整理成標準流程，用程式產生 COA，再用 n8n 負責寄信。 |
| 3 | 確認出貨日期與數量後，程式把出貨單整理成資料，再自動產生對應的 COA。 |
| 4 | COA 依客戶放進資料夾，n8n 讀取收件人清單，自動附上檔案並寄給主要與副本收件人。 |
| 5 | 執行前要確認出貨資料、COA 內容、資料夾名稱和收件人清單都是對的，流程不取代專業確認。 |
| 6 | COA 寄送更有效率、也較不容易出錯，清單建好後可重複使用，交接起來更容易。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 本流程使用 Python 與 n8n 自動化，運作時沒有使用 AI，因此 caption 不提 AI。
- 第 5 格呈現案例最重要的限制：出貨資料、COA 內容、收件人清單等仍需人工確認，且新增客戶要同步更新清單。
- 案例沒有量測具體省了多少時間，因此 caption 不放數字。
- 信件與 COA 文件請只用灰色線條與圖示，避免畫出可讀文字或真實客戶名稱。
- 品保主管與客服同事是不同於主要角色的人物，請維持穿著區別。

# case-060 東南亞六國多語言績效考核系統：ChatGPT 手動製作用 prompt（瓶仔版）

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
Scene: an HR office. An HR staff member (clearly a different person, beige cardigan) sits surrounded by stacks of printed forms and several open laptop windows with spreadsheets and form icons, copying data between them with sweat on her brow. A phone on the desk is ringing. Xiao Li holds a paper form and a supervisor (clearly a different person, in a grey suit) waits holding a list. Lao Chen looks worried. Ping-zai is not in this panel. Mood: copy-paste between forms, chasing progress by hand.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: the same office. Xiao Li sketches on a whiteboard a simple flow: a central spreadsheet icon in the middle, a phone web page icon on the left for employees, a supervisor icon on the right and several small factory icons at the bottom. Lao Chen nods. Ping-zai stands on the table pointing at the central icon. Mood: one central back office, one entrance for staff and supervisors.
No text, letters, numbers or logos anywhere.

## 第 3 格：員工自評

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: a production area break corner. A line worker (clearly a different person, orange cap and grey uniform) uses a smartphone to log in with a small key icon and a keypad icon, no company email needed; the screen shows a personal list of items with sliders drawn as abstract bars and a language switch icon (globe). A few world-language icons float nearby (abstract speech bubbles of different colors, no text). Xiao Li helps. Ping-zai stands on the bench watching the phone. Mood: easy to fill in, in my own language.
No text, letters, numbers or logos anywhere.

## 第 4 格：主管評核

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: a supervisor's desk with a laptop. Three supervisors (clearly different people: green shirt, blue shirt and a grey suit) are shown as three stacked small portrait icons in sequence with arrows going from first to second to third. The screen shows the employee's self-evaluation and a comment area, and a small translate icon (two speech bubbles). Xiao Li looks on. Ping-zai points at the arrows. Mood: scored one level after another, each independent.
No text, letters, numbers or logos anywhere.

## 第 5 格：核對與限制

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: an IT and HR planning table. Xiao Li and an HR staff member (clearly a different person, beige cardigan) check a spreadsheet back office with its column headers shown as grey bars, with a lock icon on each factory file and a small wrench-and-rocket icon showing that changes need redeploying. A translated comment on the screen has a small magnifier beside it for checking the original meaning. Lao Chen points at it. Ping-zai holds a clipboard. Mood: back-office fields must stay stable, permissions per factory, translation needs a human check.
No text, letters, numbers or logos anywhere.

## 第 6 格：成果

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: a bright office. A wall screen shows a map of several small factory icons around a central one with arrows going outward only (one direction) and each with a small progress bar made of colored segments. The HR staff member (clearly a different person) and Lao Chen look at it. Xiao Li gives a thumbs-up. Ping-zai holds a small flag. A tiny label-less test-tube icon sits in the corner to show that testing and fixing continue. Mood: working version, still being tested. No numbers.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 考核散在 Excel、表單和人工整理之間，HR 要不斷複製貼上、追進度。 |
| 2 | 想法是用 Google 表格當後台，做一個網頁入口，員工和主管都從這裡進出。 |
| 3 | 沒有公司信箱的員工，用工號和 PIN 登入，用熟悉的語言填寫自評。 |
| 4 | 第一、二、三階主管依序獨立評分，評語還可以按需要翻譯。 |
| 5 | 後台欄位不能亂改、各廠權限要分開設定，翻譯的評語主管仍要核對原意。 |
| 6 | 可操作版本已完成並持續試填修正；節省多少工時，還需要量化確認。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 這個系統運作時沒有用 AI（AI 只協助開發程式、文件和翻譯資源），所以說明文字不寫「AI」，瓶仔只是導覽吉祥物。
- 案例狀態是「已完成可操作版本，持續試填與修正中」，六國正式上線與工時效益尚未確認，第 6 格刻意畫成進行中，不暗示已全面上線或有節省數字。
- 畫面只用圖示、色條與抽象語言氣泡，不要出現任何文字、語言名稱、員工姓名、分數或 PIN；ChatGPT 容易自己加字。
- 各階主管與員工要畫成明顯不同的人，避免被畫成同一個人。
- 漫畫放在「執行成果、產生價值」後面，不取代案例原有的圖片。

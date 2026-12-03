# case-001 QR Code 瓶蓋互動展示系統：ChatGPT 手動製作用 prompt（瓶仔版）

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
Scene: a customer meeting room with a long table, a projector showing abstract slide shapes and a few printed brochures with bottle pictures. Xiao Li, a salesperson, stands explaining with hand gestures while a clearly different person, a customer in a grey business suit with short black hair, tilts his head in confusion with a question mark above him. Lao Chen sits at the end of the table, frowning slightly. Ping-zai is not in this panel. Mood: hard to explain a feature with slides alone.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: a small office desk with a plastic bottle sample whose cap has a square QR-style pattern on top, next to a laptop showing an abstract web page of colored blocks. Xiao Li holds the bottle up with a bright idea expression; Lao Chen nods approvingly beside him. Ping-zai stands on the desk next to the laptop, pointing at the bottle cap like a friendly guide. Mood: a spark of an idea, let customers scan it themselves.
No text, letters, numbers or logos anywhere.

## 第 3 格：做法

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: a bright exhibition booth with a table displaying several bottles with QR-pattern caps in a neat row. Xiao Li holds a bottle toward a customer, a clearly different person: a woman with a bob haircut in a navy blazer, who points her smartphone at the cap. The phone shows a simple colorful page of blocks and a green check icon. Ping-zai sits on the table beside the bottles, waving at the customer. Mood: curious, hands-on, friendly.
No text, letters, numbers or logos anywhere.

## 第 4 格：功能亮點

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: a close view of the booth table: the same woman customer scans the same bottle cap a second time, and her phone now shows an amber warning-style icon (an exclamation mark symbol only) while a first phone nearby still shows the green check. Xiao Li smiles and points at the second phone. A small row of three flag-colored buttons on the phone suggests language switching. Ping-zai stands next to the phone, holding up one hand like making a point. Mood: aha moment, understanding that each code works only once.
No text, letters, numbers or logos anywhere.

## 第 5 格：核對與限制

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: a meeting room where Lao Chen and Xiao Li sit across from a clearly different person, an IT staff member with glasses and a grey hoodie holding a laptop. On the table are a checklist board with empty tick boxes and abstract icons of a shield, a database cylinder and a server. Ping-zai sits on the table next to the checklist board, with a thoughtful look. Mood: serious, this is only a demo version and real projects need more checks.
No text, letters, numbers or logos anywhere.

## 第 6 格：成果

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: a sales visit scene in a customer office: the businessman customer from the first panel now smiles while holding a bottle sample and his phone, shaking hands with Xiao Li; Lao Chen watches proudly from behind. A tidy case of sample bottles sits on the table. Ping-zai stands on the table beside the sample case giving a thumbs-up. Mood: understanding, a smooth conversation, willing to discuss next steps.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 業務只能靠簡報和口頭說明 QR Code 瓶蓋，客戶很難想像「一瓶一碼」到底怎麼用。 |
| 2 | 想到做一個測試網站，搭配塑蓋廠做的實體瓶蓋樣品，讓客戶現場掃碼體驗。 |
| 3 | 客戶用手機直接掃瓶蓋，不用安裝 App，第一次掃碼就看到完整的互動頁面。 |
| 4 | 同一個碼再掃一次會出現已使用的提示，還能切換中文、英文或泰文介面。 |
| 5 | 這只是展示用測試版，正式導入還要評估個資、防複製、資料庫、流量與維運等問題。 |
| 6 | 業務從「說明功能」變成「直接展示」，客戶更容易理解，也更願意提出後續需求。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 本案例的網站運作時沒有使用 AI，AI（Claude）只用在協助開發網站與整理需求，因此所有說明文字都不提 AI。
- 瓶蓋上的 QR Code 與手機畫面只用抽象方塊表示，請避免讓 ChatGPT 畫出可讀的文字或真實可掃的條碼。
- 案例的限制是這只是展示用測試版，第 5 格刻意畫成與資訊人員檢查風險項目，不要畫成可直接正式上線。
- 客戶為不同於主要角色的人物（西裝男性、藏青外套女性），請維持穿著區別。
- 若案例已有封面圖或截圖，漫畫放在「執行成果、產生價值」之後，不取代它們。

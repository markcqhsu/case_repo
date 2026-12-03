# case-008 LINEBOT 應用 : 推播功能與資料即時查詢：ChatGPT 手動製作用 prompt（瓶仔版）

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
Scene: a quality assurance office where Xiao Li sits at a desk with a smartphone showing a busy group chat full of speech bubble shapes (no readable text), while typing reminders manually on a keyboard. Several phones on the desk blink with notification dots. Lao Chen is out of focus in the background, looking at a wall calendar. Ping-zai is not in this panel. Mood: overwhelmed by manual reminders and repeated questions.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: an office where Xiao Li and Lao Chen look at a whiteboard sketch: a chat bubble icon on the left, linking to two branches, a clock-and-bell icon and a database cylinder icon. Ping-zai stands on the desk pointing at the whiteboard. Mood: an idea, one bot with two paths, push reminders and instant lookup.
No text, letters, numbers or logos anywhere.

## 第 3 格：做法

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: a close view of a phone held by a person in a group chat: bubbles with small bell and calendar icons arrive on schedule, one with a document attachment icon. Behind the phone, a monitor shows a workflow canvas of connected nodes with a clock node. Xiao Li smiles. Ping-zai sits beside the monitor, pointing at the clock node. Mood: automatic, on time.
No text, letters, numbers or logos anywhere.

## 第 4 格：功能亮點

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: a factory floor: a clearly different person, a line operator in a grey uniform and cap, holds a phone showing a menu of four product-type icons (plastic cap, aluminium cap, claw cap, PET bottle) as tiles; below, a reply card with a picture thumbnail, a few grey bars and a lightbulb icon. Xiao Li stands beside him pointing. Ping-zai stands on a nearby machine base, watching. Mood: quick help on site.
No text, letters, numbers or logos anywhere.

## 第 5 格：核對與限制

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: a meeting corner where Lao Chen and a clearly different person, a quality engineer in a white lab coat with glasses, review a checklist board with empty tick boxes and icons of a database cylinder, a clock and a wrench next to a phone showing a reply card. Xiao Li updates data on a laptop. Ping-zai sits on the table next to the checklist board, looking thoughtful. Mood: serious, bot suggestions are not the final answer.
No text, letters, numbers or logos anywhere.

## 第 6 格：成果

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: the QA office: Xiao Li relaxes with a cup of tea while the group chat on a monitor shows tidy bubbles with bell icons arriving by themselves, and a coworker in a green shirt, clearly a different person, smiles at his phone. Lao Chen gives a thumbs-up. Ping-zai sits on the desk, happily waving. Mood: calm, information reachable anytime.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 品保單位要在 LINE 群組手動發提醒、回報，還要隨時回答班表、分機和異常排除的詢問。 |
| 2 | 規劃兩個做法：LINE Bot 搭配 n8n 主動推播，另一個搭配雲端資料庫即時查詢。 |
| 3 | n8n 依排程推播待辦、會議提醒與每日回報，輸入指定關鍵字也能查班表與分機。 |
| 4 | 現場人員用選單點產品類別，bot 結合 AI 查雲端資料庫，回覆可能原因、對策和參考圖片。 |
| 5 | 資料庫要持續更新，規則要調整避免誤發，實際的異常排除仍要專業人員確認。 |
| 6 | 目前已在品保群組實際使用，減少手動發訊息和逐一回覆，同仁隨時用 LINE 就能查到。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 案例方案二整合 LLM 語言模型，運作時有使用 AI，因此 ai_in_operation 為 true。方案一的 n8n 推播則沒有用 AI。
- 第 5 格呈現案例限制：資料庫要持續維護、觸發規則需調整、異常排除仍須專業人員確認。
- 案例目前是雛型，已在品保群組使用，成果沒有量化數字，caption 不放數字。
- 聊天畫面與選單請只用圖示和色塊，不要出現可讀文字或真實人名。
- 現場作業員與品保工程師是不同於主要角色的人物，請維持穿著區別。

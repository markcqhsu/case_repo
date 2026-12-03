# case-032 製造執行系統整體規劃草案（HCFD MES — Full System Draft）：ChatGPT 手動製作用 prompt（瓶仔版）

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
Scene: a factory office with a large whiteboard covered in hand-drawn schedule boxes and sticky notes. Xiao Li holds several paper forms and a spreadsheet printout, walking between a printing machine and an assembly area to collect numbers by hand. Lao Chen stands with arms crossed, looking at the messy board with a frown. Different departments are suggested by small colored tape on the floor. Ping-zai is not in this panel. Mood: information scattered, slow and not real-time.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: a meeting table with a large sheet of paper showing a big system map of eleven rounded boxes connected by arrows (only icons: calendar, queue, wrench, chart, warning triangle, no text). Lao Chen and Xiao Li lean over it while an AI assistant is shown as a chat-bubble icon on a laptop. Ping-zai stands on the table pointing at the map. Mood: plan the whole picture first before building anything.
No text, letters, numbers or logos anywhere.

## 第 3 格：做法

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: a laptop and a tablet showing interface drafts: a grid of module tiles with simple icons for scheduling, machine queue, job route, operator run, quality and defects, downtime monitor, reports. Xiao Li sketches a wireframe on paper beside the laptop. Ping-zai sits on the laptop edge giving a thumbs-up. Lao Chen points at one tile. Mood: designing the interface draft module by module.
No text, letters, numbers or logos anywhere.

## 第 4 格：看板

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: a wall-mounted dashboard draft shown in three alternative layouts side by side: a row of station columns with small job cards, a wall of machine tiles with status lights, and a list with the biggest bottleneck highlighted at the top in red. Xiao Li compares the three layouts holding a tablet. Ping-zai stands in front, pointing a small pointer stick toward the middle layout. Mood: choosing the layout that suits each use case. No text or numbers.
No text, letters, numbers or logos anywhere.

## 第 5 格：核對與限制

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: a factory machine with a small touch panel (HMI) in front; Xiao Li holds a network cable and a puzzled look while a different, older touch panel of another brand sits on a second machine. In the background a dotted line from the machines to a server box is drawn as an unfinished broken line with question mark icons. Lao Chen scratches his head holding a checklist. Ping-zai stands near the broken dotted line, holding a small connector plug. Mood: still a draft, real data and machine connection remain to be built, compatibility needs planning.
No text, letters, numbers or logos anywhere.

## 第 6 格：成果

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: a bright planning room with a wall poster of a staircase-like roadmap: first steps done in solid color, later steps dashed. Lao Chen and Xiao Li shake hands in front of it, with a second colleague (clearly different person, woman in a navy vest with glasses) taking notes. Ping-zai stands on the table next to a rolled blueprint. Mood: a clear blueprint to build in stages with real data.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 排程、工時、在製品和停機資訊多靠人工填報與 Excel，各部門之間沒有統一的即時平台。 |
| 2 | 先不一次開發大系統，而是先訪談需求，把完整系統的模組範圍規劃出來。 |
| 3 | 依序規劃排程、機台佇列、現場操作、品質缺陷、稼動停機和報表等模組的介面草案。 |
| 4 | 生產總覽看板先設計了三種呈現方式，用草稿資料驗證，看哪一種最適合現場。 |
| 5 | 目前只是介面草案與草稿資料，尚未串接真實生產資料，不同品牌的機台面板還要另外規劃。 |
| 6 | 完成 11 大模組的規劃與介面草案，成為之後分階段實作與串接資料的參考藍圖。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 這個案例是**系統規劃與介面草案**，不是已上線的系統，漫畫要讓人看出「還在草案階段」，第 5 格刻意畫出尚未串接資料的缺口。
- AI 只用在協助需求訪談、規劃與設計草案，MES 介面本身運作時沒有用 AI，所以 caption 不寫「AI」（第 2 格 scene 的 AI 對話圖示只是呈現開發過程）。
- 機台連網（HMI、MQTT）與不同品牌面板是案例的限制，不要畫成已經連好；也不要放真實機台編號或實際數值。
- 看板三種框架（站別、機台牆、瓶頸優先）請畫成抽象色塊與圖示，不要讓 ChatGPT 生出可讀的文字。
- 案例若已有封面圖，漫畫放在「執行成果、產生價值」後面，不取代它。

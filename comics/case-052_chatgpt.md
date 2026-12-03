# case-052 鄰氯苯酚樣品送驗鋁箔防逸散包裝指引：ChatGPT 手動製作用 prompt（瓶仔版）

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
Scene: a chemistry lab bench near a loading dock. A small glass sample bottle sits on the bench with faint wavy smell lines rising from it (abstract wavy lines only). Xiao Li, wearing safety glasses and gloves over his teal work clothes, wrinkles his nose and holds a loose zip bag and a roll of tape, unsure how to pack it. A courier (clearly a different person, brown uniform and cap) waits at the door with a parcel cart. Ping-zai is not in this panel. Mood: smell leakage worry, no clear packing method.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: a lab corner with a fume hood. Lao Chen, Xiao Li and Ping-zai stand around a table with a laptop showing a chat window, a small checklist of tick boxes made of grey bars and a sketch of nested layers (bottle, bag, foil, bag, box). Xiao Li points at the layered sketch. Ping-zai stands on the table next to the laptop looking at the sketch. Lao Chen nods. Mood: an idea, protect the sample in layers and explain it with picture cards.
No text, letters, numbers or logos anywhere.

## 第 3 格：做法一

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: inside a ventilated hood, Xiao Li in safety glasses, gloves and lab coat tightens a screw-cap glass sample bottle with a gasket ring visible, then slides it into a first chemical-resistant zip bag and seals it. Wavy smell lines are contained. Ping-zai stands on the bench edge giving a thumbs-up. A small exhaust airflow arrow icon shows ventilation. Mood: careful, protected, step by step.
No text, letters, numbers or logos anywhere.

## 第 4 格：做法二

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: a packing table. Xiao Li wraps the sealed bag completely in aluminum foil, folding the seams inward, then slides it into a second zip bag and places it in a rigid shipping box padded with cushioning material. A series of five abstract picture cards in a row on the wall shows the nesting order with simple icons. Ping-zai stands next to the box holding up a cushioning piece. Lao Chen watches. Mood: layered wrapping, tidy and protected.
No text, letters, numbers or logos anywhere.

## 第 5 格：核對與限制

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: a lab desk. Xiao Li sniffs cautiously near a finished package while a red question-mark icon floats up; he looks at the bottle cap and gasket instead of adding more foil. On the desk are an SDS-style document icon with a stack of pages, a shipping rules folder and a phone call to the courier. Lao Chen points at the folder, reminding to check regulations. Ping-zai stands beside the folder. Mood: foil is only an extra layer, check the bottle and shipping rules first.
No text, letters, numbers or logos anywhere.

## 第 6 格：成果

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: a shipping area. A neat finished package with a hazard-icon sticker (abstract diamond shape, no text) sits on a cart, ready for the courier (clearly a different person, brown uniform) who nods. On the wall hangs a set of picture cards showing the packing order. Xiao Li gives a thumbs-up. Lao Chen smiles and Ping-zai stands on the cart beside the package holding a small flag. Mood: a standard method everyone can follow, calm and safe. No numbers.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 要送驗的樣品有氣味，包裝方式不統一，現場不知道怎麼包才安心。 |
| 2 | 想法是用多層包裝防護，並用圖卡把步驟講清楚，讓大家一看就懂。 |
| 3 | 在通風處穿好防護具，旋緊玻璃樣品瓶，再放進第一層密封袋。 |
| 4 | 鋁箔完整包覆、接縫向內折，再套第二層密封袋，放進硬質外盒並固定。 |
| 5 | 鋁箔只是輔助阻隔；仍聞到氣味要先檢查瓶蓋和墊片，並確認運輸規定。 |
| 6 | 完成標準包裝流程與圖卡，現場人員可以照圖示一致執行。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 案例重點是「不使用吸附材料」的多層包裝；漫畫第 3、4 格依序畫瓶、袋、鋁箔、外袋、硬質外盒，請 ChatGPT 不要多畫吸附材料。
- 第 5 格刻意呈現限制：鋁箔不能取代瓶子本身的密封，並要確認 SDS 與運輸規定。
- 瓶身、標示、圖卡一律用抽象圖樣，不要出現化學品名稱或危害文字；ChatGPT 容易自己加字，請提醒。
- 現場人員必須穿戴護目鏡與手套並在通風處作業，容易被畫漏。
- 案例有宣導圖卡，漫畫放在「執行成果、產生價值」後面，不取代它。

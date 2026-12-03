# case-059 風險地圖熱力圖分析：ChatGPT 手動製作用 prompt（瓶仔版）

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
Scene: a factory manager's office. Lao Chen sits in front of a long stack of paper audit records and a table full of small text-like grey rows on a screen, rubbing his forehead, trying to guess where findings gather. A wall plan of the factory floor hangs behind him with no markings. Xiao Li brings another folder. Ping-zai is not in this panel. Mood: records everywhere, no way to see where problems are concentrated.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: the same office. A floor plan of the factory is on the desk and Xiao Li puts a small colored sticker on it, then a laptop beside him shows a simple plan view with a soft glow spot. Ping-zai sits on the desk pointing at the glow. Lao Chen looks up with interest. Mood: spark of an idea, show findings on the factory map.
No text, letters, numbers or logos anywhere.

## 第 3 格：做法

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: a laptop screen with a simple tool: a spreadsheet icon with an arrow loading into a page that shows a factory floor plan, and small dots appearing on spots on the plan. Xiao Li operates the laptop. Ping-zai stands next to it holding a small spreadsheet icon card. Lao Chen watches. Mood: load the exported file and the dots land on the map.
No text, letters, numbers or logos anywhere.

## 第 4 格：熱力圖

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: a large screen showing the factory plan with a heat map: a few spots glow from light yellow to deep red, with the deepest color near one machine area and two lighter spots, drawn as soft color blobs, no numbers or text. Lao Chen points at the deepest area, smiling. Xiao Li nods beside him. Ping-zai stands on the table pointing at the red spot. Mood: hot spots seen at a glance.
No text, letters, numbers or logos anywhere.

## 第 5 格：核對與限制

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: Xiao Li compares the heat map on a laptop with an actual floor plan on paper; a few dots sit in the wrong place with small question-mark icons because the location records do not match. A small icon of a moved machine and a rolled-up updated plan sits nearby. Lao Chen points at the dots. Ping-zai holds a magnifying glass over the dots. Mood: check that the locations really match the map, and heat shows counts not severity.
No text, letters, numbers or logos anywhere.

## 第 6 格：成果

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: a bright meeting room. The heat map is shown on a wall screen, Lao Chen and a colleague (clearly a different person, in a teal uniform) discuss which area to focus on, with Lao Chen pointing at the deepest spot. Xiao Li gives a thumbs-up. Ping-zai holds a small flag. A small test-tube-like icon on the corner of the screen shows a test version. Mood: promising test version, impact not yet verified. No numbers.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 稽核缺失只是一筆筆紀錄，主管很難一眼看出缺失集中在廠區的哪裡。 |
| 2 | 想法是把缺失畫在廠區平面圖上，用顏色讓熱點自己浮現。 |
| 3 | 把稽核資料的 Excel 載入工具，缺失就依位置標示到廠區圖上。 |
| 4 | 一段期間的缺失累積疊加，次數越多顏色越深，熱點一眼就看出來。 |
| 5 | 位置記錄要對得上廠區圖，熱力圖只看次數，嚴重程度仍要搭配內容判斷。 |
| 6 | 已完成測試版，主管能直接看出缺失集中處；實際改善成效還沒驗證。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 這個工具運作時沒有 AI（AI 只協助開發程式），所以說明文字不寫「AI」，瓶仔只是導覽吉祥物。
- 案例目前是測試版本，尚無實際改善案例，所以第 6 格只畫主管討論重點區域，不暗示已經改善。
- 熱力圖只用顏色色塊，不要出現數字、圖例文字或真實廠區機台編號；ChatGPT 容易自己加字。
- 限制要畫出：位置記錄要對得上平面圖、廠區異動要更新圖、熱度代表次數不代表嚴重程度。
- 漫畫放在「執行成果、產生價值」後面，不取代案例原有的圖片。

# case-073 瓶胚／空瓶包裝數量與裝載配置預估工具：ChatGPT 手動製作用 prompt

規格與 case-074、case-075 相同：6 格、橫式、同一組角色、同一種畫風、圖中不含任何文字（文字由網站疊上去）。

## 事前準備
1. 開一個**新的** ChatGPT 對話（用能生成圖片的模型）。
2. 上傳角色設定圖：`comics/out/case-075/sheet.png`（小李、老陳、小查）。
3. 先貼「步驟 0」，等它回覆 ready，再貼第 1～6 格。
4. 兩種出圖方式擇一：
   - **A. 一格一張（建議）**：每格都要求橫式 3:2，品質最好。
   - **B. 一張含 6 格**：最後多貼一句 `Put all 6 panels in ONE image, 2 columns by 3 rows, every panel exactly the same size and the same 3:2 shape, separated by 12px plain white gutters, no outer frame, no rounded corners.` 這樣我切圖時尺寸才會一致，不會被裁到。
5. 圖裡出現文字時回它：`Remove all text, letters and numbers from the image and regenerate, keeping everything else the same.`

## 步驟 0：先貼這段（連同上傳的角色設定圖）

I uploaded a character reference sheet with three characters: Xiao Li (young staff member, teal work uniform, white hard hat, tool belt), Lao Chen (senior shift supervisor, grey hair, round glasses, dark blue jacket), and Chi-bot (small round cream mascot robot with one big magnifying-glass eye and a tiny antenna). I will ask you to draw a 6-panel comic one panel at a time. In every panel keep these three characters looking exactly like the reference sheet. Use this style every time: flat vector illustration, bold clean outlines, soft pastel palette (teal, warm orange, cream, light grey), friendly workplace humor, simple shapes, minimal background detail, wide 3:2 landscape composition (1536x1024). Absolutely no text, no letters, no numbers, no logos, no captions anywhere in the image; any screens or panels show only abstract icons, color blocks and grey placeholder bars. Reply "ready" and wait for my first panel.

## 第 1 格：痛點

Panel 1 of 6. Same three characters and style, wide 3:2 landscape.
Scene: a packing and warehouse area with stacked cartons, an empty wooden pallet and a few bottle preforms (test-tube-shaped) and round empty bottles on a table. Xiao Li stands at the table with a measuring tape around the neck, a calculator in one hand and a scribbled sheet of paper full of small box sketches in the other, looking overwhelmed. Lao Chen stands beside, holding up three fingers to ask about three different packing options (carton, pallet, container). Chi-bot is not in this panel.
Mood: tedious manual calculation, a little stress.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same three characters and style, wide 3:2 landscape.
Scene: Xiao Li opens a web tool on a tablet. On the screen, three large mode buttons sit in a row, each with only an icon and a grey bar: a carton-box icon, a pallet icon and a shipping-container icon. Chi-bot floats beside the tablet, magnifying-glass eye glowing, pointing at the buttons like a friendly guide. Lao Chen watches with a curious look.
Mood: a spark of an idea, hopeful.
No text, letters, numbers or logos anywhere.

## 第 3 格：輸入尺寸

Panel 3 of 6. Same three characters and style, wide 3:2 landscape.
Scene: close view of a large tablet screen with a simple form made of abstract input fields: small icons of a round bottle, a square bottle and a rectangular bottle (one highlighted), a ruler icon, a carton icon and a pallet icon, each next to an empty grey bar. Xiao Li's finger taps one field; a real bottle and a small carton sit on the desk beside the tablet. Chi-bot holds its magnifying glass near the form.
Mood: focused, entering measurements.
No text, letters, numbers or logos anywhere.

## 第 4 格：結果與排列示意

Panel 4 of 6. Same three characters and style, wide 3:2 landscape.
Scene: the tablet screen shows two diagrams side by side. Left: a top-view diagram, a rectangle filled with a neat grid of small circles (bottles seen from above), with a second small diagram showing a staggered arrangement. Right: a side-view diagram of stacked layers of bottles inside a box. Xiao Li and Lao Chen look at the diagrams together and nod; Chi-bot floats with a small sparkle. Use only shapes and color blocks, no readable text or numbers.
Mood: understanding at a glance.
No text, letters, numbers or logos anywhere.

## 第 5 格：提醒與現場核對

Panel 5 of 6. Same three characters and style, wide 3:2 landscape.
Scene: on the tablet a small yellow warning-triangle icon appears next to a stack diagram (the stack is a little too tall). Xiao Li looks at the warning, then at a real carton and pallet on the floor; he is test-fitting a few real bottles in the carton to double check. Lao Chen kneels beside the pallet gently pushing the stack to check its stability. Chi-bot floats with a small check-mark bubble.
Mood: careful verification, the estimate is a starting point, not the final word.
No text, letters, numbers or logos anywhere.

## 第 6 格：列印與分享

Panel 6 of 6. Same three characters and style, wide 3:2 landscape.
Scene: Xiao Li presses a print/PDF icon on the tablet; a printer in the corner outputs a sheet that shows only diagrams and grey bars. Two colleagues (one from purchasing with a clipboard, one from the warehouse in a yellow vest, both clearly different from the main characters) look at the sheet with Lao Chen. Through a big window behind them, a forklift loads a pallet toward a shipping container. Chi-bot floats holding a small flag.
Mood: sharing the plan, teamwork, calm satisfaction.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 規劃包裝時，要依瓶型、紙箱、棧板和貨櫃一項項手動換算，繁瑣又費時。 |
| 2 | 打開網頁工具，選擇紙箱、純棧板或貨櫃模式。 |
| 3 | 輸入瓶身、紙箱、棧板或貨櫃的尺寸，工具即時估算可裝數量。 |
| 4 | 結果同時附上俯視與側視的排列示意，一眼看懂怎麼排、怎麼疊。 |
| 5 | 尺寸不合理或高度不足時會提醒；預估數量仍要現場試裝確認。 |
| 6 | 確認後可列印或另存成 PDF，作為包裝規劃與討論的參考。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 這個工具是**幾何計算**，不是用 AI 推算（AI 只用在協助開發程式），所以小查在漫畫裡只是導覽小幫手，說明文字不寫「AI」。
- 案例限制寫明：結果只是幾何容量預估，實際仍須確認瓶身尺寸、公差、承重與堆疊穩定性；貨櫃模式也沒有檢核櫃門或承重。第 5 格就是為了呼應這點，請不要畫成「算完就能直接裝櫃」。
- 圖裡不放實際尺寸數字、客戶名或人名。
- 這個案例已經有畫面截圖，漫畫放在頁面「執行成果、產生價值」後面，不會取代截圖。

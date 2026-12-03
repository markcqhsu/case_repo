# case-027 宏全國際集團 THC 尾牙抽獎系統前台美化與流程優化：ChatGPT 手動製作用 prompt（瓶仔版）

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
Scene: a company year-end party venue backstage where Xiao Li operates a laptop showing a crowded control-panel style screen full of small buttons, switches and grey bars; he looks confused about what to click next. Lao Chen, the event organizer, stands nearby with a worried look. Through a gap in the curtain, a dim stage with a projector screen shows the same plain crowded screen and the audience looks bored. Ping-zai is not in this panel. Mood: the draw screen looks like a back-office tool, not suitable for the stage.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: Xiao Li and Lao Chen at a table with a laptop; a thought cloud above shows a wall of colorful prize cards, a glass lottery machine with glowing balls and a stage spotlight. Ping-zai sits on the table, excitedly pointing at the cloud. Mood: an idea, polish the front screen and keep the existing draw rules untouched.
No text, letters, numbers or logos anywhere.

## 第 3 格：做法

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: a screen showing a prize wall made of many colored prize cards in a grid, some with a small green check badge for already drawn and others empty; a big start button glows at the top. Xiao Li taps one prize card. Ping-zai stands on the table beside the laptop pointing at a green check badge. Lao Chen watches. Mood: pick a prize from the wall, clear to see which are done.
No text, letters, numbers or logos anywhere.

## 第 4 格：功能亮點

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: a large stage screen showing a glass-dome lottery machine on a base with a perfectly round glowing ball, light beams from above and gold coins spraying out; then a winners popup with several winner cards at once, shown as person icons and grey bars. Xiao Li and Lao Chen watch from the side with delight. Ping-zai stands on the table holding a tiny pair of confetti props. Mood: an exciting stage effect.
No text, letters, numbers or logos anywhere.

## 第 5 格：核對與限制

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: a table with a laptop showing a theme selector with five colored theme swatches (dark gold, neon, ice blue, candy, mint white) and a small warning icon beside a single-computer icon to show data is stored in only one browser. Lao Chen holds a printed rule sheet with a check icon to show the draw rules are unchanged, while Xiao Li tests a light theme to check that text is readable. Ping-zai holds a small magnifying glass over the laptop. Mood: animations are just visuals, rules and data still need care.
No text, letters, numbers or logos anywhere.

## 第 6 格：成果

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: a bright banquet hall in the evening with a big stage; a large projected screen shows a glowing lottery machine and a winners popup. Employees in party clothes cheer at tables, one clearly different person in a red dress holding a prize ticket jumps with joy, and Lao Chen applauds. Xiao Li operates the laptop at the side table. Ping-zai stands on the stage edge holding a small flag. Mood: festive, a test version ready for the real event.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 抽獎畫面像後台操作介面，不好判斷下一步，投影出來觀眾也看得無聊。 |
| 2 | 想法是只美化前台畫面和現場流程，原本的抽獎規則不動。 |
| 3 | 改成獎項牆，選一個獎項就開始抽，已抽完的會打上完成標記。 |
| 4 | 玻璃罩抽獎機、光束和金幣動畫上場，得獎結果一次跳出多位得獎者。 |
| 5 | 動畫與主題只是視覺效果，不影響公平；資料只存在同一台瀏覽器，要留意。 |
| 6 | 抽獎網站更有舞台感，現場觀眾看得清楚，操作人員也更順手。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 這個網站是前端抽獎系統，運作時沒有用 AI（AI／Codex 只協助改程式、整理規格與案例文件），所以 ai_in_operation 為 false，說明文字不寫「AI」。
- 畫面要表現的是美化與流程，不是改變抽獎規則；案例特別說明動畫不代表真實抽選順序，第 5 格已畫出，請不要畫成「動畫決定誰中獎」。
- 得獎者名單、獎項名稱、金額一律用灰色色條與圖示，不要出現真實姓名或獎品品牌。
- 五套主題的顏色要畫得明顯不同；ChatGPT 容易畫出文字，請提醒只用圖示。
- 案例狀態是已完成測試版本，成果格不要畫成已正式辦完活動。

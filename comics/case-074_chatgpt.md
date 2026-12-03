# case-074 雲端瓶胚射出機製程參數查詢系統：ChatGPT 手動製作用 prompt

規格與 case-075 完全相同：6 格、橫式 3:2（1536×1024）、同一組角色、同一種畫風、圖中不含任何文字（文字由網站疊上去）。

## 事前準備
1. 開一個**新的** ChatGPT 對話（建議用能生成圖片的模型）。
2. 上傳角色設定圖：`comics/out/case-075/sheet.png`（小李、老陳、小查）。整個案例 74 的 6 格都在**同一個對話**裡連續生成，角色比較穩。
3. 先貼「步驟 0」，等它回覆確認後，再一格一格貼第 1～6 格。每格都要求橫式 3:2。
4. 如果圖裡出現文字，回它：`Remove all text, letters and numbers from the image and regenerate, keeping everything else the same.`
5. 不滿意的格子只重畫那一格，不用全部重來。

## 步驟 0：先貼這段（連同上傳的角色設定圖）

I uploaded a character reference sheet with three characters: Xiao Li (young maintenance technician, teal work uniform, white hard hat, tool belt), Lao Chen (senior shift supervisor, grey hair, round glasses, dark blue jacket), and Chi-bot (small round cream mascot robot with one big magnifying-glass eye and a tiny antenna). I will ask you to draw a 6-panel comic one panel at a time. In every panel keep these three characters looking exactly like the reference sheet. Use this style every time: flat vector illustration, bold clean outlines, soft pastel palette (teal, warm orange, cream, light grey), friendly workplace humor, simple shapes, minimal background detail, wide 3:2 landscape composition (1536x1024). Absolutely no text, no letters, no numbers, no logos, no captions anywhere in the image; any screens or panels show only abstract icons, color blocks and grey placeholder bars. Reply "ready" and wait for my first panel.

## 第 1 格：痛點

Panel 1 of 6. Same three characters and style as the reference sheet, wide 3:2 landscape.
Scene: inside a PET bottle-preform injection molding workshop. A horizontal injection molding machine with a hopper and a mold clamping unit stands behind. A production schedule board on the wall shows only colored blocks (no text). Xiao Li stands holding a messy stack of printed process sheets, flipping through them with a puzzled frown. Lao Chen points at the machine as if saying the mold has just been changed. A few small test-tube-shaped plastic preforms lie on a tray in front. Chi-bot is not in this panel.
Mood: confusion, searching for the right settings, a little stress.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same three characters and style, wide 3:2 landscape.
Scene: Xiao Li sits on a stool beside the injection machine and logs in on a tablet. Chi-bot floats beside the tablet as a friendly guide, its magnifying-glass eye glowing, pointing at the screen. On the tablet screen, show four abstract selection boxes in a row, each with only an icon and a grey bar: a machine icon, a bottle-preform-with-scale icon, a mold icon and a calendar icon. Lao Chen watches from behind with a curious look.
Mood: a spark of an idea, hopeful.
No text, letters, numbers or logos anywhere.

## 第 3 格：做法（逐項縮小範圍）

Panel 3 of 6. Same three characters and style, wide 3:2 landscape.
Scene: close view of a large floating tablet screen showing four columns of cards from left to right. The first column has several cards, each following column has fewer cards, and thin arrows connect the selected card of one column to the next column, so the list clearly narrows down step by step. Cards contain only icons and grey placeholder bars. Xiao Li taps the screen with a finger; Chi-bot holds its magnifying glass over the last, shortest column. The injection machine is faintly visible in the background.
Mood: focused, narrowing down.
No text, letters, numbers or logos anywhere.

## 第 4 格：核對

Panel 4 of 6. Same three characters and style, wide 3:2 landscape.
Scene: a parameter sheet opens on the tablet (only grey bars, small gauge icons and thermometer icons, no readable text). Xiao Li holds the tablet in one hand and a printed work order in the other (grey bars only), looking from the screen to the real mold on the machine, comparing carefully. Lao Chen stands next to him holding a clipboard and nodding thoughtfully. Chi-bot floats nearby with a small check-mark icon above its head.
Mood: careful checking, not blindly trusting.
No text, letters, numbers or logos anywhere.

## 第 5 格：試調與品質確認

Panel 5 of 6. Same three characters and style, wide 3:2 landscape.
Scene: Xiao Li adjusts the control panel of the injection machine while following the steps on a small tablet clipped beside it. In front, a tray of freshly molded test-tube-shaped preforms; Lao Chen inspects one preform under a small lamp with a magnifying lens. A small indicator light on the machine is green. Chi-bot floats with a small happy sparkle.
Mood: steady, checking quality, teamwork (not instant magic).
No text, letters, numbers or logos anywhere.

## 第 6 格：留下紀錄、交班

Panel 6 of 6. Same three characters and style, wide 3:2 landscape.
Scene: end of shift. Xiao Li saves the settings that worked into the system on a tablet; a small calendar icon and a file-archive icon appear on the screen. A colleague from the next shift (young person in the same teal uniform style but with a green cap, clearly a different person) stands beside Lao Chen and looks at a wall screen with abstract version-card icons where one card has a flag mark. Chi-bot floats beside the screen holding a small flag.
Mood: knowledge handed over to the next shift, calm satisfaction.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 換模時，找不到條件相符的舊製程表，只好從頭摸索設定。 |
| 2 | 調機人員登入系統，依機台、瓶胚重量、模號與版本日期逐項選擇。 |
| 3 | 每選一項，下一欄就只列出符合前面條件的選項，範圍越縮越小。 |
| 4 | 開啟參數表後，先核對工單、實際機台與模具是否一致。 |
| 5 | 依現行程序試調並確認品質，舊設定只是參考起點。 |
| 6 | 新的可用設定留下日期紀錄，交班時能指明參考哪一版。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 本案**沒有用 AI 推算參數**，只是依條件查表。所以小查在漫畫中只是「查詢小幫手」，說明文字不寫「AI」，也不畫成它在計算參數。
- 第 5、6 格刻意不畫成「查到就調好」，與案例限制一致：歷史設定只供參考，仍要核對機台、模具與生產條件，並完成試調和品質確認。
- 不放 0.5 小時等數字（那是現場估計值），圖裡也不放實際製程參數、人名或客戶名。

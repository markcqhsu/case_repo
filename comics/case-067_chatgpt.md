# case-067 各站別不良率紀錄表：ChatGPT 手動製作用 prompt（瓶仔版）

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
Scene: a production line quality area with several workstations. Xiao Li, in a teal work uniform and white safety helmet, writes on a paper record sheet on a clipboard at a station, while on a table nearby a stack of many identical paper forms is piled up; another operator (clearly a different person, in a teal uniform with a green cap) fills another sheet. In a small office corner a clerk types the paper figures into a spreadsheet, looking tired. Ping-zai is not in this panel. Mood: lots of handwritten forms, slow retyping, risk of typos and delay.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: a small meeting corner near the production floor. Lao Chen, grey hair, round glasses, dark blue jacket, points at a tablet showing a simple online sheet with columns for stations and a bar-chart icon. Xiao Li leans in, nodding. Ping-zai stands on the table next to the tablet pointing at the sheet. Mood: move the forms online and let the formulas do the calculating.
No text, letters, numbers or logos anywhere.

## 第 3 格：做法

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: at a workstation, Xiao Li taps entries on a tablet on a stand showing a spreadsheet-style form with small columns and a green fill indicator, instead of a clipboard. Another operator in a teal uniform with a green cap does the same at the next station. A tiny calculator icon floats above the sheet and a percent-sign icon appears in a result column. Ping-zai stands on the workbench next to the tablet. Mood: record right on site, rates calculated automatically.
No text, letters, numbers or logos anywhere.

## 第 4 格：比較

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: a monitor in the quality office displaying a bar chart comparing stations: several bars in grey and green, one bar taller and highlighted in orange to show an abnormal station, with no numbers or labels. Lao Chen points at the orange bar and Xiao Li notes it on a small notepad. Ping-zai sits on the desk pointing at the orange bar with a little stick. Mood: spot the abnormal station quickly and compare across stations.
No text, letters, numbers or logos anywhere.

## 第 5 格：核對與限制

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: Xiao Li and the operator in a teal uniform with a green cap stand by a whiteboard that shows only simple checklist icons: a ruler for unified standards, a lock for access rights and a ticked box for complete entries; a tablet shows a sheet with a few empty cells highlighted yellow. Lao Chen watches with arms folded, nodding. Ping-zai stands on the table pointing at the lock icon. Mood: data only helps if everyone fills it in the same way, with proper access control.
No text, letters, numbers or logos anywhere.

## 第 6 格：成果

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: a bright production office. Xiao Li and the clerk (clearly a different person in a light-blue shirt) relax, with a much smaller paper pile in the corner and an online sheet displayed on a wall screen showing a clean chart. Lao Chen gives a thumbs-up. A small leaf icon floats above the paper bin hinting at less paper. Ping-zai stands in front holding a small flag. Mood: less paper, less retyping, in use now; no numbers shown.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 四個組別早晚班共 8 張紙本表單，事後全靠人工打進 Excel，又慢又容易打錯。 |
| 2 | 把紙本表單改成線上試算表，集中記錄各站別的生產與不良數據。 |
| 3 | 早晚班直接在 Google 試算表填資料，不良率由公式自動算出。 |
| 4 | 各站別不良率可以直接比較，異常站別一眼就看得出來。 |
| 5 | 大家要依統一標準完整填寫，試算表也要設好存取權限，避免被誤改。 |
| 6 | 紙本變少、資料集中，人員不用再重複打字，已上線使用。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 這個表單系統運作時沒有用 AI（Gemini 只協助規劃、設計表單），所以說明文字不寫「AI」，瓶仔只是導覽吉祥物。
- 案例寫了每日人時與每月小時的估算，但屬案例負責人的估計，漫畫與說明文字不放具體數字。
- 案例限制是統一不良項目、計算方式與填寫標準，並設定試算表權限，第 5 格刻意畫出。
- 圖表、表單只畫色塊與灰色長條，不要出現站別名稱、數值或可讀文字。
- ChatGPT 容易把現場畫成不符實際的機台，請維持簡單的作業台與站別示意。

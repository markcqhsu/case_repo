# case-072 小蘇打粉及檸檬酸顆粒 GV 值換算系統：ChatGPT 手動製作用 prompt

規格與 case-073～075 相同：6 格、橫式 3:2、同一組角色、同一種畫風、圖中不含任何文字（文字由網站疊上去）。

## 事前準備
1. 開一個**新的** ChatGPT 對話（用能生成圖片的模型）。
2. 上傳角色設定圖：`comics/out/case-075/sheet.png`（小李、老陳、小查）。
3. 先貼「步驟 0」，等它回覆 ready，再貼第 1～6 格。
4. **建議一格一張**，每格都要求橫式 3:2（1536×1024）。要一張含 6 格的話，最後加：`Put all 6 panels in ONE image, 2 columns by 3 rows, every panel exactly the same size and the same 3:2 shape, separated by 12px plain white gutters, no outer frame, no rounded corners.`
5. 圖裡出現文字時回它：`Remove all text, letters and numbers from the image and regenerate, keeping everything else the same.`

## 步驟 0：先貼這段（連同上傳的角色設定圖）

I uploaded a character reference sheet with three characters: Xiao Li (young staff member, teal work uniform, white hard hat, tool belt), Lao Chen (senior supervisor, grey hair, round glasses, dark blue jacket), and Chi-bot (small round cream mascot robot with one big magnifying-glass eye and a tiny antenna). I will ask you to draw a 6-panel comic one panel at a time. In every panel keep these three characters looking exactly like the reference sheet. Use this style every time: flat vector illustration, bold clean outlines, soft pastel palette (teal, warm orange, cream, light grey), friendly workplace humor, simple shapes, minimal background detail, wide 3:2 landscape composition (1536x1024). Absolutely no text, no letters, no numbers, no logos, no captions anywhere in the image; any screens, gauges, scales or panels show only abstract icons, color blocks, tick marks and grey placeholder bars. Reply "ready" and wait for my first panel.

## 第 1 格：痛點

Panel 1 of 6. Same three characters and style, wide 3:2 landscape.
Scene: a beverage test laboratory bench. A huge printed lookup table, a sheet covered with a dense grid of tiny grey cells and colored row/column bands (no readable text), is spread across the bench. Xiao Li, wearing clear safety goggles over his hard hat, leans over it squinting, one finger on a row and the other hand holding a calculator, a thermometer standing in a water bottle beside him. Lao Chen stands next to him pointing at the sheet, asking for a specific carbonation level. Chi-bot is not in this panel.
Mood: tedious table searching, easy to lose the right row and column.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same three characters and style, wide 3:2 landscape.
Scene: Xiao Li (with safety goggles pushed up on his hard hat) opens a single-page web tool on a tablet. On the screen, three large input cards sit in a row, each with only an icon and a grey bar: a water bottle with a droplet icon (volume), a thermometer icon (water temperature) and a bubbles-in-a-bottle icon (target carbonation level). Chi-bot floats beside the tablet, magnifying-glass eye glowing, pointing at the cards like a friendly guide. Lao Chen watches with a curious look.
Mood: a spark of an idea, hopeful.
No text, letters, numbers or logos anywhere.

## 第 3 格：算出配比與壓力

Panel 3 of 6. Same three characters and style, wide 3:2 landscape.
Scene: the tablet screen shows a results view with two jar icons (one white powder jar for baking soda, one jar of small granules for citric acid), each next to a grey bar, and a round pressure-gauge dial icon. Next to the tablet, Xiao Li weighs white powder on a small digital scale (the scale display shows only grey blocks) with a spoon, while a second small dish holds citric acid granules. Chi-bot holds its magnifying glass over the results.
Mood: precise, focused, preparing the formula.
No text, letters, numbers or logos anywhere.

## 第 4 格：內插與互動對照表

Panel 4 of 6. Same three characters and style, wide 3:2 landscape.
Scene: the tablet shows an interactive reference table: a grid of small cells with a gradient from light blue to deep blue, rows and columns marked only by tick marks. One highlighted cell has a finger tap ripple on it, and a small dot sits between four grid cells with thin dashed lines pointing from the four corners to the dot, suggesting a value interpolated between grid points. A small two-way arrow icon and two small jar icons (a "dry" jar and a jar with a water droplet, for two kinds of citric acid) sit at the corner of the screen. Xiao Li taps the table; Lao Chen nods approvingly; Chi-bot floats with a small sparkle.
Mood: understanding, the tool handles in-between values too.
No text, letters, numbers or logos anywhere.

## 第 5 格：理論值與安全確認

Panel 5 of 6. Same three characters and style, wide 3:2 landscape.
Scene: a sturdy pressure-test bottle on the bench with a small round pressure gauge attached to its cap (the dial shows only tick marks) and an empty air gap visible at the top of the bottle (headspace) clearly drawn. Xiao Li, wearing safety goggles, carefully checks the bottle and gauge. Lao Chen holds a clipboard with grey bars and points to the gap at the top, nodding in a "check the safety limit" way. The tablet in the background shows a small caution triangle icon. Chi-bot floats with a small check-mark bubble.
Mood: careful, safe, the number is a theoretical starting point, not the final word. Do not show any explosion or bursting.
No text, letters, numbers or logos anywhere.

## 第 6 格：現場試算與分享

Panel 6 of 6. Same three characters and style, wide 3:2 landscape.
Scene: a meeting corner near a packaging sample display. A salesperson (a clearly different person, in a light blue shirt with an ID lanyard) shows the tool on a phone to a customer representative (another clearly different person, in a grey blazer). On the phone screen there is a small single-file icon and a crossed-out wifi icon, meaning it works offline. Xiao Li and Lao Chen stand behind with a satisfied look; Chi-bot floats holding a small flag.
Mood: instant on-site calculation, trust, teamwork.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 做碳酸化測試時，要在上千格的對照表裡找水溫和壓力，再手算用量，費時又容易看錯。 |
| 2 | 打開網頁工具，輸入液體容量、水溫和目標 GV 值（或錶壓）。 |
| 3 | 工具算出小蘇打粉與檸檬酸顆粒的配比克數，以及對應的平衡壓力。 |
| 4 | 水溫或 GV 值不是整數也沒問題，標準對照表也能直接點選帶入。 |
| 5 | 算出來是理論克數，實際使用的密閉容器要預留頂部空間，並確認容器耐壓。 |
| 6 | 單一網頁檔離線也能開，業務在現場就能即時試算。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 這個工具是**公式與對照表內插計算**，不是用 AI 推算（AI 只用在協助開發程式與整理資料），所以小查在漫畫裡只是導覽小幫手，說明文字不寫「AI」。
- 案例限制寫明：適用水溫 6.5～33.5°C、錶壓 10～65 PSI，超出範圍無法換算；算出的是理論克數，實際要預留頂部空間並注意容器耐壓。第 5 格就是呼應這點，**請不要畫成爆裂、冒煙或危險場面**，也不要畫成「算出來就能直接用」。
- 圖裡不放實際數值、客戶名或人名；量表、天平、壓力錶都只用刻度與色塊。
- 這個案例已經有封面圖，漫畫放在頁面「執行成果、產生價值」後面，不會取代封面。

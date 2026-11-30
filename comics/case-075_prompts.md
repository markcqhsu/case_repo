# case-075 壓模機生產異常查修 AI 建議系統：漫畫 prompt

用法：先做第 0 步（角色設定圖），滿意後存檔。第 1～4 格每次都把角色設定圖當「參考圖」一起上傳，再貼該格 prompt。
全部圖片都要求「圖中不含任何文字」，文字由網站疊上去。

## 共用風格段落（每個 prompt 都會包含）

STYLE: flat vector illustration, bold clean outlines, soft pastel palette (teal, warm orange, cream, light grey), friendly workplace humor, simple shapes, minimal background detail, square 1:1 composition. Absolutely no text, no letters, no numbers, no logos, no captions anywhere in the image; any screens or panels show only abstract icons and color blocks.

## 第 0 步：角色設定圖

Create a character reference sheet, three characters side by side on a plain cream background, full body, front view, same flat vector style.
1. Xiao Li: young maintenance technician, short black hair, teal work uniform, white hard hat, tool belt, friendly and a bit tired expression.
2. Lao Chen: senior shift supervisor, grey hair, round glasses, dark blue work jacket, calm smile, holding a clipboard.
3. Chi-bot: small round mascot robot, cream body, big circular magnifying-glass eye, tiny antenna, floats slightly above the ground, curious and helpful look.
STYLE: flat vector illustration, bold clean outlines, soft pastel palette (teal, warm orange, cream, light grey), friendly workplace humor, simple shapes. No text, no letters, no numbers, no logos.

## 第 1 格：痛點

(Attach the character reference sheet.) Use the same three characters and style.
Scene: early morning shift handover next to a plastic bottle-cap compression molding machine with a round rotating turntable and a control panel flashing a red warning light. Lao Chen is gesturing while explaining with a vague hand motion, a thought bubble above him containing only a swirl and a question mark-free abstract squiggle. Xiao Li stands holding a messy stack of paper maintenance records, looking at the red panel with a puzzled frown. Chi-bot is not in this panel.
Mood: confusion, a little stress. STYLE: flat vector illustration, bold clean outlines, soft pastel palette, square 1:1. Absolutely no text, letters, numbers, or logos; the panel shows only a red glowing icon.

## 第 2 格：想法

(Attach the character reference sheet.) Same characters and style.
Scene: Xiao Li sits on a small stool beside the machine, typing on a tablet. From the tablet screen Chi-bot pops out like a friendly hologram, its magnifying-glass eye glowing. A speech bubble above Xiao Li contains only a small icon of a rotating turntable with a question-style curved arrow (no text). Lao Chen watches in the background, curious.
Mood: a spark of an idea, hopeful. STYLE: flat vector illustration, bold clean outlines, soft pastel palette, square 1:1. Absolutely no text, letters, numbers, or logos.

## 第 3 格：做法

(Attach the character reference sheet.) Same characters and style.
Scene: close view of the tablet screen floating large in the frame. Chi-bot holds its magnifying glass over three stacked record cards; each card shows only abstract icons (a calendar icon, a bearing/gear part icon, a small document-source tag icon) and grey placeholder lines instead of text. Xiao Li leans in, comparing the cards with the real machine visible in the background.
Mood: focused, searching and comparing. STYLE: flat vector illustration, bold clean outlines, soft pastel palette, square 1:1. Absolutely no text, letters, numbers, or logos; use grey bars for any text lines.

## 第 4 格：成果

(Attach the character reference sheet.) Same characters and style.
Scene: Xiao Li crouches beside the machine's turntable, checking the positioning bearing with a flashlight, a small spare-part box next to them. The panel now glows green. Lao Chen gives a thumbs-up, Chi-bot floats nearby with a small happy sparkle. The turntable is rotating smoothly.
Mood: relieved, teamwork. STYLE: flat vector illustration, bold clean outlines, soft pastel palette, square 1:1. Absolutely no text, letters, numbers, or logos.

## 每格說明文字（之後放進網站，三語）

| 格 | 正體中文 | 简体中文 | English |
|---|---|---|---|
| 1 | 交班時只聽到一句「轉盤開機卡住」，面板卻跳出警報，紙本紀錄翻不完。 | 交班时只听到一句"转盘开机卡住"，面板却跳出警报，纸质记录翻不完。 | At shift handover all he hears is "the turntable jams at startup", while the panel flashes an alarm and the paper records pile up. |
| 2 | 小李直接用現場的說法問系統：「轉盤開機時無法定位，以前怎麼處理？」 | 小李直接用现场的说法问系统："转盘开机时无法定位，以前怎么处理？" | Xiao Li simply asks the system in plain shop-floor words: "The turntable cannot position at startup. How was this handled before?" |
| 3 | 系統列出過去的處理紀錄、使用的零件與資料來源，方便對照當前機況。 | 系统列出过去的处理记录、使用的零件与资料来源，方便对照当前机况。 | The system lists past records, the parts used and their sources, so he can compare them with the machine in front of him. |
| 4 | 人員核對機型與實際狀況後，再決定檢查與處置，機台順利恢復運轉。 | 人员核对机型与实际状况后，再决定检查与处置，机台顺利恢复运转。 | After checking the model and the actual condition, the team decides what to inspect and fix, and the machine runs again. |

說明：第 4 格刻意寫成「核對後再決定」，與案例本文一致（系統只提供參考紀錄，不直接下結論，節省多少時間也尚未量測）。

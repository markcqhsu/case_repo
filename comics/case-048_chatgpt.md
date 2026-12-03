# case-048 生成式 AI 輔助危險能量控制、上鎖掛牌與感電危害預防教育訓練：ChatGPT 手動製作用 prompt（瓶仔版）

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
Scene: a factory maintenance area with a packing machine whose stop button has been pressed and indicator light is off, yet a hose with pressure icons, a raised heavy part held up by a spring icon and a cable with small spark icons hint at hidden energy. Xiao Li leans toward the machine with a wrench, about to reach in, relaxed and unaware. Ping-zai is not in this panel. Mood: machine stopped but not truly safe, danger about to happen.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: a training room. Lao Chen stands next to a projector showing a big stop-sign icon beside a lock icon and a battery icon with a not-equal sign (abstract). Xiao Li and other trainees (clearly different people in factory uniforms) listen. Ping-zai stands on the lecture table pointing at the projected image. Mood: stopped does not mean isolated.
No text, letters, numbers or logos anywhere.

## 第 3 格：做法

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: a step-by-step flow shown as cute chibi illustrations along a wall: a machine with its power switch off, a lock and tag icon on a disconnect switch, a hose valve being closed, a pressure gauge dropping, and a check-mark with a tester icon. Xiao Li follows the steps in order. Ping-zai stands beside the wall pointing to each step. Mood: clear order from isolating to locking to releasing.
No text, letters, numbers or logos anywhere.

## 第 4 格：角色界線

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: three workers side by side: Xiao Li in the teal work uniform, an operator (clearly a different person, yellow vest) pointing at the stop and lock icons, and an electrician (clearly a different person, blue coverall with insulated gloves) at an electrical cabinet with a lightning icon. Colored lines on the floor mark three zones. Ping-zai stands in the middle holding a small flag. Mood: each role knows how far it can go.
No text, letters, numbers or logos anywhere.

## 第 5 格：核對與限制

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: Xiao Li and a safety officer (clearly a different person, navy vest, glasses) stand at a real machine with a checklist and a flashlight, locating isolation points. Lao Chen holds a procedure binder. A hardhat and gloves lie on a table with a crossed-out icon beside them, showing PPE does not replace isolation. Ping-zai sits on a toolbox holding a magnifying glass. Mood: each machine needs its own check.
No text, letters, numbers or logos anywhere.

## 第 6 格：成果

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: a training room scene with a quiz slide of multiple-choice icons on a projector; trainees (clearly different people in factory uniforms) raise cards, Xiao Li smiles, Lao Chen applauds. A chibi poster on the wall shows four simple icons for isolate, lock, release and verify. Ping-zai stands in front holding a small flag. Mood: key idea understood, a reusable training model.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 按下停止鈕只是設備停了，電、氣、壓力和重力的能量可能還在，一伸手就可能受傷。 |
| 2 | 核心觀念只有一句：設備停止運轉，不代表危險能量已經隔離。 |
| 3 | 教材把流程視覺化：辨識、隔離、上鎖掛牌、釋放殘留能量，再做零能量驗證。 |
| 4 | 不同角色可以做到哪一步不一樣，電氣作業還是要由專業人員依公司規範執行。 |
| 5 | 每台設備的隔離點和釋能方式都要實際確認，教材不能取代，PPE 也不能取代上鎖掛牌。 |
| 6 | 完成正式教育訓練教材，結合情境圖、影片與判斷題，也能延伸到不同設備。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 這個案例的 AI 用在製作教材，不是系統運作時用 AI，且說明文字不需要提 AI，所以 ai_in_operation 設為 false。
- 案例的限制（教材不能取代每台設備的實際隔離程序、PPE 不能取代斷電隔離）已放進第 5 格，請不要畫成「看完教材就可以自己動手維修」。
- 畫面中的鎖、牌、儀表只用圖示，不要出現文字或實際機台編號；ChatGPT 容易畫錯上鎖掛牌的位置與電氣設備外觀，請檢查。
- 案例已有教材與影片成果，漫畫放在「執行成果、產生價值」後面，不取代它們。

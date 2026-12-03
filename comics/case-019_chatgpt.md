# case-019 宏全集團 AI 授權需求評估計算機：ChatGPT 手動製作用 prompt（瓶仔版）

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
Scene: a management meeting room. Several department heads, clearly different people in business wear, each hold a request form with a different size of stack, while one points at a big headcount board made of colored blocks. Xiao Li sits with a laptop at the end, looking unsure how to judge them. Lao Chen frowns with arms crossed. Ping-zai is not in this panel. Mood: requests based on headcount or feeling, hard to explain and compare.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: a laptop showing a simple calculator page: a few question cards each with a slider icon and a set of option buttons, and a result card with a meter icon, all with grey bars. Xiao Li smiles at it. Ping-zai stands on the table next to the laptop pointing at the question cards like a guide. Lao Chen leans in with interest. Mood: a spark of an idea, answer a few questions to get a suggestion.
No text, letters, numbers or logos anywhere.

## 第 3 格：做法

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: a close view of a department head, clearly a different person, answering on a laptop, with input boxes for team size and potential users drawn as grey bars, and a small warning icon where the user count would exceed the team total. Ping-zai sits on the desk beside the laptop pointing at the warning icon. Xiao Li looks on. Mood: easy input, mistakes caught.
No text, letters, numbers or logos anywhere.

## 第 4 格：做法（續）

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: the laptop shows a result area with a gauge, a seat count icon and a bundle of key icons for license groups, and a rule panel opened with weights drawn as bars of different lengths. Xiao Li clicks a copy icon. Ping-zai stands on the desk holding a small tape measure prop. Lao Chen nods. Mood: transparent rules, result updates instantly.
No text, letters, numbers or logos anywhere.

## 第 5 格：核對與限制

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: a meeting table where Lao Chen and a budget officer, clearly a different person with a calculator and a folder, discuss the printed result together with icons of a money bag, a policy book and a shield. Xiao Li listens. Ping-zai sits on the table pointing at the three icons. Mood: the result is a reference, budget and policy still apply.
No text, letters, numbers or logos anywhere.

## 第 6 格：成果

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: a meeting room where a department head, a different person, shows the copied summary on a tablet to the management reviewers, and a comparison board of several units uses colored bars. Xiao Li and Lao Chen nod. Ping-zai stands on the table cheering with raised arms. Mood: clear basis, easy to compare, fair allocation.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 工具授權常依部門人數或主觀感覺申請，缺少一致標準，也很難說明理由。 |
| 2 | 用簡單問答，把工作頻率、節省時間、適用程度等需求轉成可說明的授權建議。 |
| 3 | 填單位人數和潛在使用人數，再回答工作需求與使用模式，輸入不合理時會提醒。 |
| 4 | 選項一改，需求指數、使用人數與授權組數立即更新，計算規則也公開。 |
| 5 | 計算結果只是配置參考，還要搭配預算、政策與資安規範，填答也要以多數實際使用者為準。 |
| 6 | 申請單位有了一致的依據，管理單位也能用同一標準比較各單位需求。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 這個計算機運作時只是加權計分的公式，沒有用 AI（AI 只用在協助開發與畫面裝飾），所以說明文字不寫『AI』，改用『工具授權』。
- 案例的限制：結果只是資源配置參考，仍須配合預算、政策與資安規範，第 5 格已呈現，不要畫成計算機決定一切。
- 案例寫到 2～3 分鐘可取得建議，但這是單位自述的使用感受，說明文字刻意不放具體數字。
- 畫面只用滑桿、卡片與灰色色條，不要出現數字或單位名稱；PET 包材品牌線稿只是畫面裝飾，漫畫不必畫。
- 案例若已有封面圖或截圖，漫畫放在『執行成果、產生價值』後面，不取代它們。

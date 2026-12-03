# case-046 生成式 AI 輔助飲料廠噪音作業危害預防教育訓練：ChatGPT 手動製作用 prompt（瓶仔版）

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
Scene: a training room in a beverage factory. A projected slide shows a static page with dense text lines and a few small icons (grey bars only). Several trainees (clearly different people in factory uniforms) sit with glazed, sleepy faces; one yawns. Xiao Li stands at the front as the instructor with a pointer, looking a bit helpless. Ping-zai is not in this panel. Mood: abstract noise rules are hard to connect with real work.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: a safety officer's desk. Xiao Li sits at a laptop where a chat window and an image-generation panel are open, showing cute chibi-style factory characters, a conveyor, a forklift and filling machines as small thumbnails. Ping-zai sits on the desk next to the laptop looking at the thumbnails with excitement. Lao Chen stands behind, nodding. Mood: why not turn noise topics into familiar factory scenes.
No text, letters, numbers or logos anywhere.

## 第 3 格：做法

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: Xiao Li places a row of storyboard cards on a table, each card a tiny chibi scene (a conveyor with sound-wave arcs, a motor, a forklift, a packer). A tablet beside him shows a short animation preview with a play-button triangle. Ping-zai stands on the table holding a clapperboard prop. Mood: scripting and storyboarding scenes one by one.
No text, letters, numbers or logos anywhere.

## 第 4 格：情境教材

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: a lively chibi-style illustration on a large screen in the training room: a bottling line with machines, motors and a conveyor; curved sound-wave arcs radiate from the machines and grow toward a worker figure wearing earplugs. Beside it, small icons of an earmuff and a sound-barrier panel. Xiao Li explains while Ping-zai stands on the lecture table pointing at the screen. Mood: visual, easy to understand.
No text, letters, numbers or logos anywhere.

## 第 5 格：核對與限制

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: Xiao Li and a safety-and-health officer (clearly a different person, in a navy vest with glasses) review slides on a monitor, checking earplug placement and machine details with a magnifying glass icon and a checklist, with a tiny warning triangle on a slide where a detail looks wrong. Lao Chen holds a regulation binder. Ping-zai sits on the desk holding a checklist prop. Mood: professional content must be verified by humans.
No text, letters, numbers or logos anywhere.

## 第 6 格：成果

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: the training room again, now lively: trainees (clearly different people in factory uniforms) watch the animated screen attentively, a few nodding and one raising a hand. Xiao Li teaches with a smile, Lao Chen stands at the back with a satisfied look. Ping-zai sits on the front desk holding a small flag. Mood: engaged learning, a reusable approach.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 傳統噪音教育訓練多是文字、法規和靜態簡報，員工很難和自己的工作連結起來。 |
| 2 | 職安人員決定用生成式 AI 把抽象的噪音知識，變成飲料工廠裡熟悉的 Q 版情境。 |
| 3 | 他先規劃課程架構，再設計腳本與分鏡，用 AI 生成 Q 版人物、設備和噪音情境動畫。 |
| 4 | 動畫呈現噪音怎麼產生、傳到人身上，也說明耳塞耳罩和工程改善。 |
| 5 | 法規與專業內容要由職安人員確認，設備、PPE 和動作都要逐頁檢查，動畫不能取代風險評估。 |
| 6 | 完成噪音教育訓練教材與情境動畫，並建立可延伸到其他職安主題的 AI 教材製作模式。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 這個案例的 AI 用在製作教材（課程整理、Q 版圖像、動畫），不是某個軟體系統運作時用 AI；因為 AI 是案例的核心做法，caption 有提到 AI，所以 ai_in_operation 設為 true。
- 案例限制：AI 生成的法規、設備、PPE 與動作都需人工確認，第 5 格已呈現；不要畫成「AI 做完就能直接用」。
- ChatGPT 容易畫錯耳塞耳罩的佩戴方式與機台外觀，請檢查；投影片與標示只用圖示，不要出現文字。
- 案例已有的教材與動畫成果不被取代，漫畫放在「執行成果、產生價值」後面。

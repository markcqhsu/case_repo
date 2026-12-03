# case-050 生成式 AI 輔助 CPR／AED 緊急救護教育訓練：ChatGPT 手動製作用 prompt（瓶仔版）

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
Scene: a training room in a factory. A projected slide shows a static diagram with arrows and a stick-figure CPR sequence (grey lines only). Trainees (clearly different people in factory uniforms) look confused, some tilting heads. Xiao Li stands at the front as instructor with a pointer, trying to explain the timing and teamwork. Ping-zai is not in this panel. Mood: sequence and teamwork are hard to show with still pictures.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: Xiao Li at a laptop in the safety office with a storyboard of chibi 3D scenes in small thumbnails: finding a person, calling for help, pressing the chest, using the AED, ambulance crew arriving. Ping-zai sits on the desk pointing at the storyboard happily. Lao Chen stands behind, giving an approving nod. A lightbulb icon floats above. Mood: turn the whole rescue flow into a continuous animation.
No text, letters, numbers or logos anywhere.

## 第 3 格：做法

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: a desk with a storyboard of chibi scenes pinned on a board and a laptop beside it, where a generated animation shows a chibi factory worker kneeling by a person lying on the floor. Xiao Li adjusts positions with a stylus on a tablet; a character reference sheet lies beside him so the characters stay the same across scenes. Ping-zai stands on the desk holding a clapperboard prop. Mood: scene-by-scene control of characters and actions.
No text, letters, numbers or logos anywhere.

## 第 4 格：AED 情境

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: a chibi factory scene on a big screen: a collapsed worker on the floor, a coworker pressing on the chest with straight arms, another coworker bringing an AED box with a heart-and-lightning icon and placing the pads on the chest. A phone icon with a siren icon suggests a call for help. Xiao Li watches the screen, Ping-zai stands beside it pointing at the pad placement. Mood: clear, orderly teamwork.
No text, letters, numbers or logos anywhere.

## 第 5 格：核對與限制

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: Xiao Li and a safety-and-health officer (clearly a different person, navy vest, glasses) pause the animation and compare the chibi hand position and pad placement with a reference diagram, with a magnifying glass and a checklist. A CPR training dummy lies on a mat in the background for real hands-on practice. Ping-zai sits on the table holding a checklist prop. Mood: AI-made motion needs frame-by-frame checking, animation cannot replace practice.
No text, letters, numbers or logos anywhere.

## 第 6 格：成果

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: a training room: trainees (clearly different people in factory uniforms) watch the animation on a big screen, then a group practices on dummies on the floor with an instructor guiding. Xiao Li smiles, Lao Chen applauds. Ping-zai stands in front holding a small flag. Mood: animation and hands-on practice working together.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | CPR 和 AED 是連續動作又要多人分工，只看文字和靜態圖片，很難想像真正的救援流程。 |
| 2 | 把完整急救流程拆成連續場景，用 3D Q 版動畫在工廠情境裡演一遍。 |
| 3 | 逐幕控制人物、位置和動作，維持固定角色與工廠場景，再加上旁白和繁體中文字幕。 |
| 4 | 動畫呈現從發現患者、求援、胸外按壓到使用 AED，再到 119 救護人員接手的完整過程。 |
| 5 | AI 生成的人體動作要逐幕檢查，按壓和貼片位置須校正；動畫不能取代 CPR 實作訓練。 |
| 6 | 完成工廠情境的 CPR／AED 動畫教材，搭配實作訓練，也累積了可持續更新的應變影音素材。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 這個案例的 AI 用在製作教材（腳本、動畫、AI 旁白），不是某個軟體系統運作時用 AI；因為 AI 是核心做法，caption 有提到 AI，所以 ai_in_operation 設為 true。
- 案例限制：AI 動畫只是教育輔助，不能取代 CPR 實作，人體動作與 AED 貼片位置須逐幕檢查，第 5 格已呈現。
- ChatGPT 很容易畫錯按壓姿勢、手的位置與 AED 貼片位置，請特別檢查；人物與場景不放文字或真實公司標誌。
- 案例已有動畫成果，漫畫放在「執行成果、產生價值」後面，不取代它們。

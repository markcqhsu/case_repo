# case-049 環保許可管理系統：ChatGPT 手動製作用 prompt（瓶仔版）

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
Scene: an environmental-affairs office. Xiao Li, in a teal uniform with a white helmet on his desk, searches through scattered permit folders, certificates, appendices, a pile of sticky notes and a calendar with several circled dates, with a worried look. Lao Chen stands at the door holding a phone, asking about progress. Ping-zai is not in this panel. Mood: scattered permits, deadlines and versions are hard to track.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: a planning whiteboard in the office showing a factory-site icon with permit cards linked to calendar, document and folder icons by arrows (grey bars only). Xiao Li draws a connecting line with a marker. Ping-zai stands on the table pointing to the center of the whiteboard. Lao Chen nods with interest. Mood: organize everything around sites and permits.
No text, letters, numbers or logos anywhere.

## 第 3 格：做法

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: a monitor showing a management platform with a table of permit cards sorted by site, each with a colored expiry bar (green, yellow, red) and small document-version icons, plus bell icons for reminders. Xiao Li uploads a certificate file by dragging it into the window. Ping-zai sits on the desk holding a small bell prop. Mood: one place for permits, versions and reminders.
No text, letters, numbers or logos anywhere.

## 第 4 格：主管看板

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: Lao Chen sits at his desk with a laptop showing a dashboard: a pie icon of expiry distribution, a list of overdue items marked with red bars, progress bars for renewals and changes, and a site filter drawn as small building icons. Xiao Li stands beside him pointing at an item. Ping-zai sits on the desk holding a small magnifying glass. Mood: manager sees everything at a glance.
No text, letters, numbers or logos anywhere.

## 第 5 格：核對與限制

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: Xiao Li carefully compares a scanned certificate on the left monitor with extracted fields on the right shown as grey bars with a pending check-mark, a pen in hand. Beside it, three small icons: an ID badge matching site and permit, a lock showing role access, and a calendar marked with a human hand confirming the date. Ping-zai sits on the desk holding a checklist prop. Mood: AI extraction is only a draft, the permit officer confirms.
No text, letters, numbers or logos anywhere.

## 第 6 格：成果

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: a bright meeting room where Xiao Li, Lao Chen and a colleague from the waste-and-testing team (clearly a different person, in a gray polo and glasses) look at a roadmap board with three simple icons: permits (planned), testing reports link (planned), waste contract link (planned). A small hourglass shows the plan is still to be validated. Ping-zai stands in front holding a small flag. Mood: a plan with expectations, to be validated after rollout.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 許可證照、附件和核定文件分散各處，期限靠人工提醒，主管也看不出辦理到哪了。 |
| 2 | 規劃以廠區和許可證為主軸，把證照、期限、展延和變更集中到同一個平台。 |
| 3 | 證照、效期和版本集中建檔，期限提醒依承辦人設定的節點發出，展延與變更也走案件流程。 |
| 4 | 主管看板彙整即將到期、逾期、展延和變更案件，可依廠區篩選。 |
| 5 | AI 擷取的證號和效期只是草稿，要由承辦人核對確認，期限也依核定文件為準。 |
| 6 | 這是規劃中的案例，預期讓文件更好找、進度更清楚；實際成效仍待導入後驗證。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 這是「案例規劃」，尚未實際上線，第 6 格用路線圖表示規劃階段與待驗證，不要畫成已完成。
- AI 在案例中只是選配的文件擷取與摘要輔助，擷取內容必須由承辦人確認，第 5 格已呈現；期限提醒是依確認日期與規則，不是 AI 判斷。
- 證號、日期、廠區名稱與檢測報告內容不放進圖裡，畫面只用圖示與灰色色條。
- ChatGPT 容易自己生出亂碼文字，請檢查；若有封面圖或截圖，漫畫放在「執行成果、產生價值」後面。

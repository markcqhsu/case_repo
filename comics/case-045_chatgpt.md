# case-045 健康管理系統：ChatGPT 手動製作用 prompt（瓶仔版）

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
Scene: an occupational-health nurse office in a factory. Xiao Li, wearing a white nurse-style coat over his teal work uniform to indicate his role, is surrounded by paper health-check reports, spreadsheet printouts and email icons, with sticky notes marking overdue items, trying to match them. Lao Chen looks concerned in the doorway. Ping-zai is not in this panel. Mood: scattered records, easy to miss follow-ups.
No text, letters, numbers or logos anywhere.

## 第 2 格：想法

Panel 2 of 6. Same characters and style, wide 3:2 landscape.
Scene: Xiao Li at a desk looking at a planning whiteboard that shows a person icon in the center with arrows to document, doctor, nurse and calendar icons (grey bars only). Ping-zai stands on the desk pointing at the central person icon like a guide. Lao Chen nods. Mood: an idea to build everything around each employee.
No text, letters, numbers or logos anywhere.

## 第 3 格：做法

Panel 3 of 6. Same characters and style, wide 3:2 landscape.
Scene: a web platform shown on a monitor: an employee profile card with a person icon, a document upload area, and a step flow of colored dots from file creation to review to doctor approval to follow-up, all with icons only. A second employee (clearly a different person, in a light-blue shirt) enters a measurement on a phone with a small cuff icon. Ping-zai stands next to the monitor holding a pointer stick. Mood: employee self-report and files in one place.
No text, letters, numbers or logos anywhere.

## 第 4 格：逾期提醒

Panel 4 of 6. Same characters and style, wide 3:2 landscape.
Scene: calendar and bell icons on a monitor, with a list of cases shown as colored bars (red for overdue, yellow for pending, green for done), and a notification bubble popping on a phone held by Xiao Li. A doctor (clearly a different person, in a white coat with a stethoscope and short dark hair) reviews an approval list at a desk in the background. Ping-zai sits on the desk holding a bell prop. Mood: reminders sent by clear rules, doctor approves.
No text, letters, numbers or logos anywhere.

## 第 5 格：核對與限制

Panel 5 of 6. Same characters and style, wide 3:2 landscape.
Scene: Xiao Li and the doctor (clearly a different person, white coat and stethoscope) review a document-extraction panel: a medical report icon on the left, and on the right extracted fields drawn as grey bars with a small check-mark button waiting for a human hand to approve. A lock icon with an eye icon beside it suggests limited access. Ping-zai sits on the desk holding a checklist prop. Mood: AI suggestions are only drafts, professionals confirm.
No text, letters, numbers or logos anywhere.

## 第 6 格：成果

Panel 6 of 6. Same characters and style, wide 3:2 landscape.
Scene: a bright office with a roadmap board on a wall showing three stages as simple icons, the first marked as planned and the last as future. Xiao Li, Lao Chen and the doctor (clearly a different person, white coat) stand together looking at it. A desk monitor shows a tidy dashboard with grey bars. Ping-zai stands in front holding a small flag. Mood: hopeful but cautious, still a plan awaiting validation.
No text, letters, numbers or logos anywhere.

## 每格說明文字（不用貼給 ChatGPT，之後由網站疊上去）

| 格 | 正體中文 |
|---|---|
| 1 | 健檢報告、文件和追蹤紀錄散在紙本、試算表和郵件裡，待簽核和逾期案件很容易漏掉。 |
| 2 | 規劃以員工為中心，建立健康資料與追蹤案件的管理平台。 |
| 3 | 員工可自填血壓血糖、補交文件，職護審核後送醫師簽核，流程集中在同一平台。 |
| 4 | 待簽核與逾期案件依期限規則自動通知，醫師簽核、分級變更和處理情形都有紀錄。 |
| 5 | AI 擷取只是草稿，必須由職護核對；分級與處置由專業人員確認，個資依權限控管。 |
| 6 | 這是規劃中的案例，預期能讓追蹤進度更清楚；實際成效仍待導入後驗證。 |

簡體說明由 `tools/build_zhcn.py` 自動轉換，不需另外製作。

## 與案例內容對齊的注意事項
- 這是「案例規劃」，尚未實際建置上線，所以第 6 格用路線圖表示規劃階段，不要畫成已完成。
- 案例中 AI 用於文件擷取與歷程摘要，且由職護核對，第 5 格已呈現；分級、簽核、處置都由專業人員決定。
- 健康資料屬敏感個資，圖中不放真實姓名、數值或診斷；血壓等只用圖示，不放數字。
- 畫面與報告請只用灰色色條與圖示，ChatGPT 容易自己生出亂碼文字，請檢查。

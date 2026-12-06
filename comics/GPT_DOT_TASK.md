# 任務：把一張案例漫畫大圖上架到 case_repo（交給其他 AI 代理執行）

你要做的事：使用者會給你「案例編號」和一張六格漫畫大圖，你把它切成 6 格、壓成 webp、加進網站資料（含簡體）、升版本，commit 後推到 GitHub 和內網（GitLab），確認上線，最後把網址回報給使用者。**全程用正體中文回覆。**

## 0. 你需要的前提
- 你要能在使用者的電腦上執行指令，並讀寫 `/Users/markhsu/claude_project/case_repo`。**如果你做不到（例如只能聊天、不能改檔案或執行 git），請直接告訴使用者，不要假裝完成。**
- Python 3 與 Pillow、numpy。簡體轉換另需 `opencc-python-reimplemented`，建議裝在專案外的虛擬環境，不要裝進專案資料夾。
- 檢查用的 `playwright` 與 Chrome（只有第 4 步要用）。
- **GitLab token（`glpat-` 開頭）要向使用者要**。不要寫進任何檔案、commit、log 或 git config，只在推送時用這種方式帶：
  `git -c http.extraHeader="Authorization: Basic <base64 of oauth2:TOKEN>" push gitlab main`
- 推 GitLab 前提醒使用者**先開 VPN**（沒開會出現 `Could not resolve host`）。
- 不要動 `openai.key`（含金鑰，已被 .gitignore 忽略，不要讀、不要印、不要提交）。

## 1. 專案背景（簡短）
- 這是靜態案例庫網站：`data/cases.json`（案例）、`index.html`（頁面）、`assets/`（圖）。
- 兩個部署：
  - GitHub Pages：remote `origin` → https://markcqhsu.github.io/case_repo/
  - 內網：remote `gitlab` → 推 `main` 會觸發 `.gitlab-ci.yml`，部署到 https://aiweb01.honchuan.com.tw/case-repo/
- 詳情頁的「情境漫畫」區塊資料在案例的 `comic`（6 張圖路徑）、`comic_sizes`（每格寬高）、`i18n.zh.comic_captions`（6 句繁體說明）。簡體由 `tools/build_zhcn.py` 自動產生。英文說明在 `i18n.en.comic_captions`（6 句）；目前 75 個案例都已有英文說明，英文版會顯示漫畫區塊。新案例也要補上英文 6 句（譯文要貼近繁體原意，不加原文沒有的成效），否則英文版不會顯示該案例的漫畫。
- 圖片裡不放文字，說明文字是網頁上的 HTML。

## 2. 每個案例的步驟

### 步驟 1：確認圖片真的是那個案例
使用者偶爾會把案例編號講錯。先看圖，對照 `comics/specs/case-0NN.json`（該案例 6 格的場景與說明文字）和 `comics/case-0NN_chatgpt.md`，確認內容吻合。不吻合就停下來問使用者，不要上架。

### 步驟 2：切圖並寫入資料
大圖是 3 列 × 2 欄、格與格之間有白色間隔。在專案根目錄執行：

```
python3 tools/comics_slice.py <案例編號> <大圖路徑> --dry-run   # 先看偵測到的格線，應該是 2 欄、3 列
python3 tools/comics_slice.py <案例編號> <大圖路徑>             # 正式執行
```

它會：切成 `assets/comics/case-0NN-1..6.webp`（品質 88）、把原圖存到 `comics/in/`（不進 git）、寫入 `comic`／`comic_sizes`／`comic_captions`、把版本號第二位 +1（例如 v1.94.0 → v1.95.0）並新增一條更新紀錄。
- 如果它說偵測不到 2 欄 3 列，代表大圖格式不對，請回報使用者，不要硬切。
- 執行後打開 `data/changelog.json` 第一條，把 `notes` 改成能說明這個案例的一句話（範本見前幾條，例如：痛點、做法、限制），語氣平實，不要誇大。

### 步驟 3：產生簡體
```
<你的虛擬環境>/bin/python3 tools/build_zhcn.py
```
然後讀一遍這個案例的 `i18n.zh-CN.comic_captions`（6 句）。自動轉換偶爾會出錯，已知的錯誤用 `tools/build_zhcn.py` 的 `CUSTOM` 字典修（不要手改 JSON，因為每次重跑都會覆蓋）。常見例子：「介面」要是「界面」不是「接口」、「線上」要是「线上」、「原始檔案」要是「原始文件」、「遮蔽」要是「遮挡」。
- 加 CUSTOM 規則會影響全站，加完後用 `git diff data/cases.json` 看其他案例有沒有被改壞，並向使用者說明連帶改了哪些。

### 步驟 4：測試（沒通過就不要推送）
```
python3 -m http.server 8765 &          # 在專案根目錄
python3 tools/comics_check_all.py       # 最後一行必須是 BAD 0
```
- 另外自己檢查這個案例：桌機寬度 2 欄、手機寬度 1 欄、沒有橫向捲動、圖片有 `loading="lazy"`、英文版有顯示漫畫區塊且說明是英文。
- 偶發的「transient-then-ok」不算錯（重新載入就成功）。但**只要有 BAD，就不要推送**：先查原因、重跑，仍不過就回報使用者。
- 測完關掉測試伺服器。

### 步驟 5：commit 並推送
```
git add assets/comics/case-0NN-*.webp data/cases.json data/changelog.json tools/build_zhcn.py
git commit -m "新增案例 NN 的情境漫畫（六格，繁／簡說明，吉祥物瓶仔），版本升至vX.Y.0"
git push origin main
git -c http.extraHeader="Authorization: Basic <base64 oauth2:TOKEN>" push gitlab main
```
- 只加上面這些檔案。**不要用 `git add .`**（資料夾裡有使用者的未追蹤檔案，例如 `data/all_cases_export.md`，不要提交）。
- commit 訊息結尾請依你自己的環境規範附上共同作者標記；不要偽造成別人的簽名。
- 不要 force push，不要改 `.gitlab-ci.yml`，不要動其他案例的資料。

### 步驟 6：確認 GitLab 部署成功並驗證內網
- 查 pipeline：`GET https://gitlab.honchuan.com.tw/api/v4/projects/1050344%2Fcase-repo/pipelines?per_page=1`（帶 `PRIVATE-TOKEN` 標頭），等到 `status` 為 `success`，且 `sha` 是剛推的 commit。失敗就看 job log 回報，不要反覆重跑掩蓋問題。
- **不能只看 pipeline 綠燈**。部署成功但網站 404 曾經發生過（舊版被清理指令誤刪，已在 `.gitlab-ci.yml` 修正）。一定要實際下載比對：
  - `https://aiweb01.honchuan.com.tw/case-repo/data/changelog.json` 的 `version` 要等於剛升的版本。
  - 下載內網的 6 張 `assets/comics/case-0NN-N.webp`，每張回 200、`content-type: image/webp`，並和本機檔案逐位元組比對（`cmp`）。
  - 下載內網的 `data/cases.json`（約 1.5MB，下載逾時要設 180 秒以上，逾時太短會只下載到一半而誤判），和本機逐位元組比對。
  - 注意：伺服器對不存在的路徑可能回首頁（HTTP 200、`text/html`），所以要看 content-type 和大小，不能只看狀態碼。
- GitHub Pages 也確認 `https://markcqhsu.github.io/case_repo/data/changelog.json` 已是新版本（建置可能要等一下）。

### 步驟 7：回報（正體中文）
一定要包含：
1. 兩個網址：`https://markcqhsu.github.io/case_repo/#case/case-0NN` 與 `https://aiweb01.honchuan.com.tw/case-repo/#case/case-0NN`
2. 版本號與 commit。
3. 內網比對結果（6 張圖與 `cases.json` 是否逐位元組一致）。
4. 簡體說明有沒有修過轉換規則、連帶影響了哪些案例。
5. 沒做到或沒驗證的事（例如沒有用人眼看過內網實際畫面、簡體沒有人工校對）。如實寫，不要美化。
6. 提醒使用者：這次用過的 GitLab token 建議用完撤銷。

## 3. 失敗時怎麼辦
- 圖不是 2 欄 3 列／切不出來 → 回報使用者，請對方重出圖。
- 圖和案例內容對不上 → 回報使用者。
- 測試有 BAD → 不推送，查原因。
- 連不上 GitLab → 請使用者開 VPN。
- 推 GitLab 被拒 → 回報錯誤訊息，不要換方法硬推，也不要 force push。
- 內網 404 → 先確認 VPN，再回報使用者並請管理 aiweb01 的人確認 `/srv/www/case-repo/current` 是否指向存在的 release。

## 4. 不要做的事
- 不要在案例圖或說明裡寫成效數字，除非案例資料（`comics/specs/case-0NN.json` 的 `notes` 或案例本身）有寫。說明文字要誠實反映案例的限制（試用中、需人工核對等）。
- 不要改版面程式（`index.html`）。
- 不要把 token、金鑰寫進任何檔案或貼在回覆裡。

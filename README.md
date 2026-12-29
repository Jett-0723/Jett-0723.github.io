# Jett Huang｜個人作品集

乾淨起始版：保留既有版型、姓名、GitHub 連結與四個頁面。這個版本沒有已發布的專案，也不包含舊案例、原作者經歷或舊專案圖片。新專案可由 Markdown 自動產生靜態 HTML。

## 1. 第一次替換目前的 GitHub Repository

目前網站：<https://jett-0723.github.io/>。Repository：<https://github.com/Jett-0723/Jett-0723.github.io>。

**注意：瀏覽器的 Upload files 只會新增或覆寫檔案，不會刪除伺服器上已存在的舊文章或圖片。** 需要提交 Git 的刪除變更，才能讓舊文章網址不再出現在目前發布版本。

推薦使用 GitHub Desktop，或自己熟悉的 Git CLI。

1. 使用 GitHub Desktop 的 File → Clone repository → URL，輸入 `https://github.com/Jett-0723/Jett-0723.github.io.git`，將 repository clone 到電腦。如果已 clone，先 Fetch origin / Pull origin，確認在 `main` 分支，沒有未保存的個人變更。
2. 在 Repository → Show in Explorer 開啟 clone 的資料夾。先核對內容。若有你自己的新檔案，另外保留，避免覆蓋。
3. 刪除 clone 中舊的 `docs/`、`content/`、`site-assets/`；以及確認屬於舊 Hugo 模板的 `archetypes/`、`assets/`、`config/`、`i18n/`、`layouts/`、`static/`、`go.mod`。若有舊的 `.github/workflows/hugo.yml`，一併停用或移除。不要刪除 `.git/` 或其他自己新建立的檔案。
4. 把本 ZIP 解壓縮後的 **內部檔案與資料夾** 複製到 clone 的根目錄。不要多包一層資料夾。保留 `docs/.nojekyll`。
5. 回到 GitHub Desktop，確認 Changes 有舊案例與圖片的刪除、乾淨版檔案的新增或更新。填寫 Summary：`Reset portfolio for personal projects`，按 Commit to main，再按 Push origin。
6. GitHub Pages 仍維持 Settings → Pages → Deploy from a branch → `main` / `/docs`。待 Actions 部署成功，造訪首頁及作品集總覽；新首頁應顯示「尚未發布專案」，舊文章網址應找不到。

如果舊資料不應公開，建議先停止原網站公開並處理 repository 的公開狀態。上述的正常 Git 刪除只從目前分支移除檔案，**不會抹除先前的 Git commit 歷史**，或其他人已建立的副本。如果需要清理歷史，另行確認範圍並準備安全的遷移方案，不要直接 force push。

## 2. 本機預覽

直接開啟 `docs/index.html`，或者在專案根目錄執行：

```powershell
python -m http.server 8000 --directory docs
```

瀏覽 http://localhost:8000。不要直接修改解壓縮在 GitHub clone 之外的另一份資料，再忘記複製回 repository。

## 3. 新增自己的專案（推薦 Markdown，不用手寫 HTML）

### 一次性準備

電腦安裝 Python 3（<https://www.python.org/downloads/>）與 Pandoc（<https://pandoc.org/installing.html>）。確保終端機可執行 `python --version` 和 `pandoc --version`。

在 clone 的根目錄執行：

```powershell
python -m pip install -r requirements.txt
```

### 每次新增專案

1. 在專案的根目錄執行：

   ```powershell
   python new_project.py my-first-lab "我的第一個 LAB 專案"
   ```

   這會新增 `content/projects/my-first-lab/index.md`，預設為未發布草稿。也可以直接複製 `templates/project.md` 到自訂的專案資料夾，改名為 `index.md`。資料夾名稱只使用小寫英文字母、數字、連字號（例如 `network-lab`）。

2. 編輯 Markdown。上方的 YAML 欄位控制首頁與作品卡片：
   - `title` 專案名稱。
   - `summary` 首頁與總覽簡介。
   - `description` 頁面摘要。
   - `category` 卡片顯示分類文字。
   - `categories` 篩選器使用的機器分類，可多選：`network`（企業網路）、`security`（資訊安全）、`infra`（基礎架構）。
   - `tech` 技術關鍵字。
   - `weight` 排序，數字越小越前。
   - `draft` 完稿並確認授權後，改為 `false`。留在 `true` 不會生成靜態文章，但**不可將機密資料提交進公開 GitHub repository，即使是草稿**。

3. 可將自己擁有權限的封面圖片命名為 `feature.webp`、`feature.jpg` 或 `feature.png` 放在同資料夾。沒有封面也能正常發布，使用 JH 通用佔位設計。
   其他圖表放在同資料夾或其 `images/` 資料夾，文章使用相對路徑，例如 `![網路拓樸圖](architecture.png)`。請勿公開客戶 IP、序號、設定備份、帳號或未經允許的畫面。

4. 重新產生全部靜態網頁：

   ```powershell
   python build.py
   ```

   本程式會先建置及驗證所有本地連結，再替換 `docs/`；Windows 也可直接雙擊 `build.cmd`（需先完成一次性準備）。

5. 查看 `docs/index.html` 預覽。確認卡片、內容與圖片正確後，在 GitHub Desktop Commit to main → Push origin。須同時提交 `content/`、`docs/` 及其他已修改的來源檔案。GitHub Pages 會重新部署。**移除專案時也要提交生成資料夾中的檔案刪除。**

### 選擇首頁精選專案

在 `profile.json` 將 `featured` 改成專案的資料夾名稱，例如 `"featured": "my-first-lab"`。留空則自動使用排序第一個已發布的專案，沒有專案時顯示 JH 品牌畫面。

### 其他網頁編輯

- `profile.json`：姓名、標題、首頁介紹、GitHub 帳號。
- `content/about/index.md`：自己的自我介紹。
- `content/skills/index.md`：自己確認可呈現的技術領域。
- `site-assets/portfolio.css`：所有頁面的版型、配色。
- 不必手動編輯 `docs/`；下次建置會自動產生。

## 4. 選用：GitHub 自動建置（不必每次在自己的電腦跑 Python）

先完成第 1 節的乾淨版替換。此方案不是目前預設，現有 `main /docs` 方式可繼續使用。

若日後想直接從 GitHub 網頁編輯 Markdown：

1. 進入 Settings → Pages，將 Source 改為 GitHub Actions（不是 Deploy from a branch）。
2. 將 `templates/github-pages.yml.example` 複製為 `.github/workflows/portfolio-pages.yml`，commit 並 push。確認其他舊 Hugo Pages workflow 沒有在部署。
3. 到 Actions 運行或查看 **Build and publish portfolio**。此 workflow 會從 Markdown 生成完整網站並部署，無需手動更新 docs。精選專案與圖片亦可跟著更新。首次執行失敗請先看 Actions 的 log，不要同時切換兩種發佈方式。
4. 此方案需在 GitHub 上實際執行才能驗證。目前 ZIP 預設仍是可直接部署的靜態版。

官方說明：<https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages>。

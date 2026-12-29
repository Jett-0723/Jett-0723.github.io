# Julius Yu｜個人作品集

企業網路、資安與 IT 基礎架構專案作品集。此版本已將原始 Hugo 專案的六篇案例、圖片與個人資料轉成可直接供 GitHub Pages 服務的靜態網站，不需要在 GitHub 安裝 Hugo、Go 或主題模組。

## 本機預覽
解壓縮後直接用瀏覽器開啟 `docs/index.html`。也可以在本專案資料夾執行：

```bash
python -m http.server 8000 --directory docs
```

再瀏覽 http://localhost:8000。

## 發布到 GitHub Pages

1. 在 GitHub 建立 Public repository，若使用原帳號的個人網站，建議命名為 `JuliusYu327.github.io`。若該 repository 已存在，先備份並確認是否要用本 ZIP 的版本替換原本檔案。
2. 將本 ZIP 解壓縮，將內部的 `docs/`、`content/`、`site-assets/`、`profile.json`、`build.py`、`requirements.txt`、`README.md` 放在 repository 根目錄。不要將 ZIP 整包原樣上傳，也不要多套一層資料夾。請確保 `docs/.nojekyll` 也有提交。
3. 如果從舊 Hugo repository 遷移，停用或移除舊的 `.github/workflows/hugo.yml`，避免與新的 Pages 發布方式混淆。另行保留舊版作為備份。
4. 進入 repository 的 Settings → Pages，在 Build and deployment 區域選擇 **Deploy from a branch**。
5. 選擇 Branch：`main`、Folder：`/docs`，按 Save。
6. 待 GitHub 完成發布後，於 Settings → Pages 查看網站網址。若 repo 名稱是 `JuliusYu327.github.io`，預期網址為 `https://juliusyu327.github.io/`；其他 repo 名稱則會有子路徑，本網站也支援相對路徑部署。

## 更新自己的作品

- `profile.json`：姓名、頭銜、首頁介紹、精選作品與既有專案標籤。
- `content/about/index.md`：自我介紹。
- `content/skills/index.md`：技術專長。
- `content/projects/<專案名稱>/index.md`：專案全文；同資料夾放 `feature.webp` 或 `feature.jpg` 當封面，其他圖片使用相對路徑。
- 新專案可複製既有 Markdown 的 front matter，設定 title、description、summary、weight、categories、category 及 tech。categories 使用 network、security、infra 分類；weight 越小越前面。draft: true 不會生成網頁。
- 修改 `site-assets/portfolio.css` 可更新所有頁面的風格。

Markdown 或設定檔更新後，需要重新產生 docs 頁面再提交。如果只想快速修改靜態 HTML，也可以直接編輯 docs 內容，但下次重建會覆蓋這些直接修改。

### 重新產生網頁

本機安裝 Python 3、Pandoc（命令列需可執行），然後執行：

```bash
python -m pip install -r requirements.txt
python build.py
```

將產生的新 `docs/` 和來源檔案一起提交。不需要在 GitHub 上執行建置工具。

## 發布前檢查

GitHub Pages 網站是公開的。請自行確認所有文章、拓樸圖、日誌和設備截圖皆可對外分享，並移除客戶名稱、帳號、IP、憑證或其他機密資料（包含來源資料夾中未發布的內容）。本版本保留原始專案素材，未宣稱完成機密資料稽核。

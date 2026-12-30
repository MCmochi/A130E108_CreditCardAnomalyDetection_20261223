# 工具紀錄補充

工作區為雲端 Linux，專案根目錄為 /workspace/scratch/2cca2a75d978/work23。執行日期 2026-12-30。原始 CSV 只於本機讀取。

- Bash 與 Python 檢查目前目錄、資料、套件與指令位置。已用 SHA-256 核對使用者提供的 35 頁簡報與原簡報，兩者相符，另製作 15 頁 4:3 版本。
- 原工作區沒有可執行的 npm 版 Wrangler、Pi 或 Firebase。npm 以工作區專用目錄安裝，輸出包含第三方依賴的棄用提醒。GitHub CLI 比對官方最新版本後沿用新版。Colab 執行升級檢查後未重新安裝。以下指令將工作區工具連到使用者目錄。系統的 gh 路徑優先時，需先執行 export PATH。
- 檢查 Gradio 與 FastAPI 時先使用 TestClient，再用 uvicorn 啟動臨時服務。端點檢查結束後自動關閉。瀏覽器透過 Playwright 和 Chromium 驗證交易分數。
- 結果收錄於 records/run23.log、records/test23.log 與 ranking.csv。CLI 的標準輸出存於 versions.txt，依賴安裝結果見 deps23、cliout、colabcheck。錯誤資訊見 fire23、cloud23。
- GitHub 透過連接器進行版本控制，先讀取 main 的父提交，再以 create_blob、create_tree、create_commit、update_ref 上傳。GitHub Pages 使用 main 的 docs 目錄。部署後對照線上與本機檔案。
- 報告使用 Python、python-docx、Node.js 及 @oai/artifact-tool 產生，LibreOffice 與 PDF 工具驗證分頁。這些是文件生成工具，不是模型推論依賴。

```bash
mkdir -p "$HOME/.local/bin"
for tool in pi gh wrangler firebase colab; do
  if ! test -e "$HOME/.local/bin/$tool"; then
    ln -s "$PWD/build/cli/bin/$tool" "$HOME/.local/bin/$tool"
  fi
done
export PATH="$HOME/.local/bin:$PATH"
cd work23
python records/brief23.py
python records/report23.py
node --check records/review.mjs
node records/review.mjs
soffice --headless --convert-to pdf --outdir ../build ExecutionA.docx
pdfinfo ../build/ExecutionA.pdf
```

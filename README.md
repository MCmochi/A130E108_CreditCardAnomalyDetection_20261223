# A130E108 信用卡交易異常偵測

資工二A　謝瀚陞　｜　專案代號 20261223

[網站試算](https://mcmochi.github.io/A130E108_CreditCardAnomalyDetection_20261223/) · [簡報](ExecutionA.pptx) · [Word](ExecutionA.docx) · [操作紀錄](executionA.md) · [套件盤點](MyPythonPackages.md)

[實測排行榜](ranking.csv) 比較 10 種分類器與 3 種訓練方式。[algorithms](algorithms/) 每個組合各有一份含程式碼的說明。主目錄的 20261230 版本另收錄降維實驗，網站的延伸比較沿用該次結果。

## 執行方式

使用 Python 3.12，在此目錄開終端機。Windows 命令提示字元使用 .venv\Scripts\activate.bat 啟用虛擬環境。

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python test_service.py
python -m uvicorn server:app --port 8000
```

開啟 http://127.0.0.1:8000/ui/ 使用 Gradio，http://127.0.0.1:8000/docs 可測試 FastAPI。若有其他程式占用連接埠可更換 8000。請勿輸入卡號或個資。請只載入可信來源的 joblib 檔。

## 重新訓練

將原始 creditcard.csv 放入本目錄，欄位為 Time、V1 到 V28、Amount、Class，Class 為 0 或 1。原始資料不隨附。完整訓練會改寫成績與模型，單組另存 CSV。

```bash
python train.py
python make_guides.py
python export_web.py
python train.py SMOTE RandomForest
```

靜態頁面匯出支援 Extra Trees 和 Random Forest。網頁測試另需 Playwright 及 Chromium，指定 CHROME_BIN 為瀏覽器路徑，然後執行 python verify_web.py。validate.sh 用於此次 Linux 驗證。

## Windows 本機盤點

雙擊 WindowsInventory.cmd，可在 Windows 資料夾取得預設 Python 3 環境的 MyPythonPackages.md。有多個 Python 環境時，可用各自的 python.exe 執行 inventory.py 並指定輸出檔。UpdateCLI.ps1 為選用的安裝腳本，需先具備 Python、npm、winget，可能要求系統管理員權限。該腳本沒有在個人 Windows 電腦實測。

GitHub Pages 在儲存庫根目錄 docs 提供瀏覽器版。Firebase 與 Cloudflare 的 Python 服務部署方法見 DEPLOY.md。

[上一版的降維分析與成果報告](A130E108_CreditCardAnomalyDetection_20261230_OpenAICodex/)

[文件生成與工具紀錄](records/tools.md)

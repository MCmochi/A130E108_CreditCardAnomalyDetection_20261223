# A130E108 信用卡交易異常偵測

謝瀚陞，資工二A。專案代號 20261223，實測日期 2026-12-30。

[瀏覽器試算與排行榜](https://mcmochi.github.io/A130E108_CreditCardAnomalyDetection_20261223/) · [30 份實驗說明](algorithms) · [完整成績](ranking.csv) · [操作紀錄](executionA.md) · [套件清單](MyPythonPackages.md)

## 在本機執行

使用 Python 3.12，在專案根目錄執行以下指令。Windows 將第二行換成 `.venv\Scripts\activate.bat`（命令提示字元）。

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python test_service.py
python -m uvicorn server:app --port 8000
```

瀏覽 http://127.0.0.1:8000/ui/ 使用 Gradio，開啟 http://127.0.0.1:8000/docs 測試 FastAPI。請只載入自己訓練或信任來源的 model.joblib。此服務供教學，沒有帳號管理，不可輸入卡號或個資。

```bash
curl http://127.0.0.1:8000/health
curl -X POST http://127.0.0.1:8000/predict -H 'Content-Type: application/json' -d '{"values":[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,25]}'
```

## 重跑實驗

將原始 creditcard.csv 放在根目錄。需要 Time、V1 到 V28、Amount、Class 共 31 欄，Class 為 0 或 1。原始資料不納入公開庫。重新執行會更新模型和成績，先備份既有結果。

```bash
python train.py
python make_guides.py
python export_web.py
python test_service.py
```

單組範例為 `python train.py SMOTE ExtraTrees`。單組另存 CSV，不會覆寫全組模型。瀏覽器匯出支援 ExtraTrees 與 RandomForest。若新資料選出別種模型，請使用 Python 服務。前端測試需另裝 playwright 與 Chromium，執行 python verify_web.py。Windows 雙擊 WindowsInventory.cmd 可另存 Windows/MyPythonPackages.md。

## 發布方式

GitHub Pages 使用 main 的 /docs。也可解壓專案後直接用瀏覽器開啟 docs/index.html，前端可離線完成模型推論。Python 後端的部署步驟見 [DEPLOY.md](DEPLOY.md)。

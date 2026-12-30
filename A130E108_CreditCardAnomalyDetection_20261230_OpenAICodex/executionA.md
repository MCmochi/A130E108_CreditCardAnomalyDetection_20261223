# 信用卡異常偵測實作紀錄

資工二A　謝瀚陞　A130E108　2026-12-30

## 1. 執行目錄與套件

本次在 Linux 雲端工作區執行，非個人 Windows 主機。下面依功能整理可重跑的完整專案指令與關鍵結果。安裝日誌省略下載進度、重複套件訊息與憑證。程式碼見同目錄 Python 檔。先前專案的資料位於 ../upload/creditcard.csv。

```bash
pwd
ls -lh ../upload
python -V
python -m pip list
which python pip gh firebase wrangler pi colab node
python -m venv --system-site-packages .venv
ln -s ../upload/creditcard.csv creditcard.csv
.venv/bin/python -m pip install imbalanced-learn gradio
.venv/bin/pip install socksio
.venv/bin/python -m pip show umap-learn numba scikit-learn
.venv/bin/pip install umap-learn
.venv/bin/python inventory.py
.venv/bin/python -m pip check
```

工作目錄 /workspace/scratch/2cca2a75d978/lab。Python 3.12.16。原有 scikit-learn、FastAPI、Uvicorn，補入 imbalanced-learn、Gradio 等。服務首次測試缺少 socksio，補裝後成功。加入降維時先建立三份演算法說明，檢查後安裝 UMAP。最終可見套件 162 個，pip check 無相依衝突。完整套件與路徑見 MyPythonPackages.md。從下載版重建環境可直接用 python -m pip install -r requirements.txt。CLI 的 Colab 使用獨立環境。

## 2. CLI 安裝與版本

```bash
gh --version
node -v
npm list -g --depth=0
npm install -g wrangler @earendil-works/pi-coding-agent firebase-tools --fetch-retries=1
python -m venv ../build/colab
../build/colab/bin/pip install google-colab-cli
mkdir -p ~/.local/bin
ln -s "$PWD/../build/colab/bin/colab" ~/.local/bin/colab
curl -fsSL https://api.github.com/repos/cli/cli/releases/latest -o ../build/gh.json
curl -fLsS https://github.com/cli/cli/releases/download/v2.108.0/gh_2.108.0_linux_amd64.tar.gz -o ../build/gh.tgz
(cd ../build && echo '09e70fd99387e52be0194131aafbac111d3404970ccc0a936f77654bba5f691e  gh.tgz' | sha256sum -c && tar xzf gh.tgz gh_2.108.0_linux_amd64/bin/gh && install gh_2.108.0_linux_amd64/bin/gh ~/.local/bin/gh)
export PATH="$HOME/.local/bin:$PATH"
gh --version
wrangler --version
firebase --version
pi --version
colab --version
../build/colab/bin/python -c "import importlib.metadata as m;print(m.version('google-colab-cli'))"
```

GitHub CLI 由 2.46.0 更新至使用者目錄的 2.108.0，校驗通過。預設 /usr/bin/gh 仍是原版，需使用上方 PATH。Wrangler 4.177.0、Firebase 16.0.1、Pi Coding Agent 1.12.0。Colab 不接受 --version，改讀套件版本得到 0.8.1。npm 顯示部分依賴安裝腳本警告，未放寬全域設定。此處僅驗證工具可啟動，並未完成各服務的登入。

## 3. 分類、降維及輸出

```bash
LOKY_MAX_CPU_COUNT=2 .venv/bin/python -u train.py > ../build/trainlog 2>&1
.venv/bin/python make_guides.py
OMP_NUM_THREADS=2 NUMBA_NUM_THREADS=2 .venv/bin/python -u advanced.py > ../build/advancedlog 2>&1
.venv/bin/python export_web.py
```

原始 284,807 筆，缺值 0，去重 1,081 筆。訓練、驗證、測試各 170,235、56,745、56,746 筆，異常各 284、94、95 筆。分層亂數種子 42。只用訓練集標準化及重採樣。程式以驗證集最大 F1 選門檻，按驗證 PR-AUC 選服務模型。測試集依梯形 PR-AUC 排名。秒數含重採樣、訓練、選門檻與預測，降維組還包含投影時間。每列含共用的處理成本，不宜直接相加。

| method | model | PR_AUC | ROC_AUC | F1 | Recall | Precision | seconds | TP | FP | FN |
|---|---|---|---|---|---|---|---|---|---|---|
| Original | ExtraTrees | 0.86481 | 0.94652 | 0.87293 | 0.83158 | 0.9186 | 17.8743 | 79 | 7 | 16 |
| SMOTE | ExtraTrees | 0.86433 | 0.97079 | 0.87151 | 0.82105 | 0.92857 | 10.38906 | 78 | 6 | 17 |
| ADASYN | ExtraTrees | 0.86 | 0.96001 | 0.8284 | 0.73684 | 0.94595 | 10.42777 | 70 | 4 | 25 |
| SMOTE | RandomForest | 0.84563 | 0.96969 | 0.82022 | 0.76842 | 0.87952 | 40.71286 | 73 | 10 | 22 |
| Original | RandomForest | 0.84446 | 0.93075 | 0.85876 | 0.8 | 0.92683 | 29.93571 | 76 | 6 | 19 |
| ADASYN | RandomForest | 0.82781 | 0.96547 | 0.81564 | 0.76842 | 0.86905 | 52.45979 | 73 | 11 | 22 |
| SMOTE | HistBoost | 0.79715 | 0.9781 | 0.82609 | 0.8 | 0.85393 | 9.10989 | 76 | 13 | 19 |
| Original | DecisionTree | 0.78036 | 0.88413 | 0.83529 | 0.74737 | 0.94667 | 21.80517 | 71 | 4 | 24 |
| ADASYN | HistBoost | 0.76974 | 0.97427 | 0.81111 | 0.76842 | 0.85882 | 9.97819 | 73 | 12 | 22 |
| Original | LDA | 0.74984 | 0.9788 | 0.82873 | 0.78947 | 0.87209 | 1.17706 | 75 | 11 | 20 |
| Original | Ridge | 0.74984 | 0.9788 | 0.82873 | 0.78947 | 0.87209 | 0.43778 | 75 | 11 | 20 |
| Original | Logistic | 0.74063 | 0.96788 | 0.79167 | 0.8 | 0.78351 | 0.49407 | 76 | 21 | 19 |
| SMOTE | LinearSVM | 0.71915 | 0.97197 | 0.8046 | 0.73684 | 0.88608 | 4.20472 | 70 | 9 | 25 |
| SMOTE | Logistic | 0.71885 | 0.968 | 0.81143 | 0.74737 | 0.8875 | 6.25838 | 71 | 9 | 24 |
| ADASYN | Logistic | 0.70918 | 0.95243 | 0.81143 | 0.74737 | 0.8875 | 2.51525 | 71 | 9 | 24 |
| ADASYN | LinearSVM | 0.70638 | 0.95874 | 0.81143 | 0.74737 | 0.8875 | 2.56024 | 71 | 9 | 24 |
| Original | LinearSVM | 0.7052 | 0.9717 | 0.76289 | 0.77895 | 0.74747 | 0.66434 | 74 | 25 | 21 |
| ADASYN | QDA | 0.67019 | 0.96595 | 0.68394 | 0.69474 | 0.67347 | 2.19882 | 66 | 32 | 29 |
| SMOTE | QDA | 0.65225 | 0.97102 | 0.68932 | 0.74737 | 0.63964 | 3.38406 | 71 | 40 | 24 |
| Original | QDA | 0.62551 | 0.97723 | 0.64516 | 0.73684 | 0.57377 | 0.65136 | 70 | 52 | 25 |
| Original | HistBoost | 0.4949 | 0.73722 | 0.59494 | 0.49474 | 0.74603 | 7.68662 | 47 | 16 | 48 |
| ADASYN | GaussianNB | 0.45581 | 0.96161 | 0.18849 | 0.81053 | 0.10665 | 1.20799 | 77 | 645 | 18 |
| SMOTE | GaussianNB | 0.45472 | 0.9597 | 0.1878 | 0.81053 | 0.10621 | 2.58771 | 77 | 648 | 18 |
| Original | GaussianNB | 0.438 | 0.96608 | 0.18027 | 0.77895 | 0.10193 | 0.21243 | 74 | 652 | 21 |
| SMOTE | Ridge | 0.33523 | 0.95862 | 0.48462 | 0.66316 | 0.38182 | 3.99967 | 63 | 102 | 32 |
| SMOTE | LDA | 0.33523 | 0.95862 | 0.48462 | 0.66316 | 0.38182 | 5.86233 | 63 | 102 | 32 |
| SMOTE | DecisionTree | 0.26598 | 0.91303 | 0.64935 | 0.78947 | 0.55147 | 49.52655 | 75 | 61 | 20 |
| ADASYN | Ridge | 0.18961 | 0.95159 | 0.2981 | 0.57895 | 0.20073 | 1.34383 | 55 | 219 | 40 |
| ADASYN | LDA | 0.18961 | 0.95159 | 0.2981 | 0.57895 | 0.20073 | 2.57097 | 55 | 219 | 40 |
| ADASYN | DecisionTree | 0.10867 | 0.93638 | 0.32906 | 0.81053 | 0.20643 | 25.26121 | 77 | 296 | 18 |

### 二維投影搭配 Extra Trees

共同隨機抽取訓練集 8,000 筆作參考樣本。PCA 直接投影，t-SNE 與 UMAP 使用八近鄰距離加權內插其餘交易，全部交易仍用於對應的訓練、驗證或測試。UMAP 0.6.1 提示沿用舊版預設布局。這些數字反映二維與所選投影方法，不宜推論其他維度。

| reduction | method | model | PR_AUC | ROC_AUC | F1 | Recall | Precision | seconds | TP | FP | FN |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PCA | Original | ExtraTrees | 0.00632 | 0.54796 | 0.02113 | 0.03158 | 0.01587 | 3.26569 | 3 | 186 | 92 |
| PCA | ADASYN | ExtraTrees | 0.0138 | 0.61418 | 0.0137 | 0.02105 | 0.01015 | 11.56483 | 2 | 195 | 93 |
| t-SNE | Original | ExtraTrees | 0.47683 | 0.80824 | 0.4973 | 0.48421 | 0.51111 | 79.31301 | 46 | 44 | 49 |
| t-SNE | ADASYN | ExtraTrees | 0.30449 | 0.89221 | 0.2953 | 0.46316 | 0.21675 | 83.44073 | 44 | 159 | 51 |
| UMAP | Original | ExtraTrees | 0.23279 | 0.73723 | 0.29577 | 0.22105 | 0.44681 | 208.38179 | 21 | 26 | 74 |
| UMAP | ADASYN | ExtraTrees | 0.17609 | 0.90649 | 0.1516 | 0.27368 | 0.10484 | 213.70206 | 26 | 222 | 69 |

原始 Extra Trees 的測試 PR-AUC 為 0.8648，抓到 79 筆異常，漏報 16，誤報 7。驗證集優勝為 ADASYN 搭配 Extra Trees，測試命中 70、漏報 25、誤報 4。二維最高為 t-SNE 與 Original，PR-AUC 為 0.4768。完整精度、門檻和時間見 ranking.csv 與 advanced.csv。

## 4. 網站與 API

```bash
.venv/bin/python test_service.py
.venv/bin/python -m playwright install chromium --only-shell
mkdir -p ../build/browser
(cd ../build/browser && npm install @sparticuz/chromium --no-audit --no-fund && node -e "import('@sparticuz/chromium').then(async m=>console.log(await m.default.executablePath()))")
CHROME_BIN=/tmp/chromium .venv/bin/python verify_web.py
firebase projects:list --non-interactive
wrangler whoami
curl -fsSL https://mcmochi.github.io/A130E108_CreditCardAnomalyDetection_20261223/
```

系統 Chromium 缺主程式，Playwright 直接下載失敗，因此使用 npm 的 Chromium 測試。訓練期間曾因匯出版本不同造成列數不符，30 組完成後重新匯出並通過。API 與瀏覽器實測輸出如下。

```text
/health 200
/ui/ 200
/docs 200
/openapi.json 200
200 {'model': 'ExtraTrees', 'method': 'ADASYN', 'score': 0.025, 'threshold': 0.575, 'alert': False}
Invalid shape: 422
16 browser scores match Python
filter, invalid input: PASS
```

本機持續提供服務的啟動方式為 `.venv/bin/python -m uvicorn server:app --port 8000`。這次以 TestClient 驗證。Firebase 要求登入，Wrangler 顯示未驗證使用者。兩者尚未部署。GitHub 使用連接器的 get_repo、fetch_commit、create_blob、create_tree、create_commit 與 update_ref。GitHub Pages 提交 448bd3a，首頁由首次 404 轉為 200，下載的 data.js 與 ranking.csv 和本機逐位元組一致。Google Drive 以 create_folder 建立專案備份目錄。原始信用卡資料和金鑰均不納入備份或公開發佈。

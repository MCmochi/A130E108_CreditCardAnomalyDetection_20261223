from pathlib import Path
import pandas as pd
d=pd.read_csv('ranking.csv')
a=pd.read_csv('advanced.csv')
assert len(a)==6 and len(d)==30
def tab(df):
    fields=['method','model','PR_AUC','ROC_AUC','F1','Recall','Precision','seconds','TP','FP','FN']
    if 'reduction' in df:fields.insert(0,'reduction')
    return '| '+' | '.join(fields)+' |\n|'+'---|'*len(fields)+'\n'+'\n'.join('| '+' | '.join(map(str,row))+' |' for row in df[fields].round(5).values.tolist())
r=a.loc[a.PR_AUC.idxmax()]
s="""# 信用卡異常偵測實作紀錄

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

"""+tab(d)+"""

### 二維投影搭配 Extra Trees

共同隨機抽取訓練集 8,000 筆作參考樣本。PCA 直接投影，t-SNE 與 UMAP 使用八近鄰距離加權內插其餘交易，全部交易仍用於對應的訓練、驗證或測試。UMAP 0.6.1 提示沿用舊版預設布局。這些數字反映二維與所選投影方法，不宜推論其他維度。

"""+tab(a)+f"""

原始 Extra Trees 的測試 PR-AUC 為 0.8648，抓到 79 筆異常，漏報 16，誤報 7。驗證集優勝為 ADASYN 搭配 Extra Trees，測試命中 70、漏報 25、誤報 4。二維最高為 {r.reduction} 與 {r.method}，PR-AUC 為 {r.PR_AUC:.4f}。完整精度、門檻和時間見 ranking.csv 與 advanced.csv。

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
"""+Path('reporting/sfinal').read_text()+Path('reporting/webfinal').read_text()+"""```

本機持續提供服務的啟動方式為 `.venv/bin/python -m uvicorn server:app --port 8000`。這次以 TestClient 驗證。Firebase 要求登入，Wrangler 顯示未驗證使用者。兩者尚未部署。GitHub 使用連接器的 get_repo、fetch_commit、create_blob、create_tree、create_commit 與 update_ref。GitHub Pages 提交 448bd3a，首頁由首次 404 轉為 200，下載的 data.js 與 ranking.csv 和本機逐位元組一致。Google Drive 以 create_folder 建立專案備份目錄。原始信用卡資料和金鑰均不納入備份或公開發佈。
"""
Path('executionA.md').write_text(s)

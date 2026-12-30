# 信用卡交易異常偵測執行紀錄

謝瀚陞　資工二A　A130E108　2026-12-30

本次在 Linux 工作區 /workspace/scratch/2cca2a75d978/work23 執行，沿用上次的 Python 虛擬環境與上傳的 creditcard.csv。上傳的 ProjectReport.pptx 與上次 35 頁版本的 SHA-256 一致。原簡報保留，另製作 15 頁操作版。這不是個人 Windows 電腦的實際清單。

原始資料 284,807 筆，異常 492 筆，無缺值。刪除 1,081 筆完全重複的交易後，依標籤分層切分。訓練集有 170,235 筆，驗證集有 56,745 筆，測試集有 56,746 筆。三者含異常 284、94、95 筆。模型只使用訓練資料估計標準化參數及合成樣本。

## 指令與執行方式

命令依工作階段整理。validate.sh 下方為腳本內文，不需要再執行一次。ln 僅供首次建立連結。下載版請按 README 建立環境，直接放入 CSV。GitHub 推送透過 GitHub 連接器進行，使用 fetch_commit、create_blob、create_tree、create_commit 和 update_ref，保留既有 20261230 專案。原始 CSV、虛擬環境及登入資料不公開。

GitHub Pages 提供瀏覽器推論。Gradio 與 FastAPI 已在 Linux 以 TestClient 及實際 HTTP 測試，驗證後停止本機程序。Firebase Hosting 模擬器首頁回傳 200，內容與本機一致。Wrangler 因系統不支援 uv_interface_addresses 而未啟動，改以 Node.js 測試 Worker 模擬路由並通過。Firebase 與 Cloudflare 均未登入，兩站未正式部署。

```text
# 01  核對來源與環境（從工作區根目錄開始）
pwd
ls -lh upload
sha256sum upload/ProjectReport.pptx lab/ProjectReport.pptx
which python pip gh colab firebase wrangler pi
python -V
gh --version
curl -fsSL https://api.github.com/repos/cli/cli/releases/latest | python -c "import json,sys; print(json.load(sys.stdin)['tag_name'])"
# 02  沿用現有 GitHub CLI 與 Colab 環境，安裝工作區缺少的 CLI
mkdir -p build/cli/bin
(cd build && ln -sf "$PWD/colab/bin/colab" cli/bin/colab && ln -sf "$PWD/gh_2.108.0_linux_amd64/bin/gh" cli/bin/gh)
build/colab/bin/pip install -U google-colab-cli
(cd build && npm install -g --prefix "$PWD/cli" wrangler @earendil-works/pi-coding-agent firebase-tools --fetch-retries=1 --no-audit)
export PATH="$PWD/build/cli/bin:$PATH"
for tool in gh wrangler firebase pi; do which "$tool"; "$tool" --version; done
which colab
build/colab/bin/python -c 'import importlib.metadata as m;print(m.version("google-colab-cli"))'
firebase projects:list --non-interactive
wrangler whoami
# 03  重用已有的 Python 環境並檢查依賴
cd work23
ln -s ../lab/.venv .venv
ln -s ../upload/creditcard.csv creditcard.csv
.venv/bin/python -m pip check
.venv/bin/python -m pip install --no-index -r requirements.txt
.venv/bin/python inventory.py
# 04  依次執行 10 個分類器 × 3 種訓練方式
LOKY_MAX_CPU_COUNT=2 .venv/bin/python -u train.py > ../build/run23.log 2>&1
# 05  驗證程式、瀏覽器與 HTTP 服務
(cd ../build && node -e "import('@sparticuz/chromium').then(async m=>console.log(await m.default.executablePath()))")
export PATH="$PWD/.venv/bin:$PATH"
bash validate.sh > ../build/test23.log 2>&1
set -eu
python make_guides.py
python export_web.py
python test_service.py
CHROME_BIN=${CHROME_BIN:-/tmp/chromium} python verify_web.py
python -m uvicorn server:app --host 127.0.0.1 --port 8061 > server23.log 2>&1 &
pid=$!
trap 'kill "$pid" 2>/dev/null || true' EXIT
for x in $(seq 1 90);do
 if curl -fsS http://127.0.0.1:8061/health 2>/dev/null; then break; fi
 sleep 1
done
echo
curl -sf -o /dev/null -w "Gradio /ui/ %{http_code}\n" http://127.0.0.1:8061/ui/
curl -fsS -X POST http://127.0.0.1:8061/predict -H 'Content-Type: application/json' -d '{"values":[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,25]}'
echo
# 06  部署測試與網站核對
firebase emulators:start --only hosting --project demo-a130e108-20261223 --non-interactive
curl -fsS http://127.0.0.1:5000/ -o ../build/fpage
cmp ../build/fpage docs/index.html
wrangler pages dev docs --port 8788 --ip 127.0.0.1 --compatibility-date=2025-09-01
node test_worker.mjs
git init -b main
git add .
git commit -m "完成 30 組信用卡異常偵測實測及操作報告"
git archive -o /mnt/data/CreditCard_20261223.zip HEAD
curl -fsSL https://mcmochi.github.io/A130E108_CreditCardAnomalyDetection_20261223/
```

## 套件與 CLI

完整 162 筆套件詳見 [MyPythonPackages.md](MyPythonPackages.md)。pip check 顯示 No broken requirements found。安裝輸出見 records/deps23、records/cliout 和 records/colabcheck。

```text
/workspace/scratch/2cca2a75d978/build/cli/bin/gh
gh version 2.108.0 (2026-12-16)
https://github.com/cli/cli/releases/tag/v2.108.0
/workspace/scratch/2cca2a75d978/build/cli/bin/wrangler
4.177.0
/workspace/scratch/2cca2a75d978/build/cli/bin/firebase
16.0.1
/workspace/scratch/2cca2a75d978/build/cli/bin/pi
1.12.0
/workspace/scratch/2cca2a75d978/build/cli/bin/colab
0.8.1
```

## 實測結果

原始 Extra Trees 的測試 PR-AUC 為 0.8648，命中 79 筆、漏報 16 筆、誤報 7 筆。網站依驗證集 PR-AUC 選出 ADASYN Extra Trees，門檻 0.575，測試集命中 70 筆、漏報 25 筆、誤報 4 筆。這次重採樣降低部分誤報，代價是漏掉更多異常。實際使用前還需按交易時間回測。

PR-AUC 採梯形積分。每組秒數包含重採樣、訓練、驗證門檻選擇及預測。共用的重採樣時間逐列計算，不能直接加總。部分實驗期間 CLI 相依套件同時編譯，單次耗時不宜直接用來判斷模型速度。

### Original

| 分類器 | PR-AUC | ROC-AUC | F1 | Recall | 誤報 | 漏報 | 秒 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ExtraTrees | 0.8648 | 0.9465 | 0.8729 | 0.8316 | 7 | 16 | 9.68 |
| RandomForest | 0.8445 | 0.9308 | 0.8588 | 0.8000 | 6 | 19 | 29.80 |
| DecisionTree | 0.7804 | 0.8841 | 0.8353 | 0.7474 | 4 | 24 | 15.91 |
| LDA | 0.7498 | 0.9788 | 0.8287 | 0.7895 | 11 | 20 | 1.05 |
| Ridge | 0.7498 | 0.9788 | 0.8287 | 0.7895 | 11 | 20 | 0.29 |
| Logistic | 0.7406 | 0.9679 | 0.7917 | 0.8000 | 21 | 19 | 0.62 |
| LinearSVM | 0.7052 | 0.9717 | 0.7629 | 0.7789 | 25 | 21 | 0.70 |
| QDA | 0.6255 | 0.9772 | 0.6452 | 0.7368 | 52 | 25 | 1.02 |
| HistBoost | 0.4949 | 0.7372 | 0.5949 | 0.4947 | 16 | 48 | 3.76 |
| GaussianNB | 0.4380 | 0.9661 | 0.1803 | 0.7789 | 652 | 21 | 0.36 |

### SMOTE

| 分類器 | PR-AUC | ROC-AUC | F1 | Recall | 誤報 | 漏報 | 秒 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ExtraTrees | 0.8643 | 0.9708 | 0.8715 | 0.8211 | 6 | 17 | 31.87 |
| RandomForest | 0.8456 | 0.9697 | 0.8202 | 0.7684 | 10 | 22 | 110.26 |
| HistBoost | 0.7972 | 0.9781 | 0.8261 | 0.8000 | 13 | 19 | 62.21 |
| LinearSVM | 0.7191 | 0.9720 | 0.8046 | 0.7368 | 9 | 25 | 5.29 |
| Logistic | 0.7189 | 0.9680 | 0.8114 | 0.7474 | 9 | 24 | 6.26 |
| QDA | 0.6523 | 0.9710 | 0.6893 | 0.7474 | 40 | 24 | 11.68 |
| GaussianNB | 0.4547 | 0.9597 | 0.1878 | 0.8105 | 648 | 18 | 3.42 |
| Ridge | 0.3352 | 0.9586 | 0.4846 | 0.6632 | 102 | 32 | 4.10 |
| LDA | 0.3352 | 0.9586 | 0.4846 | 0.6632 | 102 | 32 | 9.61 |
| DecisionTree | 0.2660 | 0.9130 | 0.6494 | 0.7895 | 61 | 20 | 61.35 |

### ADASYN

| 分類器 | PR-AUC | ROC-AUC | F1 | Recall | 誤報 | 漏報 | 秒 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ExtraTrees | 0.8600 | 0.9600 | 0.8284 | 0.7368 | 4 | 25 | 14.23 |
| RandomForest | 0.8278 | 0.9655 | 0.8156 | 0.7684 | 11 | 22 | 53.88 |
| HistBoost | 0.7697 | 0.9743 | 0.8111 | 0.7684 | 12 | 22 | 9.75 |
| Logistic | 0.7092 | 0.9524 | 0.8114 | 0.7474 | 9 | 24 | 3.80 |
| LinearSVM | 0.7064 | 0.9587 | 0.8114 | 0.7474 | 9 | 24 | 4.00 |
| QDA | 0.6702 | 0.9659 | 0.6839 | 0.6947 | 32 | 29 | 3.77 |
| GaussianNB | 0.4558 | 0.9616 | 0.1885 | 0.8105 | 645 | 18 | 2.17 |
| Ridge | 0.1896 | 0.9516 | 0.2981 | 0.5789 | 219 | 40 | 2.17 |
| LDA | 0.1896 | 0.9516 | 0.2981 | 0.5789 | 219 | 40 | 5.28 |
| DecisionTree | 0.1087 | 0.9364 | 0.3291 | 0.8105 | 296 | 18 | 26.95 |

## 訓練輸出原文

各列依次為 PR-AUC、ROC-AUC、F1、Recall、Precision 與秒數。

```text
raw (284807, 31) missing 0 duplicates 1081
[(170235, 284), (56745, 94), (56746, 95)]
Original [169951    284] 7.425100000091334e-05
Logistic [0.7406333457497113, 0.9678775587182463, 0.7916666666666666, 0.8, 0.7835051546391752, 0.6242521050000107]
Ridge [0.7498353937262858, 0.9788033657602552, 0.8287292817679558, 0.7894736842105263, 0.872093023255814, 0.29404504100000395]
LinearSVM [0.7051989521633881, 0.9717005971000652, 0.7628865979381443, 0.7789473684210526, 0.7474747474747475, 0.6984348809999972]
GaussianNB [0.4380025478778348, 0.9660806842263201, 0.18026796589524968, 0.7789473684210526, 0.10192837465564739, 0.3629143429999999]
LDA [0.7498354223936993, 0.9788039231899098, 0.8287292817679558, 0.7894736842105263, 0.872093023255814, 1.0544125430000122]
QDA [0.6255117404508401, 0.9772317857537702, 0.6451612903225806, 0.7368421052631579, 0.5737704918032787, 1.0155837560000123]
DecisionTree [0.7803581304800103, 0.8841349016926352, 0.8352941176470589, 0.7473684210526316, 0.9466666666666667, 15.907439607000015]
ExtraTrees [0.864805615442015, 0.9465199202132355, 0.8729281767955801, 0.8315789473684211, 0.9186046511627907, 9.679535525000006]
HistBoost [0.4949035268940615, 0.7372197638542173, 0.5949367088607594, 0.49473684210526314, 0.746031746031746, 3.7593247700000063]
RandomForest [0.8444621130371012, 0.9307526508102704, 0.8587570621468926, 0.8, 0.926829268292683, 29.799261505999993]
SMOTE [169951 169951] 2.3852261369999894
Logistic [0.7188521526797212, 0.968004838489403, 0.8114285714285714, 0.7473684210526316, 0.8875, 6.264154452000014]
Ridge [0.33522970021071713, 0.9586197670129852, 0.4846153846153846, 0.6631578947368421, 0.38181818181818183, 4.096185518999988]
LinearSVM [0.7191459904178282, 0.9719657478058176, 0.8045977011494253, 0.7368421052631579, 0.8860759493670886, 5.286454848000005]
GaussianNB [0.454717742178621, 0.9596974643454058, 0.1878048780487805, 0.8105263157894737, 0.10620689655172413, 3.417462099000005]
LDA [0.33522970021071713, 0.9586197670129852, 0.4846153846153846, 0.6631578947368421, 0.38181818181818183, 9.61344045399997]
QDA [0.652253572468044, 0.97102239102018, 0.6893203883495146, 0.7473684210526316, 0.6396396396396397, 11.682814046999994]
DecisionTree [0.2659778404927593, 0.9130344705207973, 0.6493506493506493, 0.7894736842105263, 0.5514705882352942, 61.350041140999934]
ExtraTrees [0.8643349897108119, 0.9707910577134793, 0.8715083798882681, 0.8210526315789474, 0.9285714285714286, 31.87323788400002]
HistBoost [0.7971502250893929, 0.9780968236729225, 0.8260869565217391, 0.8, 0.8539325842696629, 62.212840844]
RandomForest [0.8456316860390213, 0.9696939432480869, 0.8202247191011236, 0.7684210526315789, 0.8795180722891566, 110.25907742900003]
ADASYN [169951 169974] 1.6154193090000035
Logistic [0.7091757543532998, 0.9524321120359283, 0.8114285714285714, 0.7473684210526316, 0.8875, 3.7974169510000593]
Ridge [0.18961232564670932, 0.9515892783980215, 0.2981029810298103, 0.5789473684210527, 0.20072992700729927, 2.173025765000034]
LinearSVM [0.7063782524678758, 0.9587407292480553, 0.8114285714285714, 0.7473684210526316, 0.8875, 3.9990016660000265]
GaussianNB [0.4558069560495164, 0.9616050815287323, 0.18849449204406366, 0.8105263157894737, 0.10664819944598337, 2.171675114999971]
LDA [0.18961232564670932, 0.9515892783980215, 0.2981029810298103, 0.5789473684210527, 0.20072992700729927, 5.277665192999962]
QDA [0.6701889647792261, 0.965946250774595, 0.6839378238341969, 0.6947368421052632, 0.673469387755102, 3.773455039000055]
DecisionTree [0.10866953433510171, 0.9363818541782604, 0.32905982905982906, 0.8105263157894737, 0.2064343163538874, 26.953440926999974]
ExtraTrees [0.8600022495088621, 0.9600060945642248, 0.8284023668639053, 0.7368421052631579, 0.9459459459459459, 14.22602473400002]
HistBoost [0.7697401052317265, 0.9742653309413407, 0.8111111111111111, 0.7684210526315789, 0.8588235294117647, 9.753406118000044]
RandomForest [0.8278102223946691, 0.9654745723817763, 0.8156424581005587, 0.7684210526315789, 0.8690476190476191, 53.884396615000014]
```

## 服務與瀏覽器測試

```text
30 unique configurations and confusion matrices checked
ExtraTrees ADASYN 0.575 40
/health 200
/ui/ 200
/docs 200
/openapi.json 200
200 {'model': 'ExtraTrees', 'method': 'ADASYN', 'score': 0.025, 'threshold': 0.575, 'alert': False}
Invalid shape: 422
16 browser scores match Python
filter, invalid input: PASS
{"model":"ExtraTrees","method":"ADASYN","fields":["Time","V1","V2","V3","V4","V5","V6","V7","V8","V9","V10","V11","V12","V13","V14","V15","V16","V17","V18","V19","V20","V21","V22","V23","V24","V25","V26","V27","V28","Amount"]}
Gradio /ui/ 200
{"model":"ExtraTrees","method":"ADASYN","score":0.025,"threshold":0.575,"alert":false}
```

## 部署帳戶狀態

```text
Error: Failed to authenticate, have you run firebase login?

Getting User settings...
You are not authenticated. Please run `wrangler login`.
To deploy without logging in, run a command like `wrangler deploy --temporary` to use a temporary preview account.
```


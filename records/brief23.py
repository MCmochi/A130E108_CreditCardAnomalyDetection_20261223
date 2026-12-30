from pathlib import Path
import json,pandas as pd
d=pd.read_csv('ranking.csv')
assert len(d)==30
P=[]
def add(t,*a):P.append([t,list(a)])
add('信用卡交易異常偵測','10 種分類器與 3 種訓練方式的實測','崑山科技大學　資工二A　謝瀚陞','A130E108　　專案代號 20261223')
add('哪種方法抓到最多異常？','原始 Extra Trees 的 PR-AUC 為 0.8648，在 95 筆異常中抓到 79 筆，另有 7 筆誤報。','SMOTE 版少抓到 1 筆，少了 1 筆誤報。ADASYN 版少抓到 9 筆，少了 3 筆誤報。','以下實驗共用驗證集和測試集。重採樣只改變訓練資料，保留測試集的真實異常比例。')
add('檢查 Python 與套件位置','執行 python -V 與 python inventory.py，透過 importlib.metadata 讀取套件版本和檔案位置。','雲端 Linux 的 Python 3.12.16 可見 162 個套件。MyPythonPackages.md 也列出獨立執行入口。','Windows 使用者可雙擊 WindowsInventory.cmd。輸出會另存於 Windows 資料夾，不會覆蓋雲端紀錄。')
add('命令列工具的檢查結果','使用 gh --version 等指令檢查版本。GitHub CLI 2.108.0 已可使用，系統版 2.46.0 保留。','npm 提供 Wrangler 4.177.0、Pi Coding Agent 1.12.0 和 Firebase CLI 16.0.1。','Colab CLI 0.8.1 在獨立環境。執行 pip install -U google-colab-cli 後版本維持不變。')
add('資料中只有 0.1727% 是異常','284,807 筆交易中有 492 筆異常。全部預測正常仍有 99.83% 準確率，卻會漏掉所有異常。','檔案沒有缺值。刪除 1,081 筆完全重複的紀錄後，剩 283,726 筆，其中 473 筆異常。','模型輸入為 Time、V1 至 V28 與 Amount。Class 只作為標籤。')
add('切分資料並執行模型','執行 python train.py，依標籤分層切成訓練集 170,235 筆、驗證集 56,745 筆及測試集 56,746 筆。','訓練集決定標準化參數。驗證集用於挑選模型，並決定每組 F1 最高的警示門檻。','執行 python make_guides.py，將三十組成績與程式碼寫入 algorithms 目錄。')
add('三種方式如何處理類別不平衡？','Original 保留 169,951 筆正常交易及 284 筆異常交易。','SMOTE 在少數類近鄰之間產生新樣本，訓練集中的異常筆數增至 169,951 筆。','ADASYN 將較多合成樣本放在難以區分的區域，訓練集中的異常筆數增至 169,974 筆。')
add('怎麼看懂實測排行榜？','PR-AUC 衡量精確率與召回率的取捨，以梯形積分計算。ROC-AUC 衡量異常交易排在正常交易前面的能力。','Recall 表示抓到多少比例的異常。F1 是精確率與召回率的調和平均。','每列秒數包含該方法的重採樣、訓練、搜尋門檻和預測。部分測試與 CLI 編譯同時進行，秒數受主機負載影響。')
for mode in ('Original','SMOTE','ADASYN'):
 x=d[d.method==mode]
 rows=[['分類器','PR-AUC','ROC-AUC','F1','Recall','誤報','秒']]+[[r.model,*[f'{n:.4f}' for n in (r.PR_AUC,r.ROC_AUC,r.F1,r.Recall)],str(r.FP),f'{r.seconds:.2f}'] for r in x.head(5).itertuples()]
 a=x.iloc[0]
 P.append([mode+' 的前五名',[],rows,f'依測試 PR-AUC 排序。第一名 {a.model} 抓到 {a.TP} 筆異常，漏掉 {a.FN} 筆，警示精確率為 {a.Precision:.2%}。'])
add('網站為什麼選用 ADASYN？','模型選擇以驗證集為準。ADASYN 搭配 Extra Trees 的驗證 PR-AUC 為 0.8004，門檻為 0.575。','測試時共發出 74 次警示，其中 70 筆確實異常。這組模型誤報較少，卻比原始版多漏掉 9 筆。','若更重視減少漏報，應回到驗證集重新評估門檻，再以未使用的新交易做測試。')
add('Gradio 和 FastAPI 如何共用模型？','執行 python -m uvicorn server:app --port 8000。在 /ui/ 輸入 30 個數字，或使用 /docs 測試 API。','POST /predict 回傳分數、警示門檻和判斷結果。合成示例的分數為 0.025，低於 0.575。','執行 python test_service.py，確認正常輸入回傳 200，欄位不足時回傳 422。')
add('GitHub Pages 如何離線試算？','執行 python export_web.py，將標準化參數與樹的切點匯出到 docs。瀏覽器可以在本機執行推論。','執行 python verify_web.py，核對 16 筆交易。網頁分數與 Python 的差異都小於百萬分之一。','GitHub Pages 提供試算和排行榜。Firebase 及 Cloudflare 仍需登入，Gradio 還需要可執行 Python 的主機。')
add('結論與後續驗證','本次原始 Extra Trees 的測試 PR-AUC 和召回率最高。增加合成樣本未必提高辨識能力。','這次採用單次隨機切分。若要預測未來交易，應用較早資料訓練，再用較晚資料回測。','完整測試結果見 ranking.csv。操作步驟與服務檢查結果見 executionA.md。')
Path('records/review.json').write_text(json.dumps(P,ensure_ascii=False))
print(len(P))

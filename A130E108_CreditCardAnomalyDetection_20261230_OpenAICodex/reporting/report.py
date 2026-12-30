import json,pandas as pd
from pathlib import Path
d=pd.read_csv('ranking.csv')
a=pd.read_csv('advanced.csv')
assert len(a)==6
v=d.loc[d.validation_PR.idxmax()]
w=d.iloc[0]
S=[]
def add(title,*rows): S.append([title,list(rows)])
def table(title,df,caption):
 S.append([title,[],[['方法','PR-AUC','ROC-AUC','F1','Recall','誤報','秒']]+[[r.method,f'{r.PR_AUC:.4f}',f'{r.ROC_AUC:.4f}',f'{r.F1:.4f}',f'{r.Recall:.4f}',str(r.FP),f'{r.seconds:.2f}'] for r in df.itertuples()],caption])
add('信用卡交易異常偵測','30 組分類實驗與 6 組降維比較','崑山科技大學　資工二A　謝瀚陞','A130E108　　2026 年 12 月 30 日')
add('哪一種方法能抓到更多異常？','原始資料搭配 Extra Trees 在測試集抓到 79 筆異常，誤報 7 筆，PR-AUC 為 0.8648。','網站依驗證集成績選用 ADASYN 搭配 Extra Trees。這個模型少了 3 筆誤報，也多漏了 9 筆異常。','本次二維投影都降低了辨識能力，網站保留原來的 30 個特徵。')
add('為什麼不能只看準確率？','原始檔共有 284,807 筆交易，492 筆標示為異常，比例只有 0.1727%。','即使把每筆交易都判為正常，準確率仍達 99.83%，但一筆異常都抓不到。','我們先比較 PR-AUC，再用召回率與誤報筆數衡量實際警示的代價。')
add('資料包含哪些欄位？','每筆交易有 Time、V1 至 V28 和 Amount 共 30 個數值特徵。Class 是訓練標籤，不能當作特徵。','Class 為 0 表示正常，1 表示異常。原始檔沒有缺值。','異常交易的金額中位數為 9.25，低於正常交易的 22。只挑高額交易會漏掉小額異常。')
add('移除重複列後還有 473 筆異常','程式移除 1,081 筆整列相同的紀錄，包括 19 筆異常，留下 283,726 筆交易。','先去重再切分，降低同一列同時出現在訓練與測試資料中的風險。','資料缺少交易識別碼，無法確定每一筆相同紀錄都屬於重複交易。')
add('三份資料各自負責什麼？','訓練集有 170,235 筆，其中 284 筆異常。程式只用訓練集估計平均值與標準差。','驗證集有 56,745 筆，其中 94 筆異常。每組模型都在這裡選出 F1 最高的門檻。','測試集有 56,746 筆，其中 95 筆異常。所有模型使用相同測試集，方便比較。')
add('三種訓練方式如何比較？','Original 保留原始比例，正常交易共有 169,951 筆。','SMOTE 在少數類近鄰間內插，補到 169,951 筆異常。ADASYN 偏重較難區分的區域，補到 169,974 筆。','兩種方法都只改變訓練集。驗證與測試仍保留真實的異常比例。')
add('如何判讀排行榜？','PR-AUC 採用梯形積分，衡量不同門檻下精確率與召回率的取捨。ROC-AUC 衡量異常排在正常交易前面的能力。','Recall 是實際異常中被抓到的比例。Precision 是警示中真正異常的比例。F1 是兩者的調和平均。','秒數包含重採樣、擬合、門檻搜尋及預測。各模型共用同次重採樣，表中逐組計入這筆成本。')
add('網站如何選模型？','十種分類器各跑三種訓練方式。程式保留驗證集 PR-AUC 最高的模型，並使用該組的驗證門檻。',f'驗證集第一名是 {v.method} 搭配 {v.model}，PR-AUC 為 {v.validation_PR:.4f}，門檻為 {v.threshold:.3f}。','測試集只用來報告成績。若反覆依測試結果改參數，就需要另一份未使用的資料重新評估。')
for file in sorted(Path('algorithms').glob('*.md'))[:10]:
 name=file.stem.split('_')[-1]
 x=d[d.model==name].sort_values('PR_AUC',ascending=False)
 r=x.iloc[0]
 desc=file.read_text().splitlines()[2].split(' 不改變')[0]
 table(name+' 的三種訓練結果',x,desc+f' 本組以 {r.method} 的 PR-AUC 最高，抓到 {r.TP} 筆，漏掉 {r.FN} 筆。')
for mode in ['Original','SMOTE','ADASYN']:
 x=d[d.method==mode].copy()
 x['method']=x.model
 table(mode+' 的前五名',x.head(5),f'依測試 PR-AUC 排序。{x.iloc[0].model} 的精確率為 {x.iloc[0].Precision:.2%}。訓練資料共有 {x.iloc[0].train_n:,} 筆。')
add('多抓一筆異常要付出多少代價？','原始 Extra Trees 產生 86 次警示，其中 79 筆是真異常。SMOTE 版產生 84 次警示，其中 78 筆是真異常。','ADASYN 版只產生 74 次警示，命中 70 筆。它減少了審查次數，召回率也降至 73.68%。','如果優先減少漏報，應在驗證集比較不同門檻下的誤報量，再由可負擔的審查量決定門檻。')
r=d.loc[d.seconds.idxmin()]
add('執行速度與準確度能否兼顧？',f'{r.method} 搭配 {r.model} 的實測耗時最短，約 {r.seconds:.2f} 秒，但有 {r.FP} 筆誤報。','原始 Extra Trees 耗時 17.87 秒，原始 Random Forest 耗時 29.94 秒。兩者的樹數與抽樣設定不同。','這些數字是單次實驗耗時，包含訓練，不能當作線上處理一筆交易的延遲。')
add('二維投影能保留異常訊號嗎？','三種降維方法共用從訓練集隨機抽出的 8,000 筆參考交易，亂數種子為 42。','投影完成後，Extra Trees 仍使用完整訓練集。每種投影分別測試原始比例和 ADASYN，共六組。','測試集維持相同的 95 筆異常。比較基準為未降維的 Extra Trees。')
add('如何投影未見過的交易？','PCA 直接使用從參考樣本估計的線性投影。','scikit-learn 的 t-SNE 沒有原生 transform。程式找出八個最近的參考樣本，以距離加權平均估計二維座標。','UMAP 也採用相同的近鄰內插。結果同時反映降維和內插誤差，不代表原生 UMAP 投影的表現。')
for key,text in [('PCA','前兩個主成分保留高變異方向，但異常訊號未必位於這些方向。'),('t-SNE','局部近鄰在平面上靠近，並不保證能準確分辨異常。'),('UMAP','低維近鄰結構可能混合正常與異常交易。')]:
 x=a[a.reduction==key].sort_values('PR_AUC',ascending=False)
 table(key+' 降到二維後的表現',x,text+f' 此處最佳設定抓到 {x.iloc[0].TP} 筆異常，漏掉 {x.iloc[0].FN} 筆。秒數包含建立投影。')
r=a.loc[a.PR_AUC.idxmax()]
add('二維投影適合取代原始特徵嗎？',f'六組降維實驗中，{r.reduction} 搭配 {r.method} 的 PR-AUC 最高，為 {r.PR_AUC:.4f}。',f'直接使用 30 個特徵的原始 Extra Trees 達 0.8648，比最佳二維結果高 {w.PR_AUC-r.PR_AUC:.4f}。','這次保留完整特徵。若要降低運算量，可另測 5、10、20 維，並重複不同的隨機切分。')
add('Gradio 如何判斷一筆交易？','使用者按順序輸入 Time、V1 至 V28、Amount，不需要提供 Class 或任何卡號。','後端先套用訓練時的標準化參數，再由 40 棵樹彙整分數。分數達 0.575 時觸發警示。','預填資料是合成示例，分數為 0.025。這個示例用於檢查服務是否能正確處理輸入。')
add('FastAPI 如何驗證請求？','GET /health 回傳分類器、訓練方式及欄位順序。GET /docs 提供互動式 API 文件。','POST /predict 接收 values 陣列，包含 30 個有限數字。正常輸入回傳分數、門檻及警示狀態。','測試確認格式正確的請求回傳 200，只有一個數值的請求回傳 422。')
add('瀏覽器與 Python 得到相同分數嗎？','靜態頁面載入樹的切點和標準化參數，在瀏覽器內計算分數，不必傳送交易內容。','自動測試從前一萬筆資料中各取八筆正常和異常交易。這 16 筆的瀏覽器結果都與 Python 一致，誤差小於百萬分之一。','網站也通過篩選及錯誤輸入測試。這是程式一致性檢查，模型準確度仍看獨立測試集。')
add('哪些功能需要 Python 主機？','GitHub Pages 提供前端試算與排行榜。下載完整專案後，也能離線開啟 docs/index.html。','Gradio 與 FastAPI 共用一個 Python 程序。Firebase Hosting 可轉送到 Cloud Run，Cloudflare Pages 可透過 Worker 轉送。','Firebase 與 Cloudflare 尚未完成帳戶登入及遠端驗證。部署所需設定收錄於 DEPLOY.md。')
add('結論與下一步','原始 Extra Trees 在單次測試的 PR-AUC 最高。重採樣有時能減少誤報，但也可能增加漏報。','目前二維投影的分類表現較差。網站使用完整特徵與驗證集選出的模型。','部署到真實交易流程前，還需依時間切分回測，並根據誤報審查成本與漏報損失調整門檻。')
Path('reporting/long.json').write_text(json.dumps(S,ensure_ascii=False))
print(len(S))
K=[['Python 異常偵測實作',['操作指令與測試結果','資工二A　謝瀚陞　A130E108','2026 年 12 月 30 日']],
['檢查雲端 Python 環境',['python -V 及 python -m pip list 可檢查直譯器與套件。這次使用 Linux 和 Python 3.12.16。','python inventory.py 會產出 MyPythonPackages.md，共列出 162 個可見套件、安裝目錄和執行入口。','若要盤點 Windows 本機，雙擊 WindowsInventory.cmd。輸出存放在 Windows 資料夾。']],
['確認命令列工具版本',['使用 gh --version 檢查 GitHub CLI。以使用者目錄安裝 2.108.0，保留系統版本 2.46.0。','npm install -g wrangler @earendil-works/pi-coding-agent firebase-tools','安裝結果為 Wrangler 4.177.0、Pi 1.12.0 和 Firebase 16.0.1。Colab CLI 0.8.1 使用獨立環境。']],
['建立訓練環境',['python -m venv .venv','啟用環境後執行 python -m pip install -r requirements.txt，安裝模型、重採樣、降維與網站所需套件。','python -m pip check 確認套件相依性沒有衝突。']],
['跑完 30 組分類實驗',['把 creditcard.csv 放在專案根目錄，再執行 python train.py。','程式以相同切分比較三種訓練方式。ranking.csv 列出 30 組分數和耗時，model.joblib 保留驗證集優勝模型。','執行 python make_guides.py 產出 30 份說明並核對混淆矩陣。']],
S[1],['執行降維實驗',['python advanced.py 以相同訓練參考樣本比較 PCA、t-SNE 和 UMAP，執行結果寫入 advanced.csv。',S[29][1][0],S[29][1][1]]],
['測試 Python 服務',['python test_service.py 檢查介面、欄位與 API 回應。','python -m uvicorn server:app --port 8000','開啟 /ui/ 可輸入交易數值，/docs 可直接測試 API。錯誤欄位數回傳 HTTP 422。']],
['產生靜態網站',['python export_web.py 將模型轉成瀏覽器可讀的樹結構，並複製排行榜。','安裝 Playwright 和 Chromium 後執行 python verify_web.py。16 筆網頁試算均與 Python 一致。','GitHub Pages 已回傳 HTTP 200。Firebase 與 Cloudflare 仍需帳戶登入及 Python 主機。']]]
Path('reporting/short.json').write_text(json.dumps(K,ensure_ascii=False))

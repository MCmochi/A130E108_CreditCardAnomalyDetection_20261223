from pathlib import Path
import re
import pandas as pd
d=pd.read_csv('ranking.csv')
assert len(d)==30 and len(d.drop_duplicates(['method','model']))==30
assert ((d.TP+d.FN)==95).all() and ((d.FP+d.TN)==56651).all()
assert (abs(d.F1-2*d.TP/(2*d.TP+d.FP+d.FN))<1e-9).all()
desc=['邏輯斯迴歸以線性特徵估計異常機率。它適合作為可解釋的基準。','嶺分類器用 L2 懲罰限制權重。輸出為決策分數，不能當作機率。','線性支援向量機以 hinge 損失學習分類邊界。隨機梯度下降適合大量交易。','高斯樸素貝氏在每類內分別擬合特徵分布。特徵相關時可能產生過多警示。','線性判別分析假設兩類共用共變異矩陣，形成線性邊界。','二次判別分析允許兩類有不同的共變異矩陣，並用正則化穩定估計。','決策樹依條件逐層分流。限制深度為 9，避免過度配合少數樣本。','極端隨機樹以 40 棵樹隨機選擇候選切點，彙整預測以降低波動。','直方圖梯度提升先將特徵分箱，再逐輪增加樹修正預測，固定訓練 60 輪。','隨機森林用 32 棵樹投票，每棵樹有放回抽取訓練集筆數的 45%。']
modes=['不改變類別比例，保留原始交易分布。','SMOTE 在少數類近鄰間內插新樣本，增加異常交易的訓練比重。','ADASYN 在附近正常樣本較多的異常交易周圍產生較多樣本，也可能放大雜訊。']
lines=re.findall("^'([A-Za-z]+)':(.*)$",Path('train.py').read_text(),re.M)
assert len(lines)==10
for i,mode in enumerate(['Original','SMOTE','ADASYN']):
 for j,(model,expr) in enumerate(lines):
    r=d[(d.method==mode)&(d.model==model)].iloc[0]
    sampler='X, y' if i==0 else mode+'(random_state=42).fit_resample(X, y)'
    Path(f'algorithms/{i*10+j+1:02}_{mode}_{model}.md').write_text(f"""# {model}（{mode}）

{desc[j]} {modes[i]}

## 核心程式

以下沿用 train.py 的匯入。X、y 為經訓練集參數標準化的特徵與原始標籤，V 為未重採樣的驗證特徵。

```python
x_train, y_train = {sampler}
model = {expr.rstrip(',}')}
model.fit(x_train, y_train)
validation_scores = scores(model, V)
```

在專案根目錄執行 `python train.py {mode} {model}` 即可重跑此組。訓練筆數為 {r.train_n:,}。程式以驗證集最大 F1 選門檻，再以測試集計分。

| PR-AUC | ROC-AUC | F1 | Recall | Precision | 秒 |
|---:|---:|---:|---:|---:|---:|
| {r.PR_AUC:.4f} | {r.ROC_AUC:.4f} | {r.F1:.4f} | {r.Recall:.4f} | {r.Precision:.4f} | {r.seconds:.2f} |

在 95 筆異常交易中抓到 {r.TP} 筆，漏報 {r.FN} 筆，另有 {r.FP} 筆誤報。
""",encoding='utf8')
print('30 unique configurations and confusion matrices checked')

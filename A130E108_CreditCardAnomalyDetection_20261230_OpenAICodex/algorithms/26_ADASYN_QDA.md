# QDA（ADASYN）

二次判別分析允許兩類有不同的共變異矩陣，並用正則化穩定估計。 ADASYN 在附近正常樣本較多的異常交易周圍產生較多樣本，也可能放大雜訊。

## 核心程式

以下沿用 train.py 的匯入。X、y 為經訓練集參數標準化的特徵與原始標籤，V 為未重採樣的驗證特徵。

```python
x_train, y_train = ADASYN(random_state=42).fit_resample(X, y)
model = QuadraticDiscriminantAnalysis(reg_param=.01)
model.fit(x_train, y_train)
validation_scores = scores(model, V)
```

在專案根目錄執行 `python train.py ADASYN QDA` 即可重跑此組。訓練筆數為 339,925。程式以驗證集最大 F1 選門檻，再以測試集計分。

| PR-AUC | ROC-AUC | F1 | Recall | Precision | 秒 |
|---:|---:|---:|---:|---:|---:|
| 0.6702 | 0.9659 | 0.6839 | 0.6947 | 0.6735 | 2.20 |

在 95 筆異常交易中抓到 66 筆，漏報 29 筆，另有 32 筆誤報。

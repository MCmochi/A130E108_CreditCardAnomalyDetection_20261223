# QDA（SMOTE）

二次判別分析允許兩類有不同的共變異矩陣，並用正則化穩定估計。 SMOTE 在少數類近鄰間內插新樣本，增加異常交易的訓練比重。

## 核心程式

以下沿用 train.py 的匯入。X、y 為經訓練集參數標準化的特徵與原始標籤，V 為未重採樣的驗證特徵。

```python
x_train, y_train = SMOTE(random_state=42).fit_resample(X, y)
model = QuadraticDiscriminantAnalysis(reg_param=.01)
model.fit(x_train, y_train)
validation_scores = scores(model, V)
```

在專案根目錄執行 `python train.py SMOTE QDA` 即可重跑此組。訓練筆數為 339,902。程式以驗證集最大 F1 選門檻，再以測試集計分。

| PR-AUC | ROC-AUC | F1 | Recall | Precision | 秒 |
|---:|---:|---:|---:|---:|---:|
| 0.6523 | 0.9710 | 0.6893 | 0.7474 | 0.6396 | 11.68 |

在 95 筆異常交易中抓到 71 筆，漏報 24 筆，另有 40 筆誤報。

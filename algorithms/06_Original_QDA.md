# QDA（Original）

二次判別分析允許兩類有不同的共變異矩陣，並用正則化穩定估計。 不改變類別比例，保留原始交易分布。

## 核心程式

以下沿用 train.py 的匯入。X、y 為經訓練集參數標準化的特徵與原始標籤，V 為未重採樣的驗證特徵。

```python
x_train, y_train = X, y
model = QuadraticDiscriminantAnalysis(reg_param=.01)
model.fit(x_train, y_train)
validation_scores = scores(model, V)
```

在專案根目錄執行 `python train.py Original QDA` 即可重跑此組。訓練筆數為 170,235。程式以驗證集最大 F1 選門檻，再以測試集計分。

| PR-AUC | ROC-AUC | F1 | Recall | Precision | 秒 |
|---:|---:|---:|---:|---:|---:|
| 0.6255 | 0.9772 | 0.6452 | 0.7368 | 0.5738 | 1.02 |

在 95 筆異常交易中抓到 70 筆，漏報 25 筆，另有 52 筆誤報。

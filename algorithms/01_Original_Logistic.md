# Logistic（Original）

邏輯斯迴歸以線性特徵估計異常機率。它適合作為可解釋的基準。 不改變類別比例，保留原始交易分布。

## 核心程式

以下沿用 train.py 的匯入。X、y 為經訓練集參數標準化的特徵與原始標籤，V 為未重採樣的驗證特徵。

```python
x_train, y_train = X, y
model = LogisticRegression(max_iter=600)
model.fit(x_train, y_train)
validation_scores = scores(model, V)
```

在專案根目錄執行 `python train.py Original Logistic` 即可重跑此組。訓練筆數為 170,235。程式以驗證集最大 F1 選門檻，再以測試集計分。

| PR-AUC | ROC-AUC | F1 | Recall | Precision | 秒 |
|---:|---:|---:|---:|---:|---:|
| 0.7406 | 0.9679 | 0.7917 | 0.8000 | 0.7835 | 0.62 |

在 95 筆異常交易中抓到 76 筆，漏報 19 筆，另有 21 筆誤報。

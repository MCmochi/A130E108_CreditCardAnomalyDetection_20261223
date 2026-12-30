# Logistic（ADASYN）

邏輯斯迴歸以線性特徵估計異常機率。它適合作為可解釋的基準。 ADASYN 在附近正常樣本較多的異常交易周圍產生較多樣本，也可能放大雜訊。

## 核心程式

以下沿用 train.py 的匯入。X、y 為經訓練集參數標準化的特徵與原始標籤，V 為未重採樣的驗證特徵。

```python
x_train, y_train = ADASYN(random_state=42).fit_resample(X, y)
model = LogisticRegression(max_iter=600)
model.fit(x_train, y_train)
validation_scores = scores(model, V)
```

在專案根目錄執行 `python train.py ADASYN Logistic` 即可重跑此組。訓練筆數為 339,925。程式以驗證集最大 F1 選門檻，再以測試集計分。

| PR-AUC | ROC-AUC | F1 | Recall | Precision | 秒 |
|---:|---:|---:|---:|---:|---:|
| 0.7092 | 0.9524 | 0.8114 | 0.7474 | 0.8875 | 2.52 |

在 95 筆異常交易中抓到 71 筆，漏報 24 筆，另有 9 筆誤報。

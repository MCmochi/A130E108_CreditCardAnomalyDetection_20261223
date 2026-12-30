# GaussianNB（Original）

高斯樸素貝氏在每類內分別擬合特徵分布。特徵相關時可能產生過多警示。 不改變類別比例，保留原始交易分布。

## 核心程式

以下沿用 train.py 的匯入。X、y 為經訓練集參數標準化的特徵與原始標籤，V 為未重採樣的驗證特徵。

```python
x_train, y_train = X, y
model = GaussianNB()
model.fit(x_train, y_train)
validation_scores = scores(model, V)
```

在專案根目錄執行 `python train.py Original GaussianNB` 即可重跑此組。訓練筆數為 170,235。程式以驗證集最大 F1 選門檻，再以測試集計分。

| PR-AUC | ROC-AUC | F1 | Recall | Precision | 秒 |
|---:|---:|---:|---:|---:|---:|
| 0.4380 | 0.9661 | 0.1803 | 0.7789 | 0.1019 | 0.36 |

在 95 筆異常交易中抓到 74 筆，漏報 21 筆，另有 652 筆誤報。

# GaussianNB（SMOTE）

高斯樸素貝氏在每類內分別擬合特徵分布。特徵相關時可能產生過多警示。 SMOTE 在少數類近鄰間內插新樣本，增加異常交易的訓練比重。

## 核心程式

以下沿用 train.py 的匯入。X、y 為經訓練集參數標準化的特徵與原始標籤，V 為未重採樣的驗證特徵。

```python
x_train, y_train = SMOTE(random_state=42).fit_resample(X, y)
model = GaussianNB()
model.fit(x_train, y_train)
validation_scores = scores(model, V)
```

在專案根目錄執行 `python train.py SMOTE GaussianNB` 即可重跑此組。訓練筆數為 339,902。程式以驗證集最大 F1 選門檻，再以測試集計分。

| PR-AUC | ROC-AUC | F1 | Recall | Precision | 秒 |
|---:|---:|---:|---:|---:|---:|
| 0.4547 | 0.9597 | 0.1878 | 0.8105 | 0.1062 | 3.42 |

在 95 筆異常交易中抓到 77 筆，漏報 18 筆，另有 648 筆誤報。

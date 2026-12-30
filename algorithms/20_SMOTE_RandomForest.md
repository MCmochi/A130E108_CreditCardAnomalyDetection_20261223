# RandomForest（SMOTE）

隨機森林用 32 棵樹投票，每棵樹有放回抽取訓練集筆數的 45%。 SMOTE 在少數類近鄰間內插新樣本，增加異常交易的訓練比重。

## 核心程式

以下沿用 train.py 的匯入。X、y 為經訓練集參數標準化的特徵與原始標籤，V 為未重採樣的驗證特徵。

```python
x_train, y_train = SMOTE(random_state=42).fit_resample(X, y)
model = RandomForestClassifier(n_estimators=32,max_samples=.45,n_jobs=2,random_state=42)
model.fit(x_train, y_train)
validation_scores = scores(model, V)
```

在專案根目錄執行 `python train.py SMOTE RandomForest` 即可重跑此組。訓練筆數為 339,902。程式以驗證集最大 F1 選門檻，再以測試集計分。

| PR-AUC | ROC-AUC | F1 | Recall | Precision | 秒 |
|---:|---:|---:|---:|---:|---:|
| 0.8456 | 0.9697 | 0.8202 | 0.7684 | 0.8795 | 110.26 |

在 95 筆異常交易中抓到 73 筆，漏報 22 筆，另有 10 筆誤報。

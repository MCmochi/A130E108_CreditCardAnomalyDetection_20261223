# ExtraTrees（Original）

極端隨機樹以 40 棵樹隨機選擇候選切點，彙整預測以降低波動。 不改變類別比例，保留原始交易分布。

## 核心程式

以下沿用 train.py 的匯入。X、y 為經訓練集參數標準化的特徵與原始標籤，V 為未重採樣的驗證特徵。

```python
x_train, y_train = X, y
model = ExtraTreesClassifier(n_estimators=40,n_jobs=2,random_state=42)
model.fit(x_train, y_train)
validation_scores = scores(model, V)
```

在專案根目錄執行 `python train.py Original ExtraTrees` 即可重跑此組。訓練筆數為 170,235。程式以驗證集最大 F1 選門檻，再以測試集計分。

| PR-AUC | ROC-AUC | F1 | Recall | Precision | 秒 |
|---:|---:|---:|---:|---:|---:|
| 0.8648 | 0.9465 | 0.8729 | 0.8316 | 0.9186 | 17.87 |

在 95 筆異常交易中抓到 79 筆，漏報 16 筆，另有 7 筆誤報。

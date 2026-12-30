# DecisionTree（Original）

決策樹依條件逐層分流。限制深度為 9，避免過度配合少數樣本。 不改變類別比例，保留原始交易分布。

## 核心程式

以下沿用 train.py 的匯入。X、y 為經訓練集參數標準化的特徵與原始標籤，V 為未重採樣的驗證特徵。

```python
x_train, y_train = X, y
model = DecisionTreeClassifier(max_depth=9,min_samples_leaf=6,random_state=42)
model.fit(x_train, y_train)
validation_scores = scores(model, V)
```

在專案根目錄執行 `python train.py Original DecisionTree` 即可重跑此組。訓練筆數為 170,235。程式以驗證集最大 F1 選門檻，再以測試集計分。

| PR-AUC | ROC-AUC | F1 | Recall | Precision | 秒 |
|---:|---:|---:|---:|---:|---:|
| 0.7804 | 0.8841 | 0.8353 | 0.7474 | 0.9467 | 15.91 |

在 95 筆異常交易中抓到 71 筆，漏報 24 筆，另有 4 筆誤報。

# DecisionTree（ADASYN）

決策樹依條件逐層分流。限制深度為 9，避免過度配合少數樣本。 ADASYN 在附近正常樣本較多的異常交易周圍產生較多樣本，也可能放大雜訊。

## 核心程式

以下沿用 train.py 的匯入。X、y 為經訓練集參數標準化的特徵與原始標籤，V 為未重採樣的驗證特徵。

```python
x_train, y_train = ADASYN(random_state=42).fit_resample(X, y)
model = DecisionTreeClassifier(max_depth=9,min_samples_leaf=6,random_state=42)
model.fit(x_train, y_train)
validation_scores = scores(model, V)
```

在專案根目錄執行 `python train.py ADASYN DecisionTree` 即可重跑此組。訓練筆數為 339,925。程式以驗證集最大 F1 選門檻，再以測試集計分。

| PR-AUC | ROC-AUC | F1 | Recall | Precision | 秒 |
|---:|---:|---:|---:|---:|---:|
| 0.1087 | 0.9364 | 0.3291 | 0.8105 | 0.2064 | 26.95 |

在 95 筆異常交易中抓到 77 筆，漏報 18 筆，另有 296 筆誤報。

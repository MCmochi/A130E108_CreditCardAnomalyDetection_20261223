# LinearSVM（SMOTE）

線性支援向量機以 hinge 損失學習分類邊界。隨機梯度下降適合大量交易。 SMOTE 在少數類近鄰間內插新樣本，增加異常交易的訓練比重。

## 核心程式

以下沿用 train.py 的匯入。X、y 為經訓練集參數標準化的特徵與原始標籤，V 為未重採樣的驗證特徵。

```python
x_train, y_train = SMOTE(random_state=42).fit_resample(X, y)
model = SGDClassifier(loss='hinge',random_state=42)
model.fit(x_train, y_train)
validation_scores = scores(model, V)
```

在專案根目錄執行 `python train.py SMOTE LinearSVM` 即可重跑此組。訓練筆數為 339,902。程式以驗證集最大 F1 選門檻，再以測試集計分。

| PR-AUC | ROC-AUC | F1 | Recall | Precision | 秒 |
|---:|---:|---:|---:|---:|---:|
| 0.7191 | 0.9720 | 0.8046 | 0.7368 | 0.8861 | 4.20 |

在 95 筆異常交易中抓到 70 筆，漏報 25 筆，另有 9 筆誤報。

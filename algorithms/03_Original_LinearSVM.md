# LinearSVM（Original）

線性支援向量機以 hinge 損失學習分類邊界。隨機梯度下降適合大量交易。 不改變類別比例，保留原始交易分布。

## 核心程式

以下沿用 train.py 的匯入。X、y 為經訓練集參數標準化的特徵與原始標籤，V 為未重採樣的驗證特徵。

```python
x_train, y_train = X, y
model = SGDClassifier(loss='hinge',random_state=42)
model.fit(x_train, y_train)
validation_scores = scores(model, V)
```

在專案根目錄執行 `python train.py Original LinearSVM` 即可重跑此組。訓練筆數為 170,235。程式以驗證集最大 F1 選門檻，再以測試集計分。

| PR-AUC | ROC-AUC | F1 | Recall | Precision | 秒 |
|---:|---:|---:|---:|---:|---:|
| 0.7052 | 0.9717 | 0.7629 | 0.7789 | 0.7475 | 0.70 |

在 95 筆異常交易中抓到 74 筆，漏報 21 筆，另有 25 筆誤報。

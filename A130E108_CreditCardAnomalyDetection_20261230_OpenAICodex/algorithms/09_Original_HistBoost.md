# HistBoost（Original）

直方圖梯度提升先將特徵分箱，再逐輪增加樹修正預測，固定訓練 60 輪。 不改變類別比例，保留原始交易分布。

## 核心程式

以下沿用 train.py 的匯入。X、y 為經訓練集參數標準化的特徵與原始標籤，V 為未重採樣的驗證特徵。

```python
x_train, y_train = X, y
model = HistGradientBoostingClassifier(max_iter=60,early_stopping=False,random_state=42)
model.fit(x_train, y_train)
validation_scores = scores(model, V)
```

在專案根目錄執行 `python train.py Original HistBoost` 即可重跑此組。訓練筆數為 170,235。程式以驗證集最大 F1 選門檻，再以測試集計分。

| PR-AUC | ROC-AUC | F1 | Recall | Precision | 秒 |
|---:|---:|---:|---:|---:|---:|
| 0.4949 | 0.7372 | 0.5949 | 0.4947 | 0.7460 | 7.69 |

在 95 筆異常交易中抓到 47 筆，漏報 48 筆，另有 16 筆誤報。

# HistBoost（ADASYN）

直方圖梯度提升先將特徵分箱，再逐輪增加樹修正預測，固定訓練 60 輪。 ADASYN 在附近正常樣本較多的異常交易周圍產生較多樣本，也可能放大雜訊。

## 核心程式

以下沿用 train.py 的匯入。X、y 為經訓練集參數標準化的特徵與原始標籤，V 為未重採樣的驗證特徵。

```python
x_train, y_train = ADASYN(random_state=42).fit_resample(X, y)
model = HistGradientBoostingClassifier(max_iter=60,early_stopping=False,random_state=42)
model.fit(x_train, y_train)
validation_scores = scores(model, V)
```

在專案根目錄執行 `python train.py ADASYN HistBoost` 即可重跑此組。訓練筆數為 339,925。程式以驗證集最大 F1 選門檻，再以測試集計分。

| PR-AUC | ROC-AUC | F1 | Recall | Precision | 秒 |
|---:|---:|---:|---:|---:|---:|
| 0.7697 | 0.9743 | 0.8111 | 0.7684 | 0.8588 | 9.75 |

在 95 筆異常交易中抓到 73 筆，漏報 22 筆，另有 12 筆誤報。

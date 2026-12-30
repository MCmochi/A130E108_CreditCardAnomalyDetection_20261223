# LDA（ADASYN）

線性判別分析假設兩類共用共變異矩陣，形成線性邊界。 ADASYN 在附近正常樣本較多的異常交易周圍產生較多樣本，也可能放大雜訊。

## 核心程式

以下沿用 train.py 的匯入。X、y 為經訓練集參數標準化的特徵與原始標籤，V 為未重採樣的驗證特徵。

```python
x_train, y_train = ADASYN(random_state=42).fit_resample(X, y)
model = LinearDiscriminantAnalysis()
model.fit(x_train, y_train)
validation_scores = scores(model, V)
```

在專案根目錄執行 `python train.py ADASYN LDA` 即可重跑此組。訓練筆數為 339,925。程式以驗證集最大 F1 選門檻，再以測試集計分。

| PR-AUC | ROC-AUC | F1 | Recall | Precision | 秒 |
|---:|---:|---:|---:|---:|---:|
| 0.1896 | 0.9516 | 0.2981 | 0.5789 | 0.2007 | 5.28 |

在 95 筆異常交易中抓到 55 筆，漏報 40 筆，另有 219 筆誤報。

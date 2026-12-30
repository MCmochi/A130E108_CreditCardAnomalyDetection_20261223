# LDA（Original）

線性判別分析假設兩類共用共變異矩陣，形成線性邊界。 不改變類別比例，保留原始交易分布。

## 核心程式

以下沿用 train.py 的匯入。X、y 為經訓練集參數標準化的特徵與原始標籤，V 為未重採樣的驗證特徵。

```python
x_train, y_train = X, y
model = LinearDiscriminantAnalysis()
model.fit(x_train, y_train)
validation_scores = scores(model, V)
```

在專案根目錄執行 `python train.py Original LDA` 即可重跑此組。訓練筆數為 170,235。程式以驗證集最大 F1 選門檻，再以測試集計分。

| PR-AUC | ROC-AUC | F1 | Recall | Precision | 秒 |
|---:|---:|---:|---:|---:|---:|
| 0.7498 | 0.9788 | 0.8287 | 0.7895 | 0.8721 | 1.18 |

在 95 筆異常交易中抓到 75 筆，漏報 20 筆，另有 11 筆誤報。

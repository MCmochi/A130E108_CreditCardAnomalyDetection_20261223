# t-SNE 搭配驗證集優勝分類器

t-SNE 嘗試保留局部近鄰關係。它沒有原生 transform，這裡以八近鄰距離加權內插其餘樣本的座標。 從訓練集固定隨機選取 8,000 筆作為共同參考樣本。每種方法降到二維，分類時仍使用全部訓練資料。分別測試原始比例與驗證集優勝方法。僅於降維後的訓練集重採樣。此設計測試二維壓縮的影響，無法代表所有維度的表現。

執行 `python advanced.py`。以下是這一組的完整程式。

```python
from train import *
from sklearn.decomposition import PCA
from sklearn.neighbors import KNeighborsRegressor
from sklearn.base import clone
def run():
    df=pd.read_csv('creditcard.csv').drop_duplicates()
    a,b=train_test_split(df,test_size=.4,stratify=df.Class,random_state=42)
    v,t=train_test_split(b,test_size=.5,stratify=b.Class,random_state=42)
    sc=StandardScaler().fit(a.drop(columns='Class'))
    X,V,T=[sc.transform(z.drop(columns='Class')) for z in (a,v,t)]
    y=a.Class.to_numpy()
    idx=np.random.default_rng(42).choice(len(a),8000,replace=False)
    base=pd.read_csv('ranking.csv')
    winner=base.loc[base.validation_PR.idxmax()]
    recipes=list(dict.fromkeys(['Original',winner.method]))
    output=[]
    for method in ['t-SNE']:
        start=time.perf_counter()
        if method=='PCA':
            reducer=PCA(n_components=2,svd_solver='full').fit(X[idx])
        else:
            if method=='t-SNE':
                from sklearn.manifold import TSNE
                reducer=TSNE(n_components=2,perplexity=30,max_iter=600,random_state=42,n_jobs=2)
            else:
                import umap
                reducer=umap.UMAP(n_components=2,n_neighbors=15,random_state=42,n_jobs=1)
        if method!='PCA':
            z=reducer.fit_transform(X[idx])
            reducer=KNeighborsRegressor(n_neighbors=8,weights='distance',algorithm='brute',n_jobs=1).fit(X[idx],z)
            A,B,C=[reducer.predict(q) for q in (X,V,T)]
        else:
            A,B,C=[reducer.transform(q) for q in (X,V,T)]
        elapsed=time.perf_counter()-start
        for mode in recipes:
            tic=time.perf_counter()
            xa,ya=(A,y) if mode=='Original' else {'SMOTE':SMOTE(random_state=42),'ADASYN':ADASYN(random_state=42)}[mode].fit_resample(A,y)
            model=clone(models[winner.model]).fit(xa,ya)
            p,r,h=precision_recall_curve(v.Class,scores(model,B))
            cut=h[np.argmax((2*p*r/(p+r+1e-30))[:-1])]
            val=auc(r,p)
            s=scores(model,C)
            pred=s>=cut
            sec=time.perf_counter()-tic+elapsed
            p,r,_=precision_recall_curve(t.Class,s)
            tn,fp,fn,tp=confusion_matrix(t.Class,pred).ravel()
            output.append([method,mode,winner.model,auc(r,p),roc_auc_score(t.Class,s),f1_score(t.Class,pred),recall_score(t.Class,pred),precision_score(t.Class,pred,zero_division=0),sec,val,cut,tp,fp,fn,tn])
            print(output[-1],flush=True)
            pd.DataFrame(output,columns='reduction method model PR_AUC ROC_AUC F1 Recall Precision seconds validation_PR threshold TP FP FN TN'.split()).to_csv('advanced.csv',index=False)
if __name__=='__main__':
    with threadpool_limits(limits=1):run()

```

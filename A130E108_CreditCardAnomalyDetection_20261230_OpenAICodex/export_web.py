import joblib, json, shutil,pandas as pd
from pathlib import Path
sc,m,cut,mode,name=joblib.load('model.joblib')
assert name in ('ExtraTrees','RandomForest')
trees=[]
for tr in m.estimators_:
    t=tr.tree_
    trees.append([[int(t.feature[i]),float(t.threshold[i]),int(t.children_left[i]),int(t.children_right[i])] if t.feature[i]>=0 else [-1,float(t.value[i,0,1]/t.value[i,0].sum())] for i in range(t.node_count)])
out=dict(trees=trees,mean=sc.mean_.tolist(),scale=sc.scale_.tolist(),cut=float(cut),mode=mode,name=name)
d=pd.read_csv('ranking.csv')
Path('docs/data.js').write_text('const rows='+d.to_json(orient='records',double_precision=14)+';\nconst model='+json.dumps(out,separators=(',',':'))+';\n')
shutil.copyfile('ranking.csv','docs/ranking.csv')
print(name,mode,cut,len(trees))
if Path('advanced.csv').exists():
    Path('docs/advanced.js').write_text('const extra='+pd.read_csv('advanced.csv').to_json(orient='records')+';')
    shutil.copyfile('advanced.csv','docs/advanced.csv')

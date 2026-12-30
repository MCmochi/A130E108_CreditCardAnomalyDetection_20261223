import os
os.environ.setdefault("GRADIO_ANALYTICS_ENABLED","False")
import gradio as gr
import joblib, numpy as np,pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel, Field, FiniteFloat
from train import scores
sc,model,threshold,method,name=joblib.load('model.joblib')
api=FastAPI(title='A130E108 信用卡異常偵測')
class Transaction(BaseModel):
    values:list[FiniteFloat]=Field(min_length=30,max_length=30)
@api.get('/health')
def health():
    return dict(model=name,method=method,fields=sc.feature_names_in_.tolist())
@api.post('/predict')
def predict(tx:Transaction):
    x=sc.transform(pd.DataFrame([tx.values],columns=sc.feature_names_in_))
    score=float(scores(model,x)[0])
    return dict(model=name,method=method,score=score,threshold=float(threshold),alert=bool(score>=threshold))
def classify(line):
    try:
        vals=[float(x) for x in line.strip().split(',')]
        return predict(Transaction(values=vals))
    except (ValueError,OverflowError):
        raise gr.Error('請輸入 30 個以逗號分隔的有限數字。')
with gr.Blocks(title='信用卡交易異常偵測') as demo:
    gr.Markdown('# 信用卡交易異常偵測\nA130E108　'+method+' / '+name+'。依序輸入 Time、V1 到 V28、Amount，不含 Class。請勿輸入卡號或個人資料。')
    line=gr.Textbox(label='30 個數值，預填為合成示例',value=','.join(['0']*29+['25']),lines=3)
    go=gr.Button('判斷交易',variant='primary')
    output=gr.JSON(label='分數達到門檻時，alert 為 true。僅供教學。')
    go.click(classify,inputs=line,outputs=output)
    gr.Dataframe(pd.read_csv('ranking.csv').iloc[:,:8].round(4),interactive=False,label='30 組實測')
app=gr.mount_gradio_app(api,demo,path='/ui')

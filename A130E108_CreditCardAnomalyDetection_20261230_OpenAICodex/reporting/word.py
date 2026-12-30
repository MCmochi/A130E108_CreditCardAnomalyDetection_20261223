import json,re
from pathlib import Path
import pandas as pd
from docx import Document
from docx.shared import Pt,Cm,RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.text import WD_ALIGN_PARAGRAPH
d=Document()
s=d.sections[0];s.page_width=Cm(21);s.page_height=Cm(29.7)
s.left_margin=s.right_margin=Cm(1.85);s.top_margin=s.bottom_margin=Cm(2)
n=d.styles['Normal'];n.font.name='Arial';n.font.size=Pt(11);n._element.rPr.rFonts.set(qn('w:eastAsia'),'Noto Sans CJK TC');n.paragraph_format.line_spacing=1.22
s.header.paragraphs[0].text='崑山科技大學     /     資工二A                                           A130E108     謝瀚陞'
f=s.footer.paragraphs[0];f.alignment=2;f.add_run('信用卡交易異常偵測     /     ');field=OxmlElement('w:fldSimple');field.set(qn('w:instr'),'PAGE');f._p.append(field)
def para(v,size=11,bold=False,color='173645',gap=7):
 p=d.add_paragraph();p.paragraph_format.space_after=Pt(gap);r=p.add_run(v);r.bold=bold;r.font.size=Pt(size);r.font.color.rgb=RGBColor.from_string(color);return p
def heading(v):
 p=para(v,15,True,'006859');p.paragraph_format.keep_with_next=True
def page(v):
 d.add_page_break();para(v,21,True)
def table(matrix,widths):
 t=d.add_table(rows=0,cols=len(widths));t.autofit=False
 for c,width in zip(t.columns,widths):c.width=Cm(width)
 for i,row in enumerate(matrix):
  rr=t.add_row()
  for j,(cell,v) in enumerate(zip(rr.cells,row)):
   cell.width=Cm(widths[j]);p=cell.paragraphs[0];p.paragraph_format.space_before=Pt(3);p.paragraph_format.space_after=Pt(3);p.alignment=0 if j<2 else 2
   r=p.add_run(str(v));r.bold=i==0;r.font.size=Pt(9);r.font.color.rgb=RGBColor.from_string('FFFFFF' if not i else '153440')
   fill=OxmlElement('w:shd');fill.set(qn('w:fill'),'103B49' if not i else 'E6F2F0' if i%2 else 'F3F7F8');cell._tc.get_or_add_tcPr().append(fill)
S=json.loads(Path('reporting/long.json').read_text())
def chapter(i):
 heading(S[i][0])
 for v in S[i][1]:para(v)
para('信用卡交易異常偵測',27,True)
para('十種分類器、三種訓練方式與三種降維方法',15,True,'006859')
para('專案成果報告     2026 年 12 月 30 日',11)
chapter(1)
table([['模型設定','PR-AUC','F1','抓到','誤報','漏報'],['原始 Extra Trees','0.8648','0.8729',79,7,16],['SMOTE Extra Trees','0.8643','0.8715',78,6,17],['ADASYN Extra Trees','0.8600','0.8284',70,4,25]],[5.5,2.7,2.5,2.1,2.1,2.1])
para('');chapter(2)
para('線上試算與排行榜',12,True,'006859')
para('https://mcmochi.github.io/A130E108_CreditCardAnomalyDetection_20261223/',10)
page('01　資料品質與切分')
for j in [3,4,5]:chapter(j)
page('02　比較設計與評估標準')
for j in [6,7,8]:chapter(j)
df=pd.read_csv('ranking.csv')
for i,mode in enumerate(['Original','SMOTE','ADASYN']):
 page(f'0{i+3}　{mode} 的十組結果')
 x=df[df.method==mode]
 para('下表依測試 PR-AUC 由高至低排序。秒數含該方法的重採樣成本。')
 table([['分類器','PR-AUC','ROC-AUC','F1','Recall','誤報','漏報','秒']]+[[r.model,*[f'{v:.4f}' for v in (r.PR_AUC,r.ROC_AUC,r.F1,r.Recall)],r.FP,r.FN,f'{r.seconds:.2f}'] for r in x.itertuples()],[3.25,2.2,2.25,1.9,2,1.7,1.7,2])
 para('');heading('如何解讀結果')
 para(f'十種模型的平均 PR-AUC 為 {x.PR_AUC.mean():.4f}。{x.iloc[0].model} 排名第一，{x.iloc[1].model} 排名第二。')
 for r in x.iloc[:3].itertuples():
  para(f'{r.model} 抓到 {r.TP} 筆異常，漏報 {r.FN} 筆，另有 {r.FP} 筆誤報。精確率為 {r.Precision:.2%}，耗時 {r.seconds:.2f} 秒。')
page('06　警示成本與模型選擇')
for j in [22,23,24]:chapter(j)
page('07　降維與未見樣本')
chapter(25)
a=pd.read_csv('advanced.csv')
table([['降維','訓練方式','PR-AUC','ROC-AUC','F1','Recall','秒']]+[[r.reduction,r.method,*[f'{v:.4f}' for v in (r.PR_AUC,r.ROC_AUC,r.F1,r.Recall)],f'{r.seconds:.2f}'] for r in a.itertuples()],[2.3,2.7,2.5,2.7,2.25,2.3,2.3])
para('');chapter(29)
page('08　Gradio、FastAPI 與網站測試')
for j in [30,31,32]:chapter(j)
page('09　部署狀態與結論')
chapter(33);chapter(34)
heading('資料與程式來源')
para('使用者提供的 creditcard.csv。分析檔為 train.py、advanced.py、ranking.csv 與 advanced.csv。原始交易檔未公開上傳。')
para('https://github.com/MCmochi/A130E108_CreditCardAnomalyDetection_20261223',10)
page('附錄　執行指令與驗證結果')
for part in Path('executionA.md').read_text().split('\n'):
 if part.startswith('|') or part.startswith('```') or not part:continue
 if part.startswith('##'):heading(part.strip('# '));continue
 if part.startswith('#'):continue
 para(part,9.5,False,'193A47',3)
d.save('ProjectReport.docx')

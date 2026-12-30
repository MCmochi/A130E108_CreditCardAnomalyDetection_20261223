import re, json, pandas as pd
from pathlib import Path
from docx import Document
from docx.shared import Pt,Cm,RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
def read(n):return Path('records',n).read_text(encoding='utf8')
x=pd.read_csv('ranking.csv')
assert len(x)==30 and x.PR_AUC.is_monotonic_decreasing
assert ((x.TP+x.FN)==95).all() and ((x.FP+x.TN)==56651).all()
assert x.iloc[0].model=='ExtraTrees' and x.loc[x.validation_PR.idxmax(),'method']=='ADASYN'
pages=json.loads(read('review.json'))
def matrix(data):
 return [['分類器','PR-AUC','ROC-AUC','F1','Recall','誤報','漏報','秒']]+[[r.model,*[f'{n:.4f}' for n in [r.PR_AUC,r.ROC_AUC,r.F1,r.Recall]],str(r.FP),str(r.FN),f'{r.seconds:.2f}'] for r in data.itertuples()]
def mdtable(a):return '\n'.join('| '+' | '.join(r)+' |' for r in [a[0],['---']*len(a[0])]+a[1:])
def code(s):return '\n\n```text\n'+s.strip()+'\n```\n\n'
results='\n\n'.join('### '+m+'\n\n'+mdtable(matrix(x[x.method==m])) for m in ['Original','SMOTE','ADASYN'])
intro="""本次在 Linux 工作區 /workspace/scratch/2cca2a75d978/work23 執行，沿用上次的 Python 虛擬環境與上傳的 creditcard.csv。上傳的 ProjectReport.pptx 與上次 35 頁版本的 SHA-256 一致。原簡報保留，另製作 15 頁操作版。這不是個人 Windows 電腦的實際清單。

原始資料 284,807 筆，異常 492 筆，無缺值。刪除 1,081 筆完全重複的交易後，依標籤分層切分。訓練集有 170,235 筆，驗證集有 56,745 筆，測試集有 56,746 筆。三者含異常 284、94、95 筆。模型只使用訓練資料估計標準化參數及合成樣本。"""
conclusion="""原始 Extra Trees 的測試 PR-AUC 為 0.8648，命中 79 筆、漏報 16 筆、誤報 7 筆。網站依驗證集 PR-AUC 選出 ADASYN Extra Trees，門檻 0.575，測試集命中 70 筆、漏報 25 筆、誤報 4 筆。這次重採樣降低部分誤報，代價是漏掉更多異常。實際使用前還需按交易時間回測。"""
notes="""命令依工作階段整理。validate.sh 下方為腳本內文，不需要再執行一次。ln 僅供首次建立連結。下載版請按 README 建立環境，直接放入 CSV。GitHub 推送透過 GitHub 連接器進行，使用 fetch_commit、create_blob、create_tree、create_commit 和 update_ref，保留既有 20261230 專案。原始 CSV、虛擬環境及登入資料不公開。

GitHub Pages 提供瀏覽器推論。Gradio 與 FastAPI 已在 Linux 以 TestClient 及實際 HTTP 測試，驗證後停止本機程序。Firebase Hosting 模擬器首頁回傳 200，內容與本機一致。Wrangler 因系統不支援 uv_interface_addresses 而未啟動，改以 Node.js 測試 Worker 模擬路由並通過。Firebase 與 Cloudflare 均未登入，兩站未正式部署。"""
commands=read('commands.txt')
cli=read('versions.txt')
test=read('test23.log')
Path('executionA.md').write_text('# 信用卡交易異常偵測執行紀錄\n\n謝瀚陞　資工二A　A130E108　2026-12-30\n\n'+intro+'\n\n## 指令與執行方式\n\n'+notes+code(commands)+'## 套件與 CLI\n\n完整 162 筆套件詳見 [MyPythonPackages.md](MyPythonPackages.md)。pip check 顯示 No broken requirements found。安裝輸出見 records/deps23、records/cliout 和 records/colabcheck。'+code(cli)+'## 實測結果\n\n'+conclusion+'\n\nPR-AUC 採梯形積分。每組秒數包含重採樣、訓練、驗證門檻選擇及預測。共用的重採樣時間逐列計算，不能直接加總。部分實驗期間 CLI 相依套件同時編譯，單次耗時不宜直接用來判斷模型速度。\n\n'+results+'\n\n## 訓練輸出原文\n\n各列依次為 PR-AUC、ROC-AUC、F1、Recall、Precision 與秒數。'+code(read('run23.log'))+'## 服務與瀏覽器測試'+code(test)+'## 部署帳戶狀態'+code(read('fire23')+'\n'+read('cloud23')),encoding='utf8')
d=Document()
s=d.sections[0];s.page_width=Cm(21);s.page_height=Cm(29.7);s.left_margin=s.right_margin=Cm(1.8);s.top_margin=s.bottom_margin=Cm(1.9)
n=d.styles['Normal'];n.font.name='Arial';n.font.size=Pt(11);n._element.rPr.rFonts.set(qn('w:eastAsia'),'Noto Sans CJK TC');n.paragraph_format.line_spacing=1.18
s.header.paragraphs[0].text='崑山科技大學    /    資工二A                                          A130E108     謝瀚陞'
foot=s.footer.paragraphs[0];foot.alignment=2;foot.add_run('信用卡交易異常偵測    /    ');z=OxmlElement('w:fldSimple');z.set(qn('w:instr'),'PAGE');foot._p.append(z)
def para(text,size=11,color='163746',bold=False,space=8):
 p=d.add_paragraph();p.paragraph_format.space_after=Pt(space);r=p.add_run(text);r.font.size=Pt(size);r.bold=bold;r.font.color.rgb=RGBColor.from_string(color);return p
def title(t):para(t,21,bold=True,space=14)
def head(t):para(t,14,'006756',True).paragraph_format.keep_with_next=True
def block(t):
 for line in t.strip().splitlines():
  if line.strip():para(line,9.5,'253F4B',False,3)
def new(t):d.add_page_break();title(t)
def table(a,widths):
 t=d.add_table(rows=0,cols=len(widths));t.autofit=False
 for col,w in zip(t.columns,widths):col.width=Cm(w)
 for i,row in enumerate(a):
  rr=t.add_row()
  for j,(cell,v) in enumerate(zip(rr.cells,row)):
   cell.width=Cm(widths[j]);p=cell.paragraphs[0];p.paragraph_format.space_after=Pt(4);p.paragraph_format.space_before=Pt(4);p.alignment=2 if j else 0
   r=p.add_run(str(v));r.font.size=Pt(9);r.bold=i==0;r.font.color.rgb=RGBColor.from_string('FFFFFF' if i==0 else '123946')
   bg=OxmlElement('w:shd');bg.set(qn('w:fill'),'103745' if i==0 else 'D7F1E9' if i==1 else 'F1F5F6' if i%2 else 'E8F0F2');cell._tc.get_or_add_tcPr().append(bg)
title('信用卡交易異常偵測實作報告')
para('30 組分類實驗與網站驗證　　2026 年 12 月 30 日',13,'006756',True)
head('結果摘要');para(conclusion)
table([['Extra Trees','PR-AUC','F1','命中','誤報','漏報']]+[[r.method,f'{r.PR_AUC:.4f}',f'{r.F1:.4f}',r.TP,r.FP,r.FN] for r in x[x.model=='ExtraTrees'].itertuples()],[4.0,3,2.7,2.5,2.5,2.5])
para('');head('資料來源與執行範圍');para(intro)
head('網站與原始碼');para('https://mcmochi.github.io/A130E108_CreditCardAnomalyDetection_20261223/',10);para('https://github.com/MCmochi/A130E108_CreditCardAnomalyDetection_20261223',10)
new('01　環境與套件')
head('Python 目錄');block('\n'.join(Path('MyPythonPackages.md').read_text().splitlines()[2:10]).replace('`',''))
para('MyPythonPackages.md 列出 162 個可見套件及各自的位置。Windows 電腦請執行 WindowsInventory.cmd 取得本機報表。')
head('命令列版本與執行檔');block(cli)
head('專案相依套件');para('、'.join(Path('requirements.txt').read_text().splitlines()),10);para('pip check 顯示 No broken requirements found。')
new('02　資料處理與評估設計')
for j in [5,6,7]:
 head(pages[j][0])
 for v in pages[j][1]:para(v)
for i,m in enumerate(['Original','SMOTE','ADASYN']):
 new(f'0{i+3}　{m} 的十組實測')
 y=x[x.method==m]
 para(f'此組訓練資料共有 {y.iloc[0].train_n:,} 筆。表格依測試 PR-AUC 由高至低排列，第一列為本組最佳成績。')
 table(matrix(y),[3.1,2.15,2.25,1.9,2,1.8,1.8,2.25])
 para('');head('前三名的警示效果')
 for r in y.head(3).itertuples():para(f'{r.model} 抓到 {r.TP} 筆，漏掉 {r.FN} 筆，誤報 {r.FP} 筆。每次警示的精確率為 {r.Precision:.2%}。')
 para('門檻由驗證集最大 F1 決定。部分實驗與 CLI 編譯同時進行，耗時受負載影響。完整精度見 ranking.csv。',10)
new('06　服務測試與發布')
head('Gradio 與 FastAPI');para('Gradio 使用 /ui/，FastAPI 的互動文件位於 /docs。POST /predict 需要 30 個有限數值，合成範例用 29 個零和金額 25，不含 Class。')
block(test)
head('平台狀態');para(notes.split('\n\n')[-1]);block(read('fire23'));block('\n'.join(read('cloud23').splitlines()[-3:]))
head('後續驗證');para('應以較早資料訓練，保留較晚交易做時間回測，再根據漏報損失和每日可審查筆數選門檻。')
for idx,group in enumerate([['01','02','03'],['04','05','06']]):
 new('附錄 '+str(idx+1)+'　執行指令')
 if idx==0:para(notes.split('\n\n')[0],10)
 for t in commands.split('# ')[1:]:
  if t[:2] in group:
   h,body=t.split('\n',1);head(h);block(body)
d.save('ExecutionA.docx')

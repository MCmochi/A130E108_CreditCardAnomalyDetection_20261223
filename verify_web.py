import os
from playwright.sync_api import sync_playwright
from pathlib import Path
import joblib,pandas as pd, numpy as np
sc,m,cut,mode,name=joblib.load('model.joblib')
d=pd.read_csv('creditcard.csv',nrows=10000)
X=d.groupby('Class').head(8).drop(columns='Class')
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.getenv('CHROME_BIN'),args=['--no-sandbox'])
    page=browser.new_page()
    page.goto(Path('docs/index.html').resolve().as_uri())
    assert page.locator('#ranking tr').count()==len(pd.read_csv('ranking.csv'))
    assert page.locator('#advanced tr').count()==6
    for row,score in zip(X.values,m.predict_proba(sc.transform(X))[:,1]):
        page.fill('#entry',','.join(map(str,row)))
        page.click('#run')
        assert abs(float(page.inner_text('#result').split()[-1])-score)<1e-6
    print(len(X),'browser scores match Python')
    page.fill('#entry','1')
    page.click('#run')
    assert '30' in page.inner_text('#result')
    page.select_option('#method','Original')
    assert page.locator('#ranking tr').count()==10
    print('filter, invalid input: PASS')
    browser.close()

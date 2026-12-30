from fastapi.testclient import TestClient
from server import app,classify
with TestClient(app) as client:
    for url in ('/health','/ui/','/docs','/openapi.json'):
        r=client.get(url)
        print(url,r.status_code)
        assert r.status_code==200
    values=[0]*29+[25]
    result=client.post('/predict',json={'values':values})
    print(result.status_code,result.json())
    assert result.status_code==200 and result.json()==classify(','.join(map(str,values)))
    assert client.post('/predict',json={'values':[1]}).status_code==422
    print('Invalid shape: 422')

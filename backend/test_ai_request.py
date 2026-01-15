import json, urllib.request
url='http://127.0.0.1:8000/api/ai/predict/'
data=json.dumps({'age':50,'fever':1,'cough':1,'short_breath':0,'lab_marker':0.3}).encode('utf-8')
req=urllib.request.Request(url, data=data, headers={'Content-Type':'application/json'})
resp=urllib.request.urlopen(req)
print(resp.read().decode())

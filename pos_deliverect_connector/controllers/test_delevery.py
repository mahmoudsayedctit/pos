import requests


url = 'http://localhost:8017/saas/deleverict/mahmoud/5'
json_data = {"params":{}}
headers = {"Content-Type":"application/json"}

res = requests.get(url=url,headers=headers,json=json_data)
print(res)


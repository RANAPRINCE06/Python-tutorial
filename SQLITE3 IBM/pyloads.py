import json
json_str='{"name":"Prince","age":"19"}'
data=json.loads(json_str)
print(data)

#load
with open("data.json","r")as f:
    data=json.load(f)
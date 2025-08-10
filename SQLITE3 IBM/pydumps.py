import json
data={"name":"Prince","age":19}
json_str=json.dumps(data)
print(json_str)

#dump
data={"city":"Baroda","temp":34}
with open("data.json","w")as f:
    json.dump(data,f)
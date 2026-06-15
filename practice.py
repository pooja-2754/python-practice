student = {
    "name": "Pooja",
    "age": 22,
    "course": "AI"
}
print(student["name"])
print(student["name"])
print(student["age"])
print(student["course"])


import json

employee = {
    "name": "Rahul",
    "salary": 50000
}

json_data = json.dumps(employee)

print(json_data)

import requests

response = requests.get(
    "https://api.github.com/users/octocat"
)

data = response.json()

print(data)




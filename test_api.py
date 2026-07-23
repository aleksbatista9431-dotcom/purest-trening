import requests

url = "https://jsonplaceholder.typicode.com/posts"
params = {"userid":1}
response = requests.get(url, params=params)
print(response.status_code)
print(len(response.json()))


url = "https://jsonplaceholder.typicode.com/posts"
data = {"title": "foo", "body": "bar", "userId": 1}
response = requests.post(url, json=data)
print(response.status_code)
print(response.json())

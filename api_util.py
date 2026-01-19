import requests
import json

url = "https://dummyjson.com/products"

response = requests.get(url)
data = json.loads(response.text)

for item in data['products']:
    print(item['title'])  


print("API data fetched successfully.")
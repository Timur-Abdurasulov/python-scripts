import requests

response = requests.get("https://api.escuelajs.co/api/v1/products")
print(response.json())

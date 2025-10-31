import requests

URL = "https://fakestoreapi.com"

# GET requests
response = requests.get(f"{URL}/products")
print(response.json())
print(response.status_code)

limit_params = {
    "limit": 3
}

response = requests.get(f"{URL}/products", params=limit_params)
print(response.json())
print(response.status_code)

response = requests.get(f"{URL}/products/7")
print(response.json())
print(response.status_code)

# POST request
new_product = {
    "title": 'New product',
    "price": 25.6,
    "description": 'Creation of a new product',
    "image": 'https://fakeimage.com',
    "category": 'electronics'
}

response = requests.post(f"{URL}/products", json=new_product)
print(response.json())
print(response.status_code)

# PUT request
update_product = {
    "title": 'Updated product',
    "price": 19.99,
    "description": 'Description update'
}

response = requests.put(f"{URL}/products/21", json=update_product)
print(response.json())
print(response.status_code)

# PATCH request
update_product = {
    "price": 29.99
}

response = requests.patch(f"{URL}/products/21", json=update_product)
print(response.json())
print(response.status_code)

# DELETE request
response = requests.delete(f"{URL}/products/21")
print(response.json())
print(response.status_code)

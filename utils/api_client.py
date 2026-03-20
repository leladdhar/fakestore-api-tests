import requests

BASE_URL = "https://fakestoreapi.com"

def get(endpoint):
    response = requests.get(BASE_URL + endpoint)
    print(response.status_code)
    return response

def post(endpoint, payload):
    response = requests.post(BASE_URL + endpoint, json=payload)
    print(response.status_code)
    return response

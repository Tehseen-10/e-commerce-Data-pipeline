import requests
import time

def get_data(retries=3):
    for i in range(retries):
        try:
            response = requests.get("https://dummyjson.com/products", timeout=5)
            return response.json()["products"]
        except Exception as e:
            print(f"Retry {i+1}: {e}")
            time.sleep(2)
    return []
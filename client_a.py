import requests
import time

# NOTE: We use the hostname 'api-server'. Docker will resolve this automatically!
URL = "http://api-server:8000/Hello_from_Client_A"

print("--- Client A Starting ---")
while True:
    try:
        response = requests.get(URL)
        print(f"[Client A] Response: {response.json()}")
    except Exception as e:
        print(f"[Client A] Error: {e}")
    time.sleep(3)
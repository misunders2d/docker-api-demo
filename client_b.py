import requests
import time

URL = "http://api-server:8000/Greetings_from_Client_B"

print("--- Client B Starting ---")
while True:
    try:
        response = requests.get(URL)
        print(f"[Client B] Response: {response.json()}")
    except Exception as e:
        print(f"[Client B] Error: {e}")
    time.sleep(5)
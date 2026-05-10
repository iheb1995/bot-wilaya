import requests

try:
    r = requests.get("https://adhahi.dz", timeout=5)
    print("STATUS:", r.status_code)
    print("OK CONNECTED")
except Exception as e:
    print("FAILED:", e)

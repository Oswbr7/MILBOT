import requests

try:
    r = requests.get("https://www.google.com", timeout=5)
    print("Google OK:", r.status_code)
except Exception as e:
    print("Google FAIL:", e)

try:
    r = requests.get("https://www.gamespot.com", timeout=5)
    print("GameSpot OK:", r.status_code)
except Exception as e:
    print("GameSpot FAIL:", e)
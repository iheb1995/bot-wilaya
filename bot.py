import requests
import time

TARGET_CODES = ["01", "23"]  # 01 = أدرار, 23 = عنابة
CHECK_INTERVAL = 10

API_URL = "https://adhahi.dz/api/v1/public/wilaya-quotas"

last_state = {code: None for code in TARGET_CODES}

BOT_TOKEN = "8753624207:AAFrVRrzfkrgeUN8jQTwWI-fU1Gh-6L9oVA"
CHAT_ID = "5348278237"


def send(msg):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    requests.post(url, json={"chat_id": CHAT_ID, "text": msg})


def check():
    global last_state

    r = requests.get(API_URL, headers={"User-Agent": "Mozilla/5.0"})
    data = r.json()

    for w in data:
        code = w["wilayaCode"]
        available = w["available"]
        name = w["wilayaNameAr"]

        if code in TARGET_CODES:

            print(name, available)

            if available and last_state[code] is False:
                send(f"🚨 {name} أصبحت متوفرة!\nhttps://adhahi.dz/register")

            last_state[code] = available


print("BOT STARTED...")

while True:
    check()
    time.sleep(CHECK_INTERVAL)
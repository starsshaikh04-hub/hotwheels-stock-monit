import os
import json
import urllib.request
import urllib.parse

BOT_TOKEN = os.environ["BOT_TOKEN"]
CHAT_ID = os.environ["CHAT_ID"]

PIN_CODES = ["400056", "400097"]

PRODUCTS = [
    {
        "store": "Blinkit",
        "name": "Hot Wheels Dino 206 GT",
        "url": "https://blinkit.com/prn/x/prid/1493293"
    },
    {
        "store": "Blinkit",
        "name": "Hot Wheels Nissan Skyline GT-R",
        "url": "https://blinkit.com/prn/x/prid/1494391"
    },
    {
        "store": "Swiggy Instamart",
        "name": "Hot Wheels Dino 206 GT",
        "url": "https://instamart.in/item/VG21TJ2LBV?share=true"
    },
    {
        "store": "Zepto",
        "name": "Hot Wheels Quick Chat",
        "url": "https://www.zepto.com/pn/hot-wheels-worldwide-basic-hw-quick-chat-car-toy-for-kids-collectors/pvid/cd4a0e95-7245-4964-9fe4-b36be0000e53"
    }
]

def send_telegram(message):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    data = urllib.parse.urlencode({
        "chat_id": CHAT_ID,
        "text": message
    }).encode()

    request = urllib.request.Request(url, data=data)

    with urllib.request.urlopen(request, timeout=20) as response:
        return json.loads(response.read().decode())["ok"]

if __name__ == "__main__":
    message = (
        "Hot Wheels Monitor is configured!\n\n"
        f"Products listed: {len(PRODUCTS)}\n"
        f"PIN codes: {', '.join(PIN_CODES)}\n\n"
        "Live stock checking is the next setup step."
    )

    if send_telegram(message):
        print("Telegram notification sent successfully.")

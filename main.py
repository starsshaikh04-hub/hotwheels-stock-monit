
import os
import json
import urllib.request
import urllib.parse
import urllib.error

BOT_TOKEN = os.environ["BOT_TOKEN"]
CHAT_ID = os.environ["CHAT_ID"]

PIN_CODE = "400058"

PRODUCTS = [
    {
        "name": "Hot Wheels Dino 206 GT",
        "url": "https://blinkit.com/prn/x/prid/1493293"
    },
    {
        "name": "Hot Wheels Nissan Skyline GT-R",
        "url": "https://blinkit.com/prn/x/prid/1494391"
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
        return json.loads(response.read().decode()).get("ok", False)

def check_page(product):
    request = urllib.request.Request(
        product["url"],
        headers={"User-Agent": "Mozilla/5.0"}
    )

    try:
        with urllib.request.urlopen(request, timeout=20) as response:
            print(product["name"], "Page reachable:", response.status)
            return "PAGE_REACHABLE_NOT_STOCK_CONFIRMED"
    except urllib.error.HTTPError as error:
        print(product["name"], "HTTP error:", error.code)
        return "UNKNOWN"
    except Exception as error:
        print(product["name"], "Check failed:", str(error))
        return "UNKNOWN"

if __name__ == "__main__":
    for product in PRODUCTS:
        check_page(product)

    print("Page-access test completed for PIN", PIN_CODE)

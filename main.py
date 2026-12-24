
import os
import json
import urllib.request
import urllib.parse
import urllib.error

BOT_TOKEN = os.environ["BOT_TOKEN"]
CHAT_ID = os.environ["CHAT_ID"]

PIN_CODE = "400058"

PRODUCT = {
    "name": "Hot Wheels HW 21 Ford Bronco",
    "store": "Zepto",
    "url": "https://www.zepto.com/pn/hot-wheels-worldwide-basic-car-hw-21-ford-bronco-die-cast-toy-car-for-kids-collectors/pvid/4e7b92b5-a92b-40c9-bbe2-60aa0bc70a30?marketplaceType=SUPER_SAVER"
}

def send_telegram(message):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    data = urllib.parse.urlencode({
        "chat_id": CHAT_ID,
        "text": message
    }).encode()

    request = urllib.request.Request(url, data=data)

    with urllib.request.urlopen(request, timeout=20) as response:
        return json.loads(response.read().decode()).get("ok", False)

def check_product():
    request = urllib.request.Request(
        PRODUCT["url"],
        headers={"User-Agent": "Mozilla/5.0"}
    )

    try:
        with urllib.request.urlopen(request, timeout=20) as response:
            print("Product:", PRODUCT["name"])
            print("HTTP status:", response.status)
            print("Page reachable, but stock is NOT verified.")
            print("Result: UNKNOWN")

    except urllib.error.HTTPError as error:
        print("HTTP error:", error.code)
        print("Result: UNKNOWN")

    except Exception as error:
        print("Error:", error)
        print("Result: UNKNOWN")

if __name__ == "__main__":
    print("Zepto test for PIN:", PIN_CODE)
    check_product()

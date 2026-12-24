
import os
import re
import requests
from playwright.sync_api import sync_playwright

PINS = ["400056", "400097"]

PRODUCTS = [
    {
        "platform": "Blinkit",
        "name": "Hot Wheels Nissan Skyline GT-R",
        "url": "https://blinkit.com/prn/x/prid/1494391"
    },
    {
        "platform": "Instamart",
        "name": "Hot Wheels Ferrari Dino 206 GT",
        "url": "https://instamart.in/item/VG21TJ2LBV?share=true"
    },
    {
        "platform": "Zepto",
        "name": "Hot Wheels Porsche 911 Carrera RS 2.7",
        "url": "https://www.zepto.com/pn/hot-wheels-worldwide-basic-car-hw-porsche-911-carrera-rs-27/pvid/7a5b5b13-1a6c-455b-abf1-a729590305fd"
    },
    {
        "platform": "FirstCry",
        "name": "Hot Wheels McLaren F1",
        "url": "https://www.firstcry.com/hot+wheels/hot+wheels+mclaren+f1%28hw+fan+driven+series%29+die+cast+mode+royal+blue/25045642/product-detail"
    }
]

BOT_TOKEN = os.getenv("BOT_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

def telegram(message):
    if not BOT_TOKEN or not CHAT_ID:
        print("Telegram secrets missing")
        return

    try:
        requests.post(
            f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage",
            data={"chat_id": CHAT_ID, "text": message},
            timeout=20
        ).raise_for_status()
    except Exception as error:
        print("Telegram error:", error)

def detect_stock(text):
    text = text.lower()

    unavailable = [
        "out of stock",
        "sold out",
        "currently unavailable",
        "not available"
    ]

    available = [
        "add to cart",
        "add to basket",
        "buy now"
    ]

    if any(word in text for word in unavailable):
        return "OUT OF STOCK"

    if any(word in text for word in available):
        return "IN STOCK"

    return "UNKNOWN"

def check_product(browser, product, pin):
    print("\n----------------------------")
    print(product["platform"], "-", product["name"])
    print("PIN:", pin)

    page = browser.new_page()

    try:
        page.goto(
            product["url"],
            wait_until="domcontentloaded",
            timeout=45000
        )

        page.wait_for_timeout(3000)
        text = page.locator("body").inner_text(timeout=15000)
        stock = detect_stock(text)

        print("Stock:", stock)

        if stock == "IN STOCK":
            telegram(
                "HOT WHEELS STOCK ALERT!\n"
                f"Platform: {product['platform']}\n"
                f"Product: {product['name']}\n"
                f"PIN: {pin}\n"
                f"Link: {product['url']}"
            )

    except Exception as error:
        print("Check failed:", str(error)[:300])
        print("Stock: UNKNOWN")

    finally:
        page.close()

def main():
    print("HOT WHEELS MULTI-PLATFORM MONITOR")
    print("PIN codes:", ", ".join(PINS))
    print("Products:", len(PRODUCTS))

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)

        for pin in PINS:
            for product in PRODUCTS:
                check_product(browser, product, pin)

        browser.close()

    print("\nMonitoring run completed.")

if __name__ == "__main__":
    main()

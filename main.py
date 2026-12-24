
import os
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


def check_product(browser, product, pin):
    print("\n" + "=" * 45)
    print("Platform:", product["platform"])
    print("Product:", product["name"])
    print("PIN:", pin)

    page = browser.new_page()

    try:
        response = page.goto(
            product["url"],
            wait_until="domcontentloaded",
            timeout=45000
        )

        page.wait_for_timeout(4000)

        status = response.status if response else "No response"
        print("HTTP status:", status)
        print("Page title:", page.title())

        if status != 200:
            print("Stock: UNKNOWN")
            return

        text = page.locator("body").inner_text(timeout=15000)
        print("Page preview:", text[:400].replace("\n", " "))

        print("Stock: UNKNOWN - PIN-specific verification required")

    except Exception as error:
        print("Check failed:", str(error)[:300])
        print("Stock: UNKNOWN")

    finally:
        page.close()


def main():
    print("HOT WHEELS STOCK MONITOR")
    print("PIN codes:", PINS)
    print("Products:", len(PRODUCTS))

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)

        try:
            for pin in PINS:
                for product in PRODUCTS:
                    check_product(browser, product, pin)
        finally:
            browser.close()

    print("\nDiagnostic completed.")


if __name__ == "__main__":
    main()

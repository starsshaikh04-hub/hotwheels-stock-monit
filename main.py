import urllib.request
import urllib.error

PIN_CODE = "400058"

PRODUCTS = [
    {
        "name": "Hot Wheels Dino 206 GT",
        "store": "Swiggy Instamart",
        "url": "https://instamart.in/item/VG21TJ2LBV?share=true"
    }
]

def check_product(product):
    request = urllib.request.Request(
        product["url"],
        headers={"User-Agent": "Mozilla/5.0"}
    )

    try:
        with urllib.request.urlopen(request, timeout=20) as response:
            print(product["name"])
            print("Page status:", response.status)
            print("Result: PAGE_REACHABLE_NOT_STOCK_CONFIRMED")

    except urllib.error.HTTPError as error:
        print(product["name"])
        print("HTTP error:", error.code)
        print("Result: UNKNOWN")

    except Exception as error:
        print(product["name"])
        print("Error:", str(error))
        print("Result: UNKNOWN")


if __name__ == "__main__":
    print("Instamart page test")
    print("PIN code:", PIN_CODE)

    for product in PRODUCTS:
        check_product(product)


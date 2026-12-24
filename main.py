import urllib.request
import urllib.error

PIN_CODE = "400058"

PRODUCTS = [
    {
        "name": "Hot Wheels HW 21 Ford Bronco",
        "url": "https://www.zepto.com/pn/hot-wheels-worldwide-basic-car-hw-21-ford-bronco-die-cast-toy-car-for-kids-collectors/pvid/4e7b92b5-a92b-40c9-bbe2-60aa0bc70a30"
    },
    {
        "name": "Hot Wheels HW MINI JCW Electric",
        "url": "https://www.zepto.com/pn/hot-wheels-worldwide-basic-car-hw-mini-jcw-electric-toy-car-for-kids-collectors/pvid/c2d30a54-2332-4467-ab45-ab00cf049196"
    }
]

def check_product(product):
    print("\n----------------------------")
    print("Product:", product["name"])
    print("PIN:", PIN_CODE)

    request = urllib.request.Request(
        product["url"],
        headers={"User-Agent": "Mozilla/5.0"}
    )

    try:
        with urllib.request.urlopen(request, timeout=20) as response:
            print("HTTP status:", response.status)
            print("Content-Type:", response.headers.get("Content-Type"))
            body = response.read(1000).decode("utf-8", errors="replace")
            print("Response preview:")
            print(body[:500])
            print("Stock: UNKNOWN")

    except urllib.error.HTTPError as error:
        print("HTTP status:", error.code)
        print("Content-Type:", error.headers.get("Content-Type"))
        print("Response preview:")
        print(error.read(500).decode("utf-8", errors="replace"))
        print("Stock: UNKNOWN")

    except Exception as error:
        print("Error:", error)
        print("Stock: UNKNOWN")

if __name__ == "__main__":
    print("ZEPT0 HOT WHEELS DIAGNOSTIC")
    print("PIN:", PIN_CODE)

    for product in PRODUCTS:
        check_product(product)

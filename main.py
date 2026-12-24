import os
import urllib.request
import urllib.error

PRODUCT_NAME = "Hot Wheels HW 21 Ford Bronco"
PIN_CODE = "400058"

PRODUCT_URL = (
    "https://www.zepto.com/pn/"
    "hot-wheels-worldwide-basic-car-hw-21-ford-bronco-die-cast-toy-car-for-kids-collectors/"
    "pvid/4e7b92b5-a92b-40c9-bbe2-60aa0bc70a30?marketplaceType=SUPER_SAVER"
)

def check_product():
    print("Zepto Hot Wheels Monitor")
    print("------------------------")
    print("Product:", PRODUCT_NAME)
    print("PIN:", PIN_CODE)

    request = urllib.request.Request(
        PRODUCT_URL,
        headers={
            "User-Agent": "Mozilla/5.0"
        }
    )

    try:
        with urllib.request.urlopen(request, timeout=20) as response:
            status = response.status
            print("HTTP status:", status)

            if status == 200:
                print("Page reachable.")
                print("Stock status: UNKNOWN")
                print("Page access does not confirm availability.")

            else:
                print("Stock status: UNKNOWN")

    except urllib.error.HTTPError as error:
        print("HTTP status:", error.code)
        print("Stock status: UNKNOWN")
        print("Zepto did not provide a normal page response.")

    except Exception as error:
        print("Request error:", str(error))
        print("Stock status: UNKNOWN")

if __name__ == "__main__":
    check_product()

import json
import sys
import time
from urllib.request import Request, urlopen

BASE_URL = "http://localhost:8000"


def post(path, data=None):
    body = json.dumps(data).encode() if data is not None else None
    request = Request(BASE_URL + path, data=body, method="POST",
                      headers={"Content-Type": "application/json"})
    with urlopen(request, timeout=10) as response:
        result = json.load(response)
        print(response.status, result, flush=True)
        return result


cycles = int(sys.argv[1]) if len(sys.argv) > 1 else 1
for _ in range(cycles):
    ids = []
    for drink, quantity in [("espresso", 2), ("cappuccino", 1), ("tea", 3),
                            ("espresso", 1), ("cappuccino", 2)]:
        order = post("/orders", {"drink": drink, "quantity": quantity})
        ids.append(order["id"])
        time.sleep(2)

    for order_id in ids[:3]:
        post(f"/orders/{order_id}/complete")
        time.sleep(2)

    print("Completed order ID:", ids[0], flush=True)

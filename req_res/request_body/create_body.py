import random


def create_body():
    randtotal = random.randint(100, 200)
    body = {
        "firstname": "George",
        "lastname": "Doe",
        "totalprice": randtotal,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2023-07-01",
            "checkout": "2023-07-10"
        },
        "additionalneeds": "Breakfast"
    }
    return body
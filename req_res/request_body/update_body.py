import random


def update_body():
    randtotal = random.randint(100, 200)
    body = {
        "firstname": "Salina",
        "lastname": "Gomez",
        "totalprice": randtotal,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2023-09-01",
            "checkout": "2023-10-10"
        },
        "additionalneeds": "Breakfast, Lunch, Dinner"
    }
    return body
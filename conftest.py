import pytest

from Hotel_Booking_Directory.jsonpath_url import open_url
from Hotel_Booking_Directory.test_booking import generate_token
from Hotel_Booking_Directory.test_booking import post_create_booking, get_booking_ids


@pytest.fixture(scope="session")
def base_url():
    original_url = open_url()
    return original_url


@pytest.fixture(scope="session")
def auth_token(base_url):
    token = generate_token(base_url)
    return token

@pytest.fixture(scope="session")
def get_booking_id(base_url, auth_token):
    booking_id = get_booking_ids(base_url, auth_token)
    return booking_id

@pytest.fixture(scope="session")
def booking_id(base_url, auth_token):
    booking_id = post_create_booking(base_url, auth_token)
    return booking_id
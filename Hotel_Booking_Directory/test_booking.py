from common_utilities.framework_utilities import post_auth_body, common_headers, get_details, post_create_body, put_update_body, partial_update_body, delete_body
from req_res.request_body.partial_update import partial_update
from req_res.request_body.create_body import create_body
from req_res.request_body.auth_body import auth_details
from req_res.request_body.update_body import update_body


def test_booking_url(base_url):
    request_url = f"{base_url}"
    print(request_url)

def generate_token(base_url):
    request_url = f"{base_url}/auth"
    headers = common_headers()
    body = auth_details()
    response = post_auth_body(request_method="POST", request_url=request_url, request_json=body, header=headers)
    print(response.json())
    assert response.status_code == 200
    print("post request successful")
    token = response.json()['token']
    return token

def test_see_token(base_url, auth_token):
    assert auth_token

def get_booking_ids(base_url, auth_token):
    token = auth_token
    request_url = f"{base_url}/booking"
    headers = common_headers(token)
    response = get_details(request_method="GET", request_url=request_url, header=headers)
    print(response.json())
    assert response.status_code == 200
    print("get request successful")
    booking_id = response.json()[0]['bookingid']
    return booking_id

def test_get_selected_id(base_url, auth_token, get_booking_id):
    token = auth_token
    get_id = get_booking_id
    request_url = f"{base_url}/booking/{get_id}"
    headers = common_headers(token)
    response = get_details(request_method="GET", request_url=request_url, header=headers)
    print(response.json())
    assert response.status_code == 200
    print("get request for particular id is successful")

def post_create_booking(base_url, auth_token):
    token = auth_token
    request_url = f"{base_url}/booking"
    headers = common_headers(token)
    body = create_body()
    response = get_details(request_method="POST", request_url=request_url, request_json=body, header=headers)
    print(response.json())
    assert response.status_code == 200
    print("post request for creating booking is successful")
    id = response.json()['bookingid']
    return id

def test_put_update_booking(base_url, auth_token, booking_id):
    token = auth_token
    id = booking_id
    print("booking id is: ", id)
    request_url = f"{base_url}/booking/{id}"
    headers = common_headers(token)
    body = update_body()
    response = put_update_body(request_method="PUT", request_url=request_url, request_json=body, header=headers)
    print(response.json())
    assert response.status_code == 200
    print("put request for updating booking is successful")


def test_partial_update_booking(base_url, auth_token, booking_id):
    token = auth_token
    id = booking_id
    print("booking id is: ", id)
    request_url = f"{base_url}/booking/{id}"
    headers = common_headers(token)
    body = partial_update()
    response = partial_update_body(request_method="PATCH", request_url=request_url, request_json=body, header=headers)
    print(response.json())
    assert response.status_code == 200
    print("patch request for updating partial booking is successful")


def test_delete_booking(base_url, auth_token, booking_id):
    token = auth_token
    id = booking_id
    print("booking id is: ", id)
    request_url = f"{base_url}/booking/{id}"
    headers = common_headers(token)
    response = delete_body(request_method="DELETE", request_url=request_url, header=headers)
    print(response.status_code)
    assert response.status_code == 201
    print("delete request for deleting booking is successful")

def test_health_check(base_url):
    request_url = f"{base_url}/ping"
    headers = common_headers()
    response = get_details(request_method="GET", request_url=request_url, header=headers)
    print(response.status_code)
    assert response.status_code == 201
    print("health check is successful")





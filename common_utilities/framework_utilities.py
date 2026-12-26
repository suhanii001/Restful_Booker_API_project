import requests
def common_headers(token=None):
    header = {"Content-Type": "application/json"}
    if token:
        header["Cookie"] = f"token={token}"

    return header

request_session = requests.Session()
def post_auth_body(request_method=None, request_url=None, request_json=None, request_param=None, header=None):
    request_body = request_session.request(request_method, request_url, json=request_json, params=request_param, headers=header)
    return request_body

def get_details(request_method=None, request_url=None, request_json=None, request_param=None, header=None):
    request_body = request_session.request(request_method, request_url, json=request_json, params=request_param, headers=header)
    return request_body

def post_create_body(request_method=None, request_url=None, request_json=None, request_param=None, header=None):
    request_body = request_session.request(request_method, request_url, json=request_json, params=request_param, headers=header)
    return request_body

def put_update_body(request_method=None, request_url=None, request_json=None, request_param=None, header=None):
    request_body = request_session.request(request_method, request_url, json=request_json, params=request_param, headers=header)
    return request_body

def partial_update_body(request_method=None, request_url=None, request_json=None, request_param=None, header=None):
    request_body = request_session.request(request_method, request_url, json=request_json, params=request_param, headers=header)
    return request_body

def delete_body(request_method=None, request_url=None, request_json=None, request_param=None, header=None):
    request_body = request_session.request(request_method, request_url, json=request_json, params=request_param, headers=header)
    return request_body
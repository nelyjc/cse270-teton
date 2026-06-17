import requests


def test_users_valid_admin_qwerty():
    url = "http://127.0.0.1:8000/users/?username=admin&password=qwerty"
    response = requests.get(url)

    assert response.status_code == 200
    assert response.text == ""


def test_users_invalid_admin_password():
    url = "http://127.0.0.1:8000/users/?username=admin&password=admin"
    response = requests.get(url)

    assert response.status_code == 401
    assert response.text == ""
import uuid

import pytest
from utils.api_client import PetstoreClient


@pytest.fixture
def client():
    return PetstoreClient()


@pytest.fixture
def user_payload():
    suffix = uuid.uuid4().hex[:10]
    username = f"testuser_{suffix}"
    return {
        "id": uuid.uuid4().int % 1_000_000_000,
        "username": username,
        "firstName": "Test",
        "lastName": "User",
        "email": f"{username}@example.com",
        "password": "Senha@123",
        "phone": "11999999999",
        "userStatus": 1,
    }


@pytest.fixture
def created_user(client, user_payload):
    response = client.create_user(user_payload)
    assert response.status_code == 200
    yield user_payload
    client.delete_user(str(user_payload["username"]))


def test_create_user(client, user_payload):
    response = client.create_user(user_payload)
    assert response.status_code == 200
    data = response.json()
    assert data["code"] == 200
    client.delete_user(str(user_payload["username"]))


def test_login_user(client, created_user):
    response = client.login_user(str(created_user["username"]), str(created_user["password"]))
    assert response.status_code == 200
    assert "logged in" in response.json().get("message", "").lower()


def test_get_user(client, created_user):
    response = client.get_user(str(created_user["username"]))
    assert response.status_code == 200
    data = response.json()
    assert data["username"] == created_user["username"]
    assert data["email"] == created_user["email"]


def test_update_user(client, created_user):
    updated = {**created_user, "email": f"updated_{created_user['username']}@example.com"}
    response = client.update_user(str(created_user["username"]), updated)
    assert response.status_code == 200

    get_response = client.get_user(str(created_user["username"]))
    assert get_response.status_code == 200
    assert get_response.json()["email"] == updated["email"]


def test_logout_user(client):
    response = client.logout_user()
    assert response.status_code == 200


def test_delete_user(client, created_user):
    response = client.delete_user(str(created_user["username"]))
    assert response.status_code == 200

    get_response = client.get_user(str(created_user["username"]))
    assert get_response.status_code == 404

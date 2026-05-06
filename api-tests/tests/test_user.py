import pytest
from utils.api_client import PetstoreClient


@pytest.fixture(scope="module")
def client():
    return PetstoreClient()


USERNAME = "testuser_automate"
USER_PAYLOAD = {
    "id": 800001,
    "username": USERNAME,
    "firstName": "Test",
    "lastName": "User",
    "email": "testuser@example.com",
    "password": "Senha@123",
    "phone": "11999999999",
    "userStatus": 1,
}


def test_create_user(client):
    """User: criar usuário com dados válidos."""
    response = client.create_user(USER_PAYLOAD)
    assert response.status_code == 200


def test_login_user(client):
    """User: realizar login com usuário criado."""
    response = client.login_user(USERNAME, "Senha@123")
    assert response.status_code == 200
    assert "logged in" in response.json().get("message", "").lower()


def test_get_user(client):
    """User: consultar usuário pelo username."""
    response = client.get_user(USERNAME)
    assert response.status_code == 200
    data = response.json()
    assert data["username"] == USERNAME
    assert data["email"] == "testuser@example.com"


def test_update_user(client):
    """User: atualizar e-mail do usuário."""
    updated = {**USER_PAYLOAD, "email": "updated@example.com"}
    response = client.update_user(USERNAME, updated)
    assert response.status_code == 200


def test_logout_user(client):
    """User: realizar logout da sessão."""
    response = client.logout_user()
    assert response.status_code == 200


def test_delete_user(client):
    """User: deletar usuário e validar que não é mais encontrado."""
    response = client.delete_user(USERNAME)
    assert response.status_code == 200

    get_response = client.get_user(USERNAME)
    assert get_response.status_code == 404

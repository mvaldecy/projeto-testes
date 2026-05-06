import pytest
from utils.api_client import PetstoreClient


@pytest.fixture(scope="module")
def client():
    return PetstoreClient()


ORDER_ID = 10


def test_get_inventory(client):
    """Store: consultar inventário da loja."""
    response = client.get_inventory()
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, dict)


def test_place_order(client):
    """Store: criar pedido com dados válidos."""
    payload = {
        "id": ORDER_ID,
        "petId": 1,
        "quantity": 2,
        "shipDate": "2025-05-07T00:00:00.000Z",
        "status": "placed",
        "complete": True,
    }
    response = client.place_order(payload)
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == ORDER_ID
    assert data["status"] == "placed"


def test_get_order(client):
    """Store: consultar pedido criado pelo ID."""
    response = client.get_order(ORDER_ID)
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == ORDER_ID


def test_delete_order(client):
    """Store: deletar pedido e validar que não é mais encontrado."""
    response = client.delete_order(ORDER_ID)
    assert response.status_code == 200

    get_response = client.get_order(ORDER_ID)
    assert get_response.status_code == 404

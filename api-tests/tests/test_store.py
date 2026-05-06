import uuid

import pytest
from utils.api_client import PetstoreClient


@pytest.fixture
def client():
    return PetstoreClient()


@pytest.fixture
def order_payload():
    return {
        "id": uuid.uuid4().int % 1_000_000_000,
        "petId": 2,
        "quantity": 2,
        "shipDate": "2026-05-06T00:00:00.000Z",
        "status": "placed",
        "complete": True,
    }


@pytest.fixture
def created_order(client, order_payload):
    response = client.place_order(order_payload)
    assert response.status_code == 200
    yield order_payload
    client.delete_order(int(order_payload["id"]))


def test_get_inventory(client):
    response = client.get_inventory()
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, dict)


def test_place_order(client, order_payload):
    response = client.place_order(order_payload)
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == order_payload["id"]
    assert data["quantity"] == order_payload["quantity"]
    assert data["status"] == "placed"
    client.delete_order(int(order_payload["id"]))


def test_get_order(client, created_order):
    response = client.get_order(int(created_order["id"]))
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == created_order["id"]
    assert data["status"] == created_order["status"]


def test_delete_order(client, created_order):
    response = client.delete_order(int(created_order["id"]))
    assert response.status_code == 200

    get_response = client.get_order(int(created_order["id"]))
    assert get_response.status_code == 404

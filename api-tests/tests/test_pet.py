import uuid

import pytest
from utils.api_client import PetstoreClient


@pytest.fixture
def client():
    return PetstoreClient()


@pytest.fixture
def pet_payload():
    pet_id = uuid.uuid4().int % 1_000_000_000
    return {
        "id": pet_id,
        "name": f"Buddy {pet_id}",
        "status": "available",
        "photoUrls": ["https://example.com/buddy.jpg"],
        "category": {"id": 1, "name": "Dogs"},
        "tags": [{"id": 1, "name": "friendly"}],
    }


@pytest.fixture
def created_pet(client, pet_payload):
    response = client.add_pet(pet_payload)
    assert response.status_code == 200
    yield pet_payload
    client.delete_pet(int(pet_payload["id"]))


def test_add_pet(client, pet_payload):
    response = client.add_pet(pet_payload)
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == pet_payload["id"]
    assert data["name"] == pet_payload["name"]
    assert data["status"] == "available"
    client.delete_pet(int(pet_payload["id"]))


def test_get_pet(client, created_pet):
    response = client.get_pet(int(created_pet["id"]))
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == created_pet["id"]
    assert data["name"] == created_pet["name"]


def test_update_pet(client, created_pet):
    updated = {**created_pet, "name": "Buddy Updated", "status": "pending"}
    response = client.update_pet(updated)
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == created_pet["id"]
    assert data["name"] == "Buddy Updated"
    assert data["status"] == "pending"


def test_find_pets_by_status(client):
    response = client.find_pets_by_status("available")
    assert response.status_code == 200
    pets = response.json()
    assert isinstance(pets, list)
    assert all(pet.get("status") == "available" for pet in pets if "status" in pet)


def test_delete_pet(client, created_pet):
    response = client.delete_pet(int(created_pet["id"]))
    assert response.status_code == 200

    get_response = client.get_pet(int(created_pet["id"]))
    assert get_response.status_code == 404

import pytest
from utils.api_client import PetstoreClient


@pytest.fixture(scope="module")
def client():
    return PetstoreClient()


PET_ID = 900001
PET_PAYLOAD = {
    "id": PET_ID,
    "name": "Buddy",
    "status": "available",
    "photoUrls": ["https://example.com/buddy.jpg"],
    "category": {"id": 1, "name": "Dogs"},
    "tags": [{"id": 1, "name": "friendly"}],
}


def test_add_pet(client):
    """Pet: criar um pet com dados válidos."""
    response = client.add_pet(PET_PAYLOAD)
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == PET_ID
    assert data["name"] == "Buddy"
    assert data["status"] == "available"

# ignore
def test_get_pet(client):
    """Pet: consultar pet criado pelo ID."""
    response = client.get_pet(PET_ID)
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == PET_ID
    assert data["name"] == "Buddy"


def test_update_pet(client):
    """Pet: atualizar nome e status do pet."""
    updated = {**PET_PAYLOAD, "name": "Buddy Updated", "status": "pending"}
    response = client.update_pet(updated)
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Buddy Updated"
    assert data["status"] == "pending"


def test_find_pets_by_status(client):
    """Pet: buscar pets pelo status available."""
    response = client.find_pets_by_status("available")
    assert response.status_code == 200
    pets = response.json()
    assert isinstance(pets, list)
    assert all(p["status"] == "available" for p in pets)


def test_delete_pet(client):
    """Pet: deletar pet e validar que não é mais encontrado."""
    response = client.delete_pet(PET_ID)
    assert response.status_code == 200

    get_response = client.get_pet(PET_ID)
    assert get_response.status_code == 404

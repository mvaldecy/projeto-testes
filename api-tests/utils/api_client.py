import requests

BASE_URL = "https://petstore.swagger.io"


class PetstoreClient:
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({"Content-Type": "application/json"})

    # --- Pet ---

    def add_pet(self, payload: dict) -> requests.Response:
        return self.session.post(f"{BASE_URL}/v2/pet", json=payload)

    def get_pet(self, pet_id: int) -> requests.Response:
        return self.session.get(f"{BASE_URL}/v2/pet/{pet_id}")

    def update_pet(self, payload: dict) -> requests.Response:
        return self.session.put(f"{BASE_URL}/v2/pet", json=payload)

    def delete_pet(self, pet_id: int) -> requests.Response:
        return self.session.delete(f"{BASE_URL}/v2/pet/{pet_id}")

    def find_pets_by_status(self, status: str) -> requests.Response:
        return self.session.get(f"{BASE_URL}/v2/pet/findByStatus", params={"status": status})

    # --- Store ---

    def get_inventory(self) -> requests.Response:
        return self.session.get(f"{BASE_URL}/v2/store/inventory")

    def place_order(self, payload: dict) -> requests.Response:
        return self.session.post(f"{BASE_URL}/v2/store/order", json=payload)

    def get_order(self, order_id: int) -> requests.Response:
        return self.session.get(f"{BASE_URL}/v2/store/order/{order_id}")

    def delete_order(self, order_id: int) -> requests.Response:
        return self.session.delete(f"{BASE_URL}/v2/store/order/{order_id}")

    # --- User ---

    def create_user(self, payload: dict) -> requests.Response:
        return self.session.post(f"{BASE_URL}/v2/user", json=payload)

    def get_user(self, username: str) -> requests.Response:
        return self.session.get(f"{BASE_URL}/v2/user/{username}")

    def update_user(self, username: str, payload: dict) -> requests.Response:
        return self.session.put(f"{BASE_URL}/v2/user/{username}", json=payload)

    def delete_user(self, username: str) -> requests.Response:
        return self.session.delete(f"{BASE_URL}/v2/user/{username}")

    def login_user(self, username: str, password: str) -> requests.Response:
        return self.session.get(
            f"{BASE_URL}/v2/user/login", params={"username": username, "password": password}
        )

    def logout_user(self) -> requests.Response:
        return self.session.get(f"{BASE_URL}/v2/user/logout")

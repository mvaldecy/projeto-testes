import requests

SWAGGER_URL = "https://petstore.swagger.io/"
API_BASE_URL = "https://petstore.swagger.io/v2"


class PetstoreClient:
    def __init__(self, base_url: str = API_BASE_URL, timeout: int = 15):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update(
            {
                "Accept": "application/json",
                "Content-Type": "application/json",
                "api_key": "special-key",
            }
        )

    def _request(self, method: str, path: str, **kwargs) -> requests.Response:
        return self.session.request(
            method,
            f"{self.base_url}{path}",
            timeout=self.timeout,
            **kwargs,
        )

    def add_pet(self, payload: dict) -> requests.Response:
        return self._request("POST", "/pet", json=payload)

    def get_pet(self, pet_id: int) -> requests.Response:
        return self._request("GET", f"/pet/{pet_id}")

    def update_pet(self, payload: dict) -> requests.Response:
        return self._request("PUT", "/pet", json=payload)

    def delete_pet(self, pet_id: int) -> requests.Response:
        return self._request("DELETE", f"/pet/{pet_id}")

    def find_pets_by_status(self, status: str) -> requests.Response:
        return self._request("GET", "/pet/findByStatus", params={"status": status})

    def get_inventory(self) -> requests.Response:
        return self._request("GET", "/store/inventory")

    def place_order(self, payload: dict) -> requests.Response:
        return self._request("POST", "/store/order", json=payload)

    def get_order(self, order_id: int) -> requests.Response:
        return self._request("GET", f"/store/order/{order_id}")

    def delete_order(self, order_id: int) -> requests.Response:
        return self._request("DELETE", f"/store/order/{order_id}")

    def create_user(self, payload: dict) -> requests.Response:
        return self._request("POST", "/user", json=payload)

    def get_user(self, username: str) -> requests.Response:
        return self._request("GET", f"/user/{username}")

    def update_user(self, username: str, payload: dict) -> requests.Response:
        return self._request("PUT", f"/user/{username}", json=payload)

    def delete_user(self, username: str) -> requests.Response:
        return self._request("DELETE", f"/user/{username}")

    def login_user(self, username: str, password: str) -> requests.Response:
        return self._request(
            "GET", "/user/login", params={"username": username, "password": password}
        )

    def logout_user(self) -> requests.Response:
        return self._request("GET", "/user/logout")

"""Thin client over Playwright's APIRequestContext for the Restful Booker API."""

from playwright.sync_api import APIRequestContext, APIResponse

from utils.logger import get_logger

log = get_logger(__name__)


class BookingClient:
    def __init__(self, request: APIRequestContext):
        self.request = request
        self.token: str | None = None

    def auth(self, username: str, password: str) -> str:
        resp = self.request.post("/auth", data={"username": username, "password": password})
        assert resp.ok, f"Auth failed: {resp.status}"
        self.token = resp.json().get("token")
        log.info("Got auth token")
        return self.token

    def _auth_headers(self) -> dict:
        return {"Cookie": f"token={self.token}"} if self.token else {}

    def create_booking(self, payload: dict) -> APIResponse:
        log.info("POST /booking")
        return self.request.post("/booking", data=payload)

    def get_booking(self, booking_id: int) -> APIResponse:
        return self.request.get(f"/booking/{booking_id}")

    def update_booking(self, booking_id: int, payload: dict) -> APIResponse:
        return self.request.put(
            f"/booking/{booking_id}", data=payload, headers=self._auth_headers()
        )

    def delete_booking(self, booking_id: int) -> APIResponse:
        return self.request.delete(f"/booking/{booking_id}", headers=self._auth_headers())

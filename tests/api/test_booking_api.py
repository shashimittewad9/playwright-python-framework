"""API tests with Playwright's APIRequestContext: create, read, update and delete a booking."""

import allure
import pytest

from utils.data_loader import load_json

BOOKING = load_json("booking.json")


@pytest.fixture
def booking_id(booking_client):
    resp = booking_client.create_booking(BOOKING)
    assert resp.status == 200
    bid = resp.json()["bookingid"]
    yield bid
    booking_client.delete_booking(bid)


@allure.feature("Booking API")
@pytest.mark.api
@pytest.mark.smoke
def test_create_booking_returns_same_data(booking_client):
    resp = booking_client.create_booking(BOOKING)
    assert resp.status == 200
    body = resp.json()
    assert isinstance(body["bookingid"], int)
    assert body["booking"] == BOOKING


@allure.feature("Booking API")
@pytest.mark.api
@pytest.mark.regression
def test_get_booking_by_id(booking_client, booking_id):
    resp = booking_client.get_booking(booking_id)
    assert resp.status == 200
    assert resp.json()["firstname"] == BOOKING["firstname"]


@allure.feature("Booking API")
@pytest.mark.api
@pytest.mark.regression
def test_update_booking(booking_client, booking_id):
    updated = {**BOOKING, "totalprice": 5200, "additionalneeds": "Late checkout"}
    resp = booking_client.update_booking(booking_id, updated)
    assert resp.status == 200
    assert resp.json()["totalprice"] == 5200


@allure.feature("Booking API")
@pytest.mark.api
@pytest.mark.regression
def test_deleted_booking_is_gone(booking_client):
    bid = booking_client.create_booking(BOOKING).json()["bookingid"]
    assert booking_client.delete_booking(bid).status == 201
    assert booking_client.get_booking(bid).status == 404


@allure.feature("Booking API")
@pytest.mark.api
@pytest.mark.regression
def test_update_without_token_is_rejected(api_request, booking_id):
    resp = api_request.put(f"/booking/{booking_id}", data=BOOKING)
    assert resp.status == 403

"""Contract tests: response bodies must keep the shape the consumers rely on."""

import allure
import pytest

from utils.data_loader import load_json
from utils.schema import assert_matches_schema

BOOKING = load_json("booking.json")


@allure.feature("Booking API contract")
@pytest.mark.api
@pytest.mark.contract
@pytest.mark.regression
def test_create_booking_response_contract(booking_client):
    resp = booking_client.create_booking(BOOKING)
    assert resp.status == 200
    body = resp.json()
    assert_matches_schema(body, "create_booking_response.json")
    assert_matches_schema(body["booking"], "booking.json")
    booking_client.delete_booking(body["bookingid"])


@allure.feature("Booking API contract")
@pytest.mark.api
@pytest.mark.contract
@pytest.mark.regression
def test_get_booking_contract(booking_client):
    bid = booking_client.create_booking(BOOKING).json()["bookingid"]
    try:
        resp = booking_client.get_booking(bid)
        assert resp.status == 200
        assert_matches_schema(resp.json(), "booking.json")
    finally:
        booking_client.delete_booking(bid)


@allure.feature("Booking API contract")
@pytest.mark.api
@pytest.mark.contract
@pytest.mark.regression
def test_booking_id_list_contract(api_request):
    resp = api_request.get("/booking")
    assert resp.status == 200
    assert_matches_schema(resp.json(), "booking_ids.json")

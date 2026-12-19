from app import app
from forecast import card


def test_the_temperatures_are_in_the_card():
    assert card(8, 17, 0).startswith("8° to 17°")


def test_rain_and_no_rain_read_differently():
    assert card(8, 17, 80) != card(8, 17, 0)


def test_the_service_answers_with_a_card():
    answer = app.test_client().get("/card?low=8&high=17&rain=40")
    assert answer.json == {"card": card(8, 17, 40)}

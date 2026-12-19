"""The forecast service: GET /card?low=8&high=17&rain=40"""

from flask import Flask, request

from forecast import card

app = Flask(__name__)


@app.get("/card")
def get_card():
    low, high, rain = (int(request.args[name]) for name in ("low", "high", "rain"))
    return {"card": card(low, high, rain)}

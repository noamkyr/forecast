# forecast

A card with the day's weather: `GET /card?low=8&high=17&rain=40` answers
`{"card": "8° to 17°, take an umbrella"}`. The text is made in `forecast/__init__.py`.

The pipeline, `.github/workflows/card.yml`, checks each pull request and each merge, and publishes the image
`ghcr.io/<account>/forecast`.

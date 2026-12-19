"""The text of the weather card."""

RAINY = 30


def card(low: int, high: int, rain: int) -> str:
    """The day in one line; `rain` is its chance in percent."""
    advice = "take an umbrella" if rain >= RAINY else "a dry day"
    return f"{low}° to {high}°, {advice}"

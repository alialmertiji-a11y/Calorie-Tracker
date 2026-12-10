import csv
from datetime import date


def load_foods() -> list:
    """Read saved foods."""
    try:
        with open("foods.csv", "r") as file:
            return list(csv.DictReader(file))
    except FileNotFoundError:
        return []


def save_foods(foods: list) -> None:
    """Save today's foods."""
    today = str(date.today())
    old = [f for f in load_foods() if f["date"] != today]

    with open("foods.csv", "w", newline="") as file:
        writer = csv.DictWriter(
            file, fieldnames=["date", "food", "calories"]
        )
        writer.writeheader()
        writer.writerows(old + foods)

import random
from datetime import datetime

SYDNEY_SUBURBS = [
    "Newtown",
    "Surry Hills",
    "Manly",
    "Bondi",
    "Balmain",
    "Marrickville",
    "Chippendale",
    "Glebe",
]

CUISINES = [
    "Thai",
    "Italian",
    "Vietnamese",
    "Japanese",
    "Lebanese",
    "Mexican",
    "Greek",
    "Korean",
]


def get_greeting():
    hour = datetime.now().hour
    if hour < 12:
        return "Good morning"
    elif hour < 18:
        return "Good afternoon"
    return "Good evening"


def main():
    greeting = get_greeting()
    suburb = random.choice(SYDNEY_SUBURBS)
    cuisine = random.choice(CUISINES)
    print(f"{greeting}, Calista!")
    print(f"Today's restaurant pick: {cuisine} food somewhere in {suburb}!")


if __name__ == "__main__":
    main()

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
    print(f"{greeting}, Calista!")
    print(f"Today's restaurant pick: somewhere in {suburb}!")


if __name__ == "__main__":
    main()

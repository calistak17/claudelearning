#!/usr/bin/env python3
"""Command-line restaurant wishlist manager."""

import json
import os

DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "restaurant_wishlist.json")


def load_wishlist():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as f:
        return json.load(f)


def save_wishlist(wishlist):
    with open(DATA_FILE, "w") as f:
        json.dump(wishlist, f, indent=2)


def add_restaurant(wishlist):
    name = input("Restaurant name: ").strip()
    if not name:
        print("Name can't be empty.")
        return
    suburb = input("Suburb: ").strip()
    cuisine = input("Cuisine type: ").strip()
    wishlist.append({
        "name": name,
        "suburb": suburb,
        "cuisine": cuisine,
        "tried": False,
        "rating": None,
    })
    save_wishlist(wishlist)
    print(f"Added '{name}' to the wishlist.")


def list_wishlist(wishlist):
    if not wishlist:
        print("Your wishlist is empty.")
        return
    print()
    for i, r in enumerate(wishlist, start=1):
        status = f"tried, {r['rating']}/5 stars" if r["tried"] else "not tried yet"
        print(f"{i}. {r['name']} ({r['suburb']}, {r['cuisine']}) - {status}")
    print()


def mark_tried(wishlist):
    if not wishlist:
        print("Your wishlist is empty.")
        return
    list_wishlist(wishlist)
    choice = input("Enter the number of the restaurant you tried: ").strip()
    if not choice.isdigit() or not (1 <= int(choice) <= len(wishlist)):
        print("Invalid selection.")
        return
    restaurant = wishlist[int(choice) - 1]

    rating_str = input(f"Rating for '{restaurant['name']}' (1-5 stars): ").strip()
    if not rating_str.isdigit() or not (1 <= int(rating_str) <= 5):
        print("Rating must be a whole number from 1 to 5.")
        return

    restaurant["tried"] = True
    restaurant["rating"] = int(rating_str)
    save_wishlist(wishlist)
    print(f"Marked '{restaurant['name']}' as tried with {rating_str}/5 stars.")


def print_menu():
    print("\nRestaurant Wishlist")
    print("1. Add a restaurant")
    print("2. List wishlist")
    print("3. Mark a restaurant as tried")
    print("4. Quit")


def main():
    wishlist = load_wishlist()
    while True:
        print_menu()
        choice = input("Choose an option (1-4): ").strip()
        if choice == "1":
            add_restaurant(wishlist)
        elif choice == "2":
            list_wishlist(wishlist)
        elif choice == "3":
            mark_tried(wishlist)
        elif choice == "4":
            print("Bye!")
            break
        else:
            print("Please choose a number from 1 to 4.")


if __name__ == "__main__":
    main()

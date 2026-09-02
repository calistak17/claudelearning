"""
Lesson 3: Data structures — lists, tuples, dictionaries, sets.

Run this file with:  python3 tutorial/03_data_structures.py
"""

# --- Lists: ordered, changeable collections ---------------------------------
fruits = ["apple", "banana", "cherry"]
print(fruits)
print(fruits[0])       # first item -> "apple"
print(fruits[-1])      # last item -> "cherry"

fruits.append("date")           # add to the end
fruits.remove("banana")         # remove by value
print(fruits)
print(len(fruits))              # how many items

# Slicing: list[start:stop] (stop is excluded)
numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print(numbers[2:5])    # [2, 3, 4]
print(numbers[:3])     # [0, 1, 2]
print(numbers[7:])     # [7, 8, 9]

# Looping over a list.
for fruit in fruits:
    print(f"I like {fruit}")

# List comprehension: a compact way to build a new list from another.
squares = [n * n for n in range(6)]
print(squares)          # [0, 1, 4, 9, 16, 25]
evens = [n for n in range(10) if n % 2 == 0]
print(evens)             # [0, 2, 4, 6, 8]

# --- Tuples: ordered, unchangeable collections ---------------------------
point = (3, 4)
x, y = point   # "unpacking" — assigns 3 to x and 4 to y
print(f"x={x}, y={y}")

# --- Dictionaries: key -> value pairs -------------------------------------
person = {
    "name": "Ada",
    "age": 30,
    "city": "London",
}
print(person["name"])          # access by key
person["age"] = 31             # update a value
person["job"] = "Engineer"     # add a new key
print(person)

for key, value in person.items():
    print(f"{key}: {value}")

print("city" in person)        # True — checks if a key exists

# --- Sets: unordered collections of unique items --------------------------
unique_numbers = {1, 2, 2, 3, 3, 3}
print(unique_numbers)   # {1, 2, 3} — duplicates removed


# ---------------------------------------------------------------------------
# TODO exercises — edit this file, then re-run it to check your output.
# ---------------------------------------------------------------------------

# 1. Create a list `colors` with at least 4 color names. Print the second
#    and third items using slicing.

# 2. Create a dictionary `capitals` mapping at least 3 country names to
#    their capital cities. Loop over it and print
#    "The capital of <country> is <capital>" for each.

# 3. Use a list comprehension to build a list of the cubes (n ** 3) of the
#    numbers 1 through 10.

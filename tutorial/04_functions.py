"""
Lesson 4: Functions — packaging up reusable code.

Run this file with:  python3 tutorial/04_functions.py
"""


# `def` defines a function. Code inside runs only when the function is called.
def greet(name):
    print(f"Hello, {name}!")


greet("Ada")
greet("Grace")

# Functions can return a value with `return`, which the caller can use.
def add(a, b):
    return a + b


result = add(3, 4)
print(result)

# Default argument values: used when the caller doesn't provide that argument.
def greet_with_time(name, time_of_day="day"):
    print(f"Good {time_of_day}, {name}!")


greet_with_time("Ada")
greet_with_time("Ada", "morning")

# Keyword arguments: pass arguments by name for clarity, in any order.
def describe_pet(species, name, age):
    print(f"{name} is a {age}-year-old {species}.")


describe_pet(species="cat", name="Whiskers", age=3)
describe_pet(name="Rex", age=5, species="dog")

# A function can call other functions — this is how programs are built up
# from small, testable pieces.
def square(n):
    return n * n


def sum_of_squares(numbers):
    total = 0
    for n in numbers:
        total += square(n)
    return total


print(sum_of_squares([1, 2, 3, 4]))  # 1 + 4 + 9 + 16 = 30


# ---------------------------------------------------------------------------
# TODO exercises — edit this file, then re-run it to check your output.
# ---------------------------------------------------------------------------

# 1. Write a function `is_even(n)` that returns True if n is even, else
#    False. Call it with a few numbers and print the results.

# 2. Write a function `max_of_three(a, b, c)` that returns the largest of
#    the three arguments (don't use the built-in max()).

# 3. Write a function `count_vowels(text)` that returns how many vowels
#    (a, e, i, o, u) are in the given string. Test it on a sentence.

# Once you're comfortable here, open ../hello.py in the repo root — it's a
# small finished script that uses functions, lists, and f-strings together.

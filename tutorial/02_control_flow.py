"""
Lesson 2: Control flow — making decisions and repeating actions.

Run this file with:  python3 tutorial/02_control_flow.py
"""

# --- if / elif / else -------------------------------------------------------
# Python uses indentation (4 spaces) to mark which code belongs to a block —
# there are no curly braces.
temperature = 22

if temperature > 30:
    print("It's hot!")
elif temperature > 20:
    print("It's warm.")
else:
    print("It's cool.")

# Comparisons: == equal, != not equal, <, >, <=, >=
# Combine conditions with `and`, `or`, `not`.
age = 25
has_ticket = True
if age >= 18 and has_ticket:
    print("You can enter.")

# --- while loops -------------------------------------------------------------
# Repeats as long as the condition is True. Watch out for infinite loops —
# make sure something inside the loop eventually makes the condition False.
count = 0
while count < 5:
    print(f"count is {count}")
    count += 1  # shorthand for count = count + 1

# --- for loops -----------------------------------------------------------
# The most common loop in Python — iterates over a sequence.
for letter in "abc":
    print(letter)

for number in range(5):       # 0, 1, 2, 3, 4
    print(number)

for number in range(2, 10, 2):  # start, stop, step -> 2, 4, 6, 8
    print(number)

# --- break and continue ---------------------------------------------------
for number in range(10):
    if number == 3:
        continue   # skip the rest of this iteration, go to the next
    if number == 6:
        break      # stop the loop entirely
    print(f"number: {number}")


# ---------------------------------------------------------------------------
# TODO exercises — edit this file, then re-run it to check your output.
# ---------------------------------------------------------------------------

# 1. Write a for loop that prints the numbers 1 through 10 (inclusive).

# 2. Write a for loop over range(1, 21) that prints "fizz" if the number is
#    divisible by 3, "buzz" if divisible by 5, "fizzbuzz" if divisible by
#    both, and the number itself otherwise. (Hint: use % to check
#    divisibility, e.g. `number % 3 == 0`.)

# 3. Write a while loop that starts at 100 and keeps halving (using //)
#    until the value is less than 1, printing the value each time.

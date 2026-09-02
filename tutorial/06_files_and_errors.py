"""
Lesson 6: Files and error handling.

Run this file with:  python3 tutorial/06_files_and_errors.py

This lesson writes a small file into tutorial/scratch/ so you can see the
result — that folder is safe to delete/regenerate any time.
"""

import os

scratch_dir = os.path.join(os.path.dirname(__file__), "scratch")
os.makedirs(scratch_dir, exist_ok=True)
notes_path = os.path.join(scratch_dir, "notes.txt")

# --- Writing to a file ------------------------------------------------------
# `with` opens the file and automatically closes it when the block ends —
# always prefer this over calling open()/close() manually.
with open(notes_path, "w") as f:
    f.write("Learning Python is fun!\n")
    f.write("This is line two.\n")

# --- Reading a file ----------------------------------------------------------
with open(notes_path, "r") as f:
    content = f.read()
print(content)

# Reading line by line.
with open(notes_path, "r") as f:
    for line in f:
        print("LINE:", line.strip())

# --- Appending to a file ---------------------------------------------------
with open(notes_path, "a") as f:  # "a" = append, keeps existing content
    f.write("This line was appended.\n")

# --- Error handling with try/except ----------------------------------------
# Without handling, an error (exception) crashes the program. try/except
# lets you catch it and respond instead.
try:
    result = 10 / 0
except ZeroDivisionError:
    print("You can't divide by zero!")

try:
    with open("does_not_exist.txt") as f:
        f.read()
except FileNotFoundError:
    print("That file doesn't exist.")

# You can catch specific error types, and use `else`/`finally`.
def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        print("Cannot divide by zero — returning None.")
        return None
    finally:
        print("safe_divide finished.")


print(safe_divide(10, 2))
print(safe_divide(10, 0))


# ---------------------------------------------------------------------------
# TODO exercises — edit this file, then re-run it to check your output.
# ---------------------------------------------------------------------------

# 1. Write a list of 3 of your favorite books to a file called
#    tutorial/scratch/books.txt, one per line.

# 2. Read tutorial/scratch/books.txt back in and print each book with a
#    number in front of it, e.g. "1. Dune".

# 3. Write a function `safe_int(text)` that tries to convert `text` to an
#    int with int(text), and returns None (printing an error message)
#    if that raises a ValueError. Test it with "42" and "not a number".

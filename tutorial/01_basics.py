"""
Lesson 1: Variables, types, and printing.

Run this file with:  python3 tutorial/01_basics.py
"""

# A variable is a name that points to a value. Python figures out the type
# for you — you don't declare it up front like in some other languages.
name = "Ada"          # str (text)
age = 30               # int (whole number)
height_m = 1.65         # float (decimal number)
is_programmer = True    # bool (True/False)

# print() shows values in the terminal.
print(name)
print(age)

# f-strings (the f before the quote) let you embed variables in text.
print(f"{name} is {age} years old and {height_m}m tall.")

# type() tells you what kind of value something is.
print(type(name))
print(type(age))
print(type(height_m))
print(type(is_programmer))

# Basic arithmetic works as you'd expect.
a = 7
b = 3
print(a + b)   # addition
print(a - b)   # subtraction
print(a * b)   # multiplication
print(a / b)   # division -> always gives a float
print(a // b)  # floor division -> rounds down to an int
print(a % b)   # modulo -> remainder after division
print(a ** b)  # exponent -> a to the power of b

# input() reads a line of text the user types. It always returns a str,
# so convert it with int()/float() if you need a number.
# Uncomment the two lines below and run this file to try it:
# your_name = input("What's your name? ")
# print(f"Hello, {your_name}!")


# ---------------------------------------------------------------------------
# TODO exercises — edit this file, then re-run it to check your output.
# ---------------------------------------------------------------------------

# 1. Create a variable `city` with your city as a string, and print
#    "I live in <city>" using an f-string.

# 2. Create two int variables `x` and `y`, and print the result of
#    x raised to the power of y.

# 3. Uncomment the input() example above, run the file, and type your name
#    when prompted.

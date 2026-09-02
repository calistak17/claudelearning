"""
Lesson 5: Strings — text manipulation.

Run this file with:  python3 tutorial/05_strings.py
"""

message = "Hello, World!"

# Useful string methods.
print(message.lower())         # "hello, world!"
print(message.upper())         # "HELLO, WORLD!"
print(message.replace("World", "Python"))  # "Hello, Python!"
print(message.startswith("Hello"))  # True
print(message.split(", "))     # ["Hello", "World!"]
print(" spaced out  ".strip())  # "spaced out" — removes leading/trailing whitespace

# Strings can be indexed and sliced just like lists.
print(message[0])     # "H"
print(message[-1])    # "!"
print(message[7:12])  # "World"

# Joining a list of strings back into one string.
words = ["Python", "is", "fun"]
sentence = " ".join(words)
print(sentence)  # "Python is fun"

# f-strings support expressions and formatting inside {}.
price = 19.5
print(f"Total: ${price:.2f}")   # "Total: $19.50" — .2f = 2 decimal places
name = "ada"
print(f"Hi {name.title()}!")    # "Hi Ada!" — .title() capitalizes each word

# Multi-line strings use triple quotes.
poem = """Roses are red,
Violets are blue."""
print(poem)

# Checking string length and membership.
print(len(message))         # 13
print("World" in message)   # True


# ---------------------------------------------------------------------------
# TODO exercises — edit this file, then re-run it to check your output.
# ---------------------------------------------------------------------------

# 1. Given `sentence = "the quick brown fox"`, print it with each word
#    capitalized: "The Quick Brown Fox". (Hint: .title() or .split() + join)

# 2. Write code that takes a string `text = "racecar"` and checks whether
#    it's a palindrome (reads the same forwards and backwards). Print True
#    or False. (Hint: compare text to text reversed — text[::-1].)

# 3. Given `full_name = "Ada Lovelace"`, split it into first and last name
#    and print "Last name: Lovelace, First name: Ada".

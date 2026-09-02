"""
Lesson 7: Mini project — a command-line quiz game.

This combines everything from lessons 1-6: variables, control flow, lists/
dicts, functions, strings, and (optionally) file handling.

Run this file with:  python3 tutorial/07_mini_project.py
"""

import random

QUESTIONS = [
    {
        "question": "What keyword defines a function in Python?",
        "options": ["func", "def", "function", "lambda"],
        "answer": "def",
    },
    {
        "question": "What does len([1, 2, 3]) return?",
        "options": ["2", "3", "4", "Error"],
        "answer": "3",
    },
    {
        "question": "Which type is 3.14 in Python?",
        "options": ["int", "float", "str", "bool"],
        "answer": "float",
    },
    {
        "question": "What does 7 % 2 evaluate to?",
        "options": ["3", "3.5", "1", "0"],
        "answer": "1",
    },
]


def ask_question(question_data):
    """Print a question with its options and return True if answered correctly."""
    print(f"\n{question_data['question']}")
    for i, option in enumerate(question_data["options"], start=1):
        print(f"  {i}. {option}")

    choice = input("Your answer (enter the number): ").strip()

    try:
        index = int(choice) - 1
        chosen_option = question_data["options"][index]
    except (ValueError, IndexError):
        print("That wasn't a valid option.")
        return False

    is_correct = chosen_option == question_data["answer"]
    if is_correct:
        print("Correct!")
    else:
        print(f"Nope — the answer was '{question_data['answer']}'.")
    return is_correct


def run_quiz(questions):
    shuffled = questions.copy()
    random.shuffle(shuffled)

    score = 0
    for question_data in shuffled:
        if ask_question(question_data):
            score += 1

    print(f"\nYou got {score} out of {len(questions)} correct.")
    percentage = (score / len(questions)) * 100
    print(f"That's {percentage:.0f}%.")

    if percentage == 100:
        print("Perfect score!")
    elif percentage >= 50:
        print("Nice work.")
    else:
        print("Keep practicing — you'll get there!")


def main():
    print("Welcome to the Python Basics Quiz!")
    run_quiz(QUESTIONS)


if __name__ == "__main__":
    main()


# ---------------------------------------------------------------------------
# TODO exercises — extend this project.
# ---------------------------------------------------------------------------

# 1. Add 3 more questions of your own to the QUESTIONS list.

# 2. Keep track of which questions were answered wrong, and print them all
#    again at the end under a "Questions to review:" heading.

# 3. (Bigger challenge) Write the final score to a file
#    tutorial/scratch/quiz_scores.txt each time the quiz is run, appending
#    a new line each time, so you can track improvement over multiple runs.

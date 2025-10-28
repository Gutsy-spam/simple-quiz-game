# quiz_engine.py
from math_questions import math_questions
from gk_questions import gk_questions
import random

def ask_questions(questions):
    score = 0
    for q, correct in questions:
        answer = input(q + " ").strip()
        # normalize values for numeric comparisons too
        if answer.lower() == correct.lower():
            print("Correct!\n")
            score += 1
        else:
            print(f"Wrong. Correct answer: {correct}\n")
    return score

def run_quiz():
    print("Welcome to the Simple Quiz Game!\n")
    all_questions = list(math_questions) + list(gk_questions)
    random.shuffle(all_questions)

    total = len(all_questions)
    score = ask_questions(all_questions)

    print("Quiz finished!")
    print(f"Your score: {score} / {total}")
    percent = (score / total) * 100
    print(f"Percentage: {percent:.1f}%")

    if percent == 100:
        print("Excellent! 🎉")
    elif percent >= 70:
        print("Great job!")
    elif percent >= 40:
        print("Not bad — keep practicing.")
    else:
        print("Keep practicing!")

if __name__ == "__main__":
    run_quiz()

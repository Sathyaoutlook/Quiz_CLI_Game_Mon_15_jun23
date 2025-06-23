print('11.This is the Quiz Cli Game')

import json

def load_questions(filename="questions.json"):
    try:
        with open(filename, 'r') as file:
            return json.load(file)
    except FileNotFoundError:
        print("Error: 'questions.json' file not found.")
        return []

def run_quiz(questions):
    score = 0
    for i, q in enumerate(questions, 1):
        print(f"\nQ{i}: {q['question']}")
        for opt in q['options']:
            print(f"  - {opt}")
        answer = input("Your answer: ").strip()
        if answer.lower() == q['answer'].lower():
            print("✅ Correct!")
            score += 1
        else:
            print(f"❌ Incorrect. The correct answer was: {q['answer']}")

    print(f"\n🎯 Final Score: {score}/{len(questions)}")

if __name__ == "__main__":
    print("=== Welcome to the CLI Quiz Game ===")
    questions = load_questions()
    if questions:
        run_quiz(questions)


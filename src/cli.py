from src.data_loader import get_categories
from src.quiz_engine import (
    POINTS_NO_HINT,
    calculate_accuracy,
    check_answer,
    get_shuffled_options,
    prepare_questions,
)
from src.storage import load_scores, save_score


def choose_category(categories):
    # Add "All Categories" as the final menu option
    choices = list(categories) + ["All Categories"]

    print("\nPick a category:")
    number = 1
    for name in choices:
        print(f"  {number}. {name}")
        number += 1

    # Keep prompting until the user enters a valid menu number
    while True:
        selection = input("Enter a number: ").strip()
        if selection.isdigit():
            choice_num = int(selection)
            if 1 <= choice_num <= len(choices):
                return choices[choice_num - 1]
        print(f"Please enter a number between 1 and {len(choices)}.")


def ask_question(question, number, total):
    print(f"\nQuestion {number}/{total} - {question['category']}")
    print(question["question"])

    # Shuffle the answer choices so the right answer isn't always in the same slot
    option_map = get_shuffled_options(question["options"])
    for letter, text in option_map.items():
        print(f"  {letter}) {text}")

    used_hint = False

    # Loop until the user enters a valid answer (A, B, C, or D)
    while True:
        choice = input("Answer (A/B/C/D) or H for a hint: ").strip().upper()

        # Reveal the hint once per question and continue waiting for an answer
        if choice == "H":
            if not used_hint:
                print(f"Hint: {question['hint']} (this question is now worth 1 point)")
                used_hint = True
            else:
                print("You've already used the hint for this question.")
            continue

        # Check the chosen letter against the correct answer
        if choice in option_map:
            selected_answer = option_map[choice]
            is_correct, points = check_answer(question, selected_answer, used_hint)

            if is_correct:
                print(f"Correct! +{points} points.")
            else:
                print(f"Wrong. The right answer was {question['answer']}.")
            return is_correct, points

        print("Please type A, B, C, D, or H.")


def show_leaderboard():
    scores = load_scores()

    print("\nTop 5 High Scores")
    print("-" * 20)
    if len(scores) == 0:
        print("No scores saved yet.")
        return

    # Display up to the top 5 saved scores
    rank = 1
    for entry in scores[:5]:
        print(f"{rank}. {entry['name']} - {entry['score']}/{entry['max_score']} ({entry['category']})")
        rank += 1


def play_round(questions):
    # Set up the selected category and shuffled question list
    categories = get_categories(questions)
    category = choose_category(categories)
    quiz_questions = prepare_questions(questions, category)

    score = 0
    correct_count = 0
    total = len(quiz_questions)
    max_score = total * POINTS_NO_HINT

    # Ask each question in turn and track the player's score
    number = 1
    for question in quiz_questions:
        is_correct, points = ask_question(question, number, total)
        if is_correct:
            correct_count += 1
            score += points
        number += 1

    # Display the final summary for the round
    accuracy = calculate_accuracy(correct_count, total)
    print("\nQuiz finished!")
    print(f"Category: {category}")
    print(f"Correct: {correct_count}/{total} ({accuracy}%)")
    print(f"Points: {score}/{max_score}")

    # Save the player's result to the leaderboard
    player_name = input("\nEnter your name to save your score: ")
    save_score(player_name, category, score, max_score)
    print("Score saved.")


def run_quiz(questions):
    print("\nWelcome to the Marvel Quiz")

    # Keep showing the main menu until the user chooses to quit
    while True:
        print("\nMain Menu")
        print("  1. Play Quiz")
        print("  2. View Leaderboard")
        print("  3. Quit")

        choice = input("Select an option (1-3): ").strip()

        if choice == "1":
            play_round(questions)
        elif choice == "2":
            show_leaderboard()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Please enter 1, 2, or 3.")
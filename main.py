from src.cli import run_quiz
from src.data_loader import load_questions


def main():
    # Load the questions first and show an error if the file has a problem
    try:
        questions = load_questions()
        run_quiz(questions)
    except (FileNotFoundError, ValueError) as error:
        print(f"Could not start the quiz: {error}")


# Only run the quiz when this file is executed directly
if __name__ == "__main__":
    main()
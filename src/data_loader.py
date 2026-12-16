import json
from pathlib import Path

# SEtting the path to resources/questions.json from the project root folder, so the app still finds the file no matter which folder I run it from.
PROJECT_ROOT = Path(__file__).parent.parent
DEFAULT_QUESTIONS_PATH = PROJECT_ROOT / "resources" / "questions.json"


# Every question in the JSON file must contain these 5 keys
REQUIRED_FIELDS = ["category", "question", "options", "answer", "hint"]


def load_questions(file_path=DEFAULT_QUESTIONS_PATH):
    path = Path(file_path)


    # Stop early with a clear message if the JSON file is missing
    if not path.exists():
        raise FileNotFoundError(f"Question file not found: {path}")


    # Opening the JSON file and also catching any formatting errors
    try:
        with open(path, "r", encoding="utf-8") as file:
            questions = json.load(file)
    except json.JSONDecodeError:
        raise ValueError(f"Could not read JSON from {path}.")

    if len(questions) == 0:
        raise ValueError("The question file is empty.")


    # Check that every question has all required fields and a valid answer
    question_number = 1
    for item in questions:
        for field in REQUIRED_FIELDS:
            if field not in item:
                raise ValueError(f"Question {question_number} is missing '{field}'.")
        if item["answer"] not in item["options"]:
            raise ValueError(f"Question {question_number}'s answer is not in options.")
        question_number += 1

    return questions


    # Collect each  category name from the loaded questions
def get_categories(questions):
    categories = []
    for q in questions:
        if q["category"] not in categories:
            categories.append(q["category"])
    return sorted(categories)
import random

# Here I am defining the Point values for answering with/without a hint
POINTS_NO_HINT = 2
POINTS_WITH_HINT = 1


def prepare_questions(questions, category):
    # Copy all questions or just the chosen category
    if category == "All Categories":
        selected = list(questions)
    else:
        selected = []
        for q in questions:
            if q["category"] == category:
                selected.append(q)

    # Randomise the question order for each round
    random.shuffle(selected)
    return selected


def get_shuffled_options(options):
    shuffled = list(options)
    random.shuffle(shuffled)

    # Here the 4 shuffled options are mappedto letters A, B, C, D
    option_map = {}
    letters = ["A", "B", "C", "D"]
    for i in range(4):
        option_map[letters[i]] = shuffled[i]
    return option_map


def check_answer(question, selected_answer, used_hint):
    #1 point given if a hint was used, 2 points if without a hint
    if selected_answer == question["answer"]:
        if used_hint:
            points = POINTS_WITH_HINT
        else:
            points = POINTS_NO_HINT
        return True, points

    return False, 0


def calculate_accuracy(correct_count, total_questions):
    # Avoids dividing by zero
    if total_questions == 0:
        return 0.0
    return round((correct_count / total_questions) * 100, 1)
import json
from pathlib import Path

# Store the leaderboard file in main project folder
PROJECT_ROOT = Path(__file__).parent.parent
DEFAULT_SCORES_PATH = PROJECT_ROOT / "scores.json"

def get_score(entry):
    return entry["score"]


def load_scores(file_path=DEFAULT_SCORES_PATH):
    path = Path(file_path)

    # Return an empty list on the first run when scores.json does not exist yet
    if not path.exists():
        return []

    # Return an empty list instead of crashing if the file is corrupted
    try:
        with open(path, "r", encoding="utf-8") as file:
            return json.load(file)
    except json.JSONDecodeError:
        return []


def save_score(player_name, category, score, max_score, file_path=DEFAULT_SCORES_PATH):
    scores = load_scores(file_path)

    # User name is "Anonymous" if the user presses Enter key without typing a name
    name = player_name.strip()
    if name == "":
        name = "Anonymous"

    scores.append({
        "name": name,
        "category": category,
        "score": score,
        "max_score": max_score,
    })

    # Sort from highest score to lowest and keep only the top 10 entries
    scores.sort(key=get_score, reverse=True)
    scores = scores[:10]

    # Updates leaderboard on scores.json
    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(scores, file, indent=2)

    return scores
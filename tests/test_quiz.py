import unittest

from src.data_loader import get_categories, load_questions
from src.quiz_engine import check_answer, prepare_questions


class TestMarvelQuiz(unittest.TestCase):
    
     # Check that questions.json loads all 10 of the questions and both categories
    def test_load_questions(self):
        questions = load_questions()
        self.assertEqual(len(questions), 10)
        self.assertEqual(
            get_categories(questions),
            ["Origins & Identities", "Powers & Abilities"],
        )

    # Check that filtering returns only the 5 questions from one category
    def test_prepare_questions(self):
        questions = load_questions()
        filtered = prepare_questions(questions, "Powers & Abilities")
        self.assertEqual(len(filtered), 5)

    # Checks scoring, 2 points without hint, 1 with hint, 0 if wrong
    def test_check_answer(self):
        sample = {"answer": "Thor"}
        self.assertEqual(check_answer(sample, "Thor", False), (True, 2))
        self.assertEqual(check_answer(sample, "Thor", True), (True, 1))
        self.assertEqual(check_answer(sample, "Hulk", False), (False, 0))


if __name__ == "__main__":
    unittest.main()
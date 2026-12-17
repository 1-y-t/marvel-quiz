# Marvel Quiz
> Are you a true Marvel fan? Let's see how you score!

![Marvel gif](https://media3.giphy.com/media/v1.Y2lkPTc5MGI3NjExcWNsb29hdTZyaWJkYjN4N2hpNWdyNXV4Y2VrbHc3dnd0ZXdoNzdpeSZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/5cZbRBLhW4tc4/giphy.gif)

---

## User Documentation

**Getting the files**
Getting the program ready to run locally.
1. Click the green **Code** button and select **Download Zip**.
2. Extract the ZIP folder to your computer.
(Alternatively, you can clone the repository with Git)

**Starting the program using Terminal/PowerShell**
To start the program please following these steps.
1. Open a terminal inside the main project folder (the folder containing "main.py").
2. Run: **python main.py**

**How to play?**
- **Choose a Category:** First you need to pick one of the two Marvel quiz categories "Origins & Identities" or "Powers & Abilities" (or select "All Categories" to play all 10 questions from both categories.)
- **Answer Questions:** Each question will show four shuffled options labelled 'A', 'B', 'C', and 'D'. Type the letter of your choice then press the Enter key.
- **Hints & Scoring:**
  - If you correctly answer a question without a hint, you score **2 points** for that question.
  - You can type 'H' to reveal a hint (only allowed once per question). Answering correctly after using a hint scores you **1 point**.
  - Wrong answers: Score **0 points**.
- **Saving Your Score:** At the end of the quiz round, you will see the total points you scored and an accuracy percentage. You can enter your name to save your score to the leaderboard and leaving the name blank will saves it as 'Anonymous'.

![Starting Program gif](screenshots/starting%20program.gif)

**Running the unittest**
From the main project folder in a terminal (or the VS Code terminal panel), run: **python -m unittest discover -s tests -v**

---

## Technical Documentation

---

## Requirements
- **Python Version Tested & Used:** 3.13.7

---

## Current Limitations & Future Improvements
- **The User Interface (UI)** Currently the program runs on terminal which does not look very polished or user friendly. A possible update could be to use Streamlit for the GUI.
- **Replayability** I currently have only hardcoded 10 questions so far, with only two categories. Adding more questions and categories or even difficulty levels (Easy/Medium/Hard) would make it more replayable.
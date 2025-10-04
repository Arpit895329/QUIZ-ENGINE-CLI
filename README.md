# Python Quiz Engine

A simple, command-line quiz engine written in Python with state persistence and unique features.

## Features

- **Question Bank from File**: Questions are loaded from an external `questions.txt` file, making it easy to add or modify the quiz content.
- **String Normalization**: User answers are matched case-insensitively, and leading/trailing whitespace is ignored. For example, " paris ", "Paris", and "pArIs" are all accepted as correct.
- **Persistent State**: The quiz saves its state (score, progress, etc.) to `state.txt` after every question. This allows you to stop and resume the quiz at any time.
- **Rotational Shuffle**: Instead of a random shuffle, questions are presented in a rotated order based on the day the quiz is started, providing a different experience each day without true randomness.
- **Consecutive Wrong Answer Limits**:
    - A warning is issued after **3** consecutive incorrect answers.
    - The quiz automatically ends after **5** consecutive incorrect answers.
- **Blank Answer Grace**: You are allowed to skip one question by entering a blank answer without penalty. Any subsequent blank answers are marked as incorrect.

## Project Structure
├── quiz.py           # The main application script
├── questions.txt     # The database of questions
├── state.txt         # Auto-generated file to save quiz progress
└── README            # This file

## How to Use

### Running the Quiz

To start a new quiz or resume an existing one, simply run the `quiz.py` script from your terminal:

```bash
python quiz.py
Of course. Here is the complete project for the Python Quiz Engine, including all required files and explanations.

1. README
This file explains the project, its features, and how to use it.

Markdown

# Python Quiz Engine

A simple, command-line quiz engine written in Python with state persistence and unique features.

## Features

- **Question Bank from File**: Questions are loaded from an external `questions.txt` file, making it easy to add or modify the quiz content.
- **String Normalization**: User answers are matched case-insensitively, and leading/trailing whitespace is ignored. For example, " paris ", "Paris", and "pArIs" are all accepted as correct.
- **Persistent State**: The quiz saves its state (score, progress, etc.) to `state.txt` after every question. This allows you to stop and resume the quiz at any time.
- **Rotational Shuffle**: Instead of a random shuffle, questions are presented in a rotated order based on the day the quiz is started, providing a different experience each day without true randomness.
- **Consecutive Wrong Answer Limits**:
    - A warning is issued after **3** consecutive incorrect answers.
    - The quiz automatically ends after **5** consecutive incorrect answers.
- **Blank Answer Grace**: You are allowed to skip one question by entering a blank answer without penalty. Any subsequent blank answers are marked as incorrect.


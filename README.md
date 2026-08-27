# Quiz
Python-based quiz game with user registration, login authentication, password validation, randomized questions, answer checking, scoring, and mistake tracking.
# Quiz Game 🎯

A simple command-line quiz game built with Python. The project includes user registration and login, password validation, randomized questions, answer checking, scoring, and mistake tracking.

## Features

* User registration and login system
* Password validation using Regular Expressions
* Passwords must:

  * contain at least 6 characters
  * contain at least one uppercase letter
  * contain at least one lowercase letter
  * contain at least one special character (`@`, `!`, `$`)
  * not contain spaces
* Questions, choices, and answers are loaded from separate `.txt` files
* 5 random questions are selected for each quiz
* User answers are validated (`A`, `B`, `C`, or `D`)
* Score calculation
* Incorrect answers are stored and displayed at the end

## Project Structure

```text
QuizGame/
│
├── quiz.py
├── questions.txt
├── choices.txt
├── answers.txt
└── README.md
```

## How It Works

The `QuizGame` class loads the questions, choices, and correct answers from text files when the program starts.

The user is then asked whether they already have an account.

* If the user selects **Yes**, they can log in.
* If the user selects **No**, they can create a new account.

During registration, the password is checked using a regular expression to make sure it meets the required conditions.

After successful login or registration, the quiz starts. Five unique questions are randomly selected from the available questions.

For each question, the user enters one of the following:

```text
A / B / C / D
```

The program checks the answer, calculates the final score, and displays the questions answered incorrectly.

## Technologies Used

* Python
* `random`
* `re`
* `sys`
* File handling

## Running the Project

Make sure Python is installed, then run:

```bash
python quiz.py
```

Make sure `questions.txt`, `choices.txt`, and `answers.txt` are located in the same directory as the Python file.

## Note

This is a practice/learning project created to demonstrate Python fundamentals such as classes, file handling, loops, conditional statements, regular expressions, lists, dictionaries, and exception handling.

# Coding for Beginners – Python Assessment Practical

**Student:** Yusuf  
**Language:** Python 3

This project demonstrates beginner Python concepts:

1. Variables and user input
2. Converting input to an integer using `int()`
3. Arithmetic operations
4. `if/else` conditions
5. Checking even and odd numbers
6. A `for` loop
7. A function
8. A list

## How to run

Install Python 3, open a terminal in this folder, and run:

```bash
python python_practical.py
```

The program asks for a name, age, and whole number, then displays the results.

## Important example: age next year

```python
age = int(input("Enter your age: "))
next_year = age + 1
```

The `int()` function converts the input text into a whole number so that Python can add 1.


## Task 2: Learner Score Manager

The file `learner_score_manager.py` is the three-learner score management assessment. It:

- Collects three learner names and scores.
- Checks that each score is between 0 and 100.
- Stores names and scores in Python lists.
- Uses `get_result(score)` to return Pass or Needs improvement.
- Displays each learner's result and calculates the class average.
- Classifies the class average as Pass or Needs improvement.

Run it with:

```bash
python learner_score_manager.py
```


## Task 3: Debugging and Correction

The file `debugging_and_correction.py` contains the corrected program. It:

- Converts both inputs to integers before adding them.
- Calculates the total of the two numbers.
- Uses `==` to compare the remainder with zero.
- Uses correct indentation and prints whether the total is even or odd.

Run it with:

```bash
python debugging_and_correction.py
```


## Task 4: Vibe Coding — Task Reminder Application

**AI coding tool used:** ChatGPT (GPT-6)

### Original prompt

"Create a beginner-friendly Python Task Reminder application. Ask the user how many tasks they want to enter and require at least three. Store the tasks in a Python list and use a loop to display them in a numbered list. Include comments and explain the main parts of the program."

### Review and explanation

The program uses a list named `tasks` to store the task descriptions. A `for` loop collects the tasks and another loop, using `enumerate()`, displays each task with its number. The program is written with beginner-friendly comments.

### Improvement made

I added input validation. The program does not accept fewer than three tasks, non-numeric task counts, or blank task descriptions. It asks the user to enter valid information again.

### Test cases and observed results

**Test 1 — three tasks**

Inputs:
- Number of tasks: 3
- Study Python
- Complete assignment
- Practice GitHub

Observed result: The program displayed:
1. Study Python
2. Complete assignment
3. Practice GitHub

It then confirmed that there were 3 tasks to remember.

**Test 2 — four tasks**

Inputs:
- Number of tasks: 4
- Buy groceries
- Attend class
- Read notes
- Submit project

Observed result: The program displayed:
1. Buy groceries
2. Attend class
3. Read notes
4. Submit project

It then confirmed that there were 4 tasks to remember.

Both test runs completed successfully.

### How to run

```bash
python task_reminder.py
```

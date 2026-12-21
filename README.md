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

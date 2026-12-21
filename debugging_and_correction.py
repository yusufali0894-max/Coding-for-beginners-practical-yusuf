# Task 3: Debugging and Correction
# Add two numbers and check whether the total is even or odd.

# Convert both user inputs into integers
first_number = int(input("Enter first number: "))
second_number = int(input("Enter second number: "))

# Calculate the total
total = first_number + second_number

# Check whether the total is even or odd
if total % 2 == 0:
    print("The total is even")
else:
    print("The total is odd")

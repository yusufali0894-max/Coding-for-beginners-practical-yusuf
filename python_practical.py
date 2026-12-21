# Python Assessment Practical
# Author: Yusuf

print("WELCOME TO PYTHON PRACTICAL")

# 1. Variables and user input
name = input("Enter your name: ")
age = int(input("Enter your age: "))

# 2. Arithmetic and output
next_year = age + 1
print("\nHello,", name)
print("Your age next year will be", next_year)

# 3. Conditional statements
if age >= 18:
    print("You are an adult.")
else:
    print("You are under 18.")

# 4. Check whether a number is even or odd
number = int(input("\nEnter a whole number: "))
if number % 2 == 0:
    print(number, "is an even number.")
else:
    print(number, "is an odd number.")

# 5. For loop
print("\nCounting from 1 to 5:")
for count in range(1, 6):
    print(count)

# 6. Function
def add_numbers(first, second):
    return first + second

print("\n10 + 5 =", add_numbers(10, 5))

# 7. List
subjects = ["Python", "Git", "GitHub"]
print("\nSubjects learned:")
for subject in subjects:
    print("-", subject)

print("\nPractical completed successfully!")

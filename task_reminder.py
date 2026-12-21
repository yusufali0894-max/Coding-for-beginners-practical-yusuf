# Task 4: Task Reminder Application
# AI coding assistant used during development: ChatGPT

# Ask how many tasks the user wants to enter.
while True:
    try:
        task_count = int(input("How many tasks would you like to add? (Enter 3 or more): "))
        if task_count >= 3:
            break
        print("Please enter at least 3 tasks.")
    except ValueError:
        print("Please enter a whole number.")

# Store tasks in a list.
tasks = []

# Collect each task, rejecting blank entries.
for number in range(1, task_count + 1):
    while True:
        task = input(f"Enter task {number}: ").strip()
        if task:
            tasks.append(task)
            break
        print("Task cannot be empty. Please try again.")

# Display the tasks in a numbered list.
print("\nYOUR TASK REMINDER LIST")
print("-----------------------")
for number, task in enumerate(tasks, start=1):
    print(f"{number}. {task}")

print("\nYou have", len(tasks), "tasks to remember.")

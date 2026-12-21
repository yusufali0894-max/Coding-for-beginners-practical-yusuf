# Learner Score Manager
# Coding & Building - Beginner Assessment

# Store learner names and scores in lists
learner_names = []
learner_scores = []

# Collect details for three learners
for learner_number in range(1, 4):
    name = input(f"Enter the name of learner {learner_number}: ")

    while True:
        try:
            score = float(input(f"Enter {name}'s score (0-100): "))
            if 0 <= score <= 100:
                break
            print("Invalid score. Please enter a score from 0 to 100.")
        except ValueError:
            print("Please enter a valid number.")

    learner_names.append(name)
    learner_scores.append(score)


# Return the result for an individual score
def get_result(score):
    if score >= 50:
        return "Pass"
    return "Needs improvement"


# Display each learner's name, score, and result
print("\nLEARNER RESULTS")
print("-" * 45)

for index in range(3):
    print(
        f"{learner_names[index]:<20} "
        f"{learner_scores[index]:>6.1f}  "
        f"{get_result(learner_scores[index])}"
    )

# Calculate and display the class average
class_average = sum(learner_scores) / len(learner_scores)

print("-" * 45)
print(f"Class average: {class_average:.1f}")

# Classify the class average
if class_average >= 50:
    print("Class average result: Pass")
else:
    print("Class average result: Needs improvement")

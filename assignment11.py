# Store (lower_limit, upper_limit, grade, grade_point)
grade_data = [
    (80, 100, "O", 10),
    (70, 80, "A+", 9),
    (60, 70, "A", 8),
    (55, 60, "B+", 7),
    (50, 55, "B", 6),
    (40, 50, "C", 5),
    (0, 40, "D", 0)
]

# Function to get grade and grade point
def get_result(marks):
    for low, high, grade, point in grade_data:
        if low <= marks < high or (marks == 100 and high == 100):
            return grade, point
    return "Invalid", None

# Accept marks from user
marks = float(input("Enter student marks: "))

grade, point = get_result(marks)

print(f"Marks: {marks}")
print(f"Grade: {grade}")
print(f"Grade Point: {point}")
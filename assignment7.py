"""
Docstring for assignment7

Write a Python Program to read marks of n students obtained by a student in 3 different subjects.
Your program should calculate average of marks obtained by each student and display the grade. 
The student gets a grade as per the following rules:
   Average          Grade
   90-100             A
   80-89              B
   70-79              C
   60-69              D
   0-59               F
Note: you can use list of list to store marks of each student
"""

# Program implementation
n = int(input("Enter number of students: "))

students_marks = []

for i in range(n):
    marks_input = input(f"Enter 3 marks for student {i+1} (separated by space): ")
    marks = list(map(int, marks_input.split()))
    students_marks.append(marks)

for i in range(len(students_marks)):
    marks = students_marks[i]
    avg = sum(marks) / 3
    if avg >= 90:
        grade = 'A'
    elif avg >= 80:
        grade = 'B'
    elif avg >= 70:
        grade = 'C'
    elif avg >= 60:
        grade = 'D'
    else:
        grade = 'F'
    print(f"Student {i+1}: Average = {avg:.2f}, Grade = {grade}")



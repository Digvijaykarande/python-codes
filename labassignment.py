students = []
roll_numbers = set()
student_marks = {}

def add_student():
    roll = int(input("Enter the roll number: "))
    
    if roll in roll_numbers:
        print("Roll number already exists")
        return 
    
    name = input("Enter the Student Name: ")
    
    marks = list(map(int, input("Enter marks separated with spaces: ").split()))
    
    for m in marks:
        if m < 0 or m > 100:
            print("Marks should between 0 and 100")
            return 
    
    subjects = set(input("Enter subjects separated with space: ").split())
    
    student = (roll, name, marks, subjects)   
    
    students.append(student)
    roll_numbers.add(roll)
    
    print("Student Added Successfully")

def display():
    if not students:
        print("No students available")
        return

    print("\nStudent Records:")
    for s in students:
        print("Roll:", s[0], "Name:", s[1], "Marks:", s[2], "Subjects:", s[3])

def showStudents():
    print("\nAverage Marks:")
    for s in students:
        avg = sum(s[2]) / len(s[2])
        student_marks[s[0]] = avg
    print(student_marks)

def findTopper():
    if not students:
        print("No students")
        return

    topper = None
    highest_avg = -1

    for s in students:
        avg = sum(s[2]) / len(s[2])
        if avg > highest_avg:
            highest_avg = avg
            topper = s

    print("\nTopper is:", topper[1],"with roll number:", topper[0],"and avg:", highest_avg)

def findStudent():
    roll = int(input("Enter roll number to search: "))
    
    for s in students:
        if roll == s[0]:
            print("\nStudent Found:", s)
            return
    
    print("Student not found")

def update_marks():
    roll = int(input("Enter roll number to update: "))

    for i in range(len(students)):
        if students[i][0] == roll:
            new_marks = list(map(int, input("Enter new marks: ").split()))

            for m in new_marks:
                if m < 0 or m > 100:
                    print("Invalid marks!")
                    return

            temp = list(students[i])
            temp[2] = new_marks
            students[i] = tuple(temp)

            print("Marks updated successfully!")
            return

    print("Student not found.")


"""
add_student()
display()
findTopper()
findStudent()
update_marks()
display()
"""

while True:
    print("\n===== MENU =====")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Show Averages")
    print("4. Find Topper")
    print("5. Search Student")
    print("6. Update Marks")
    print("7. Exit")

    choice = int(input("Enter your choice: "))

    match choice:
        case 1:
            add_student()
        case 2:
            display()
        case 3:
            showStudents()
        case 4:
            findTopper()
        case 5:
            findStudent()
        case 6:
            update_marks()
        case 7:
            print("Exiting")
            break
        case _:
            print("seleect correct choice")
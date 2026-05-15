grade_dict = {'A': 10, 'AB': 9, 'B': 8, 'BC': 7, 'C': 6, 'CD': 5, 'D': 4}
students = {}

file=open("marksdata.txt")
for line in file:
        
        
        data = line.strip().split("~")
        
        roll = data[0]
        name = data[1]
        subject = data[2]
        grade = data[3]

        points = grade_dict[grade]

        if name in students:
            students[name][0] += points   
            students[name][1] += 1        
        else:
            students[name] = [points, 1]

for name, value in students.items():
    total_points = value[0]
    subject_count = value[1]
    average = total_points / subject_count
    print(name, "=" ,average)
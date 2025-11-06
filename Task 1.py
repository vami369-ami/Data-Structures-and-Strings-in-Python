# Task 1: Create a Dictionary of Student Marks

Student_marks = {"Nitesh":78, "Pritul":94, "Niraj":76, "Amit":98, "Ankit":91}

name = input("Enter your name: ")

if name in Student_marks:
    print(f"Hello {name} you got : {Student_marks[name]} marks")
else:
    print("Your name is not in the list")
number = int(input("How many students? "))

with open("students.txt", "w") as file:
    for i in range(number):
        name = input("Enter student name: ")
        age = input("Enter student age: ")
        course = input("Enter student course: ")
        file.write("Student Name: " + name + "\n")
        file.write("Student Age: " + age + "\n")
        file.write("Student Course: " + course + "\n")
with open("students.txt", "r") as file:
    print(file.read())
search_name = input("Enter student name to search: ")
found = False
with open("students.txt", "r") as file:
    lines = file.readlines()

for i in range(len(lines)):
    if lines[i].strip() == "Student Name: " + search_name:
        print("Student found!")
        # Display the three lines using indexes
        print("Student Name: " + lines[i].strip().split(": ")[1])
        print("Student Age: " + lines[i + 1].strip().split(": ")[1])
        print("Student Course: " + lines[i + 2].strip().split(": ")[1])
        found = True
        break

if not found:
    print("Student not found!")
    
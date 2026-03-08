import json

file_name = "students.json"

# Load existing students if file exists
try:
    with open(file_name, "r") as file:
        students = json.load(file)
except:
    students = {}

while True:
    print("\nStudent Grade Manager")
    print("1. Add Student")
    print("2. Add Grade")
    print("3. View Students")
    print("4. Calculate Average")
    print("5. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        name = input("Enter student name: ")
        students[name] = []
        print("Student added!")

    elif choice == "2":
        name = input("Enter student name: ")
        if name in students:
            grade = float(input("Enter grade: "))
            students[name].append(grade)
            print("Grade added!")
        else:
            print("Student not found.")

    elif choice == "3":
        for name, grades in students.items():
            print(name, grades)

    elif choice == "4":
        name = input("Enter student name: ")
        if name in students:
            grades = students[name]
            if grades:
                avg = sum(grades) / len(grades)
                print("Average:", avg)
            else:
                print("No grades yet.")
        else:
            print("Student not found.")

    elif choice == "5":
        # Save data before exiting
        with open(file_name, "w") as file:
            json.dump(students, file)

        print("Data saved. Exiting program.")
        break

    else:
        print("Invalid option.")
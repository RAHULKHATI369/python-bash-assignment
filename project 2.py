"""score = int(input("Enter your score: "))

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
elif score >= 60:
    grade = "D"
else:
    grade = "F"

print("Your grade is:", grade)"""
"""students = {}  # empty dictionary

while True:
    print("\nOptions: 1-Add  2-Update  3-View All  4-Exit")
    choice = input("Enter choice: ")

    if choice == '1':  # Add
        name = input("Enter student name: ")
        grade = input("Enter grade: ")
        students[name] = grade
        print(f"Added {name} with grade {grade}")

    elif choice == '2':  # Update
        name = input("Enter student name to update: ")
        if name in students:
            grade = input("Enter new grade: ")
            students[name] = grade
            print(f"Updated {name} to grade {grade}")
        else:
            print("Student not found.")

    elif choice == '3':  # Print all
        for name, grade in students.items():
            print(name, ":", grade)

    elif choice == '4':  # Exit
        break

    else:
        print("Invalid choice.")
"""
"""# Create a text file and write content
with open("text.file", "w") as f:
    f.write("Hello! This is a sample text file.\n")
    f.write("This is another line.\n")
print("File written successfully.")
"""
# Read and display the file content
with open("text.file", "r") as f:
    content = f.read()
print("File content:")
print(content)

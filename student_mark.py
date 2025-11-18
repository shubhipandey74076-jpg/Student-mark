# Student Marks System Using List, String and Loop

students = []   # Empty list to store student records

print("===== Student Marks System =====")

while True:
    name = input("Enter student name: ")     # String input
    marks = []                               # List to store marks of each subject

    # Taking marks of 5 subjects
    print("Enter marks of 5 subjects:")
    for i in range(1, 6):
        mark = int(input(f"Subject {i}: "))
        marks.append(mark)                   # Adding marks to list

    total = sum(marks)                       # Total marks
    average = total / len(marks)             # Average marks

    # Storing student record
    student_record = {
        "name": name,
        "marks": marks,
        "total": total,
        "average": average
    }

    students.append(student_record)          # Adding to main list

    # Asking to continue
    choice = input("Add another student? (yes/no): ")
    if choice.lower() != "yes":
        break

print("\n===== All Students Result =====\n")

# Displaying all student data
for student in students:
    print(f"Name: {student['name']}")
    print(f"Marks: {student['marks']}")
    print(f"Total Marks: {student['total']}")
    print(f"Average Marks: {student['average']:.2f}")
    print("----------------------------------")
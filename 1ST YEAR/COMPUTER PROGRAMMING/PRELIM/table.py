# Initialize an empty list to store student records
students = []

# Loop to collect data for 10 students
for i in range(10):
    print(f"\nStudent {i+1}")
    name = input("Enter student name: ")
    gender = input("Enter gender: ")
    course = input("Enter course: ")
    
    # Append the student record as a dictionary
    students.append({
        "Name": name,
        "Gender": gender,
        "Course": course
    })

# Display the table header
print("\nTable:")
print(f"{'Name':<25} {'Gender':<10} {'Course':<25}")
print("-" * 60)

# Display each student record
for student in students:
    print(f"{student['Name']:<25} {student['Gender']:<10} {student['Course']:<25}")
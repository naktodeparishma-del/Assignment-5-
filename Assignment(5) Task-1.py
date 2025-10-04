# Task 1: Create a Dictionary of Student Marks

def student_marks_dictionary():
    # Create a dictionary of student names and marks
    student_marks = {
        "Alice": 85,
        "Bob": 92,
        "Charlie": 78,
        "David": 88,
        "Eva": 95,
        "Frank": 79
    }

    # Ask user to input a student's name
    student_name = input("Enter the student name: ")

    # Retrieve and display marks, or show error message
    if student_name in student_marks:
        print(f"{student_name} = {student_marks[student_name]}")
    else:
        print("Student not found.")


# Run the function
if __name__ == "__main__":
    student_marks_dictionary()
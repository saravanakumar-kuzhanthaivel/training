'''
Grade Manager: This program manages student grades. 
It allows you to add students, their grades, and calculate their average scores. 
It also finds the highest and the lowest marks.
'''
    
# Initialize an empty list to store student information
students = []

def get_student_data():
    """
    Prompts the user to input student names and marks, and adds them to the students list.
    The user can type 'done' to finish entering data.
    """
    while True:
        name = input("Enter student name: ").strip()
        marks = float(input("Enter the mark: "))
        if not name or marks < 0 or marks > 100:
            print("Invalid input. Please enter a valid name and mark.")
            continue
        else:
            add_student(name, marks)
            return

def add_student(name, marks):
    """
    Adds a student and their mark to the students list.
    
    Parameters:
    name (str): The name of the student.
    marks (float): Mark for the student.
    """
    student = {
        'name': name,
        'marks': marks
    }
    students.append(student)

def get_grade(marks):
    """
    Determines the grade based on the mark.
    
    Parameters:
    marks (float): The marks to evaluate.
    
    Returns:
    str: The grade corresponding to the mark.
    """
    if marks >= 90:
        return 'A'
    elif marks >= 80:
        return 'B'
    elif marks >= 70:
        return 'C'
    elif marks >= 60:
        return 'D'
    else:
        return 'E'

def show_results(students):
    """
    Displays the results of all students, including their names, marks, and grades.
    Also calculates and displays the average, highest, and lowest marks.
    
    Parameters:
    students (list): List of student dictionaries containing names and marks.
    """
    student_marks = []
    print("Student Results:")
    print(f"{'Name':<20}  {'Marks':^6}  {'Grade':^6}")
    for student in students:
        name = student['name']
        marks = student['marks']
        grade = get_grade(marks)
        print(f"{name:<20}  {marks:^6}  {grade:^6}")

        student_marks.append(marks)
    
    # Calculate average, highest, and lowest marks
    if student_marks:
        average = sum(student_marks) / len(student_marks)
        highest = max(student_marks)
        lowest = min(student_marks)
        print(
        f"Average: {average:.2f}\t "
        f"Highest: {highest:.2f}\t "
        f"Lowest: {lowest:.2f}"
        )

def main():
    """
    Main function to run the Grade Manager program.
    Provides a menu for the user to add students, show results, or exit.
    """
    while True:
        print("\nGrade Manager Menu:")
        print("1. Add Student")
        print("2. Show Results")
        print("3. Exit")

        try:
            choice = input("Enter your choice (1-3): ")

            if choice == '1':
                get_student_data()
            elif choice == '2':
                if not students:
                    print("No student data available. Please add students first.")
                    continue
                show_results(students)
            elif choice == '3':
                if students:
                    show_results(students)
                print("Exiting the program.")
                break
            else:
                print("Invalid choice. Please select a valid option.")
        except ValueError:
            print("Invalid input. Please enter a number.")

if __name__ == "__main__":
    main()
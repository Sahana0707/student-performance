# student_system.py
# Student Performance Analysis System using pure Python

# Step 1: Define Student Class
class Student:
    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks  # dictionary of subject: marks
        self.total = sum(marks.values())
        self.average = self.total / len(marks)
        self.grade = self.calculate_grade()

    def calculate_grade(self):
        if self.average >= 90:
            return 'A+'
        elif self.average >= 80:
            return 'A'
        elif self.average >= 70:
            return 'B+'
        elif self.average >= 60:
            return 'B'
        elif self.average >= 50:
            return 'C'
        else:
            return 'F'

    def display(self):
        print(f"\nName: {self.name}")
        print(f"Roll No: {self.roll_no}")
        print("Marks:")
        for subject, mark in self.marks.items():
            print(f"  {subject}: {mark}")
        print(f"Total: {self.total}")
        print(f"Average: {self.average:.2f}")
        print(f"Grade: {self.grade}")
        print("-" * 30)


# Step 2: Store all students in a list
students = []


# Step 3: Function to add a student
def add_student():
    name = input("Enter student name: ")
    roll_no = input("Enter roll number: ")
    num_subjects = int(input("Enter number of subjects: "))
    marks = {}
    for _ in range(num_subjects):
        subject = input("Enter subject name: ")
        mark = float(input(f"Enter marks for {subject}: "))
        marks[subject] = mark
    student = Student(name, roll_no, marks)
    students.append(student)
    print(f"\nStudent {name} added successfully!\n")


# Step 4: Display all students
def display_all_students():
    if not students:
        print("\nNo student records available.")
        return
    print("\n--- All Students ---")
    for student in students:
        student.display()


# Step 5: Search a student by roll number
def search_student():
    roll_no = input("Enter roll number to search: ")
    for student in students:
        if student.roll_no == roll_no:
            print("\n--- Student Found ---")
            student.display()
            return
    print("\nStudent not found.")


# Step 6: Update marks for a student
def update_marks():
    roll_no = input("Enter roll number to update marks: ")
    for student in students:
        if student.roll_no == roll_no:
            print(f"\nUpdating marks for {student.name}:")
            for subject in student.marks:
                new_mark = float(input(f"Enter new marks for {subject} (current: {student.marks[subject]}): "))
                student.marks[subject] = new_mark
            student.total = sum(student.marks.values())
            student.average = student.total / len(student.marks)
            student.grade = student.calculate_grade()
            print("\nMarks updated successfully!\n")
            return
    print("\nStudent not found.")


# Step 7: Class performance analysis
def class_analysis():
    if not students:
        print("\nNo student records available.")
        return
    total_avg = sum(student.average for student in students) / len(students)
    top_student = max(students, key=lambda s: s.total)
    print(f"\nClass Average: {total_avg:.2f}")
    print("\nTop Performer:")
    top_student.display()


# Step 8: Main menu
def main_menu():
    while True:
        print("\n--- Student Performance Analysis System ---")
        print("1. Add Student")
        print("2. Display All Students")
        print("3. Search Student by Roll No")
        print("4. Update Marks")
        print("5. Class Analysis")
        print("6. Exit")
        choice = input("Enter your choice: ")

        if choice == '1':
            add_student()
        elif choice == '2':
            display_all_students()
        elif choice == '3':
            search_student()
        elif choice == '4':
            update_marks()
        elif choice == '5':
            class_analysis()
        elif choice == '6':
            print("\nExiting system. Goodbye!")
            break
        else:
            print("\nInvalid choice. Try again.")


# Step 9: Run the program
if __name__ == "__main__":
    main_menu()

import json
from pathlib import Path


FILE = Path("students.json")


class Student:
    def __init__(self, student_id, name, marks):
        self.student_id = student_id
        self.name = name
        self.marks = marks

    def to_dict(self):
        return {
            "student_id": self.student_id,
            "name": self.name,
            "marks": self.marks
        }


class StudentManager:
    def __init__(self):
        self.students = self.load_students()

    def load_students(self):
        if FILE.exists():
            try:
                with open(FILE, "r", encoding="utf-8") as file:
                    data = json.load(file)
                    return [
                        Student(
                            item["student_id"],
                            item["name"],
                            item["marks"]
                        )
                        for item in data
                    ]
            except (json.JSONDecodeError, OSError, KeyError, TypeError):
                print("Could not load student records.")
        return []

    def save_students(self):
        data = [student.to_dict() for student in self.students]

        with open(FILE, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

    def add_student(self):
        student_id = input("Enter student ID: ").strip()

        if not student_id:
            print("Student ID cannot be empty.")
            return

        if any(s.student_id == student_id for s in self.students):
            print("A student with this ID already exists.")
            return

        name = input("Enter student name: ").strip()

        if not name:
            print("Student name cannot be empty.")
            return

        try:
            marks = float(input("Enter marks (0-100): "))
            if not 0 <= marks <= 100:
                print("Marks must be between 0 and 100.")
                return
        except ValueError:
            print("Please enter valid numeric marks.")
            return

        self.students.append(Student(student_id, name, marks))
        self.save_students()
        print("Student added successfully!")

    def view_students(self):
        if not self.students:
            print("No student records found.")
            return

        print("\n--- Student Records ---")
        for student in self.students:
            print(
                f"ID: {student.student_id} | "
                f"Name: {student.name} | "
                f"Marks: {student.marks:g}"
            )

    def search_student(self):
        student_id = input("Enter student ID to search: ").strip()

        for student in self.students:
            if student.student_id == student_id:
                print(
                    f"ID: {student.student_id} | "
                    f"Name: {student.name} | "
                    f"Marks: {student.marks:g}"
                )
                return

        print("Student not found.")

    def update_student(self):
        student_id = input("Enter student ID to update: ").strip()

        for student in self.students:
            if student.student_id == student_id:
                name = input(
                    "Enter new name (press Enter to keep current): "
                ).strip()

                marks_input = input(
                    "Enter new marks (press Enter to keep current): "
                ).strip()

                if name:
                    student.name = name

                if marks_input:
                    try:
                        marks = float(marks_input)
                        if not 0 <= marks <= 100:
                            print("Marks must be between 0 and 100.")
                            return
                        student.marks = marks
                    except ValueError:
                        print("Please enter valid numeric marks.")
                        return

                self.save_students()
                print("Student updated successfully!")
                return

        print("Student not found.")

    def delete_student(self):
        student_id = input("Enter student ID to delete: ").strip()

        for student in self.students:
            if student.student_id == student_id:
                self.students.remove(student)
                self.save_students()
                print("Student deleted successfully!")
                return

        print("Student not found.")

    def run(self):
        while True:
            print("""
===== STUDENT MANAGEMENT SYSTEM =====
1. Add student
2. View all students
3. Search student
4. Update student
5. Delete student
6. Exit
=====================================
""")

            choice = input("Choose an option (1-6): ").strip()

            if choice == "1":
                self.add_student()
            elif choice == "2":
                self.view_students()
            elif choice == "3":
                self.search_student()
            elif choice == "4":
                self.update_student()
            elif choice == "5":
                self.delete_student()
            elif choice == "6":
                print("Student records saved. Goodbye!")
                break
            else:
                print("Invalid choice. Please select 1-6.")


if __name__ == "__main__":
    manager = StudentManager()
    manager.run()

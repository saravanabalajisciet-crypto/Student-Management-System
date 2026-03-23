import json
import os


# =========================
# Base Student Class
# =========================
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def calculate_average(self):
        return sum(self.marks) / len(self.marks)

    def calculate_grade(self):
        avg = self.calculate_average()

        if avg >= 90:
            return "A"
        elif avg >= 75:
            return "B"
        elif avg >= 60:
            return "C"
        else:
            return "D"

    def to_dict(self):
        return {
            "type": self.__class__.__name__,
            "name": self.name,
            "marks": self.marks
        }


# =========================
# Inheritance Classes
# =========================
class RegularStudent(Student):
    pass


class SportsStudent(Student):
    def calculate_average(self):
        bonus = 5
        avg = super().calculate_average()
        return min(avg + bonus, 100)


# =========================
# Student Manager
# =========================
class StudentManager:
    FILE_NAME = "students.json"

    def __init__(self):
        self.students = []
        self.load_from_file()

    def add_student(self, student):
        self.students.append(student)
        self.save_to_file()
        print("Student added successfully!\n")

    def remove_student(self, name):
        original_count = len(self.students)
        self.students = [s for s in self.students if s.name.lower() != name.lower()]
        self.save_to_file()

        if len(self.students) < original_count:
            print("Student removed successfully!\n")
        else:
            print("Student not found.\n")

    def search_student(self, name):
        for s in self.students:
            if s.name.lower() == name.lower():
                print("\nName   :", s.name)
                print("Marks  :", s.marks)
                print("Average:", round(s.calculate_average(), 2))
                print("Grade  :", s.calculate_grade())
                print("-" * 30)
                return
        print("Student not found.\n")

    def rank_students(self):
        if not self.students:
            print("No students available.\n")
            return

        ranked = sorted(self.students,
                        key=lambda s: s.calculate_average(),
                        reverse=True)

        print("\n===== Student Ranking =====")
        for i, s in enumerate(ranked, start=1):
            print(f"{i}. {s.name} - Avg: {round(s.calculate_average(),2)} - Grade: {s.calculate_grade()}")
        print("-" * 30)

    def list_students(self):
        if not self.students:
            print("No students found.\n")
            return

        for s in self.students:
            print("\nName   :", s.name)
            print("Marks  :", s.marks)
            print("Average:", round(s.calculate_average(), 2))
            print("Grade  :", s.calculate_grade())
            print("-" * 30)

    def save_to_file(self):
        with open(self.FILE_NAME, "w") as file:
            json.dump([s.to_dict() for s in self.students], file, indent=4)

    def load_from_file(self):
        if os.path.exists(self.FILE_NAME):
            try:
                with open(self.FILE_NAME, "r") as file:
                    data = json.load(file)
                    for item in data:
                        if item["type"] == "SportsStudent":
                            student = SportsStudent(item["name"], item["marks"])
                        else:
                            student = RegularStudent(item["name"], item["marks"])
                        self.students.append(student)
            except json.JSONDecodeError:
                self.students = []


# =========================
# CLI MENU
# =========================
def main():
    manager = StudentManager()

    while True:
        print("\n===== Student Management System =====")
        print("1. Add Student")
        print("2. Remove Student")
        print("3. List Students")
        print("4. Search Student")
        print("5. Rank Students")
        print("6. Exit")

        choice = input("Choose an option: ")

        # =========================
        # ADD STUDENT WITH VALIDATION
        # =========================
        if choice == "1":
            name = input("Enter student name: ").strip()

            if not name:
                print("Name cannot be empty.\n")
                continue

            # Duplicate check
            if any(s.name.lower() == name.lower() for s in manager.students):
                print("Student already exists!\n")
                continue

            try:
                marks_input = input("Enter marks separated by space: ").strip()
                marks = list(map(int, marks_input.split()))

                if not marks:
                    print("Marks cannot be empty.\n")
                    continue

                if any(m < 0 or m > 100 for m in marks):
                    print("Marks must be between 0 and 100.\n")
                    continue

            except ValueError:
                print("Invalid input! Enter numbers only.\n")
                continue

            stype = input("Type (regular/sports): ").strip().lower()

            if stype == "sports":
                student = SportsStudent(name, marks)
            else:
                student = RegularStudent(name, marks)

            manager.add_student(student)

        elif choice == "2":
            name = input("Enter name to remove: ")
            manager.remove_student(name)

        elif choice == "3":
            manager.list_students()

        elif choice == "4":
            name = input("Enter student name to search: ")
            manager.search_student(name)

        elif choice == "5":
            manager.rank_students()

        elif choice == "6":
            print("Exiting program...")
            break

        else:
            print("Invalid choice. Try again.\n")


if __name__ == "__main__":
    main()

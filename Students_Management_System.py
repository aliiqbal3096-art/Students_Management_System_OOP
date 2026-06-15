import json


class Student:
    def __init__(self, name, age, marks):
        self.name = name
        self.age = age
        self.marks = marks

    def to_dict(self):
        return {
            "name": self.name,
            "age": self.age,
            "marks": self.marks
        }

    @staticmethod
    def from_dict(data):
        return Student(data["name"], data["age"], data["marks"])

    def show(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Marks: {self.marks}")


class StudentsManager:
    def __init__(self):
        self.students = []
        self.load_data()

    # Load data from file
    def load_data(self):
        try:
            with open("students.json", "r") as file:
                data = json.load(file)
                self.students = [Student.from_dict(s) for s in data]
        except FileNotFoundError:
            self.students = []

    # Save data to file
    def save_data(self):
        with open("students.json", "w") as file:
            json.dump([s.to_dict() for s in self.students], file, indent=4)

    # Add student
    def add_student(self, student):
        self.students.append(student)
        self.save_data()
        print("Student added successfully!")

    # Show all students
    def show_all(self):
        if not self.students:
            print("No students found.")
            return

        for student in self.students:
            student.show()
            print("-------------")

    # Search student
    def search_student(self, name):
        for student in self.students:
            if student.name.lower() == name.lower():
                print("Student Found:")
                student.show()
                return
        print("Student not found.")

    # Delete student
    def delete_student(self, name):
        for student in self.students:
            if student.name.lower() == name.lower():
                self.students.remove(student)
                self.save_data()
                print("Student deleted successfully!")
                return
        print("Student not found.")

    # Update marks
    def update_marks(self, name, marks):
        for student in self.students:
            if student.name.lower() == name.lower():
                student.marks = marks
                self.save_data()
                print("Marks updated successfully!")
                return
        print("Student not found.")


# ---------------- MAIN MENU ----------------

def main():
    manager = StudentsManager()

    while True:
        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. Show All Students")
        print("3. Search Student")
        print("4. Delete Student")
        print("5. Update Marks")
        print("6. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            name = input("Enter name: ")
            age = int(input("Enter age: "))
            marks = int(input("Enter marks: "))
            student = Student(name, age, marks)
            manager.add_student(student)

        elif choice == "2":
            manager.show_all()

        elif choice == "3":
            name = input("Enter name to search: ")
            manager.search_student(name)

        elif choice == "4":
            name = input("Enter name to delete: ")
            manager.delete_student(name)

        elif choice == "5":
            name = input("Enter name: ")
            marks = int(input("Enter new marks: "))
            manager.update_marks(name, marks)

        elif choice == "6":
            print("Goodbye 😄")
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
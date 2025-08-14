import json
import os


class Student:
    _id_counter = 1

    def __init__(self, name):
        self.id = Student._id_counter
        Student._id_counter += 1
        self.name = name
        self.subjects = {}

    def add_subject(self, subject, score):
        if not isinstance(score, (int, float)) or score < 0 or score > 100:
            raise ValueError("Score must be a number between 0 and 100")
        self.subjects[subject] = score

    def calculate_average(self):
        if not self.subjects:
            return 0
        return sum(self.subjects.values()) / len(self.subjects)

    def get_grade(self):
        avg = self.calculate_average()
        if avg >= 90:
            return "A"
        elif avg >= 75:
            return "B"
        elif avg >= 50:
            return "C"
        else:
            return "Fail"

    def to_dict(self):
        return {"id": self.id, "name": self.name, "subjects": self.subjects}

    @classmethod
    def from_dict(cls, data):
        student = cls(data["name"])
        student.id = data["id"]
        student.subjects = data["subjects"]
        return student


class GradeManager:
    def __init__(self):
        self.students = []

    def add_student(self, name):
        student = Student(name)
        self.students.append(student)
        print(f"Student '{name}' added with ID {student.id}")
        return student

    def update_scores(self, student_id, subject, score):
        student = self.find_student(student_id)
        if student:
            student.add_subject(subject, score)
            print(f"Updated {subject} score for {student.name}")
        else:
            print("Student not found.")

    def view_report(self, student_id):
        student = self.find_student(student_id)
        if student:
            print(f"\n--- Report for {student.name} (ID: {student.id}) ---")
            for sub, score in student.subjects.items():
                print(f"{sub}: {score}")
            avg = student.calculate_average()
            grade = student.get_grade()
            print(f"Average: {avg:.2f}")
            print(f"Grade: {grade}\n")
        else:
            print("Student not found.")

    def delete_student(self, student_id):
        student = self.find_student(student_id)
        if student:
            self.students.remove(student)
            print(f"Deleted student {student.name}")
        else:
            print("Student not found.")

    def save_to_file(self, filename="grades.json"):
        with open(filename, "w") as f:
            json.dump([s.to_dict() for s in self.students], f)
        print("Data saved successfully.")

    def load_from_file(self, filename="grades.json"):
        if os.path.exists(filename):
            with open(filename, "r") as f:
                data = json.load(f)
                if data:
                    self.students = [Student.from_dict(d) for d in data]
                    Student._id_counter = max(s.id for s in self.students) + 1
                    print("Data loaded successfully.")
                    return True
        return False

    def find_student(self, student_id):
        for s in self.students:
            if s.id == student_id:
                return s
        return None

    def load_sample_data(self):
        print("No saved data found. Loading sample students...")
        s1 = self.add_student("Alice")
        s1.add_subject("Math", 95)
        s1.add_subject("Science", 88)

        s2 = self.add_student("Bob")
        s2.add_subject("Math", 76)
        s2.add_subject("English", 82)

        s3 = self.add_student("Charlie")
        s3.add_subject("History", 65)
        s3.add_subject("Math", 54)
        s3.add_subject("Science", 71)


def main():
    gm = GradeManager()
    if not gm.load_from_file():
        gm.load_sample_data()

    while True:
        print("\n--- Student Report Card Manager ---")
        print("1. Add Student")
        print("2. Update Scores")
        print("3. View Report")
        print("4. Delete Student")
        print("5. Save Data")
        print("6. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            name = input("Enter student name: ")
            gm.add_student(name)

        elif choice == "2":
            try:
                sid = int(input("Enter student ID: "))
                subject = input("Enter subject: ")
                score = float(input("Enter score: "))
                gm.update_scores(sid, subject, score)
            except ValueError:
                print("Invalid input. Please enter numeric values for ID and score.")

        elif choice == "3":
            try:
                sid = int(input("Enter student ID: "))
                gm.view_report(sid)
            except ValueError:
                print("Invalid input. Please enter a numeric ID.")

        elif choice == "4":
            try:
                sid = int(input("Enter student ID: "))
                gm.delete_student(sid)
            except ValueError:
                print("Invalid input. Please enter a numeric ID.")

        elif choice == "5":
            gm.save_to_file()

        elif choice == "6":
            gm.save_to_file()
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()

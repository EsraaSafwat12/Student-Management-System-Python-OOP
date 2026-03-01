import csv
import os

# ===== Person Class =====
class Person:
    def __init__(self, name, age, email):
        self.name = name
        self.age = age
        self.email = email

    def get_info(self):
        return f"Name: {self.name} | Age: {self.age} | Email: {self.email}"

# ===== Student Class =====
class Student(Person):
    def __init__(self, name, age, email, student_id, major, gpa):
        super().__init__(name, age, email)
        self.student_id = student_id
        self.major = major
        self.gpa = gpa

    def get_info(self):
        return (f"ID: {self.student_id} | Name: {self.name} | "
                f"Age: {self.age} | Major: {self.major} | "
                f"GPA: {self.gpa} | Email: {self.email}")

# ===== Database Class =====
class Database:
    def __init__(self, filename="students.csv"):
        self.filename = filename
        if not os.path.exists(filename):
            with open(filename, 'w', newline='') as f:
                writer = csv.writer(f)
                writer.writerow(["ID","Name","Age","Email","Major","GPA"])

    def add_student(self, student):
        with open(self.filename, 'a', newline='') as f:
            writer = csv.writer(f)
            writer.writerow([student.student_id, student.name,
                           student.age, student.email,
                           student.major, student.gpa])
        print(f" Student {student.name} added successfully!")

    def get_all_students(self):
        students = []
        with open(self.filename, 'r') as f:
            reader = csv.DictReader(f)
            for row in reader:
                students.append(row)
        return students

    def find_student(self, student_id):
        for student in self.get_all_students():
            if student['ID'] == str(student_id):
                return student
        return None

    def delete_student(self, student_id):
        students = self.get_all_students()
        updated = [s for s in students if s['ID'] != str(student_id)]
        if len(updated) == len(students):
            print(" Student not found!")
            return
        with open(self.filename, 'w', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=["ID","Name","Age","Email","Major","GPA"])
            writer.writeheader()
            writer.writerows(updated)
        print(f" Student deleted successfully!")

# ===== Main Program =====
db = Database()

while True:
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Find Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Choose: ")

    if choice == "1":
        name = input("Name: ")
        age = input("Age: ")
        email = input("Email: ")
        sid = input("Student ID: ")
        major = input("Major: ")
        gpa = input("GPA: ")
        s = Student(name, age, email, sid, major, gpa)
        db.add_student(s)

    elif choice == "2":
        students = db.get_all_students()
        if not students:
            print("No students found!")
        for s in students:
            print(s)

    elif choice == "3":
        sid = input("Enter Student ID: ")
        s = db.find_student(sid)
        print(s if s else " Not found!")

    elif choice == "4":
        sid = input("Enter Student ID to delete: ")
        db.delete_student(sid)

    elif choice == "5":
        print("Goodbye! ")
        break
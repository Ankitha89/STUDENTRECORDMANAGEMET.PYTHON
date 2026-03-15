class Person:
    college_name = "ABC College"  # CLASS VARIABLE

    def __init__(self, name, age, phoneno):
        self.name = name
        self.age = age
        self.phoneno = phoneno

    @classmethod
    def change_college(cls, new_college):
        cls.college_name = new_college


# SINGLE INHERITANCE
class Student(Person):

    def __init__(self, rollno, name, age, department, marks, phoneno):
        super().__init__(name, age, phoneno)
        self.rollno = rollno
        self.department = department
        self.marks = marks

    # RESULT METHOD
    def get_result(self):

        if self.marks <= 25:
            return "FAIL"

        elif 26 <= self.marks <= 84:
            return "PASS"

        elif 85 <= self.marks <= 94:
            return "FIRST CLASS"

        elif 95 <= self.marks <= 100:
            return "DISTINCTION"

        else:
            return "INVALID MARKS"

    def display(self):
        print("{:<10} {:<15} {:<5} {:<15} {:<10} {:<12} {:<15}".format(
            self.rollno,
            self.name,
            self.age,
            self.department,
            self.marks,
            self.phoneno,
            self.get_result()
        ))


class StudentManagement:

    def __init__(self):
        self.students = []

    # ADD STUDENT
    def add_student(self):
        rollno = input("Enter rollno (alphanumeric): ")
        if not rollno.isalnum():
            print("Roll number must be alphanumeric!\n")
            return

        for student in self.students:
            if student.rollno == rollno:
                print("Roll number already exists!\n")
                return

        name = input("Enter name: ")
        age = int(input("Enter age: "))
        department = input("Enter department: ")
        marks = float(input("Enter marks (0-100): "))

        if marks < 0 or marks > 100:
            print("Marks must be between 0 and 100!\n")
            return

        phoneno = input("Enter phone number: ")

        if not phoneno.isdigit() or len(phoneno) != 10:
            print("Phone number must be exactly 10 digits!\n")
            return

        for student in self.students:
            if student.phoneno == phoneno:
                print("Phone number already exists!\n")
                return

        student = Student(rollno, name, age, department, marks, phoneno)
        self.students.append(student)
        print("Student added successfully!\n")

    # DISPLAY STUDENTS
    def display_students(self):
        if not self.students:
            print("No student records found!\n")
            return

        print("\nCollege Name:", Student.college_name)
        print("------------------------------------------------------------------------------------------------")
        print("{:<10} {:<15} {:<5} {:<15} {:<10} {:<12} {:<15}".format(
            "RollNo", "Name", "Age", "Department", "Marks", "Phone", "Result"))
        print("------------------------------------------------------------------------------------------------")

        for student in self.students:
            student.display()
        print()

    # SEARCH STUDENT
    def search_student(self):
        rollno = input("Enter rollno to search: ")

        for student in self.students:
            if student.rollno == rollno:
                print("\nStudent Found:")
                student.display()
                print()
                return

        print("Student not found!\n")

    # UPDATE STUDENT
    def update_student(self):
        rollno = input("Enter rollno to update: ")

        for student in self.students:
            if student.rollno == rollno:

                print("\n1. RollNo")
                print("2. Name")
                print("3. Age")
                print("4. Department")
                print("5. Marks")
                print("6. Phone")

                choice = input("Enter choice: ")

                if choice == "1":
                    new_rollno = input("Enter new roll number: ")
                    for s in self.students:
                        if s.rollno == new_rollno and s != student:
                            print("Roll number already exists!\n")
                            return
                    student.rollno = new_rollno

                elif choice == "2":
                    student.name = input("Enter new name: ")

                elif choice == "3":
                    student.age = int(input("Enter new age: "))

                elif choice == "4":
                    student.department = input("Enter new department: ")

                elif choice == "5":
                    new_marks = float(input("Enter new marks (0-100): "))
                    if new_marks < 0 or new_marks > 100:
                        print("Marks must be between 0 and 100!\n")
                        return
                    student.marks = new_marks

                elif choice == "6":
                    new_phone = input("Enter new phone number: ")
                    if not new_phone.isdigit() or len(new_phone) != 10:
                        print("Phone number must be exactly 10 digits!\n")
                        return
                    for s in self.students:
                        if s.phoneno == new_phone and s != student:
                            print("Phone number already exists!\n")
                            return
                    student.phoneno = new_phone

                else:
                    print("Invalid choice!\n")
                    return

                print("Student updated successfully!\n")
                return

        print("Student not found!\n")

    # DELETE STUDENT
    def delete_student(self):
        rollno = input("Enter rollno to delete: ")

        for student in self.students:
            if student.rollno == rollno:

                with open("deleted_students.txt", "a") as file:
                    file.write("Deleted Student Record\n")
                    file.write("{},{},{},{},{},{}\n".format(
                        student.rollno,
                        student.name,
                        student.age,
                        student.department,
                        student.marks,
                        student.phoneno
                    ))

                self.students.remove(student)
                print("Student deleted successfully!\n")
                return

        print("Student not found!\n")

    # SAVE TO FILE
    def save_to_file(self):
        with open("student_records.txt", "w") as file:
            file.write("------ STUDENT RECORD MANAGEMENT SYSTEM ------\n")
            file.write("College Name: " + Student.college_name + "\n")
            file.write("------------------------------------------------------------------------------------------------\n")
            file.write("{:<10} {:<15} {:<5} {:<15} {:<10} {:<12} {:<15}\n".format(
                "RollNo", "Name", "Age", "Department", "Marks", "Phone", "Result"))
            file.write("------------------------------------------------------------------------------------------------\n")

            for student in self.students:
                file.write("{:<10} {:<15} {:<5} {:<15} {:<10} {:<12} {:<15}\n".format(
                    student.rollno,
                    student.name,
                    student.age,
                    student.department,
                    student.marks,
                    student.phoneno,
                    student.get_result()
                ))

        print("Records saved successfully!\n")


def menu():
    system = StudentManagement()

    while True:
        print("------ Student Record Management System ------")
        print("1. Add Student")
        print("2. Display Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Change College Name")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            system.add_student()

        elif choice == "2":
            system.display_students()

        elif choice == "3":
            system.search_student()

        elif choice == "4":
            system.update_student()

        elif choice == "5":
            system.delete_student()

        elif choice == "6":
            new_college = input("Enter new college name: ")
            Student.change_college(new_college)
            print("College name updated successfully!\n")

        elif choice == "7":
            print("Saving records to file...")
            system.save_to_file()
            print("Exiting program...")
            break

        else:
            print("Invalid choice! Try again.\n")


menu()
class Person:
    def __init__(self, name, age, cnic, email):
        self.name = name
        self.age = age
        self.cnic = cnic
        self.email = email

    def show_info(self):
        print(f"Name: {self.name}, Age: {self.age}, CNIC: {self.cnic}, Email: {self.email}")


class Student(Person):
    student_counter = 1
    def __init__(self, name, age, cnic, email, roll_no, degree, semester):
        super().__init__(name, age, cnic, email)
        self.roll_no = roll_no
        self.degree = degree
        self.semester = semester
        self.university_id = f"UCP-{degree}-{2025}-{Student.student_counter:02d}"
        Student.student_counter += 1
        self.grades = {}

    def show_student_info(self):
        self.show_info()
        print(f"Roll No: {self.roll_no}, Degree: {self.degree}, Semester: {self.semester}, ID: {self.university_id}")

    def get_university_id(self):
        return self.university_id


class GraduateStudent(Student):
    def __init__(self, name, age, cnic, email, roll_no, degree, semester, thesis_title, supervisor):
        super().__init__(name, age, cnic, email, roll_no, degree, semester)
        self.thesis_title = thesis_title
        self.supervisor = supervisor

    def show_graduate_info(self):
        self.show_student_info()
        print(f"Thesis: {self.thesis_title}, Supervisor: {self.supervisor}")

    def is_ready_for_defense(self):
        return bool(self.thesis_title)


class Teacher(Person):
    def __init__(self, name, age, cnic, email, employee_id, subject, designation):
        super().__init__(name, age, cnic, email)
        self.employee_id = employee_id
        self.subject = subject
        self.designation = designation

    def show_teacher_info(self):
        self.show_info()
        print(f"Employee ID: {self.employee_id}, Subject: {self.subject}, Designation: {self.designation}")

    def assign_grade(self, student, grade):
        student.grades[student.name] = grade
        print(f"Grade '{grade}' assigned to {student.name}")


class Staff(Person):
    def __init__(self, name, age, cnic, email, staff_id, role):
        super().__init__(name, age, cnic, email)
        self.staff_id = staff_id
        self.role = role

    def show_staff_info(self):
        self.show_info()
        print(f"Staff ID: {self.staff_id}, Role: {self.role}")

    def perform_task(self, task_name):
        print(f"{self.name} ({self.role}) performed task: {task_name}")


class Researcher:
    def __init__(self, research_field, published_papers=None):
        self.research_field = research_field
        self.published_papers = published_papers if published_papers else []

    def add_publication(self, title):
        self.published_papers.append(title)
        print(f"Publication '{title}' added.")

    def show_publications(self):
        print(f"Research Field: {self.research_field}")
        print("Publications:")
        for pub in self.published_papers:
            print(f"- {pub}")


class ResearchStudent(Student, Researcher):
    def __init__(self, name, age, cnic, email, roll_no, degree, semester, research_area, supervisor_name):
        Student.__init__(self, name, age, cnic, email, roll_no, degree, semester)
        Researcher.__init__(self, research_area)
        self.research_area = research_area
        self.supervisor_name = supervisor_name

    def show_research_info(self):
        self.show_student_info()
        print(f"Research Area: {self.research_area}, Supervisor: {self.supervisor_name}")
        self.show_publications()


students = []
teachers = []
staffs = []
research_students = []

def menu():
    while True:
        print("--- UCP University System ---")
        print("1. Add Student")
        print("2. Add Graduate Student")
        print("3. Add Teacher")
        print("4. Add Staff")
        print("5. Add Research Student")
        print("6. Show All Persons")
        print("7. Show Student Grades")
        print("8. Show Research Publications")
        print("9. Print MRO of ResearchStudent")
        print("0. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            name = input("Name: "); age = int(input("Age: ")); cnic = input("CNIC: "); email = input("Email: ")
            roll_no = input("Roll No: "); degree = input("Degree: "); semester = input("Semester: ")
            students.append(Student(name, age, cnic, email, roll_no, degree, semester))
        elif choice == '2':
            name = input("Name: "); age = int(input("Age: ")); cnic = input("CNIC: "); email = input("Email: ")
            roll_no = input("Roll No: "); degree = input("Degree: "); semester = input("Semester: ")
            thesis = input("Thesis Title: "); supervisor = input("Supervisor: ")
            students.append(GraduateStudent(name, age, cnic, email, roll_no, degree, semester, thesis, supervisor))
        elif choice == '3':
            name = input("Name: "); age = int(input("Age: ")); cnic = input("CNIC: "); email = input("Email: ")
            emp_id = input("Employee ID: "); subject = input("Subject: "); desig = input("Designation: ")
            teachers.append(Teacher(name, age, cnic, email, emp_id, subject, desig))
        elif choice == '4':
            name = input("Name: "); age = int(input("Age: ")); cnic = input("CNIC: "); email = input("Email: ")
            staff_id = input("Staff ID: "); role = input("Role: ")
            staffs.append(Staff(name, age, cnic, email, staff_id, role))
        elif choice == '5':
            name = input("Name: "); age = int(input("Age: ")); cnic = input("CNIC: "); email = input("Email: ")
            roll_no = input("Roll No: "); degree = input("Degree: "); semester = input("Semester: ")
            research_area = input("Research Area: "); supervisor = input("Supervisor: ")
            rs = ResearchStudent(name, age, cnic, email, roll_no, degree, semester, research_area, supervisor)
            rs.add_publication(input("Add first publication: "))
            rs.add_publication(input("Add second publication: "))
            research_students.append(rs)
        elif choice == '6':
            for s in students: 
                if isinstance(s, GraduateStudent):
                    s.show_graduate_info()
                else:
                    s.show_student_info()
            for t in teachers: t.show_teacher_info()
            for st in staffs: st.show_staff_info()
            for r in research_students: r.show_research_info()
        elif choice == '7':
            for s in students:
                print(f"{s.name}: {s.grades}")
        elif choice == '8':
            for r in research_students:
                r.show_publications()
        elif choice == '9':
            print(ResearchStudent.__mro__)
        elif choice == '0':
            break
        else:
            print("Invalid choice!")

menu()
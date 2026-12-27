class Student:
    def __init__(self, app_no, name, course, department):
        self.app_no = app_no
        self.name = name
        self.course = course
        self.department = department
        self.next = None


class AdmissionQueue:
    def __init__(self):
        self.front = None
        self.rear = None

    # Add student to queue
    def add_student(self, app_no, name, course, department):
        new_student = Student(app_no, name, course, department)

        if self.rear is None:
            self.front = new_student
            self.rear = new_student
        else:
            self.rear.next = new_student
            self.rear = new_student

        print("Student added:", name)

    # Serve the first student
    def serve_student(self):
        if self.front is None:
            print("No students waiting.")
            return

        student = self.front

        print("\nServing Student:")
        print("Application No:", student.app_no)
        print("Name:", student.name)
        print("Course:", student.course)
        print("Department:", student.department)

        self.front = self.front.next

        if self.front is None:
            self.rear = None

    # Display waiting students
    def display(self):
        current = self.front

        if current is None:
            print("No students in queue.")
            return

        print("\nWaiting Students:")

        while current is not None:
            print(current.app_no, current.name,
                  current.course, current.department)
            current = current.next


# Main program
admission = AdmissionQueue()

admission.add_student(101, "Prajakta", "MCA", "Computer")
admission.add_student(102, "Juie", "MBA", "Management")
admission.add_student(103, "Nandini", "MCA", "Computer")

admission.display()
admission.serve_student()
admission.display()
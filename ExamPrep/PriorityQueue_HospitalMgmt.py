class Patient:
    def __init__(self, patient_id, name, age, symptoms, priority):
        self.patient_id = patient_id
        self.name = name
        self.age = age
        self.symptoms = symptoms
        self.priority = priority
        self.next = None


class PriorityQueue:
    def __init__(self):
        self.front = None

    # Insert patient according to priority
    def enqueue(self, patient_id, name, age, symptoms, priority):
        new_patient = Patient(
            patient_id, name, age, symptoms, priority
        )

        # If queue is empty or new patient has higher priority
        if self.front is None or priority < self.front.priority:
            new_patient.next = self.front
            self.front = new_patient
        else:
            current = self.front

            # Find correct position
            while (current.next is not None and
                   current.next.priority <= priority):
                current = current.next

            new_patient.next = current.next
            current.next = new_patient

        print("Patient added:", name)

    # Treat highest-priority patient
    def dequeue(self):
        if self.front is None:
            print("No patients waiting.")
            return

        patient = self.front

        print("\nTreating Patient:")
        print("Patient ID:", patient.patient_id)
        print("Name:", patient.name)
        print("Age:", patient.age)
        print("Symptoms:", patient.symptoms)
        print("Priority:", patient.priority)

        self.front = self.front.next

    # Display waiting patients
    def display(self):
        if self.front is None:
            print("No patients waiting.")
            return

        current = self.front

        print("\nPatient Queue:")

        while current is not None:
            print(
                current.patient_id,
                current.name,
                current.age,
                current.symptoms,
                "Priority:", current.priority
            )

            current = current.next


# Main program
hospital = PriorityQueue()

hospital.enqueue(101, "Amit", 45, "Chest pain", 1)
hospital.enqueue(102, "Riya", 22, "Fever", 3)
hospital.enqueue(103, "Rahul", 60, "Breathing difficulty", 1)
hospital.enqueue(104, "Sneha", 30, "Minor injury", 4)

hospital.display()

hospital.dequeue()

hospital.display()
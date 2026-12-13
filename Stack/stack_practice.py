
# Node stores one ticket ID
class Node:
    def __init__(self, ticket_id):
        self.ticket_id = ticket_id
        self.next = None


# Stack using linked list
class Stack:
    def __init__(self):
        # Top points to the topmost node
        self.top = None
        self.count = 0

    # 1. Push a ticket
    def push(self, ticket_id):
        new_node = Node(ticket_id)

        # New node points to old top
        new_node.next = self.top

        # New node becomes the top
        self.top = new_node

        self.count += 1
        print("Ticket booked!")

    # 2. Display all tickets
    def display(self):
        if self.top is None:
            print("Stack is empty!")
            return

        current = self.top

        while current is not None:
            print(current.ticket_id)
            current = current.next

    # 3 and 4. Cancel latest ticket
    def pop(self):
        if self.top is None:
            print("No tickets to cancel!")
            return

        cancelled = self.top.ticket_id

        # Move top to next node
        self.top = self.top.next

        self.count -= 1

        # Display cancelled ticket ID
        print("Cancelled ticket:", cancelled)

    # 5. Search ticket
    def search(self, ticket_id):
        current = self.top

        while current is not None:
            if current.ticket_id == ticket_id:
                print("Ticket found!")
                return

            current = current.next

        print("Ticket not found!")

    # 6. Count tickets
    def total_tickets(self):
        print("Total tickets:", self.count)


# Main program
s = Stack()

while True:
    print("\n1. Book Ticket")
    print("2. Display Tickets")
    print("3. Cancel Ticket")
    print("4. Search Ticket")
    print("5. Total Tickets")
    print("6. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        ticket = int(input("Enter ticket ID: "))
        s.push(ticket)

    elif choice == 2:
        s.display()

    elif choice == 3:
        s.pop()

    elif choice == 4:
        ticket = int(input("Enter ticket ID: "))
        s.search(ticket)

    elif choice == 5:
        s.total_tickets()

    elif choice == 6:
        break

    else:
        print("Invalid choice!")

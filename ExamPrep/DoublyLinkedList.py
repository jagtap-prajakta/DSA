# Node class
class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


# Doubly Linked List class
class DoublyLinkedList:
    def __init__(self):
        self.head = None

    # Insert a node at the beginning
    def insert_beginning(self, data):
        new_node = Node(data)

        if self.head is not None:
            new_node.next = self.head
            self.head.prev = new_node

        self.head = new_node
        print("Node inserted at beginning.")

    # Insert a node at the end
    def insert_end(self, data):
        new_node = Node(data)

        # If list is empty
        if self.head is None:
            self.head = new_node
            print("Node inserted at end.")
            return

        # Move to the last node
        current = self.head
        while current.next is not None:
            current = current.next

        # Connect new node
        current.next = new_node
        new_node.prev = current

        print("Node inserted at end.")

    # Delete the first node
    def delete_beginning(self):
        if self.head is None:
            print("List is empty.")
            return

        self.head = self.head.next

        # Make new head's previous link None
        if self.head is not None:
            self.head.prev = None

        print("First node deleted.")

    # Delete the last node
    def delete_end(self):
        if self.head is None:
            print("List is empty.")
            return

        # If there is only one node
        if self.head.next is None:
            self.head = None
            print("Last node deleted.")
            return

        # Move to the last node
        current = self.head
        while current.next is not None:
            current = current.next

        # Disconnect the last node
        current.prev.next = None
        print("Last node deleted.")

    # Search for a value
    def search(self, value):
        current = self.head
        position = 1

        while current is not None:
            if current.data == value:
                print("Element found at position:", position)
                return

            current = current.next
            position += 1

        print("Element not found.")

    # Display from beginning to end
    def display_forward(self):
        if self.head is None:
            print("List is empty.")
            return

        current = self.head
        print("Forward:", end=" ")

        while current is not None:
            print(current.data, end=" ")
            current = current.next

        print()

    # Display from end to beginning
    def display_backward(self):
        if self.head is None:
            print("List is empty.")
            return

        current = self.head

        # First reach the last node
        while current.next is not None:
            current = current.next

        print("Backward:", end=" ")

        while current is not None:
            print(current.data, end=" ")
            current = current.prev

        print()


# Main program
dll = DoublyLinkedList()

dll.insert_end(10)
dll.insert_end(20)
dll.insert_end(30)

dll.display_forward()
dll.display_backward()

dll.insert_beginning(5)
dll.display_forward()

dll.search(20)

dll.delete_beginning()
dll.display_forward()

dll.delete_end()
dll.display_forward()
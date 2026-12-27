# Node class
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


# Queue class
class Queue:
    def __init__(self):
        self.front = None
        self.rear = None

    # Insert element at rear
    def enqueue(self, data):
        new_node = Node(data)

        # If queue is empty
        if self.rear is None:
            self.front = new_node
            self.rear = new_node
        else:
            self.rear.next = new_node
            self.rear = new_node

        print(data, "inserted into queue.")

    # Remove element from front
    def dequeue(self):
        if self.front is None:
            print("Queue Underflow!")
            return

        removed = self.front.data
        self.front = self.front.next

        # If queue becomes empty
        if self.front is None:
            self.rear = None

        print("Deleted element:", removed)

    # View front element
    def peek(self):
        if self.front is None:
            print("Queue is empty.")
        else:
            print("Front element:", self.front.data)

    # Display queue
    def display(self):
        if self.front is None:
            print("Queue is empty.")
            return

        current = self.front
        print("Queue:", end=" ")

        while current is not None:
            print(current.data, end=" ")
            current = current.next

        print()


# Main program
queue = Queue()

queue.enqueue(10)
queue.enqueue(20)
queue.enqueue(30)

queue.display()
queue.peek()

queue.dequeue()
queue.display()
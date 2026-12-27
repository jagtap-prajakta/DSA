# Node class
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


# Stack class
class Stack:
    def __init__(self):
        self.top = None

    # Insert element
    def push(self, data):
        new_node = Node(data)

        new_node.next = self.top
        self.top = new_node

        print(data, "pushed into stack.")

    # Remove top element
    def pop(self):
        if self.top is None:
            print("Stack Underflow!")
            return

        removed = self.top.data
        self.top = self.top.next

        print("Popped element:", removed)

    # Display top element
    def peek(self):
        if self.top is None:
            print("Stack is empty.")
        else:
            print("Top element:", self.top.data)

    # Display all elements
    def display(self):
        if self.top is None:
            print("Stack is empty.")
            return

        current = self.top
        print("Stack elements:")

        while current is not None:
            print(current.data)
            current = current.next

    # Check whether stack is empty
    def is_empty(self):
        return self.top is None


# Main program
stack = Stack()

stack.push(10)
stack.push(20)
stack.push(30)

stack.display()
stack.peek()

stack.pop()
stack.display()

print("Is stack empty?", stack.is_empty())
# Node class
class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


# BST class
class BST:
    def __init__(self):
        self.root = None

    # Insert a value
    def insert(self, data):
        new_node = Node(data)

        if self.root is None:
            self.root = new_node
            print("Node inserted.")
            return

        current = self.root

        while True:

            if data < current.data:

                if current.left is None:
                    current.left = new_node
                    print("Node inserted.")
                    return

                current = current.left

            elif data > current.data:

                if current.right is None:
                    current.right = new_node
                    print("Node inserted.")
                    return

                current = current.right

            else:
                print("Duplicate value not allowed.")
                return

    # Inorder traversal
    def inorder(self, current):
        if current is not None:
            self.inorder(current.left)
            print(current.data, end=" ")
            self.inorder(current.right)

    # Preorder traversal
    def preorder(self, current):
        if current is not None:
            print(current.data, end=" ")
            self.preorder(current.left)
            self.preorder(current.right)

    # Postorder traversal
    def postorder(self, current):
        if current is not None:
            self.postorder(current.left)
            self.postorder(current.right)
            print(current.data, end=" ")

    # Search a value
    def search(self, data):
        current = self.root

        while current is not None:

            if data == current.data:
                print("Element found.")
                return

            elif data < current.data:
                current = current.left

            else:
                current = current.right

        print("Element not found.")


    # Find the smallest node in a subtree
def minimum(self, current):

    while current.left is not None:
        current = current.left

    return current


# Delete a value
def delete(self, current, data):

    if current is None:
        return None

    # Search in left subtree
    if data < current.data:
        current.left = self.delete(current.left, data)

    # Search in right subtree
    elif data > current.data:
        current.right = self.delete(current.right, data)

    else:
        # Case 1 and Case 2: no left child
        if current.left is None:
            return current.right

        # Case 2: no right child
        if current.right is None:
            return current.left

        # Case 3: two children
        successor = self.minimum(current.right)

        current.data = successor.data

        current.right = self.delete(
            current.right, successor.data
        )

    return current


# Main program
tree = BST()

while True:

    print("\n--- BINARY SEARCH TREE ---")
    print("1. Insert")
    print("2. Inorder Traversal")
    print("3. Preorder Traversal")
    print("4. Postorder Traversal")
    print("5. Search")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        value = int(input("Enter value: "))
        tree.insert(value)

    elif choice == 2:
        print("Inorder:", end=" ")
        tree.inorder(tree.root)
        print()

    elif choice == 3:
        print("Preorder:", end=" ")
        tree.preorder(tree.root)
        print()

    elif choice == 4:
        print("Postorder:", end=" ")
        tree.postorder(tree.root)
        print()

    elif choice == 5:
        value = int(input("Enter value to search: "))
        tree.search(value)

    elif choice == 6:
        print("Program ended.")
        break

    else:
        print("Invalid choice.")
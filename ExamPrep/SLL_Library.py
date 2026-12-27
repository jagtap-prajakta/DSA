
# Node class represents one book record
class Node:

    def __init__(self, book_id, title, author, category, copies):

        # Store book information
        self.book_id = book_id
        self.title = title
        self.author = author
        self.category = category
        self.copies = copies

        # Reference to the next book node
        self.next = None


# Linked List class manages all book records
class Library:

    def __init__(self):

        # Initially library is empty
        self.head = None

    # Add a book at the end
    def add_book(self):

        # Get multiple details from user
        book_id = int(input("Enter Book ID: "))
        title = input("Enter Book Title: ")
        author = input("Enter Author Name: ")
        category = input("Enter Category: ")
        copies = int(input("Enter Number of Copies: "))

        # Create a new book node
        new_node = Node(book_id, title, author,
                        category, copies)

        # If library is empty
        if self.head is None:
            self.head = new_node
            print("Book added successfully")
            return

        # Traverse to last node
        current = self.head

        while current.next is not None:

            # Prevent duplicate book IDs
            if current.book_id == book_id:
                print("Book ID already exists")
                return

            current = current.next

        # Check last node also for duplicate ID
        if current.book_id == book_id:
            print("Book ID already exists")
            return

        # Connect last node to new book
        current.next = new_node

        print("Book added successfully")

    # Display all books
    def display_books(self):

        if self.head is None:
            print("Library is empty")
            return

        current = self.head

        print("\n------ LIBRARY BOOK RECORDS ------")

        while current is not None:

            print("\nBook ID:", current.book_id)
            print("Title:", current.title)
            print("Author:", current.author)
            print("Category:", current.category)
            print("Copies:", current.copies)

            # Move to next book
            current = current.next

    # Search book using ID
    def search_book(self):

        book_id = int(input("Enter Book ID to search: "))

        current = self.head

        while current is not None:

            if current.book_id == book_id:

                print("\nBook Found!")
                print("Book ID:", current.book_id)
                print("Title:", current.title)
                print("Author:", current.author)
                print("Category:", current.category)
                print("Copies:", current.copies)

                return

            current = current.next

        print("Book not found")

    # Delete book using ID
    def delete_book(self):

        book_id = int(input("Enter Book ID to delete: "))

        current = self.head

        # Check whether library is empty
        if current is None:
            print("Library is empty")
            return

        # Delete first book if ID matches
        if current.book_id == book_id:

            self.head = current.next
            print("Book deleted successfully")
            return

        # Search for book
        while current.next is not None:

            if current.next.book_id == book_id:

                # Skip the book to be deleted
                current.next = current.next.next

                print("Book deleted successfully")
                return

            current = current.next

        print("Book not found")

    # Update number of copies
    def update_copies(self):

        book_id = int(input("Enter Book ID: "))

        current = self.head

        while current is not None:

            if current.book_id == book_id:

                copies = int(input("Enter new number of copies: "))

                if copies < 0:
                    print("Copies cannot be negative")
                    return

                current.copies = copies

                print("Book details updated successfully")
                return

            current = current.next

        print("Book not found")

    # Count total book records
    def count_books(self):

        count = 0
        current = self.head

        while current is not None:

            count += 1
            current = current.next

        print("Total book records:", count)


# Main program
library = Library()

while True:

    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add Book")
    print("2. Display Books")
    print("3. Search Book")
    print("4. Delete Book")
    print("5. Update Book Copies")
    print("6. Count Books")
    print("7. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        library.add_book()

    elif choice == 2:
        library.display_books()

    elif choice == 3:
        library.search_book()

    elif choice == 4:
        library.delete_book()

    elif choice == 5:
        library.update_copies()

    elif choice == 6:
        library.count_books()

    elif choice == 7:
        print("Thank you for using Library Management System")
        break

    else:
        print("Invalid choice")

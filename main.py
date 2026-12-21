import json
import os

# ==========================================
# LIBRARY MANAGEMENT SYSTEM
# ==========================================

DATA_FILE = "library_data.json"


class Book:
    def __init__(self, book_id, title, author, category, quantity):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.category = category
        self.quantity = quantity


class BorrowRequest:
    def __init__(self, request_id, student_name, book_id):
        self.request_id = request_id
        self.student_name = student_name
        self.book_id = book_id
        self.status = "Pending"


# ==========================================
# LINKED LIST NODE
# ==========================================

class Node:
    def __init__(self, book):
        self.book = book
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def add(self, book):
        new_node = Node(book)

        if self.head is None:
            self.head = new_node
        else:
            current = self.head

            while current.next:
                current = current.next

            current.next = new_node

    def display(self):
        if self.head is None:
            print("\nNo books available.")
            return

        current = self.head

        print("\n========== BOOKS USING LINKED LIST ==========")

        while current:
            book = current.book

            print(
                f"ID: {book.book_id} | "
                f"Title: {book.title} | "
                f"Author: {book.author} | "
                f"Category: {book.category} | "
                f"Quantity: {book.quantity}"
            )

            current = current.next


# ==========================================
# MAIN LIBRARY CLASS
# ==========================================

class Library:

    def __init__(self):
        self.books = []
        self.requests = []
        self.search_history = []
        self.search_stack = []
        self.load_data()

    # --------------------------------------
    # SAVE DATA
    # --------------------------------------

    def save_data(self):
        data = {
            "books": [
                {
                    "book_id": b.book_id,
                    "title": b.title,
                    "author": b.author,
                    "category": b.category,
                    "quantity": b.quantity
                }
                for b in self.books
            ],

            "requests": [
                {
                    "request_id": r.request_id,
                    "student_name": r.student_name,
                    "book_id": r.book_id,
                    "status": r.status
                }
                for r in self.requests
            ],

            "search_history": self.search_history
        }

        with open(DATA_FILE, "w") as file:
            json.dump(data, file, indent=4)

    # --------------------------------------
    # LOAD DATA
    # --------------------------------------

    def load_data(self):
        if os.path.exists(DATA_FILE):
            try:
                with open(DATA_FILE, "r") as file:
                    data = json.load(file)

                self.books = [
                    Book(
                        b["book_id"],
                        b["title"],
                        b["author"],
                        b["category"],
                        b["quantity"]
                    )
                    for b in data.get("books", [])
                ]

                self.requests = [
                    BorrowRequest(
                        r["request_id"],
                        r["student_name"],
                        r["book_id"]
                    )
                    for r in data.get("requests", [])
                ]

                for request, saved_request in zip(
                    self.requests, data.get("requests", [])
                ):
                    request.status = saved_request.get("status", "Pending")

                self.search_history = data.get("search_history", [])

            except (json.JSONDecodeError, KeyError, TypeError, OSError):
                print("Warning: Could not load saved data.")

    # --------------------------------------
    # FIND BOOK
    # --------------------------------------

    def find_book(self, book_id):
        for book in self.books:
            if book.book_id.lower() == book_id.lower():
                return book

        return None

    # --------------------------------------
    # 1. ADD BOOK
    # --------------------------------------

    def add_book(self):
        print("\n========== ADD BOOK ==========")

        book_id = input("Enter Book ID: ").strip()

        if not book_id:
            print("Book ID cannot be empty.")
            return

        if self.find_book(book_id):
            print("Book ID already exists!")
            return

        title = input("Enter Book Title: ").strip()
        author = input("Enter Author Name: ").strip()
        category = input("Enter Category: ").strip()

        if not title or not author or not category:
            print("All book details are required.")
            return

        try:
            quantity = int(input("Enter Quantity: "))

            if quantity < 0:
                print("Quantity cannot be negative.")
                return

        except ValueError:
            print("Please enter a valid quantity.")
            return

        book = Book(book_id, title, author, category, quantity)
        self.books.append(book)

        self.save_data()

        print("\nBook added successfully!")

    # --------------------------------------
    # 2. DISPLAY ALL BOOKS
    # --------------------------------------

    def display_books(self):
        print("\n========== ALL BOOKS ==========")

        if not self.books:
            print("No books available.")
            return

        for book in self.books:
            print(
                f"\nID: {book.book_id}"
                f"\nTitle: {book.title}"
                f"\nAuthor: {book.author}"
                f"\nCategory: {book.category}"
                f"\nQuantity: {book.quantity}"
            )
            print("-" * 35)

        print("Total Books:", len(self.books))

    # --------------------------------------
    # 3. SEARCH BOOK
    # --------------------------------------

    def search_book(self, query=None, save_history=True):
        print("\n========== SEARCH BOOK ==========")

        if query is None:
            query = input(
                "Enter Book ID, Title, Author or Category: "
            ).strip()

        if not query:
            print("Search cannot be empty.")
            return

        if save_history:
            self.search_history.append(query)
            self.search_stack.append(query)
            self.save_data()

        results = [
            book for book in self.books
            if query.lower() in (
                book.book_id + " " +
                book.title + " " +
                book.author + " " +
                book.category
            ).lower()
        ]

        if results:
            print("\nSearch Results:")

            for book in results:
                print(
                    f"\nID: {book.book_id}"
                    f"\nTitle: {book.title}"
                    f"\nAuthor: {book.author}"
                    f"\nCategory: {book.category}"
                    f"\nQuantity: {book.quantity}"
                )
                print("-" * 35)

        else:
            print("No matching book found.")

    # --------------------------------------
    # 4. ADD BORROWING REQUEST
    # --------------------------------------

    def add_borrowing_request(self):
        print("\n========== ADD BORROWING REQUEST ==========")

        student = input("Enter Student Name: ").strip()
        book_id = input("Enter Book ID: ").strip()

        if not student or not book_id:
            print("Student name and Book ID are required.")
            return

        book = self.find_book(book_id)

        if book is None:
            print("Book not found!")
            return

        if book.quantity <= 0:
            print("Book is currently unavailable.")
            return

        request_id = "REQ" + str(len(self.requests) + 1)

        request = BorrowRequest(
            request_id, student, book.book_id
        )

        self.requests.append(request)
        self.save_data()

        print("\nBorrowing request added successfully!")
        print("Request ID:", request_id)
        print("Status: Pending")

    # --------------------------------------
    # 5. PROCESS BORROWING REQUEST
    # --------------------------------------

    def process_borrowing_request(self):
        print("\n========== PROCESS BORROWING REQUEST ==========")

        pending = [
            r for r in self.requests
            if r.status == "Pending"
        ]

        if not pending:
            print("No pending requests.")
            return

        for request in pending:
            print(
                f"\nRequest ID: {request.request_id}"
                f"\nStudent: {request.student_name}"
                f"\nBook ID: {request.book_id}"
            )

            choice = input(
                "Approve this request? (y/n): "
            ).strip().lower()

            if choice == "y":
                book = self.find_book(request.book_id)

                if book and book.quantity > 0:
                    book.quantity -= 1
                    request.status = "Approved"
                    print("Request approved!")

                else:
                    request.status = "Rejected"
                    print("Book unavailable. Request rejected.")

            elif choice == "n":
                request.status = "Rejected"
                print("Request rejected.")

            else:
                print("Invalid choice. Request remains pending.")

        self.save_data()

    # --------------------------------------
    # 6. VIEW BORROWING REQUESTS
    # --------------------------------------

    def view_borrowing_requests(self):
        print("\n========== BORROWING REQUESTS ==========")

        if not self.requests:
            print("No borrowing requests found.")
            return

        for request in self.requests:
            print(
                f"\nRequest ID: {request.request_id}"
                f"\nStudent: {request.student_name}"
                f"\nBook ID: {request.book_id}"
                f"\nStatus: {request.status}"
            )
            print("-" * 35)

    # --------------------------------------
    # 7. VIEW SEARCH HISTORY
    # --------------------------------------

    def view_search_history(self):
        print("\n========== SEARCH HISTORY ==========")

        if not self.search_history:
            print("No search history found.")
            return

        for index, query in enumerate(self.search_history, 1):
            print(f"{index}. {query}")

    # --------------------------------------
    # 8. GO BACK TO PREVIOUS SEARCH
    # --------------------------------------

    def previous_search(self):
        print("\n========== PREVIOUS SEARCH ==========")

        if len(self.search_stack) < 2:
            print("No previous search available.")
            return

        self.search_stack.pop()
        previous_query = self.search_stack[-1]

        print("Returning to search:", previous_query)

        self.search_book(
            query=previous_query,
            save_history=False
        )

    # --------------------------------------
    # 9. DISPLAY BOOKS USING LINKED LIST
    # --------------------------------------

    def display_linked_list(self):
        linked_list = LinkedList()

        for book in self.books:
            linked_list.add(book)

        linked_list.display()

    # --------------------------------------
    # 10. DISPLAY BOOKS BY CATEGORY
    # --------------------------------------

    def display_by_category(self):
        print("\n========== BOOKS BY CATEGORY ==========")

        if not self.books:
            print("No books available.")
            return

        categories = sorted(
            set(book.category for book in self.books),
            key=str.lower
        )

        for category in categories:
            print(f"\nCategory: {category}")

            for book in self.books:
                if book.category.lower() == category.lower():
                    print(
                        f"  ID: {book.book_id} | "
                        f"Title: {book.title} | "
                        f"Author: {book.author} | "
                        f"Quantity: {book.quantity}"
                    )

    # --------------------------------------
    # 11. TEST 10,000 BOOK RECORDS
    # --------------------------------------

    def test_10000_records(self):
        print("\n========== TEST 10,000 BOOK RECORDS ==========")

        existing_ids = {book.book_id for book in self.books}

        added = 0

        for i in range(1, 10001):
            book_id = f"TEST{i:05d}"

            if book_id in existing_ids:
                continue

            book = Book(
                book_id,
                f"Sample Book {i}",
                f"Author {i}",
                "Testing",
                5
            )

            self.books.append(book)
            existing_ids.add(book_id)
            added += 1

        self.save_data()

        print(f"\nSuccessfully added {added} test records!")
        print("Total Books in Library:", len(self.books))

    # --------------------------------------
    # 12. EXIT
    # --------------------------------------

    def exit_program(self):
        self.save_data()
        print("\nThank you for using Library Management System!")
        print("Goodbye!")


# ==========================================
# MAIN MENU
# ==========================================

def main():

    library = Library()

    while True:

        print("\n========== LIBRARY MANAGEMENT SYSTEM ==========")
        print("1. Add Book")
        print("2. Display All Books")
        print("3. Search Book")
        print("4. Add Borrowing Request")
        print("5. Process Borrowing Request")
        print("6. View Borrowing Requests")
        print("7. View Search History")
        print("8. Go Back to Previous Search")
        print("9. Display Books Using Linked List")
        print("10. Display Books by Category")
        print("11. Test 10,000 Book Records")
        print("12. Exit")

        choice = input("\nEnter Your Choice (1-12): ").strip()

        if choice == "1":
            library.add_book()

        elif choice == "2":
            library.display_books()

        elif choice == "3":
            library.search_book()

        elif choice == "4":
            library.add_borrowing_request()

        elif choice == "5":
            library.process_borrowing_request()

        elif choice == "6":
            library.view_borrowing_requests()

        elif choice == "7":
            library.view_search_history()

        elif choice == "8":
            library.previous_search()

        elif choice == "9":
            library.display_linked_list()

        elif choice == "10":
            library.display_by_category()

        elif choice == "11":
            library.test_10000_records()

        elif choice == "12":
            library.exit_program()
            break

        else:
            print("\nInvalid choice! Please enter 1 to 12.")


# ==========================================
# PROGRAM STARTING POINT
# ==========================================

if __name__ == "__main__":
    main()
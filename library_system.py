from collections import deque

# LIBRARY BOOK SEARCH AND BORROWING SYSTEM
# Beginner Python project using six data structures.

books = {
    "BK101": {
        "title": "Python Basics",
        "author": "A. Rao",
        "category": "Science",
        "available": True
    },
    "BK102": {
        "title": "The Lost Key",
        "author": "M. Shah",
        "category": "Fiction",
        "available": True
    },
    "BK103": {
        "title": "World History",
        "author": "K. Das",
        "category": "History",
        "available": True
    }
}

book_ids = set(books.keys())       # Set: prevents duplicate book IDs
borrow_requests = deque()          # Queue: first request is processed first
search_history = []                # Stack: stores recent searches


# Linked-list node
class Node:
    def __init__(self, title):
        self.title = title
        self.next = None


def add_book():
    book_id = input("Enter book ID: ").strip().upper()

    if book_id in book_ids:
        print("This book ID already exists!")
        return

    title = input("Enter book title: ").strip()
    author = input("Enter author name: ").strip()
    category = input("Enter category: ").strip().title()

    if not book_id or not title or not author or not category:
        print("All fields are required.")
        return

    books[book_id] = {
        "title": title,
        "author": author,
        "category": category,
        "available": True
    }
    book_ids.add(book_id)
    print("Book added successfully!")


def view_books():
    print("\n--- ALL LIBRARY BOOKS ---")
    if not books:
        print("No books available.")
        return

    for book_id, details in books.items():
        status = "Available" if details["available"] else "Borrowed"
        print(f'{book_id} | {details["title"]} | {details["author"]} '
              f'| {details["category"]} | {status}')


def search_book():
    book_id = input("Enter book ID to search: ").strip().upper()
    book = books.get(book_id)       # Dictionary: quick search by ID

    if book is None:
        print("Book not found.")
    else:
        print("\nBook found!")
        print("ID:", book_id)
        print("Title:", book["title"])
        print("Author:", book["author"])
        print("Category:", book["category"])
        print("Status:", "Available" if book["available"] else "Borrowed")
        search_history.append(book_id)  # Stack: save successful search


def borrow_book():
    book_id = input("Enter book ID for borrowing: ").strip().upper()

    if book_id not in books:
        print("Book not found.")
    elif not books[book_id]["available"]:
        print("This book is already borrowed.")
    else:
        borrow_requests.append(book_id)  # Queue: add at the back
        print("Borrowing request added to queue.")


def process_request():
    if not borrow_requests:
        print("No borrowing requests waiting.")
        return

    book_id = borrow_requests.popleft()  # Queue: remove oldest request

    if books[book_id]["available"]:
        books[book_id]["available"] = False
        print("Borrowing request processed for:", books[book_id]["title"])
    else:
        print("Book is no longer available:", book_id)


def show_search_history():
    if not search_history:
        print("No search history.")
        return

    print("\n--- SEARCH HISTORY (latest first) ---")
    for book_id in reversed(search_history):
        print(book_id, "-", books[book_id]["title"])

    choice = input("Go back to previous search? (y/n): ").strip().lower()
    if choice == "y":
        latest = search_history.pop()  # Stack: remove most recent search
        print("Removed latest search:", latest)
        if search_history:
            previous = search_history[-1]
            print("Previous search:", previous, "-", books[previous]["title"])
        else:
            print("There is no previous search.")


def show_linked_list():
    first = None
    last = None

    # Create a linked list from the current book titles
    for details in books.values():
        new_node = Node(details["title"])
        if first is None:
            first = new_node
            last = new_node
        else:
            last.next = new_node
            last = new_node

    print("\n--- BOOK TITLES LINKED LIST ---")
    current = first
    while current is not None:
        print(current.title, end="")
        if current.next is not None:
            print(" -> ", end="")
        current = current.next
    print(" -> End")


def show_categories():
    categories = {}

    # Tree-like hierarchy using a dictionary inside a dictionary
    for details in books.values():
        category = details["category"]
        categories.setdefault(category, []).append(details["title"])

    print("\n--- BOOK CATEGORIES ---")
    print("Library")
    for category, titles in categories.items():
        print("  " + category)
        for title in titles:
            print("    - " + title)


def test_10000_books():
    test_books = {}
    for i in range(1, 10001):
        book_id = f"BK{i:05d}"
        test_books[book_id] = f"Book {i}"

    print("Total books:", len(test_books))
    print("Search result:", test_books.get("BK09999"))


def main():
    print("===================================")
    print(" LIBRARY BOOK SEARCH AND BORROWING ")
    print("===================================")

    while True:
        print("\n1. Add Book")
        print("2. View All Books")
        print("3. Search Book by ID")
        print("4. Add Borrowing Request")
        print("5. Process First Borrowing Request")
        print("6. View Search History / Back")
        print("7. Display Linked List")
        print("8. Display Book Categories")
        print("9. Test 10,000 Books")
        print("10. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_book()
        elif choice == "2":
            view_books()
        elif choice == "3":
            search_book()
        elif choice == "4":
            borrow_book()
        elif choice == "5":
            process_request()
        elif choice == "6":
            show_search_history()
        elif choice == "7":
            show_linked_list()
        elif choice == "8":
            show_categories()
        elif choice == "9":
            test_10000_books()
        elif choice == "10":
            print("Thank you for using Library System!")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()

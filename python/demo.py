# class Book:
#     def __init__(self, book_name, author, isbn):
#         self.book_name = book_name
#         self.author = author
#         self.isbn = isbn

#     def display_book(self):
#         print(f"\n Book Title : {self.book_name}")
#         print(f"Author     : {self.author}")
#         print(f"ISBN       : {self.isbn}")
#         print("-" * 40)


# class Library:
#     def __init__(self):
#         self.material = []

#     def insert(self, book): 
#         if any(b.isbn == book.isbn for b in self.material):
#             print(" Book with this ISBN already exists!")
#         else:
#             self.material.append(book)
#             print(" Book added successfully!")

#     def search_book(self, book_name):
#         return [book for book in self.material if book.book_name.lower() == book_name.lower()]

#     def search_author(self, author):
#         return [book for book in self.material if book.author.lower() == author.lower()]

#     def search_isbn(self, isbn):
#         return [book for book in self.material if book.isbn == isbn]

#     def show_books(self, results):
#         if results:
#             print("\n--- Search Results ---")
#             for book in results:
#                 book.display_book()
#         else:
#             print("\n No books found.")


# def main():
#     lib = Library()
#     while True:
#         print("\n Library Management System")
#         print("1. Add a Book")
#         print("2. Search by Book Title")
#         print("3. Search by Author")
#         print("4. Search by ISBN")
#         print("5. Exit")

#         try:
#             option = int(input("Enter your choice: "))
#         except ValueError:
#             print(" Invalid input! Please enter a number.")
#             continue

#         if option == 1:
#             book_name = input("Enter Book Title: ").strip()
#             author = input("Enter Author Name: ").strip()
#             isbn = input("Enter ISBN: ").strip()
#             book = Book(book_name, author, isbn)
#             lib.insert(book)

#         elif option == 2:
#             book_name = input("Enter Book Title to search: ")
#             lib.show_books(lib.search_book(book_name))

#         elif option == 3:
#             author = input("Enter Author Name to search: ")
#             lib.show_books(lib.search_author(author))

#         elif option == 4:
#             isbn = input("Enter ISBN to search: ")
#             lib.show_books(lib.search_isbn(isbn))

#         elif option == 5:
#             print(" Exiting Library System. Goodbye!")
#             break

#         else:
#             print(" Invalid choice! Please select a valid option.")


# if __name__ == "__main__":
#     main()



import json
import os

class Book:
    def __init__(self, book_name, author, isbn):
        self.book_name = book_name
        self.author = author
        self.isbn = isbn

    def display_book(self):
        print(f"\n Book Title : {self.book_name}")
        print(f" Author     : {self.author}")
        print(f" ISBN       : {self.isbn}")
        print("-" * 40)

    def to_dict(self):
        """Convert book to dictionary (for JSON saving)."""
        return {"book_name": self.book_name, "author": self.author, "isbn": self.isbn}


class Library:
    FILE_NAME = "library_data.json"

    def __init__(self):
        self.material = []
        self.load_books()

    def load_books(self):
        """Load books from JSON file if it exists."""
        if os.path.exists(self.FILE_NAME):
            with open(self.FILE_NAME, "r") as file:
                try:
                    data = json.load(file)
                    for b in data:
                        book = Book(b["book_name"], b["author"], b["isbn"])
                        self.material.append(book)
                except json.JSONDecodeError:
                    pass   
        else:
            with open(self.FILE_NAME, "w") as file:
                json.dump([], file)

    def save_books(self):
        """Save books to JSON file."""
        with open(self.FILE_NAME, "w") as file:
            json.dump([b.to_dict() for b in self.material], file, indent=4)

    def insert(self, book):
        if any(b.isbn == book.isbn for b in self.material):
            print("Book with this ISBN already exists!")
        else:
            self.material.append(book)
            self.save_books()
            print(" Book added successfully!")

    def search_book(self, book_name):
        return [b for b in self.material if b.book_name.lower() == book_name.lower()]

    def search_author(self, author):
        return [b for b in self.material if b.author.lower() == author.lower()]

    def search_isbn(self, isbn):
        return [b for b in self.material if b.isbn == isbn]

    def show_books(self, results):
        if results:
            print("\n--- Search Results ---")
            for b in results:
                b.display_book()
        else:
            print("\n No books found.")


def main():
    lib = Library()
    while True:
        print("\n Library Management System")
        print("1. Add a Book")
        print("2. Search by Book Title")
        print("3. Search by Author")
        print("4. Search by ISBN")
        print("5. Show All Books")
        print("6. Exit")

        try:
            option = int(input("Enter your choice: "))
        except ValueError:
            print(" Invalid input! Please enter a number.")
            continue

        if option == 1:
            book_name = input("Enter Book Title: ").strip()
            author = input("Enter Author Name: ").strip()
            isbn = input("Enter ISBN: ").strip()
            lib.insert(Book(book_name, author, isbn))

        elif option == 2:
            name = input("Enter Book Title to search: ")
            lib.show_books(lib.search_book(name))

        elif option == 3:
            author = input("Enter Author Name to search: ")
            lib.show_books(lib.search_author(author))

        elif option == 4:
            isbn = input("Enter ISBN to search: ")
            lib.show_books(lib.search_isbn(isbn))

        elif option == 5:
            print("\n--- All Books in Library ---")
            lib.show_books(lib.material)

        elif option == 6:
            print(" Exiting Library System. Goodbye!")
            break

        else:
            print(" Invalid choice! Please select a valid option.")


if __name__ == "__main__":
    main()

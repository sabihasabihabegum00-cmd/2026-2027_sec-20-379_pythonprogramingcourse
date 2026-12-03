"""Mini application: a simple library book tracker using OOP."""


class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self._is_borrowed = False

    def borrow(self):
        if self._is_borrowed:
            return False
        self._is_borrowed = True
        return True

    def return_book(self):
        if not self._is_borrowed:
            return False
        self._is_borrowed = False
        return True

    def status(self):
        state = "Borrowed" if self._is_borrowed else "Available"
        return f"{self.title} by {self.author} — {state}"


class Library:
    def __init__(self):
        self._books = []

    def add_book(self, book):
        self._books.append(book)

    def show_books(self):
        if not self._books:
            print("The library has no books yet.")
            return
        for number, book in enumerate(self._books, start=1):
            print(f"{number}. {book.status()}")

    def get_book(self, number):
        if 1 <= number <= len(self._books):
            return self._books[number - 1]
        return None


def main():
    library = Library()
    library.add_book(Book("The Hobbit", "J. R. R. Tolkien"))
    library.add_book(Book("Matilda", "Roald Dahl"))

    while True:
        print("\nLibrary Book Tracker")
        print("1. Show books")
        print("2. Borrow a book")
        print("3. Return a book")
        print("4. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            library.show_books()
        elif choice in ("2", "3"):
            library.show_books()
            try:
                number = int(input("Enter the book number: "))
            except ValueError:
                print("Please enter a valid number.")
                continue

            book = library.get_book(number)
            if book is None:
                print("That book number was not found.")
            elif choice == "2":
                print("Book borrowed." if book.borrow() else "That book is already borrowed.")
            else:
                print("Book returned." if book.return_book() else "That book was not borrowed.")
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Please choose an option from 1 to 4.")


if __name__ == "__main__":
    main()

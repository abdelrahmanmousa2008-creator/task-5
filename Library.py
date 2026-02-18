class Books:
    def __init__(self, title, author, isbn, available=True):
        self.title = title
        self.author = author
        self.__isbn = isbn
        self.available = available

    def display_info(self):
        status = "Yes" if self.available else "No"
        print(f"Title: {self.title}")
        print(f"Author: {self.author}")
        print(f"ISBN: {self.__isbn}")
        print(f"Available: {status}")

    def get_isbn(self):
        return self.__isbn

    def set_isbn(self, new_isbn):
        self.__isbn = new_isbn


class Member:
    def __init__(self, name, membership_id):
        self.name = name
        self.__membership_id = membership_id
        self.borrowed_books = []

    def display_info(self):
        borrowed_book = [book.title for book in self.borrowed_books]
        print(f"\nName: {self.name}")
        print(f"Membership ID: {self.__membership_id}")
        print(f"Borrowed books: {borrowed_book if borrowed_book else 'None'}")

    def borrow_book(self, book):
        if book.available:
            book.available = False
            self.borrowed_books.append(book)
            print(f"{self.name} has borrowed '{book.title}'")
        else:
            print(f"Sorry, '{book.title}' is not available")

    def return_book(self, book):
        if book in self.borrowed_books:
            book.available = True
            self.borrowed_books.remove(book)
            print(f"{self.name} has returned '{book.title}'")
        else:
            print(f"{self.name} has not borrowed '{book.title}'")

    def get_membership_id(self):
        return self.__membership_id

    def set_membership_id(self, new_id):
        self.__membership_id = new_id


class StaffMember(Member):
    def __init__(self, name, membership_id, staff_id):
        super().__init__(name, membership_id)
        self.staff_id = staff_id

    def add_book(self, library_books, book):
        library_books.append(book)
        print(f"{self.name} added '{book.title}' to the library")

    def display_info(self):
        super().display_info()
        print(f"Staff ID: {self.staff_id}")


library_books = [
    Books("A Tale of Two Cities", "Charles Dickens", "978-0547928227"),
    Books("The Hobbit", "J.R.R. Tolkien", "978-0547928210", available=False),
    Books("1984", "George Orwell", "978-0451524935"),
    Books("Harry Potter and the Sorcerer's Stone", "J.K. Rowling", "978-0590353427"),
    Books("Pride and Prejudice", "Jane Austen", "978-1503290563"),
    Books("The Great Gatsby", "F. Scott Fitzgerald", "978-0743273565", available=False),
    Books("To Kill a Mockingbird", "Harper Lee", "978-0060935467", available=False),
    Books("Moby-Dick", "Herman Melville", "978-1503280786"),
    Books("The Catcher in the Rye", "J.D. Salinger", "978-0316769488", available=False),
    Books("Brave New World", "Aldous Huxley", "978-0060850524"),
    Books("The Lord of the Rings", "J.R.R. Tolkien", "978-0544003415", available=False),
    Books("Animal Farm", "George Orwell", "978-0451526342"),
    Books("The Chronicles of Narnia", "C.S. Lewis", "978-0066238500", available=False),
    Books("Jane Eyre", "Charlotte Brontë", "978-1503278196"),
    Books("Frankenstein", "Mary Shelley", "978-0486282114", available=False)
]

member1 = Member("Ahmed", "100")
staff1 = StaffMember("Sara", "S001", "ST100")

member1.display_info()
member1.borrow_book(library_books[0])
member1.borrow_book(library_books[1])
member1.borrow_book(library_books[2])
member1.display_info()
member1.return_book(library_books[0])
member1.display_info()
member1.return_book(library_books[3])

staff1.display_info()
new_book = Books("The Alchemist", "Paulo Coelho", "978-0061122415")
staff1.add_book(library_books, new_book)

print("\nLibrary Books:")
for b in library_books:
    print(f"{b.title} - {'Available' if b.available else 'Not Available'}")

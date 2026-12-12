print("Library System!")

class Book:
    def __init__(self, title, author, is_borrowed=False):
        self.title = title
        self.author = author
        self.is_borrowed = is_borrowed

    def borrow(self):
        self.is_borrowed = True
        print(self.title, "has been borrowed.")

    def return_book(self):
        self.is_borrowed = False
        print(self.title, "has been returned.")

# giving the name of the books (b1,b2,b3)

# (b1, book 1) (b2, book 2) (b3, book 3)

b1 = Book("Harry Potter", "J.K. Rowling")
b2 = Book("Lord of the Rings", "Tolkien")
b3 = Book("Percy Jackson", "Rick Riordan")

# borrow and return code for books (b1,b2,b3)

b1.borrow()
b2.borrow()
b3.borrow()

b1.return_book()
b2.return_book()
b3.return_book()


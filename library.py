class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_borowwed = False

    def borrow(self):
        self.is_borrowed = True
        print(f"'{self.title}' by {self.author} has been borrowed.")

    def return_book(self):
        self.is_borrowed = False
        print(f"'{self.title}' by {self.author} has been returned.")

book1 = Book("1872", "george Orwell")


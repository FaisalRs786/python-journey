class library:

    def __init__(self):
        self.no_of_books = 0
        self.books = []

    def enterbook(self):
        book = input("enter book name ")
        self.books.append(book)
    
    def show_books(self):
        print("list of available books")
        for i , j in enumerate(self.books):
            print(f"Book {i+1} is {j}")

library_obj = library()
library_obj.enterbook()
library_obj.show_books()
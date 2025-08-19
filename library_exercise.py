import os 
import os
class library_management:
    
    def __init__(self):
        self.deatil_list = []

    def enter_book_detail(self):
        
        print("ENTER BOOK NAME")
        temp_book_name = input()
        self.deatil_list.append(temp_book_name)

        print("ENTER BOOK ID")
        temp_book_id = int(input())
        self.deatil_list.append(temp_book_id)

        print("ENTER BOOK AUTHOR NAME")
        temp_book_author = input()
        self.deatil_list.append(temp_book_author)


print("WELLOCME TO FAISAL LIBRARY MANAGEMENT SYSTEM")
library = library_management()
while True:
    print("WHAT YOU DO WITH THIS SYSYEM ENTER YOUR CHOICE")
    print("ENTER 1 FOR ADD NEW BOOK")
    print("ENTER 2 FOR SEE BOOKS")
    print("ENTER 3 FOR EXIT")
    choice  = int(input("ENTER YOUR CHOICE "))
    match choice:
        case 1:
            print("which category of books you want to enter in library")
            print("ENTER 1 FOR COMPUTER BOOK")
            print("ENTER 2 FOR SCIENCE BOOK")
            choice_category = int(input())
            match choice_category:
                case 1:
                    library.enter_book_detail()
                    file = open('library/computer_books.txt','a')
                    file.writelines(str(library.deatil_list) + '\n')
                    file.close()
                    os.system('pause')
                    os.system('cls')
                case 2:
                    library.enter_book_detail()
                    file = open('library/science_books.txt','a')
                    file.writelines(str(library.deatil_list) + '\n')
                    file.close()
                    os.system('pause')
                    os.system('cls')
        case 2:
            choice_read = int(input("Enter 1 for list all COMPUTER books and 2 for SCIENCE books"))
            match choice_read:
                case 1:
                    file = open('library/computer_books.txt', 'r')
                    while True:
                        book = file.readline()
                        if not book:
                            break
                        print(book)
                    os.system('pause')
                    os.system('cls')

                case 2:
                    file = open('library/science_books.txt', 'r')
                    while True:
                        book = file.readline()
                        if not book:
                            break
                        print(book)
                    os.system('pause')
                    os.system('cls')

        case 3:
            break

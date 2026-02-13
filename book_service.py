from Book import Book
from storage import save_books, delete_from_storage , load_all_books
import json
from Book import Book
import traceback

str="************************************"

def bootstrap_app():
    print("Bootstrapping the application...")
    with open ("system_preferences.json", "r+t") as file: 
        system_preferences = json.loads(file.read().strip())
        if(system_preferences['saved_count'] == 0):
            for book in system_preferences['books']:
                name,author,publication_year = book.values()
                save_books([Book(name, author, publication_year)])
                print("Books saved to Storage from System Preferences  ")
            system_preferences['saved_count'] = 1
            file.seek(0) # Move the cursor to the beginning of the file
            file.truncate() # Clear the file content
            file.write(json.dumps(system_preferences,indent=4)) # Write the updated JSON back to the file
            print("System Preferences updated with saved count.")
        else:
             print("Books are already loaded from system preferences...")

def get_book_details_from_user():
    books =[]
    while True:
        books.append(_get_book_details_from_user())
        input_choice = input("Do you want to add another book? (yes/no): ").strip().lower()
        if input_choice == 'yes':
            continue            
        elif input_choice == 'no':
            break
        else:
            print("Invalid input. Please enter 'yes' or 'no'.")
    return books

def display_book_details():
    books= load_all_books()
    print(str)
    print("** Available Books in Storage **",end="\n\n")
    count = 1
    for book in books:
        print(f"{count}).Book Name: {book.name}, Author: {book.author}, Publication Year: {book.publication_year}")
        count = count+1
    print(str)

def update_book_details_by_sno():
    while True:
        try:
            book_index = int(input("Enter the s.no of the book to update: "))
            stored_books= load_all_books()
            book = _get_book_details_from_user()
            stored_books.pop(book_index-1)
            stored_books.insert(book_index, book)
            save_books(stored_books)
        except ValueError:
            print("Invalid Number , Please try again")
            traceback.print_exc()
            update_book_details_by_sno()
    
def update_book_details():
    while True:
        try:
            user_input = int(input("Enter 1 to Update by Name \n Enter 2 to update by S.no"))
            if user_input ==1:
                update_book_details_by_name()
            elif user_input ==2:
                update_book_details_by_sno()
            else:
                raise ValueError("Invalid Number Provided")
        except ValueError :
            print("Invalid Entry , Please try again:")
            traceback.print_exc()
            update_book_details()
    


def update_book_details_by_name():
    book_name_to_update= input("Enter the name of the book to update: ")
    book = _get_book_details_from_user()
    stored_books= load_all_books()
    filtered_Books  = [loaded_book for loaded_book in stored_books if book_name_to_update == loaded_book.name]
    if len(filtered_Books)>0:
        stored_books.discard(filtered_Books[0])
        stored_books.append(book)
        save_books(stored_books , append=False)
    else:
        print("Invalid Book name.")
        input_choice = input("Do you want to try again {yes/No}:")
        if input_choice == "yes":
            update_book_details()
        else:
            pass

def _get_book_details_from_user():
    name =input("Enter book name: ")
    author =input("Enter author name: ")
    while True:
        try:
            publication_year = int(input("Enter publication year: "))
            break
        except ValueError:
            print("Invalid input. Please enter a valid year.")
    return Book(name, author, publication_year)
    
def delete_book(book_name):
    delete_from_storage(book_name)

def save_book():
    books = get_book_details_from_user()
    save_books(books)


def run_menu():
    while True:
        diplay_text ="""Please Enter 1 to Add a book \nPlease Enter 2 to update a book \nPlease Enter 3 to delete a book \nPlease Enter 4 to display all books \nPlease Enter 5 to exit the application"""
        print(diplay_text)
        try:
            input_choice = int(input("Enter your choice: "))
            if input_choice == 1:
                save_book()
                print("Books saved to Storage successfully.")
            elif input_choice == 2:
                update_book_details()
                print("Update functionality is not implemented yet.")
            elif input_choice == 3:
                book_name = input("Enter the name of the book to delete: ")
                delete_book(book_name)
                print(f"Book '{book_name}' deleted from storage successfully.")
            elif input_choice == 4:
                display_book_details()
            elif input_choice == 5:
                print("Exiting the application. Goodbye!")
                break  
            else:
                print("Invalid choice. Please enter a number between 1 and 4.")
        except Exception :
            print("Invalid input. Please enter a valid choice.")
            traceback.print_exc()


def login():
    with open ("system_preferences.json", "r+t") as file: 
        system_preferences = json.loads(file.read().strip())
        username =system_preferences['username']
        password = system_preferences['password']
    while True:
        input_username = input("Enter username :")
        input_password = input("Enter password :")
        if input_username == username and input_password == password:
            print("*************************************")
            print("*         Login Success             *")
            print("*************************************")
            break
        else:
            print("Invalid Username or password, Please try again:")
            continue
    bootstrap_app()


        

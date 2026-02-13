from Book import Book

_storage_file_name = "books_storage.txt"

def save_books(books, *,append = True):
    if not books:
        return None
    mode = 'at' if append else 'wt'
    with open(_storage_file_name, mode) as file:
        for book in books:
            file.write(f"\n{book.name}|{book.author}|{book.publication_year}")

def load_all_books():
    books =[]
    with open(_storage_file_name, 'r') as file:
        for line in file:
            if line.strip() =="":
                continue
            name,author,publication = line.split("|")
            books.append(Book(name,author,publication))
    return books


def delete_from_storage(book_name):
    books = []
    with open(_storage_file_name, 'r+') as file:
        lines = file.readlines()
        for line in lines:
            name,author,publication = line.split("|")
            books.append(Book(name,author,publication))
    for book in books:
        if book.name == book_name:
            books.remove(book)
    save_books(books, append = False)

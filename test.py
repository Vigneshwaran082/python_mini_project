class Book:
    def __init__(self, name,author,publication_year):
        self.name = name
        self.author = author
        self.publication_year = publication_year

    def display_info(self):
        print(f"Book Name: {self.name}")
        print(f"Author: {self.author}")
        print(f"Publication Year: {self.publication_year}")


books = [Book("Java 8 Programming Black Book", "Holzner, Steven", 2000),
         Book("Core Python Programming", "Nageswara Rao", 2021)]

for book in books:
    book.display_info()
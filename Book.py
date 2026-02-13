class Book:
    def __init__(self, name,author,publication_year):
        self.name = name
        self.author = author
        self.publication_year = publication_year

    def display_info(self):
        print(f"Book Name: {self.name}")
        print(f"Author: {self.author}")
        print(f"Publication Year: {self.publication_year}")

    def __str__(self):
        return f"{self.name} {self.author} {self.publication_year}"
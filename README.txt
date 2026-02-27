This project is a Book Management System - a console-based application for managing a personal or organizational book library.


Project Overview

Purpose: This is a command-line book inventory management system that allows users to maintain a digital catalog of books with full
CRUD (Create, Read, Update, Delete) operations.

Key Features:

 1 User Authentication: Secure login system using credentials stored in system_preferences.json
 2 Book Catalog Management:
    • Add new books (single or multiple)
    • View all books in a formatted list
    • Update existing book details (by name or serial number)
    • Delete books from the catalog
 3 Persistent Storage: Books are stored in books_storage.txt file for data persistence between sessions
 4 Data Import: Can bootstrap the system with pre-configured books from system_preferences.json
 5 Interactive Menu System: User-friendly console interface with numbered menu options

Book Information Tracked:

 • Book Name
 • Author
 • Publication Year

Target Users: This appears to be designed for:

 • Personal book collectors
 • Small libraries
 • Bookstore inventory management
 • Educational institutions managing book collections

Architecture: The project follows a modular design with separate concerns:

 • Book.py: Book data model
 • storage.py: File I/O operations
 • book_service.py: Business logic and user interface
 • main.py: Application entry point

This is essentially a simple but functional library management system that could be used by anyone who wants to digitally organize
and track their book collection without needing a complex database system.


WORK-FLOWS:
----------

Main Application Workflow

 1 Application Startup (main.py → main())
    • User authentication via login
    • Display existing books
    • Launch interactive menu


Authentication Workflow

 2 User Login (book_service.py → login())
    • Reads credentials from system_preferences.json
    • Prompts user for username/password
    • Validates credentials and allows access
    • Triggers application bootstrapping


Application Initialization Workflow

 3 Bootstrap Application (book_service.py → bootstrap_app())
    • Checks if books from system preferences have been loaded
    • If not loaded, imports books from system_preferences.json to storage
    • Updates saved count to prevent duplicate loading


Book Management Workflows

Adding Books

 4 Add Single/Multiple Books (book_service.py → save_book() → get_book_details_from_user())
    • Collects book details (name, author, publication year)
    • Allows adding multiple books in sequence
    • Saves books to storage

Viewing Books

 5 Display All Books (book_service.py → display_book_details())
    • Loads all books from storage
    • Displays formatted list with serial numbers

Updating Books

 6 Update Book by Name (book_service.py → update_book_details_by_name())
    • Search for book by name
    • Replace with new book details
    • Handle invalid book names
 7 Update Book by Serial Number (book_service.py → update_book_details_by_sno())
    • Select book by serial number from displayed list
    • Replace with new book details
    • Handle invalid serial numbers

Deleting Books

 8 Delete Book (book_service.py → delete_book())
    • Remove book from storage by name


Interactive Menu Workflow

  9 Main Menu System (book_service.py → run_menu())
     • Displays menu options (1-5)
     • Routes to appropriate workflows:
        • Option 1: Add books
        • Option 2: Update books
        • Option 3: Delete books
        • Option 4: Display all books
        • Option 5: Exit application
     • Handles invalid input with error messages


Supporting Workflows

 10 Book Detail Collection (book_service.py → _get_book_details_from_user())
     • Private helper function to collect book information
     • Validates publication year as integer
     • Returns Book object

The project appears to be a console-based Book Management System with persistent storage, user authentication, and full CRUD (Create,
Read, Update, Delete) operations for book records.
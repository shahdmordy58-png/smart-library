"""
Domain model for the Smart Library Management System.

Book is an abstract base class; PrintedBook and EBook are the two concrete
kinds the library holds. Reader tracks what one person has borrowed, and
Library is the in-memory catalogue that ties books and readers together.
"""

from abc import ABC, abstractmethod


class Book(ABC):

    def __init__(self, title, author, category):
        """Store the book details. Every book starts out available."""
        self.title = title
        self.author = author
        self.category = category
        # Encapsulation
        self.__available = True

    @property
    def available(self):
        """Whether the book can be borrowed right now."""
        return self.__available

    @available.setter
    def available(self, value):
        """Mark the book as borrowed or available again."""
        self.__available = value

    @abstractmethod
    def display_info(self):
        """Return one line describing the book and its status."""
        pass


# =========================================================
# INHERITANCE
# =========================================================


class PrintedBook(Book):

    def display_info(self):
        """Describe a printed copy and its status."""
        status = "Available" if self.available else "Borrowed"
        return (
            f"{self.title} | "
            f"{self.author} | "
            f"{self.category} | "
            f"Printed | "
            f"{status}"
        )


class EBook(Book):

    def display_info(self):
        """Describe an e-book and its status."""
        status = "Available" if self.available else "Borrowed"
        return (
            f"{self.title} | "
            f"{self.author} | "
            f"{self.category} | "
            f"E-Book | "
            f"{status}"
        )


# =========================================================
# READER CLASS
# =========================================================


class Reader:

    def __init__(self, name, reader_id):
        """Create a reader with an empty borrowing history."""
        self.name = name
        self.reader_id = reader_id
        self.borrowed_books = []
        self.books_read = 0
        self.interests = {}

    def borrow_book(self, book):
        """Take the book if it is available. Returns True on success."""
        if book.available:
            book.available = False
            self.borrowed_books.append(book)
            self.books_read += 1
            if book.category in self.interests:
                self.interests[book.category] += 1
            else:
                self.interests[book.category] = 1
            return True
        return False

    def return_book(self, book):
        """Give the book back. Returns True when this reader had it."""
        if book in self.borrowed_books:
            self.borrowed_books.remove(book)
            book.available = True
            return True
        return False

    def favorite_category(self):
        """The category this reader borrows most, or "No favorite yet"."""
        if not self.interests:
            return "No favorite yet"
        return max(self.interests, key=self.interests.get)


# =========================================================
# LIBRARY CLASS
# =========================================================


class Library:

    def __init__(self):
        """Start with an empty shelf and no readers."""
        self.books = []
        self.readers = []

    # ---------------- BOOK CRUD ----------------

    def add_book(self, book):
        """Put a book into the catalogue."""
        self.books.append(book)

    def delete_book(self, title):
        """Remove a book by title. Refuses while it is on loan."""
        for book in self.books:
            if book.title.lower() == title.lower():
                if not book.available:
                    return False
                self.books.remove(book)
                return True
        return False

    def search_book(self, keyword):
        """Books whose title contains the keyword, case insensitive."""
        results = []
        for book in self.books:
            if keyword.lower() in book.title.lower():
                results.append(book)
        return results

    # ---------------- READERS ----------------

    def add_reader(self, reader):
        """Register a new reader."""
        self.readers.append(reader)

    def find_reader(self, reader_id):
        """Look a reader up by ID, or None if nobody has it."""
        for reader in self.readers:
            if reader.reader_id == reader_id:
                return reader
        return None

    # ---------------- TOP READER ----------------

    def top_reader(self):
        """The reader who has borrowed the most books, or None."""
        if not self.readers:
            return None
        return max(self.readers, key=lambda reader: reader.books_read)

    # ---------------- RECOMMENDATIONS ----------------

    def recommendations(self, reader):
        """Available books in the reader favourite category."""
        category = reader.favorite_category()
        if category == "No favorite yet":
            return []
        results = []
        for book in self.books:
            if book.category == category and book.available:
                results.append(book)
        return results

    # ---------------- COMMUNITY DAY ----------------

    def community_day(self):
        """Most popular favourite category across readers, or None."""
        category_count = {}
        for reader in self.readers:
            category = reader.favorite_category()
            if category != "No favorite yet":
                if category in category_count:
                    category_count[category] += 1
                else:
                    category_count[category] = 1
        if not category_count:
            return None
        return max(category_count, key=category_count.get)

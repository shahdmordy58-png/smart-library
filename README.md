# Smart Library

A small library management system built with Python and Tkinter. It keeps a
catalogue of books and readers, handles borrowing and returning, and suggests
books to a reader based on what they have borrowed before.

Built as a course project for object-oriented programming, then cleaned up and
split into modules.

## What it does

- **Dashboard** with live counts: books, readers, borrowed books, available books.
- **Books page**: add a printed book or an e-book, edit it, delete it. A book
  that is currently borrowed cannot be deleted.
- **Readers page**: add a reader and see how many books each one has read.
- **Borrow / return**: pick a reader, pick an available book, and the book's
  status and the reader's history update together.
- **Search**: find books by title.
- **Top reader**: the reader with the most borrowed books.
- **Recommendations**: the categories a reader borrows most, and which available
  books fall into them.
- **Community day**: the most popular category across all readers, offered as a
  theme for a library event.

## Object-oriented design

| Piece | Role |
| --- | --- |
| `Book` | Abstract base class: title, author, category, availability, and an abstract `display_info()`. |
| `PrintedBook`, `EBook` | Two subclasses that describe themselves differently. |
| `Reader` | One member: borrowed books, books read, and a per-category interest count. Owns `borrow_book()` and `return_book()`. |
| `Library` | The catalogue: add, delete and search books, add and look up readers, compute the top reader, recommendations and the community day category. |

Availability is stored in a private attribute (`__available`) and reached through
a property, so a book cannot be set to an invalid state from outside.

## Project structure

```
smart-library/
├── main.py      # entry point
├── models.py    # Book, PrintedBook, EBook, Reader, Library
├── gui.py       # the Tkinter window and its pages
└── README.md
```

## Running it

```
python main.py
```

Python 3 with Tkinter is the only requirement, and Tkinter ships with the
standard Windows and macOS installers. On Linux you may need `sudo apt install
python3-tk`.

The app starts with a few sample books and readers so every page has something
to show. Data lives in memory while the program runs; closing it resets the
catalogue.

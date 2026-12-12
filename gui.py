"""
Tkinter interface for the Smart Library Management System.

The window is a fixed sidebar plus a content area. Each sidebar button swaps
the content area for one page: dashboard, books, readers, borrow, return,
search, recommendations and community day.
"""

import tkinter as tk
from tkinter import ttk, messagebox, simpledialog

from models import EBook, Library, PrintedBook, Reader

# =========================================================
# COLORS - DARK THEME
# =========================================================

BG = "#0F172A"  # Main background
SIDEBAR = "#111827"  # Sidebar
CARD = "#1E293B"  # Cards
CARD2 = "#273449"  # Secondary cards
TEXT = "#F8FAFC"  # White text
MUTED = "#94A3B8"  # Gray text
PURPLE = "#7C3AED"  # Main purple
PURPLE_DARK = "#5B21B6"
BLUE = "#2563EB"
GREEN = "#10B981"
RED = "#DC2626"
ORANGE = "#F59E0B"
BORDER = "#334155"


# =========================================================
# ABSTRACT BOOK CLASS
# =========================================================


class LibraryGUI:

    def __init__(self, root):

        self.root = root
        self.root.title("Smart Library Management System")
        self.root.geometry("1150x720")
        self.root.minsize(1000, 650)
        self.root.configure(bg=BG)
        self.library = Library()
        self.create_sample_data()
        self.create_styles()
        self.create_layout()
        self.show_dashboard()

    # =====================================================
    # SAMPLE DATA
    # =====================================================

    def create_sample_data(self):

        self.library.add_book(
            PrintedBook("Python Basics", "Ahmed Hassan", "Programming")
        )
        self.library.add_book(EBook("Artificial Intelligence", "Sara Ali", "AI"))
        self.library.add_book(
            PrintedBook("Data Science", "Omar Mohamed", "Data Science")
        )
        self.library.add_book(EBook("Machine Learning", "Mona Khaled", "AI"))
        self.library.add_book(PrintedBook("Harry Potter", "J.K. Rowling", "Fantasy"))
        self.library.add_book(EBook("Deep Learning", "Ian Goodfellow", "AI"))
        # Readers
        reader1 = Reader("Shahd", "R001")
        reader2 = Reader("Malak", "R002")
        reader3 = Reader("Omar", "R003")
        self.library.add_reader(reader1)
        self.library.add_reader(reader2)
        self.library.add_reader(reader3)

    # =====================================================
    # DARK TREEVIEW STYLE
    # =====================================================

    def create_styles(self):

        style = ttk.Style()
        style.theme_use("clam")
        style.configure(
            "Treeview",
            background=CARD,
            foreground=TEXT,
            fieldbackground=CARD,
            bordercolor=BORDER,
            rowheight=38,
            font=("Arial", 11),
        )
        style.configure(
            "Treeview.Heading",
            background=PURPLE_DARK,
            foreground="white",
            font=("Arial", 11, "bold"),
            padding=10,
        )
        style.map(
            "Treeview",
            background=[("selected", PURPLE)],
            foreground=[("selected", "white")],
        )
        style.configure(
            "Vertical.TScrollbar",
            background=CARD2,
            troughcolor=BG,
            bordercolor=BG,
            arrowcolor=TEXT,
        )

    # =====================================================
    # MAIN LAYOUT
    # =====================================================

    def create_layout(self):

        # ---------------- SIDEBAR ----------------
        self.sidebar = tk.Frame(self.root, bg=SIDEBAR, width=245)
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)
        # Logo
        logo = tk.Label(
            self.sidebar,
            text="📚\nSMART\nLIBRARY",
            bg=SIDEBAR,
            fg=TEXT,
            font=("Arial", 23, "bold"),
            pady=20,
        )
        logo.pack()
        # Small line
        line = tk.Frame(self.sidebar, bg=PURPLE, height=3)
        line.pack(fill="x", padx=25, pady=(0, 15))
        # Buttons
        self.create_side_button("🏠   Dashboard", self.show_dashboard)
        self.create_side_button("📚   Books", self.show_books)
        self.create_side_button("👤   Readers", self.show_readers)
        self.create_side_button("➕   Add Book", self.add_book)
        self.create_side_button("👤   Add Reader", self.add_reader)
        self.create_side_button("📖   Borrow Book", self.borrow_book)
        self.create_side_button("↩   Return Book", self.return_book)
        self.create_side_button("🔎   Search", self.search_book)
        self.create_side_button("⭐   Top Reader", self.top_reader)
        self.create_side_button("💡   Recommendations", self.recommendations)
        self.create_side_button("👥   Community Day", self.community_day)
        # Exit
        exit_button = tk.Button(
            self.sidebar,
            text="❌   Exit",
            command=self.root.destroy,
            bg=RED,
            fg="white",
            activebackground="#991B1B",
            activeforeground="white",
            relief="flat",
            font=("Arial", 11, "bold"),
            pady=11,
            cursor="hand2",
        )
        exit_button.pack(side="bottom", fill="x", padx=15, pady=18)
        # ---------------- MAIN AREA ----------------
        self.main_area = tk.Frame(self.root, bg=BG)
        self.main_area.pack(side="right", fill="both", expand=True)

    # =====================================================
    # SIDEBAR BUTTON
    # =====================================================

    def create_side_button(self, text, command):

        button = tk.Button(
            self.sidebar,
            text=text,
            command=command,
            bg=SIDEBAR,
            fg="#CBD5E1",
            activebackground=PURPLE_DARK,
            activeforeground="white",
            relief="flat",
            anchor="w",
            font=("Arial", 11),
            padx=20,
            pady=10,
            cursor="hand2",
        )
        button.pack(fill="x", padx=10, pady=2)

    # =====================================================
    # CLEAR MAIN AREA
    # =====================================================

    def clear_main(self):

        for widget in self.main_area.winfo_children():
            widget.destroy()

    # =====================================================
    # PAGE TITLE
    # =====================================================

    def page_title(self, title, subtitle=""):

        title_label = tk.Label(
            self.main_area, text=title, bg=BG, fg=TEXT, font=("Arial", 28, "bold")
        )
        title_label.pack(anchor="w", padx=35, pady=(30, 3))
        if subtitle:
            subtitle_label = tk.Label(
                self.main_area, text=subtitle, bg=BG, fg=MUTED, font=("Arial", 11)
            )
            subtitle_label.pack(anchor="w", padx=35, pady=(0, 25))

    # =====================================================
    # DASHBOARD
    # =====================================================

    def show_dashboard(self):

        self.clear_main()
        self.page_title("Dashboard", "Welcome to your Smart Library")
        total_books = len(self.library.books)
        total_readers = len(self.library.readers)
        borrowed = 0
        for book in self.library.books:
            if not book.available:
                borrowed += 1
        available = total_books - borrowed
        # Cards frame
        cards_frame = tk.Frame(self.main_area, bg=BG)
        cards_frame.pack(fill="x", padx=28)
        self.create_card(cards_frame, "📚", "TOTAL BOOKS", total_books, PURPLE, 0)
        self.create_card(cards_frame, "👤", "READERS", total_readers, BLUE, 1)
        self.create_card(cards_frame, "📖", "BORROWED", borrowed, ORANGE, 2)
        self.create_card(cards_frame, "✓", "AVAILABLE", available, GREEN, 3)
        # Information panel
        panel = tk.Frame(
            self.main_area, bg=CARD, highlightbackground=BORDER, highlightthickness=1
        )
        panel.pack(fill="both", expand=True, padx=30, pady=30)
        tk.Label(
            panel,
            text="✨ Smart Library Features",
            bg=CARD,
            fg=TEXT,
            font=("Arial", 19, "bold"),
        ).pack(anchor="w", padx=25, pady=(25, 15))
        features = [
            "📚  Complete Book Management",
            "👤  Reader Management",
            "📖  Borrow & Return System",
            "⭐  Reader of the Month",
            "💡  Smart Recommendations",
            "👥  Community Day",
            "🧠  Object-Oriented Programming",
        ]
        for feature in features:
            tk.Label(
                panel,
                text=feature,
                bg=CARD,
                fg="#CBD5E1",
                font=("Arial", 12),
                anchor="w",
            ).pack(anchor="w", padx=35, pady=5)

    # =====================================================
    # DASHBOARD CARD
    # =====================================================

    def create_card(self, parent, icon, title, value, accent, column):

        card = tk.Frame(
            parent,
            bg=CARD,
            width=190,
            height=135,
            highlightbackground=BORDER,
            highlightthickness=1,
        )
        card.grid(row=0, column=column, padx=7, sticky="nsew")
        parent.grid_columnconfigure(column, weight=1)
        card.pack_propagate(False)
        # Accent line
        line = tk.Frame(card, bg=accent, height=4)
        line.pack(fill="x")
        tk.Label(card, text=icon, bg=CARD, fg=accent, font=("Arial", 25)).pack(
            pady=(10, 0)
        )
        tk.Label(
            card, text=str(value), bg=CARD, fg=TEXT, font=("Arial", 22, "bold")
        ).pack()
        tk.Label(card, text=title, bg=CARD, fg=MUTED, font=("Arial", 10, "bold")).pack()

    # =====================================================
    # SHOW BOOKS
    # =====================================================

    def show_books(self):

        self.clear_main()
        self.page_title("📚 Books Library", "Manage all books in your library")
        table_frame = tk.Frame(
            self.main_area, bg=CARD, highlightbackground=BORDER, highlightthickness=1
        )
        table_frame.pack(fill="both", expand=True, padx=30, pady=(0, 15))
        columns = ("Title", "Author", "Category", "Type", "Status")
        tree = ttk.Treeview(table_frame, columns=columns, show="headings")
        for column in columns:
            tree.heading(column, text=column)
            tree.column(column, width=160, anchor="center")
        for book in self.library.books:
            if isinstance(book, PrintedBook):
                book_type = "Printed"
            else:
                book_type = "E-Book"
            if book.available:
                status = "Available"
            else:
                status = "Borrowed"
            tree.insert(
                "",
                "end",
                values=(book.title, book.author, book.category, book_type, status),
            )
        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=tree.yview,
            style="Vertical.TScrollbar",
        )
        tree.configure(yscrollcommand=scrollbar.set)
        tree.pack(side="left", fill="both", expand=True, padx=10, pady=10)
        scrollbar.pack(side="right", fill="y", pady=10)
        # Buttons
        buttons = tk.Frame(self.main_area, bg=BG)
        buttons.pack(pady=(0, 20))
        tk.Button(
            buttons,
            text="✏  Edit Book",
            command=self.edit_book,
            bg=BLUE,
            fg="white",
            activebackground="#1D4ED8",
            relief="flat",
            font=("Arial", 11, "bold"),
            padx=25,
            pady=9,
            cursor="hand2",
        ).pack(side="left", padx=8)
        tk.Button(
            buttons,
            text="🗑  Delete Book",
            command=self.delete_book,
            bg=RED,
            fg="white",
            activebackground="#991B1B",
            relief="flat",
            font=("Arial", 11, "bold"),
            padx=25,
            pady=9,
            cursor="hand2",
        ).pack(side="left", padx=8)

    # =====================================================
    # ADD BOOK
    # =====================================================

    def add_book(self):

        title = simpledialog.askstring("Add Book", "Enter book title:")
        if not title:
            return
        author = simpledialog.askstring("Add Book", "Enter author:")
        if not author:
            return
        category = simpledialog.askstring("Add Book", "Enter category:")
        if not category:
            return
        book_type = simpledialog.askstring("Add Book", "Enter type: Printed / EBook")
        if not book_type:
            return
        if book_type.lower() == "ebook":
            book = EBook(title, author, category)
        else:
            book = PrintedBook(title, author, category)
        self.library.add_book(book)
        messagebox.showinfo("Success", "📚 Book added successfully!")
        self.show_books()

    # =====================================================
    # EDIT BOOK
    # =====================================================

    def edit_book(self):

        title = simpledialog.askstring("Edit Book", "Enter current book title:")
        if not title:
            return
        book = None
        for b in self.library.books:
            if b.title.lower() == title.lower():
                book = b
                break
        if book is None:
            messagebox.showerror("Error", "Book not found!")
            return
        new_title = simpledialog.askstring(
            "Edit Book", "New title:", initialvalue=book.title
        )
        if new_title:
            book.title = new_title
        new_author = simpledialog.askstring(
            "Edit Book", "New author:", initialvalue=book.author
        )
        if new_author:
            book.author = new_author
        new_category = simpledialog.askstring(
            "Edit Book", "New category:", initialvalue=book.category
        )
        if new_category:
            book.category = new_category
        messagebox.showinfo("Updated", "✨ Book updated successfully!")
        self.show_books()

    # =====================================================
    # DELETE BOOK
    # =====================================================

    def delete_book(self):

        title = simpledialog.askstring("Delete Book", "Enter book title:")
        if not title:
            return
        confirm = messagebox.askyesno(
            "Confirm Delete", "Are you sure you want to delete this book?"
        )
        if not confirm:
            return
        if self.library.delete_book(title):
            messagebox.showinfo("Deleted", "🗑 Book deleted successfully!")
        else:
            messagebox.showerror("Error", "Book not found or currently borrowed.")
        self.show_books()

    # =====================================================
    # ADD READER
    # =====================================================

    def add_reader(self):

        name = simpledialog.askstring("Add Reader", "Enter reader name:")
        if not name:
            return
        reader_id = simpledialog.askstring("Add Reader", "Enter reader ID:")
        if not reader_id:
            return
        if self.library.find_reader(reader_id):
            messagebox.showerror("Error", "Reader ID already exists!")
            return
        reader = Reader(name, reader_id)
        self.library.add_reader(reader)
        messagebox.showinfo("Success", "👤 Reader added successfully!")
        self.show_readers()

    # =====================================================
    # SHOW READERS
    # =====================================================

    def show_readers(self):

        self.clear_main()
        self.page_title("👤 Library Readers", "View reader activity and interests")
        table_frame = tk.Frame(
            self.main_area, bg=CARD, highlightbackground=BORDER, highlightthickness=1
        )
        table_frame.pack(fill="both", expand=True, padx=30, pady=10)
        columns = ("Name", "ID", "Books Read", "Favorite Category")
        tree = ttk.Treeview(table_frame, columns=columns, show="headings")
        for column in columns:
            tree.heading(column, text=column)
            tree.column(column, width=190, anchor="center")
        for reader in self.library.readers:
            tree.insert(
                "",
                "end",
                values=(
                    reader.name,
                    reader.reader_id,
                    reader.books_read,
                    reader.favorite_category(),
                ),
            )
        tree.pack(fill="both", expand=True, padx=10, pady=10)

    # =====================================================
    # BORROW BOOK
    # =====================================================

    def borrow_book(self):

        reader_id = simpledialog.askstring("Borrow Book", "Enter reader ID:")
        if not reader_id:
            return
        reader = self.library.find_reader(reader_id)
        if reader is None:
            messagebox.showerror("Error", "Reader not found!")
            return
        title = simpledialog.askstring("Borrow Book", "Enter book title:")
        if not title:
            return
        for book in self.library.books:
            if book.title.lower() == title.lower():
                if reader.borrow_book(book):
                    messagebox.showinfo(
                        "Success", f"📖 {reader.name} borrowed " f"{book.title}"
                    )
                else:
                    messagebox.showerror("Error", "This book is already borrowed!")
                self.show_dashboard()
                return
        messagebox.showerror("Error", "Book not found!")

    # =====================================================
    # RETURN BOOK
    # =====================================================

    def return_book(self):

        reader_id = simpledialog.askstring("Return Book", "Enter reader ID:")
        if not reader_id:
            return
        reader = self.library.find_reader(reader_id)
        if reader is None:
            messagebox.showerror("Error", "Reader not found!")
            return
        title = simpledialog.askstring("Return Book", "Enter book title:")
        if not title:
            return
        for book in self.library.books:
            if book.title.lower() == title.lower():
                if reader.return_book(book):
                    messagebox.showinfo(
                        "Success", f"↩ {book.title} returned successfully!"
                    )
                else:
                    messagebox.showerror(
                        "Error", "This reader did not borrow this book."
                    )
                self.show_dashboard()
                return
        messagebox.showerror("Error", "Book not found!")

    # =====================================================
    # SEARCH
    # =====================================================

    def search_book(self):

        keyword = simpledialog.askstring("Search Book", "Enter book title or keyword:")
        if not keyword:
            return
        results = self.library.search_book(keyword)
        if not results:
            messagebox.showinfo("Search", "🔎 No books found.")
            return
        text = "🔎 SEARCH RESULTS\n\n"
        for book in results:
            status = "Available" if book.available else "Borrowed"
            text += (
                f"📚 {book.title}\n"
                f"Author: {book.author}\n"
                f"Category: {book.category}\n"
                f"Status: {status}\n\n"
            )
        messagebox.showinfo("Search Results", text)

    # =====================================================
    # TOP READER
    # =====================================================

    def top_reader(self):

        reader = self.library.top_reader()
        if reader is None:
            messagebox.showinfo("Top Reader", "No readers available.")
            return
        messagebox.showinfo(
            "⭐ Reader of the Month",
            f"🏆 READER OF THE MONTH\n\n"
            f"Name: {reader.name}\n"
            f"ID: {reader.reader_id}\n"
            f"Books Read: {reader.books_read}\n"
            f"Favorite Category: "
            f"{reader.favorite_category()}",
        )

    # =====================================================
    # RECOMMENDATIONS
    # =====================================================

    def recommendations(self):

        reader_id = simpledialog.askstring("Recommendations", "Enter reader ID:")
        if not reader_id:
            return
        reader = self.library.find_reader(reader_id)
        if reader is None:
            messagebox.showerror("Error", "Reader not found!")
            return
        books = self.library.recommendations(reader)
        if not books:
            messagebox.showinfo(
                "Recommendations",
                "💡 No recommendations available yet.\n" "Borrow some books first!",
            )
            return
        text = (
            f"💡 SMART RECOMMENDATIONS\n\n"
            f"Reader: {reader.name}\n"
            f"Favorite Category: "
            f"{reader.favorite_category()}\n\n"
        )
        for book in books:
            text += f"📚 {book.title}\n" f"Author: {book.author}\n\n"
        messagebox.showinfo("Smart Recommendations", text)

    # =====================================================
    # COMMUNITY DAY
    # =====================================================

    def community_day(self):

        category = self.library.community_day()
        if category is None:
            messagebox.showinfo("Community Day", "Not enough reader activity yet.")
            return
        messagebox.showinfo(
            "👥 Community Day",
            f"🎉 COMMUNITY DAY\n\n"
            f"Suggested Theme:\n\n"
            f"✨ {category} DAY ✨\n\n"
            f"This category is the most popular "
            f"among library readers.",
        )


# =========================================================

"""
Entry point for the Smart Library Management System.

Run with:  python main.py
"""

import tkinter as tk

from gui import LibraryGUI


def main():
    root = tk.Tk()
    LibraryGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()

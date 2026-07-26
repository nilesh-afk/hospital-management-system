"""
Apex Care HMS — Enterprise Entry Point.
Initializes the database, launches Tkinter root, and starts the application.
"""
import tkinter as tk
from app.database.db_manager import DatabaseManager
from app.ui.main_window import MainWindow


def main():
    db_manager = DatabaseManager()
    root = tk.Tk()
    root.withdraw()  # Hidden until login succeeds
    app = MainWindow(root, db_manager)
    root.mainloop()


if __name__ == "__main__":
    main()

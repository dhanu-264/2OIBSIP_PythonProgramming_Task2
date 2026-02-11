import tkinter as tk
from gui_app import BMICalculatorApp
from database import init_db


def main():
    init_db()

    root = tk.Tk()
    app = BMICalculatorApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()

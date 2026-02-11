import tkinter as tk
from tkinter import messagebox

import matplotlib.pyplot as plt

from bmi_logic import calculate_bmi, bmi_category
from database import save_record, fetch_records


class BMICalculatorApp:

    def __init__(self, root):
        self.root = root
        self.root.title("BMI Calculator Software")
        self.root.geometry("420x500")

        self.build_ui()

    def build_ui(self):
        tk.Label(self.root, text="BMI Calculator",
                 font=("Arial", 20, "bold")).pack(pady=15)

        tk.Label(self.root, text="Enter Name:").pack()
        self.entry_name = tk.Entry(self.root)
        self.entry_name.pack()

        tk.Label(self.root, text="Enter Weight (kg):").pack()
        self.entry_weight = tk.Entry(self.root)
        self.entry_weight.pack()

        tk.Label(self.root, text="Enter Height (m):").pack()
        self.entry_height = tk.Entry(self.root)
        self.entry_height.pack()

        tk.Button(self.root, text="Calculate BMI",
                  command=self.calculate,
                  bg="green", fg="white",
                  font=("Arial", 12)).pack(pady=15)

        self.result_label = tk.Label(self.root,
                                     text="Your BMI Result will appear here",
                                     font=("Arial", 12))
        self.result_label.pack(pady=10)

        tk.Button(self.root, text="View History",
                  command=self.view_history).pack(pady=5)

        tk.Button(self.root, text="Show BMI Trend Graph",
                  command=self.show_graph).pack(pady=5)

        tk.Button(self.root, text="Exit",
                  command=self.root.quit,
                  bg="red", fg="white").pack(pady=20)

    def calculate(self):
        try:
            name = self.entry_name.get()
            weight = float(self.entry_weight.get())
            height = float(self.entry_height.get())

            if name.strip() == "":
                messagebox.showerror("Error", "Name is required!")
                return

            if weight <= 0 or height <= 0:
                messagebox.showerror("Error", "Height and Weight must be positive!")
                return

            bmi = calculate_bmi(weight, height)
            category = bmi_category(bmi)

            self.result_label.config(
                text=f"BMI: {bmi:.2f} ({category})"
            )

            save_record(name, weight, height, bmi, category)

        except ValueError:
            messagebox.showerror("Invalid Input", "Enter valid numbers!")

    def view_history(self):
        records = fetch_records()

        if len(records) == 0:
            messagebox.showinfo("No Data", "No BMI records available.")
            return

        history_window = tk.Toplevel(self.root)
        history_window.title("BMI History")

        text = tk.Text(history_window, width=60, height=20)
        text.pack()

        text.insert(tk.END, "------ BMI History Records ------\n\n")

        for row in records:
            text.insert(
                tk.END,
                f"Name: {row[0]} | BMI: {row[1]:.2f} | {row[2]} | Date: {row[3]}\n"
            )

    def show_graph(self):
        records = fetch_records()

        if len(records) == 0:
            messagebox.showinfo("No Data", "No records found for graph.")
            return

        dates = [r[3] for r in records][::-1]
        bmis = [r[1] for r in records][::-1]

        plt.plot(dates, bmis, marker="o")
        plt.xticks(rotation=45)
        plt.title("BMI Trend Analysis")
        plt.xlabel("Date")
        plt.ylabel("BMI Value")
        plt.tight_layout()
        plt.show()

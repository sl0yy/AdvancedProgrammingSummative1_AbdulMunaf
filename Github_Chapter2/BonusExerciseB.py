# Exercise B: Age Calculator

import tkinter as tk
from datetime import date
from tkinter import messagebox

root = tk.Tk()
root.title("Age Calculator")
root.geometry("300x200")
root.resizable(False, False)

tk.Label(root, text="Enter your Date of Birth (DD/MM/YYYY):").pack(pady=(15, 5))
dob_entry = tk.Entry(root, width=20)
dob_entry.pack(pady=5)

result_label = tk.Label(root, text="Your age will appear here.", font=("Arial", 11))
result_label.pack(pady=15)

def calculate_age():
    try:
        dob_str = dob_entry.get().strip()
        day, month, year = map(int, dob_str.split("/"))
        dob = date(year, month, day)
        today = date.today()

        age = today.year - dob.year
        if (today.month, today.day) < (dob.month, dob.day):
            age -= 1

        result_label.config(text=f"Your age is {age} years.")
    except Exception:
        messagebox.showerror("Error", "Please enter a valid date (DD/MM/YYYY).")

tk.Button(root, text="Calculate Age", command=calculate_age).pack(pady=5)

def clear():
    dob_entry.delete(0, tk.END)
    result_label.config(text="Your age will appear here.")

tk.Button(root, text="Clear", command=clear).pack(pady=5)

root.mainloop()

# Exercise A: Temperature Converter

import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Temperature Converter")
root.geometry("320x220")
root.resizable(False, False)

tk.Label(root, text="Enter Temperature:").pack(pady=(10, 5))
temp_entry = tk.Entry(root, width=20)
temp_entry.pack(pady=5)

choice = tk.StringVar(value="CtoF")

# radio buttons to pick conversion direction
tk.Radiobutton(root, text="Celsius → Fahrenheit", variable=choice, value="CtoF").pack()
tk.Radiobutton(root, text="Fahrenheit → Celsius", variable=choice, value="FtoC").pack()

result_label = tk.Label(root, text="Result: ", font=("Arial", 12, "bold"))
result_label.pack(pady=15)

def convert():
    try:
        t = float(temp_entry.get())
        if choice.get() == "CtoF":
            res = (t * 9/5) + 32
            unit = "°F"
        else:
            res = (t - 32) * 5/9
            unit = "°C"
        result_label.config(text=f"Result: {round(res, 2)} {unit}")
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number.")

tk.Button(root, text="Convert", width=10, command=convert).pack(pady=5)

def clear():
    temp_entry.delete(0, tk.END)
    result_label.config(text="Result: ")

tk.Button(root, text="Clear", width=10, command=clear).pack(pady=5)

root.mainloop()

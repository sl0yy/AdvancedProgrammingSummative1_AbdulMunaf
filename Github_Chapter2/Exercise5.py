# Exercise 5: Calculator GUI

import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Simple Calculator")
root.geometry("320x300")
root.resizable(False, False)

# entries for numbers
tk.Label(root, text="Enter first number:").pack(pady=(10, 0))
num1_entry = tk.Entry(root)
num1_entry.pack(pady=5)

tk.Label(root, text="Enter second number:").pack(pady=(10, 0))
num2_entry = tk.Entry(root)
num2_entry.pack(pady=5)

result_label = tk.Label(root, text="Result: ", font=("Arial", 12, "bold"))
result_label.pack(pady=10)

def calc(op):
    try:
        a = float(num1_entry.get())
        b = float(num2_entry.get())

        if op == "+":
            res = a + b
        elif op == "-":
            res = a - b
        elif op == "*":
            res = a * b
        elif op == "/":
            if b == 0:
                messagebox.showerror("Error", "Can't divide by zero")
                return
            res = a / b
        elif op == "%":
            res = a % b

        result_label.config(text=f"Result: {res}")
    except ValueError:
        messagebox.showerror("Error", "Please enter valid numbers.")

# buttons for operations
btn_frame = tk.Frame(root)
btn_frame.pack(pady=15)

tk.Button(btn_frame, text="+", width=6, command=lambda: calc("+")).grid(row=0, column=0, padx=5, pady=5)
tk.Button(btn_frame, text="-", width=6, command=lambda: calc("-")).grid(row=0, column=1, padx=5, pady=5)
tk.Button(btn_frame, text="*", width=6, command=lambda: calc("*")).grid(row=0, column=2, padx=5, pady=5)
tk.Button(btn_frame, text="/", width=6, command=lambda: calc("/")).grid(row=1, column=0, padx=5, pady=5)
tk.Button(btn_frame, text="%", width=6, command=lambda: calc("%")).grid(row=1, column=1, padx=5, pady=5)

tk.Button(root, text="Clear", width=10, command=lambda: [num1_entry.delete(0, tk.END),
                                                        num2_entry.delete(0, tk.END),
                                                        result_label.config(text="Result: ")]
          ).pack(pady=10)

root.mainloop()

# Exercise 1: Greeting App

import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title("Greeting App")
root.geometry("400x250")
root.resizable(False, False)

input_frame = tk.Frame(root, bg="#dbeafe")
input_frame.pack(fill="both", expand=True, padx=10, pady=5)

title_label = tk.Label(input_frame, text="Greeting App", fg="blue", bg="#dbeafe",
                       font=("Arial", 14, "bold"))
title_label.grid(row=0, column=0, columnspan=2, pady=(10, 10))

tk.Label(input_frame, text="Enter your name:", bg="#dbeafe").grid(row=1, column=0, padx=10, pady=5, sticky="e")
name_entry = tk.Entry(input_frame, width=25)
name_entry.grid(row=1, column=1, padx=10, pady=5)

tk.Label(input_frame, text="Select a color:", bg="#dbeafe").grid(row=2, column=0, padx=10, pady=5, sticky="e")
color_var = tk.StringVar()
color_menu = ttk.Combobox(input_frame, textvariable=color_var, values=["Red", "Green", "Blue", "Purple"], state="readonly")
color_menu.grid(row=2, column=1, padx=10, pady=5)
color_menu.current(0)

display_frame = tk.Frame(root, bg="#f1f5f9")
display_frame.pack(fill="both", expand=True, padx=10, pady=5)

greeting_label = tk.Label(display_frame, text="", bg="#f1f5f9", font=("Arial", 12))
greeting_label.pack(expand=True)

def update_greeting():
    name = name_entry.get().strip()
    color = color_var.get().lower()
    if not name:
        greeting_label.config(text="Please enter your name!", fg="red")
    else:
        greeting_label.config(text=f"Hello, {name}! - made by Munaf", fg=color)

update_btn = tk.Button(input_frame, text="Update Greeting", command=update_greeting)
update_btn.grid(row=3, column=0, columnspan=2, pady=10)

root.mainloop()

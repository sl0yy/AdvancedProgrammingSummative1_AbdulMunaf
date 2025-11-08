# Exercise 3: Login Page (Grid)

import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Login")
root.geometry("320x200")  # not huge, not tiny
root.resizable(False, False)

# make columns stretch a bit so it doesn’t look squished
root.columnconfigure(0, weight=1)
root.columnconfigure(1, weight=2)

tk.Label(root, text="Username").grid(row=0, column=0, padx=10, pady=10, sticky="e")
username_entry = tk.Entry(root)
username_entry.grid(row=0, column=1, padx=10, pady=10, sticky="we")

tk.Label(root, text="Password").grid(row=1, column=0, padx=10, pady=10, sticky="e")
password_var = tk.StringVar()
password_entry = tk.Entry(root, textvariable=password_var, show="•")
password_entry.grid(row=1, column=1, padx=10, pady=10, sticky="we")

def toggle_pw():
    # show/hide cuz sometimes we typo
    password_entry.config(show="" if show_pw_var.get() else "•")

show_pw_var = tk.BooleanVar(value=False)
tk.Checkbutton(root, text="Show password", variable=show_pw_var,
               command=toggle_pw).grid(row=2, column=1, padx=10, sticky="w")

def login():
    # super basic check; replace with real auth later
    u, p = username_entry.get().strip(), password_var.get()
    if u == "admin" and p == "1234":
        messagebox.showinfo("Login", "Welcome 🎉")
    else:
        messagebox.showerror("Login", "Nope. Try again.")

login_btn = tk.Button(root, text="Login", command=login)
login_btn.grid(row=3, column=1, padx=10, pady=15, sticky="e")

# start with cursor in username so we don’t have to click
username_entry.focus()
root.mainloop()

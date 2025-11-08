# Exercise 3: Area Function (Tabbed GUI)

import tkinter as tk
from tkinter import ttk, messagebox
import math

root = tk.Tk()
root.title("Area Calculator")
root.geometry("400x300")
root.resizable(False, False)

# tabs for each shape
notebook = ttk.Notebook(root)
notebook.pack(fill="both", expand=True, padx=10, pady=10)

# --- circle tab ---
circle_tab = ttk.Frame(notebook)
notebook.add(circle_tab, text="Circle")

tk.Label(circle_tab, text="Enter radius:").pack(pady=10)
radius_entry = tk.Entry(circle_tab)
radius_entry.pack()

def calc_circle():
    try:
        r = float(radius_entry.get())
        area = math.pi * r * r
        messagebox.showinfo("Circle Area", f"Area of Circle = {round(area, 2)}")
    except ValueError:
        messagebox.showerror("Error", "Enter a valid number.")

tk.Button(circle_tab, text="Calculate Area", command=calc_circle).pack(pady=10)

# --- square tab ---
square_tab = ttk.Frame(notebook)
notebook.add(square_tab, text="Square")

tk.Label(square_tab, text="Enter side length:").pack(pady=10)
side_entry = tk.Entry(square_tab)
side_entry.pack()

def calc_square():
    try:
        s = float(side_entry.get())
        area = s * s
        messagebox.showinfo("Square Area", f"Area of Square = {round(area, 2)}")
    except ValueError:
        messagebox.showerror("Error", "Enter a valid number.")

tk.Button(square_tab, text="Calculate Area", command=calc_square).pack(pady=10)

# --- rectangle tab ---
rect_tab = ttk.Frame(notebook)
notebook.add(rect_tab, text="Rectangle")

tk.Label(rect_tab, text="Enter length:").pack(pady=(10, 0))
length_entry = tk.Entry(rect_tab)
length_entry.pack()

tk.Label(rect_tab, text="Enter width:").pack(pady=(10, 0))
width_entry = tk.Entry(rect_tab)
width_entry.pack()

def calc_rect():
    try:
        l = float(length_entry.get())
        w = float(width_entry.get())
        area = l * w
        messagebox.showinfo("Rectangle Area", f"Area of Rectangle = {round(area, 2)}")
    except ValueError:
        messagebox.showerror("Error", "Enter valid numbers.")

tk.Button(rect_tab, text="Calculate Area", command=calc_rect).pack(pady=10)

root.mainloop()

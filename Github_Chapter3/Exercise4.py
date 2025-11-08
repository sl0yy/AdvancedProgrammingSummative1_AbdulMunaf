# Exercise 4: Draw Shape (Canvas)

import tkinter as tk
from tkinter import ttk, messagebox

root = tk.Tk()
root.title("Draw Shapes")
root.geometry("640x420")
root.resizable(False, False)

# canvas where stuff actually shows up
canvas = tk.Canvas(root, width=380, height=380, bg="#f5f5f5")
canvas.pack(side="right", padx=10, pady=10)

# left controls
panel = tk.Frame(root)
panel.pack(side="left", fill="both", padx=10, pady=10)

shape_var = tk.StringVar(value="Oval")

ttk.Label(panel, text="Pick a shape").grid(row=0, column=0, sticky="w")
shape_box = ttk.Combobox(panel, textvariable=shape_var,
                         values=["Oval", "Rectangle", "Square", "Triangle"],
                         state="readonly", width=18)
shape_box.grid(row=0, column=1, pady=4, sticky="w")

# dynamic field area
fields = tk.Frame(panel)
fields.grid(row=1, column=0, columnspan=2, pady=(8,4), sticky="w")

entries = {}  # keep refs so we can read values easily

def clear_fields():
    for w in fields.winfo_children():
        w.destroy()
    entries.clear()

def add_row(label, key, col=0):
    ttk.Label(fields, text=label).grid(row=len(entries)//2, column=col*2, sticky="e", padx=(0,6), pady=3)
    e = ttk.Entry(fields, width=10)
    e.grid(row=len(entries)//2, column=col*2+1, sticky="w", pady=3)
    entries[key] = e

def setup_fields(*_):
    clear_fields()
    s = shape_var.get()
    if s in ("Oval", "Rectangle"):
        # bbox: x1,y1 to x2,y2
        add_row("x1", "x1", 0); add_row("y1", "y1", 1)
        add_row("x2", "x2", 0); add_row("y2", "y2", 1)
    elif s == "Square":
        add_row("x (top-left)", "sx", 0); add_row("y (top-left)", "sy", 1)
        add_row("side", "side", 0)
    else:  # Triangle
        add_row("x1", "tx1", 0); add_row("y1", "ty1", 1)
        add_row("x2", "tx2", 0); add_row("y2", "ty2", 1)
        add_row("x3", "tx3", 0); add_row("y3", "ty3", 1)

def read_float(key, default=None):
    val = entries.get(key)
    if not val: return default
    txt = val.get().strip()
    if not txt and default is not None:
        return default
    return float(txt)

def draw():
    canvas.delete("all")
    s = shape_var.get()
    try:
        if s == "Oval":
            x1 = read_float("x1", 40); y1 = read_float("y1", 40)
            x2 = read_float("x2", 240); y2 = read_float("y2", 160)
            canvas.create_oval(x1, y1, x2, y2, fill="#cde6ff", outline="#1e3a8a", width=2)
        elif s == "Rectangle":
            x1 = read_float("x1", 60); y1 = read_float("y1", 60)
            x2 = read_float("x2", 260); y2 = read_float("y2", 180)
            canvas.create_rectangle(x1, y1, x2, y2, fill="#fde68a", outline="#92400e", width=2)
        elif s == "Square":
            x = read_float("sx", 80); y = read_float("sy", 80)
            side = read_float("side", 120)
            canvas.create_rectangle(x, y, x+side, y+side, fill="#bbf7d0", outline="#14532d", width=2)
        else:  # Triangle
            x1 = read_float("tx1", 100); y1 = read_float("ty1", 40)
            x2 = read_float("tx2", 40);  y2 = read_float("ty2", 200)
            x3 = read_float("tx3", 260); y3 = read_float("ty3", 200)
            canvas.create_polygon(x1, y1, x2, y2, x3, y3, fill="#fecaca", outline="#7f1d1d", width=2)
    except ValueError:
        messagebox.showerror("Input error", "pls enter valid numbers (my brain can't parse letters today)")

# buttons
ttk.Button(panel, text="Draw", command=draw).grid(row=2, column=0, pady=8, sticky="w")
ttk.Button(panel, text="Clear Canvas", command=lambda: canvas.delete("all")).grid(row=2, column=1, pady=8, sticky="w")

# react when shape changes (so fields switch)
shape_box.bind("<<ComboboxSelected>>", setup_fields)
setup_fields()

root.mainloop()

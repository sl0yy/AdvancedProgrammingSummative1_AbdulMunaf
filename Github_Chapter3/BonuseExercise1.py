# Bonus: Burger Shack Vendor (Tkinter)

import tkinter as tk
from tkinter import ttk, messagebox

root = tk.Tk()
root.title("Burger Shack — RAK")
root.geometry("720x480")
root.resizable(False, False)

# prices (keeping it simple)
BURGERS = {"Beef": 18.0, "Chicken": 16.0, "Veggie": 15.0}
TOPPINGS = {"Cheese": 2.0, "Avocado": 3.5, "Grilled Onions": 1.5}
CONDIMENTS = {"Ketchup": 0.0, "Mayonnaise": 0.0, "BBQ Sauce": 0.0}
SIDES = {"Fries": 8.0, "Cola": 6.0, "Water": 3.0}

# --- layout
left = tk.Frame(root, bd=5, relief="ridge")
left.pack(side="left", fill="both", expand=True, padx=8, pady=8)

right = tk.Frame(root, bd=5, relief="ridge", bg="white")
right.pack(side="right", fill="both", expand=True, padx=8, pady=8)

# preview img (if you have beef.png/chicken.png/veggie.png they’ll show)
img_title = tk.Label(right, text="Preview", bg="white", font=("Segoe UI", 11, "bold"))
img_title.pack(pady=(8, 4))
img_label = tk.Label(right, bg="white")
img_label.pack(pady=6)

def show_image(name):
    fname = f"{name.lower()}.png"
    try:
        pic = tk.PhotoImage(file=fname)
        img_label.config(image=pic, text="", compound="none")
        img_label.image = pic
    except Exception:
        img_label.config(image="", text=f"[ {name} ]\n(no image)", font=("Segoe UI", 11), compound="center")

# vars
burger_var = tk.StringVar(value="Beef")
topping_vars = {k: tk.BooleanVar(value=False) for k in TOPPINGS}
condiment_vars = {k: tk.BooleanVar(value=False) for k in CONDIMENTS}
side_vars = {k: tk.IntVar(value=0) for k in SIDES}  # allow qty for sides

money_var = tk.StringVar(value="")
total_var = tk.StringVar(value="AED 0.00")

# helpers
def calc_total():
    total = BURGERS[burger_var.get()]
    total += sum(price for k, price in TOPPINGS.items() if topping_vars[k].get())
    total += sum(CONDIMENTS[k] for k in CONDIMENTS if condiment_vars[k].get())
    total += sum(SIDES[k] * side_vars[k].get() for k in SIDES)
    return round(total, 2)

def update_total(*_):
    total_var.set(f"AED {calc_total():.2f}")
    show_image(burger_var.get())

def order_summary():
    b = burger_var.get()
    tops = [k for k in TOPPINGS if topping_vars[k].get()] or ["None"]
    conds = [k for k in CONDIMENTS if condiment_vars[k].get()] or ["None"]
    sides_list = [f"{k} x{side_vars[k].get()}" for k in SIDES if side_vars[k].get() > 0] or ["None"]
    total = calc_total()
    msg = (
        f"Burger: {b}\n"
        f"Toppings: {', '.join(tops)}\n"
        f"Condiments: {', '.join(conds)}\n"
        f"Sides: {', '.join(sides_list)}\n"
        f"\nTotal: AED {total:.2f}"
    )
    messagebox.showinfo("Order Summary", msg)

def pay_and_finish():
    total = calc_total()
    try:
        paid = float(money_var.get().strip())
    except ValueError:
        messagebox.showerror("Payment", "Enter a valid amount.")
        return
    if paid < total:
        messagebox.showwarning("Payment", f"Need AED {total:.2f}, you inserted AED {paid:.2f}.")
        return
    change = round(paid - total, 2)
    messagebox.showinfo("Paid", f"Payment accepted.\nChange: AED {change:.2f}\nEnjoy your meal 🍔")

def reset_all():
    burger_var.set("Beef")
    for v in topping_vars.values(): v.set(False)
    for v in condiment_vars.values(): v.set(False)
    for v in side_vars.values(): v.set(0)
    money_var.set("")
    update_total()

# --- left panels
row = 0
tk.Label(left, text="Burger", font=("Segoe UI", 11, "bold")).grid(row=row, column=0, sticky="w", padx=6, pady=(4,2))
row += 1
burger_box = tk.Frame(left)
burger_box.grid(row=row, column=0, columnspan=2, sticky="w", padx=6)
for i, name in enumerate(BURGERS):
    ttk.Radiobutton(burger_box, text=f"{name} (AED {BURGERS[name]:.2f})",
                    variable=burger_var, value=name, command=update_total).grid(row=0, column=i, padx=4, sticky="w")

row += 1
tk.Label(left, text="Toppings", font=("Segoe UI", 11, "bold")).grid(row=row, column=0, sticky="w", padx=6, pady=(8,2))
row += 1
top_box = tk.Frame(left)
top_box.grid(row=row, column=0, columnspan=2, sticky="w", padx=6)
for i, name in enumerate(TOPPINGS):
    ttk.Checkbutton(top_box, text=f"{name} (+{TOPPINGS[name]:.2f})",
                    variable=topping_vars[name], command=update_total).grid(row=0, column=i, padx=4, sticky="w")

row += 1
tk.Label(left, text="Condiments", font=("Segoe UI", 11, "bold")).grid(row=row, column=0, sticky="w", padx=6, pady=(8,2))
row += 1
cond_box = tk.Frame(left)
cond_box.grid(row=row, column=0, columnspan=2, sticky="w", padx=6)
for i, name in enumerate(CONDIMENTS):
    ttk.Checkbutton(cond_box, text=name, variable=condiment_vars[name],
                    command=update_total).grid(row=0, column=i, padx=4, sticky="w")

row += 1
tk.Label(left, text="Sides (qty)", font=("Segoe UI", 11, "bold")).grid(row=row, column=0, sticky="w", padx=6, pady=(8,2))
row += 1
side_box = tk.Frame(left)
side_box.grid(row=row, column=0, columnspan=2, sticky="w", padx=6)
for i, name in enumerate(SIDES):
    tk.Label(side_box, text=f"{name} (AED {SIDES[name]:.2f})").grid(row=i, column=0, sticky="w", padx=(0,8))
    tk.Spinbox(side_box, from_=0, to=9, width=4, textvariable=side_vars[name],
               command=update_total).grid(row=i, column=1, sticky="w")

# --- right controls
tk.Label(right, text="Total", bg="white").pack(pady=(4,0))
tk.Label(right, textvariable=total_var, bg="white", font=("Segoe UI", 14, "bold")).pack()

btns = tk.Frame(right, bg="white")
btns.pack(pady=10)
ttk.Button(btns, text="Order Summary", command=order_summary).grid(row=0, column=0, padx=6)
ttk.Button(btns, text="Reset", command=reset_all).grid(row=0, column=1, padx=6)

pay_box = tk.Frame(right, bg="white")
pay_box.pack(pady=(8,4))
tk.Label(pay_box, text="Insert amount (AED):", bg="white").grid(row=0, column=0, padx=(0,6))
tk.Entry(pay_box, textvariable=money_var, width=12).grid(row=0, column=1)

ttk.Button(right, text="Pay & Finish", command=pay_and_finish).pack(pady=6)

# init
update_total()
root.mainloop()

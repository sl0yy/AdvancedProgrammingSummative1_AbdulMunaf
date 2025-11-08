# Exercise 2: Coffee Vending Machine

import tkinter as tk
from tkinter import ttk, messagebox
from functools import partial

root = tk.Tk()
root.title("Coffee Vending Machine")
root.geometry("520x420")
root.resizable(False, False)

#  prices (kept simple) 
COFFEE_PRICE = {"Espresso": 6.0, "Latte": 8.0, "Cappuccino": 8.0, "Americano": 7.0}
SIZE_UPCHARGE = {"Small": 0.0, "Medium": 1.5, "Large": 3.0}
EXTRA_COST = {"Milk": 1.0, "Sugar": 0.0, "Extra Shot": 2.0, "Syrup": 1.5}

#  layout frames 
left = tk.Frame(root, bd=5, relief="ridge", bg="#f4f6fa")
left.pack(side="left", fill="both", expand=True, padx=8, pady=8)

right = tk.Frame(root, bd=5, relief="ridge", bg="#ffffff")
right.pack(side="right", fill="both", expand=True, padx=8, pady=8)

#  image area (fallback if images not found) 
preview_title = tk.Label(right, text="Preview", bg="#ffffff", font=("Segoe UI", 11, "bold"))
preview_title.pack(pady=(10, 4))

img_label = tk.Label(right, bg="#ffffff")
img_label.pack(pady=6)

def show_image(choice):
    # try local images; if not there, just show a text placeholder
    # expected filenames: espresso.png, latte.png, cappuccino.png, americano.png
    filename = f"{choice.lower()}.png"
    try:
        img = tk.PhotoImage(file=filename)
        img_label.config(image=img, text="", compound="none")
        img_label.image = img
    except Exception:
        img_label.config(image="", text=f"[ {choice} ]\n(no image found)", font=("Segoe UI", 11), compound="center")

#  selections 
tk.Label(left, text="Choose your coffee:", bg="#f4f6fa",
         font=("Segoe UI", 11, "bold")).grid(row=0, column=0, sticky="w", padx=8, pady=(10, 4))

coffee_var = tk.StringVar(value="Espresso")
for i, c in enumerate(COFFEE_PRICE.keys(), start=1):
    ttk.Radiobutton(left, text=c, value=c, variable=coffee_var,
                    command=lambda: show_image(coffee_var.get())).grid(row=i, column=0, sticky="w", padx=12)

tk.Label(left, text="Size:", bg="#f4f6fa",
         font=("Segoe UI", 11, "bold")).grid(row=0, column=1, sticky="w", padx=8, pady=(10, 4))

size_var = tk.StringVar(value="Small")
for j, s in enumerate(SIZE_UPCHARGE.keys(), start=1):
    ttk.Radiobutton(left, text=s, value=s, variable=size_var).grid(row=j, column=1, sticky="w", padx=12)

tk.Label(left, text="Extras:", bg="#f4f6fa",
         font=("Segoe UI", 11, "bold")).grid(row=5, column=0, sticky="w", padx=8, pady=(12, 4))

milk_v = tk.BooleanVar(); sugar_v = tk.BooleanVar(); shot_v = tk.BooleanVar(); syrup_v = tk.BooleanVar()
ttk.Checkbutton(left, text="Milk (+1.0)", variable=milk_v).grid(row=6, column=0, sticky="w", padx=12)
ttk.Checkbutton(left, text="Sugar (+0)", variable=sugar_v).grid(row=7, column=0, sticky="w", padx=12)
ttk.Checkbutton(left, text="Extra Shot (+2.0)", variable=shot_v).grid(row=6, column=1, sticky="w", padx=12)
ttk.Checkbutton(left, text="Syrup (+1.5)", variable=syrup_v).grid(row=7, column=1, sticky="w", padx=12)

# --- money bit (extension) ---
sep = ttk.Separator(left, orient="horizontal")
sep.grid(row=8, column=0, columnspan=2, sticky="we", pady=(10, 8), padx=8)

tk.Label(left, text="Insert amount (AED):", bg="#f4f6fa",
         font=("Segoe UI", 10)).grid(row=9, column=0, sticky="w", padx=8)
money_entry = tk.Entry(left, width=12)
money_entry.grid(row=9, column=1, sticky="w")

# --- helper calc ---
def calc_total():
    base = COFFEE_PRICE[coffee_var.get()]
    size_up = SIZE_UPCHARGE[size_var.get()]
    extras = 0.0
    if milk_v.get(): extras += EXTRA_COST["Milk"]
    if sugar_v.get(): extras += EXTRA_COST["Sugar"]
    if shot_v.get(): extras += EXTRA_COST["Extra Shot"]
    if syrup_v.get(): extras += EXTRA_COST["Syrup"]
    return round(base + size_up + extras, 2)

# --- actions ---
def place_order():
    coffee = coffee_var.get()
    size = size_var.get()
    chosen = []
    if milk_v.get(): chosen.append("Milk")
    if sugar_v.get(): chosen.append("Sugar")
    if shot_v.get(): chosen.append("Extra Shot")
    if syrup_v.get(): chosen.append("Syrup")
    extras_text = ", ".join(chosen) if chosen else "No extras"

    total = calc_total()

    msg = (
        f"Order: {coffee} ({size})\n"
        f"Extras: {extras_text}\n"
        f"Total: AED {total:.2f}"
    )
    messagebox.showinfo("Order Summary", msg)

def pay_and_dispense():
    total = calc_total()
    try:
        paid = float(money_entry.get())
    except ValueError:
        messagebox.showerror("Payment Error", "Enter a valid amount.")
        return

    if paid < total:
        messagebox.showwarning("Payment", f"Insufficient funds. Need AED {total:.2f}, you inserted AED {paid:.2f}.")
        return

    change = round(paid - total, 2)
    messagebox.showinfo("Enjoy ☕", f"Payment accepted.\nChange: AED {change:.2f}\n\nDispensing your drink…")

# --- right panel controls ---
price_var = tk.StringVar(value="AED 0.00")

def update_price(*_):
    price_var.set(f"AED {calc_total():.2f}")

for v in (coffee_var, size_var, milk_v, sugar_v, shot_v, syrup_v):
    if hasattr(v, "trace_add"):
        v.trace_add("write", update_price)
    else:
        # for older Python/Tk versions
        try:
            v.trace("w", update_price)
        except Exception:
            pass

show_image(coffee_var.get())
update_price()

tk.Label(right, text="Total:", bg="#ffffff", font=("Segoe UI", 10)).pack(pady=(8, 0))
tk.Label(right, textvariable=price_var, bg="#ffffff", font=("Segoe UI", 12, "bold")).pack()

btns = tk.Frame(right, bg="#ffffff")
btns.pack(pady=12)
ttk.Button(btns, text="Order Summary", command=place_order).grid(row=0, column=0, padx=6)
ttk.Button(btns, text="Pay & Dispense", command=pay_and_dispense).grid(row=0, column=1, padx=6)

# lil reset if we mess up
def reset():
    coffee_var.set("Espresso")
    size_var.set("Small")
    for v in (milk_v, sugar_v, shot_v, syrup_v): v.set(False)
    money_entry.delete(0, tk.END)
    show_image(coffee_var.get())
    update_price()

ttk.Button(right, text="Reset", command=reset).pack()

root.mainloop()

# Exercise 4: Registration Page (Grid)

import tkinter as tk
from tkinter import ttk, messagebox

root = tk.Tk()
root.title("Student Management System — New Student Registration")
root.geometry("420x640")
root.resizable(False, False)
root.configure(bg="#0f1624")  # dark header bg vibe

# --- header (fake banner, no images, just matching the look) ---
header = tk.Frame(root, bg="#0f1624")
header.pack(fill="x")

left_logo = tk.Label(header, text="BATH\nSPA\nUNIVERSITY", fg="white", bg="#0f1624",
                     font=("Segoe UI", 10, "bold"), justify="left")
left_logo.pack(side="left", padx=(16, 8), pady=10)

right_logo = tk.Label(header, text="RAK\nCAMPUS", fg="white", bg="#0f1624",
                      font=("Segoe UI", 12, "bold"), justify="left")
right_logo.pack(side="left", pady=10)

# --- main card ---
card = tk.Frame(root, bg="#f3f5f8", bd=0, highlightthickness=0)
card.pack(fill="both", expand=True, padx=16, pady=(0, 16))

title = tk.Label(card, text="Student Management System", bg="#f3f5f8",
                 font=("Segoe UI", 14, "bold"))
subtitle = tk.Label(card, text="New Student Registration", bg="#f3f5f8",
                    font=("Segoe UI", 11, "bold"))
title.grid(row=0, column=0, columnspan=3, pady=(14, 0))
subtitle.grid(row=1, column=0, columnspan=3, pady=(0, 10))

# make columns breathe
for c in range(3):
    card.columnconfigure(c, weight=1)

def entry(style_bg="#b6b8c3"):
    # quick helper to get that grey entry look
    e = tk.Entry(card, bg=style_bg, relief="flat", highlightthickness=1)
    e.config(highlightbackground=style_bg, highlightcolor=style_bg, insertbackground="black")
    return e

# row 2..: fields
row = 2
tk.Label(card, text="Student Name", bg="#f3f5f8").grid(row=row, column=0, sticky="e", padx=(16, 8), pady=6)
name_e = entry(); name_e.grid(row=row, column=1, columnspan=2, sticky="we", padx=(0, 16), pady=6)

row += 1
tk.Label(card, text="Mobile Number", bg="#f3f5f8").grid(row=row, column=0, sticky="e", padx=(16, 8), pady=6)
mobile_e = entry(); mobile_e.grid(row=row, column=1, columnspan=2, sticky="we", padx=(0, 16), pady=6)

row += 1
tk.Label(card, text="Email Id", bg="#f3f5f8").grid(row=row, column=0, sticky="e", padx=(16, 8), pady=6)
email_e = entry(); email_e.grid(row=row, column=1, columnspan=2, sticky="we", padx=(0, 16), pady=6)

row += 1
tk.Label(card, text="Home Address", bg="#f3f5f8").grid(row=row, column=0, sticky="e", padx=(16, 8), pady=6)
addr_e = entry(); addr_e.grid(row=row, column=1, columnspan=2, sticky="we", padx=(0, 16), pady=6)

row += 1
tk.Label(card, text="Gender", bg="#f3f5f8").grid(row=row, column=0, sticky="e", padx=(16, 8), pady=6)
gender = tk.StringVar()
gender_cmb = ttk.Combobox(card, textvariable=gender, values=["Male","Female","Other"], state="readonly")
gender_cmb.grid(row=row, column=1, sticky="we", padx=(0, 16), pady=6)
gender_cmb.current(0)

# Courses (radio buttons)
row += 1
tk.Label(card, text="Course Enrolled", bg="#f3f5f8").grid(row=row, column=0, sticky="ne", padx=(16, 8), pady=6)
course = tk.StringVar(value="BSc CC")
course_box = tk.Frame(card, bg="#f3f5f8")
course_box.grid(row=row, column=1, sticky="w", padx=(0, 16), pady=6)
courses = ["BSc CC", "BSc CY", "BSc PSY", "BA & BM"]
for i, cval in enumerate(courses):
    ttk.Radiobutton(course_box, text=cval, variable=course, value=cval).grid(row=i, column=0, sticky="w")

# Languages (checkbuttons)
row += 1
tk.Label(card, text="Languages known", bg="#f3f5f8").grid(row=row, column=0, sticky="ne", padx=(16, 8), pady=6)
lang_box = tk.Frame(card, bg="#f3f5f8")
lang_box.grid(row=row, column=1, sticky="w", padx=(0, 16), pady=6)
eng = tk.BooleanVar(); tag = tk.BooleanVar(); hin = tk.BooleanVar()
tk.Checkbutton(lang_box, text="English", variable=eng, bg="#f3f5f8").grid(row=0, column=0, sticky="w")
tk.Checkbutton(lang_box, text="Tagalog", variable=tag, bg="#f3f5f8").grid(row=0, column=1, sticky="w", padx=(10,0))
tk.Checkbutton(lang_box, text="Hindi/Urdu", variable=hin, bg="#f3f5f8").grid(row=1, column=0, sticky="w")

# Slider
row += 1
tk.Label(card, text="Rate your English communication skills", bg="#f3f5f8").grid(
    row=row, column=0, columnspan=3, sticky="w", padx=16, pady=(10,0))
row += 1
rating = tk.IntVar(value=1)
scale = ttk.Scale(card, from_=0, to=10, variable=rating)
scale.grid(row=row, column=0, columnspan=3, sticky="we", padx=16, pady=6)

def clear():
    # wipe everything cuz sometimes we just wanna start over
    for e in (name_e, mobile_e, email_e, addr_e):
        e.delete(0, tk.END)
    gender_cmb.current(0)
    course.set("BSc CC")
    for v in (eng, tag, hin): v.set(False)
    rating.set(0)

def submit():
    # not real validation — just showing the collected stuff
    data = {
        "name": name_e.get(),
        "mobile": mobile_e.get(),
        "email": email_e.get(),
        "address": addr_e.get(),
        "gender": gender.get(),
        "course": course.get(),
        "languages": ", ".join([l for l, v in
                                (("English", eng.get()), ("Tagalog", tag.get()), ("Hindi/Urdu", hin.get()))
                                if v]) or "None",
        "rating": int(rating.get())
    }
    messagebox.showinfo("Submitted", f"Saved:\n{data}")

# buttons row
row += 1
btn_bar = tk.Frame(card, bg="#f3f5f8")
btn_bar.grid(row=row, column=0, columnspan=3, pady=14)

btn_style = {"bg": "#1d2335", "fg": "white", "activebackground": "#303954",
             "activeforeground": "white", "relief": "flat", "width": 10}
tk.Button(btn_bar, text="Submit", command=submit, **btn_style).pack(side="left", padx=10)
tk.Button(btn_bar, text="Clear", command=clear,  **btn_style).pack(side="left", padx=10)

name_e.focus()
root.mainloop()

# Exercise 1: Welcome

import tkinter as tk

window = tk.Tk()
window.title("Welcome Window")
window.geometry("400x200")  # set window size
window.resizable(False, False)  # stop resizing
window.config(bg="lightblue")  # background color

welcome_label = tk.Label(window, text="Welcome to My Program!",
                         font=("Arial", 16, "bold"), bg="lightblue")
welcome_label.pack(expand=True)  # center it nicely

window.mainloop()

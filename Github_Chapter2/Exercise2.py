# Exercise 2a: Using pack()

import tkinter as tk

window = tk.Tk()
window.title("GUI Pack Example")
window.geometry("300x200")
window.config(bg="lightgray")

# top red bar
labelA = tk.Label(window, text="A", bg="red", bd=5, relief="ridge")
labelA.pack(fill="x", padx=5, pady=5)

# middle frame to hold C and D side by side
frame_middle = tk.Frame(window, bg="lightgray")
frame_middle.pack()

labelC = tk.Label(frame_middle, text="C", bg="blue", bd=5, relief="groove", width=10)
labelC.pack(side="left", padx=5, pady=5)

labelD = tk.Label(frame_middle, text="D", bg="white", bd=5, relief="ridge", width=10)
labelD.pack(side="left", padx=5, pady=5)

# bottom yellow label
labelB = tk.Label(window, text="B", bg="yellow", bd=5, relief="raised", width=10)
labelB.pack(pady=5)

window.mainloop()

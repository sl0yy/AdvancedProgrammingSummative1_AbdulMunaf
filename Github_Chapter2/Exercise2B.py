# Exercise 2b: Square Grid

import tkinter as tk

window = tk.Tk()
window.title("GUI Pack Example")
window.geometry("400x250")

# left frame
left_frame = tk.Frame(window, bd=5, relief="ridge", bg="white")
left_frame.pack(side="left", expand=True, fill="both")

# right frame
right_frame = tk.Frame(window, bd=5, relief="ridge", bg="white")
right_frame.pack(side="right", expand=True, fill="both")

# labels inside left frame
labelA = tk.Label(left_frame, text="A", bg="#1e1e2f", fg="white")
labelA.pack(side="top", expand=True, fill="both")

labelB = tk.Label(left_frame, text="B", bg="white", fg="black")
labelB.pack(side="bottom", expand=True, fill="both")

# labels inside right frame
labelC = tk.Label(right_frame, text="C", bg="white", fg="black")
labelC.pack(side="top", expand=True, fill="both")

labelD = tk.Label(right_frame, text="D", bg="#1e1e2f", fg="white")
labelD.pack(side="bottom", expand=True, fill="both")

window.mainloop()

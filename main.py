import tkinter as tk
from tkinter import messagebox

root = tk.Tk()

root.title("")
root.geometry("400x300")

frame = tk.Frame(root)
frame.pack(pady=10)

textbox1 = tk.Entry(frame, width=20)
textbox2 = tk.Entry(frame, width=20)

textbox1.pack(side="left", padx=5, pady=10)
textbox2.pack(side="left", padx=5, pady=10)

def pop_text():
    message = textbox1.get()  # ✅ use a different variable name
    messagebox.showinfo("Your Message", message)

button = tk.Button(root, text="Submit", command=pop_text)
button.pack()

root.mainloop()
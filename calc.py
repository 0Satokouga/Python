import tkinter as tk

root = tk.Tk()
root.title("Calculator")
root.geometry("400x400")  # Window size

# ---------------- Top frame for everything ----------------
main_frame = tk.Frame(root)
main_frame.pack(expand=True)  # Allows vertical centering

# ---------------- Labels and Entry (above buttons) ----------------
frame_entries = tk.Frame(main_frame)
frame_entries.pack(pady=10)  # Small space above buttons

# Main Entry where button clicks appear
entry = tk.Entry(frame_entries, width=20)
entry.pack(side="left", padx=5)

# Separator Label
tk.Label(frame_entries, text=":").pack(side="left")

# Right Entry
entry_right = tk.Entry(frame_entries, width=20)
entry_right.pack(side="left", padx=5)

# Separator Label
tk.Label(frame_entries, text="=").pack(side="left")

# Left Entry
entry_left = tk.Entry(frame_entries, width=20)
entry_left.pack(side="left", padx=5)



# ---------------- Function for button clicks ----------------
def insert_number(num):
    current = entry.get()
    entry.delete(0, tk.END)
    entry.insert(0, current + num)

# ---------------- Button frames ----------------
frame_buttons = tk.Frame(main_frame)
frame_buttons.pack(pady=5)  # Space below entries

# Each row of buttons as a frame
frame_row1 = tk.Frame(frame_buttons)
frame_row1.pack(pady=2)

frame_row2 = tk.Frame(frame_buttons)
frame_row2.pack(pady=2)

frame_row3 = tk.Frame(frame_buttons)
frame_row3.pack(pady=2)

# ---------------- Buttons ----------------
for text in ["7", "8", "9"]:
    tk.Button(frame_row1, text=text, width=5, command=lambda t=text: insert_number(t)).pack(side="left", padx=2, pady=2)

for text in ["4", "5", "6"]:
    tk.Button(frame_row2, text=text, width=5, command=lambda t=text: insert_number(t)).pack(side="left", padx=2, pady=2)

for text in ["1", "2", "3"]:
    tk.Button(frame_row3, text=text, width=5, command=lambda t=text: insert_number(t)).pack(side="left", padx=2, pady=2)

root.mainloop()
# Digital Clock

import tkinter as tk
import time

def update_time():
    current_time = time.strftime("%H:%M:%S")
    label.config(text=current_time)
    label.after(1000, update_time)  # update every 1 second

# Create window
root = tk.Tk()
root.title("Digital Clock")

# Create label
label = tk.Label(root, font=("Arial", 50), bg="black", fg="cyan")
label.pack(pady=50)

update_time()  # start clock
root.mainloop()

import tkinter as tk
from tkinter import messagebox

def convert_inches_to_cm():
    try:
        inches = float(entry_inches.get())
        centimeters = inches * 2.54
        label_result.config(text=f"{centimeters:.2f} cm")
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter a valid number for inches.")

root = tk.Tk()
root.title("Inches to CM Converter")

label_instructions = tk.Label(root, text="Enter length in inches:")
label_instructions.grid(row=0, column=0, padx=10, pady=10)

entry_inches = tk.Entry(root)
entry_inches.grid(row=0, column=1, padx=10, pady=10)

button_convert = tk.Button(root, text="Convert to CM", command=convert_inches_to_cm)
button_convert.grid(row=1, column=0, columnspan=2, pady=10)

label_result_text = tk.Label(root, text="Result:")
label_result_text.grid(row=2, column=0, padx=10, pady=10)

label_result = tk.Label(root, text="")
label_result.grid(row=2, column=1, padx=10, pady=10)

root.mainloop()
import tkinter as tk
from tkinter import ttk, messagebox

def convert():
    num_str = entry.get().strip()
    system = system_choice.get()

    try:
        if system == "Decimal":
            num = int(num_str, 10)
        elif system == "Binary":
            num = int(num_str, 2)
        elif system == "Octal":
            num = int(num_str, 8)
        elif system == "Hexadecimal":
            num = int(num_str, 16)
        else:
            messagebox.showerror("Error", "Invalid system selected!")
            return

        # Conversions
        binary = bin(num).replace("0b", "")
        octal = oct(num).replace("0o", "")
        hexa = hex(num).replace("0x", "").upper()

        result.set(
            f"Decimal: {num}\n"
            f"Binary : {binary}\n"
            f"Octal  : {octal}\n"
            f"Hex    : {hexa}"
        )
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number!")

def clear():
    entry.delete(0, tk.END)
    result.set("")

def back():
    # Exit confirmation
    if messagebox.askyesno("Exit", "Do you want to exit?"):
        root.destroy()

# GUI window
root = tk.Tk()
root.title("Number System Converter")
root.geometry("350x320")

# Make the window close button also show confirmation
root.protocol("WM_DELETE_WINDOW", back)

# ===== HEADER =====
header_label = tk.Label(
    root, 
    text="Number System Converter", 
    font=("Arial", 13, "bold"), 
    fg="navy"
)
header_label.pack(pady=10)

# Input field
tk.Label(root, text="Enter Number:", font=("Arial", 10)).pack(pady=5)
entry = tk.Entry(root, width=25, font=("Arial", 10))
entry.pack(pady=5)

# Dropdown menu
tk.Label(root, text="Select Input System:", font=("Arial", 10)).pack(pady=5)
system_choice = ttk.Combobox(root, values=["Decimal", "Binary", "Octal", "Hexadecimal"], font=("Arial", 10))
system_choice.current(0)
system_choice.pack(pady=5)

# Buttons Frame
btn_frame = tk.Frame(root)
btn_frame.pack(pady=10)

tk.Button(btn_frame, text="Convert", command=convert, width=10).grid(row=0, column=0, padx=5)
tk.Button(btn_frame, text="Clear", command=clear, width=10).grid(row=0, column=1, padx=5)
tk.Button(btn_frame, text="Back", command=back, width=10).grid(row=0, column=2, padx=5)

# Result label
result = tk.StringVar()
label = tk.Label(root, textvariable=result, justify="left", font=("Courier", 11))
label.pack(pady=10)

# ===== FOOTER =====
footer_label = tk.Label(
    root, 
    text="Developed by Titus K. Rono", 
    font=("Arial", 9, "italic"), 
    fg="red"
)
footer_label.pack(side="bottom", pady=5)

root.mainloop()
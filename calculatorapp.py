import tkinter as tk
from tkinter import messagebox

# calculate function

def calculate_discount():
    try:
        price = float(entry_price.get())
        discount = float(entry_discount.get())

        final_price = price - (price * discount / 100)

        result_label.config(text=f"Final Price: {final_price:.2f}")

    except ValueError:
        messagebox.showerror("Error", "Masukkan angka yang valid")

#main window
root = tk.Tk()
root.title("Discount Calculator")
root.geometry("300x250")
root.configure(bg="#FFE4E1")

#label + input original price
tk.Label(root, text="Original price", bg="#FFE4E1").pack(pady=5)

entry_price = tk.Entry(root, justify="center")
entry_price.pack(pady=5)

#label + input discount 
tk.Label(root, text="Discount (%)", bg="#FFE4E1").pack(pady=5)
entry_discount = tk.Entry(root, justify="center")
entry_discount.pack(pady=5)

#calculate button
tk.Button(root, text="Calculate", bg="#FF69B4", command=calculate_discount).pack(pady=10)

#output 
result_label = tk.Label(root, text="Final Price", bg="#FFE4E1")
result_label.pack(pady=10)

root.mainloop()
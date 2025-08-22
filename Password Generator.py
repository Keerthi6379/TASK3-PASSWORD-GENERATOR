import tkinter as tk
import random
import string
from tkinter import messagebox

def generate_password(event=None):
    try:
        length = int(entry.get())
        if length <= 0:
            raise ValueError("Length must be greater than 0")

        characters = string.ascii_letters + string.digits + string.punctuation
        password = ''.join(random.choice(characters) for _ in range(length))
        result_label.config(text=f"Password: {password}")
        copy_button.config(state=tk.NORMAL)  # enable copy button
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid positive number.")

def clear_fields():
    entry.delete(0, tk.END)
    result_label.config(text="Password: ")
    copy_button.config(state=tk.DISABLED)

def copy_to_clipboard():
    password_text = result_label.cget("text").replace("Password: ", "")
    if password_text and password_text != "Password: ":
        root.clipboard_clear()
        root.clipboard_append(password_text)
        messagebox.showinfo("Copied", "Password copied to clipboard!")

# ---------------- UI ----------------
root = tk.Tk()
root.title("Simple Password Generator")

tk.Label(root, text="Enter password length:").pack(pady=5)
entry = tk.Entry(root)
entry.pack(pady=5)

btn_frame = tk.Frame(root)
btn_frame.pack(pady=10)

tk.Button(btn_frame, text="Generate", command=generate_password, bg="lightgreen").grid(row=0, column=0, padx=5)
copy_button = tk.Button(btn_frame, text="Copy", command=copy_to_clipboard, bg="lightblue", state=tk.DISABLED)
copy_button.grid(row=0, column=1, padx=5)
tk.Button(btn_frame, text="Clear", command=clear_fields, bg="salmon").grid(row=0, column=2, padx=5)

result_label = tk.Label(root, text="Password: ")
result_label.pack(pady=10)

# Allow pressing Enter to generate password
root.bind("<Return>", generate_password)

root.mainloop()

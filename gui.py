import tkinter as tk
from tkinter import messagebox
import csv
import os

CSV_FILE = 'users.csv'

# ----------------------
# Register Function
# ----------------------
def submit():
    username = entry_username.get()
    mail = entry_mail.get()
    contact = entry_contact.get()
    password = entry_password.get()

    if not (username and mail and contact and password):
        messagebox.showwarning("Input Error", "All fields are required!")
        return

    file_exists = os.path.isfile(CSV_FILE)

    with open(CSV_FILE, mode='a', newline='') as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(["Username", "Mail", "Contact", "Password"])
        writer.writerow([username, mail, contact, password])

    messagebox.showinfo("Success", "User registered successfully!")
    reset()

# ----------------------
# Reset Form Fields
# ----------------------
def reset():
    entry_username.delete(0, tk.END)
    entry_mail.delete(0, tk.END)
    entry_contact.delete(0, tk.END)
    entry_password.delete(0, tk.END)

# ----------------------
# Login Window
# ----------------------
def open_login_window():
    login_window = tk.Toplevel(root)
    login_window.title("Login")
    login_window.geometry("300x200")

    tk.Label(login_window, text="Mail ID").grid(row=0, column=0, padx=10, pady=10)
    mail_entry = tk.Entry(login_window, width=25)
    mail_entry.grid(row=0, column=1)

    tk.Label(login_window, text="Password").grid(row=1, column=0, padx=10, pady=10)
    password_entry = tk.Entry(login_window, width=25, show='*')
    password_entry.grid(row=1, column=1)

    def perform_login():
        mail = mail_entry.get()
        password = password_entry.get()

        if not (mail and password):
            messagebox.showwarning("Input Error", "Both fields are required!", parent=login_window)
            return

        if not os.path.isfile(CSV_FILE):
            messagebox.showerror("Login Failed", "User database not found!", parent=login_window)
            return

        with open(CSV_FILE, mode='r') as file:
            reader = csv.DictReader(file)
            for row in reader:
                if row['Mail'] == mail and row['Password'] == password:
                    messagebox.showinfo("Login Success", f"Welcome, {row['Username']}!", parent=login_window)
                    login_window.destroy()
                    return

        messagebox.showerror("Login Failed", "Invalid Mail ID or Password!", parent=login_window)

    tk.Button(login_window, text="Login", command=perform_login, width=10).grid(row=2, column=1, pady=20)

# ----------------------
# GUI Setup
# ----------------------
root = tk.Tk()
root.title("User Registration")
root.geometry("400x300")

tk.Label(root, text="Username").grid(row=0, column=0, padx=10, pady=5, sticky="w")
entry_username = tk.Entry(root, width=30)
entry_username.grid(row=0, column=1, padx=10)

tk.Label(root, text="Mail ID").grid(row=1, column=0, padx=10, pady=5, sticky="w")
entry_mail = tk.Entry(root, width=30)
entry_mail.grid(row=1, column=1, padx=10)

tk.Label(root, text="Contact").grid(row=2, column=0, padx=10, pady=5, sticky="w")
entry_contact = tk.Entry(root, width=30)
entry_contact.grid(row=2, column=1, padx=10)

tk.Label(root, text="Password").grid(row=3, column=0, padx=10, pady=5, sticky="w")
entry_password = tk.Entry(root, width=30, show='*')
entry_password.grid(row=3, column=1, padx=10)

tk.Button(root, text="Submit", command=submit, width=10).grid(row=4, column=0, pady=20)
tk.Button(root, text="Login", command=open_login_window, width=10).grid(row=4, column=1)
tk.Button(root, text="Reset", command=reset, width=10).grid(row=4, column=2)

root.mainloop()

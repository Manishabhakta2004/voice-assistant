import tkinter as tk
from tkinter import messagebox
import csv
import os
import threading
import pyttsx3
import speech_recognition as sr
from datetime import datetime

CSV_FILE = 'users.csv'

# --------------------------
# Speech Assistant Section
# --------------------------
engine = pyttsx3.init()

def speak(text):
    print(text)
    engine.say(text)
    engine.runAndWait()

def open_app(app_name):
    if app_name == "notepad":
        os.system("notepad")
    elif app_name == "calculator":
        os.system("calc")
    elif app_name == "chrome":
        os.system("start chrome")
    elif app_name == "command prompt" or app_name == "cmd":
        os.system("start cmd")
    else:
        speak(f"App '{app_name}' is not supported.")

def close_app(app_name):
    if app_name == "notepad":
        os.system("taskkill /f /im notepad.exe")
    elif app_name == "calculator":
        os.system("taskkill /f /im calc.exe")
    elif app_name == "chrome":
        os.system("taskkill /f /im chrome.exe")
    elif app_name == "command prompt" or app_name == "cmd":
        os.system("taskkill /f /im cmd.exe")
    else:
        speak(f"App '{app_name}' is not supported.")

def run_assistant():
    now = datetime.now()
    current_time = now.strftime("%H:%M:%S")
    hour = now.hour

    if 5 <= hour < 12:
        greeting = "Good morning!"
    elif 12 <= hour < 17:
        greeting = "Good afternoon!"
    elif 17 <= hour < 21:
        greeting = "Good evening!"
    else:
        greeting = "Good night!"

    speak(f"{greeting} Current time is {current_time}")

    r = sr.Recognizer()
    with sr.Microphone() as source:
        speak("I'm listening. Say a command like open notepad or close chrome.")
        r.adjust_for_ambient_noise(source)
        audio = r.listen(source)

    try:
        text = r.recognize_google(audio)
        print(f"You said: {text}")

        command = text.lower()

        if "open" in command:
            if "notepad" in command:
                open_app("notepad")
            elif "calculator" in command:
                open_app("calculator")
            elif "chrome" in command:
                open_app("chrome")
            elif "command prompt" in command or "cmd" in command:
                open_app("cmd")
            else:
                speak("App not recognized to open.")
        elif "close" in command:
            if "notepad" in command:
                close_app("notepad")
            elif "calculator" in command:
                close_app("calculator")
            elif "chrome" in command:
                close_app("chrome")
            elif "command prompt" in command or "cmd" in command:
                close_app("cmd")
            else:
                speak("App not recognized to close.")
        else:
            speak("No valid command found.")

    except sr.UnknownValueError:
        speak("Sorry, I could not understand what you said.")
    except sr.RequestError as e:
        speak(f"Could not request results from Google Speech Recognition service; {e}")

# --------------------------
# GUI Functions
# --------------------------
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

def reset():
    entry_username.delete(0, tk.END)
    entry_mail.delete(0, tk.END)
    entry_contact.delete(0, tk.END)
    entry_password.delete(0, tk.END)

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
                    # Start assistant in a new thread to prevent freezing GUI
                    threading.Thread(target=run_assistant).start()
                    return

        messagebox.showerror("Login Failed", "Invalid Mail ID or Password!", parent=login_window)

    tk.Button(login_window, text="Login", command=perform_login, width=10).grid(row=2, column=1, pady=20)

# --------------------------
# GUI Setup
# --------------------------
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
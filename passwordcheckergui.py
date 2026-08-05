import tkinter as tk
import re

show_password = False


def toggle_password():
    global show_password

    if show_password:
        entry.config(show="*")
        show_password = False
    else:
        entry.config(show="")
        show_password = True


def clear_text():
    entry.delete(0, tk.END)
    output.config(text="")


def check_password():
    password = entry.get()
    score = 0
    suggestions = []

    if len(password) >= 8:
        score += 1
    else:
        suggestions.append("Use at least 8 characters")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        suggestions.append("Add uppercase letter")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        suggestions.append("Add lowercase letter")

    if re.search(r"\d", password):
        score += 1
    else:
        suggestions.append("Add number")

    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        suggestions.append("Add special character")

    if score <= 2:
        result = "Weak"
    elif score <= 4:
        result = "Medium"
    else:
        result = "Strong"

    output.config(
        text=f"Password Strength: {result}\n\nSuggestions:\n"
        + "\n".join(suggestions)
    )


root = tk.Tk()
root.title("Password Strength Checker")
root.geometry("400x350")
root.configure(bg="#1e1e1e")

title = tk.Label(
    root,
    text="Password Strength Checker",
    font=("Arial", 16, "bold"),
    bg="#1e1e1e",
    fg="white"
)
title.pack(pady=10)

label = tk.Label(
    root,
    text="Enter Password",
    bg="#1e1e1e",
    fg="white"
)
label.pack(pady=5)

entry = tk.Entry(root, show="*", width=30)
entry.pack()

show_button = tk.Button(
    root,
    text="Show / Hide",
    command=toggle_password
)
show_button.pack(pady=5)

check_button = tk.Button(
    root,
    text="Check Strength",
    command=check_password
)
check_button.pack(pady=5)

clear_button = tk.Button(
    root,
    text="Clear",
    command=clear_text
)
clear_button.pack(pady=5)

exit_button = tk.Button(
    root,
    text="Exit",
    command=root.destroy
)
exit_button.pack(pady=5)

output = tk.Label(
    root,
    text="",
    justify="left",
    bg="#1e1e1e",
    fg="white"
)
output.pack(pady=10)

root.mainloop()
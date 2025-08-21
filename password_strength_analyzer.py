import re
import tkinter as tk
from tkinter import messagebox, ttk

def check_password_strength(password):
    strength = 0
    feedback = []

    if len(password) < 8:
        feedback.append("❌ Too short (min 8 characters).")
    else:
        strength += 1

    if re.search(r"[a-z]", password):
        strength += 1
    else:
        feedback.append("❌ Add lowercase letters.")

    if re.search(r"[A-Z]", password):
        strength += 1
    else:
        feedback.append("❌ Add uppercase letters.")

    if re.search(r"[0-9]", password):
        strength += 1
    else:
        feedback.append("❌ Add numbers.")

    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        strength += 1
    else:
        feedback.append("❌ Add special characters.")

    if strength == 5:
        return "✅ Strong password!", feedback
    elif strength >= 3:
        return "⚠️ Moderate password.", feedback
    else:
        return "❌ Weak password.", feedback

def on_submit():
    password = password_var.get()
    result, suggestions = check_password_strength(password)

    tips = "\n".join(suggestions) if suggestions else "No suggestions needed."
    messagebox.showinfo("Password Analysis", f"{result}\n\nSuggestions:\n{tips}")

def toggle_password_visibility():
    if show_password_var.get():
        entry.config(show="")
    else:
        entry.config(show="*")

# GUI setup
root = tk.Tk()
root.title("🔐 Password Strength Analyzer")
root.geometry("400x250")
root.resizable(False, False)
root.configure(bg="#f0f4f7")

# Style configuration
style = ttk.Style()
style.configure("TLabel", background="#f0f4f7", font=("Segoe UI", 12))
style.configure("TButton", font=("Segoe UI", 11), padding=6)
style.configure("TEntry", font=("Segoe UI", 12))

# Widgets
title_label = ttk.Label(root, text="🔒 Enter your password:", font=("Segoe UI", 14, "bold"))
title_label.pack(pady=15)

password_var = tk.StringVar()
entry = ttk.Entry(root, textvariable=password_var, show="*", width=30)
entry.pack(pady=5)

# Show password checkbox
show_password_var = tk.BooleanVar()
show_password_check = ttk.Checkbutton(root, text="Show Password", variable=show_password_var, command=toggle_password_visibility)
show_password_check.pack(pady=5)

# Submit button
submit_btn = ttk.Button(root, text="Check Strength", command=on_submit)
submit_btn.pack(pady=15)

# Footer (optional)
footer = ttk.Label(root, text="Created with ❤️ in Python", font=("Segoe UI", 9, "italic"))
footer.pack(side="bottom", pady=5)

root.mainloop()

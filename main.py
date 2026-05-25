import tkinter as tk
import re

# Check Password Function
def analyze_password():

    password = password_box.get()

    strength = 0
    suggestions = []

    # Length
    if len(password) >= 8:
        strength += 1
    else:
        suggestions.append("Use at least 8 characters")

    # Uppercase
    if re.search(r"[A-Z]", password):
        strength += 1
    else:
        suggestions.append("Add uppercase letters")

    # Lowercase
    if re.search(r"[a-z]", password):
        strength += 1
    else:
        suggestions.append("Add lowercase letters")

    # Numbers
    if re.search(r"\d", password):
        strength += 1
    else:
        suggestions.append("Add numbers")

    # Symbols
    if re.search(r"[!@#$%^&*]", password):
        strength += 1
    else:
        suggestions.append("Add special symbols")

    # Result
    if strength == 5:
        result = "Very Strong Password"

    elif strength >= 3:
        result = "Average Password"

    else:
        result = "Weak Password"

    result_label.config(text=result)

    feedback_box.delete("1.0", tk.END)

    if suggestions:

        for item in suggestions:
            feedback_box.insert(tk.END, "- " + item + "\n")

    else:
        feedback_box.insert(tk.END, "Excellent password security")


# Window
root = tk.Tk()

root.title("Password Analyzer")
root.geometry("500x400")

# Heading
heading = tk.Label(
    root,
    text="Password Analyzer",
    font=("Arial", 18, "bold")
)

heading.pack(pady=15)

# Entry
password_box = tk.Entry(
    root,
    width=35,
    show="*",
    font=("Arial", 12)
)

password_box.pack(pady=10)

# Button
check_btn = tk.Button(
    root,
    text="Analyze Password",
    command=analyze_password,
    width=20
)

check_btn.pack(pady=10)

# Result
result_label = tk.Label(
    root,
    text="",
    font=("Arial", 14, "bold")
)

result_label.pack(pady=10)

# Feedback
feedback_box = tk.Text(
    root,
    height=8,
    width=45
)

feedback_box.pack(pady=10)

# Run
root.mainloop()
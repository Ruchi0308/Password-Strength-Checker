
import tkinter as tk
from tkinter import ttk


# Check password requirements
def check_password(password):
    length = len(password) >= 12
    uppercase = any(char.isupper() for char in password)
    lowercase = any(char.islower() for char in password)
    number = any(char.isdigit() for char in password)
    special = any(not char.isalnum() and not char.isspace() for char in password)

    return length, uppercase, lowercase, number, special


# Calculate password score
def calculate_score(results):
    return sum(results)


# Check button function
def evaluate_password():
    password = password_entry.get()

    results = check_password(password)
    score = calculate_score(results)

    requirements = [
        "At least 12 characters",
        "Uppercase letter",
        "Lowercase letter",
        "Contains a number",
        "Special character"
    ]

    for i in range(5):
        status = "PASS" if results[i] else "FAIL"
        checklist_labels[i].config(
            text=f"{requirements[i]}: {status}"
        )

    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Moderate"
    else:
        strength = "Strong"

    strength_label.config(text=f"Strength: {strength}")
    score_label.config(text=f"Score: {score}/5")

    recommendations = []

    if not results[0]:
        recommendations.append("Use at least 12 characters.")
    if not results[1]:
        recommendations.append("Add an uppercase letter.")
    if not results[2]:
        recommendations.append("Add a lowercase letter.")
    if not results[3]:
        recommendations.append("Add a number.")
    if not results[4]:
        recommendations.append("Add a special character.")

    if score == 5:
        recommendations.append("You meet all five criteria!")

    recommendation_label.config(
        text="\n".join(recommendations)
    )


# Create application window
window = tk.Tk()
window.title("Password Strength Checker")
window.geometry("450x550")
window.resizable(False, False)

# Main heading
title_label = tk.Label(
    window,
    text="PASSWORD STRENGTH CHECKER",
    font=("Arial", 16, "bold")
)
title_label.pack(pady=20)

# Instructions
instruction_label = tk.Label(
    window,
    text="Enter a fictional test password:"
)
instruction_label.pack()

# Password input
password_entry = tk.Entry(
    window,
    width=30,
    font=("Arial", 12),
    show="*"
)
password_entry.pack(pady=10)

# Check button
check_button = tk.Button(
    window,
    text="Check Password",
    command=evaluate_password
)
check_button.pack(pady=10)

# Checklist heading
checklist_title = tk.Label(
    window,
    text="PASSWORD REQUIREMENTS",
    font=("Arial", 12, "bold")
)
checklist_title.pack(pady=10)

# Checklist labels
checklist_labels = []

for i in range(5):
    label = tk.Label(window, text="Not checked yet")
    label.pack()
    checklist_labels.append(label)

# Strength result
strength_label = tk.Label(
    window,
    text="Strength: Not checked",
    font=("Arial", 13, "bold")
)
strength_label.pack(pady=10)

# Score result
score_label = tk.Label(
    window,
    text="Score: 0/5"
)
score_label.pack()

# Recommendations
recommendation_title = tk.Label(
    window,
    text="RECOMMENDATIONS",
    font=("Arial", 12, "bold")
)
recommendation_title.pack(pady=10)

recommendation_label = tk.Label(
    window,
    text="Your recommendations will appear here.",
    justify="left"
)
recommendation_label.pack()

# Start application
window.mainloop()

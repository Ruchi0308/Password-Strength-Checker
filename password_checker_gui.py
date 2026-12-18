
import tkinter as tk
from tkinter import ttk


# COLORS
BACKGROUND = "#F3F0FF"
PURPLE = "#7655C9"
DARK_PURPLE = "#493477"
WHITE = "#FFFFFF"
TEXT = "#30264A"
GREEN = "#2E9D68"
RED = "#D95365"
YELLOW = "#D69B27"


# CHECK PASSWORD REQUIREMENTS
def check_password(password):
    length = len(password) >= 12
    uppercase = any(char.isupper() for char in password)
    lowercase = any(char.islower() for char in password)
    number = any(char.isdigit() for char in password)
    special = any(not char.isalnum() and not char.isspace() for char in password)

    return length, uppercase, lowercase, number, special


# CALCULATE SCORE
def calculate_score(results):
    return sum(results)


# SHOW OR HIDE PASSWORD
def toggle_password():
    if password_entry.cget("show") == "*":
        password_entry.config(show="")
        visibility_button.config(text="Hide")
    else:
        password_entry.config(show="*")
        visibility_button.config(text="Show")


# CHECK PASSWORD
def evaluate_password():
    password = password_entry.get()

    if not password:
        strength_label.config(
            text="Please enter a password.",
            fg=RED
        )
        score_label.config(text="No password entered")
        progress_bar["value"] = 0
        recommendation_label.config(text="Enter a fictional test password to begin.")

        for label in checklist_labels:
            label.config(
                text="○  Not checked yet",
                fg=TEXT
            )

        return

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
        if results[i]:
            status = "✓ PASS"
            color = GREEN
        else:
            status = "✗ FAIL"
            color = RED

        checklist_labels[i].config(
            text=f"{status}  {requirements[i]}",
            fg=color
        )

    if score <= 2:
        strength = "Weak"
        color = RED
    elif score <= 4:
        strength = "Moderate"
        color = YELLOW
    else:
        strength = "Strong"
        color = GREEN

    strength_label.config(
        text=f"Strength: {strength}",
        fg=color
    )

    score_label.config(text=f"{score}/5 requirements met")

    progress_bar["value"] = score * 20

    progress_bar.configure(
        style="Green.Horizontal.TProgressbar"
        if score == 5
        else "Purple.Horizontal.TProgressbar"
    )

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
        recommendations.append("Great! All five criteria are met.")

    recommendation_label.config(
        text="\n".join(recommendations)
    )


# CREATE WINDOW
window = tk.Tk()
window.title("Password Strength Checker")
window.geometry("500x690")
window.resizable(False, False)
window.configure(bg=BACKGROUND)


# PROGRESS BAR STYLES
style = ttk.Style()
style.theme_use("clam")

style.configure(
    "Purple.Horizontal.TProgressbar",
    troughcolor="#DED5F5",
    background=PURPLE,
    thickness=15
)

style.configure(
    "Green.Horizontal.TProgressbar",
    troughcolor="#DED5F5",
    background=GREEN,
    thickness=15
)


# MAIN TITLE
title_label = tk.Label(
    window,
    text="PASSWORD STRENGTH CHECKER",
    font=("Arial", 18, "bold"),
    bg=BACKGROUND,
    fg=DARK_PURPLE
)
title_label.pack(pady=(25, 5))


subtitle = tk.Label(
    window,
    text="Check the strength of a fictional test password",
    font=("Arial", 10),
    bg=BACKGROUND,
    fg=TEXT
)
subtitle.pack(pady=(0, 20))


# MAIN WHITE CARD
card = tk.Frame(
    window,
    bg=WHITE,
    padx=25,
    pady=20
)
card.pack(padx=30, fill="both", expand=True)


# PASSWORD INPUT
input_title = tk.Label(
    card,
    text="Enter your test password",
    font=("Arial", 11, "bold"),
    bg=WHITE,
    fg=TEXT
)
input_title.pack(anchor="w", pady=(5, 8))


input_frame = tk.Frame(card, bg=WHITE)
input_frame.pack(fill="x")

password_entry = tk.Entry(
    input_frame,
    font=("Arial", 12),
    show="*",
    relief="solid",
    bd=1
)
password_entry.pack(side="left", fill="x", expand=True, ipady=8)


visibility_button = tk.Button(
    input_frame,
    text="Show",
    command=toggle_password,
    bg="#E9E1FA",
    fg=DARK_PURPLE,
    relief="flat",
    padx=12
)
visibility_button.pack(side="right", padx=(8, 0), ipady=5)


# CHECK BUTTON
check_button = tk.Button(
    card,
    text="CHECK PASSWORD",
    command=evaluate_password,
    font=("Arial", 11, "bold"),
    bg=PURPLE,
    fg=WHITE,
    activebackground=DARK_PURPLE,
    activeforeground=WHITE,
    relief="flat",
    cursor="hand2"
)
check_button.pack(fill="x", pady=20, ipady=9)


# STRENGTH
strength_label = tk.Label(
    card,
    text="Strength: Not checked",
    font=("Arial", 15, "bold"),
    bg=WHITE,
    fg=TEXT
)
strength_label.pack(pady=(0, 5))


score_label = tk.Label(
    card,
    text="0/5 requirements met",
    font=("Arial", 10),
    bg=WHITE,
    fg=TEXT
)
score_label.pack(pady=(0, 8))


# PROGRESS BAR
progress_bar = ttk.Progressbar(
    card,
    length=350,
    maximum=100,
    value=0,
    style="Purple.Horizontal.TProgressbar"
)
progress_bar.pack(fill="x", pady=(0, 20))


# CHECKLIST
checklist_title = tk.Label(
    card,
    text="PASSWORD REQUIREMENTS",
    font=("Arial", 11, "bold"),
    bg=WHITE,
    fg=DARK_PURPLE
)
checklist_title.pack(anchor="w", pady=(0, 8))


checklist_labels = []

for i in range(5):
    label = tk.Label(
        card,
        text="○  Not checked yet",
        font=("Arial", 10),
        bg=WHITE,
        fg=TEXT
    )
    label.pack(anchor="w", pady=3)
    checklist_labels.append(label)


# RECOMMENDATIONS
recommendation_title = tk.Label(
    card,
    text="RECOMMENDATIONS",
    font=("Arial", 11, "bold"),
    bg=WHITE,
    fg=DARK_PURPLE
)
recommendation_title.pack(anchor="w", pady=(20, 5))


recommendation_label = tk.Label(
    card,
    text="Your recommendations will appear here.",
    font=("Arial", 10),
    bg=WHITE,
    fg=TEXT,
    justify="left",
    wraplength=390
)
recommendation_label.pack(anchor="w")


# START APPLICATION
window.mainloop()

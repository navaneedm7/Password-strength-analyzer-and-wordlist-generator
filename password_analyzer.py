import tkinter as tk
from tkinter import messagebox, filedialog, scrolledtext
from zxcvbn import zxcvbn
import math
import itertools


# ==============================
# DARK THEME COLORS
# ==============================

BG_COLOR = "#121212"
FRAME_COLOR = "#1E1E1E"
TEXT_COLOR = "#FFFFFF"
ENTRY_BG = "#2A2A2A"
BUTTON_COLOR = "#3A7FF6"
BUTTON_TEXT = "#FFFFFF"
OUTPUT_BG = "#1A1A1A"
HIGHLIGHT = "#00FF9C"


# ==============================
# PASSWORD ANALYSIS FUNCTIONS
# ==============================

def calculate_entropy(password):
    charset = 0

    if any(c.islower() for c in password):
        charset += 26
    if any(c.isupper() for c in password):
        charset += 26
    if any(c.isdigit() for c in password):
        charset += 10
    if any(c in "!@#$%^&*()_+-=" for c in password):
        charset += 14

    if charset == 0:
        return 0

    entropy = len(password) * math.log2(charset)
    return round(entropy, 2)


def analyze_password():
    password = password_entry.get()

    if not password:
        messagebox.showwarning("Warning", "Please enter a password.")
        return

    result = zxcvbn(password)
    score = result['score']

    strength_map = {
        0: "Very Weak",
        1: "Weak",
        2: "Fair",
        3: "Strong",
        4: "Very Strong"
    }

    entropy = calculate_entropy(password)

    output_box.delete(1.0, tk.END)
    output_box.insert(tk.END, "===== PASSWORD ANALYSIS =====\n\n", "highlight")
    output_box.insert(tk.END, f"Password: {password}\n")
    output_box.insert(tk.END, f"ZXCVBN Score: {score}/4 ({strength_map[score]})\n")
    output_box.insert(tk.END, f"Estimated Guesses: {result['guesses']}\n")
    output_box.insert(
        tk.END,
        "Crack Time (Offline Fast Hashing): "
        + result['crack_times_display']['offline_fast_hashing_1e10_per_second']
        + "\n"
    )
    output_box.insert(tk.END, f"Calculated Entropy: {entropy} bits\n\n")

    if entropy < 28:
        output_box.insert(tk.END, "Entropy Rating: Weak\n")
    elif 28 <= entropy < 36:
        output_box.insert(tk.END, "Entropy Rating: Moderate\n")
    elif 36 <= entropy < 60:
        output_box.insert(tk.END, "Entropy Rating: Strong\n")
    else:
        output_box.insert(tk.END, "Entropy Rating: Very Strong\n")


# ==============================
# WORDLIST GENERATOR
# ==============================

generated_words = []


def generate_wordlist():
    global generated_words

    name = name_entry.get()
    pet = pet_entry.get()
    year = year_entry.get()
    number = number_entry.get()

    if not (name and pet and year and number):
        messagebox.showwarning("Warning", "Please fill all wordlist fields.")
        return

    words = []
    base_words = [name, pet]

    for word in base_words:
        words.extend([
            word,
            word.lower(),
            word.upper(),
            word.capitalize()
        ])

    for word in base_words:
        words.extend([
            word + year,
            word + number,
            word + year + number
        ])

    specials = ["!", "@", "#", "123", "@123"]
    for word in base_words:
        for sp in specials:
            words.append(word + sp)

    leet_dict = {'a': '@', 'o': '0', 'i': '1', 'e': '3', 's': '$'}
    for word in base_words:
        temp = word
        for k, v in leet_dict.items():
            temp = temp.replace(k, v)
        words.append(temp)

    combos = list(itertools.permutations(base_words, 2))
    for combo in combos:
        words.append(combo[0] + combo[1])
        words.append(combo[0] + combo[1] + year)

    generated_words = list(set(words))

    output_box.delete(1.0, tk.END)
    output_box.insert(tk.END, "===== WORDLIST GENERATED =====\n\n", "highlight")
    output_box.insert(tk.END, f"Total words generated: {len(generated_words)}\n\n")

    for w in generated_words:
        output_box.insert(tk.END, w + "\n")


def export_wordlist():
    if not generated_words:
        messagebox.showwarning("Warning", "No wordlist generated.")
        return

    file_path = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text files", "*.txt")]
    )

    if file_path:
        with open(file_path, "w") as f:
            for word in generated_words:
                f.write(word + "\n")

        messagebox.showinfo("Success", "Wordlist exported successfully!")


# ==============================
# GUI DESIGN (DARK)
# ==============================

root = tk.Tk()
root.title("Password Security Tool - Dark Edition")
root.geometry("750x650")
root.configure(bg=BG_COLOR)
root.resizable(False, False)

# Title
tk.Label(root, text="Password Strength Analyzer",
         font=("Arial", 14, "bold"),
         bg=BG_COLOR,
         fg=HIGHLIGHT).pack(pady=10)

password_entry = tk.Entry(root, width=40, show="*",
                          bg=ENTRY_BG, fg=TEXT_COLOR,
                          insertbackground=TEXT_COLOR)
password_entry.pack(pady=5)

tk.Button(root, text="Analyze Password",
          command=analyze_password,
          bg=BUTTON_COLOR,
          fg=BUTTON_TEXT).pack(pady=5)

# Wordlist Section
tk.Label(root, text="Custom Wordlist Generator",
         font=("Arial", 14, "bold"),
         bg=BG_COLOR,
         fg=HIGHLIGHT).pack(pady=15)

frame = tk.Frame(root, bg=FRAME_COLOR)
frame.pack(pady=5)

def dark_label(parent, text, row):
    tk.Label(parent, text=text, bg=FRAME_COLOR,
             fg=TEXT_COLOR).grid(row=row, column=0, padx=5, pady=5)

def dark_entry(parent, row):
    e = tk.Entry(parent, bg=ENTRY_BG,
                 fg=TEXT_COLOR,
                 insertbackground=TEXT_COLOR)
    e.grid(row=row, column=1)
    return e

dark_label(frame, "Name:", 0)
name_entry = dark_entry(frame, 0)

dark_label(frame, "Pet Name:", 1)
pet_entry = dark_entry(frame, 1)

dark_label(frame, "Birth Year:", 2)
year_entry = dark_entry(frame, 2)

dark_label(frame, "Favorite Number:", 3)
number_entry = dark_entry(frame, 3)

tk.Button(root, text="Generate Wordlist",
          command=generate_wordlist,
          bg=BUTTON_COLOR,
          fg=BUTTON_TEXT).pack(pady=5)

tk.Button(root, text="Export Wordlist",
          command=export_wordlist,
          bg="#FF9800",
          fg="black").pack(pady=5)

# Output Box
output_box = scrolledtext.ScrolledText(root,
                                       width=85,
                                       height=18,
                                       bg=OUTPUT_BG,
                                       fg=TEXT_COLOR,
                                       insertbackground=TEXT_COLOR)
output_box.pack(pady=15)

output_box.tag_config("highlight", foreground=HIGHLIGHT)

root.mainloop()
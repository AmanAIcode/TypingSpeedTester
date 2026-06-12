import tkinter as tk
import time
import csv
import random
from datetime import datetime

# List of random sentences
paragraphs = {
    "Easy": [
        "The quick brown fox jumps over the lazy dog.",
        "Typing is a useful skill for life and work.",
        "Python makes programming simple and fun."
    ],
    "Medium": [
        "Artificial intelligence changes the world rapidly.",
        "Consistent practice improves your typing speed.",
        "Data science relies on accurate inputs and results."
    ],
    "Hard": [
        "Machine learning enhances many everyday applications.",
        "Short sentences can be surprisingly hard to type fast.",
        "Open source contribution extends learning far and wide.",
        "Debugging code requires patience and logical thinking."
    ]
}

# Global variables
start_time = None
current_paragraph = ""
streak_count = 0
user_name = ""
difficulty_level = "Easy"
timer_seconds = 60
timer_id = None

# --- Functions --- #

def start_test():
    global start_time, current_paragraph, streak_count
    user = name_entry.get().strip()
    if not user:
        result_label.config(text="Please enter your name first!")
        return
    global user_name
    user_name = user

    current_paragraph = random.choice(paragraphs[difficulty_level])
    paragraph_label.config(text=current_paragraph)
    input_box.config(state='normal')
    input_box.delete("1.0", tk.END)
    result_label.config(text="")
    streak_label.config(text="Streak: 0")
    wpm_label.config(text="WPM: 0.0")
    start_button.pack_forget()
    difficulty_frame.pack_forget()
    name_frame.pack_forget()
    input_box.focus()
    start_time = time.time()
    start_timer(timer_seconds)
    streak_count = 0

def update_streak(typed, paragraph):
    global streak_count
    words_typed = typed.strip().split()
    paragraph_words = paragraph.split()
    count = 0
    for i in range(min(len(words_typed), len(paragraph_words))):
        if words_typed[i] == paragraph_words[i]:
            count += 1
        else:
            break
    streak_count = count
    streak_label.config(text=f"Streak: {streak_count}")

def update_wpm(typed):
    if start_time is None:
        return
    elapsed = time.time() - start_time
    words = len(typed.strip().split())
    wpm = words / (elapsed / 60) if elapsed > 0 else 0
    wpm_label.config(text=f"WPM: {wpm:.2f}")

def highlight_text(event=None):
    typed_text = input_box.get("1.0", tk.END).strip()
    input_box.tag_remove("correct", "1.0", tk.END)
    input_box.tag_remove("wrong", "1.0", tk.END)
    for i in range(len(typed_text)):
        try:
            if typed_text[i] == current_paragraph[i]:
                input_box.tag_add("correct", f"1.{i}", f"1.{i+1}")
            else:
                input_box.tag_add("wrong", f"1.{i}", f"1.{i+1}")
        except IndexError:
            break
    update_streak(typed_text, current_paragraph)
    update_wpm(typed_text)

def submit_test():
    global start_time, timer_id
    if start_time is None:
        result_label.config(text="Click Start first!")
        return

    if timer_id:
        root.after_cancel(timer_id)

    end_time = time.time()
    typed_text = input_box.get("1.0", tk.END).strip()
    time_taken = end_time - start_time
    words = len(typed_text.split())
    wpm = words / (time_taken / 60) if time_taken > 0 else 0
    correct_chars = sum(1 for i in range(min(len(typed_text), len(current_paragraph)))
                        if typed_text[i] == current_paragraph[i])
    accuracy = (correct_chars / len(current_paragraph)) * 100 if current_paragraph else 0

    result_label.config(text=f"Time: {time_taken:.2f}s | WPM: {wpm:.2f} | Accuracy: {accuracy:.2f}%")

    # Log to CSV
    with open("typing_log.csv", "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                         user_name, difficulty_level, wpm, accuracy, time_taken, current_paragraph, typed_text])

    # Update leaderboard
    update_leaderboard(user_name, wpm)

    input_box.config(state='disabled')
    start_button.pack(pady=5)
    difficulty_frame.pack(pady=5)
    name_frame.pack(pady=5)
    input_box.delete("1.0", tk.END)
    start_time = None

def start_timer(seconds):
    def countdown(sec):
        global timer_id
        if sec >= 0:
            timer_label.config(text=f"Time Left: {sec}s")
            timer_id = root.after(1000, countdown, sec-1)
        else:
            submit_test()
    countdown(seconds)

# --- Leaderboard --- #
def update_leaderboard(name, wpm):
    try:
        with open("typing_log.csv", "r") as file:
            lines = list(csv.reader(file))
    except FileNotFoundError:
        lines = []

    scores = [(line[1], float(line[3])) for line in lines if len(line) >= 4]
    scores.sort(key=lambda x: x[1], reverse=True)
    leaderboard_text = "Leaderboard (Top 5 WPM)\n"
    for i, (n, score) in enumerate(scores[:5]):
        leaderboard_text += f"{i+1}. {n} - {score:.2f} WPM\n"
    leaderboard_label.config(text=leaderboard_text)

# --- GUI Setup --- #
root = tk.Tk()
root.title("Typing Speed Tester")
root.geometry("800x500")

# Dark/Light Mode
def toggle_theme():
    if root.cget("bg") == "white":
        root.config(bg="#222")
        heading_label.config(bg="#222", fg="white")
        paragraph_label.config(bg="#222", fg="white")
        input_box.config(bg="#333", fg="white", insertbackground="white")
        result_label.config(bg="#222", fg="white")
        timer_label.config(bg="#222", fg="white")
        streak_label.config(bg="#222", fg="white")
        leaderboard_label.config(bg="#222", fg="white")
    else:
        root.config(bg="white")
        heading_label.config(bg="white", fg="black")
        paragraph_label.config(bg="white", fg="black")
        input_box.config(bg="white", fg="black", insertbackground="black")
        result_label.config(bg="white", fg="black")
        timer_label.config(bg="white", fg="black")
        streak_label.config(bg="white", fg="black")
        leaderboard_label.config(bg="white", fg="black")

heading_label = tk.Label(root, text="Typing Speed Tester", font=("Helvetica", 20))
heading_label.pack(pady=10)

# Name input
name_frame = tk.Frame(root)
tk.Label(name_frame, text="Enter Name:", font=("Helvetica", 12)).pack(side='left')
name_entry = tk.Entry(name_frame, font=("Helvetica", 12))
name_entry.pack(side='left', padx=5)
name_frame.pack(pady=5)

# Difficulty selection
difficulty_frame = tk.Frame(root)
tk.Label(difficulty_frame, text="Select Difficulty:", font=("Helvetica", 12)).pack(side='left')
difficulty_var = tk.StringVar(value="Easy")
for level in ["Easy", "Medium", "Hard"]:
    tk.Radiobutton(difficulty_frame, text=level, variable=difficulty_var,
                   value=level, command=lambda: set_difficulty(difficulty_var.get())).pack(side='left')
difficulty_frame.pack(pady=5)

def set_difficulty(level):
    global difficulty_level
    difficulty_level = level

# Paragraph display
paragraph_label = tk.Label(root, text="", wraplength=750, font=("Helvetica", 14))
paragraph_label.pack(pady=10)

# Timer
timer_label = tk.Label(root, text=f"Time Left: {timer_seconds}s", font=("Helvetica", 14))
timer_label.pack()

# Input box
input_box = tk.Text(root, height=5, width=80, state='disabled', font=("Consolas", 12))
input_box.pack(pady=10)
input_box.bind("<KeyRelease>", highlight_text)

# WPM and streak
wpm_label = tk.Label(root, text="WPM: 0.0", font=("Helvetica", 14))
wpm_label.pack()
streak_label = tk.Label(root, text="Streak: 0", font=("Helvetica", 14))
streak_label.pack()

# Buttons
start_button = tk.Button(root, text="Start", font=("Helvetica", 14), command=start_test)
start_button.pack(pady=5)

submit_button = tk.Button(root, text="Submit", font=("Helvetica", 14), command=submit_test)
submit_button.pack(pady=5)

theme_button = tk.Button(root, text="Toggle Dark/Light Mode", font=("Helvetica", 12), command=toggle_theme)
theme_button.pack(pady=5)

# Result
result_label = tk.Label(root, text="", font=("Helvetica", 14))
result_label.pack(pady=10)

# Leaderboard
leaderboard_label = tk.Label(root, text="Leaderboard (Top 5 WPM)", font=("Helvetica", 14), justify='left')
leaderboard_label.pack(pady=10)

# --- End of GUI --- #
root.mainloop()

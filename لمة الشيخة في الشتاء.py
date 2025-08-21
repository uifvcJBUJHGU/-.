import tkinter as tk
import random
from tkinter import messagebox

# الأسئلة والتحديات (كما في النسخة السابقة)
truth_questions = [
    "What is your biggest secret?",
    "Who do you miss the most right now?",
    "Have you ever lied to your best friend?",
    "Who is your crush?",
    "What’s your most embarrassing moment?"
]

dare_challenges = [
    "Act like a chicken for 10 seconds.",
    "Sing a song loudly.",
    "Do 10 push-ups.",
    "Talk like a baby for one minute.",
    "Spin around 10 times and try to walk straight."
]

fun_games = [  # 40 لعبة مضافة سابقاً
    "Do a silly dance for 15 seconds.", "Say the alphabet backward.",
    "Tell a funny joke.", "Pretend you're a robot for 30 seconds.",
    "Speak in a foreign accent for 1 minute.", "Imitate your favorite animal.",
    "Act like you're on a cooking show and make an imaginary meal.",
    "Create a story using only 5 words.", "Try to touch your nose with your tongue.",
    "Balance on one leg for 20 seconds.", "Make a paper airplane and fly it.",
    "Do your best evil laugh.", "Pretend to be an old person.",
    "Speak without using the letter 'a' for 30 seconds.",
    "Compliment every player in the game.", "Draw something with your eyes closed.",
    "Name 10 countries in 10 seconds.", "Say 5 tongue twisters fast.",
    "Act like you're in slow motion.", "Make up a new dance move and name it.",
    "Try to whistle a song.", "Act like you're invisible.",
    "Tell a secret you've never told anyone.", "Act like you're being chased by bees.",
    "Describe your day like it's a movie trailer.",
    "Act like a superhero with a weird power.", "Mimic a celebrity until someone guesses who it is.",
    "Pretend you're giving a weather forecast.", "Dance without music for 30 seconds.",
    "Say the names of 10 Pokémon.", "Make an animal sound and let others guess what it is.",
    "Pretend you're a news reporter.", "Act out your favorite movie scene.",
    "Tell a ghost story in 1 minute.", "Pretend your shoe is a phone and make a call.",
    "Try to juggle 3 random objects.", "Tell a joke that makes no sense.",
    "Pretend you're swimming in the air.", "Make a new handshake and teach it to someone.",
    "Do your best monster roar."
]

iq_questions = [
    {
        "text": "What is the next number in the sequence: 2, 4, 8, 16, ?",
        "options": ["A) 18", "B) 24", "C) 32", "D) 30"],
        "answer": "C"
    },
    {
        "text": "Which one is least like the other four?",
        "options": ["A) Dog", "B) Cat", "C) Lion", "D) Snake", "E) Tiger"],
        "answer": "D"
    },
    {
        "text": "If all Bloops are Razzies and all Razzies are Lazzies, are all Bloops definitely Lazzies?",
        "options": ["A) Yes", "B) No"],
        "answer": "A"
    }
]

players = []

def style_button(button):
    button.config(bg="#4CAF50", fg="white", font=("Arial", 12, "bold"), relief="raised", padx=10, pady=5)

def clear_screen():
    for widget in root.winfo_children():
        widget.destroy()

def start_game():
    players.clear()
    try:
        num = int(player_count_entry.get())
    except ValueError:
        messagebox.showerror("Error", "Enter a valid number of players.")
        return

    clear_screen()

    tk.Label(root, text="Enter player names:", bg=bg_color, font=title_font).pack(pady=10)
    for i in range(num):
        entry = tk.Entry(root, font=("Arial", 12))
        entry.pack(pady=5)
        players.append(entry)

    start_btn = tk.Button(root, text="Start Game", command=main_game)
    style_button(start_btn)
    start_btn.pack(pady=15)

def main_game():
    global players_list
    players_list = [entry.get() for entry in players if entry.get().strip()]
    if not players_list:
        messagebox.showerror("Error", "Please enter at least one player.")
        return

    clear_screen()
    tk.Label(root, text="🎮 Game Menu", font=title_font, bg=bg_color).pack(pady=20)

    for text, command in [
        ("Truth or Dare", truth_or_dare),
        ("Number Guessing", number_guessing),
        ("IQ Test", iq_test),
        ("Fun Games", fun_games_mode)
    ]:
        btn = tk.Button(root, text=text, command=command)
        style_button(btn)
        btn.pack(pady=5)

def truth_or_dare():
    clear_screen()
    player = random.choice(players_list)
    tk.Label(root, text=f"{player}, choose:", font=title_font, bg=bg_color).pack(pady=15)

    for choice in ["TRUTH", "DARE"]:
        btn = tk.Button(root, text=choice, command=lambda c=choice: show_truth_or_dare(c))
        style_button(btn)
        btn.pack(pady=5)

def show_truth_or_dare(choice):
    clear_screen()
    msg = random.choice(truth_questions) if choice == "TRUTH" else random.choice(dare_challenges)
    messagebox.showinfo(choice, msg)
    main_game()

def number_guessing():
    clear_screen()
    player = random.choice(players_list)
    target = random.randint(1, 1000)

    tk.Label(root, text=f"{player}, guess a number between 1 and 1000", font=text_font, bg=bg_color).pack(pady=10)
    guess_entry = tk.Entry(root, font=text_font)
    guess_entry.pack(pady=5)

    def check_guess():
        try:
            guess = int(guess_entry.get())
        except ValueError:
            messagebox.showerror("Error", "Enter a valid number.")
            return
        if guess == target:
            messagebox.showinfo("Result", "Correct! 🎉")
        else:
            messagebox.showinfo("Result", f"Wrong! The number was {target}")
        main_game()

    submit_btn = tk.Button(root, text="Submit", command=check_guess)
    style_button(submit_btn)
    submit_btn.pack(pady=10)

def iq_test():
    clear_screen()
    correct = [0]

    def ask(index):
        if index >= len(iq_questions):
            result = [
                "NO WAY IF YOU ARE SMART", "YOU ARE MAYBE SMART",
                "YOU ARE SMART", "YOUR IQ IS HIGH"
            ][correct[0]]
            messagebox.showinfo("IQ Result", result)
            main_game()
            return

        clear_screen()
        q = iq_questions[index]
        tk.Label(root, text=f"Q{index+1}: {q['text']}", font=text_font, bg=bg_color, wraplength=450).pack(pady=10)
        answer_var = tk.StringVar()
        for opt in q["options"]:
            val = opt[0]
            tk.Radiobutton(root, text=opt, variable=answer_var, value=val, bg=bg_color).pack(anchor="w")

        next_btn = tk.Button(root, text="Next", command=lambda: check_answer(answer_var.get(), q['answer'], index))
        style_button(next_btn)
        next_btn.pack(pady=10)

    def check_answer(given, correct_ans, index):
        if given.upper() == correct_ans:
            correct[0] += 1
        ask(index + 1)

    ask(0)

def fun_games_mode():
    clear_screen()
    player = random.choice(players_list)
    game = random.choice(fun_games)
    tk.Label(root, text=f"{player}, your fun game is:", font=title_font, bg=bg_color).pack(pady=15)
    tk.Label(root, text=game, font=text_font, wraplength=450, bg=bg_color).pack(pady=10)

    back_btn = tk.Button(root, text="Back to Menu", command=main_game)
    style_button(back_btn)
    back_btn.pack(pady=10)

# إعداد الواجهة
root = tk.Tk()
root.title("🧠 Truth or Dare + IQ & Games")
root.geometry("550x450")
bg_color = "#e6f2ff"
title_font = ("Arial", 16, "bold")
text_font = ("Arial", 12)
root.configure(bg=bg_color)

tk.Label(root, text="How many players?", font=title_font, bg=bg_color).pack(pady=10)
player_count_entry = tk.Entry(root, font=text_font)
player_count_entry.pack(pady=5)

start_btn = tk.Button(root, text="Enter", command=start_game)
style_button(start_btn)
start_btn.pack(pady=10)

root.mainloop()

import tkinter as tk
import random

colors = ["red", "blue", "green", "yellow"]
sequence = []
user_sequence = []
score = 0
game_running = False
after_ids = [] 

root = tk.Tk()
root.title("Simon Says - Memory Game")
root.geometry("400x500")
root.resizable(False, False)



def start_game():
    global sequence, user_sequence, score, game_running

    cancel_scheduled_events()  

    sequence = []
    user_sequence = []
    score = 0
    score_label.config(text="Score: 0")
    result_label.config(text="")
    game_running = True

    next_round()


def next_round():
    global user_sequence
    user_sequence = []
    sequence.append(random.choice(colors))
    play_sequence()


def play_sequence():
    cancel_scheduled_events()

    delay = 600
    for i, color in enumerate(sequence):
        after_id = root.after(delay * (i + 1),
                              lambda c=color: flash_button(c))
        after_ids.append(after_id)


def flash_button(color):
    button = buttons[color]
    button.config(bg="white")
    root.after(300, lambda: button.config(bg=color))


def button_click(color):
    global score, game_running

    if not game_running:
        return

    user_sequence.append(color)
    flash_button(color)

    if user_sequence != sequence[:len(user_sequence)]:
        game_over()
        return

    if len(user_sequence) == len(sequence):
        score += 1
        score_label.config(text=f"Score: {score}")
        root.after(1000, next_round)


def game_over():
    global game_running
    game_running = False
    result_label.config(text=f"Game Over! Final Score: {score}")


def cancel_scheduled_events():
    global after_ids
    for after_id in after_ids:
        root.after_cancel(after_id)
    after_ids = []

frame = tk.Frame(root)
frame.pack(pady=20)

buttons = {}

buttons["red"] = tk.Button(frame, bg="red", width=10, height=5,
                           command=lambda: button_click("red"))
buttons["blue"] = tk.Button(frame, bg="blue", width=10, height=5,
                            command=lambda: button_click("blue"))
buttons["green"] = tk.Button(frame, bg="green", width=10, height=5,
                             command=lambda: button_click("green"))
buttons["yellow"] = tk.Button(frame, bg="yellow", width=10, height=5,
                              command=lambda: button_click("yellow"))

buttons["red"].grid(row=0, column=0, padx=10, pady=10)
buttons["blue"].grid(row=0, column=1, padx=10, pady=10)
buttons["green"].grid(row=1, column=0, padx=10, pady=10)
buttons["yellow"].grid(row=1, column=1, padx=10, pady=10)

score_label = tk.Label(root, text="Score: 0", font=("Arial", 16))
score_label.pack(pady=10)

result_label = tk.Label(root, text="", font=("Arial", 14))
result_label.pack()

start_button = tk.Button(root, text="Start Game", font=("Arial", 12),
                         command=start_game)
start_button.pack(pady=5)

reset_button = tk.Button(root, text="Reset", font=("Arial", 12),
                         command=start_game)
reset_button.pack(pady=5)

root.mainloop()
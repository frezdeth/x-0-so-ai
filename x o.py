import tkinter as tk
from tkinter import messagebox
import random

root = tk.Tk()
root.title("Tic-Tac-Toe (vs AI)")
root.geometry("300x350")

player = "X"  # You are X
ai = "O"      # Computer is O

# Handle player move
def player_move(btn):
    if btn["text"] == "":
        btn["text"] = player
        if check_winner(player):
            messagebox.showinfo("Game Over", "You win! 🎉")
            reset_board()
        elif is_draw():
            messagebox.showinfo("Game Over", "It's a draw!")
            reset_board()
        else:
            ai_move()

# AI move (minimax for best move)
def ai_move():
    best_score = -1000
    best_move = None

    for i, btn in enumerate(buttons):
        if btn["text"] == "":
            btn["text"] = ai
            score = minimax(False)
            btn["text"] = ""
            if score > best_score:
                best_score = score
                best_move = i

    buttons[best_move]["text"] = ai
    if check_winner(ai):
        messagebox.showinfo("Game Over", "Computer wins 🤖")
        reset_board()
    elif is_draw():
        messagebox.showinfo("Game Over", "It's a draw!")
        reset_board()

# Minimax algorithm
def minimax(is_ai_turn):
    if check_winner(ai):
        return 1
    if check_winner(player):
        return -1
    if is_draw():
        return 0

    if is_ai_turn:
        best_score = -1000
        for btn in buttons:
            if btn["text"] == "":
                btn["text"] = ai
                score = minimax(False)
                btn["text"] = ""
                best_score = max(score, best_score)
        return best_score
    else:
        best_score = 1000
        for btn in buttons:
            if btn["text"] == "":
                btn["text"] = player
                score = minimax(True)
                btn["text"] = ""
                best_score = min(score, best_score)
        return best_score

# Check winner
def check_winner(symbol):
    combos = [
        [0,1,2], [3,4,5], [6,7,8],  # rows
        [0,3,6], [1,4,7], [2,5,8],  # columns
        [0,4,8], [2,4,6]            # diagonals
    ]
    for combo in combos:
        if all(buttons[i]["text"] == symbol for i in combo):
            return True
    return False

# Draw check
def is_draw():
    return all(btn["text"] != "" for btn in buttons)

# Reset game
def reset_board():
    for btn in buttons:
        btn["text"] = ""

# Create board buttons
buttons = []
for i in range(9):
    btn = tk.Button(root, text="", font=("Arial", 20), width=5, height=2,
                    command=lambda b=i: player_move(buttons[b]))
    btn.grid(row=i//3, column=i%3)
    buttons.append(btn)

# Reset button
reset_btn = tk.Button(root, text="Reset Game", font=("Arial", 12), command=reset_board)
reset_btn.grid(row=3, column=0, columnspan=3, sticky="nsew")

root.mainloop()

import tkinter as tk
import main

root = tk.Tk()

root.title("Wordle solver (UI)")
root.geometry("400x300")

class Button:
    def change_color(self):
        if self.state == "gray":
            self.state = "yellow"
        elif self.state == "yellow":
            self.state = "green"
        elif self.state == "green":
            self.state = "gray"
        
        self.button.config(bg=self.state)

    def __init__(self, text, state, x_pos):
        self.text = text
        self.state = state

        self.button = tk.Button(root, text=self.text, width=4, height=2, font=("Arial", 18), background=self.state, command=self.change_color)
        self.button.place(x=x_pos, y=75)

guess_to_use = main.generate_guess()

def generate_new():
    guess_to_use = main.intelligent_try_v2()

    buttons = [b1, b2, b3, b4, b5]

    for i, btn in enumerate(buttons):
        btn.button.config(text=guess_to_use[i], background="gray")
        btn.state = "gray"

def get_input():
    from main import positioned_words, wrong_words
    
    buttons = [b1, b2, b3, b4, b5]
    for i, btn in enumerate(buttons):
        if btn.state == "yellow":
            text = btn.text.lower()
            positioned_words.append(text)
            print("Appending: " + text)
        if btn.state == "gray":
            text = btn.text.lower()
            wrong_words.append(text)
            print("Appending: " + text)

    positioned_words = list(set(positioned_words))

    generate_new()

title = tk.Label(root, text="Wordle Solver (UI)", font=("Arial", 12))
title.place(x=140, y=25)

b1 = Button(guess_to_use[0], "gray", 15)
b2 = Button(guess_to_use[1], "gray", 90)
b3 = Button(guess_to_use[2], "gray", 165)
b4 = Button(guess_to_use[3], "gray", 240)
b5 = Button(guess_to_use[4], "gray", 315)

submit_button = tk.Button(root, text="Submit", font=("Arial", 14), bg="gray", command=get_input)
submit_button.place(x=160, y=200)

root.mainloop()
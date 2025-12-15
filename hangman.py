import tkinter as tk
from tkinter import messagebox
import random
import string
with open("C:\\Users\\Sanika M Sural\\btech\\1st sem\\python\\words.txt", "r") as f:
    word_list = [line.strip() for line in f]
word=random.choice(word_list).upper()

guessed=["_"]*len(word)

wrong=0

max_wrong=6

win_count=0

guessed_letters=[]

main=tk.Tk()
main.configure(bg="MistyRose2")
main.title("HANGMAN")
title_label = tk.Label(main, text="Hangman", font=("Times New Roman", 28, "bold"),bg=main["bg"],fg="black")
title_label.pack(pady=20)

word_label = tk.Label(main, text=" ".join(guessed), font=("Courier", 24), bg=main["bg"])
word_label.pack(pady=10)

win_label = tk.Label(main, text=f"Win Count: {win_count}", font=("Courier", 18), bg=main["bg"])
win_label.pack(pady=20)

canvas=tk.Canvas(main, width=300,height=300,bg="MistyRose2",bd=0, highlightthickness=0)
canvas.pack(side="left")

canvas.create_line(10,280,280,280,width=3)
canvas.create_line(280,280,280,10,width=3)
canvas.create_line(280,10,140,10,width=3)
canvas.create_line(140,10,140,40,width=3)

def draw_parts(n):
    if n==1:
        canvas.create_oval(120,40,160,80,width=3,tag="part")
    elif n==2:
        canvas.create_line(140,80,140,160,width=3,tag="part")
    elif n==3:
        canvas.create_line(140,160,110,230,width=3,tag="part")
    elif n==4:
        canvas.create_line(140,160,170,230,width=3,tag="part")
    elif n==5:
        canvas.create_line(140,100,100,150,width=3,tag="part")
    elif n==6:
        canvas.create_line(140,100,180,150,width=3,tag="part")
        ans = messagebox.askretrycancel("Status",f"Oops! You lost.\n The word was {word}")
        if ans:
            reset_game_lose() #calling reset_game_lose, defined below
        else:
            main.destroy() # destroying the GUI Window 
            

letter_frame=tk.Frame(main,bg="MistyRose2")
letter_frame.pack(side="right",padx=10,pady=10)

def handle_guess(l):
    global wrong
    guessed_letters.append(l)
    btn[l]["state"]="disabled" #btn is a dictionary
    if l in word:
        for i,let in enumerate(word):
            if let==l:
                guessed[i]=l
                word_label.config(text=" ".join(guessed))

    else:
        wrong+=1
        draw_parts(wrong) #calling draw_parts, defined above
    if "_" not in guessed:
        answer_yes = messagebox.askyesno("Status",f"YOU WON!!!\nDO YOU WANT TO START A NEW GAME?")
        if answer_yes :
            reset_game_win()
        else:
            main.destroy()
            

def reset_game_lose():
    global word, guessed, wrong, guessed_letters, win_count
    word = random.choice(word_list).upper()

    guessed = ["_"] * len(word)
    wrong = 0
    guessed_letters = []
    win_count=0

    word_label.config(text=" ".join(guessed))
    win_label.config(text=f"Win Count: {win_count}")

    canvas.delete("part")

    for b in btn.values():
        b.config(state="normal")

def reset_game_win():
    global word, guessed, wrong, guessed_letters, win_count
    word = random.choice(word_list).upper()

    guessed = ["_"] * len(word)
    wrong = 0
    guessed_letters = []
    win_count+=1

    word_label.config(text=" ".join(guessed))
    win_label.config(text=f"Win Count: {win_count}")

    canvas.delete("part")

    for b in btn.values():
        b.config(state="normal")

btn={}
for i,letter in enumerate(string.ascii_uppercase): #its a string
    b=tk.Button(letter_frame,text=letter,width=4,height=2,command=lambda l=letter:handle_guess(l)) #Calling handle_guess
    b.grid(row=i//9,column=i%9,padx=3,pady=3)
    btn[letter]=b #adding to dictionary


main.mainloop()

import os 
os.system('cls')
# ====================
import tkinter
import random

home_window = tkinter.Tk()
# rolls dice 🎲
dice_faces=['⚀','⚁','⚂','⚃','⚄','⚅']

home_window.minsize(400,400)
home_window.maxsize(400,400)
color = "#49d8ee"
home_window.config(bg=color)
home_window.title('Rolls Dice')

def rolls_dice():
    dice = random.choice(dice_faces)
    result.config(text=dice,font=('bold',150),bg=color)





home_window_title = tkinter.Label(home_window,text='🎲 Rolls Dice 🎲',font=('Helvetica',20),bg= color)
home_window_title.place(x=100,y=10)

run_button = tkinter.Button(home_window,text='Press',font=('Helvetica',15),padx=10,bg='#97bcc1',command=rolls_dice)
run_button.place(x=160,y=300)

result = tkinter.Label(home_window)
result.place(x=120,y=50)













home_window.mainloop()




















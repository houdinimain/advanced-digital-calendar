from tkinter import *
from time import strftime
window = Tk()

window.title("Digital Clock")

window.geometry("700x300")


window.config(background="green")

def clock():
    timeformat = strftime("%I:%M:%S,%p")
    dateformat = strftime("%A,%d,%B,%Y")
    datelabel.config(text = dateformat)
    timelabel.config(text = timeformat)
    timelabel.after(1000,clock)

timelabel = Label(window,fg = "black",font = ("arial",30))
timelabel.place(x = 410, y = 200)
datelabel = Label(window,fg = "black",font = ("arial",30)) 
datelabel.place(x = 50, y = 100)
clock()











window.mainloop()
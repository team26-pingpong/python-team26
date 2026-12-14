from tkinter import *

window = Tk()
window.title("readonly")
# used for displaying output
var_1 = StringVar()
ent_1 = Entry(window, width=20, state="readonly", textvariable=var_1)
ent_1.grid(padx=30, pady=10)
var_1.set("Hello World!")

window.mainloop()

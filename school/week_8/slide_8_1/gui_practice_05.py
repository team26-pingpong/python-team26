from tkinter import *
# lists, .bind
def change_bg_color(event):
    list_box["bg"] = list_box.get(list_box.curselection())
    # .curselection gives index number of current selection, i.e = (0,), (1,)...
    # acaba sözlüklerle nasıl çalışır?
    print(list_box.curselection())

window = Tk()
window.title("Change bg color")

L = ["yellow", "light blue", "red", "orange"]

var_1 = StringVar()
list_box = Listbox(window, width=10, height=10, listvariable=var_1)
# dont forget .grid()
list_box.grid(padx=100, pady=75)
var_1.set(tuple(L))

list_box.bind("<<ListboxSelect>>", change_bg_color)


window.mainloop()
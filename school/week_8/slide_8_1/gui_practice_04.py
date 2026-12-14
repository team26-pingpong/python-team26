from tkinter import*

window = Tk()
window.title("Listbox")

# at first we need a list
L = ["yellow", "red", "blue", "green"]

var_1 = StringVar()

list_1 = Listbox(window, width=10, height=5, listvariable=var_1)
list_1.grid(padx=100, pady=15)

var_1.set(tuple(L))
window.mainloop()

# acaba file system nasıl çalışıyor, yani mesela bu listboxta bir şeye tıkladın
# yeni bir window mu açılıyor? windowları birbirine nasıl bağlayacan?

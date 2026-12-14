from tkinter import *

window = Tk()
window.title("Scroll bar")

y_scroll = Scrollbar(window, orient=VERTICAL)
y_scroll.grid(padx=120, pady=35)

window.mainloop()

from tkinter import *
# sort items of list

# we need (event) for .bind() function
def sort_colors(event):
    L.sort()
    colors.set(tuple(L))

window = Tk()

window.title("Sorting")

L = ["yellow", "light blue", "red", "orange"]
colors = StringVar()
list_of_colors = Listbox(window, width=20, height=15, listvariable=colors)
list_of_colors.grid(padx=75, pady=15)
colors.set(tuple(L))

# button-3 means right mouse click
list_of_colors.bind("<Button-3>", sort_colors)

window.mainloop()

import tkinter as tk

window = tk.Tk()
window.title("New England")

# take city names
L = []
infile = open("cities.txt", "r")
L = [line.strip() for line in infile]
infile.close()

cities = tk.StringVar()

y_scroll = tk.Scrollbar(window, orient="vertical")
y_scroll.grid(row=0, column=1, padx=(0,100), pady=5, sticky="NS")

list_of_cities = tk.Listbox(window, width=10, height=5, listvariable=cities, yscrollcommand=y_scroll.set)
list_of_cities.grid(row=0, column=0,padx=(100,0), pady=5, sticky="E")
cities.set(tuple(L))

# you can write it like """y_scroll = tk.Scrollbar(window, orient="vertical", command=list_of_cities.yview)""", but you will get list_of_cities is not defined error.
y_scroll["command"] = list_of_cities.yview

window.mainloop()
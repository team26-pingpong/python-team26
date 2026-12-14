from tkinter import *

def find_largest_number():
    L = []
    # "var"s are StringVar and cannot be an argument for float(), or you cant change them directly. use set() and get() 
    L.append(float(var_1.get()))
    L.append(float(var_2.get()))
    L.append(float(var_3.get()))
    max_num = max(L)
    if max_num % 1 == 0:
        max_num = int(max_num)
    var_4.set(max_num)
    # mesela hata bulduğunda, numara yerine string girdiğinde, bunu terminalde göstermek yerine bir hata balonu( başka bir Tk()) çıkarsın, aslında basit. 

window = Tk()
window.title("Largest Number")

# entry widget does not have a "height=" arg. because chars or ints have constant height.
# in entry you need a "textvariable=", i.e you need a variable_1 = stringvar()... you cannot use "text=" arg. in an entry, even if it is a "read only" entry 
# Label, Button and Tk have "text=" arg.
var_1 = StringVar()
inp_1 = Entry(window, width=10, textvariable=var_1)
inp_1.grid(padx=(0,100), pady=5, sticky="W", row=0, column=1)

var_2 = StringVar()
inp_2 = Entry(window, width=10, textvariable=var_2)
inp_2.grid(padx=(0,100), pady=5, sticky="W", row=1, column=1)

var_3 = StringVar()
inp_3 = Entry(window, width=10, textvariable=var_3)
inp_3.grid(padx=(0,100), pady=5, sticky="W", row=2, column=1)

# for labels, you need to use "text=" arg.
# reliefs are rectangles around number labels
lab_1 = Label(window, text="Number 1:", width=10, relief="ridge")
lab_1.grid(padx=(100,5), pady=5, sticky="E", row=0, column=0)

lab_2 = Label(window, text="Number 2:", width=10, relief="ridge")
lab_2.grid(padx=(100,5), pady=5, sticky="E", row=1, column=0)

lab_3 = Label(window, text="Number 3:", width=10, relief="ridge")
lab_3.grid(padx=(100,5), pady=5, sticky="E", row=2, column=0)

# button
but_1 = Button(window, text="Find Largest Number", bg="light green", command=find_largest_number)
but_1.grid(pady=5, row=3, columnspan=2)
# largest
lab_4 = Label(window, text="Largest:", width=10)
lab_4.grid(padx=(100,0), pady=5, sticky="E", row=4, column=0)

var_4 = StringVar()
inp_4 = Entry(window, width=10, state="readonly", textvariable=var_4)
inp_4.grid(pady=5, row=4, column=1, sticky="W")

window.mainloop()
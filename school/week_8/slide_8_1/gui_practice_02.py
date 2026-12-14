from tkinter import*

def convert_to_upper():
    var_1.set(var_1.get().upper())

window = Tk()
window.title("Entry Widget")
var_1 = StringVar()

# textvariable arg helps us to take input,
# if entry widg state is read only,
# we cant give input, thus we need var_1.set()
ent_1 = Entry(window, textvariable=var_1)
ent_1.grid(padx=100, pady=15, row=0)

btn_up = Button(window, text="Upper", bg="black", fg="white", command=convert_to_upper)
btn_up.grid(padx=15, pady=15, row=1)

# I didnt understand what bind do
# ent_1.bind("<button-3>", convert_to_upper) means right click,
# for this you need to define func as def convert_to_upper(event):
window.mainloop()


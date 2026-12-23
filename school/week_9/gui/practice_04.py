from tkinter import *

### listbox, curselection
def sirala():
    lst = list(lb.get(0, END))
    lst.sort()
    lb.delete(0, END)
    for obj in lst:
        lb.insert(END, obj)

def ekle():
    lb.insert(END, ent.get())
    ent.delete(0, END)

def sil():
    secili = lb.curselection()
    if not secili:  # Hiçbir şey seçili değilse çökmeden çık
        return
    lb.delete(secili[0])

window = Tk()

# frame gerekli olmayabilir.
ust_panel = Frame(window, padx=10, pady=10)
ust_panel.grid(row=0, column=0)
orta_panel = Frame(window, padx=10, pady=10)
orta_panel.grid(row=1, column=0)

alt_panel = Frame(window, padx=10, pady=10)
alt_panel.grid(row=2, column=0)

ent = Entry(ust_panel)
ent.grid(row=0, column=0)

Button(ust_panel, text="Ekle", command=ekle).grid(row=0, column=1)

lb = Listbox(orta_panel, height=5, exportselection=0)
lb.grid(row=0, column=0, padx=(0,10))

# scroll bar ekleyelim
sb = Scrollbar(orta_panel, orient="vertical", command=lb.yview)
sb.grid(row=0, column=1, sticky="NS")
lb["yscrollcommand"] = sb.set

Button(orta_panel, text="Seçiliyi Sil", command=sil).grid(row=0,column=2)
Button(alt_panel, text="Sırala", command=sirala).grid(row=0,column=0)

window.mainloop()

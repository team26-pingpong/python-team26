from tkinter import *
from tkinter import messagebox

def karesini_al():
    try:
        sayi = float(ent.get())
        messagebox.showinfo("Sonuç", f"Karesi: {sayi ** 2}")
    except ValueError:
        messagebox.showerror("Hatalı Girdi", "Lütfen geçerli bir sayı girin!")

window = Tk()
ent = Entry(window)
ent.grid(row=0, column=0)
Button(window, text="Hesapla", command=karesini_al).grid(row=0, column=1)
window.mainloop()
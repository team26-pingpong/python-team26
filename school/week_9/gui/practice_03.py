from tkinter import *

### frame

window = Tk()

# 1. Panelleri oluştur ve ana pencereye yerleştir
# artık windowu sadece frame içinde kullanıyoruz. başka bir şey
# oluşturduğumuzda window yerine frame kullanacağız.
# örnek: "Label(ust_panel) 

ust_panel = Frame(window, padx=10, pady=10)
ust_panel.grid(row=0, column=0)

alt_panel = Frame(window, padx=10, pady=10)
alt_panel.grid(row=1, column=0)

# 2. Widget'ları doğrudan panellerin içine koy (kendi row=0'larından başlarlar)
Label(ust_panel, text="Ad:").grid(row=0, column=0)
Entry(ust_panel).grid(row=0, column=1)

Button(alt_panel, text="Kaydet").grid(row=0, column=0)
Button(alt_panel, text="Temizle").grid(row=0, column=1)

window.mainloop()
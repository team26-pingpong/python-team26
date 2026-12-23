from tkinter import *

# --- 1. ARKA PLAN (MANAGER SINIFI) ---
class ItemManager:
    def __init__(self):
        self.items = {}  # Örn: {"Elma": 25.0}

    def add_item(self, name, price):
        if name == "" or price < 0:
            raise ValueError("Geçersiz giriş")
        self.items[name] = price

    def get_names(self):
        return sorted(self.items.keys())

    def get_price(self, name):
        return self.items.get(name, 0.0)


# --- 2. ARAYÜZ (TKINTER SINIFI) ---
class App:
    def __init__(self, window):
        self.manager = ItemManager()
        window.title("Ürün Takip")

        # Girdi satırları (Label + Entry)
        Label(window, text="Ürün Adı:").grid(row=0, column=0, padx=5, pady=5, sticky=E)
        self.conName = StringVar()
        Entry(window, width=15, textvariable=self.conName).grid(row=0, column=1, padx=5, pady=5)

        Label(window, text="Fiyat:").grid(row=1, column=0, padx=5, pady=5, sticky=E)
        self.conPrice = StringVar()
        Entry(window, width=15, textvariable=self.conPrice).grid(row=1, column=1, padx=5, pady=5)

        # İşlem butonu (2 sütun kaplar)
        Button(window, text="Ekle", command=self.handle_add).grid(
            row=2, column=0, columnspan=2, pady=5
        )

        # Listbox (StringVar + listvariable ile beslenir)
        self.conList = StringVar()
        self.lstItems = Listbox(window, width=20, height=5, listvariable=self.conList)
        self.lstItems.grid(row=3, column=0, columnspan=2, padx=5, pady=5)
        self.lstItems.bind("<<ListboxSelect>>", self.handle_select)

        # Sadece okunabilir çıktı kutusu (ReadOnly Entry)
        Label(window, text="Sonuç:").grid(row=4, column=0, padx=5, pady=5, sticky=E)
        self.conOut = StringVar()
        Entry(window, width=15, state="readonly", textvariable=self.conOut).grid(
            row=4, column=1, padx=5, pady=5
        )

    def handle_add(self):
        try:
            name = self.conName.get().strip()
            price = float(self.conPrice.get())
            self.manager.add_item(name, price)

            # Listbox'ı güncellemek için listeyi tuple'a çevirip set() ediyoruz
            self.conList.set(tuple(self.manager.get_names()))
            self.conName.set("")
            self.conPrice.set("")
            self.conOut.set("Eklendi")
        except ValueError:
            self.conOut.set("Hatalı fiyat/ad!")

    def handle_select(self, event):
        sel = self.lstItems.curselection()
        if not sel:  # Seçim boşsa (odak kaybında) çökmemesi için
            return
        selected_name = self.lstItems.get(sel)
        price = self.manager.get_price(selected_name)
        self.conOut.set(f"{price:.2f} TL")


window = Tk()
App(window)
window.mainloop()
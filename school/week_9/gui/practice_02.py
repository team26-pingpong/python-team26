from tkinter import *

### class, radio, check and lambda

class kafe_programi():
    def __init__(self, window):          
        self.toplam = StringVar()
        self.boyut = StringVar(value="Orta")
        self.shot = IntVar()
        self.surup = IntVar()

        Radiobutton(window, text="Küçük(50TL)", variable=self.boyut, value="Küçük").grid(row=0,column=0)
        Radiobutton(window, text="Orta(70TL)", variable=self.boyut, value="Orta").grid(row=1,column=0)
        Radiobutton(window, text="Büyük(90TL)", variable=self.boyut, value="Büyük").grid(row=2,column=0)

        Checkbutton(window, text="Ekstra Shot(+15TL)", variable=self.shot).grid(row=3,column=0)
        Checkbutton(window, text="Ekstra Şurup(+10TL)", variable=self.surup).grid(row=4,column=0)

        Button(window, text="Normal Fiyat", command=lambda: self.hesapla(0)).grid(row=5,column=0)
        Button(window, text="Öğrenci İndirimi(%20)", command=lambda: self.hesapla(0.20)).grid(row=5,column=1)

        Label(window, text="Toplam:").grid(row=6,column=0)
        Entry(window, state="readonly", textvariable=self.toplam).grid(row=6, column=1)

    def hesapla(self, indirim):
        toplam = 0
        if self.shot.get() == 1:
            toplam += 15
        if self.surup.get() == 1:
            toplam += 10
        if self.boyut.get() == "Küçük":
            toplam += 50
        elif self.boyut.get() == "Orta":
            toplam += 70
        elif self.boyut.get() == "Büyük":
            toplam += 90
        toplam = toplam * (1 - indirim)
        self.toplam.set(f"{toplam:.2f} TL")

window = Tk()
kafe_programi(window)
window.mainloop()

# kafe_programi().program() demene gerek yok. def program()
# yazmana gerek kalmasın diye def __init__() kullan. python sınıfı 
# çağırdığın gibi initi çalıştıracak ve programı kuracaktır.
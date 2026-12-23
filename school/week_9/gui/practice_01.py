# guide bir sürü ek detay çıktı. sohbet 1'den devam

from tkinter import *

window = Tk()

### radio butonlar
boyut = StringVar(value="Orta")  # Başlangıçta "Orta" seçili olsun

Radiobutton(window, text="Küçük", variable=boyut, value="Küçük").grid(row=0, column=0)
Radiobutton(window, text="Orta",  variable=boyut, value="Orta").grid(row=1, column=0)
Radiobutton(window, text="Büyük", variable=boyut, value="Büyük").grid(row=2, column=0)

# Seçili olanı okumak için: boyut.get() -> "Küçük", "Orta" veya "Büyük" döner


### check butonlar
peynir_var = IntVar()
sos_var = IntVar()

Checkbutton(window, text="Ekstra Peynir", variable=peynir_var).grid(row=3, column=0)
Checkbutton(window, text="Acı Sos",       variable=sos_var).grid(row=4, column=0)

# Okumak için:
# if peynir_var.get() == 1: ...
# yani IntVar değeri ya 1 oluyor ya da 0. kutu işaretliyse 1.

### normal butonlar ve parametreli fonksiyonlar.
def renk_degistir(yeni_renk):
    lbl["fg"] = yeni_renk

lbl = Label(window, text="Merhaba!")
lbl.grid(row=5, column=0, columnspan=2)

# Aynı fonksiyonu farklı parametrelerle iki farklı butona bağlıyoruz:
# burada command=lambda: kullanmak gerekiyor çünkü renk_degistir() fonksiyonunun içinde
# parametre var. biz kodu çalıştırdığımız anda python bu fonksiyonu çalıştırır ve bir
# daha butonu kullanamayız. lambda ise fonksiyonu sadece butona basıldığında
# çalıştıracak şekilde ayarlıyor.
Button(window, text="Kırmızı Yap", command=lambda: renk_degistir("red")).grid(row=6, column=0)
Button(window, text="Mavi Yap",    command=lambda: renk_degistir("blue")).grid(row=6, column=1)

window.mainloop()

from tkinter import*

window = Tk()
window.title("Widgets")

lbl_principal = Label(window, text="principal:", bg="light blue")
lbl_principal.grid(padx=15, pady=15, row=0, column=0)

ent_name = Entry(window, width=20)
ent_name.grid(padx=15, pady=15, row=0, column=1, sticky="w")

btn_calculate = Button(window, text="Calculate", bg="light green")
btn_calculate.grid(padx=75, pady=75, )

window.mainloop()

## entry kısmını tam okumadım. merak ettiğim, kutuları nasıl birbirine yapıştırıyor veya sen şuraya git sen buraya diyorum
## button içinde centerli bir şey varsa yapıştır.
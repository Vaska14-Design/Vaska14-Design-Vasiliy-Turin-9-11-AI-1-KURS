import tkinter as tk 



root = Tk()


window = tk.Tk()
window.title('09.12.2026')
window.geometry("1000x900")


def click():
    print(f'кнопка была нажата')
    text_label.config(text='Кнопка была нажата!')


def clicka():
    print(f'Среда')
    killa_label.config(text='Среда')



label = tk.Label(window, text="9.12.2026")
label.pack(padx=10, pady=10)
window.config(background="#C3ABF1")
label.config(background="#884DBF",
            foreground='white',
            font=('#E6E6FA',55,'bold'),
            padx='25',
            pady='25',)




label = tk.Label(window, text="Василий Тюрин")
label.pack(padx=10, pady=10)
window.config(background="#C3ABF1")
label.config(background="#7A83E5",
            foreground='white',
            font=('#E6E6FA',55,'bold'),
            padx='25',
            pady='25',)




label = tk.Label(window, text="ИИ-11/9")
label.pack(padx=10, pady=10)
window.config(background="#C3ABF1")
label.config(background="#FE8CF5",
            foreground='white',
            font=('#E6E6FA',55,'bold'),
            padx='25',
            pady='25',)



text_label = tk.Label(window, text="",
            foreground='black',
            font=('Times new roman',10,'bold'),
            padx='30',
            pady='25',
            width='10')
text_label.pack()


text_button = tk.Button(window, text= 'нажать',
                        background= "#884DBF",
                        foreground="#FFFFFF",
                        font=('Times new roman',35,'bold'),
                        padx='25',
                        pady='20',
                        command=click )
text_button.pack(pady=10)


killa_label = tk.Button(window, text='',
                    foreground='black',
                    font=('Times new roman',10,'bold'),
                    padx=25,
                    pady=25,)
killa_label.pack()


def cloc():
    print(f"")
    killa_label.config(text='')


text_button = tk.Button(window, text= 'нажать',
                        background= "#884DBF",
                        foreground="#FFFFFF",
                        font=('Times new roman',35,'bold'),
                        padx='25',
                        pady='20',
                        command=clicka )
text_button.pack(pady=10)


def cloc():
    print(f"")
    killa_label.config(text='')


text_button = tk.Button(window, text= 'нажать',
                        background= "#884DBF",
                        foreground="#FFFFFF",
                        font=('Times new roman',35,'bold'),
                        padx='25',
                        pady='20',
                        command=cloc )
text_button.pack(pady=10)




window.mainloop()

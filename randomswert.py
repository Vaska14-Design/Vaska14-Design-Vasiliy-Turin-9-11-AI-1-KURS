import tkinter as tk
import random

window = tk.Tk()
window.title("Random project")
window.geometry("800x600")
window.resizable(False, False)
window.config(bg="black")

label = tk.Label(window, text="Random project", font=("Arial", 26), bg="black", fg="white")
label.pack(expand=True)




def click():
    label.config(text="Кнопка нажата!")
    print("Кнопка нажата!")


def reset():
    label.config(text="Random project")
    print("Сброс")


def rand():
    n = random.randint(1, 200)
    c = random.choice(["black", "white", "blue", "red", "yellow", "green", "purple"])
    label.config(text=str(n), bg=c)
    window.config(bg=c)
    print(n, c)


tk.Button(window, text="Нажать", command=click).pack(side="left", padx=5)
tk.Button(window, text="Сброс", command=reset).pack(side="left", padx=5)
tk.Button(window, text="Рандомайзер", command=rand).pack(side="left", padx=5)

window.mainloop()


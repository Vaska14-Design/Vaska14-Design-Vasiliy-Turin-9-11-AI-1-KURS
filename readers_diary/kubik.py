import random

while input("Бросить ещё? (да/нет): ") == "да":
    a, b = random.randint(1, 6), random.randint(1, 6)
    if a == b:
        print("Дубль!")
    elif a + b in (7, 11):
        print("Джекпот!")
    else:
        print("Сумма:", a + b)

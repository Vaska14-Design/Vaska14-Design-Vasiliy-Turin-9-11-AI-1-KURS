import random


def show_status(name, hunger, mood, energy):
    print("\n--- Состояние питомца ---")
    print("Имя:", name)
    print("Сытость:", hunger, "/ 100")
    print("Настроение:", mood, "/ 100")
    print("Энергия:", energy, "/ 100")
    print("-------------------------")


def feed_pet(hunger, mood, food_list):
    print("\nЧем покормить питомца?")
    for i in range(len(food_list)):
        print(i + 1, "-", food_list[i])

    choice = input("Выберите номер еды: ")

    if choice == "1":
        hunger = hunger + 20
        print("Питомец поел обычный корм.")
    elif choice == "2":
        hunger = hunger + 10
        mood = mood + 15
        print("Питомец съел вкусняшку и обрадовался!")
    elif choice == "3":
        hunger = hunger + 15
        print("Питомец попил воды и перекусил.")
    else:
        print("Такой еды нет, питомец остался голодным.")

    if hunger > 100:
        hunger = 100
    if mood > 100:
        mood = 100

    return hunger, mood


def play_with_pet(hunger, mood, energy, games_list):
    if energy < 20:
        print("\nПитомец слишком устал для игр. Ему нужно поспать.")
        return hunger, mood, energy

    print("\nВо что поиграем?")
    for i in range(len(games_list)):
        print(i + 1, "-", games_list[i])

    choice = input("Выберите номер игры: ")

    if choice == "1":
        mood = mood + 20
        energy = energy - 15
        hunger = hunger - 10
        print("Вы весело поиграли с мячиком!")
    elif choice == "2":
        mood = mood + 25
        energy = energy - 20
        hunger = hunger - 15
        print("Питомец набегался на прогулке!")
    elif choice == "3":
        mood = mood + 15
        energy = energy - 10
        hunger = hunger - 5
        print("Вы отлично провели время за игрой.")
    else:
        print("Неверный выбор игры.")

    if mood > 100:
        mood = 100

    return hunger, mood, energy


def sleep_pet(hunger, energy):
    print("\nПитомец лег спать...")
    energy = energy + 35
    hunger = hunger - 15

    if energy > 100:
        energy = 100

    print("Питомец выспался и восстановил силы!")
    return hunger, energy


def random_event(hunger, mood, energy):
    chance = random.randint(1, 4)
    if chance == 1:
        print("\n[Событие] Питомец нашел игрушку! Настроение +10.")
        mood = mood + 10
        if mood > 100:
            mood = 100
    elif chance == 2:
        print("\n[Событие] Питомец много бегал и проголодался. Сытость -10.")
        hunger = hunger - 10
    return hunger, mood, energy


def main():
    print("Добро пожаловать в игру 'Виртуальный питомец'!")
    pet_name = input("Придумайте имя для питомца: ").strip()
    if pet_name == "":
        pet_name = "Барсик"

    hunger = 70
    mood = 70
    energy = 70

    food = ["Сухой корм", "косточка", "китикэт"]
    games = ["Мячик", "Прогулка в парке", "Прятки"]

    is_running = True

    while is_running:
        show_status(pet_name, hunger, mood, energy)

        if hunger <= 0 or mood <= 0 or energy <= 0:
            print("\nК сожалению, один из показателей упал до нуля.")
            print("Игра окончена! Питомцу нужен лучший уход.")
            break

        print("\nЧто вы хотите сделать?")
        print("1 - Покормить")
        print("2 - Поиграть")
        print("3 - Уложить спать")
        print("4 - Ничего не делать (пропустить время)")
        print("0 - Выйти из игры")

        action = input("Ваш выбор: ").strip()

        if action == "1":
            hunger, mood = feed_pet(hunger, mood, food)
            hunger, mood, energy = random_event(hunger, mood, energy)
        elif action == "2":
            hunger, mood, energy = play_with_pet(hunger, mood, energy, games)
            hunger, mood, energy = random_event(hunger, mood, energy)
        elif action == "3":
            hunger, energy = sleep_pet(hunger, energy)
        elif action == "4":
            print("\nВремя идет...")
            hunger = hunger - 10
            mood = mood - 10
            energy = energy - 10
        elif action == "0":
            print("\nВы вышли из игры. До встречи!")
            is_running = False
        else:
            print("\nНеизвестная команда, попробуйте снова.")


main()

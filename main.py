"""Скрипт з меню для багаторазового виконання завдань практичної роботи №3."""
import lab3

# Відповідність пунктів меню функціям модуля lab3
TASKS = {
    "1": lab3.task_proc2,
    "2": lab3.task_matrix2,
}

MENU = "\nМеню: 1 - Proc2, 2 - Matrix2, 0 - вихід"

if __name__ == "__main__":
    choice = ""
    while choice != "0":
        print(MENU)
        choice = input("Ваш вибір: ").strip()
        if choice in TASKS:
            # Функція повертає True, якщо завдання виконано без помилок
            if TASKS[choice]():
                print("Завдання виконано успішно.")
        elif choice != "0":
            print("Невірний номер завдання!")
    print("До побачення!")

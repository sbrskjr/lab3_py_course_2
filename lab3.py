"""Модуль з функціями для практичної роботи №3 (варіант 2)."""
import numpy as np


def power_a234(a):
    """Proc2. Повертає другий, третій і четвертий ступінь дійсного числа a."""
    return a ** 2, a ** 3, a ** 4


def power_a234_for_list(numbers):
    """Викликає power_a234 для кожного числа зі списку numbers.
    Повертає список кортежів (a^2, a^3, a^4).
    """
    result = []
    for a in numbers:
        result.append(power_a234(a))
    return result


def task_proc2():
    """Proc2. Ввести п'ять дійсних чисел, знайти їх другий, третій
    і четвертий ступінь та вивести результати.
    """
    numbers = []
    try:
        for i in range(5):
            numbers.append(float(input(f"Число {i + 1}: ")))
        powers = power_a234_for_list(numbers)
    except ValueError:
        print("Помилка: потрібно ввести дійсне число!")
        return False
    except OverflowError:
        print("Помилка: число завелике для піднесення до ступеня!")
        return False

    # Кожному числу відповідає свій кортеж ступенів
    for a, (a2, a3, a4) in zip(numbers, powers):
        print(f"A = {a:.10g}: A^2 = {a2:.10g}, "
              f"A^3 = {a3:.10g}, A^4 = {a4:.10g}")
    return True


def process_matrix(filename):
    """Matrix2. Зчитує з файлу матрицю M x N і номер стовпця K.
    Повертає суму і добуток елементів K-го стовпця та суму заданої
    матриці з одиничною матрицею того ж розміру.

    Перший рядок файлу містить числа M N K, далі йдуть рядки матриці.
    Якщо дані у файлі некоректні, виникає виняток ValueError.
    """
    with open(filename, encoding="utf-8") as file:
        m, n, k = map(int, file.readline().split())
        # Порожні рядки пропускаємо, решту перетворюємо на числа
        rows = [line.split() for line in file if line.strip()]
    matrix = np.array(rows, dtype=float)

    # Розмір матриці має збігатися із заявленим, а стовпець K - існувати
    if matrix.shape != (m, n) or not 1 <= k <= n:
        raise ValueError

    # Стовпці в numpy рахуються з нуля, тому K-й стовпець має індекс k - 1
    column = matrix[:, k - 1]
    changed_matrix = matrix + np.ones((m, n))
    return np.sum(column), np.prod(column), changed_matrix


def task_matrix2():
    """Matrix2. Ввести ім'я файлу, обробити матрицю з нього
    та вивести результати.
    """
    filename = input("Ім'я файлу з матрицею: ").strip()
    try:
        col_sum, col_prod, changed_matrix = process_matrix(filename)
    except OSError:
        print("Помилка: не вдалося відкрити файл!")
        return False
    except ValueError:
        print("Помилка: некоректні дані у файлі!")
        return False

    print(f"Сума елементів K-го стовпця: {col_sum:.10g}")
    print(f"Добуток елементів K-го стовпця: {col_prod:.10g}")
    print("Сума заданої матриці з одиничною:")
    print(changed_matrix)
    return True

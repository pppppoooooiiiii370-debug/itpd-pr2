"""Консольный калькулятор (только стандартная библиотека Python 3)."""

import math

PRECISION = 10

MENU = """
===== Калькулятор =====
1. Сложение
2. Вычитание
3. Умножение
4. Деление
5. Среднее арифметическое списка
6. Помощь
0. Выход
"""


# ---------- Операции ----------

def add(a, b):
    """Возвращает сумму двух чисел."""
    return a + b


def subtract(a, b):
    """Возвращает разность двух чисел."""
    return a - b


def multiply(a, b):
    """Возвращает произведение двух чисел."""
    return a * b


def divide(a, b):
    """Возвращает частное двух чисел. Ошибка при делении на ноль."""
    if b == 0:
        raise ZeroDivisionError("деление на ноль невозможно.")
    return a / b


def average(numbers):
    """Вычисляет среднее арифметическое списка чисел."""
    if not numbers:
        raise ValueError("список чисел пуст.")
    return sum(numbers) / len(numbers)


# ---------- Ввод и вывод ----------

def parse_number(text):
    """Преобразует строку в число. Бросает ValueError при ошибке."""
    value = float(text.strip().replace(",", "."))
    if not math.isfinite(value):
        raise ValueError("недопустимое значение числа.")
    return value


def read_number(prompt):
    """Запрашивает число, пока пользователь не введёт корректное."""
    while True:
        try:
            return parse_number(input(prompt))
        except ValueError:
            print("Ошибка ввода! Пожалуйста, введите число (например, 5 или 3.14).")


def read_numbers_list(prompt):
    """Читает числа через пробел. Пустая строка даёт пустой список."""
    parts = input(prompt).split()
    result = []
    for p in parts:
        try:
            result.append(parse_number(p))
        except ValueError:
            raise ValueError(f"некорректное число: '{p}'.")
    return result


def format_result(value):
    """Форматирует число для вывода, обрезая лишние нули."""
    if not math.isfinite(value):
        return "слишком большое число"
    value = round(value, PRECISION)
    if value == int(value):
        return str(int(value))
    return str(value)


# ---------- Обработчики пунктов меню ----------

def run_binary(operation, symbol):
    """Запрашивает два числа и выполняет над ними операцию."""
    a = read_number("Введите первое число: ")
    b = read_number("Введите второе число: ")
    try:
        result = operation(a, b)
    except ZeroDivisionError as error:
        print(f"Ошибка: {error}")
        return
    print(f"Результат: {format_result(a)} {symbol} {format_result(b)} = "
          f"{format_result(result)}")


def run_average():
    """Запрашивает список чисел и выводит среднее арифметическое."""
    try:
        numbers = read_numbers_list("Введите числа через пробел: ")
        result = average(numbers)
    except ValueError as error:
        print(f"Ошибка: {error}")
        return
    print(f"Среднее арифметическое: {format_result(result)}")


def show_help():
    """Выводит справку по использованию программы."""
    print("\n--- Помощь ---")
    print("1-4: базовые арифметические операции (сложение, вычитание, умножение, деление).")
    print("5: вычисление среднего арифметического для списка чисел (вводите через пробел).")
    print("6: вызов этой справки.")
    print("0: выход из программы.")
    print("--------------\n")

def main():
    """Главная функция, запускающая цикл меню."""
    actions = {
        "1": lambda: run_binary(add, "+"),
        "2": lambda: run_binary(subtract, "-"),
        "3": lambda: run_binary(multiply, "*"),
        "4": lambda: run_binary(divide, "/"),
        "5": run_average,
        "6": show_help,
    }
    try:
        while True:
            print(MENU)
            choice = input("Введите номер пункта из меню: ").strip()
            if choice == "0":
                print("До свидания!")
                break
            action = actions.get(choice)
            if action is None:
                print("Ошибка: неверный пункт меню, выберите от 0 до 5.")
                continue
            action()
    except (KeyboardInterrupt, EOFError):
        print("\nВвод прерван. До свидания!")


if __name__ == "__main__":
    main()
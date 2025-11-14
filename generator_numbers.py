import re
from typing import Callable, Iterator


def generator_numbers(text: str) -> Iterator[float]:
    """
    Генерує всі дійсні числа з тексту як float.

    Вважаємо, що числа записані коректно (наприклад: 1000.01, 27.45, 324.00)
    та відокремлені пробілами. Можуть стояти поряд із розділовими знаками
    (кома, крапка тощо).
    """
    # Шукаємо послідовності цифр з необов'язковою десятковою частиною
    pattern = r"\b\d+(?:\.\d+)?\b"

    for match in re.finditer(pattern, text):
        number_str = match.group()
        yield float(number_str)


def sum_profit(text: str, func: Callable[[str], Iterator[float]]) -> float:
    """
    Обчислює суму всіх чисел в тексті, використовуючи
    передану функцію-генератор (наприклад, generator_numbers).
    """
    total = 0.0

    for number in func(text):
        total += number

    return total


# Приклад використання
if __name__ == "__main__":
    text = (
        "Загальний дохід працівника складається з декількох частин: "
        "1000.01 як основний дохід, доповнений додатковими надходженнями "
        "27.45 та 324.00 доларів."
    )

    total_income = sum_profit(text, generator_numbers)
    print(f"Загальний дохід: {total_income}")  # Очікуємо: 1351.46

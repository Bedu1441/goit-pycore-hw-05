def caching_fibonacci():
    
    cache = {}  # тут зберігаємо вже пораховані значення

    def fibonacci(n: int) -> int:
        """Обчислює n-те число Фібоначчі рекурсивно з кешуванням."""
        # базові випадки
        if n <= 0:
            return 0
        if n == 1:
            return 1

        # якщо вже рахували це n раніше – повертаємо з кешу
        if n in cache:
            return cache[n]

        # якщо ще не рахували – обчислюємо рекурсивно
        value = fibonacci(n - 1) + fibonacci(n - 2)

        # зберігаємо в кеші на майбутнє
        cache[n] = value

        return value

    # повертаємо внутрішню функцію, яка "пам'ятає" cache
    return fibonacci


# Приклад використання:
if __name__ == "__main__":
    fib = caching_fibonacci()

    print(fib(10))  # 55
    print(fib(15))  # 610
